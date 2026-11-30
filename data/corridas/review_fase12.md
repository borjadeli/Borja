# BORJA — Triangulación del CÓDIGO de Fase 1 (correctitud) + Fase 2 (monitoreo de eventos)

> Para las mismas IAs que triangularon el núcleo. Ya saben QUÉ se debía construir; revisen CÓMO quedó.

## Qué queremos de ustedes (revisión de IMPLEMENTACIÓN, no de concepto)

Ya triangulamos QUÉ construir (núcleo: universo/monitoreo/priorización/info del PM, los 3 principios). Acá revisen
**cómo quedó el código** — con el mismo escepticismo con que cazaron, en rondas anteriores, que fixes míos (F1/F2,
el rework fail-open) estaban MAL. Lean el código (es la fuente de verdad), no asuman.

**Respondan concreto, con file:line:**
1. **¿Los fixes de correctitud están BIEN implementados?** En particular:
   - P0-B: ¿la ficha se persiste efectivamente ANTES de que el gate consulte el candado? (runner_semanal._persistir_fichas + el orden en correr()).
   - P0-candado-1: sin acciones → datos_conflicted → ¿el candado (comprable_por_ticker/admisible_duro) la excluye de verdad?
   - P0-A: el doble corte — ¿queda UNA sola selección? ¿el invariante del embudo es correcto? ¿la banca sin re-deep es visible igual?
   - Presupuesto: ¿el backstop (base._gate_presupuesto) es realmente un tope global duro? ¿fail-closed bien? ¿algún camino de llamada LLM que lo saltee?
2. **La capa NUEVA de eventos (Fase 2):** ¿evento_ledger + evaluador + gate_contexto están bien? ¿El dedup del ledger es correcto?
   ¿El drenaje prioriza bien? ¿El gate de contexto cierra el candado en el caso correcto? ¿Hay loops / fugas de presupuesto?
3. **El cableado en vivo (ciclo_diario):** ¿los bloques nuevos tienen las variables en scope? ¿son best-effort de verdad
   (no tumban el ciclo)? ¿algún orden de ejecución mal (ej. evaluar antes de persistir)?
4. **¿Rompe algo?** Regresiones, efectos no deseados, suposiciones frágiles.

**NO re-discutan el diseño** (ya triangulado). Foco en bugs de implementación — lo que costaría plata/un ciclo si sale en vivo.
Suite: 1269 tests verdes; verificación en seco ($0) OK. Pero los tests no ejercitan la orquestación viva con red+LLM.



====================================================================================================
# Fase 1 — candado inequívoco (P0 del Principio 2)
====================================================================================================


### FILE: backend/agentes/runner_semanal.py

```python
"""Runner semanal (v2 Fase 4, doc 55) — cablea el ciclo completo end-to-end.

research (Macro→Triage→Analista→Bear→Verificador, bajo presupuesto) → **PM** (sizea bajo IPS) →
**orquestador de decisión** (gate IPS + Auditor + ledger) → **paper nuevo** (fills contra el ledger fiel).

Todo inyectable (igual que `orquestador.py`): recibe los agentes ya construidos y los DATOS REALES como
parámetros —`precios`, `contexto` (sector/cuello/market cap/ADV por ticker, de `nx_nodo` + market data),
`session` del ledger fiel del paper—. Así es testeable con stubs y el cableado a datos reales son
adaptadores finos que provee el caller (los armamos junto con el smoke real).

La cartera actual (pesos + caja) se PROYECTA del ledger fiel point-in-time; el hit-rate del PM sale del
ledger de decisiones (se inyecta solo si hay N suficiente, doc 55 §4.8).
"""
from __future__ import annotations

import json
import logging
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

_log = logging.getLogger(__name__)

from backend.agentes.ips import ContextoTicker, Violacion
from backend.agentes.orquestador import Orquestador, ResultadoSemana
from backend.agentes.orquestador_decision import OrquestadorDecision, ResultadoDecision
from backend.agentes.paper_pm import ResultadoPaper
from backend.agentes.paper_pm import ejecutar as ejecutar_paper
from backend.agentes.pm import PM
from backend.agentes.schemas import Dossier, PMDecision, VerificationReport
from backend.ledger import core

MIN_N_HIT_RATE = 20              # doc 55 §4.8: no inyectar track record con menos de ~20-30 resueltos
_ALERTAS_PATH = Path(__file__).resolve().parent.parent.parent / "data" / "alertas_pm_v2.json"


def _fmt_holguras(holguras: list[Violacion]) -> str:
    return "\n".join(f"- {v.regla}: {v.detalle} (holgura {v.holgura:+.3f})" for v in holguras) or "(sin detalle)"


def _fmt_objeciones(objeciones) -> str:
    """Las objeciones del Auditor, como feedback para que el PM REEVALÚE (doc 85): puede mantener su decisión
    (refutando por escrito) o modificarla. No es una orden del código — es el cuestionamiento del Auditor."""
    cuerpo = "\n".join(f"- [{o.severidad}] {o.tipo}: {o.detalle}" for o in objeciones) or "(sin detalle)"
    return ("EL AUDITOR CUESTIONÓ TU DECISIÓN. Reevaluá cada objeción: o la REFUTÁS por escrito (y mantenés la "
            "acción) o MODIFICÁS la decisión. No la ignores.\n" + cuerpo)


def cartera_desde_ledger(session, precios: dict[str, float]) -> tuple[dict[str, float], float, float]:
    """Proyecta el ledger fiel → (pesos por ticker, fracción en caja, equity). Point-in-time con `precios`."""
    est = core.proyectar(session, precios)
    equity = est["equity"]
    if equity <= 0:
        return {}, 1.0, equity
    pesos = {t: (p.shares * precios.get(t.upper(), 0.0)) / equity for t, p in est["posiciones"].items()}
    return {t: w for t, w in pesos.items() if w > 0}, est["caja"] / equity, equity


@dataclass
class ResultadoRunner:
    research: ResultadoSemana
    decision: PMDecision
    resultado_decision: ResultadoDecision
    paper: ResultadoPaper
    hit_rate_resumen: str
    dossiers_considerados: list[str] = field(default_factory=list)   # PASS/REVIEW que vio el PM


class RunnerSemanal:
    def __init__(self, *, research: Orquestador, pm: PM, decision: OrquestadorDecision,
                 alertas_path: Path | str | None = _ALERTAS_PATH, verif_ciego_fn=None,
                 candado_on: bool = False, pipeline_fresco: bool = True, nota_macro: str = "",
                 sombra_p1_on: bool = False, datos_fn=None):
        self.research = research
        self.pm = pm
        self.decision = decision          # su `.ledger` es el ledger de decisiones (fuente del hit-rate)
        self.nota_macro = nota_macro      # marco macro del operador (reemplaza al agente Macro, 2026-11-25)
        self.alertas_path = Path(alertas_path) if alertas_path else None   # None → sin persistencia (tests)
        # F3 (doc 83 §4): verificación ciega de los aumentos. OPT-IN explícito (gasta LLM+red): None → apagada
        # (tests + default). El caller real pasa `verif_ciego_fn(aumentos, fichas, cutoff) -> {tk: VerificacionCiega}`.
        self.verif_ciego_fn = verif_ciego_fn
        # F1/doc 85 — candado: OPT-IN (el caller real lo prende). `pipeline_fresco` = dead-man's-switch (lo setea el
        # pipeline según el último poller; en el caller real viene de la tabla de estado). Default: apagado/fresco.
        self.candado_on = candado_on
        self.pipeline_fresco = pipeline_fresco
        # P0-B (triangulación núcleo 2026-11-30): `datos_fn(ticker, as_of) -> dict|None` para persistir las fichas de la
        # investigación de ESTE ciclo ANTES de que el PM/gate decidan (hoy se escribían DESPUÉS → una empresa recién
        # investigada no era comprable: el candado leía la ficha del ciclo anterior). None (tests) → no se escriben fichas.
        self.datos_fn = datos_fn
        # P1 (doc 91 §8.ter) — pasada en SOMBRA de la capa fail-closed: computa "qué habría decidido P1" por cada
        # acción del PM y lo loguea append-only. NO toca autoridad, NO aplica. OPT-IN (default OFF): dormido hasta que
        # el operador lo prenda para el piloto. Requiere dossiers con el bloque `underwriting` para dar señal útil.
        self.sombra_p1_on = sombra_p1_on

    def _cargar_alertas(self) -> list[str]:
        if self.alertas_path and self.alertas_path.exists():
            try:
                return list(json.loads(self.alertas_path.read_text(encoding="utf-8")))
            except (OSError, json.JSONDecodeError):
                return []
        return []

    def _guardar_alertas(self, alertas: list[str]) -> None:
        if not self.alertas_path:
            return
        self.alertas_path.parent.mkdir(parents=True, exist_ok=True)
        self.alertas_path.write_text(json.dumps(alertas, ensure_ascii=False), encoding="utf-8")

    def _estacionar(self, res_dec: ResultadoDecision, contexto: dict[str, ContextoTicker]) -> None:
        """r7a #1: aparca el residual de `res_dec.pesos_finales` en ETFs temáticos ponderados por los clusters
        del mapa (sector del nombre). Weighting: por los sectores donde el PM TIENE convicción (nombres con
        peso); si no hay nombres, por la distribución de sectores del universo (contexto). Mutá res_dec."""
        from collections import Counter

        from backend.agentes.estacionamiento import aplicar_estacionamiento, tickers_parking
        cfg = self.decision.ips.cfg
        if not (cfg.get("estacionamiento") or {}).get("activo"):
            return
        park = tickers_parking(cfg)
        nombres = {t: w for t, w in res_dec.pesos_finales.items() if t.upper() not in park and w > 0}
        clusters: Counter = Counter()
        for t, w in nombres.items():                              # donde el PM tiene convicción
            ctx = contexto.get(t.upper())
            if ctx and ctx.sector:
                clusters[ctx.sector] += w
        if not clusters:                                          # sin nombres → diversifica por el mapa
            clusters = Counter(c.sector for c in contexto.values() if c and c.sector)
        if not clusters:
            return
        finales, caja = aplicar_estacionamiento(nombres, dict(clusters), cfg)
        res_dec.pesos_finales = finales
        res_dec.caja_final = caja

    def _persistir_fichas(self, research, hoy) -> int:
        """P0-B: escribe las fichas de la investigación de este ciclo en el store (PASS/REVIEW → ficha; FAIL → ROTA),
        ANTES de que el PM decida y el gate consulte el candado. `self.datos_fn(ticker, as_of)` trae los datos del pack."""
        from backend.agentes.ficha_store import escribir_ficha_desde_dossier
        n = 0
        for d in getattr(research, "decisiones", []):
            if getattr(d, "dossier", None) is None or getattr(d, "verif", None) is None:
                continue
            try:
                vered = d.verif.veredicto
                escribir_ficha_desde_dossier(
                    d.ticker, d.dossier, vered,
                    datos=(self.datos_fn(d.ticker, as_of=hoy) if vered != "fail" else None))
                n += 1
            except Exception as e:  # noqa: BLE001 — una ficha que falla no tumba el ciclo
                _log.warning("no pude escribir ficha de %s: %s", getattr(d, "ticker", "?"), e)
        return n

    def _packet_txt(self, pesos: dict, caja_pct: float, equity: float, memo: str, hoy, scores=None) -> str:
        """Arma + renderiza el PM Decision Packet (r9 P2) desde el store de fichas + el ledger de decisiones.
        `scores`: FilaScore de oportunidades ficha-less (las que NO se mandaron a deep automático) → el PM las ve y
        puede SOLICITAR_DEEP. Best-effort: si no hay fichas todavía, devuelve "" (el PM sigue con dossiers + cartera)."""
        try:
            from backend.agentes.estacionamiento import tickers_parking
            from backend.agentes.ficha_store import StoreFichas
            from backend.agentes.packet_pm import construir_packet, render_packet
            fichas = StoreFichas().todos()
            if not fichas:
                return ""
            ult_dec: dict[str, dict] = {}
            for reg in self.decision.ledger.decisiones():
                ult_dec[reg.ticker.upper()] = {"ticker": reg.ticker.upper(), "accion": reg.accion,
                                               "tesis": reg.tesis}
            pack = construir_packet(fichas=fichas, posiciones=pesos, caja_pct=caja_pct, equity=equity,
                                    scores=scores, memo_macro=memo, decisiones_previas=list(ult_dec.values()),
                                    tickers_etf=tickers_parking(self.decision.ips.cfg), as_of=hoy)
            return render_packet(pack)
        except Exception:  # noqa: BLE001 — el packet es contexto; si falla, el PM decide igual
            return ""

    def _hit_rate_resumen(self) -> str:
        m = self.decision.ledger.metricas()
        if m.n_resueltos < MIN_N_HIT_RATE:
            return f"(histórico insuficiente: {m.n_resueltos} falsadores resueltos, se necesitan ≥{MIN_N_HIT_RATE})"
        buckets = " · ".join(f"{b.bucket}: {b.falsados}/{b.n} falsados" for b in m.por_bucket if b.n)
        return (f"Falsadores resueltos: {m.n_resueltos} · Brier={m.brier} · "
                f"hit-rate falsadores={m.hit_rate_falsadores} · por convicción: {buckets}")

    def correr(self, candidatos, *, session, precios: dict[str, float],
               contexto: dict[str, ContextoTicker], memo_macro=None, hoy: date | None = None,
               ciclo: str | None = None, comision: float = 0.0,
               cupo_cobertura: int = 0, bootstrap: bool = False,
               invertible_fn=None, cupo_forzados=None, gigante_barato_fn=None,
               cupo_gigantes: int = 0, precios_meta: dict[str, dict] | None = None,
               eventos_solo_posiciones: bool = False, cupo_oportunidad: int | None = None,
               solo_pm: bool = False, scores_oportunidad=None) -> ResultadoRunner:
        hoy = hoy or date.today()
        ciclo = ciclo or hoy.isoformat()

        dossiers: list[tuple[Dossier, VerificationReport]] = []
        hashes: dict[str, str] = {}
        verifs: dict[str, str] = {}
        flags: dict[str, list[str]] = {}
        fals_dossier: dict[str, dict] = {}   # P0.2 (doc 91): falsador ESTRUCTURADO del dossier por ticker

        # 1. Dossiers verificados por nombre. Dos caminos:
        #  - semanal/evento (default): corre el COMITÉ bajo presupuesto (Analista→Bear→Verificador). Los filtros
        #    del embudo se pasan iguales que el dry-run → "dry-run = corrida real" (doc 76).
        #  - DESPERTAR (solo_pm, r10 P0-3 / doc 85): el PM decide sobre su packet (fichas VIGENTES + cartera) SIN
        #    correr el comité. Los dossiers salen del CACHE (ya verificados); los análisis NUEVOS van por la cola.
        if solo_pm:
            from backend.agentes.ficha_store import StoreFichas
            vigentes = {f.ticker.upper() for f in StoreFichas().todos().values() if f.estado == "VIGENTE"}
            cache = getattr(self.research, "cache", None)
            entradas = cache.todos() if cache is not None else {}
            for tk, e in entradas.items():
                if tk in vigentes and e.verif is not None and e.verif.veredicto in ("pass", "review"):
                    verifs[tk] = e.verif.veredicto
                    if e.verif.flags_supervivencia:
                        flags[tk] = list(e.verif.flags_supervivencia)
                    if e.hash:
                        hashes[tk] = e.hash
                    if getattr(e.dossier, "falsador", None):
                        fals_dossier[tk] = e.dossier.falsador.model_dump()
                    dossiers.append((e.dossier, e.verif))
            research = ResultadoSemana(memo=None)   # sin comité → clasif/bull shadow quedan vacíos (OK para un wake)
            memo_txt = self.nota_macro
        else:
            research = self.research.correr_semana(candidatos, memo_macro=memo_macro, hoy=hoy,
                                                   cupo_cobertura=cupo_cobertura, bootstrap=bootstrap,
                                                   invertible_fn=invertible_fn, cupo_forzados=cupo_forzados,
                                                   gigante_barato_fn=gigante_barato_fn, cupo_gigantes=cupo_gigantes,
                                                   eventos_solo_posiciones=eventos_solo_posiciones,
                                                   cupo_oportunidad=cupo_oportunidad)
            memo_txt = (research.memo.resumen if research.memo else "") or self.nota_macro
            for d in research.decisiones:
                if d.dossier is None or d.verif is None:
                    continue
                tk = d.ticker.upper()
                verifs[tk] = d.verif.veredicto
                if d.verif.flags_supervivencia:
                    flags[tk] = list(d.verif.flags_supervivencia)
                if d.hash:
                    hashes[tk] = d.hash
                if d.verif.veredicto in ("pass", "review"):          # FAIL no justifica compra/aumento
                    if getattr(d.dossier, "falsador", None):
                        fals_dossier[tk] = d.dossier.falsador.model_dump()
                    dossiers.append((d.dossier, d.verif))

            # P0-B: persistir las fichas de ESTE ciclo AQUÍ (antes del packet/PM/gate), no después de correr().
            if self.datos_fn is not None:
                self._persistir_fichas(research, hoy)

        # D4 (doc 74 + r5 item 2): clasificación por nombre para la señal de sizing (sombra). El techo de hechos
        # usa DATOS DUROS del pack (NO traccion_0_4, que la declara el Analista): revenue recurrente = revenue FY
        # ≥ umbral del IPS; fcf_negativo/runway capex-aware del pack. tiene_puente = hay escenarios.
        from backend.agentes.clasificacion import ClasifTicker
        umbral_rev = float(self.decision.ips.cfg.get("umbral_revenue_recurrente_usd", 50e6))
        clasif_por_ticker: dict[str, ClasifTicker] = {}
        cargas_por_ticker: dict[str, dict[str, float]] = {}      # F4: drivers comunes por nombre (para el cap)
        for d in research.decisiones:
            if d.dossier is None or d.verif is None or d.verif.veredicto not in ("pass", "review"):
                continue
            cf = {c.factor: c.intensidad for c in (getattr(d.dossier, "factores_carga", None) or [])}
            if cf:
                cargas_por_ticker[d.ticker.upper()] = cf
            inv = d.dossier.invertibilidad
            if inv is None:
                continue
            clasif_por_ticker[d.ticker.upper()] = ClasifTicker(
                analyst_clasif=inv.analyst_classification,
                revenue_recurrente=(d.revenue_fy is not None and d.revenue_fy >= umbral_rev),
                tiene_puente=bool(d.dossier.escenarios),
                fcf_negativo=d.fcf_negativo,
                runway_meses=d.runway_meses)

        # Persistencia Brier (doc 74 D1): snapshot del puente por nombre para puntuar ex-post la P(bull) del
        # analista (¿se materializó al horizonte?) + la implícita como contexto. Lo que mide si Tier B mejoró
        # la OPORTUNIDAD o solo la vistió de números.
        from datetime import timedelta
        from backend.agentes.futuro import Escenario as _EscFut
        from backend.agentes.futuro import probabilidad_implicita_bull as _pimpl
        bull_por_ticker: dict[str, dict] = {}
        for d, _v in dossiers:
            bull = next((e for e in d.escenarios if e.nombre == "bull"), None)
            if bull is None:
                continue
            ctx = contexto.get(d.ticker.upper())
            prob_impl = None
            if ctx is not None and ctx.market_cap:
                escs = [_EscFut(e.nombre, e.metrica_terminal, e.multiplo_salida, e.anios, e.prob)
                        for e in d.escenarios]
                resto = [e for e in escs if e.nombre != "bull"]
                if resto:
                    prob_impl = _pimpl(ctx.market_cap, next(e for e in escs if e.nombre == "bull"), resto,
                                       anios=bull.anios, dilucion_pct=(d.dilucion_esperada_pct or 0.0),
                                       caja_neta_terminal=(d.caja_neta_terminal or 0.0)).p_bull
            bull_por_ticker[d.ticker.upper()] = {
                "prob": bull.prob, "prob_implicita": prob_impl,
                "horizonte_fecha": (hoy + timedelta(days=365 * bull.anios)).isoformat(),
                "escenarios": [{"nombre": e.nombre, "metrica_terminal": e.metrica_terminal,
                                "multiplo_salida": e.multiplo_salida, "anios": e.anios, "prob": e.prob}
                               for e in d.escenarios]}

        # 2. Cartera actual (proyección del ledger fiel) + hit-rate + ops de la semana + alertas previas.
        pesos_actual, caja_pct, _equity = cartera_desde_ledger(session, precios)
        hr = self._hit_rate_resumen()
        ops_previas = self.decision.ledger.sesiones_ops_en_semana(hoy)
        alertas_previas = self._cargar_alertas()
        # ciclo de resolución (doc 74): surfacear predicciones vencidas sin resolver (falsadores + bull) para
        # que el PM sepa que el track record está incompleto. NO se auto-resuelve acá (el Brier se puntúa con
        # resoluciones deliberadas, por evidencia o por la regla de silencio — ver ops/resolucion).
        from backend.agentes.resolucion import pendientes as _pendientes
        _pend = _pendientes(self.decision.ledger, hoy)
        if _pend:
            alertas_previas = alertas_previas + [
                f"{len(_pend)} predicciones vencidas SIN resolver (correr el ciclo de resolución): "
                + ", ".join(f"{p.ticker}[{p.tipo}]" for p in _pend[:5])]

        # 2bis. PM Decision Packet (r9 P2, doc 80 §G): la memoria viva (fichas/zonas/banca/alertas/decisiones
        # previas) que el PM recibe junto a los dossiers frescos. Best-effort: sin store de fichas, se saltea.
        packet_txt = self._packet_txt(pesos_actual, caja_pct, _equity, memo_txt, hoy, scores=scores_oportunidad)

        # 3. PM decide (con las ops ya usadas en la semana para su dry-run y las alertas previas).
        def _pm(feedback: str = ""):
            return self.pm.decidir(dossiers=dossiers, cartera_actual=pesos_actual, caja_actual=caja_pct,
                                   contexto=contexto, memo_macro=memo_txt, hit_rate_resumen=hr,
                                   ops_semana_previas=ops_previas, alertas_previas=alertas_previas,
                                   packet_txt=packet_txt, feedback=feedback)
        decision = _pm()

        # 3-sombra. Pasada P1 en SOMBRA (doc 91 §8.ter): registra qué habría decidido la capa fail-closed por cada
        # acción del PM, append-only, SIN tocar autoridad. OPT-IN (self.sombra_p1_on) + best-effort (no tumba el ciclo).
        if self.sombra_p1_on:
            try:
                from backend.agentes.harness_sombra import registrar_decision_en_sombra
                dossier_por_tk = {d.ticker.upper(): d for d, _v in dossiers}
                res_sombra = registrar_decision_en_sombra(
                    ciclo=hoy.isoformat(), acciones=decision.acciones, dossier_por_ticker=dossier_por_tk,
                    verif_por_ticker=verifs, precios=precios, cfg=self.decision.ips.cfg)
                _log.info("sombra P1: %s", res_sombra["resumen"])
            except Exception as e:  # noqa: BLE001 — la sombra NUNCA debe tumbar el ciclo del comité
                _log.warning("pasada P1 en sombra falló (no afecta la decisión): %s", e)

        # 3-bucle. SOLICITAR_DEEP (F2, doc 85 §4): el PM pide investigar nombres de su packet sin ficha vigente →
        # a la Research Queue (origen PM, P2). El motivo se guarda pero NO se le pasa al Analista (pedido ciego).
        for sd in getattr(decision, "solicitudes_deep", None) or []:
            try:
                from backend.agentes.research_queue import ResearchQueue
                ResearchQueue().encolar(sd.ticker, origen="PM", prioridad="P2", motivo=sd.motivo)
                # ① (auditoría): el pedido del PM también entra al universo (antes iba solo a la cola→ficha).
                from backend.agentes.universo import asegurar_candidata
                from backend.database import session_scope
                with session_scope() as s:
                    asegurar_candidata(s, sd.ticker, fuente="pm_deep")
            except Exception as e:  # noqa: BLE001 — encolar no debe tumbar el ciclo
                _log.warning("no pude encolar SOLICITAR_DEEP %s: %s", getattr(sd, "ticker", "?"), e)

        # 3bis. Verificación CIEGA (F3, doc 83 §4): solo sobre los nombres que el PM quiere COMPRAR/AUMENTAR
        # (trigger por decisión de capital). El canal ciego re-extrae la evidencia primaria SIN ver el dossier;
        # si no reconcilia (FAIL) el gate bloquea el aumento. Fail-open ante error (no tumba el ciclo); la
        # AUSENCIA de verificación no es PASS (no desbloquea nada: el gate solo frena los FAIL explícitos).
        ciego_vered: dict[str, str] = {}
        if self.verif_ciego_fn is not None:              # opt-in: solo si el caller real lo cableó (gasta LLM+red)
            try:
                aumentos = [a.ticker for a in decision.acciones if a.accion in ("comprar", "aumentar")]
                if aumentos:
                    from backend.agentes.ficha_store import StoreFichas
                    vcs = self.verif_ciego_fn(aumentos, StoreFichas().todos(), hoy.isoformat())
                    ciego_vered = {tk: vc.veredicto for tk, vc in vcs.items()}
                    for tk, vc in vcs.items():
                        if vc.veredicto != "PASS":
                            _log.warning("verificación ciega %s = %s: %s", tk, vc.veredicto,
                                         "; ".join(f"{d.campo}({d.severidad})" for d in vc.discrepancias))
            except Exception as e:  # noqa: BLE001 — la verificación ciega no debe tumbar el ciclo
                _log.warning("verificación ciega falló (fail-open): %s", e)

        # 3ter. CANDADO (F1, doc 85): comprable = ficha VIGENTE en zona COMPRA + datos limpios (lo computa el store).
        # Se consulta AL MOMENTO DEL GATE (no del packet). pipeline_fresco = dead-man's-switch (opt-in vía caller).
        comprable_tk: dict[str, bool] | None = None
        admis_duro_tk: dict[str, bool] | None = None
        zonas_tk: dict[str, str] = {}
        clase_tk_ficha: dict[str, str] = {}
        if self.candado_on:
            try:
                from backend.agentes.ficha_store import (StoreFichas, admisible_duro_por_ticker as _admis,
                                                         comprable_por_ticker as _comprable)
                _fichas = StoreFichas().todos()
                comprable_tk = _comprable(_fichas)
                admis_duro_tk = _admis(_fichas)   # zona COMPRA blanda: el requisito duro es VIGENTE+datos limpios
                zonas_tk = {tk: f.latido.zona for tk, f in _fichas.items() if getattr(f, "latido", None)}  # P1-4
                clase_tk_ficha = {tk: f.clase_d4 for tk, f in _fichas.items() if getattr(f, "clase_d4", None)}  # r12 #1
                for tk, f in _fichas.items():        # r12 #2: cargas de factor de TODA la cartera (no solo lo re-analizado)
                    fc = getattr(f, "factores_carga", None)
                    if fc and tk.upper() not in cargas_por_ticker:
                        cargas_por_ticker[tk.upper()] = dict(fc)
            except Exception as e:  # noqa: BLE001 — si no se puede computar, el gate recibe {} (fail-closed p/ compras)
                _log.warning("no pude computar comprable (candado fail-closed): %s", e)
                comprable_tk, admis_duro_tk = {}, {}

        # 4. Gate duro del IPS + Auditor + ledger; re-propuesta UNA vez si el gate rechaza aumentos (1d). Y, si el
        # Auditor objeta (media+), el PM REEVALÚA una vez (doc 85): mantiene refutando o modifica (reevaluar_auditor_fn).
        res_dec = self.decision.procesar(
            decision, cartera_actual=pesos_actual, caja_actual=caja_pct, contexto=contexto, ciclo=ciclo,
            hoy=hoy, precios=precios, dossier_hash_por_ticker=hashes, verif_por_ticker=verifs,
            comprable_por_ticker=comprable_tk, pipeline_fresco=self.pipeline_fresco,
            admisible_duro_por_ticker=admis_duro_tk,
            flags_por_ticker=flags, ciego_por_ticker=ciego_vered,
            clasif_por_ticker=clasif_por_ticker, bull_por_ticker=bull_por_ticker,
            cargas_por_ticker=cargas_por_ticker,
            memo_macro=memo_txt, repropuesta_fn=lambda holg: _pm(feedback=_fmt_holguras(holg)),
            reevaluar_auditor_fn=lambda objs: _pm(feedback=_fmt_objeciones(objs)),
            zonas_por_ticker=zonas_tk, clase_por_ticker=clase_tk_ficha,
            falsador_dossier_por_ticker=fals_dossier)

        # 4bis. Estacionamiento (r7a #1): el residual que el PM NO desplegó en nombres con margen de seguridad
        # se aparca en ETFs temáticos (ponderados por los clusters del mapa), NUNCA en nombres caros. Solo si
        # el PM opera (operar_ahora): si eligió NO operar, es caja macro-justificada y se respeta.
        if decision.operar_ahora:
            self._estacionar(res_dec, contexto)

        # 5. Paper + persistir alertas para la corrida siguiente (item 5).
        paper = ejecutar_paper(session, res_dec, precios=precios, fecha_fill=hoy, comision=comision,
                               precios_meta=precios_meta)
        self._guardar_alertas(res_dec.alertas)

        return ResultadoRunner(research=research, decision=decision, resultado_decision=res_dec,
                               paper=paper, hit_rate_resumen=hr,
                               dossiers_considerados=[d.ticker for d, _ in dossiers])

```


