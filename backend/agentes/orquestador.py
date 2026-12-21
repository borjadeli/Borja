"""Orquestador del comité (v2 Fase 3, doc 54 §4.6) — el capstone.

Flujo semanal: (Macro) → Triage todo el universo → ranking por (prioridad, incertidumbre) con posiciones/
eventos forzados → por cada seleccionado, bajo el ledger de presupuesto: reutiliza el Dossier si sigue
vigente (hash del data pack + TTL), o corre Analista → Bear → Verificador reservando el peor-caso antes y
confirmando el costo real después. La escalera de degradación del ledger decide qué se corre en cada nivel.

Todo inyectable (agentes, data_pack_fn, contexto_fn, verificar_fn, cache) → testeable sin API.
NOTA: la réplica del Analista al Bear (turno nuevo en su hilo) queda para un incremento posterior; el
Verificador corre sobre el Dossier emitido. El Analista en Batch (−50%) para agendados se cablea en Fase 4.
"""
from __future__ import annotations

import hashlib
import json
import logging
from collections.abc import Callable
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

from backend.agentes.presupuesto import LedgerPresupuesto, peor_caso_usd
from backend.agentes.provenance import DataPack
from backend.agentes.schemas import BearAttack, Dossier, MacroMemo, TriageDecision, VerificationReport
from backend.agentes.triage import SenalesTriage
from backend.agentes.verificador import verificar as _verificar_det

# Peor-caso por nombre (para reservar antes de correr). Sobre-estima a propósito (el loop acumula input).
log = logging.getLogger("agentes.orquestador")
# max_tokens 64000 (antes 16384; incidente 2026-12-21): con effort high el thinking + web_search cuentan contra el
# tope y el dossier se truncaba ANTES de terminar de emitirse → deep pago descartado. Ver base.MAX_TOKENS_PISO.
# USES = 10 (= WEB_SEARCH_TOOL del deep full) para que la reserva de peor-caso no subestime.
ANALISTA_MODEL, ANALISTA_MAXTOK, ANALISTA_USES, ANALISTA_IN = "claude-opus-5-5", 64000, 10, 200_000
BEAR_MODEL, BEAR_MAXTOK, BEAR_USES, BEAR_IN = "claude-sonnet-5-5", 4096, 3, 60_000
TTL_REUSO_DIAS = 100   # ~1 trimestre + colchón: entre earnings (cada ~90d) se REUSA el deep. Es la red de atrás:
                       # un filing material (incl. el 10-Q de earnings) cambia el hash y re-deepea igual, sin mirar el TTL.


# Métricas de mercado VOLÁTILES: cambian cada día y NO deben invalidar un dossier (auditoría P0.2a).
_METRICAS_VOLATILES = {"precio", "adv_30d_usd", "market_cap", "shares_outstanding"}


def _pack_hechos(pack: DataPack) -> tuple[float | None, float | None, bool]:
    """Hechos duros del pack para el techo de clasificación D4 (r5 item 2): (revenue_fy, runway_meses,
    fcf_negativo). revenue_fy = revenue del último año fiscal (XBRL). runway solo COMPUTA si la quema FCF
    (op−capex) es negativa → ese estado ES la señal de fcf_negativo."""
    idx = {p.metric: p for p in pack.puntos}
    rev = idx.get("revenue")
    rw = idx.get("cash_runway_months")
    revenue_fy = rev.value if (rev and rev.value is not None) else None
    comp = rw is not None and getattr(rw, "estado", None) == "COMPUTED" and rw.value is not None
    return revenue_fy, (rw.value if comp else None), bool(comp)