### FILE: backend/agentes/ficha_store.py

```python
"""Persistencia y orquestación de la ficha viva (r9, doc 80 §F · P0).

- `StoreFichas`: store JSON (como el cache de dossiers; son ~200-300 filas → no hace falta SQLite todavía).
- `backfill_fichas`: arma las fichas desde el cache de dossiers ($0). `datos_fn` inyectable (red en real, stub en test).
- `recalcular_todas`: el JOB DIARIO — recalcula el reloj rápido de cada ficha con el precio vivo y emite alertas
  de cambio de zona (COMPRA/RECORTE/SALIDA). 100% determinista, sin LLM.
"""
from __future__ import annotations

import json
from datetime import date
from pathlib import Path
from typing import Callable

from backend.agentes.ficha import Ficha, backfill_desde_dossier, evaluar_vigencia, recalcular

_FICHAS_PATH = Path(__file__).resolve().parent.parent.parent / "data" / "fichas_v2.json"


class StoreFichas:
    def __init__(self, path: Path | str | None = None):
        self.path = Path(path) if path else _FICHAS_PATH
        self._f: dict[str, Ficha] = {}
        if self.path.exists():
            try:
                data = json.loads(self.path.read_text(encoding="utf-8"))
                self._f = {tk.upper(): Ficha.from_dict(d) for tk, d in data.items()}
            except (OSError, json.JSONDecodeError, TypeError):
                self._f = {}

    def guardar(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(json.dumps({tk: f.to_dict() for tk, f in self._f.items()},
                                        ensure_ascii=False, indent=2), encoding="utf-8")

    def set(self, ficha: Ficha) -> None:
        self._f[ficha.ticker.upper()] = ficha

    def get(self, ticker: str) -> Ficha | None:
        return self._f.get(ticker.upper())

    def todos(self) -> dict[str, Ficha]:
        return dict(self._f)


def escribir_ficha_desde_dossier(ticker: str, dossier, veredicto: str, *, datos: dict | None = None,
                                 store: "StoreFichas | None" = None) -> Ficha | None:
    """UN solo camino de creación de ficha (r12 #5), para la cola Y el comité semanal. PASS/REVIEW → backfill +
    set; FAIL → ficha ROTA (si existía una previa, para NO comprometer capital con una tesis que no pasó).
    Devuelve la Ficha resultante (o la ROTA/None en FAIL). Persiste el store."""
    store = store or StoreFichas()
    tk = ticker.upper()
    if (veredicto or "").lower() == "fail":
        prev = store.get(tk)
        if prev is not None:
            prev.estado = "ROTA"
            store.set(prev)
            store.guardar()
        return prev
    datos = datos or {}
    # P0-candado-1 (triangulación núcleo): un dato INDISPENSABLE ausente NO debe tomar un valor ficticio que haga
    # parecer la ficha "limpia". Sin acciones válidas, la ficha EXISTE (placeholder 1.0 para no crashear el backfill)
    # pero queda datos_conflicted=True → el candado la excluye de comprable/admisible (existe incompleta, NO comprable).
    acc = float(datos.get("acciones") or 0.0)
    conflicted = bool(datos.get("datos_conflicted")) or acc <= 0
    f = backfill_desde_dossier(tk, dossier, deuda_neta=float(datos.get("deuda_neta") or 0.0),
                               acciones=acc or 1.0, precio=datos.get("precio"),
                               caja=datos.get("caja"), cuello=datos.get("cuello"),
                               # 4b (auditoría 2026-11-27): sin esto la ficha queda con conocido_hasta=None → el poller
                               # la marca EN_REVISION ante cualquier filing (incluido el 10-Q que el dossier acaba de leer).
                               conocido_hasta=datos.get("conocido_hasta"),
                               datos_conflicted=conflicted)
    store.set(f)
    store.guardar()
    return f


def backfill_fichas(cache_entries: dict, *, datos_fn: Callable[[str], dict | None],
                    store: StoreFichas | None = None, hoy: date | None = None, **pol) -> list[Ficha]:
    """Arma fichas desde el cache de dossiers (`{ticker: entry}` con `.dossier`/`.hash`). `datos_fn(ticker)` →
    {acciones, deuda_neta, precio, cuello, cobertura, conocido_hasta}. Un nombre sin acciones/escenarios se saltea."""
    fichas: list[Ficha] = []
    for tk, e in cache_entries.items():
        dossier = getattr(e, "dossier", None)
        if dossier is None:
            continue
        datos = datos_fn(tk) or {}
        if not datos.get("acciones"):
            continue
        f = backfill_desde_dossier(
            tk, dossier, deuda_neta=float(datos.get("deuda_neta") or 0.0), acciones=float(datos["acciones"]),
            precio=datos.get("precio"), cuello=datos.get("cuello"), cobertura=datos.get("cobertura", "FULL"),
            conocido_hasta=datos.get("conocido_hasta"), datos_conflicted=bool(datos.get("datos_conflicted")),
            caja=datos.get("caja"), dossier_id=getattr(e, "hash", None), hoy=hoy, **pol)
        if store is not None:
            store.set(f)
        fichas.append(f)
    if store is not None:
        store.guardar()
    return fichas


def recalcular_todas(store: StoreFichas, *, precios_fn: Callable[[str], float | None],
                     filings_fn: Callable[[str], str | None] | None = None, hoy: date | None = None,
                     **pol) -> list[dict]:
    """JOB DIARIO: recalcula el reloj rápido de cada ficha con el precio vivo + evalúa vigencia por evento.
    Devuelve las alertas de CAMBIO de zona a COMPRA/RECORTE/SALIDA (lo que el PM mira). Persiste al final."""
    hoy = hoy or date.today()
    alertas: list[dict] = []
    for tk, f in store.todos().items():
        if filings_fn is not None:
            nuevo = evaluar_vigencia(f, ultimo_filing=filings_fn(tk), hoy=hoy)
            if nuevo != f.estado:
                f.estado = nuevo
                f.historial.append({"fecha": hoy.isoformat(), "evento": "vigencia", "motivo_codigo": nuevo})
        precio = precios_fn(tk)
        if precio is None:
            continue
        zona_antes = f.latido.zona if f.latido else None
        recalcular(f, precio=precio, **pol)
        zona = f.latido.zona if f.latido else None
        if zona in ("COMPRA", "RECORTE", "SALIDA") and zona != zona_antes:
            alertas.append({"ticker": tk, "zona": zona, "precio": round(precio, 4), "zona_antes": zona_antes,
                            "estado": f.estado, "datos_conflicted": f.datos_conflicted,
                            # doc 80: solo compra con tesis VIGENTE y datos CONFIABLES (no acciones feed≠XBRL)
                            "comprable": zona == "COMPRA" and f.estado == "VIGENTE" and not f.datos_conflicted})
        store.set(f)
    store.guardar()
    return alertas


def comprable_por_ticker(fichas: dict) -> dict[str, bool]:
    """CANDADO (doc 85): ticker → ¿es comprable PLENO? = ficha VIGENTE en zona COMPRA con datos limpios. El gate
    lo consulta al momento de decidir (no confía en el packet). `fichas` = dict ticker→Ficha (del store)."""
    out: dict[str, bool] = {}
    for tk, f in (fichas or {}).items():
        zona = f.latido.zona if getattr(f, "latido", None) else None
        out[tk.upper()] = (zona == "COMPRA" and getattr(f, "estado", None) == "VIGENTE"
                           and not getattr(f, "datos_conflicted", False))
    return out


def admisible_duro_por_ticker(fichas: dict) -> dict[str, bool]:
    """CANDADO DURO (r10 / doc 80 §H): ticker → ¿ficha VIGENTE con datos limpios? (SIN exigir zona COMPRA). Es el
    requisito INEQUÍVOCO para abrir; la zona COMPRA es BLANDA (el PM puede entrar fuera de zona con peso chico +
    justificación + el Auditor revisa). Sin esto (ficha vencida / datos sucios / sin ficha) → NO se abre ni chico."""
    out: dict[str, bool] = {}
    for tk, f in (fichas or {}).items():
        out[tk.upper()] = (getattr(f, "estado", None) == "VIGENTE" and not getattr(f, "datos_conflicted", False))
    return out

```


### FILE: backend/agentes/orquestador_decision.py

```python
"""Orquestador de decisión (v2 Fase 4, doc 55 §4) — el capstone de la capa de decisión.

Une PM → **gate duro del IPS** → **Auditor** → **ledger**. Desacoplado del PM: recibe una `PMDecision` ya
emitida + el contexto mecánico (el runner cablea `pm.decidir() → procesar()`).

Principio del gate (doc 55 §4 + auditoría externa 2026-10-27, r1 y r2):
- **Las REDUCCIONES (vender/recortar/bajar peso) SIEMPRE se ejecutan** (risk-off; nunca las bloquea nada).
- El gate DURO aplica solo a lo que AGREGA riesgo (abrir/aumentar):
  - admisibilidad (market cap/ADV) → no se abre/aumenta; una tenencia ya inadmisible se ALERTA, no se vende.
  - cap por nombre: aumento recortado al cap (estricto); existente sobre el cap solo con banda (drift).
  - flag de supervivencia no resuelto → aumento topeado a `cap_flag_supervivencia`.
  - violación AGREGADA de grupo (sector/cuello) → bloquea SOLO los aumentos que empeoran ESE grupo (1c);
    violación global (caja/ops/turnover/max_pos) → bloquea todos los aumentos restantes.
  - lo bloqueado se devuelve al PM UNA vez con la holgura exacta (`repropuesta_fn`); si no hay re-propuesta
    válida → NO_ACTION sobre esos aumentos (1d). Las reducciones ya aplicadas quedan.
- `max_ops_semana` = SESIONES con ops ejecutadas por semana calendario (1a); `turnover` = ROTACIÓN =
  compras financiadas con ventas = min(Σaumentos, Σreducciones) (1b, el despliegue desde caja no cuenta).
- `operar_ahora=False` → no se ejecuta nada y NO se llama al Auditor (6).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date

from backend.agentes.auditor import Auditor
from backend.agentes.ips import IPS, ContextoTicker, Violacion
from backend.agentes.ledger_decisiones import LedgerDecisiones
from backend.agentes.schemas import AuditReport, PMDecision

_AUMENTOS = {"comprar", "aumentar"}
_REDUCCIONES = {"vender", "recortar"}
_OPS_QUE_MUEVEN = _AUMENTOS | _REDUCCIONES
_GRUPO_REGLAS = {"max_por_sector", "max_por_cuello"}


def aplicar_decision(cartera_actual: dict[str, float], acciones) -> dict[str, float]:
    """Cartera-objetivo NAIVE (pre-gate), para reporte."""
    pesos = {t.upper(): w for t, w in cartera_actual.items() if w > 0}
    for a in acciones:
        tk = a.ticker.upper()
        if a.accion in ("vender", "caja") or a.peso_objetivo <= 0:
            pesos.pop(tk, None)
        else:
            pesos[tk] = a.peso_objetivo
    return {t: w for t, w in pesos.items() if w > 0}


def _inadmisible(ctx: ContextoTicker | None, ips: IPS) -> bool:
    if ctx is None:
        return False
    mc_min = float(ips.cfg.get("market_cap_min_usd", 0.0))
    mc_max = float(ips.cfg.get("market_cap_max_usd", 1e18))
    adv_min = float(ips.cfg.get("adv_min_usd", 0.0))
    if ctx.market_cap is not None and not (mc_min <= ctx.market_cap <= mc_max):
        return True
    return ctx.adv_usd is not None and ctx.adv_usd < adv_min


def _cap_por_clase(clase: str | None, ips: IPS) -> float | None:
    """Techo DURO por clasificación efectiva (doc 80 §H / r12 #1). Devuelve el cap (0.0 = no comprable) o None
    (clase sin tope: core/satélite → el PM sizea libre hasta peso_max). especulativa→0.10, watchlist→0.0."""
    if not clase:
        return None
    return (ips.cfg.get("cap_por_clase", {}) or {}).get(clase)


def _rotacion(cartera: dict[str, float], finales: dict[str, float], *, excluir: set[str] | None = None) -> float:
    """Rotación = compras financiadas con ventas = min(Σaumentos, Σreducciones). El despliegue neto desde
    caja (aumentos sin ventas que los financien) NO cuenta como rotación (auditoría r2 1b). `excluir` saca los
    ETFs de estacionamiento (r7a #1): su rebalanceo no es rotación de tesis."""
    excluir = {t.upper() for t in (excluir or set())}
    tk = (set(cartera) | set(finales)) - excluir
    incr = sum(max(0.0, finales.get(t, 0.0) - cartera.get(t, 0.0)) for t in tk)
    decr = sum(max(0.0, cartera.get(t, 0.0) - finales.get(t, 0.0)) for t in tk)
    return round(min(incr, decr), 6)


def _grupos_excedidos(pesos: dict[str, float], contexto: dict[str, ContextoTicker],
                      ips: IPS) -> tuple[set[str], set[str], list[Violacion]]:
    """Sectores y cuellos que superan su cap en `pesos`. Devuelve (sectores_over, cuellos_over, holguras)."""
    cap_s, cap_c = float(ips.cfg.get("max_por_sector", 1.0)), float(ips.cfg.get("max_por_cuello", 1.0))
    acc_s: dict[str, float] = {}
    acc_c: dict[str, float] = {}
    for tk, w in pesos.items():
        ctx = contexto.get(tk)
        if ctx and ctx.sector:
            acc_s[ctx.sector] = acc_s.get(ctx.sector, 0.0) + w
        if ctx and ctx.cuello:
            acc_c[ctx.cuello] = acc_c.get(ctx.cuello, 0.0) + w
    sec = {s for s, v in acc_s.items() if v > cap_s + 1e-9}
    cue = {c for c, v in acc_c.items() if v > cap_c + 1e-9}
    holg = [Violacion("max_por_sector", f"sector={s}: {acc_s[s]:.1%} > {cap_s:.0%}",
                      round(cap_s - acc_s[s], 6), "agregada") for s in sec]
    holg += [Violacion("max_por_cuello", f"cuello={c}: {acc_c[c]:.1%} > {cap_c:.0%}",
                       round(cap_c - acc_c[c], 6), "agregada") for c in cue]
    return sec, cue, holg


@dataclass
class ResultadoDecision:
    pesos_objetivo: dict[str, float]
    pesos_finales: dict[str, float]
    caja_final: float
    clip: str                                  # none | local_simple | agregada
    no_action: bool                            # True si cayeron aumentos (agregado)
    auditoria: AuditReport | None = None
    demoradas: list[str] = field(default_factory=list)
    alertas: list[str] = field(default_factory=list)
    entradas_fuera_de_zona: list[str] = field(default_factory=list)   # aumentos admitidos NO en zona COMPRA (r11 P1-4)
    holguras: list[Violacion] = field(default_factory=list)   # para la re-propuesta del PM
    decision_ids: list[str] = field(default_factory=list)
    reevaluado_por_auditor: bool = False     # el PM re-decidió tras una objeción media+ del Auditor (doc 85)


class OrquestadorDecision:
    def __init__(self, ips: IPS, ledger: LedgerDecisiones, auditor: Auditor | None = None):
        self.ips = ips
        self.ledger = ledger
        self.auditor = auditor

    def procesar(self, decision: PMDecision, *, cartera_actual: dict[str, float], caja_actual: float,
                 contexto: dict[str, ContextoTicker], ciclo: str, hoy: date | None = None,
                 precios: dict[str, float] | None = None,
                 dossier_hash_por_ticker: dict[str, str] | None = None,
                 verif_por_ticker: dict[str, str] | None = None,
                 flags_por_ticker: dict[str, list[str]] | None = None,
                 ciego_por_ticker: dict[str, str] | None = None,
                 factores_por_ticker: dict[str, list[str]] | None = None,
                 cargas_por_ticker: dict[str, dict[str, float]] | None = None,
                 clasif_por_ticker: dict | None = None, bull_por_ticker: dict | None = None,
                 comprable_por_ticker: dict[str, bool] | None = None, pipeline_fresco: bool = True,
                 admisible_duro_por_ticker: dict[str, bool] | None = None,
                 memo_macro: str = "", repropuesta_fn=None, reevaluar_auditor_fn=None,
                 zonas_por_ticker: dict[str, str] | None = None,
                 clase_por_ticker: dict[str, str] | None = None,
                 falsador_dossier_por_ticker: dict[str, dict] | None = None) -> ResultadoDecision:
        hoy = hoy or date.today()
        # P0.2 (doc 91): falsador ESTRUCTURADO del dossier por ticker (fuente de verdad, no el texto libre del PM).
        fals_dossier = {t.upper(): v for t, v in (falsador_dossier_por_ticker or {}).items()}
        cartera = {t.upper(): w for t, w in cartera_actual.items() if w > 0}
        precios = {t.upper(): p for t, p in (precios or {}).items()}
        hashes = {t.upper(): h for t, h in (dossier_hash_por_ticker or {}).items()}
        verifs = {t.upper(): v for t, v in (verif_por_ticker or {}).items()}
        flags = {t.upper(): list(f) for t, f in (flags_por_ticker or {}).items()}
        ciego = {t.upper(): v for t, v in (ciego_por_ticker or {}).items()}   # F3: veredicto del Verificador ciego
        # F1/doc 85 — EL CANDADO: `comprable` = ficha VIGENTE en zona COMPRA con datos limpios (lo computa el
        # store de fichas). `pipeline_fresco` = el dead-man's-switch (si el poller no corrió, no se confía en
        # NINGUNA vigencia → fail-closed para compras). Se consulta AL MOMENTO DEL GATE, no del packet.
        # OPT-IN: None = candado apagado (backward-compat); un dict (aun vacío) = candado activo.
        comprable = (None if comprable_por_ticker is None
                     else {t.upper(): bool(v) for t, v in comprable_por_ticker.items()})
        # r10 / doc 80 §H — zona COMPRA BLANDA: `admisible_duro` (VIGENTE + datos limpios, SIN exigir COMPRA) es el
        # requisito duro; si es admisible pero NO está en COMPRA, el PM puede entrar con peso chico (el determinismo
        # limita el TAMAÑO, no prohíbe — el PM decide, el Auditor revisa). None → se deriva de comprable (sin blando).
        admis_duro = ({t.upper(): bool(v) for t, v in admisible_duro_por_ticker.items()}
                      if admisible_duro_por_ticker is not None else comprable)
        cargas = {t.upper(): c for t, c in (cargas_por_ticker or {}).items()}  # F4: cargas de factor por ticker
        # r12 #1: clase EFECTIVA por ticker para el cap duro (doc 80 §H). Preferir el dict explícito (lo arma el
        # runner desde la ficha, cubre toda la cartera); si no vino, derivar de la clasificación fresca del ciclo.
        clase_tk = {t.upper(): c for t, c in (clase_por_ticker or {}).items()}
        if not clase_tk and clasif_por_ticker:
            from backend.agentes.clasificacion import clasificacion_efectiva
            clase_tk = {t.upper(): clasificacion_efectiva(c) for t, c in clasif_por_ticker.items()}

        # operar_ahora=False → no se ejecuta nada; NO se llama al Auditor (item 6).
        if not decision.operar_ahora:
            res = ResultadoDecision(pesos_objetivo=aplicar_decision(cartera, decision.acciones),
                                    pesos_finales=dict(cartera), caja_final=caja_actual, clip="none",
                                    no_action=False, alertas=["PM no opera ahora (operar_ahora=False)"])
            self._registrar(res, decision, cartera, precios, hashes, verifs, ciclo, bull=bull_por_ticker, zonas=zonas_por_ticker, fals_dossier=fals_dossier)
            return res

        res = self._gate(decision, cartera, contexto, flags, hoy, ciego, cargas, comprable, pipeline_fresco, admis_duro, clase_tk, verifs)

        # 1d: re-propuesta UNA vez con las holguras exactas; si no hay válida, NO_ACTION sobre esos aumentos.
        if res.no_action and repropuesta_fn is not None:
            nueva = repropuesta_fn(res.holguras)
            if nueva is not None:
                res2 = self._gate(nueva, cartera, contexto, flags, hoy, ciego, cargas, comprable, pipeline_fresco, admis_duro, clase_tk, verifs)
                res, decision = res2, nueva

        # El Auditor cuestiona la decisión que pasó el gate.
        res.auditoria = self._auditar(res, decision, cartera, caja_actual, contexto, memo_macro, verifs,
                                      factores=factores_por_ticker, clasif=clasif_por_ticker)
        # doc 85 + directiva del operador: una objeción MEDIA+ del Auditor le VUELVE al PM → re-decide (puede
        # MANTENER su decisión o MODIFICARLA, por escrito). UNA sola vuelta (sin loop infinito; +1 llamada al PM).
        objs_media = [o for o in (res.auditoria.objeciones if res.auditoria else []) if o.severidad in ("media", "alta")]
        if objs_media and reevaluar_auditor_fn is not None:
            nueva = reevaluar_auditor_fn(res.auditoria.objeciones)
            if nueva is not None:
                if not nueva.operar_ahora:    # el PM, ante la objeción, decide NO operar → se RESPETA (no ejecuta nada)
                    res = ResultadoDecision(pesos_objetivo=aplicar_decision(cartera, nueva.acciones),
                                            pesos_finales=dict(cartera), caja_final=caja_actual, clip="none",
                                            no_action=False, reevaluado_por_auditor=True, auditoria=res.auditoria,
                                            alertas=["PM reevaluó tras el Auditor y decidió NO operar ahora"])
                    self._registrar(res, nueva, cartera, precios, hashes, verifs, ciclo, bull=bull_por_ticker, zonas=zonas_por_ticker, fals_dossier=fals_dossier)
                    return res
                # P0-gate-2 (triangulación núcleo): el re-gate post-Auditor DEBE usar el MISMO contexto de autorización
                # que las otras rondas — faltaba `verifs` → la re-evaluación corría sin la autoridad de verificación
                # (un FAIL podía dejar de bloquear en la 2ª vuelta). Todos los caminos aplican el mismo contexto.
                res = self._gate(nueva, cartera, contexto, flags, hoy, ciego, cargas, comprable, pipeline_fresco, admis_duro, clase_tk, verifs)
                decision = nueva
                res.reevaluado_por_auditor = True
                # re-auditar la decisión REVISADA (queda en el ledger; NO vuelve a loopear aunque objete)
                res.auditoria = self._auditar(res, decision, cartera, caja_actual, contexto, memo_macro, verifs,
                                              factores=factores_por_ticker, clasif=clasif_por_ticker)
        # ALTA en la auditoría final → demora los aumentos (como antes).
        if res.auditoria and any(o.severidad == "alta" for o in res.auditoria.objeciones):
            res.demoradas = [a.ticker.upper() for a in decision.acciones if a.accion in _AUMENTOS]
        self._registrar(res, decision, cartera, precios, hashes, verifs, ciclo, bull=bull_por_ticker, zonas=zonas_por_ticker, fals_dossier=fals_dossier)
        return res

    def _gate(self, decision: PMDecision, cartera: dict[str, float],
              contexto: dict[str, ContextoTicker], flags: dict[str, list[str]], hoy: date,
              ciego: dict[str, str] | None = None,
              cargas: dict[str, dict[str, float]] | None = None,
              comprable: dict[str, bool] | None = None, pipeline_fresco: bool = True,
              admis_duro: dict[str, bool] | None = None,
              clase_tk: dict[str, str] | None = None,
              verifs: dict[str, str] | None = None) -> ResultadoDecision:
        peso_max = float(self.ips.cfg.get("peso_max_nombre", 1.0))
        piso = float(self.ips.cfg.get("peso_min_nombre", 0.0))   # piso por posición (no stubs) — operador 2026-11-24
        cap_flag = float(self.ips.cfg.get("cap_flag_supervivencia", peso_max))
        banda = float(self.ips.cfg.get("banda_peso_existente", 0.03))
        clase_tk = clase_tk or {}      # r12 #1: clase efectiva por ticker (cap duro)
        alertas: list[str] = []
        clip_local = False

        # 1. Reducciones (siempre) y aumentos aparte.
        pesos = dict(cartera)
        aumentos: dict[str, float] = {}
        hay_reduccion = False
        for a in decision.acciones:
            tk = a.ticker.upper()
            cur = cartera.get(tk, 0.0)
            tgt = 0.0 if a.accion in ("vender", "caja") else a.peso_objetivo
            if a.accion in _REDUCCIONES or tgt < cur - 1e-9:
                pesos.pop(tk, None) if tgt <= 0 else pesos.__setitem__(tk, tgt)
                hay_reduccion = True
            elif a.accion in _AUMENTOS or tgt > cur + 1e-9:
                aumentos[tk] = tgt
        tras_red = {t: w for t, w in pesos.items() if w > 0}

        # 2. Clip de aumentos: AUTORIDAD DE VERIFICACIÓN (P0.1, doc 91) + CANDADO (F1/doc 85 + r10) +
        #    verificación ciega (F3) + admisibilidad + cap + flag.
        ciego = ciego or {}
        verifs = {t.upper(): (v or "").lower() for t, v in (verifs or {}).items()}
        admis = admis_duro if admis_duro is not None else comprable
        candado_on = comprable is not None   # opt-in: solo aplica si el caller pasó comprable_por_ticker
        if candado_on and not pipeline_fresco:   # DEAD MAN'S SWITCH: sin poller vivo no se confía en ninguna vigencia
            alertas.append("PIPELINE_CAIDO — el poller no corrió (>26h); fail-closed: NINGUNA compra/aumento se abre")
        ok: dict[str, float] = {}
        for tk, tgt in aumentos.items():
            if candado_on and not pipeline_fresco:   # dead man's switch: bloquea TODOS los aumentos
                continue
            # CANDADO DURO: sin ficha VIGENTE + datos limpios → NO se abre (ni chico). Es el requisito inequívoco.
            if candado_on and not admis.get(tk, False):
                alertas.append(f"{tk}: SIN_FICHA_VIGENTE/DATOS_SUCIOS — candado duro: no se abre (pedí deep)")
                continue
            if ciego.get(tk) == "FAIL":     # F3 (doc 83 §4): el canal ciego no reconcilió la evidencia primaria
                alertas.append(f"{tk}: verificación ciega FAIL — no confiable hasta reconciliar, NO se abre/aumenta")
                continue
            # P0.1 (doc 91) — AUTORIDAD DE VERIFICACIÓN: el veredicto del Verificador manda, el PM no lo anula.
            # FAIL → bloqueo DURO (el PM no puede tratarlo como PASS). REVIEW → se MARCA (BORJA permite actuar con
            # REVIEW pero "no terminás con una posición grande"). La apertura sin dossier ya la cubre el CANDADO.
            v = verifs.get(tk, "")
            if v == "fail":
                alertas.append(f"{tk}: Verificador FAIL — autoridad de verificación: NO se abre/aumenta (el PM no lo anula)")
                continue
            if v == "review":
                alertas.append(f"{tk}: Verificador REVIEW — entrada/aumento MARCADO (no termina en posición grande)")
            if _inadmisible(contexto.get(tk), self.ips):
                alertas.append(f"{tk}: inadmisible (market cap/ADV) — no se abre/aumenta")
                continue
            tope = peso_max
            # r12 #1 — CAP DURO por clasificación (doc 80 §H): especulativa ≤10%, watchlist 0 (no comprable).
            cap_cl = _cap_por_clase(clase_tk.get(tk), self.ips)
            if cap_cl is not None and cap_cl <= 0.0:
                alertas.append(f"{tk}: clase WATCHLIST (0%) — no comprable, aumento bloqueado")
                continue
            if cap_cl is not None and tope > cap_cl:
                if tgt > cap_cl + 1e-9:
                    alertas.append(f"{tk}: cap DURO por clase ({clase_tk.get(tk)} ≤ {cap_cl:.0%}) — "
                                   f"recortado de {tgt:.0%}")
                tope = cap_cl
            # ZONA COMPRA BLANDA (doc 80 §H): admisible pero NO en COMPRA → el PM puede entrar y sizea LIBRE bajo el
            # IPS; la entrada queda MARCADA y la revisa el Auditor + se mide aparte. SIN cap especial de zona (el cap
            # de 3% se sacó: contradecía §H y forzaba recortes que el PM no quería — era determinismo de más).
            if candado_on and not comprable.get(tk, False):
                alertas.append(f"{tk}: entrada FUERA de zona COMPRA — MARCADA (el PM justifica, el Auditor la revisa)")
            if _flag_no_resuelto(tk, flags.get(tk, []), decision.respuestas_flags):
                tope = min(tope, cap_flag)
                alertas.append(f"{tk}: flag de supervivencia no resuelto → tope {tope:.0%}")
            if tgt > tope + 1e-9:                     # clip al techo PRIMERO
                tgt, clip_local = tope, True
            # PISO por posición (operador 2026-11-24): el tamaño FINAL debe ser ≥ piso o 0 (no stubs 1-2%).
            if piso > 0 and 1e-9 < tgt < piso:
                if tope + 1e-9 >= piso:               # el techo deja llegar al piso → el PM pidió poco: subir
                    tgt, clip_local = piso, True
                    alertas.append(f"{tk}: subido al piso {piso:.0%} (mínimo por posición, no stubs)")
                else:                                 # un cap (clase/flag) fuerza bajo el piso → no se puede tener ≥piso
                    alertas.append(f"{tk}: cap {tope:.0%} < piso {piso:.0%} — no se abre (no stubs)")
                    continue
            ok[tk] = tgt

        # 3. Drift trim de existentes (banda).
        cand = {**tras_red, **ok}
        for tk, w in list(cand.items()):
            if tk not in aumentos and w > peso_max + banda + 1e-9:
                cand[tk], clip_local = peso_max, True
        cand = {t: w for t, w in cand.items() if w > 0}

        holguras: list[Violacion] = []
        caidos = False

        # 4. Agregado de GRUPO (sector/cuello): bloquea SOLO aumentos que empeoran el grupo violado (1c).
        sec_over, cue_over, holg_grp = _grupos_excedidos(cand, contexto, self.ips)
        if sec_over or cue_over:
            for tk in list(ok):
                ctx = contexto.get(tk)
                if ctx and (ctx.sector in sec_over or ctx.cuello in cue_over):
                    del ok[tk]
                    caidos = True
                    holguras += [h for h in holg_grp
                                 if (ctx.sector and h.detalle.startswith(f"sector={ctx.sector}"))
                                 or (ctx.cuello and h.detalle.startswith(f"cuello={ctx.cuello}"))]
            cand = {t: w for t, w in {**tras_red, **ok}.items() if w > 0}

        # 4bis. Agregado por FACTOR común (F4, doc 83 §3): exposición ponderada por driver (cargas 0/0.5/1) sobre
        # un cap duro → bloquea SOLO los aumentos que cargan un factor excedido (mismo patrón 1c que sector/cuello).
        cap_f = float(self.ips.cfg.get("max_por_factor", 1.0))
        if cap_f < 1.0:
            # r12 #2 — FAIL-CLOSED: un aumento SIN cargas de factor no se puede verificar (no sabés qué driver
            # carga) → no se abre/aumenta. Así un nombre no clasificado no mete exposición invisible.
            for tk in list(ok):
                if tk not in cargas:
                    alertas.append(f"{tk}: sin cargas de factor — fail-closed, no se aumenta hasta clasificar el driver")
                    del ok[tk]
                    caidos = True
            cand = {t: w for t, w in {**tras_red, **ok}.items() if w > 0}
            from backend.agentes.auditoria_cartera import factores_excedidos
            fac_over, holg_fac = factores_excedidos(cand, cargas, cap=cap_f)
            if fac_over:
                for tk in list(ok):
                    if fac_over & set((cargas.get(tk, {}) or {}).keys()):   # el aumento carga un factor excedido
                        del ok[tk]
                        caidos = True
                holguras += holg_fac
                cand = {t: w for t, w in {**tras_red, **ok}.items() if w > 0}

        # 5. Agregado GLOBAL (caja/ops-sesión/turnover-rotación/max_pos): bloquea TODOS los aumentos restantes.
        caja_cand = round(1.0 - sum(cand.values()), 6)
        ops_sesiones = self.ledger.sesiones_ops_en_semana(hoy) + (1 if (hay_reduccion or ok) else 0)
        from backend.agentes.estacionamiento import tickers_parking
        rot = _rotacion(cartera, cand, excluir=tickers_parking(self.ips.cfg))
        glob = [v for v in self.ips.validar(cand, contexto, caja=caja_cand, ops_semana=ops_sesiones,
                                            turnover=rot)
                if v.tipo == "agregada" and v.regla not in _GRUPO_REGLAS]
        if glob and ok:
            holguras += glob
            caidos = True
            ok = {}
            cand = {t: w for t, w in tras_red.items() if w > 0}
            caja_cand = round(1.0 - sum(cand.values()), 6)

        # P0.4 (doc 91) — INVARIANTE POST-TRADE: la cartera FINAL no debe quedar con stubs sub-piso (0<w<piso).
        # Nadie chequeaba el estado final (IA1+IA2): una REDUCCIÓN parcial podía dejar un stub (el piso solo se
        # aplicaba a aumentos). Se SEÑALA; NO se auto-corrige (reducir-a-stub → salida total es política de
        # atomicidad, diferida a P1). El Auditor recibe esta alerta.
        if piso > 0:
            _parking = tickers_parking(self.ips.cfg)
            _stubs = sorted(tk for tk, w in cand.items() if 1e-9 < w < piso - 1e-9 and tk not in _parking)
            if _stubs:
                alertas.append("INVARIANTE POST-TRADE: stubs sub-piso en el estado final — "
                               + ", ".join(f"{tk} {cand[tk]:.1%}" for tk in _stubs)
                               + f" (piso {piso:.0%}; no se auto-corrige, lo revisa el PM/Auditor)")

        clip = "agregada" if caidos else ("local_simple" if clip_local else "none")
        # r11 P1-4: aumentos admitidos que NO estaban en zona COMPRA (entrada fuera de zona, doc 80 §H).
        fuera_zona = sorted(tk for tk in ok if candado_on and not comprable.get(tk, False))
        res = ResultadoDecision(pesos_objetivo=aplicar_decision(cartera, decision.acciones),
                                pesos_finales=cand, caja_final=caja_cand, clip=clip, no_action=caidos,
                                alertas=alertas, holguras=holguras, entradas_fuera_de_zona=fuera_zona)
        for tk in res.pesos_finales:
            if tk in cartera and _inadmisible(contexto.get(tk), self.ips):
                res.alertas.append(f"{tk}: posición existente quedó inadmisible (market cap/ADV) — "
                                   f"ALERTA al PM, no se vende a la fuerza")
        return res

    def _auditar(self, res, decision, cartera, caja_actual, contexto, memo_macro, verifs,
                 factores=None, clasif=None):
        """Corre el Auditor sobre la decisión (NO registra, NO decide demoras — eso lo hace `procesar`).
        Devuelve el `AuditReport` (o None si no hay auditor)."""
        if self.auditor is None:
            return None
        viol = list(res.holguras)
        # análisis de cartera determinista para el Auditor (doc 70 D3): concentración por factor de tesis
        # + tesis cambiada vs entrada (contra el ledger). Factores por ticker los provee el caller (mapa).
        from backend.agentes.auditoria_cartera import (exposicion_por_factor, render_para_auditor,
                                                       tesis_cambiada)
        exp = exposicion_por_factor(res.pesos_finales, factores or {}) if factores else []
        cambiadas = tesis_cambiada(self.ledger, set(res.pesos_finales))
        cartera_analisis = render_para_auditor(exp, cambiadas)
        cartera_analisis += self._sizing_shadow(res.pesos_finales, clasif, factores)
        return self.auditor.auditar(
            decision, cartera_actual=cartera, caja_actual=caja_actual,
            memo_macro=memo_macro, verif_por_ticker=verifs, ips_violaciones=viol,
            cartera_analisis=cartera_analisis,
            controles_deterministas=list(getattr(res, "alertas", []) or []))   # P1.4: capa 1 → el auditor

    def _sizing_shadow(self, pesos: dict, clasif: dict | None, factores: dict | None) -> str:
        """D4 en modo SOMBRA (doc 74): señal de banda por clasificación + caps agregados para el Auditor. No
        gatea hasta `sizing_modo: duro`. clusters = primer factor temático del mapa (si hay)."""
        if not clasif:
            return ""
        from backend.agentes.clasificacion import analisis_sizing, render_sizing
        g = self.ips.cfg.get
        clusters = {t.upper(): (fs[0] if fs else None) for t, fs in (factores or {}).items()}
        cap_b, cap_c = float(g("cap_bucket_especulativo", 1.0)), float(g("cap_cluster_tematico", 1.0))
        an = analisis_sizing({t.upper(): w for t, w in pesos.items()},
                             {t.upper(): c for t, c in clasif.items()}, clusters,
                             bandas=g("bandas_clasificacion", {}), cap_bucket=cap_b, cap_cluster=cap_c,
                             peso_max_nombre=float(g("peso_max_nombre", 1.0)))
        return "\n\n" + render_sizing(an, g("sizing_modo", "sombra"), cap_bucket=cap_b, cap_cluster=cap_c)

    def _registrar(self, res, decision, cartera, precios, hashes, verifs, ciclo, bull=None, zonas=None,
                   fals_dossier=None) -> None:
        bull = bull or {}
        zonas = zonas or {}
        fals_dossier = fals_dossier or {}   # P0.2: falsador estructurado del dossier por ticker (fuente de verdad)
        fuera = set(getattr(res, "entradas_fuera_de_zona", []) or [])
        for i, a in enumerate(decision.acciones):
            tk = a.ticker.upper()
            resultante = res.pesos_finales.get(tk, 0.0)
            ejecutada = abs(resultante - cartera.get(tk, 0.0)) > 1e-9
            self._id_append(res, self.ledger.registrar_decision(
                a.model_copy(update={"dossier_hash": hashes.get(tk, a.dossier_hash)}),
                ciclo=ciclo, peso_resultante=resultante, ejecutada=ejecutada, clip=res.clip,
                precio=precios.get(tk), verif_veredicto=verifs.get(tk), ips_hash=self.ips.hash(),
                prompt_version=decision.meta.prompt_version, model=decision.meta.model,
                auditoria=res.auditoria if i == 0 else None, bull=bull.get(tk),
                fuera_de_zona=(tk in fuera), zona_al_entrar=zonas.get(tk),
                reevaluado=getattr(res, "reevaluado_por_auditor", False),
                falsador_dossier=fals_dossier.get(tk)))

    @staticmethod
    def _id_append(res: ResultadoDecision, did: str) -> None:
        res.decision_ids.append(did)


def _flag_no_resuelto(ticker: str, flags: list[str], respuestas) -> bool:
    if not flags:
        return False
    resueltos = {r.flag_id for r in respuestas if getattr(r, "accion", None) != "no_opera"}
    return any(f"{ticker}:{f}" not in resueltos and f not in resueltos for f in flags)

```


====================================================================================================
# Fase 1 — nada desaparece (P0 del Principio 1)
====================================================================================================


### FILE: backend/agentes/embudo.py