def _escenarios_cambiaron(prev_dossier, new_dossier, *, umbral: float = 0.15) -> bool:
    """True si los escenarios del refresh difieren materialmente (>umbral) del dossier previo — gatilla el Bear
    (doc 80 §E: 'Bear solo si cambian escenarios'). Un escenario nuevo/que desapareció también cuenta."""
    pa = {e.nombre: e for e in (getattr(prev_dossier, "escenarios", None) or [])}
    nu = {e.nombre: e for e in (getattr(new_dossier, "escenarios", None) or [])}
    if set(pa) != set(nu):
        return True
    for nombre, e in nu.items():
        p = pa[nombre]
        for attr in ("metrica_terminal", "multiplo_salida", "prob"):
            a, b = getattr(e, attr, None), getattr(p, attr, None)
            if a is not None and b:
                if abs(a - b) / abs(b) > umbral:
                    return True
    return False


def hash_pack(pack: DataPack) -> str:
    """Hash de los insumos MATERIALES ORIGINALES del data pack — clave de reutilización del Dossier.
    EXCLUYE: (a) métricas de mercado volátiles (precio/ADV/market cap/shares) y (b) DataPoints DERIVED
    (calculadoras): son función de los originales, y un derivado como `dilucion_12m_pct` puede moverse por
    un insumo volátil (shares de Yahoo) sin que haya cambiado nada material (auditoría r3 #4). Si un
    ORIGINAL material cambia (otro valor/`known_at`, p.ej. un filing nuevo) → el hash cambia y re-analiza."""
    from backend.agentes.provenance import DataKind
    materiales = [p for p in pack.puntos
                  if p.metric not in _METRICAS_VOLATILES and p.kind == DataKind.ORIGINAL]
    # extranjeras: el monto en MONEDA DE ORIGEN (el USD se mueve con el FX del día → el dossier de SHMD/BESI/KRW se
    # invalidaba a diario y el comité lo re-encolaba al goteo; medido 2026-12-21: 5/5 extranjeras no-USD con hash
    # distinto, SHMD con deep del MISMO día). Sin valor_local (US) el string es idéntico → sus hashes no cambian.
    base = ";".join(f"{p.metric}={p.valor_local if getattr(p, 'valor_local', None) is not None else p.value}"
                    f"@{p.known_at}"
                    for p in sorted(materiales, key=lambda x: (x.metric, str(x.known_at))))
    return hashlib.sha256(base.encode()).hexdigest()[:16]


@dataclass
class _Entrada:
    hash: str
    dossier: Dossier
    verif: VerificationReport
    fecha: date


_CACHE_PATH = Path(__file__).resolve().parent.parent.parent / "data" / "cache_dossiers_v2.json"
# Registro APPEND-ONLY del resultado de CADA nombre que el comité analiza con LLM (incluidos los que NO dejan dossier:
# sin_dossier / fail / error). Incidente 2026-12-21: el comité del domingo gastó $4,5 en 7 deltas, se quedó sin
# crédito antes del PM y el resultado por nombre (que vivía solo en memoria) se perdió → no se podía saber qué pasó.
REGISTRO_NOMBRES_PATH = _CACHE_PATH.parent / "corridas" / "comite_por_nombre.jsonl"


def registrar_resultado_nombre(path: Path | None, fila: dict) -> None:
    """Agrega una línea JSON al registro por nombre. Best-effort: nunca tumba el comité. `path=None` → no-op."""
    if path is None:
        return
    try:
        import json as _json
        from datetime import datetime as _dt, timezone as _tz
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "a", encoding="utf-8") as fh:
            fh.write(_json.dumps({"ts": _dt.now(_tz.utc).isoformat(timespec="seconds"), **fila},
                                 ensure_ascii=False, default=str) + "\n")
    except Exception:  # noqa: BLE001
        log.warning("no pude registrar el resultado por nombre (%s)", fila.get("ticker"), exc_info=True)