```python
"""Embudo de priorización (v2, doc 64 §A1) — qué filing es MATERIAL y cuándo re-analizar.

El embudo gasta por VALOR INFORMATIVO INCREMENTAL, no por existencia de un evento (doc 64). Acá vive la
materialidad DETERMINISTA de un filing (whitelist por tipo + ítem de 8-K) y la detección de "evento material
nuevo desde el último dossier", que es la que:
  (1) saltea la reutilización del cache (un dossier vigente NO puede ocultar un 8-K material — garantía al
      operador: el PM nunca decide sobre un dossier obsoleto por un evento no incorporado), y
  (2) alimenta las SenalesTriage (`tiene_evento_fuerte`, prioridad).

`señal_prioridad` ordena los candidatos (no es un OR booleano): posición-con-evento > red flag > dilución >
earnings-consumado > precio > cobertura (doc 64).
"""
from __future__ import annotations

import math
from datetime import date, datetime

# --- Whitelist de materialidad (doc 64 §A1; converge IA1+IA2) ---
# 8-K: SOLO estos ítems disparan (el resto, p.ej. 9.01 exhibits, es accesorio y NO dispara).
ITEMS_8K_MATERIALES = {
    "1.01",  # entrada en acuerdo material     "1.02",  # terminación de acuerdo material
    "2.01",  # adquisición/disposición         "2.02",  # resultados (earnings)
    "2.05",  # costos por salida/disposición   "2.06",  # deterioro material
    "3.01",  # delisting / incumplimiento      "4.01",  # cambio de auditor
    "4.02",  # no-confiabilidad de estados     "5.02",  # cambios en directorio/management
}
# Red flags (gobernanza/contabilidad): prioridad máxima.
ITEMS_8K_REDFLAG = {"4.02", "4.01", "3.01"}
# Formularios de dilución (crítico en small caps).
FORMS_DILUCION = {"S-1", "S-3", "424B5"}
# Reportes periódicos + activismo + alarmas.
FORMS_PERIODICOS = {"10-K", "10-Q", "10-K/A", "10-Q/A", "20-F", "6-K"}
FORMS_ACTIVISMO = {"SC 13D"}
FORMS_ALARMA = {"NT 10-K", "NT 10-Q"}   # retraso de reporte = red flag fuerte

_FORMS_MATERIALES = FORMS_PERIODICOS | FORMS_DILUCION | FORMS_ACTIVISMO | FORMS_ALARMA


def _items(f) -> set[str]:
    return {x.strip() for x in (getattr(f, "items", "") or "").split(",") if x.strip()}


def es_material(f) -> bool:
    """¿Este filing es material (dispara reconsiderar la empresa)? Whitelist por tipo + ítem de 8-K.
    Form 4 y demás ruido NO son materiales (el filtrado de Form 4 compra-insider vive en el caller)."""
    tipo = getattr(f, "tipo", "")
    if tipo in _FORMS_MATERIALES:
        return True
    if tipo == "8-K":
        return bool(_items(f) & ITEMS_8K_MATERIALES)
    return False


def es_red_flag(f) -> bool:
    """Red flag de gobernanza/contabilidad (prioridad máxima): 8-K 4.02/4.01/3.01 o NT 10-K/Q."""
    if getattr(f, "tipo", "") in FORMS_ALARMA:
        return True
    return getattr(f, "tipo", "") == "8-K" and bool(_items(f) & ITEMS_8K_REDFLAG)


def es_evento_fuerte(f) -> bool:
    """¿Es un EVENTO FUERTE que fuerza reconsiderar la empresa aunque NO sea posición (r4 #1a)? Red flag +
    dilución (S-1/S-3/424B5) + activismo (SC 13D) + 8-K material. Un 10-Q/10-K de RUTINA NO es fuerte por sí
    solo (suma a hechos_nuevos → materialidad del Triage); solo fuerza si el nombre es posición en cartera."""
    tipo = getattr(f, "tipo", "")
    if es_red_flag(f) or tipo in FORMS_DILUCION or tipo in FORMS_ACTIVISMO:
        return True
    return tipo == "8-K" and bool(_items(f) & ITEMS_8K_MATERIALES)


def _fecha(f) -> date | None:
    d = getattr(f, "fecha", None)
    return d.date() if isinstance(d, datetime) else (d if isinstance(d, date) else None)


def eventos_materiales_desde(filings: list, desde: date | None) -> list:
    """Filings MATERIALES con fecha > `desde` (o todos los materiales si `desde` es None → caller decide el
    cursor). Es lo que invalida la reutilización de un dossier y arma la señal de evento."""
    out = []
    for f in (filings or []):
        if not es_material(f):
            continue
        fd = _fecha(f)
        if desde is None or (fd and fd > desde):
            out.append(f)
    return out


# Umbrales de precio (doc 64 §A1): movimiento residual normalizado |z|, más bajo para posiciones.
UMBRAL_Z_NO_POSICION = 2.5
UMBRAL_Z_POSICION = 2.0
RESPALDO_ABS_PCT = 25.0            # respaldo absoluto: ±25% desde el dossier siempre es señal


def _retornos(serie: list[float]) -> list[float]:
    return [serie[i] / serie[i - 1] - 1.0 for i in range(1, len(serie)) if serie[i - 1]]


def precio_z(precio_hist: list[float] | None, *, mercado_hist: list[float] | None = None,
             n_desde_dossier: int | None = None) -> float | None:
    """Movimiento residual normalizado desde el inicio de la serie (doc 64 §A1): cuánto se movió el nombre,
    en desviaciones estándar de su propia volatilidad, descontando el mercado si se pasa `mercado_hist`.
    `z = (r_nombre − β·r_mercado) / (σ_resid · √n)`. Sin `mercado_hist` → β=0 (z crudo vol-normalizado).
    Devuelve None si no hay serie suficiente."""
    if not precio_hist or len(precio_hist) < 20 or not precio_hist[0]:
        return None
    r_tot = precio_hist[-1] / precio_hist[0] - 1.0
    rn = _retornos(precio_hist)
    beta, resid = 0.0, rn
    if mercado_hist and len(mercado_hist) == len(precio_hist):
        rm = _retornos(mercado_hist)
        var_m = sum(x * x for x in rm) / len(rm) if rm else 0.0
        if var_m > 0:
            beta = (sum(a * b for a, b in zip(rn, rm)) / len(rn)) / var_m
            resid = [a - beta * b for a, b in zip(rn, rm)]
    r_mercado_tot = (mercado_hist[-1] / mercado_hist[0] - 1.0) if (mercado_hist and mercado_hist[0]) else 0.0
    mu = sum(resid) / len(resid) if resid else 0.0
    sigma = math.sqrt(sum((x - mu) ** 2 for x in resid) / len(resid)) if resid else 0.0
    n = n_desde_dossier or len(rn)
    if sigma <= 0 or n <= 0:
        return None
    return round((r_tot - beta * r_mercado_tot) / (sigma * math.sqrt(n)), 2)


def precio_dispara(z: float | None, pct_abs: float | None, *, es_posicion: bool) -> bool:
    """¿El movimiento de precio amerita ser candidato? |z| sobre el umbral (más bajo para posiciones) O el
    respaldo absoluto (±25%)."""
    umbral = UMBRAL_Z_POSICION if es_posicion else UMBRAL_Z_NO_POSICION
    if z is not None and abs(z) >= umbral:
        return True
    return pct_abs is not None and pct_abs >= RESPALDO_ABS_PCT


# --------------------------------------------------------------------------- cobertura / bootstrap (doc 64 §A3)

def gate_invertibilidad(ctx, ips_cfg: dict) -> bool:
    """¿El nombre es INVERTIBLE bajo el IPS (market cap + ADV en rango)? No gastar $0.68 en algo que no se
    puede comprar al tamaño de posición del operador (doc 64 §A3). Sin datos → se asume invertible (el
    screening barato ya lo trajo; el gate duro real lo aplica el orquestador de decisión)."""
    mc = getattr(ctx, "market_cap", None)
    adv = getattr(ctx, "adv_usd", None)
    if mc is not None and not (float(ips_cfg.get("market_cap_min_usd", 0)) <= mc
                               <= float(ips_cfg.get("market_cap_max_usd", 1e18))):
        return False
    if adv is not None and adv < float(ips_cfg.get("adv_min_usd", 0)):
        return False
    return True


def cupo_bootstrap(semana_n: int, *, semanas_aceleradas: int = 10, cupo_inicial: int = 6,
                   cupo_regimen: int = 2) -> int:
    """Nombres nuevos a promover esta semana (doc 64 §A3): BOOTSTRAP acelerado (6/sem) las primeras ~10
    semanas para cubrir el universo, luego régimen (2/sem). `semana_n` arranca en 1."""
    return cupo_inicial if semana_n <= semanas_aceleradas else cupo_regimen


def ordenar_cobertura(nuevos: list, *, ips_cfg: dict, ctx_fn, dias_a_evento_fn=None,
                      slot_azar_cada: int = 5, rng=None) -> list:
    """Ordena los candidatos NUEVOS (nunca analizados) para la cobertura (doc 64 §A3):
    (1) gate de invertibilidad · (2) excluir los que reportan ≤10d (conviene esperar el balance) ·
    (3) orden por `prioridad_cuello` desc, desempate 10-Q reciente (implícito en el orden de entrada) ·
    (4) reservar ~1 de cada `slot_azar_cada` a un nombre AL AZAR entre los invertibles (chequeo del mapa).
    `nuevos` = tuplas (ticker, SenalesTriage, resumen). `ctx_fn(ticker)->ContextoTicker`."""
    import random
    rng = rng or random.Random(0)
    invertibles = [c for c in nuevos if gate_invertibilidad(ctx_fn(c[0]), ips_cfg)]
    elegibles = [c for c in invertibles
                 if not (dias_a_evento_fn and (dias_a_evento_fn(c[0]) or 99) <= 10)]
    por_cuello = sorted(elegibles, key=lambda c: getattr(c[1], "prioridad_cuello", 0), reverse=True)
    # Insertar un slot al azar cada `slot_azar_cada` posiciones (entre los invertibles no ya elegidos arriba).
    if por_cuello and len(por_cuello) > slot_azar_cada:
        resto = por_cuello[slot_azar_cada:]
        azar = rng.choice(resto)
        por_cuello = por_cuello[:slot_azar_cada] + [azar] + [c for c in resto if c is not azar]
    return por_cuello


# --------------------------------------------------------------------------- selección de deep (una sola fuente)

def _seleccionar_carriles(candidatos, *, invertible_fn=None, gigante_barato_fn=None,
                          cupo_gigantes: int = 0, cupo_oportunidad: int | None = None) -> dict:
    """Selección LIMPIA del doc 80 §D (r9): tenencias (siempre) + oportunidad (no-tenencias, capeado). Los
    eventos de no-tenencias NO fuerzan deep (solo mueven el score, computado aguas arriba)."""
    posiciones, oportunidad, espera, no_invertible, gig_rank = [], [], [], [], []
    for tk, s, _res in candidatos:
        if not s.es_posicion and invertible_fn is not None and not invertible_fn(tk):
            if gigante_barato_fn is not None and gigante_barato_fn(tk):
                gig_rank.append((s.precio_vs_tesis_pct if s.precio_vs_tesis_pct is not None else 0.0, tk))
            else:
                no_invertible.append((tk, "fuera de rango IPS (market cap)"))
            continue
        if s.es_posicion:
            posiciones.append((tk, "posición (evento pre/post → refresh)"))
        elif getattr(s, "forzado_oportunidad", False):
            oportunidad.append((tk, "oportunidad (top score / banca en zona)"))
        else:
            espera.append((tk, "no-tenencia sin oportunidad (el evento solo mueve el score)"))
    if cupo_oportunidad is not None and len(oportunidad) > cupo_oportunidad:
        espera += [(tk, "oportunidad sobre el cupo") for tk, _m in oportunidad[cupo_oportunidad:]]
        oportunidad = oportunidad[:cupo_oportunidad]
    gig_rank.sort(key=lambda x: x[0])
    gigantes_watch = [(tk, "gigante caído (deep → ¿barato? → ALERTA)") for _z, tk in gig_rank[:cupo_gigantes]]
    no_invertible += [(tk, "gigante caído (sobre el cupo)") for _z, tk in gig_rank[cupo_gigantes:]]
    deep = {tk for tk, _ in posiciones + oportunidad + gigantes_watch}
    # P0-A (triangulación núcleo): INVARIANTE — un nombre forzado a oportunidad NUNCA debe desaparecer: tiene que estar
    # en `deep` o en `espera` (excluido EXPLÍCITAMENTE por cupo). Antes el 2º corte lo tiraba sin registro.
    en_espera = {tk for tk, _m in espera}
    assert all(tk in deep or tk in en_espera for tk, s, _ in candidatos
               if getattr(s, "forzado_oportunidad", False)), "un forzado desapareció (ni deep ni espera)"
    return {"forzados": posiciones, "oportunidad": oportunidad, "precio": [], "pre_earnings": [],
            "promovidos": [], "gigantes_watch": gigantes_watch, "espera": espera,
            "no_invertible": no_invertible, "deep": deep}


def seleccionar_para_deep(candidatos, *, cupo: int, pre_earnings_top_n: int = 3,
                          dias_earnings: int = 10, invertible_fn=None, cupo_forzados=None,
                          gigante_barato_fn=None, cupo_gigantes: int = 0,
                          eventos_solo_posiciones: bool = False, cupo_oportunidad: int | None = None) -> dict:
    """r9 §D (doc 80): con `eventos_solo_posiciones=True` el deep queda LIMPIO —
    - **TENENCIAS** → deep siempre (eventos: pre Y post earnings, red flags; ya tienen ficha → el runner las
      rutea a REFRESH barato, no comité completo).
    - **NO-TENENCIAS** → SOLO por OPORTUNIDAD (`forzado_oportunidad`, capeado a `cupo_oportunidad`); los eventos
      de una no-tenencia **mueven su score aguas arriba, NO fuerzan deep**. Sin carril de evento/precio/
      pre-earnings para no-posiciones.
    (default False = comportamiento viejo, para compat de tests.) El filtro de admisibilidad + gigantes siguen."""
    if eventos_solo_posiciones:
        return _seleccionar_carriles(candidatos, invertible_fn=invertible_fn, gigante_barato_fn=gigante_barato_fn,
                                     cupo_gigantes=cupo_gigantes, cupo_oportunidad=cupo_oportunidad)
    """ÚNICA fuente de verdad de 'qué va a análisis profundo' — la usan el dry-run Y el runner real (así lo
    que ves en --dry-run es lo que corre). Opera sobre las `SenalesTriage` de cada candidato
    `(ticker, señal, resumen)`. Reglas (doc 64 + doc 76):
    - posición en cartera → deep SIEMPRE (monitoreo; NUNCA se la filtra por tamaño ni se la capea).
    - `invertible_fn(ticker)->bool` (doc 76): para NO-posiciones, excluye las que el IPS no puede comprar
      (market cap/ADV fuera de rango) ANTES del deep → bucket `no_invertible`. None = no filtra (tests).
    - evento fuerte → carril forzado, RANKEADO por prioridad de cuello y CAPEADO a `cupo_forzados` (doc 76:
      el carril por evento no es ilimitado; el overflow se arrastra y se ve). None = sin tope (compat).
    - precio fuerte (|z| ≥ umbral) → deep.
    - EARNINGS PRÓXIMO (≤ `dias_earnings`, no consumado): deep SOLO para los `pre_earnings_top_n` MEJORES.
    - nunca analizado sin trigger → CUPO (los `cupo` mejores por prioridad de cuello).
    - resto → espera.
    Devuelve dict con listas de (ticker, motivo) y el set `deep` de tickers a analizar."""
    forzados, precio_f, pre_earn, nuevos, espera, no_invertible = [], [], [], [], [], []
    earnings_pendientes = []   # earnings próximo, no forzado por otra vía → candidatos a pre-earnings top
    forz_rank = []             # (prioridad_cuello, ticker) de no-posiciones con evento, para rankear y capear
    gig_rank = []              # (z_precio, ticker) de gigantes que cayeron fuerte → candidatos a alerta-si-barato
    for tk, s, _res in candidatos:
        # filtro de admisibilidad del IPS: SOLO a no-posiciones (una posición se monitorea a cualquier tamaño).
        if not s.es_posicion and invertible_fn is not None and not invertible_fn(tk):
            # gigante que cayó fuerte → carril chico de "¿barato?" (el puente confirma → ALERTA, no compra; doc 76).
            if gigante_barato_fn is not None and gigante_barato_fn(tk):
                gig_rank.append((s.precio_vs_tesis_pct if s.precio_vs_tesis_pct is not None else 0.0, tk))
            else:
                no_invertible.append((tk, "fuera de rango IPS (market cap)"))
            continue
        if s.es_posicion:
            forzados.append((tk, "posición"))
        elif s.tiene_evento_fuerte:
            forz_rank.append((s.prioridad_cuello, tk))
        elif precio_dispara(s.precio_vs_tesis_pct, None, es_posicion=False):
            precio_f.append((tk, "precio"))
        elif s.dias_a_evento is not None and s.dias_a_evento <= dias_earnings:
            earnings_pendientes.append((tk, s.prioridad_cuello))
        elif s.dias_desde_dossier is None:
            nuevos.append((tk, s.prioridad_cuello))
        else:
            espera.append((tk, "sin trigger"))
    # carril forzado por evento (no-posiciones): rankea por prioridad de cuello y capea; overflow → espera (visible).
    forz_rank.sort(key=lambda x: -x[0])
    tope_f = len(forz_rank) if cupo_forzados is None else max(0, cupo_forzados)
    forzados += [(tk, "evento fuerte") for _p, tk in forz_rank[:tope_f]]
    espera += [(tk, "evento fuerte (sobre el tope, arrastrado)") for _p, tk in forz_rank[tope_f:]]
    # carril gigantes (alerta-si-barato): los que más cayeron primero, capeado a cupo_gigantes; el resto → no_inv.
    gig_rank.sort(key=lambda x: x[0])    # z más negativo (más caído) primero
    gigantes_watch = [(tk, "gigante caído (deep → ¿barato? → ALERTA)") for _z, tk in gig_rank[:cupo_gigantes]]
    no_invertible += [(tk, "gigante caído (sobre el cupo de gigantes)") for _z, tk in gig_rank[cupo_gigantes:]]
    # earnings próximo: los top-N por prioridad de cuello van pre-earnings; el resto espera el dato.
    earnings_pendientes.sort(key=lambda x: -x[1])
    for i, (tk, _p) in enumerate(earnings_pendientes):
        (pre_earn if i < pre_earnings_top_n else espera).append(
            (tk, "pre-earnings (top)" if i < pre_earnings_top_n else "espera post-earnings"))
    nuevos.sort(key=lambda x: -x[1])
    promovidos = [(tk, "cupo") for tk, _ in nuevos[:cupo]]
    espera += [(tk, "nunca analizado en espera") for tk, _ in nuevos[cupo:]]
    deep = {tk for tk, _ in forzados + precio_f + pre_earn + promovidos + gigantes_watch}
    return {"forzados": forzados, "precio": precio_f, "pre_earnings": pre_earn,
            "promovidos": promovidos, "gigantes_watch": gigantes_watch, "espera": espera,
            "no_invertible": no_invertible, "deep": deep}


# Orden de prioridad del candidato (doc 64 §A1; menor = más prioritario). No es un OR: es una cola ordenada.
PRIORIDAD = {
    "posicion_con_evento": 0,
    "red_flag": 1,
    "dilucion": 2,
    "earnings_consumado": 3,
    "precio": 4,
    "cobertura": 5,
    "sin_trigger": 9,
}


def clasificar_candidato(*, es_posicion: bool, eventos_materiales: list, z_precio: float | None = None,
                         precio_vs_pct: float | None = None, dias_a_evento: int | None = None,
                         diferir_dias: int = 10) -> tuple[str, int]:
    """Clasifica el candidato en su nivel de prioridad (doc 64 §A1). `eventos_materiales` ya filtrado por el
    cursor. Devuelve (motivo, prioridad). `sin_trigger`/`diferido` = no amerita deep ahora.

    Earnings DIFERIDO (doc 64): una NO-posición con earnings dentro de `diferir_dias` no dispara deep — se
    espera al evento consumado (el 10-Q/8-K-2.02 posterior) para no pagar un análisis que el balance deja
    obsoleto. El earnings YA publicado (en `eventos_materiales`) sí dispara."""
    red = any(es_red_flag(f) for f in eventos_materiales)
    dil = any(getattr(f, "tipo", "") in FORMS_DILUCION for f in eventos_materiales)
    earn = any(getattr(f, "tipo", "") == "8-K" and "2.02" in _items(f) for f in eventos_materiales) \
        or any(getattr(f, "tipo", "") in ("10-Q", "10-K") for f in eventos_materiales)
    precio_fuerte = precio_dispara(z_precio, precio_vs_pct, es_posicion=es_posicion)

    if es_posicion and eventos_materiales:
        return "posicion_con_evento", PRIORIDAD["posicion_con_evento"]
    if red:
        return "red_flag", PRIORIDAD["red_flag"]
    if dil:
        return "dilucion", PRIORIDAD["dilucion"]
    if earn:
        return "earnings_consumado", PRIORIDAD["earnings_consumado"]
    # earnings PRÓXIMO (no consumado) en una no-posición → diferir (no gastar un deep que el balance invalida)
    if not es_posicion and dias_a_evento is not None and dias_a_evento <= diferir_dias:
        return "diferido", PRIORIDAD["sin_trigger"]
    if precio_fuerte:
        return "precio", PRIORIDAD["precio"]
    return "sin_trigger", PRIORIDAD["sin_trigger"]


# --------------------------------------------------------------------------- señal de valor (r7 §3, doc 78)
# La valuación PRIORIZA: lo barato respecto de lo contratado+facturado, DENTRO de su cuello, sube en la fila.
# Determinista, API-free: consume las métricas de la lente (fuente_valuacion) ya calculadas por nombre.

def ratio_valor(metricas: dict) -> float | None:
    """EV / (valor contratado ajustado + revenue). MENOR = más barato. `metricas` = {metric: value|None} del
    pack (enterprise_value, valor_contratado_ajustado, revenue). None si no hay EV o el denominador es ≤ 0
    (pre-revenue SIN backlog contratado = opción pura → NO se le exige valuación, r7 §6)."""
    ev = metricas.get("enterprise_value")
    if ev is None:
        return None
    denom = (metricas.get("valor_contratado_ajustado") or 0.0) + (metricas.get("revenue") or 0.0)
    if denom <= 0:
        return None
    return round(ev / denom, 4)


def percentiles_valor_por_cuello(ratios: dict[str, float | None],
                                 cuellos: dict[str, str | None]) -> dict[str, float | None]:
    """Percentil de valor de cada nombre DENTRO de su cuello: 1.0 = el más barato del cuello, 0.0 = el más
    caro. None si el nombre no tiene ratio o su cuello tiene <2 nombres comparables (no hay con qué rankear)."""
    from collections import defaultdict
    grupos: dict[str, list[tuple[str, float]]] = defaultdict(list)
    for tk, r in ratios.items():
        c = cuellos.get(tk)
        if r is not None and c:
            grupos[c].append((tk, r))
    out: dict[str, float | None] = {tk: None for tk in ratios}
    for items in grupos.values():
        if len(items) < 2:
            continue
        ordenado = sorted(items, key=lambda x: x[1])      # ascendente: más barato primero
        n = len(ordenado)
        for i, (tk, _r) in enumerate(ordenado):
            out[tk] = round(1 - i / (n - 1), 3)            # i=0 (más barato) → 1.0
    return out


def top_por_valor(ratios: dict[str, float | None], cuellos: dict[str, str | None],
                  metricas_por_tk: dict[str, dict], n: int = 15) -> list[dict]:
    """Top-N más baratos por valor dentro de su cuello (para el reporte del dry-run, r7 §8). Ordena por
    percentil desc (más barato primero), con el ratio y las métricas crudas para leer el porqué."""
    pct = percentiles_valor_por_cuello(ratios, cuellos)
    filas = [{"ticker": tk, "cuello": cuellos.get(tk), "percentil_valor": pct.get(tk),
              "ratio_valor": ratios.get(tk), "ev": metricas_por_tk.get(tk, {}).get("enterprise_value"),
              "revenue": metricas_por_tk.get(tk, {}).get("revenue"),
              "valor_contratado": metricas_por_tk.get(tk, {}).get("valor_contratado_ajustado")}
             for tk in ratios if pct.get(tk) is not None]
    filas.sort(key=lambda f: -(f["percentil_valor"] or 0.0))
    return filas[:n]

```


### FILE: backend/agentes/poller.py

```python
"""Poller de filings (doc 85 F1) — el corazón del "vigilar". Núcleo PURO (inyectable); el ops hace la red.

Para los nombres vigilados (posiciones + banca), trae filings recientes, los clasifica (event_monitor) y:
- un filing REVISION/periódico POSTERIOR a lo que vio la tesis → marca la ficha EN_REVISION (invalida vigencia);
- junta los eventos materiales (DURO/REVISION/DILUCION) como ALERTAS para el PM.
Marca su corrida en pipeline_estado (el dead-man's-switch). NO llama a LLM.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date

from backend.agentes.event_monitor import EventoClasificado, clasificar_filings


@dataclass
class ResultadoPoll:
    eventos: list[EventoClasificado] = field(default_factory=list)   # materiales (no IGNORAR), por nombre
    en_revision: list[str] = field(default_factory=list)            # tickers que pasaron a EN_REVISION
    duros: list[EventoClasificado] = field(default_factory=list)    # tier DURO (→ regla de salida, F2)
    consultados: int = 0            # fichas que se intentaron pollear
    errores: int = 0               # descargas que fallaron (filings_fn lanzó) — F5: distinguir 'vacío' de 'EDGAR caído'

    def cobertura_ok(self, *, umbral: float = 0.95) -> bool:
        """F5 (2ª IA): ¿se resolvió ≥`umbral` de los tickers? El dead-man's switch solo debe marcar 'fresco' si el
        poller VIO algo — si EDGAR estuvo caído/limitando, `get_recent_filings` devuelve [] y parecería 'sin eventos',
        dejando el candado abierto sobre datos viejos. Con 0 fichas, no hay nada que vigilar → True (no bloquea)."""
        if self.consultados == 0:
            return True
        return (self.consultados - self.errores) / self.consultados >= umbral


def _fecha_de(e: EventoClasificado) -> date | None:
    try:
        return date.fromisoformat(e.fecha) if e.fecha else None
    except Exception:  # noqa: BLE001
        return None


def pollear(fichas: dict, *, filings_fn, hoy: date | None = None) -> ResultadoPoll:
    """Núcleo puro. `fichas` = ticker→Ficha. `filings_fn(ticker)` → lista de filings recientes (inyectable).
    Marca EN_REVISION las fichas con un evento REVISION/periódico POSTERIOR a `conocido_hasta`/`visto_hasta`.
    NO guarda (el caller persiste); muta `ficha.estado` in-place para que el store lo escriba."""
    hoy = hoy or date.today()
    res = ResultadoPoll()
    for tk, f in (fichas or {}).items():
        res.consultados += 1
        try:
            filings = filings_fn(tk)                 # F5: un fallo de descarga LANZA → se cuenta como error (no 'vacío')
        except Exception:  # noqa: BLE001 — EDGAR caído / rate-limit → NO es 'sin eventos'; baja la cobertura
            res.errores += 1
            continue
        eventos = clasificar_filings(tk, filings)
        if not eventos:
            continue
        res.eventos.extend(eventos)
        res.duros.extend([e for e in eventos if e.tier == "DURO"])
        # vigencia: un REVISION posterior a lo que vio la tesis → EN_REVISION (si ya no está VENCIDA/ROTA).
        # REFERENCIA = max(conocido_hasta, fecha_deep): un re-deep (fecha_deep=hoy) frena el loop de un 8-K viejo
        # entre dos 10-Q (triangulación 2ª IA, F1). También da referencia a extranjeros sin XBRL (conocido_hasta=None).
        ref = max(getattr(f, "conocido_hasta", None) or "", getattr(f, "fecha_deep", None) or "")
        # F4 (2ª IA): DILUCION cuenta igual que REVISION — un 424B/ATM/S-3 entre dos 10-Q deja el share count viejo y
        # la zona COMPRA artificialmente barata → EN_REVISION cierra el candado hasta re-deepear con acciones frescas.
        recientes = [e for e in eventos if e.tier in ("REVISION", "DILUCION")
                     and (_fecha_de(e) is None or not ref or (e.fecha or "") > ref)]
        if recientes and getattr(f, "estado", None) == "VIGENTE":
            f.estado = "EN_REVISION"
            res.en_revision.append(tk.upper())
    return res


_CLASE_RANK = {"core": 3, "satelite": 2, "especulativa": 1, "watchlist": 0}


def prioridad_revalidacion(f) -> tuple:
    """Prioridad de revalidación (triangulación: el presupuesto limitado va primero a lo que PODRÍA comprarse, no a
    lo más viejo). Mayor = antes. Orden: (1) CLASE (core>satelite>espec>watchlist), (2) CERCANÍA a la zona de compra
    (dist_a_compra chica/negativa = cerca de comprable), (3) antigüedad de la tesis como desempate (más vieja antes)."""
    clase = _CLASE_RANK.get((getattr(f, "clase_d4", None) or "").lower(), 0)
    lat = getattr(f, "latido", None)
    dist = getattr(lat, "dist_a_compra", None) if lat else None
    cercania = -abs(dist) if dist is not None else -9e9   # cerca de la zona (dist≈0) → más alta; sin dato → la más baja
    antiguedad = getattr(f, "fecha_deep", None) or getattr(f, "conocido_hasta", None) or ""
    return (clase, cercania, "" if antiguedad == "" else _neg_fecha(antiguedad))


def _neg_fecha(fecha_iso: str):
    """Para ordenar 'más vieja primero' dentro del mismo nivel de prioridad (fecha menor = más prioritaria)."""
    return tuple(-int(x) for x in fecha_iso[:10].replace("-", " ").split() if x.isdigit())


def revalidaciones_a_encolar(fichas, *, posiciones, cap: int = 3) -> list[str]:
    """Qué NO-tenencias mandar a REVALIDACIÓN (delta-deep barato). Por ESTADO (F1): TODA no-tenencia EN_REVISION, no
    solo las de esta llamada → cacha las trabadas; el dedup de la cola evita duplicados. Hasta `cap` por corrida,
    ordenadas por PRIORIDAD (clase × cercanía a zona; antigüedad desempata) — la obligación de las que no entran
    PERSISTE (siguen EN_REVISION → el ciclo siguiente las toma). `fichas` = {ticker: Ficha}. Tenencias → la salida."""
    pos = {t.upper() for t in (posiciones or set())}
    cand = [(tk.upper(), prioridad_revalidacion(f))
            for tk, f in (fichas or {}).items()
            if tk.upper() not in pos and getattr(f, "estado", None) == "EN_REVISION"]
    cand.sort(key=lambda x: x[1], reverse=True)   # mayor prioridad primero
    return [tk for tk, _ in cand[:max(0, cap)]]


def _es_extranjero(ticker: str) -> bool:
    """Heurística: ticker con punto (mercado no-US) o numérico → sin filings SEC → el poller por EVENTO no lo alcanza."""
    t = (ticker or "").upper()
    return ("." in t) or t[:1].isdigit()


def revalidaciones_por_tiempo(fichas, *, posiciones, hoy, dias: int = 30, cap: int = 2) -> list[str]:
    """TTL para los nombres que el poller por EVENTO NO puede ver (EXTRANJEROS sin filings SEC): una ficha VIGENTE
    no-tenencia cuya evidencia (`conocido_hasta`) tiene más de `dias` → revalidar por tiempo. Auditoría 2026-11-27:
    sin esto la ficha de un extranjero nunca se refresca (su vigencia es por evento, y el evento es un filing SEC que
    no existe). ~42% de las altas del operador son extranjeras. Las US las cubre el poller por evento."""
    pos = {t.upper() for t in (posiciones or set())}
    try:
        hoy_d = hoy if hasattr(hoy, "year") else date.fromisoformat(str(hoy)[:10])
    except Exception:  # noqa: BLE001
        return []
    # REFERENCIA = fecha_deep (NO conocido_hasta, que es None en extranjeros → loop eterno sobre los mismos 2, F2 2ª IA).
    cand: list[tuple[str, str]] = []
    for tk, f in (fichas or {}).items():
        tku = tk.upper()
        if tku in pos or not _es_extranjero(tku) or getattr(f, "estado", None) != "VIGENTE":
            continue
        ref = getattr(f, "fecha_deep", None) or getattr(f, "conocido_hasta", None)
        try:
            viejo = ref is None or (hoy_d - date.fromisoformat(str(ref)[:10])).days >= dias
        except Exception:  # noqa: BLE001 — fecha ilegible → tratar como vieja
            viejo = True
        if viejo:
            cand.append((tku, ref or ""))
    cand.sort(key=lambda x: x[1])                 # ROTA por el más viejo (fecha_deep menor) primero
    return [tk for tk, _ in cand[:max(0, cap)]]

```


====================================================================================================
# Fase 1 — presupuesto global duro (P0 del Principio 3)
====================================================================================================


### FILE: backend/agentes/base.py

```python
"""Agent base — transporte + costo + salida estructurada + ScriptedLLM (v2 Fase 3, doc 54 §4.8).

Reusa `services.llm._get_client()` como transporte. Los agentes SIN web (Triage/Bear/Verificador) usan
`output_config.format` (structured outputs). El cliente es INYECTABLE → `ScriptedLLM` para tests sin API.

Tabla de precios propia (la de llm.py es vieja, sin 5.5). Cache-read por modelo según doc 54: 5% en
Opus/Sonnet 5.5, 10% en Haiku 5.5 (si se hardcodea 5% se subestima Haiku).
"""
from __future__ import annotations

import json
import logging
from dataclasses import dataclass, field
from typing import Any

from pydantic import BaseModel

from backend.agentes.schemas import AgentMeta

_log = logging.getLogger("agentes.base")


def _persistir_costo(meta: AgentMeta) -> None:
    """Registra una invocación de agente en `llm_calls` (para /costos + presupuesto mensual). Fail-silent.
    Solo se llama con el cliente REAL (no en tests con ScriptedLLM) — ver Agente._log_costo."""
    try:
        from backend.database import session_scope
        from backend.models import LLMCall
        with session_scope() as s:
            s.add(LLMCall(agent=meta.agent, model=meta.model, tokens_input=meta.input_tokens,
                          tokens_output=meta.output_tokens, web_searches=meta.web_searches,
                          cost_usd=meta.cost_usd,
                          metadata_json={"prompt_version": meta.prompt_version}))
    except Exception as e:  # noqa: BLE001 — el tracking no debe tumbar al agente
        _log.warning("no pude registrar costo del agente %s: %s", meta.agent, e)
        # P0 presupuesto (triangulación): un registro fallido NO debe hacer subestimar el gasto → cuenta en memoria.
        try:
            from backend.agentes.presupuesto import registrar_gasto_no_persistido
            registrar_gasto_no_persistido(meta.cost_usd)
        except Exception:  # noqa: BLE001
            pass


class PresupuestoAgotado(RuntimeError):
    """Se alcanzó el TOPE GLOBAL del mes — no se autoriza una nueva llamada LLM (backstop del presupuesto)."""


# Cap del mes cacheado (se lee del IPS una vez; evita leer el yaml en cada llamada del hot-path).
_CAP_MES_CACHE: float | None = None


def _cap_mes() -> float:
    global _CAP_MES_CACHE
    if _CAP_MES_CACHE is None:
        try:
            from backend.agentes.ips import IPS
            _CAP_MES_CACHE = float(IPS.cargar().cfg.get("presupuesto_usd_mes", 100.0))
        except Exception:  # noqa: BLE001
            _CAP_MES_CACHE = 100.0
    return _CAP_MES_CACHE


def _gate_presupuesto(agente: str) -> None:
    """BACKSTOP global (P0 triangulación): antes de CUALQUIER llamada LLM real, si el mes ya alcanzó el tope → aborta.
    Fail-closed: si no se puede leer el gasto, NO se gasta. Solo con cliente real (el caller lo decide)."""
    from datetime import date

    from backend.agentes.presupuesto import gastado_mes_usd, hay_margen_mes
    if not hay_margen_mes(cap_mes=_cap_mes(), gastado_mes=gastado_mes_usd(date.today())):
        raise PresupuestoAgotado(
            f"{agente}: tope global del mes alcanzado (${_cap_mes():.0f}) — no se autoriza la llamada")

# Precios base por 1M tokens + % de cache_read por modelo (doc 54 §4).
PRECIOS: dict[str, dict[str, float]] = {
    "claude-opus-5-5":   {"input": 4.0,  "output": 20.0, "cache_read_pct": 0.05},
    "claude-sonnet-5-5": {"input": 2.0,  "output": 10.0, "cache_read_pct": 0.05},
    "claude-haiku-5-5":  {"input": 0.10, "output": 0.50, "cache_read_pct": 0.10},
    "claude-fable-5-1":  {"input": 10.0, "output": 50.0, "cache_read_pct": 0.025},
}
WEB_SEARCH_USD = 0.01


def _u(usage, attr: str) -> int:
    return int(getattr(usage, attr, 0) or 0)


def costo_usd(model: str, usage: Any) -> float:
    """Costo en USD de una respuesta a partir del `usage` real (no estimado) — alimenta el ledger."""
    p = PRECIOS.get(model) or PRECIOS["claude-opus-5-5"]
    stu = getattr(usage, "server_tool_use", None)
    searches = int(getattr(stu, "web_search_requests", 0) or 0) if stu else 0
    c = _u(usage, "input_tokens") / 1e6 * p["input"]
    c += _u(usage, "output_tokens") / 1e6 * p["output"]
    c += _u(usage, "cache_read_input_tokens") / 1e6 * (p["input"] * p["cache_read_pct"])
    c += _u(usage, "cache_creation_input_tokens") / 1e6 * (p["input"] * 1.25)   # cache-write 5m ≈ 1.25x
    c += searches * WEB_SEARCH_USD
    return round(c, 6)


def _primer_texto(resp: Any) -> str:
    for b in resp.content:
        if getattr(b, "type", None) == "text":
            return b.text
    return ""


def construir_meta(agente: str, prompt_version: str, resp: Any) -> AgentMeta:
    u = resp.usage
    stu = getattr(u, "server_tool_use", None)
    return AgentMeta(
        agent=agente, prompt_version=prompt_version, model=getattr(resp, "model", "?"),
        cost_usd=costo_usd(getattr(resp, "model", ""), u),
        input_tokens=_u(u, "input_tokens"), output_tokens=_u(u, "output_tokens"),
        web_searches=(int(getattr(stu, "web_search_requests", 0) or 0) if stu else 0),
    )


def _buscar_tool_use(resp: Any, nombre: str) -> Any | None:
    for b in resp.content:
        if getattr(b, "type", None) == "tool_use" and getattr(b, "name", None) == nombre:
            return b
    return None


def _urls_de(resp: Any) -> list[str]:
    """URLs que trajo web_search en esta respuesta (procedencia para el Verificador)."""
    urls: list[str] = []
    for b in resp.content:
        if getattr(b, "type", None) == "web_search_tool_result":
            for item in (getattr(b, "content", None) or []):
                u = getattr(item, "url", None)
                if u:
                    urls.append(u)
    return urls


class Agente:
    """Transporte de un agente: una llamada LLM con salida estructurada → (payload dict, AgentMeta).

    El cliente es inyectable (ScriptedLLM en tests). El schema del payload lo provee cada agente
    (strict-compliant: additionalProperties False + todo required con centinelas; sin campo 'razonamiento'
    — riesgo reasoning_extraction). La `meta` NO la produce el LLM; se computa del `usage` real.
    """

    def __init__(self, nombre: str, prompt_version: str, model: str, *, cliente: Any | None = None):
        self.nombre = nombre
        self.prompt_version = prompt_version
        self.model = model
        self._cliente = cliente

    def _cli(self) -> Any:
        if self._cliente is not None:
            return self._cliente
        from backend.services.llm import _get_client
        return _get_client()

    def estructurado(self, *, system: str, user: str, payload_schema: dict,
                     max_tokens: int = 1024) -> tuple[dict, AgentMeta]:
        if self._cliente is None:            # solo con cliente real: el backstop del tope global del mes
            _gate_presupuesto(self.nombre)
        resp = self._cli().messages.create(
            model=self.model, max_tokens=max_tokens, system=system,
            messages=[{"role": "user", "content": user}],
            output_config={"format": {"type": "json_schema", "schema": payload_schema}},
        )
        meta = construir_meta(self.nombre, self.prompt_version, resp)
        self._log_costo(meta)
        try:
            payload = json.loads(_primer_texto(resp))
        except json.JSONDecodeError as e:   # salida truncada (p.ej. max_tokens) → no tumbar el ciclo
            _log.warning("%s: salida JSON inválida/truncada (%s) → payload vacío", self.nombre, e)
            payload = {}
        return payload, meta

    def agentico(self, *, system: str, user: str, tools: list, emisor: str,
                 max_tokens: int = 8192, max_nudges: int = 1) -> tuple[dict | None, list[str], AgentMeta]:
        """Loop agéntico (Analista/Bear): corre el LLM con web_search + un tool cliente `emisor` (strict).
        Maneja `pause_turn` (reenvía el turno pausado sin cambios), reintenta UNA vez si termina sin emitir
        (no se puede forzar tool_choice con thinking always-on), y junta las URLs de web_search (procedencia).
        Devuelve (input del tool emisor | None, fuentes_urls, meta acumulada de TODO el loop)."""
        cli = self._cli()
        messages: list[dict] = [{"role": "user", "content": user}]
        acc = {"in": 0, "out": 0, "searches": 0, "cost": 0.0, "model": self.model}
        fuentes: list[str] = []
        nudges = 0
        while True:
            if self._cliente is None:        # backstop en CADA vuelta del loop agéntico (varias llamadas)
                _gate_presupuesto(self.nombre)
            resp = cli.messages.create(model=self.model, max_tokens=max_tokens, system=system,
                                       messages=messages, tools=tools)
            u = resp.usage
            stu = getattr(u, "server_tool_use", None)
            acc["in"] += _u(u, "input_tokens"); acc["out"] += _u(u, "output_tokens")
            acc["searches"] += int(getattr(stu, "web_search_requests", 0) or 0) if stu else 0
            acc["cost"] += costo_usd(getattr(resp, "model", self.model), u)
            acc["model"] = getattr(resp, "model", self.model)
            fuentes.extend(_urls_de(resp))

            tu = _buscar_tool_use(resp, emisor)
            if tu is not None:
                return tu.input, list(dict.fromkeys(fuentes)), self._meta_acc(acc)
            if getattr(resp, "stop_reason", None) == "pause_turn":
                messages.append({"role": "assistant", "content": resp.content})
                continue
            if nudges < max_nudges:                       # terminó sin emitir → empujón (cache-hit, barato)
                messages.append({"role": "assistant", "content": resp.content})
                messages.append({"role": "user",
                                 "content": f"Emití el dossier ahora llamando a la tool {emisor}."})
                nudges += 1
                continue
            return None, list(dict.fromkeys(fuentes)), self._meta_acc(acc)

    def conversacion_tools(self, *, system: str, user: str, tools: list, emisor: str,
                           manejadores: dict, max_tokens: int = 4096,
                           max_nudges: int = 1) -> tuple[dict | None, AgentMeta]:
        """Loop con tools CLIENTE (sin web): cuando el LLM llama a una tool de `manejadores` (nombre→fn(dict)->str)
        se ejecuta y se le devuelve el resultado como `tool_result`; cuando llama a `emisor` se devuelve su input.
        Responde a TODOS los tool_use del turno (lo exige la API). Maneja pause_turn y empuja si no emite.
        Devuelve (input del emisor | None, meta acumulada). Usado por el PM (IPS como dry-run)."""
        cli = self._cli()
        messages: list[dict] = [{"role": "user", "content": user}]
        acc = {"in": 0, "out": 0, "searches": 0, "cost": 0.0, "model": self.model}
        nudges = 0
        while True:
            if self._cliente is None:        # backstop en cada vuelta
                _gate_presupuesto(self.nombre)
            resp = cli.messages.create(model=self.model, max_tokens=max_tokens, system=system,
                                       messages=messages, tools=tools)
            u = resp.usage
            acc["in"] += _u(u, "input_tokens"); acc["out"] += _u(u, "output_tokens")
            acc["cost"] += costo_usd(getattr(resp, "model", self.model), u)
            acc["model"] = getattr(resp, "model", self.model)

            usos = [b for b in resp.content
                    if getattr(b, "type", None) == "tool_use"]
            emit = next((b for b in usos if getattr(b, "name", None) == emisor), None)
            if emit is not None:
                return emit.input, self._meta_acc(acc)
            if getattr(resp, "stop_reason", None) == "pause_turn":
                messages.append({"role": "assistant", "content": resp.content})
                continue
            if usos:                                   # tools cliente → ejecutar y devolver resultados
                messages.append({"role": "assistant", "content": resp.content})
                resultados = []
                for b in usos:
                    fn = manejadores.get(getattr(b, "name", ""))
                    salida = fn(b.input) if fn else f"tool desconocida: {getattr(b, 'name', '?')}"
                    resultados.append({"type": "tool_result", "tool_use_id": b.id, "content": salida})
                messages.append({"role": "user", "content": resultados})
                continue
            if nudges < max_nudges:                     # terminó sin emitir → empujón
                messages.append({"role": "assistant", "content": resp.content})
                messages.append({"role": "user",
                                 "content": f"Emití la decisión ahora llamando a la tool {emisor}."})
                nudges += 1
                continue
            return None, self._meta_acc(acc)

    def _meta_acc(self, acc: dict) -> AgentMeta:
        meta = AgentMeta(agent=self.nombre, prompt_version=self.prompt_version, model=acc["model"],
                         cost_usd=round(acc["cost"], 6), input_tokens=acc["in"],
                         output_tokens=acc["out"], web_searches=acc["searches"])
        self._log_costo(meta)
        return meta

    def _log_costo(self, meta: AgentMeta) -> None:
        """Registra el costo en llm_calls SOLO con el cliente real (self._cliente is None → usa _get_client).
        Con ScriptedLLM inyectado (tests) no toca la DB."""
        if self._cliente is None:
            _persistir_costo(meta)


# --------------------------------------------------------------------------- ScriptedLLM (tests)

@dataclass
class FakeUsage:
    input_tokens: int = 0
    output_tokens: int = 0
    cache_read_input_tokens: int = 0
    cache_creation_input_tokens: int = 0
    server_tool_use: Any = None


@dataclass
class _TextBlock:
    text: str
    type: str = "text"


@dataclass
class _ToolUseBlock:
    name: str
    input: dict
    id: str = "tu_1"
    type: str = "tool_use"


@dataclass
class _WSItem:
    url: str
    title: str = ""
    type: str = "web_search_result"


@dataclass
class _WSResultBlock:
    content: list
    type: str = "web_search_tool_result"


@dataclass
class _FakeResp:
    content: list
    model: str
    usage: FakeUsage
    stop_reason: str = "end_turn"


def resp_texto(texto: str, usage: FakeUsage, model: str = "fake") -> _FakeResp:
    return _FakeResp(content=[_TextBlock(texto)], model=model, usage=usage, stop_reason="end_turn")


def resp_tool(nombre: str, entrada: dict, usage: FakeUsage, *, urls: list[str] | None = None,
              model: str = "fake") -> _FakeResp:
    """Respuesta que EMITE el tool `nombre` (stop_reason tool_use), opcionalmente con URLs de búsqueda."""
    content: list = []
    if urls:
        content.append(_WSResultBlock(content=[_WSItem(url=u) for u in urls]))
    content.append(_ToolUseBlock(name=nombre, input=entrada))
    return _FakeResp(content=content, model=model, usage=usage, stop_reason="tool_use")


def resp_sin_emitir(usage: FakeUsage, *, urls: list[str] | None = None, model: str = "fake",
                    stop_reason: str = "end_turn") -> _FakeResp:
    """Respuesta que NO emite el tool (para probar el nudge / pause_turn)."""
    content: list = []
    if urls:
        content.append(_WSResultBlock(content=[_WSItem(url=u) for u in urls]))
    content.append(_TextBlock("..."))
    return _FakeResp(content=content, model=model, usage=usage, stop_reason=stop_reason)


class ScriptedLLM:
    """Fake de `anthropic.Anthropic` para tests sin API. Se le pasa una cola de respuestas; cada una es
    un `_FakeResp` (usar `resp_tool`/`resp_texto`/`resp_sin_emitir`) o un `(texto, FakeUsage)` (atajo texto).
    Cada `messages.create(...)` devuelve la siguiente y registra los kwargs en `.llamadas`."""

    def __init__(self, respuestas: list):
        self._q = list(respuestas)
        self.llamadas: list[dict] = []

    @property
    def messages(self):  # noqa: D401 — imita client.messages
        return self

    def create(self, **kwargs) -> _FakeResp:
        self.llamadas.append(kwargs)
        if not self._q:
            raise AssertionError("ScriptedLLM sin respuestas en cola")
        item = self._q.pop(0)
        if isinstance(item, _FakeResp):
            return item
        texto, usage = item                      # atajo (texto, usage)
        return _FakeResp(content=[_TextBlock(texto)], model=kwargs.get("model", "fake"), usage=usage)

```


### FILE: backend/agentes/presupuesto.py