class CacheDossiers:
    """Cache de Dossiers verificados, reusable mientras el hash del data pack no cambie y esté dentro del TTL.

    Puede PERSISTIR a disco (`data/cache_dossiers_v2.json`) para que la reutilización sobreviva al reinicio
    del proceso (auditoría P0.2b): pasá `path=_CACHE_PATH` (lo hace el ops). `path=None` → solo memoria
    (default; tests hermético)."""

    def __init__(self, path: Path | str | None = None):
        self.path = Path(path) if path else None
        self._d: dict[str, _Entrada] = {}
        if self.path and self.path.exists():
            self._cargar()

    def _cargar(self) -> None:
        try:
            data = json.loads(self.path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            return
        for tk, e in data.items():
            self._d[tk] = _Entrada(hash=e["hash"], fecha=date.fromisoformat(e["fecha"]),
                                   dossier=Dossier.model_validate(e["dossier"]),
                                   verif=VerificationReport.model_validate(e["verif"]))

    def _persistir(self) -> None:
        if not self.path:
            return
        self.path.parent.mkdir(parents=True, exist_ok=True)
        data = {tk: {"hash": e.hash, "fecha": e.fecha.isoformat(),
                     "dossier": e.dossier.model_dump(mode="json"),
                     "verif": e.verif.model_dump(mode="json")} for tk, e in self._d.items()}
        self.path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")

    def vigente(self, ticker: str, hash_actual: str, hoy: date) -> _Entrada | None:
        e = self._d.get(ticker.upper())
        if e and e.hash == hash_actual and (hoy - e.fecha).days <= TTL_REUSO_DIAS:
            return e
        return None

    def ultimo(self, ticker: str) -> _Entrada | None:
        """El dossier PREVIO del nombre sin importar hash/TTL — base del delta-deep (doc 76): re-analizar
        barato sobre la tesis previa + lo nuevo, en vez de un análisis full desde cero."""
        return self._d.get(ticker.upper())

    def todos(self) -> dict[str, "_Entrada"]:
        """Todas las entradas cacheadas (ticker → Entrada). Para la vista 'Decisiones del comité'."""
        return dict(self._d)

    def guardar(self, ticker: str, hash_: str, dossier: Dossier, verif: VerificationReport, fecha: date) -> None:
        self._d[ticker.upper()] = _Entrada(hash=hash_, dossier=dossier, verif=verif, fecha=fecha)
        self._persistir()


@dataclass
class DecisionOrq:
    ticker: str
    accion: str                 # analizado | reutilizado | saltado_presupuesto | saltado_degradacion | triage_descarta | sin_dossier | encolado_goteo
    triage: TriageDecision
    dossier: Dossier | None = None
    bear: BearAttack | None = None
    verif: VerificationReport | None = None
    costo_usd: float = 0.0
    hash: str | None = None      # hash del data pack del dossier (clave para el ledger de decisiones)
    # Hechos duros del pack para el techo de clasificación (D4, r5 item 2): reales del XBRL, NO del LLM.
    revenue_fy: float | None = None      # revenue del último año fiscal (proxy de revenue recurrente)
    runway_meses: float | None = None    # cash_runway_months (capex-aware) si quema caja
    fcf_negativo: bool = False           # el runway computa solo si la quema FCF (op−capex) es negativa


@dataclass
class ResultadoSemana:
    memo: MacroMemo | None
    decisiones: list[DecisionOrq] = field(default_factory=list)
    gastado_usd: float = 0.0


class Orquestador:
    def __init__(self, *, triage, analista, bear, ledger: LedgerPresupuesto,
                 verificar_fn: Callable = _verificar_det, nota_macro: str = "", cache: CacheDossiers | None = None,
                 data_pack_fn: Callable[[str], DataPack], contexto_fn: Callable[[str], str] | None = None,
                 registro_nombres: Path | None = None,
                 encolar_fn: Callable[[str, str], None] | None = None):
        self.triage = triage
        # DEEPS POR GOTEO (operador 2026-12-21): con `encolar_fn` el comité NO analiza con la API — encola el nombre en
        # la Research Queue (motivo = el del triage) y lo hace el goteo (plan flat). None → deep pago (modo `api`).
        self.encolar_fn = encolar_fn
        self.registro_nombres = registro_nombres   # None (tests) → no persiste; prod pasa REGISTRO_NOMBRES_PATH
        self.analista = analista
        self.bear = bear
        self.verificar_fn = verificar_fn
        # El agente Macro se SACÓ (2026-11-25): el marco macro ahora es la nota del operador (ips.nota_macro),
        # inyectada en el MISMO punto donde entraba el memo del agente. Ver ResultadoSemana.memo abajo.
        self.nota_macro = nota_macro
        self.ledger = ledger
        self.cache = cache or CacheDossiers()
        self.data_pack_fn = data_pack_fn
        self.contexto_fn = contexto_fn or (lambda _t: "")

    def correr_semana(self, candidatos: list[tuple[str, SenalesTriage, str]], *,
                      memo_macro: MacroMemo | None = None, hoy: date | None = None,
                      cupo_cobertura: int = 0, bootstrap: bool = False,
                      pre_earnings_top_n: int = 3, dias_earnings: int = 10,
                      invertible_fn=None, cupo_forzados=None, gigante_barato_fn=None,
                      cupo_gigantes: int = 0, eventos_solo_posiciones: bool = False,
                      cupo_oportunidad: int | None = None) -> ResultadoSemana:
        """`cupo_cobertura`: cuántos nombres NUNCA analizados se promueven a research esta semana aunque el
        triage no los marque (ordenados por la prioridad de su cuello) — resuelve que un nombre nuevo
        prometedor nunca entre (auditoría P0.3). `bootstrap=True`: promueve TODOS los nuevos (primera pasada
        del universo); el gasto lo acota igual el ledger de presupuesto (su propio tope)."""
        hoy = hoy or date.today()
        # Fuente del marco macro: un MacroMemo pasado explícito (compat / tests) o, si no, la nota del operador
        # (ips.nota_macro). El agente Macro se retiró del circuito (2026-11-25).
        memo = memo_macro
        memo_txt = (memo.resumen if memo else "") or self.nota_macro

        # 1. Triage de todos los candidatos.
        triages: list[tuple[SenalesTriage, str, TriageDecision]] = []
        for ticker, senales, resumen in candidatos:
            td = self.triage.evaluar(ticker, senales, resumen_hechos_nuevos=resumen)
            triages.append((senales, resumen, td))

        # 1b. SELECCIÓN de deep por el EMBUDO (doc 64 + regla de earnings): la MISMA función que usa el
        #     dry-run decide qué va a análisis profundo (así lo que se ve en --dry-run es lo que corre). El
        #     Triage (Haiku) ya juzgó la materialidad; acá el embudo decide deep/no-deep sobre las señales.
        from backend.agentes.embudo import seleccionar_para_deep
        cands_sel = [(td.ticker, senales, resumen) for senales, resumen, td in triages]
        cupo = len([c for c in cands_sel if c[1].dias_desde_dossier is None]) if bootstrap else cupo_cobertura
        sel = seleccionar_para_deep(cands_sel, cupo=cupo, pre_earnings_top_n=pre_earnings_top_n,
                                    dias_earnings=dias_earnings, invertible_fn=invertible_fn,
                                    cupo_forzados=cupo_forzados, gigante_barato_fn=gigante_barato_fn,
                                    cupo_gigantes=cupo_gigantes, eventos_solo_posiciones=eventos_solo_posiciones,
                                    cupo_oportunidad=cupo_oportunidad)
        motivos_sel = {tk: m for grupo in ("forzados", "precio", "pre_earnings", "promovidos", "gigantes_watch")
                       for tk, m in sel[grupo]}
        for _s, _r, td in triages:
            td.research_profundo = td.ticker in sel["deep"]      # el embudo manda, no el prioridad≥2 legacy
            if td.ticker in motivos_sel:
                td.motivo = motivos_sel[td.ticker]

        # 2. Ranking: research_profundo primero, por (prioridad, incertidumbre) desc.
        triages.sort(key=lambda x: (x[2].research_profundo, x[2].prioridad_0_3, x[2].incertidumbre_0_1),
                     reverse=True)

        res = ResultadoSemana(memo=memo)
        for senales, resumen_ev, td in triages:
            if not td.research_profundo:
                res.decisiones.append(DecisionOrq(ticker=td.ticker, accion="triage_descarta", triage=td))
                continue

            modo = self.ledger.modo()
            if modo == "corte" and self.encolar_fn is None:   # en goteo el deep no gasta API → el corte no aplica
                res.decisiones.append(DecisionOrq(ticker=td.ticker, accion="saltado_presupuesto", triage=td))
                continue

            para_evento = senales.es_posicion or senales.tiene_evento_fuerte
            pack = self.data_pack_fn(td.ticker)
            h = hash_pack(pack)

            # 2a. Reutilización: si hay Dossier vigente, no se gasta LLM. Un EVENTO FUERTE saltea el caché
            #     y fuerza re-análisis (el dossier vigente pudo quedar viejo por el evento; auditoría r2 item 3).
            vig = None if senales.tiene_evento_fuerte else self.cache.vigente(td.ticker, h, hoy)
            if vig is not None:
                rev_fy, rw_m, fcf_neg = _pack_hechos(pack)
                res.decisiones.append(DecisionOrq(ticker=td.ticker, accion="reutilizado", triage=td,
                                                  dossier=vig.dossier, verif=vig.verif, hash=h,
                                                  revenue_fy=rev_fy, runway_meses=rw_m, fcf_negativo=fcf_neg))
                continue
            if self.encolar_fn is not None:   # modo goteo: $0 de API — no reserva presupuesto, no degrada
                try:
                    self.encolar_fn(td.ticker, (getattr(td, "motivo", "") or "research del comité semanal")[:200])
                    res.decisiones.append(DecisionOrq(ticker=td.ticker, accion="encolado_goteo", triage=td))
                    registrar_resultado_nombre(self.registro_nombres, {"ticker": td.ticker, "origen": "comite",
                                                                       "resultado": "encolado_goteo"})
                except Exception as e:  # noqa: BLE001 — un nombre que no se pudo encolar no tumba el comité
                    log.warning("orquestador: no pude encolar %s para goteo (%s)", td.ticker, e)
                    res.decisiones.append(DecisionOrq(ticker=td.ticker, accion="error_analisis", triage=td))
                continue
            if modo == "solo_reuso" or (modo == "restringido" and not para_evento):
                res.decisiones.append(DecisionOrq(ticker=td.ticker, accion="saltado_degradacion", triage=td))
                continue

            # 2b. Reserva de peor-caso antes de correr. (El Bear se SACÓ — doc 87: era decorativo, write-only; nadie
            #     leía su ataque aguas abajo, ~$8 a cero impacto. La función adversarial queda pendiente de rediseño.)
            peor = peor_caso_usd(ANALISTA_MODEL, max_tokens=ANALISTA_MAXTOK, max_uses=ANALISTA_USES,
                                 input_estimado=ANALISTA_IN)
            if not self.ledger.reservar(peor, para_evento=para_evento):
                res.decisiones.append(DecisionOrq(ticker=td.ticker, accion="saltado_presupuesto", triage=td))
                continue

            # 2c. Analista → Verificador (el Bear se sacó, doc 87). Una falla en UN nombre (LLM flojo, red,
            #     validación) no debe tumbar el ciclo entero → se saltea y se sigue (resiliencia; smoke #6).
            from backend.agentes.base import con_ticker
            _reg = {"ticker": td.ticker, "origen": "comite"}
            try:
                with con_ticker(td.ticker):
                    # DELTA-DEEP (doc 76): si hay dossier PREVIO → re-análisis barato (tesis previa + lo nuevo,
                    # web acotada); si es un nombre nuevo → análisis FULL. Baja el costo por nombre ya visto.
                    prev = self.cache.ultimo(td.ticker)
                    if prev is not None and prev.dossier is not None:
                        r_an = self.analista.actualizar(td.ticker, prev.dossier, data_pack=pack,
                                                        evento_resumen=resumen_ev, contexto_cuello=self.contexto_fn(td.ticker),
                                                        memo_macro=memo_txt, max_tokens=ANALISTA_MAXTOK)
                        accion_tipo = "actualizado"
                    else:
                        # doc 101: el análisis FULL usa el dos-turnos PENSAR→EXTRAER (el memo viaja en dossier.memo →
                        # el PM lo lee con leer_memo). El delta (arriba) sigue siendo el camino viejo (a revisar, IA1).
                        r_an = self.analista.analizar_profundo(td.ticker, data_pack=pack,
                                                               contexto_cuello=self.contexto_fn(td.ticker),
                                                               memo_macro=memo_txt, max_tokens_memo=ANALISTA_MAXTOK)
                        accion_tipo = "analizado"
                    costo = r_an.meta.cost_usd
                    _reg.update(modo=accion_tipo, costo_usd=round(costo, 6),
                                stop_reason=getattr(r_an.meta, "stop_reason", None),
                                web_searches=getattr(r_an.meta, "web_searches", None),
                                output_tokens=getattr(r_an.meta, "output_tokens", None))
                    if r_an.dossier is None:
                        self.ledger.confirmar(peor, costo)
                        res.decisiones.append(DecisionOrq(ticker=td.ticker, accion="sin_dossier", triage=td,
                                                          costo_usd=costo))
                        registrar_resultado_nombre(self.registro_nombres, {**_reg, "resultado": "sin_dossier"})
                        continue
                    # el verificador recibe el pack (para contraste XBRL) + el known_at más nuevo de los datos de
                    # FILING (XBRL), para la regla de vigencia 1d, + hoy (falsador vencido 1e). OJO: NO usar el
                    # max del pack entero — los datos de mercado (Yahoo) tienen known_at=hoy y contaminarían el
                    # proxy del "último filing" (bug detectado en el smoke #3: todo quedaba "dato viejo").
                    from backend.agentes.data_pack import ultimo_filing_periodico as _ult_filing
                    # B6 p2: un delta (re-análisis) que no hizo NINGUNA búsqueda web no pudo re-verificar frescura →
                    # el Verificador capa el PASS a REVIEW (no certifica lo nuevo arrastrando el deep anterior).
                    delta_sin_web = accion_tipo == "actualizado" and (r_an.meta.web_searches or 0) == 0
                    verif = self.verificar_fn(r_an.dossier, r_an.fuentes,
                                              pack={p.metric: p for p in pack.puntos},
                                              ultimo_filing_periodico=_ult_filing(pack.puntos), hoy=hoy,
                                              delta_sin_web=delta_sin_web,
                                              citas_nativas=getattr(r_an, "citas", None))
                    costo += verif.meta.cost_usd
                    self.ledger.confirmar(peor, costo)
            except Exception as e:  # noqa: BLE001
                log.warning("orquestador: falló el análisis de %s (%s) → saltado", td.ticker, e)
                self.ledger.confirmar(peor, 0.0)   # libera la reserva de peor-caso
                res.decisiones.append(DecisionOrq(ticker=td.ticker, accion="error_analisis", triage=td))
                registrar_resultado_nombre(self.registro_nombres,
                                           {**_reg, "resultado": "error_analisis", "error": str(e)[:300]})
                continue
            registrar_resultado_nombre(self.registro_nombres, {
                **_reg, "resultado": accion_tipo, "veredicto": verif.veredicto, "costo_usd": round(costo, 6),
                "motivos": list(getattr(verif, "motivos", []) or [])[:12],
                "flags": list(getattr(verif, "flags_supervivencia", []) or [])[:12]})

            if verif.veredicto != "fail":      # un dossier fail no se cachea como usable
                self.cache.guardar(td.ticker, h, r_an.dossier, verif, hoy)
            rev_fy, rw_m, fcf_neg = _pack_hechos(pack)
            res.decisiones.append(DecisionOrq(ticker=td.ticker, accion=accion_tipo, triage=td,
                                              dossier=r_an.dossier, bear=None, verif=verif,
                                              costo_usd=round(costo, 6), hash=h,
                                              revenue_fy=rev_fy, runway_meses=rw_m, fcf_negativo=fcf_neg))

        res.gastado_usd = round(self.ledger.gastado, 6)
        return res