```python
"""Ledger de presupuesto en USD (v2 Fase 3, doc 54 §4.6) — el freno duro del comité.

Diseño convergido (IA2): `task_budget` NO es tope → el control vive acá, en el orquestador.
- **sobre semanal** (~$9 de los $40/mes) con **reserva 20-25% para eventos** (el trabajo agendado solo
  puede usar el resto; los eventos pueden tocar la reserva).
- **reserva de peor-caso ANTES de cada llamada** (output×max_tokens + web×$0.01 + input estimado), se
  libera la diferencia al confirmar con el costo real. Así un loop largo no se pasa del límite.
- **escalera de degradación** por nivel consumido: 70% restringido (baja max_uses, solo posiciones/eventos),
  90% solo reutilización, 100% corte.
"""
from __future__ import annotations

import logging
from dataclasses import dataclass
from datetime import date, datetime

from backend.agentes.base import PRECIOS

_plog = logging.getLogger("agentes.presupuesto")


def peor_caso_usd(model: str, *, max_tokens: int, max_uses: int, input_estimado: int) -> float:
    """Costo de peor caso de una llamada (para reservar antes de ejecutar)."""
    p = PRECIOS.get(model) or PRECIOS["claude-opus-5-5"]
    return round(input_estimado / 1e6 * p["input"]
                 + max_tokens / 1e6 * p["output"]
                 + max_uses * 0.01, 6)


@dataclass
class LedgerPresupuesto:
    sobre_semanal: float                 # ritmo agendado de la corrida (ej. presupuesto_mes / semanas restantes)
    reserva_eventos_pct: float = 0.22     # 20-25% reservado para eventos tardíos
    gastado: float = 0.0                  # costo real confirmado
    reservado: float = 0.0                # peor-caso de llamadas en vuelo
    tope_evento_usd: float | None = None  # tope para EVENTOS (ej. todo lo que queda del mes); None = sobre
    modo_forzado: str | None = None       # si está, modo() lo devuelve (fail-closed → "solo_reuso")

    def _tope(self, para_evento: bool) -> float:
        # el trabajo AGENDADO accede a (1 - reserva) del sobre; los EVENTOS pueden tocar `tope_evento_usd`
        # (todo el resto del mes) o el sobre completo si no se fijó.
        if para_evento:
            return self.tope_evento_usd if self.tope_evento_usd is not None else self.sobre_semanal
        return self.sobre_semanal * (1 - self.reserva_eventos_pct)

    def disponible(self, *, para_evento: bool = False) -> float:
        return round(self._tope(para_evento) - self.gastado - self.reservado, 6)

    def nivel(self) -> float:
        """Fracción del sobre consumida (gastado + reservado). 0..1+."""
        return (self.gastado + self.reservado) / self.sobre_semanal if self.sobre_semanal > 0 else 1.0

    def modo(self) -> str:
        if self.modo_forzado:
            return self.modo_forzado
        n = self.nivel()
        if n >= 1.0:
            return "corte"          # 100%: no más llamadas
        if n >= 0.9:
            return "solo_reuso"     # 90%: solo dossiers reutilizados
        if n >= 0.7:
            return "restringido"    # 70%: baja max_uses, solo posiciones/eventos
        return "normal"

    def reservar(self, peor_caso: float, *, para_evento: bool = False) -> bool:
        """Autoriza una llamada reservando su peor-caso. False si no hay margen (no reserva)."""
        if peor_caso <= self.disponible(para_evento=para_evento):
            self.reservado += peor_caso
            return True
        return False

    def confirmar(self, peor_caso: float, real: float) -> None:
        """Libera la reserva de peor-caso y contabiliza el costo REAL."""
        self.reservado = max(0.0, round(self.reservado - peor_caso, 6))
        self.gastado = round(self.gastado + real, 6)


# --------------------------------------------------------------------------- presupuesto MENSUAL persistente

def gastado_mes_usd(hoy: date | None = None, *, session=None) -> float | None:
    """Gasto LLM acumulado en el MES CALENDARIO de `hoy`, leído de `llm_calls` (persistente, TODOS los
    agentes). Devuelve **None si NO se pudo leer** (sin DB / error) → el caller aplica fail-closed
    (auditoría r2 4c). 0.0 = se leyó y no hay gasto. `session` inyectable para tests."""
    hoy = hoy or date.today()
    inicio = datetime(hoy.year, hoy.month, 1)
    try:
        from sqlalchemy import func

        from backend.models import LLMCall

        def _q(s) -> float:
            return float(s.query(func.coalesce(func.sum(LLMCall.cost_usd), 0.0))
                         .filter(LLMCall.timestamp >= inicio).scalar() or 0.0)

        if session is not None:
            return _q(session)
        from backend.database import session_scope
        with session_scope() as s:
            return _q(s)
    except Exception as e:  # noqa: BLE001 — no se pudo leer el gasto → fail-closed en el caller
        _plog.warning("no pude leer el gasto del mes (fail-closed): %s", e)
        return None


# ───────────────────────── TOPE GLOBAL DURO del mes (triangulación núcleo, P0 presupuesto) ─────────────────────────
# El sobre semanal (ledger_mensual) + el capeo del drenaje (disponible_para_cola) ya controlan el RITMO; esto es el
# BACKSTOP que ningún canal puede pasar: Triage/PM/Auditor/re-evals/loops agénticos también cuentan. Un gasto cuyo
# registro en llm_calls FALLÓ se acumula en memoria (`_GASTO_NO_PERSISTIDO`) para que igual cuente contra el tope.
_GASTO_NO_PERSISTIDO: float = 0.0


def registrar_gasto_no_persistido(usd: float) -> None:
    """Un costo que NO se pudo escribir en llm_calls (fail-silent) igual debe contar contra el tope global."""
    global _GASTO_NO_PERSISTIDO
    _GASTO_NO_PERSISTIDO += max(0.0, float(usd or 0.0))


def hay_margen_mes(*, cap_mes: float, gastado_mes: float | None, no_persistido: float | None = None) -> bool:
    """¿Queda margen bajo el TOPE GLOBAL del mes? FAIL-CLOSED (IA): si no se pudo leer el gasto (None) → NO hay margen
    (ante imposibilidad de determinar el presupuesto, no se gasta). `no_persistido` = gasto de registros fallidos."""
    if gastado_mes is None:
        return False
    np = _GASTO_NO_PERSISTIDO if no_persistido is None else no_persistido
    return (gastado_mes + np) < cap_mes


def disponible_para_cola(*, gastado_mes: float | None, tope_mes: float, reserva_comite: float,
                         tope_diario: float) -> float:
    """F3 (2ª IA): cuánto puede gastar el drenaje diario de la cola SIN romper el tope mensual ni el colchón del comité
    semanal. = min(tope_diario, max(0, tope_mes − gastado − reserva_comite)). Si no se pudo leer el gasto (None) →
    fail-closed hacia el tope diario (no se arriesga el mes: devuelve el tope diario, el caller decide). Pura, $0."""
    if gastado_mes is None:
        return tope_diario
    restante = max(0.0, tope_mes - gastado_mes - reserva_comite)
    return min(tope_diario, restante)


def _semanas_restantes_mes(hoy: date) -> int:
    """Semanas (calendario, ≥1) que quedan en el mes de `hoy`, contando la actual."""
    import calendar
    ultimo = calendar.monthrange(hoy.year, hoy.month)[1]
    dias_restantes = ultimo - hoy.day + 1
    return max(1, -(-dias_restantes // 7))        # ceil(dias/7)


def ledger_mensual(presupuesto_usd_mes: float, hoy: date | None = None, *,
                   reserva_eventos_pct: float = 0.22, session=None) -> LedgerPresupuesto:
    """Ledger de ESTA corrida con tope MENSUAL persistente + RITMO SEMANAL (auditoría r2 4a/4c):
    - `gastado del mes` se lee de `llm_calls` (persistente, todos los agentes). Si NO se puede leer →
      **fail-closed**: sobre 0 + modo `solo_reuso` (no se gasta, solo reutilización).
    - el sobre AGENDADO de la corrida = min(restante del mes, presupuesto_mes / semanas restantes del mes);
      los EVENTOS pueden tocar todo el restante del mes (`tope_evento_usd`)."""
    hoy = hoy or date.today()
    gastado = gastado_mes_usd(hoy, session=session)
    if gastado is None:
        return LedgerPresupuesto(sobre_semanal=0.0, reserva_eventos_pct=reserva_eventos_pct,
                                 modo_forzado="solo_reuso")
    restante = max(0.0, round(presupuesto_usd_mes - gastado, 6))
    ritmo = round(min(restante, presupuesto_usd_mes / _semanas_restantes_mes(hoy)), 6)
    return LedgerPresupuesto(sobre_semanal=ritmo, reserva_eventos_pct=reserva_eventos_pct,
                             tope_evento_usd=restante)


def ledger_bootstrap(presupuesto_bootstrap_usd: float, *, reserva_eventos_pct: float = 0.0) -> LedgerPresupuesto:
    """Ledger para la primera pasada del universo (bootstrap): tope PROPIO, separado del mensual
    (auditoría r2 4b; `presupuesto_bootstrap_usd` vive en ips.yaml)."""
    return LedgerPresupuesto(sobre_semanal=max(0.0, presupuesto_bootstrap_usd),
                             reserva_eventos_pct=reserva_eventos_pct)


# --------------------------------------------------------------------------- escalera MENSUAL por categorías

# Categorías de trabajo del embudo, de más a menos prioritaria (doc 64 §A5).
CATEGORIAS = ("red_flag_posicion", "posicion_con_evento", "novedad_material", "cobertura", "bootstrap",
              "reanalisis_sin_novedades")


def categorias_habilitadas(gastado_mes: float, tope_mes: float) -> set[str]:
    """Qué categorías de gasto están habilitadas según el nivel del sobre MENSUAL (doc 64 §A5):
    <70% todo · 70-90% se cortan bootstrap+cobertura+reanálisis · 90-100% solo posiciones con evento +
    red flags · ≥100% solo red flag en posición (con override manual). Arrastre: es sobre el MES, no semanal."""
    nivel = (gastado_mes / tope_mes) if tope_mes > 0 else 1.0
    if nivel >= 1.0:
        return {"red_flag_posicion"}
    if nivel >= 0.90:
        return {"red_flag_posicion", "posicion_con_evento"}
    if nivel >= 0.70:
        return {"red_flag_posicion", "posicion_con_evento", "novedad_material"}
    return set(CATEGORIAS)

```


====================================================================================================
# Fase 1 — visibilidad del PM
====================================================================================================


### FILE: backend/agentes/packet_pm.py

```python
"""PM Decision Packet (r9, doc 80 §G · P2) — lo que el PM-LLM recibe en cada sesión, SIN web.

Determinista: arma —con un CORTE DE DATOS CONGELADO— la cartera + una ficha de 1 página por tenencia + las
oportunidades (banca en zona + top score) + las alertas (recorte/rotación/deterioro/falsador) + las decisiones
previas (con el POR QUÉ) + el presupuesto. Así el PM tiene memoria entre decisiones y comparación entre
alternativas sin re-correr dossiers ni acceder a internet.

El packet NO decide: es el contexto. El PM sizea sobre él (doc 80 §H). Puro y testeable (inyectable)."""
from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import date


@dataclass
class ResumenPosicion:
    """Una página por tenencia/banca: tesis + valuación viva + riesgo dominante + estado de falsador + cambio."""
    ticker: str
    peso: float
    nivel: str
    estado_tesis: str                   # VIGENTE | EN_REVISION | VENCIDA | ROTA
    zona: str | None                    # COMPRA | MANTENER | RECORTE | SALIDA
    retorno_esperado: float | None
    perdida_bear: float | None
    exige_el_precio: str | None
    precio: float | None
    gatillo_compra: float | None
    gatillo_recorte: float | None
    falsador: str | None = None
    falsador_estado: str | None = None
    tesis: str | None = None
    fecha_deep: str | None = None       # cuándo se investigó la tesis (edad de la ficha — la IA: el PM debe verla)


@dataclass
class PaquetePM:
    as_of: str
    data_cutoff: str                    # corte CONGELADO (una sola foto por sesión)
    equity: float
    caja_pct: float
    etf_pct: float
    posiciones: list[ResumenPosicion] = field(default_factory=list)
    concentraciones: dict = field(default_factory=dict)        # eje → {clave: peso}
    banca_en_zona: list[ResumenPosicion] = field(default_factory=list)   # candidatas a ENTRADA (ficha en COMPRA)
    radar: list[ResumenPosicion] = field(default_factory=list)           # VIGENTE no-tenencia FUERA de zona COMPRA
    oportunidades_top: list[dict] = field(default_factory=list)          # top score ficha-less (nuevas)
    alertas: list[dict] = field(default_factory=list)                    # recorte/rotación/deterioro/falsador
    decisiones_previas: list[dict] = field(default_factory=list)         # última acción del PM + por qué
    presupuesto: dict = field(default_factory=dict)

    def to_dict(self) -> dict:
        return asdict(self)


def _resumen_de_ficha(f, *, peso: float) -> ResumenPosicion:
    p = f.puente
    g = f.gatillos
    lat = f.latido
    fals = (f.falsadores[0] if f.falsadores else {}) or {}
    return ResumenPosicion(
        ticker=f.ticker, peso=round(peso, 4), nivel=f.nivel, estado_tesis=f.estado,
        zona=(lat.zona if lat else None),
        retorno_esperado=(p.retorno_esperado if p else None), perdida_bear=(p.perdida_bear if p else None),
        exige_el_precio=(p.exige_el_precio if p else None), precio=(p.precio if p else None),
        gatillo_compra=(g.compra if g else None), gatillo_recorte=(g.recorte if g else None),
        falsador=fals.get("afirmacion"), falsador_estado=fals.get("estado"),
        tesis=(f.tesis_resumen or "")[:240], fecha_deep=getattr(f, "fecha_deep", None))


def construir_packet(*, fichas: dict, posiciones: dict[str, float], caja_pct: float, equity: float,
                     scores=None, memo_macro: str = "", decisiones_previas: list[dict] | None = None,
                     presupuesto: dict | None = None, concentraciones: dict | None = None,
                     tickers_etf: set[str] | None = None, as_of: date | None = None,
                     data_cutoff: str | None = None) -> PaquetePM:
    """Arma el packet. `fichas`: {ticker: Ficha}. `posiciones`: {ticker: peso} del ledger. `scores`: FilaScore
    de P1 (oportunidades ficha-less). TODO con un solo corte (`data_cutoff`)."""
    as_of = as_of or date.today()
    etf = {t.upper() for t in (tickers_etf or set())}
    pos_u = {t.upper(): w for t, w in posiciones.items()}
    etf_pct = round(sum(w for t, w in pos_u.items() if t in etf), 4)

    pack = PaquetePM(as_of=as_of.isoformat(), data_cutoff=(data_cutoff or as_of.isoformat()),
                     equity=round(equity, 2), caja_pct=round(caja_pct, 4), etf_pct=etf_pct,
                     concentraciones=concentraciones or {},
                     decisiones_previas=list(decisiones_previas or []), presupuesto=presupuesto or {})

    # 1 página por TENENCIA (con ficha) + alertas de posición.
    for tk, w in sorted(pos_u.items(), key=lambda x: -x[1]):
        if tk in etf:
            continue
        f = fichas.get(tk)
        if f is None:
            pack.alertas.append({"ticker": tk, "tipo": "sin_ficha", "detalle": "tenencia sin ficha viva"})
            continue
        r = _resumen_de_ficha(f, peso=w)
        pack.posiciones.append(r)
        if r.zona in ("RECORTE", "SALIDA"):
            # #2 (doc 80 §F): la zona la computa el reloj RÁPIDO (precio) sobre escenarios que escribió el
            # comité (reloj LENTO). Si la tesis NO está VIGENTE, la señal de venta por valuación se apoya en
            # un V_i viejo → NO cortar al ganador por un número stale; marcar que hay que refrescar primero.
            stale = f.estado != "VIGENTE"
            det = f"{tk} en zona {r.zona} (retorno esperado {r.retorno_esperado})"
            if stale:
                det += f" — OJO: tesis {f.estado}, zona sobre V_i SIN REFRESCAR; refrescá la ficha antes de cortar por valuación"
            pack.alertas.append({"ticker": tk, "tipo": "recorte", "zona": r.zona,
                                 "requiere_refresh": stale, "detalle": det})
        if f.estado in ("EN_REVISION", "VENCIDA", "ROTA"):
            pack.alertas.append({"ticker": tk, "tipo": "tesis", "detalle": f"{tk} tesis {f.estado}"})
        if getattr(f, "bajo_caja", False):   # E[V] < caja neta/acción → revisar escenarios (múltiplos/recompras)
            pack.alertas.append({"ticker": tk, "tipo": "bajo_caja",
                                 "detalle": f"{tk}: E[V] por DEBAJO de la caja neta/acción — revisar escenarios "
                                            f"(múltiplos muy bajos / recompras no modeladas) o es un cash-box barato"})

    # BANCA en zona de compra (candidatas a ENTRADA) + RADAR (VIGENTE no-tenencia FUERA de zona) — fichas vigentes.
    # Auditoría 2026-11-27: antes, una ficha VIGENTE en MANTENER 3% arriba del gatillo NO aparecía en ningún lado
    # (el prompt le hablaba al PM de un "radar" que el packet nunca armaba). El RADAR la pone en la mesa.
    for tk, f in fichas.items():
        tku = tk.upper()
        if tku in pos_u or f.estado != "VIGENTE":
            continue
        zona = f.latido.zona if f.latido else None
        if zona == "COMPRA":
            if getattr(f, "datos_conflicted", False):    # doc 80: datos no confiables → re-verificar, NO entrada
                pack.alertas.append({"ticker": tku, "tipo": "datos",
                                     "detalle": f"{tku} en zona COMPRA pero DATOS CONFLICTED (acciones feed≠XBRL) "
                                                f"— re-verificar antes de entrar"})
            else:
                pack.banca_en_zona.append(_resumen_de_ficha(f, peso=0.0))
                pack.alertas.append({"ticker": tku, "tipo": "entrada", "detalle": f"{tku} ficha en zona COMPRA"})
        elif zona in ("MANTENER", "RECORTE"):
            pack.radar.append(_resumen_de_ficha(f, peso=0.0))
    # RADAR ordenado por CERCANÍA al gatillo de compra (lo más cerca de entrar, primero).
    pack.radar.sort(key=lambda r: (r.precio / r.gatillo_compra) if (r.precio and r.gatillo_compra) else 9e9)

    # Oportunidades NUEVAS (ficha-less) — top del score de P1.
    con_ficha = {t.upper() for t in fichas}
    for fs in (scores or []):
        if fs.score is None or fs.ticker.upper() in con_ficha or fs.ticker.upper() in pos_u:
            continue
        pack.oportunidades_top.append({"ticker": fs.ticker.upper(), "score": fs.score, "cluster": fs.cluster,
                                       "v": fs.v, "m": fs.m, "c": fs.c, "a": fs.a,
                                       "brecha_raw": getattr(fs, "brecha_raw", None),
                                       "runway_meses": getattr(fs, "runway_meses", None),
                                       "market_cap": getattr(fs, "market_cap", None),
                                       "ev_ventas": getattr(fs, "ev_ventas", None),
                                       "crecimiento_yoy": getattr(fs, "crecimiento_yoy", None)})
        if len(pack.oportunidades_top) >= 15:     # 10→15 (operador 2026-11-24): más candidatos para ampliar
            break
    return pack


def render_packet(pack: PaquetePM) -> str:
    """Texto compacto del packet para el prompt del PM (sin volcar dossiers crudos)."""
    L = [f"PAQUETE DE DECISIÓN — corte {pack.data_cutoff} (una sola foto)",
         f"Equity ${pack.equity:,.0f} · caja {pack.caja_pct:.0%} · ETFs estacionamiento {pack.etf_pct:.0%}", ""]
    L.append("TENENCIAS (1 línea c/u — tesis / zona / retorno esperado / pérdida bear / falsador / edad de la tesis):")
    for r in pack.posiciones:
        L.append(f"- {r.ticker} {r.peso:.1%} [{r.estado_tesis}/{r.zona}] ret_esp "
                 f"{r.retorno_esperado if r.retorno_esperado is not None else '—'} · bear "
                 f"{r.perdida_bear if r.perdida_bear is not None else '—'} · {r.exige_el_precio or ''}"
                 + (f" · falsador: {r.falsador}" if r.falsador else "")
                 + (f" · tesis de {r.fecha_deep}" if r.fecha_deep else ""))
    if pack.banca_en_zona:
        L.append("\nBANCA EN ZONA DE COMPRA (candidatas a entrada, tesis vigente — con tesis, pérdida bear y falsador):")
        for r in pack.banca_en_zona:
            L.append(f"- {r.ticker} precio {r.precio} ≤ compra {r.gatillo_compra} · ret_esp "
                     f"{r.retorno_esperado if r.retorno_esperado is not None else '—'} · "
                     f"bear {r.perdida_bear if r.perdida_bear is not None else '—'}"
                     + (f" · tesis de {r.fecha_deep}" if r.fecha_deep else ""))
            if r.tesis:
                L.append(f"    tesis: {r.tesis}")
            if r.falsador:
                L.append(f"    falsador: {r.falsador}")
    if pack.radar:
        L.append("\nRADAR (fichas VIGENTE fuera de zona de compra — cuánto falta para entrar, ordenado por cercanía):")
        for r in pack.radar:
            dist = f"+{(r.precio / r.gatillo_compra - 1) * 100:.0f}%" if (r.precio and r.gatillo_compra) else "—"
            L.append(f"- {r.ticker} [{r.zona}] precio {r.precio} vs compra {r.gatillo_compra} ({dist} del gatillo) · "
                     f"ret_esp {r.retorno_esperado if r.retorno_esperado is not None else '—'} · "
                     f"bear {r.perdida_bear if r.perdida_bear is not None else '—'}"
                     + (f" · tesis de {r.fecha_deep}" if r.fecha_deep else ""))
    if pack.oportunidades_top:
        L.append("\nOPORTUNIDADES NUEVAS (sin ficha, abajo del corte de auto-deep) — si alguna te interesa, "
                 "SOLICITAR_DEEP (no se puede comprar sin ficha):")
        for o in pack.oportunidades_top:
            def _f(x, suf="", pct=False):
                if x is None:
                    return "N/D"
                return f"{x*100:.0f}%" if pct else (f"{x}{suf}")
            mc = f"${o['market_cap']/1e9:.1f}B" if o.get("market_cap") else "N/D"
            L.append(f"- {o['ticker']} score {o['score']} [{o.get('cluster')}] · "
                     f"V {o.get('v')} · M {o.get('m')} · C {o.get('c')} · A {o.get('a')}")
            L.append(f"    datos: mkt_cap {mc} · EV/ventas {_f(o.get('ev_ventas'),'x')} · "
                     f"crec_yoy {_f(o.get('crecimiento_yoy'), pct=True)} · brecha {_f(o.get('brecha_raw'), pct=True)} · "
                     f"runway {_f(o.get('runway_meses'),'m')}")
    if pack.alertas:
        L.append("\nALERTAS:")
        for a in pack.alertas:
            L.append(f"- [{a['tipo']}] {a.get('detalle', a['ticker'])}")
    if pack.decisiones_previas:
        L.append("\nDECISIONES PREVIAS (última por nombre — por qué + qué revisar):")
        for d in pack.decisiones_previas[:12]:
            L.append(f"- {d.get('ticker')}: {d.get('accion')} ({d.get('tesis', '')[:80]})")
    if pack.presupuesto:
        L.append(f"\nPresupuesto: {pack.presupuesto}")
    return "\n".join(L)

```


### FILE: backend/agentes/radar_store.py

```python
"""Radar del universo persistente (triangulación núcleo, P1): el barrido de oportunidades ficha-less se computa en la
corrida SEMANAL (red + score, caro de recomputar). El PM DIARIO (--solo-pm, DESPERTAR) lo saltea → antes NO veía
ninguna shortlist. Fix de la IA: persistir el último radar y cargarlo en cada despertar, con su ANTIGÜEDAD a la vista
(no se re-bajan los financials de 142 empresas cada vez). Determinista, $0.
"""
from __future__ import annotations

import json
from dataclasses import asdict, is_dataclass
from datetime import date
from pathlib import Path

_RADAR_PATH = Path(__file__).resolve().parent.parent.parent / "data" / "radar_universo.json"


def guardar_radar(scores, *, hoy: date | None = None, path: Path | str | None = None) -> None:
    """Persiste la lista de FilaScore (o dicts) del radar + la fecha. Best-effort (no tumba la corrida)."""
    p = Path(path or _RADAR_PATH)
    filas = [asdict(s) if is_dataclass(s) else dict(s) for s in (scores or [])]
    try:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps({"as_of": (hoy or date.today()).isoformat(), "filas": filas},
                                ensure_ascii=False, indent=2), encoding="utf-8")
    except Exception:  # noqa: BLE001 — persistir el radar no es crítico
        pass


def cargar_radar(*, path: Path | str | None = None) -> tuple[list, str | None]:
    """Devuelve (lista de FilaScore, as_of) del último radar persistido. ([], None) si no hay."""
    from backend.agentes.oportunidad import FilaScore
    p = Path(path or _RADAR_PATH)
    if not p.exists():
        return [], None
    try:
        d = json.loads(p.read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return [], None
    campos = set(FilaScore.__dataclass_fields__)
    filas = [FilaScore(**{k: v for k, v in f.items() if k in campos}) for f in d.get("filas", [])]
    return filas, d.get("as_of")

```


### FILE: backend/agentes/oportunidad.py

```python
"""Motor de oportunidad (r9, doc 80 §D · P1) — qué merece el deep caro.

Dos poblaciones, dos lógicas (doc 80 §D):
- **Con ficha vigente:** NO necesita score — tiene la DISTANCIA EXACTA a su zona de compra (del reloj rápido).
- **Sin ficha vigente (ficha-less):** se rankea con un SCORE determinista:

    score = (V · M · C)^(1/3) × A + bonus
    V = pctl(g_entregado − g_exigido)   # BRECHA DE EXPECTATIVAS dentro del cluster (no baratura)
    M = pctl(momentum de fundamentales)  # aceleración de ventas, RPO/ventas, Δ margen
    C = estado_cuello × prioridad_macro × rol_en_cuello
    A = compuerta de supervivencia ∈ {0, 0.5, 0.7, 1}

Media geométrica: un CERO en cualquier pata mata el candidato (no se compra barato-que-muere). Percentiles
DENTRO del cluster (un cuello tiene pocos nombres). 100% determinista — el ranking NO usa ningún insumo escrito
por el Analista. El LLM (Triage) solo elige dentro del top-K; no produce el ranking.
"""
from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass, field

# --------------------------------------------------------------------------- patas del score (puras)

_ESTADO_CUELLO = {"confirmado": 1.0, "vigilancia": 0.6, "promesa": 0.3, "resolviendose": 0.15, "resuelto": 0.0}
_ROL = {"lider": 1.0, "retador": 0.8, "periferico": 0.5, "periférico": 0.5}


def cuello_score(estado: str | None, *, prioridad_macro: float = 0.75, rol: str | None = None) -> float:
    """C ∈ [0,1]: calidad del cuello × prioridad macro del ciclo × rol de la empresa en el cuello."""
    e = _ESTADO_CUELLO.get((estado or "").lower(), 0.3)
    r = _ROL.get((rol or "").lower(), 0.6)
    return round(e * max(0.0, min(1.0, prioridad_macro)) * r, 4)


def compuerta_supervivencia(*, runway_meses: float | None = None, going_concern: bool = False,
                            dilucion_overhang: bool = False, deuda_neta_sobre_equity: float | None = None) -> float:
    """A ∈ {0, 0.5, 0.7, 1}: gate duro de supervivencia (doc 80 §D, anti value-trap). going_concern o runway muy
    corto → 0 (no es oportunidad, es riesgo). Para la filosofía power-law: una empresa puede 5× sus ventas y
    destruir valor por acción emitiendo — la supervivencia manda."""
    if going_concern:
        return 0.0
    if runway_meses is not None and runway_meses < 6:
        return 0.0
    penal = dilucion_overhang or (deuda_neta_sobre_equity is not None and deuda_neta_sobre_equity > 2.0)
    if runway_meses is not None and runway_meses < 12:
        return 0.5 if penal else 0.7
    return 0.7 if penal else 1.0


def percentiles_cluster(valores: dict[str, float | None]) -> dict[str, float | None]:
    """Percentil [0,1] de cada valor DENTRO del dict (el cluster): 1.0 = el mejor (mayor), 0.0 = el peor. None
    queda None (sin dato). Un cluster de 1 → 0.5 (neutral, no se puede rankear)."""
    vivos = [(tk, v) for tk, v in valores.items() if v is not None]
    out: dict[str, float | None] = {tk: None for tk in valores}
    if not vivos:
        return out
    if len(vivos) == 1:
        out[vivos[0][0]] = 0.5
        return out
    ordenado = sorted(vivos, key=lambda x: x[1])      # ascendente: menor = peor
    n = len(ordenado)
    for i, (tk, _v) in enumerate(ordenado):
        out[tk] = round(i / (n - 1), 4)               # i=0 (peor) → 0.0, i=n-1 (mejor) → 1.0
    return out


def score_ficha_less(*, v: float | None, m: float | None, c: float, a: float, bonus: float = 0.0) -> float | None:
    """(V·M·C)^(1/3) × A + bonus. V None (sin ventas → sin brecha) → score None (compite solo por exploración)."""
    if v is None:
        return None
    m = 0.5 if m is None else m                       # sin momentum medible → neutral
    prod = max(0.0, v) * max(0.0, m) * max(0.0, c)
    base = prod ** (1.0 / 3.0)
    return round(base * a + bonus, 4)


# --------------------------------------------------------------------------- brecha de expectativas (v1)

def g_exigido(*, ev: float | None, revenue: float | None, mult_ref: float = 4.0, anios: int = 4,
              hurdle: float = 0.20) -> float | None:
    """CAGR de ventas que el EV de HOY descuenta: para rendir `hurdle` saliendo a `mult_ref` (EV/ventas) en
    `anios`, las ventas tienen que crecer a esta tasa. g = (EV·(1+hurdle)^anios / (mult_ref·ventas))^(1/anios) − 1.
    v1 con `mult_ref` de referencia (a afinar con la mediana del cuello). None si faltan insumos o ventas ≤ 0."""
    if not ev or ev <= 0 or not revenue or revenue <= 0 or mult_ref <= 0:
        return None
    rev_terminal_req = ev * ((1.0 + hurdle) ** anios) / mult_ref
    ratio = rev_terminal_req / revenue
    return round(ratio ** (1.0 / anios) - 1.0, 4) if ratio > 0 else None


def medianas_mult_ref(metricas_por_tk: dict, cuellos: dict, *, fallback: float = 4.0, min_peers: int = 3) -> dict:
    """mult_ref (múltiplo de salida EV/ventas) por CUELLO = mediana del EV/ventas de sus pares con ventas. Auditoría
    2026-11-27: hardcodear 4x para TODOS los sectores exige CAGR absurdos a los cíclicos (EV/ventas bajo) y regala a
    los de múltiplo alto → empuja el ranking a value cíclico. Un cuello con <`min_peers` nombres con dato → `fallback`
    (lo decide el caller al leer el dict). Puro, $0."""
    from collections import defaultdict
    from statistics import median
    grupos: dict[str, list[float]] = defaultdict(list)
    for tk, m in (metricas_por_tk or {}).items():
        ev, rev = m.get("enterprise_value"), m.get("revenue")
        c = cuellos.get(tk) or cuellos.get(tk.upper())
        if c and ev and rev and rev > 0:
            grupos[c].append(ev / rev)
    return {c: round(median(v), 2) for c, v in grupos.items() if len(v) >= min_peers}


def candidato_desde_metricas(ticker: str, *, cluster: str | None, metricas: dict,
                             cuello_estado: str | None = None, cuello_rol: str | None = None,
                             prioridad_macro: float = 0.75, runway_meses: float | None = None,
                             dilucion_overhang: bool = False, mult_ref: float = 4.0,
                             anios: int = 4, hurdle: float = 0.20) -> CandidatoOportunidad:
    """Arma un CandidatoOportunidad desde la lente de valuación (fuente_valuacion). brecha = g_entregado −
    g_exigido; momentum v1 = crecimiento YoY + señal de backlog (proxy; la aceleración real necesita 2 YoY)."""
    ev = metricas.get("enterprise_value")
    rev = metricas.get("revenue")
    g_ent = metricas.get("revenue_growth_yoy")
    g_ent = (g_ent / 100.0) if g_ent is not None else None                  # viene en % → fracción
    g_exig = g_exigido(ev=ev, revenue=rev, mult_ref=mult_ref, anios=anios, hurdle=hurdle)
    vc = metricas.get("valor_contratado_ajustado")                          # RPO × margen bruto
    if g_ent is not None and g_exig is not None:
        brecha = g_ent - g_exig
    elif (not rev or rev <= 0) and vc and ev and ev > 0:
        # r9a #3b: SIN ventas pero CON contrato firme (RPO ajustado por margen) → "un contrato firme cuenta
        # aunque no genere caja". brecha = cobertura del EV por el valor contratado − 1 (>0 = el contrato ya
        # cubre el EV → barato). Así una pre-revenue con backlog compite por OPORTUNIDAD, no solo exploración.
        brecha = round(vc / ev - 1.0, 4)
    else:
        brecha = None
    cov = metricas.get("backlog_coverage")
    momentum = None if g_ent is None else round(g_ent + (0.1 if (cov and cov >= 1.0) else 0.0), 4)
    if momentum is None and brecha is not None:     # pre-revenue con contrato: momentum = la cobertura de backlog
        momentum = round(min(1.0, (cov or 0.0) / 3.0), 4) if cov else 0.3
    ev_ventas = (ev / rev) if (ev and rev and rev > 0) else None
    return CandidatoOportunidad(
        ticker=ticker.upper(), cluster=cluster, brecha_raw=brecha, momentum_raw=momentum,
        cuello_estado=cuello_estado, cuello_rol=cuello_rol, prioridad_macro=prioridad_macro,
        runway_meses=runway_meses, dilucion_overhang=dilucion_overhang,
        market_cap=metricas.get("market_cap"), ev_ventas=(round(ev_ventas, 2) if ev_ventas else None),
        crecimiento_yoy=g_ent)


# --------------------------------------------------------------------------- ranking de ficha-less

@dataclass
class CandidatoOportunidad:
    ticker: str
    cluster: str | None
    brecha_raw: float | None                          # g_entregado − g_exigido (None = sin ventas)
    momentum_raw: float | None
    cuello_estado: str | None = None
    cuello_rol: str | None = None
    prioridad_macro: float = 0.75
    runway_meses: float | None = None
    going_concern: bool = False
    dilucion_overhang: bool = False
    deuda_neta_sobre_equity: float | None = None
    bonus: float = 0.0
    # datos crudos para mostrarle al PM (no entran al score; solo informan)
    market_cap: float | None = None
    ev_ventas: float | None = None
    crecimiento_yoy: float | None = None


@dataclass
class FilaScore:
    ticker: str
    cluster: str | None
    score: float | None
    v: float | None
    m: float | None
    c: float
    a: float
    # datos económicos CRUDOS (triangulación: el PM debe poder JUZGAR el score, no solo ver su resultado).
    brecha_raw: float | None = None     # g_entregado − g_exigido (la brecha real, no el percentil)
    runway_meses: float | None = None
    market_cap: float | None = None
    ev_ventas: float | None = None      # EV / ventas (múltiplo crudo)
    crecimiento_yoy: float | None = None


def rankear_oportunidades(candidatos: list[CandidatoOportunidad], *, min_peers: int = 4) -> list[FilaScore]:
    """Computa V (brecha) y M (momentum) como PERCENTILES, luego el score. Ordena desc (mejor primero; None al
    final). FIX de calibración (r9 P1): el percentil es DENTRO del cluster solo si tiene ≥`min_peers` nombres con
    dato; si no (cuellos de 1-2 nombres, donde saturaba en 0/1), cae al percentil GLOBAL del universo — así el
    score diferencia en vez de empatar a todos los 'mejores de su cuello'."""
    v_global = percentiles_cluster({c.ticker: c.brecha_raw for c in candidatos})
    m_global = percentiles_cluster({c.ticker: c.momentum_raw for c in candidatos})
    por_cluster: dict[str | None, list[CandidatoOportunidad]] = defaultdict(list)
    for c in candidatos:
        por_cluster[c.cluster].append(c)
    v_pct: dict[str, float | None] = {}
    m_pct: dict[str, float | None] = {}
    for grupo in por_cluster.values():
        n_valid = sum(1 for c in grupo if c.brecha_raw is not None)
        if n_valid >= min_peers:
            vb = percentiles_cluster({c.ticker: c.brecha_raw for c in grupo})
            vm = percentiles_cluster({c.ticker: c.momentum_raw for c in grupo})
        else:                                             # cuello fino → percentil global (no satura)
            vb = {c.ticker: v_global[c.ticker] for c in grupo}
            vm = {c.ticker: m_global[c.ticker] for c in grupo}
        v_pct.update(vb)
        m_pct.update(vm)
    filas: list[FilaScore] = []
    for c in candidatos:
        cs = cuello_score(c.cuello_estado, prioridad_macro=c.prioridad_macro, rol=c.cuello_rol)
        a = compuerta_supervivencia(runway_meses=c.runway_meses, going_concern=c.going_concern,
                                    dilucion_overhang=c.dilucion_overhang,
                                    deuda_neta_sobre_equity=c.deuda_neta_sobre_equity)
        s = score_ficha_less(v=v_pct.get(c.ticker), m=m_pct.get(c.ticker), c=cs, a=a, bonus=c.bonus)
        filas.append(FilaScore(ticker=c.ticker, cluster=c.cluster, score=s,
                               v=v_pct.get(c.ticker), m=m_pct.get(c.ticker), c=cs, a=a,
                               brecha_raw=c.brecha_raw, runway_meses=c.runway_meses,
                               market_cap=c.market_cap, ev_ventas=c.ev_ventas, crecimiento_yoy=c.crecimiento_yoy))
    filas.sort(key=lambda f: (f.score is None, -(f.score or 0.0)))
    return filas


# --------------------------------------------------------------------------- carriles (doc 80 §D)

@dataclass
class Seleccion:
    tenencias: list[str] = field(default_factory=list)      # obligatorio (post-earnings / ruptura)
    banca: list[str] = field(default_factory=list)          # fichas vigentes en/cerca de zona de compra
    contrato_nuevo: list[str] = field(default_factory=list)  # #3c: contrato firme/condicional FRESCO → deep garantizado
    oportunidad: list[str] = field(default_factory=list)    # top score ficha-less + fichas vencidas con gatillo
    exploracion: list[str] = field(default_factory=list)
    espera: list[tuple[str, str]] = field(default_factory=list)


def _rotar_exploracion(candidatos: list[str], cupo: int, *, cursor_path=None) -> list[str]:
    """Elige `cupo` nombres de `candidatos` ROTANDO por un cursor persistido → cada corrida toca nombres distintos
    (así la cola power-law sin score no queda siempre afuera). Sin cursor (tests) → los primeros `cupo`."""
    if cupo <= 0 or not candidatos:
        return []
    import json
    from pathlib import Path
    p = Path(cursor_path) if cursor_path else (Path(__file__).resolve().parent.parent.parent / "data" / "exploracion_cursor.json")
    try:
        ult = set(json.loads(p.read_text()).get("ultimos", []))
    except Exception:  # noqa: BLE001
        ult = set()
    frescos = [t for t in candidatos if t not in ult] or candidatos   # si ya se vieron todos, reinicia la vuelta
    elegidos = frescos[:cupo]
    try:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps({"ultimos": sorted(ult | set(elegidos))[-200:]}, ensure_ascii=False), encoding="utf-8")
    except Exception:  # noqa: BLE001 — el cursor no es crítico
        pass
    return elegidos


def asignar_carriles(*, posiciones: set[str], fichas_zona: dict[str, str], fichas_estado: dict[str, str],
                     scores: list[FilaScore], cupo_oportunidad: int = 4, cupo_exploracion: int = 1,
                     blackout: set[str] | None = None, contratos_nuevos: set[str] | None = None,
                     cursor_exploracion=None) -> Seleccion:
    """Reparte el deep en carriles (doc 80 §D). `fichas_zona`: ticker→zona (COMPRA/MANTENER/RECORTE/SALIDA) de las
    fichas vigentes. `blackout`: nombres YA analizados a ≤14d de earnings (no se re-analizan). `contratos_nuevos`:
    nombres con un contrato de ingresos firme/condicional FRESCO (#3c) → deep GARANTIZADO (un contrato firme es un
    hecho duro que merece mirada, no espera cupo). Las posiciones van siempre (reserva, fuera del cupo). Banca =
    ficha vigente en zona COMPRA. Oportunidad = top score ficha-less + fichas VENCIDAS con gatillo, capeado."""
    posiciones = {t.upper() for t in posiciones}
    blackout = {t.upper() for t in (blackout or set())}
    contratos_nuevos = {t.upper() for t in (contratos_nuevos or set())}
    sel = Seleccion()
    sel.tenencias = sorted(posiciones)
    con_ficha = set(fichas_zona) | set(fichas_estado)

    # Carril contrato nuevo (#3c): hecho duro (contrato firme/condicional fresco) → deep garantizado, fuera del
    # cupo de oportunidad. Excluye posiciones (ya tienen ficha) y blackout (pre-earnings ya analizado).
    sel.contrato_nuevo = sorted(t for t in contratos_nuevos if t not in posiciones and t not in blackout)

    # Banca: ficha VIGENTE (no posición) cuya zona es COMPRA → va al PM barato (distancia a zona = 0).
    for tk, zona in fichas_zona.items():
        tku = tk.upper()
        if tku in posiciones or tku in blackout:
            continue
        if zona == "COMPRA" and fichas_estado.get(tk, "VIGENTE") == "VIGENTE":
            sel.banca.append(tku)

    # Oportunidad: top score de ficha-less (sin ficha) + fichas VENCIDAS con gatillo en zona de compra.
    vencidas_en_zona = [tk.upper() for tk, z in fichas_zona.items()
                        if z == "COMPRA" and fichas_estado.get(tk) in ("VENCIDA", "EN_REVISION")
                        and tk.upper() not in posiciones and tk.upper() not in blackout]
    ranked_ficha_less = [f.ticker.upper() for f in scores
                         if f.score is not None and f.ticker.upper() not in con_ficha
                         and f.ticker.upper() not in posiciones and f.ticker.upper() not in blackout
                         and f.ticker.upper() not in sel.contrato_nuevo]      # ya tiene deep garantizado
    cola = vencidas_en_zona + ranked_ficha_less
    sel.oportunidad = cola[:max(0, cupo_oportunidad)]
    sel.espera = [(tk, "sobre el cupo de oportunidad") for tk in cola[max(0, cupo_oportunidad):]]

    # EXPLORACIÓN (triangulación: los nombres SIN score — pre-revenue sin RPO, extranjeras, sin comparables = la cola
    # power-law — nunca llegaban al PM. Un cupo chico, rotando, les da acceso. Es también grupo de control del score).
    ya = posiciones | con_ficha | blackout | set(sel.oportunidad) | set(sel.contrato_nuevo)
    sin_score = [f.ticker.upper() for f in scores if f.score is None and f.ticker.upper() not in ya]
    sel.exploracion = _rotar_exploracion(sin_score, max(0, cupo_exploracion), cursor_path=cursor_exploracion)
    return sel

```


====================================================================================================
# Fase 2 — monitoreo de eventos (la capa NUEVA)
====================================================================================================


### FILE: backend/agentes/evento_ledger.py

```python
"""Ledger de EVENTOS del universo (Fase 2, triangulación núcleo — monitoreo de eventos).

HOY los eventos se detectan en cada poll y se DESCARTAN (se recalculan la próxima vez). Las 3 IAs + el operador: el
sistema debe tener una COLA PERSISTENTE de eventos — detectar un evento y atenderlo son dos cosas distintas, y un
evento detectado debe generar una obligación persistente hasta que se atienda. Además 7.01/8.01 (guidance/novedad, a
menudo POSITIVA) hoy quedan en TRIAGE y nadie los procesa → se pierden. Acá se registran como LEADS pendientes.

Diseño (determinista, $0 — la capa que EVALÚA materialidad con web/LLM se enchufa después, drenando `pendientes()`):
- Append-only a `data/eventos_universo.jsonl`, con DEDUP por (ticker, accession) o (ticker, tipo, fecha, items).
- Cada evento: ticker, tipo, tier, items, fecha, fuente (accession), estado (PENDIENTE|EVALUADO|DESCARTADO),
  materialidad (None hasta evaluar), consecuencia, y la fecha de registro.
- **Principio del operador:** un lead sin fuente oficial NO se descarta — queda PENDIENTE (la evaluación gradúa la
  confianza, no lo tira). El evento NUNCA ordena una compra: abre una obligación de revisión.
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path

_PATH = Path(__file__).resolve().parent.parent.parent / "data" / "eventos_universo.jsonl"


def _ahora() -> str:
    return datetime.now(timezone.utc).isoformat()


def _clave(ticker: str, accession: str | None, tipo: str, fecha: str | None, items) -> str:
    tk = (ticker or "").upper()
    if accession:
        return f"{tk}|{accession}"
    its = ",".join(sorted(items)) if items else ""
    return f"{tk}|{tipo}|{fecha or ''}|{its}"


@dataclass
class EventoRegistrado:
    clave: str
    ticker: str
    tipo: str
    tier: str
    items: list[str] = field(default_factory=list)
    fecha: str | None = None
    accession: str | None = None
    nota: str = ""
    estado: str = "PENDIENTE"               # PENDIENTE | EVALUADO | DESCARTADO
    material: bool | None = None            # None hasta evaluar (la capa web/LLM); True/False tras evaluar
    consecuencia: str | None = None         # qué abre (revalidar / alerta al PM / nada); NUNCA 'comprar'
    registrado: str = field(default_factory=_ahora)
    evaluado: str | None = None


class EventoLedger:
    def __init__(self, path: Path | str | None = None):
        self.path = Path(path) if path else _PATH
        self._por_clave: dict[str, EventoRegistrado] = {}
        if self.path.exists():
            for ln in self.path.read_text(encoding="utf-8").splitlines():
                ln = ln.strip()
                if not ln:
                    continue
                try:
                    d = json.loads(ln)
                    reg = EventoRegistrado(**d)
                except Exception:  # noqa: BLE001 — una línea corrupta no tumba el ledger
                    continue
                self._por_clave[reg.clave] = reg

    def registrar(self, eventos) -> list[EventoRegistrado]:
        """Agrega los eventos NUEVOS (dedup por clave). Devuelve solo los que se agregaron. Ignora tier IGNORAR."""
        nuevos: list[EventoRegistrado] = []
        for ev in (eventos or []):
            tier = getattr(ev, "tier", None)
            if tier in (None, "IGNORAR"):
                continue
            items = list(getattr(ev, "items", None) or [])
            cl = _clave(ev.ticker, getattr(ev, "accession", None), ev.tipo, getattr(ev, "fecha", None), items)
            if cl in self._por_clave:
                continue
            reg = EventoRegistrado(clave=cl, ticker=ev.ticker.upper(), tipo=ev.tipo, tier=tier, items=items,
                                   fecha=getattr(ev, "fecha", None), accession=getattr(ev, "accession", None),
                                   nota=getattr(ev, "nota", ""))
            self._por_clave[cl] = reg
            nuevos.append(reg)
        if nuevos:
            self._append(nuevos)
        return nuevos

    def pendientes(self, *, ticker: str | None = None) -> list[EventoRegistrado]:
        """Eventos sin evaluar (la cola que drena la capa web/LLM). Opcionalmente filtrado por ticker."""
        tk = ticker.upper() if ticker else None
        return [e for e in self._por_clave.values()
                if e.estado == "PENDIENTE" and (tk is None or e.ticker == tk)]

    def marcar_evaluado(self, clave: str, *, material: bool, consecuencia: str | None = None) -> None:
        e = self._por_clave.get(clave)
        if e is None:
            return
        e.estado = "EVALUADO"
        e.material = bool(material)
        e.consecuencia = consecuencia
        e.evaluado = _ahora()
        self._reescribir()

    def _append(self, regs) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.path.open("a", encoding="utf-8") as fh:
            for r in regs:
                fh.write(json.dumps(r.__dict__, ensure_ascii=False) + "\n")

    def _reescribir(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        tmp = self.path.with_suffix(".tmp")
        with tmp.open("w", encoding="utf-8") as fh:
            for r in self._por_clave.values():
                fh.write(json.dumps(r.__dict__, ensure_ascii=False) + "\n")
        tmp.replace(self.path)

```


### FILE: backend/agentes/evaluador_eventos.py

```python
"""Evaluador de EVENTOS (Fase 2, triangulación núcleo — la capa que atiende la cola del `evento_ledger`).

Drena `EventoLedger.pendientes()`: por cada lead (un 8-K/contrato/guidance detectado, incl. 7.01/8.01), un chequeo
WEB LIVIANO (Haiku + web_search, pocas búsquedas) decide si el evento es MATERIAL para la economía del negocio, qué
cambió, y qué consecuencia abre: `revalidar` (re-deep del nombre), `alerta` (al PM) o `nada`. El evento NUNCA ordena
comprar — abre una obligación de revisión.

**Principio del operador (CLAVE):** un hallazgo SIN fuente oficial NO se descarta — se gradúa la confianza. Por eso el
schema separa `material` (¿cambia la economía?) de `confianza` (alta=fuente primaria/oficial · media=prensa seria ·
baja=rumor): un lead creíble pero no confirmado queda `material=True, confianza=baja` → igual abre revisión (no se tira).
Determinista en el ruteo; el juicio lo da el modelo chico con web. Lo acota el tope global del mes (base._gate_presupuesto).
"""
from __future__ import annotations

from datetime import date

from backend.agentes.base import Agente

MODEL = "claude-haiku-5-5"
PROMPT_VERSION = "evaluador-eventos-v1"

WEB_SEARCH_TOOL = {"type": "web_search_20260209", "name": "web_search", "max_uses": 3}

SCHEMA = {
    "type": "object", "additionalProperties": False,
    "required": ["material", "que_cambio", "consecuencia", "confianza", "fuente_url", "resumen"],
    "properties": {
        "material": {"type": "boolean"},                 # ¿cambia la economía del negocio / la tesis?
        "que_cambio": {"type": "string"},                # qué variable económica se movió (demanda/margen/caja/dilución…)
        "consecuencia": {"type": "string", "enum": ["revalidar", "alerta", "nada"]},
        "confianza": {"type": "string", "enum": ["alta", "media", "baja"]},   # alta=oficial · media=prensa · baja=rumor
        "fuente_url": {"type": "string"},                # "" si no encontró una
        "resumen": {"type": "string"},
    },
}

EMITIR_TOOL = {
    "name": "emitir_evaluacion",
    "description": "Emití la evaluación del evento una vez investigado.",
    "input_schema": SCHEMA,
}

SYS = (
    "Sos un analista financiero que evalúa un EVENTO corporativo recién detectado de una empresa que el sistema "
    "sigue. Con web_search (pocas búsquedas) averiguá QUÉ fue el evento y decidí si es MATERIAL para la economía del "
    "negocio (cambia demanda, márgenes, caja/runway, dilución, backlog, o un hito que mueve el valor) — no si mueve el "
    "precio. REGLA CLAVE: un hallazgo creíble pero SIN fuente oficial NO se descarta; marcalo material=true con "
    "confianza 'baja' (oficial/filing=alta · prensa seria=media · rumor=baja). consecuencia: 'revalidar' si amerita "
    "re-analizar la tesis · 'alerta' si el PM debería verlo sin re-deep · 'nada' si es ruido. El evento NO ordena "
    "comprar. Sé parco. Terminá llamando a emitir_evaluacion."
)


def evaluar_evento(evento, *, tesis_resumen: str = "", cliente=None) -> dict | None:
    """Evalúa UN evento pendiente (EventoRegistrado). `tesis_resumen` = la tesis vigente del nombre (si hay ficha).
    Devuelve el dict del schema (+ 'fuentes' y 'cost_usd') o None si no emitió. No persiste: el caller marca el ledger."""
    ag = Agente("evaluador-eventos", PROMPT_VERSION, MODEL, cliente=cliente)
    items = ", ".join(evento.items) if getattr(evento, "items", None) else "—"
    user = (
        f"Fecha de hoy: {date.today().isoformat()}\n"
        f"Empresa: {evento.ticker}\n"
        f"Evento detectado: {evento.tipo} (ítems: {items}) del {evento.fecha or '¿?'} · {evento.nota or ''}\n"
        f"Tesis vigente del nombre: {tesis_resumen or '(sin ficha — nombre en seguimiento)'}\n\n"
        f"Averiguá con web_search qué fue este evento y evaluá su materialidad. Llamá a emitir_evaluacion."
    )
    payload, fuentes, meta = ag.agentico(system=SYS, user=user, tools=[WEB_SEARCH_TOOL, EMITIR_TOOL],
                                         emisor="emitir_evaluacion", max_tokens=2048)
    if payload is None:
        return None
    payload["fuentes"] = fuentes
    payload["cost_usd"] = float(getattr(meta, "cost_usd", 0.0) or 0.0)
    return payload


# prioridad de atención del lead: lo que más puede tocar la tesis primero (el tope de costo decide cuántos se atienden).
_TIER_PRIO = {"DURO": 0, "REVISION": 1, "DILUCION": 2, "TRIAGE": 3}


def drenar_eventos(ledger, *, evaluar_fn=evaluar_evento, tesis_fn=None, cap: int = 5) -> dict:
    """Atiende hasta `cap` eventos PENDIENTES del ledger (los de mayor impacto potencial primero), los evalúa (web) y
    marca el ledger. Devuelve {revalidar, alertas, evaluados, costo}. `evaluar_fn` inyectable (tests). `tesis_fn(tk)`
    = resumen de la tesis vigente (para que la evaluación sepa contra qué contrastar). El tope global del mes lo acota."""
    tesis_fn = tesis_fn or (lambda _tk: "")
    pend = sorted(ledger.pendientes(), key=lambda e: (_TIER_PRIO.get(e.tier, 9), e.ticker))[:max(0, cap)]
    revalidar: set[str] = set()
    alertas: list[dict] = []
    costo = 0.0
    evaluados = 0
    for ev in pend:
        try:
            r = evaluar_fn(ev, tesis_resumen=tesis_fn(ev.ticker))
        except Exception:  # noqa: BLE001 — un evento que falla no tumba el drenaje (queda PENDIENTE, se reintenta)
            continue
        if not r:
            continue
        evaluados += 1
        costo += float(r.get("cost_usd", 0.0) or 0.0)
        cons = r.get("consecuencia", "nada")
        ledger.marcar_evaluado(ev.clave, material=bool(r.get("material")), consecuencia=cons)
        if cons == "revalidar":
            revalidar.add(ev.ticker.upper())
        elif cons == "alerta":
            alertas.append({"ticker": ev.ticker.upper(), "que_cambio": r.get("que_cambio", ""),
                            "confianza": r.get("confianza"), "fuente": r.get("fuente_url", ""),
                            "resumen": r.get("resumen", "")})
    return {"revalidar": revalidar, "alertas": alertas, "evaluados": evaluados, "costo": round(costo, 6)}

```


### FILE: backend/agentes/gate_contexto.py

```python
"""Gate de CONTEXTO por precio (Fase 2, triangulación núcleo — el "¿por qué se movió?").

El problema (operador): el reloj rápido mueve la zona a COMPRA solo por el PRECIO. Si una empresa cae 20% por una
NOTICIA MALA, el PM la ve 'barata = compra' sin saber que la caída tiene una razón que puede romper la tesis. Fix: ante
un movimiento fuerte de precio en un nombre con ficha (o ANTES de comprar), un chequeo WEB LIVIANO averigua la razón y
decide si la tesis puede estar afectada → si sí, CIERRA el candado (la ficha va a EN_REVISION) hasta re-deepear.

El gate NO decide comprar/vender: solo responde "¿la caída es por algo que toca la tesis?". Fail-closed hacia revisar:
ante duda, marca para revisión (mejor pausar una compra que entrar a una caída con causa). Principio del operador: un
hallazgo creíble sin fuente oficial NO se descarta. Acotado por el tope global del mes (base._gate_presupuesto).
"""
from __future__ import annotations

from datetime import date

from backend.agentes.base import Agente

MODEL = "claude-haiku-5-5"
PROMPT_VERSION = "gate-contexto-v1"
WEB_SEARCH_TOOL = {"type": "web_search_20260209", "name": "web_search", "max_uses": 3}

SCHEMA = {
    "type": "object", "additionalProperties": False,
    "required": ["razon", "tesis_afectada", "confianza", "fuente_url"],
    "properties": {
        "razon": {"type": "string"},                    # por qué se movió el precio (lo que encontró)
        "tesis_afectada": {"type": "boolean"},          # ¿la razón puede romper/debilitar la tesis vigente?
        "confianza": {"type": "string", "enum": ["alta", "media", "baja"]},
        "fuente_url": {"type": "string"},
    },
}

EMITIR_TOOL = {"name": "emitir_contexto", "description": "Emití el contexto del movimiento de precio.",
               "input_schema": SCHEMA}

SYS = (
    "Una acción que el sistema sigue se movió fuerte de precio. Con web_search (pocas búsquedas) averiguá POR QUÉ se "
    "movió en estos días y decidí si la razón puede AFECTAR LA TESIS de inversión (un cambio real del negocio: guidance "
    "a la baja, pérdida de contrato/cliente, dilución, problema regulatorio, fraude, etc.) o si es ruido de mercado "
    "(sector, macro, rotación, sin noticia específica). REGLA: ante DUDA o un hallazgo creíble sin confirmación oficial, "
    "marcá tesis_afectada=true (mejor pausar que entrar a una caída con causa); confianza alta=oficial · media=prensa · "
    "baja=rumor, pero igual cuenta. NO decidas comprar ni vender. Terminá llamando a emitir_contexto."
)


def contexto_de_precio(ticker: str, *, variacion_pct: float, tesis_resumen: str = "", cliente=None) -> dict | None:
    """Chequeo web del 'por qué se movió'. `variacion_pct` = movimiento reciente (ej. -0.20). Devuelve el dict del
    schema (+ fuentes/costo) o None si no emitió. No aplica nada: el caller cierra el candado si tesis_afectada."""
    ag = Agente("gate-contexto", PROMPT_VERSION, MODEL, cliente=cliente)
    user = (
        f"Fecha de hoy: {date.today().isoformat()}\n"
        f"Empresa: {ticker} — se movió {variacion_pct*100:+.0f}% recientemente.\n"
        f"Tesis vigente: {tesis_resumen or '(sin ficha)'}\n\n"
        f"Averiguá con web_search por qué se movió y si toca la tesis. Llamá a emitir_contexto."
    )
    payload, fuentes, meta = ag.agentico(system=SYS, user=user, tools=[WEB_SEARCH_TOOL, EMITIR_TOOL],
                                         emisor="emitir_contexto", max_tokens=1536)
    if payload is None:
        return None
    payload["fuentes"] = fuentes
    payload["cost_usd"] = float(getattr(meta, "cost_usd", 0.0) or 0.0)
    return payload


def nombres_a_chequear(fichas, precio_var_fn, *, umbral_caida: float = 0.15, cap: int = 3) -> list[str]:
    """Qué fichas VIGENTE merecen el chequeo de contexto: las que cayeron más de `umbral_caida` (una caída fuerte que
    el reloj rápido podría leer como 'más barata = compra'). `precio_var_fn(tk) -> variación reciente` (negativa=caída).
    Hasta `cap`, las de mayor caída primero. Determinista, $0 (el chequeo web lo hace el caller sobre esta lista)."""
    cand: list[tuple[str, float]] = []
    for tk, f in (fichas or {}).items():
        if getattr(f, "estado", None) != "VIGENTE":
            continue
        try:
            v = precio_var_fn(tk)
        except Exception:  # noqa: BLE001
            v = None
        if v is not None and v <= -abs(umbral_caida):
            cand.append((tk.upper(), v))
    cand.sort(key=lambda x: x[1])            # más negativa (mayor caída) primero
    return [tk for tk, _ in cand[:max(0, cap)]]

```


====================================================================================================
# Fase 2 — cableado en vivo (el orquestador)
====================================================================================================


### FILE: ops/ciclo_diario.py

```python
"""run_cycle diario (doc 85 §9) — el pipeline autónomo encadenado. Lo corre el scheduler post-cierre.

poller → latido → drenaje → decide DESPERTAR al PM (cambio de zona / deep en COMPRA / regla de salida). Con LOCK
(un solo ciclo a la vez; un reinicio NO duplica) e idempotencia por día. El $0 (poller/latido) + el drenaje
(LLM) corren siempre; el PM se despierta solo si hay motivo (se persiste el motivo para la corrida del PM).
"""
from __future__ import annotations

import argparse
import json
import os
import time
from datetime import date
from pathlib import Path

from backend.agentes.ciclo import correr_ciclo
from backend.agentes.pipeline_estado import PipelineEstado

_LOCK = Path("data/ciclo.lock")
_DESPERTAR = Path("data/despertar_pm.json")
_LOCK_TTL = 3600         # un lock más viejo que esto se considera huérfano (proceso muerto)


def _tomar_lock() -> bool:
    _LOCK.parent.mkdir(parents=True, exist_ok=True)
    if _LOCK.exists() and (time.time() - _LOCK.stat().st_mtime) < _LOCK_TTL:
        return False                       # otro ciclo corriendo (lock vivo)
    _LOCK.write_text(str(os.getpid()))
    return True


def _soltar_lock() -> None:
    try:
        _LOCK.unlink()
    except FileNotFoundError:
        pass


_EJECUTADAS = Path("data/salidas_ejecutadas.json")
_MOTIVOS_NOTIF = Path("data/motivos_notificados.json")


def _dedup_motivos(motivos: list, hoy: date, ventana_dias: int = 7) -> list:
    """P0-2b (review r11): un mismo motivo no despierta dos veces dentro de `ventana_dias` (el mismo 8-K en el
    lookback de 7 días, o un falsador SUSPECTED persistente). Re-despierta si reaparece tras la ventana (recordatorio
    semanal). PURO salvo la persistencia en `_MOTIVOS_NOTIF`."""
    try:
        notif = json.loads(_MOTIVOS_NOTIF.read_text())
    except Exception:  # noqa: BLE001
        notif = {}
    nuevos = []
    for m in motivos:
        last = notif.get(m)
        if last is None or (hoy - date.fromisoformat(last)).days >= ventana_dias:
            nuevos.append(m)
            notif[m] = hoy.isoformat()          # el timestamp se actualiza SOLO cuando despierta
    notif = {k: v for k, v in notif.items() if (hoy - date.fromisoformat(v)).days <= 30}   # prune >30d
    _MOTIVOS_NOTIF.parent.mkdir(parents=True, exist_ok=True)
    _MOTIVOS_NOTIF.write_text(json.dumps(notif, ensure_ascii=False, indent=2), encoding="utf-8")
    return nuevos


def _ya_ejecutadas() -> set:
    try:
        return set(json.loads(_EJECUTADAS.read_text()))
    except Exception:  # noqa: BLE001
        return set()


def _marcar_ejecutadas(claves: set) -> None:
    _EJECUTADAS.parent.mkdir(parents=True, exist_ok=True)
    _EJECUTADAS.write_text(json.dumps(sorted(_ya_ejecutadas() | claves), ensure_ascii=False, indent=2))


def _clave(s) -> str:
    return f"{s.ticker}:{s.fuente}"


def _planear_salidas(duras, ya: set, pesos_actuales: dict) -> tuple:
    """PURO (testeable): dadas las salidas DURAS, las claves YA ejecutadas (ticker:fuente) y los pesos actuales
    de la cartera, devuelve (pesos_finales, claves_nuevas). SOLO SALIDA_TOTAL cuenta (tier B/C despiertan al PM,
    no se auto-ejecutan); IDEMPOTENTE (una salida ya disparada no se repite); toca SOLO el ticker de la salida (el
    resto de la cartera queda igual). Sin salidas nuevas → (None, set())."""
    from backend.agentes.reglas_salida import pesos_tras_salidas
    nuevas = [s for s in duras if s.accion == "SALIDA_TOTAL" and _clave(s) not in ya]
    if not nuevas:
        return None, set()
    return pesos_tras_salidas(pesos_actuales, nuevas), {_clave(s) for s in nuevas}


def _ejecutar_salidas(duras) -> list:
    """Ejecuta SOLO las salidas tier A (SALIDA_TOTAL → vende la posición) en el paper. r10: el determinismo se
    limita a lo catastrófico; tier B/C despiertan al PM. IDEMPOTENTE: una salida ya disparada (por accession/id)
    no se repite. Pesos = valor de mercado / equity; toca SOLO el ticker de la salida (no rebalancea el resto).
    La lógica pura (filtro + idempotencia + pesos) está en `_planear_salidas`; acá va solo el IO."""
    from backend.agentes.datos_reales import abrir_paper, precios_de, recolectar_snapshots
    from backend.agentes.orquestador_decision import ResultadoDecision
    from backend.agentes.paper_pm import ejecutar as ejecutar_paper
    from backend.ledger import core
    ya = _ya_ejecutadas()
    if not any(s.accion == "SALIDA_TOTAL" and _clave(s) not in ya for s in duras):   # nada nuevo → no abrir el paper
        return []
    paper = abrir_paper(capital_inicial=100_000.0, fecha=date.today())
    try:
        tks_pos = list(core.proyectar(paper, {})["posiciones"].keys())
        tks = sorted(set(tks_pos) | {s.ticker.upper() for s in duras if s.accion == "SALIDA_TOTAL"})
        precios = precios_de(recolectar_snapshots(tks))
        proy = core.proyectar(paper, precios)
        equity = proy["equity"] or 1.0
        pesos = {t.upper(): round((pp.shares * precios.get(t.upper(), 0.0)) / equity, 6)
                 for t, pp in proy["posiciones"].items()}        # peso = valor de mercado / equity (.upper: patrón del runner)
        finales, claves = _planear_salidas(duras, ya, pesos)
        if finales is None:
            return []
        res = ResultadoDecision(pesos_objetivo=finales, pesos_finales=finales,
                                caja_final=round(1.0 - sum(finales.values()), 6), clip="none", no_action=False)
        rp = ejecutar_paper(paper, res, precios=precios, fecha_fill=date.today())
        paper.commit()                                         # P0-1: sin commit, close() hace ROLLBACK → la salida
        _marcar_ejecutadas(claves)                             # se perdía. Marcar idempotencia SOLO tras commitear OK.
        return getattr(rp, "fills", [])
    finally:
        paper.close()


def correr(drenar_presupuesto: float = 6.0, con_drenaje: bool = True, despertar_pm: bool = True) -> None:
    if not _tomar_lock():
        print("⚠️  ya hay un ciclo corriendo (lock vivo) — se saltea para no duplicar")
        return
    try:
        from ops.job_fichas import main as _latido_main
        from ops.poller import correr as _poller_correr

        def _poller():
            # el poller ya persiste EN_REVISION + marca el dead-man's-switch; devolvemos lo que importa al ciclo
            from backend.agentes.ficha_store import StoreFichas
            from backend.agentes.poller import pollear
            from backend.agentes.reglas_salida import evaluar_reglas_salida
            from backend.agentes.falsadores import confirmados_para_salida
            from backend.agentes.datos_reales import valor_fn_falsadores
            from backend.services.edgar import get_recent_filings
            store = StoreFichas(); fichas = store.todos()
            # F5 (2ª IA): distinguir 'sin filings' de 'EDGAR caído'. get_recent_filings devuelve [] en ambos; el wrapper
            # chequea que el CIK resuelva — si no, LANZA → pollear lo cuenta como error (baja la cobertura).
            from backend.services.edgar import get_cik

            def _filings(tk):
                if not get_cik(tk):
                    raise RuntimeError(f"no se pudo resolver CIK de {tk} (EDGAR caído / nombre no-SEC)")
                return get_recent_filings(tk, tipos=("8-K", "10-Q", "10-K", "S-1", "S-3", "424B5", "424B3", "424B4"), dias=7)
            rp = pollear(fichas, filings_fn=_filings, hoy=date.today())
            for tk in rp.en_revision:
                store.set(fichas[tk])
            store.guardar()
            # Fase 2 (triangulación): persistir TODO evento detectado en el ledger (nada se olvida; 7.01/8.01 = leads
            # pendientes de evaluar). Best-effort. La capa que EVALÚA materialidad (web/LLM) drena pendientes() aparte.
            try:
                from backend.agentes.evento_ledger import EventoLedger
                nuevos = EventoLedger().registrar(rp.eventos)
                if nuevos:
                    print(f"  eventos nuevos al ledger: {len(nuevos)} ({sorted({e.ticker for e in nuevos})})")
            except Exception as e:  # noqa: BLE001 — el ledger de eventos no debe tumbar el ciclo
                print(f"  aviso: no pude registrar eventos en el ledger: {e}")
            # DEAD-MAN'S SWITCH: solo 'fresco' si el poller VIO ≥95% de los tickers (si EDGAR estuvo caído, NO marca →
            # el candado se cierra en el gate por falta de pipeline fresco, en vez de comprar sobre datos viejos).
            if rp.cobertura_ok():
                PipelineEstado().marcar("poller")
            else:
                print(f"  poller: cobertura {rp.consultados - rp.errores}/{rp.consultados} < 95% — NO marco fresco "
                      f"(dead-man's switch: candado se cierra)")
            from ops.poller import _posiciones
            # REVALIDACIÓN (auditoría 2026-11-27): una ficha NO-tenencia que pasa a EN_REVISION se encola para re-análisis
            # barato → la mejora de fundamentals vuelve a la mesa del PM (hoy desaparecía). Best-effort + tope de costo.
            try:
                from backend.agentes.poller import revalidaciones_a_encolar, revalidaciones_por_tiempo
                from backend.agentes.research_queue import ResearchQueue
                q = ResearchQueue()
                # por ESTADO (todas las EN_REVISION, no solo las de esta llamada) → cacha las que quedaron trabadas.
                for tk in revalidaciones_a_encolar(fichas, posiciones=_posiciones()):
                    q.encolar(tk, origen="REVALIDACION", prioridad="P2",
                              motivo="ficha EN_REVISION por filing material (revalidar fundamentals)")
                # EXTRANJEROS: el poller por evento no los ve (sin filings SEC) → revalidación por TIEMPO (TTL).
                for tk in revalidaciones_por_tiempo(fichas, posiciones=_posiciones(), hoy=date.today()):
                    q.encolar(tk, origen="TTL", prioridad="P2",
                              motivo="extranjero sin filings SEC — revalidación por tiempo (TTL)")
                # Fase 2: EVALUAR los leads del ledger (web liviano) → los materiales encolan revalidación / dejan
                # alerta al PM. Acotado por el tope global del mes (base._gate_presupuesto) + un cupo por corrida.
                try:
                    from backend.agentes.evaluador_eventos import drenar_eventos
                    from backend.agentes.evento_ledger import EventoLedger
                    tesis = {tk.upper(): (getattr(f, "tesis_resumen", "") or "") for tk, f in fichas.items()}
                    res_ev = drenar_eventos(EventoLedger(), tesis_fn=lambda tk: tesis.get(tk.upper(), ""), cap=5)
                    for tk in res_ev["revalidar"]:
                        q.encolar(tk, origen="REVALIDACION", prioridad="P2",
                                  motivo="evento material (evaluado con web) → revalidar la tesis")
                    if res_ev["evaluados"]:
                        print(f"  eventos evaluados: {res_ev['evaluados']} · revalidar={sorted(res_ev['revalidar'])} "
                              f"· alertas={len(res_ev['alertas'])} · ${res_ev['costo']:.2f}")
                except Exception as e:  # noqa: BLE001 — la evaluación de eventos no debe tumbar el ciclo
                    print(f"  aviso: no pude evaluar eventos del ledger: {e}")
                # Fase 2 — GATE DE CONTEXTO POR PRECIO ('¿por qué cayó?'): una ficha VIGENTE que cayó fuerte podría
                # leerse como 'más barata = compra' sin saber la razón. Chequeo web: si la tesis puede estar afectada,
                # se cierra el candado (EN_REVISION) hasta re-deepear. Acotado por el tope global + cupo.
                try:
                    from backend.agentes.gate_contexto import contexto_de_precio, nombres_a_chequear

                    def _var(tk):   # variación ~5 ruedas (caída reciente)
                        h = [d.get("close") for d in (get_price_history_ctx(tk, period="1mo") or []) if d.get("close")]
                        return (h[-1] / h[-6] - 1.0) if len(h) >= 6 and h[-6] else None
                    from backend.services.market_data import get_price_history as get_price_history_ctx
                    for tk in nombres_a_chequear(fichas, _var, umbral_caida=0.15, cap=3):
                        r = contexto_de_precio(tk, variacion_pct=(_var(tk) or 0.0),
                                               tesis_resumen=(getattr(fichas[tk], "tesis_resumen", "") or ""))
                        if r and r.get("tesis_afectada") and fichas[tk].estado == "VIGENTE":
                            fichas[tk].estado = "EN_REVISION"; store.set(fichas[tk]); store.guardar()
                            q.encolar(tk, origen="REVALIDACION", prioridad="P1",
                                      motivo=f"caída de precio con causa (gate contexto): {r.get('razon','')[:120]}")
                            print(f"  gate contexto: {tk} cayó por causa que toca la tesis → EN_REVISION (candado cerrado)")
                except Exception as e:  # noqa: BLE001 — el gate de contexto no debe tumbar el ciclo
                    print(f"  aviso: no pude correr el gate de contexto: {e}")
            except Exception as e:  # noqa: BLE001 — encolar no debe tumbar el ciclo
                print(f"  aviso: no pude encolar revalidaciones: {e}")
            salidas = evaluar_reglas_salida(
                rp.eventos, posiciones=_posiciones(),
                falsadores_confirmados=confirmados_para_salida(
                    fichas, valor_fn=valor_fn_falsadores(), hoy=date.today()))   # P0-2a: no despertar por OK diario
            return {"en_revision": rp.en_revision, "salidas": salidas}

        def _latido():
            _latido_main()                  # recalcula zonas + persiste alertas de cambio de zona
            PipelineEstado().marcar("latido")
            try:
                return list(json.loads((Path("data/alertas_fichas_v2.json")).read_text()).get("alertas", []))
            except Exception:  # noqa: BLE001
                return []

        def _drenar():
            if not con_drenaje:
                return []
            from backend.agentes.drenaje import drenar
            from backend.agentes.research_queue import ResearchQueue
            from ops.drenar_cola import _deep_real
            q = ResearchQueue()
            if not q.pendientes():
                return []
            # F3 (2ª IA): el drenaje NO puede gastar $6/día ciego (~$126/mes vs tope $100) — mata el sobre del comité
            # semanal, que entra en modo corte y saltea el deep por evento de las TENENCIAS. Capea contra lo que queda
            # del MES (misma fuente que el semanal, llm_calls) reservando un colchón para el comité agendado.
            disponible = drenar_presupuesto
            try:
                from backend.agentes.ips import IPS
                from backend.agentes.presupuesto import disponible_para_cola, gastado_mes_usd
                cfg = IPS.cargar().cfg
                disponible = disponible_para_cola(
                    gastado_mes=gastado_mes_usd(date.today()),
                    tope_mes=float(cfg.get("presupuesto_usd_mes", 100.0)),
                    reserva_comite=float(cfg.get("reserva_comite_semanal_usd", 25.0)),
                    tope_diario=drenar_presupuesto)
            except Exception as e:  # noqa: BLE001 — si no se puede leer el mes, cae al tope diario (fail-safe)
                print(f"  aviso: no pude leer el gasto del mes (uso tope diario): {e}")
            if disponible < 2.0:
                print(f"  drenaje saltado: presupuesto del mes agotado (disponible ${disponible:.2f} para la cola)")
                return []
            r = drenar(q, deep_fn=_deep_real, presupuesto_disponible=disponible, costo_estimado=2.0)
            return r.corridos

        res = correr_ciclo(poller_fn=_poller, latido_fn=_latido, drenar_fn=_drenar, pm_fn=None)
        PipelineEstado().marcar("ciclo_diario")

        # AUTO-EJECUCIÓN: SOLO tier A catastrófico (SALIDA_TOTAL por quiebra/restatement). r10: tier B/C despiertan
        # al PM (él + Auditor deciden); el determinismo se limita a lo inequívoco. Idempotente.
        salidas = res.poller.get("salidas") or []
        duras = [s for s in salidas if s.accion == "SALIDA_TOTAL"]
        if duras:
            try:
                _fills = _ejecutar_salidas(duras)
                print(f"⚙️  salidas ejecutadas en el paper: {_fills}")
            except Exception as e:  # noqa: BLE001 — una ejecución que falla no tumba el ciclo
                print(f"⚠️  no pude ejecutar salidas: {e}")

        print(f"EN_REVISION: {res.poller.get('en_revision')} · cambios de zona: {len(res.cambios_zona)} · "
              f"deeps: {len(res.deeps_hechos)}")
        motivos_nuevos = _dedup_motivos(res.motivos_despertar, date.today())   # P0-2b: no repetir el mismo motivo
        if motivos_nuevos:
            _DESPERTAR.write_text(json.dumps({"fecha": date.today().isoformat(),
                                              "motivos": motivos_nuevos}, ensure_ascii=False, indent=2))
            print("🔔 DESPERTAR AL PM:")
            for m in motivos_nuevos:
                print(f"  - {m}")
            if despertar_pm:          # r10 P0-3: el DESPERTAR corre SOLO el PM (su packet), no el comité completo.
                from backend.agentes.disparar_comite import disparar_comite    # los análisis nuevos van por la cola.
                r = disparar_comite(solo_pm=True)
                print(f"\n=== PM DESPERTADO (solo-PM, ok={r['ok']}) ===\n{r['resumen']}")
        elif res.motivos_despertar:
            print(f"motivos ya notificados en los últimos 7 días ({len(res.motivos_despertar)}): no se re-despierta.")
        else:
            print("sin motivo para despertar al PM (válido: no hacer nada).")
    finally:
        _soltar_lock()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--presupuesto", type=float, default=6.0)
    ap.add_argument("--sin-drenaje", action="store_true")
    ap.add_argument("--sin-despertar", action="store_true", help="computa el despertar pero NO dispara el comité")
    a = ap.parse_args()
    correr(a.presupuesto, con_drenaje=not a.sin_drenaje, despertar_pm=not a.sin_despertar)

```