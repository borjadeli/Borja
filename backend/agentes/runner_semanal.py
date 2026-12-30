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


TITULO_AUDITOR = "EL AUDITOR CUESTIONÓ TU PROPUESTA (no es un rechazo: el Auditor no veta; re-decidí UNA vez)"


def _fmt_propuesta(decision) -> str:
    """La propuesta que el Auditor acaba de revisar, para que el PM la re-decida SOBRE ella (auditoría tanda 4, IA2:
    la re-decisión arrancaba de cero — INTR bajó de 4% a 3% sin que la objetaran)."""
    if decision is None:
        return ""
    acc = "\n".join(f"- {a.ticker}: {a.accion} → {a.peso_objetivo:.1%} (conv {a.conviccion_0_1:.2f})"
                    for a in (getattr(decision, "acciones", None) or [])) or "- (sin acciones)"
    rt = str(getattr(decision, "razon_timing", "") or "")
    return (f"TU PROPUESTA ANTERIOR (operar_ahora={getattr(decision, 'operar_ahora', None)}):\n{acc}\n"
            f"Tu razon_timing (inicio): {rt[:1500]}{'…' if len(rt) > 1500 else ''}\n"
            "Lo que el Auditor no objetó no tiene por qué cambiar: si lo cambiás, decí por qué.\n")


def _fmt_objeciones(objeciones, previa=None) -> str:
    """Las objeciones del Auditor, como feedback para que el PM REEVALÚE (doc 85): puede mantener su decisión
    (refutando por escrito) o modificarla. No es una orden del código — es el cuestionamiento del Auditor."""
    cuerpo = "\n".join(f"- [{o.severidad}] {o.tipo}"
                       + (f" ({o.ticker})" if getattr(o, "ticker", None) else "") + f": {o.detalle}"
                       for o in objeciones) or "(sin detalle)"
    return (_fmt_propuesta(previa)
            + "OBJECIONES DEL AUDITOR. Reevaluá cada una: o la REFUTÁS por escrito (y mantenés la acción) o "
              "MODIFICÁS la decisión. No la ignores.\n" + cuerpo)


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
                 sombra_p1_on: bool = False, datos_fn=None, novedades_fn=None, costo_caja_fn=None,
                 reconsideracion_fn=None, pedidos_deep_fn=None, fills_diferidos: bool = False):
        self.research = research
        # 30-12 (IA2 H1): en producción el paper deja órdenes que se llenan a la apertura de la siguiente sesión de su
        # plaza (paper_pm.llenar_pendientes). False (tests y default): fill inmediato al precio de la decisión.
        self.fills_diferidos = fills_diferidos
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
        # Auditoría tanda 2 (IA1 P1.1, caso ERO/Tucumã): `novedades_fn(fichas) -> {TK: [líneas]}` = filings y titulares
        # POSTERIORES al corte del deep, para el packet del PM y la traza del Auditor. OPT-IN (red): None en tests.
        self.novedades_fn = novedades_fn
        self._novedades: dict[str, list[str]] = {}
        # IA2 #8: `costo_caja_fn(cfg, eventos_ledger) -> dict` = rendimiento de la caja + costo de oportunidad vs la
        # canasta benchmark desde que la caja es material. OPT-IN (red): None en tests.
        self.costo_caja_fn = costo_caja_fn
        self._caja_info: dict = {}
        # IA1 §11: `reconsideracion_fn(eventos_ledger, fichas, tenencias, precios) -> [Vendida]` = lo vendido con la
        # condición que dejó el PM + novedades desde la venta. OPT-IN (red): None en tests.
        self.reconsideracion_fn = reconsideracion_fn
        # `pedidos_deep_fn() -> [{ticker, creado, estado, detalle}]`: los SOLICITAR_DEEP recientes del PM y qué pasó
        # con cada uno (política de re-deeps, operador 2026-12-23). None (tests) → sección vacía.
        self.pedidos_deep_fn = pedidos_deep_fn

    def _cargar_alertas(self) -> list[str]:
        if self.alertas_path and self.alertas_path.exists():
            try:
                return list(json.loads(self.alertas_path.read_text(encoding="utf-8")))
            except (OSError, json.JSONDecodeError):
                return []
        return []

    @staticmethod
    def _encolar_solicitudes(solicitudes, ya: set[str]) -> None:
        """SOLICITAR_DEEP (F2, doc 85 §4): el PM pide investigar nombres → Research Queue (origen PM, P2). El motivo se
        guarda pero NO se le pasa al Analista (pedido ciego). `ya` evita re-encolar el mismo ticker en la corrida."""
        for sd in solicitudes:
            tk = str(getattr(sd, "ticker", "") or "").upper()
            if not tk or tk in ya:
                continue
            try:
                from backend.agentes.research_queue import ResearchQueue
                ResearchQueue().encolar(tk, origen="PM", prioridad="P2", motivo=sd.motivo)
                ya.add(tk)
                # ① (auditoría): el pedido del PM también entra al universo (antes iba solo a la cola→ficha).
                from backend.agentes.universo import asegurar_candidata
                from backend.database import session_scope
                with session_scope() as s:
                    asegurar_candidata(s, tk, fuente="pm_deep")
            except Exception as e:  # noqa: BLE001 — encolar no debe tumbar el ciclo
                _log.warning("no pude encolar SOLICITAR_DEEP %s: %s", tk or "?", e)

    def _candado_inputs(self):
        """CANDADO (F1, doc 85): (comprable, admisible_duro, zonas, clase) desde el store de fichas. Lo usan el gate real
        (al momento del gate) y el gate en seco de validar_ips. Si no se puede computar: {} → fail-closed para compras."""
        try:
            from backend.agentes.ficha_store import (StoreFichas, admisible_duro_por_ticker as _admis,
                                                     comprable_por_ticker as _comprable)
            _fichas = StoreFichas().todos()
            return (_comprable(_fichas), _admis(_fichas),   # zona COMPRA blanda: el duro es VIGENTE+datos limpios
                    {tk: f.latido.zona for tk, f in _fichas.items() if getattr(f, "latido", None)},     # P1-4
                    {tk: f.clase_d4 for tk, f in _fichas.items() if getattr(f, "clase_d4", None)})     # r12 #1
        except Exception as e:  # noqa: BLE001
            _log.warning("no pude computar comprable (candado fail-closed): %s", e)
            return {}, {}, {}, {}

    def _plan_anterior(self) -> dict:
        """30-12 (IA1 H2 = IA2 H8): la última decisión de cartera del ledger, para que el PM vea su propio plan."""
        try:
            c = self.decision.ledger.ultima_cartera()
            if c is None:
                return {}
            plan = c.model_dump(mode="json")
            if not plan.get("motivos_gate") and self.alertas_path and Path(self.alertas_path).exists():
                # registros anteriores al 30-12 no guardaban el motivo: se toma de las alertas de esa corrida
                alertas = json.loads(Path(self.alertas_path).read_text(encoding="utf-8")) or []
                des, aut = plan.get("cartera_deseada") or {}, plan.get("cartera_autorizada") or {}
                for tk in des:
                    if abs(des[tk] - aut.get(tk, 0.0)) > 1e-4:
                        propias = [a[len(tk) + 1:].strip() for a in alertas if str(a).startswith(f"{tk}:")]
                        if propias:
                            plan.setdefault("motivos_gate", {})[tk] = propias[-1][:240]
            return plan
        except Exception:  # noqa: BLE001 — contexto; sin el plan el PM decide igual (y queda en el log)
            _log.warning("no pude leer el plan anterior del ledger", exc_info=True)
            return {}

    def _guardar_alertas(self, alertas: list[str]) -> None:
        if not self.alertas_path:
            return
        self.alertas_path.parent.mkdir(parents=True, exist_ok=True)
        self.alertas_path.write_text(json.dumps(alertas, ensure_ascii=False), encoding="utf-8")

    def _estacionar(self, res_dec: ResultadoDecision, contexto: dict[str, ContextoTicker],
                    caja_objetivo: float = 0.0) -> None:
        """r7a #1: aparca el residual de `res_dec.pesos_finales` en ETFs temáticos ponderados por los clusters
        del mapa (sector del nombre). Weighting: por los sectores donde el PM TIENE convicción (nombres con
        peso); si no hay nombres, por la distribución de sectores del universo (contexto). Mutá res_dec.
        `caja_objetivo` (r13): caja PURA que el PM decidió dejar — NO se aparca (residual = 1 − nombres − caja)."""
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
        # r13 B8: la canasta FIJA no necesita clusters (reparte por pesos propios). Solo cortamos si NO hay
        # canasta configurada Y tampoco clusters (ahí no hay con qué repartir).
        if not clusters and not (cfg.get("estacionamiento") or {}).get("canasta_default"):
            return
        finales, caja = aplicar_estacionamiento(nombres, dict(clusters), cfg, caja_macro=caja_objetivo)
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
            # review IA2 #2: un dossier REUTILIZADO del cache no analizó nada nuevo → NO reescribir la ficha (si no,
            # 'lava' una EN_REVISION de vuelta a VIGENTE con el dossier viejo, anulando candado/gate/dilución). El reloj
            # rápido (zona) lo refresca el latido diario igual. Solo persisten las fichas ANALIZADAS este ciclo.
            if getattr(d, "accion", None) == "reutilizado":
                continue
            try:
                vered = d.verif.veredicto
                escribir_ficha_desde_dossier(
                    d.ticker, d.dossier, vered,
                    datos=(self.datos_fn(d.ticker, as_of=hoy) if vered != "fail" else None),
                    notas=list(getattr(d.verif, "notas", []) or []),
                    central_sin_verificar=bool(getattr(d.verif, "central_numerico_sin_verificar", False)),
                    ajustes_rechazados=list(getattr(d.verif, "ajustes_rechazados", None) or []))
                n += 1
            except Exception as e:  # noqa: BLE001 — una ficha que falla no tumba el ciclo
                _log.warning("no pude escribir ficha de %s: %s", getattr(d, "ticker", "?"), e)
        return n

    def _packet_txt(self, pesos: dict, caja_pct: float, equity: float, memo: str, hoy, scores=None,
                    session=None, cargas: dict | None = None, precios: dict | None = None) -> str:
        """Arma + renderiza el PM Decision Packet (r9 P2) desde el store de fichas + el ledger de decisiones.
        `scores`: FilaScore de oportunidades ficha-less (las que NO se mandaron a deep automático) → el PM las ve y
        puede SOLICITAR_DEEP. `session`+`cargas` (D3): calculan el riesgo conjunto (exposición por supuesto +
        correlación empírica). Best-effort: si no hay fichas todavía, devuelve "" (el PM sigue con dossiers + cartera)."""
        try:
            from backend.agentes.estacionamiento import tickers_parking
            from backend.agentes.ficha_store import StoreFichas
            from backend.agentes.packet_pm import construir_packet, render_packet
            fichas = StoreFichas().todos()
            if not fichas:
                _log.info("PM Decision Packet: sin fichas en el store todavía → el PM decide con dossiers + "
                          "cartera (esperado en bootstrap, NO en régimen).")
                return ""
            # Capa 1 de memoria (Parte C §2): tesis original del episodio + última decisión + falsador (vencido?).
            # r13 #8: las tenencias actuales van primero (no se caen del recorte del packet).
            memoria = self.decision.ledger.memoria_por_ticker(hoy=hoy, tenencias=set(pesos))
            # bears de las fichas (perdida_bear del puente) → pérdida por supuesto en el packet (re-audit IA1⊕IA2).
            bears = {tk.upper(): f.puente.perdida_bear for tk, f in fichas.items()
                     if getattr(f, "puente", None) and f.puente.perdida_bear is not None}
            exposicion, correlaciones = self._riesgo_conjunto(pesos, cargas or {}, session, bears=bears)
            track = self._track_decisiones(precios or {})
            # Inventario de dossiers del comité (doc 85 F2): el PM ve los nombres YA analizados sin ficha viva para
            # dirigir SOLICITAR_DEEP (refresco). Best-effort: si no se puede leer el cache, el packet igual se arma.
            dossiers = {}
            try:
                from backend.agentes.orquestador import CacheDossiers, _CACHE_PATH
                from backend.agentes.verificador import resumen_verificacion, texto_verificacion
                dossiers = {tk: {"fecha": getattr(e, "fecha", None),
                                 "veredicto": getattr(getattr(e, "verif", None), "veredicto", None),
                                 # IA1 tanda 2 §10: cuántos números se contrastaron (y contra qué)
                                 "verificacion": (texto_verificacion(resumen_verificacion(
                                                      e.verif, getattr(e, "dossier", None)))
                                                  if getattr(e, "verif", None) is not None else None)}
                            for tk, e in CacheDossiers(path=_CACHE_PATH).todos().items()}
            except Exception:  # noqa: BLE001 — el inventario de dossiers es contexto, no debe tumbar el packet
                _log.warning("no pude leer el cache de dossiers para el packet", exc_info=True)
            # NOVEDADES posteriores al deep (IA1 P1.1): tenencias + fichas VIGENTES (lo que el PM puede operar hoy).
            self._novedades = {}
            if self.novedades_fn is not None:
                try:
                    _pos = {t.upper() for t in pesos}
                    _scope = {tk: f for tk, f in fichas.items()
                              if tk.upper() in _pos or getattr(f, "estado", None) == "VIGENTE"}
                    self._novedades = self.novedades_fn(_scope) or {}
                except Exception:  # noqa: BLE001 — contexto; sin red el PM decide igual (y queda en el log)
                    _log.warning("no pude armar las novedades posteriores al deep", exc_info=True)
            self._caja_info = {}
            if self.costo_caja_fn is not None:
                try:
                    self._caja_info = self.costo_caja_fn(self.decision.ips.cfg, self.decision.ledger._eventos()) or {}
                except Exception:  # noqa: BLE001 — contexto; sin red el PM decide igual (y queda en el log)
                    _log.warning("no pude calcular el rendimiento/costo de la caja", exc_info=True)
            vendidas = []
            if self.reconsideracion_fn is not None:
                try:
                    vendidas = self.reconsideracion_fn(self.decision.ledger._eventos(), fichas,
                                                       {t.upper() for t in pesos}, precios or {}) or []
                except Exception:  # noqa: BLE001 — contexto; sin red el PM decide igual (y queda en el log)
                    _log.warning("no pude armar la reconsideración de vendidas", exc_info=True)
            pedidos = []
            if self.pedidos_deep_fn is not None:
                try:
                    pedidos = self.pedidos_deep_fn() or []
                except Exception:  # noqa: BLE001 — contexto; sin la cola el PM decide igual (y queda en el log)
                    _log.warning("no pude leer los pedidos de deep del PM", exc_info=True)
            pack = construir_packet(fichas=fichas, posiciones=pesos, caja_pct=caja_pct, equity=equity,
                                    scores=scores, memo_macro=memo, decisiones_previas=list(memoria.values()),
                                    tickers_etf=tickers_parking(self.decision.ips.cfg), as_of=hoy,
                                    exposicion_supuestos=exposicion, correlaciones=correlaciones,
                                    track_decisiones=track, dossiers=dossiers, novedades=self._novedades,
                                    caja_info=self._caja_info, vendidas=vendidas, pedidos_deep=pedidos,
                                    plan_anterior=self._plan_anterior(), precios_corte=precios)
            return render_packet(pack)
        except Exception:  # noqa: BLE001 — el packet es contexto; si falla el PM decide igual, PERO NO en silencio
            # Fix 0 (spec Parte C §0): el except mudo dejaba al PM decidir CIEGO sin que nadie se enterara.
            # Ahora falla FUERTE: queda en el log con traceback para saber que la memoria/fichas NO llegaron.
            _log.error("FALLÓ armar el PM Decision Packet → el PM decide SIN memoria ni fichas este ciclo. "
                       "Esto NO debería pasar en régimen; revisar el traceback:", exc_info=True)
            return ""

    def _track_decisiones(self, precios: dict) -> list:
        """Parte C Capa 2 (doc 93 §5): track por tipo de decisión (excedente vs contrafáctual) para que el PM
        calibre. Best-effort: sin ledger/precios, lista vacía."""
        try:
            from backend.eval.feedback_decisiones import track_por_tipo
            return track_por_tipo(self.decision.ledger, precios or {})
        except Exception:  # noqa: BLE001 — es contexto; si falla el PM decide igual
            _log.warning("C3: no se pudo calcular el track de decisiones", exc_info=True)
            return []

    def _riesgo_conjunto(self, pesos: dict, cargas: dict, session, bears: dict | None = None) -> tuple[list, list]:
        """D3 (doc 95 §3): exposición por SUPUESTO (reusa factores_carga) + PÉRDIDA por supuesto (Σ peso·carga·|bear|,
        re-audit IA1⊕IA2 — cuantifica el control que reemplaza al per-nombre) + correlación empírica 60/120d de las
        tenencias (reusa la serie de precios ajustados). Puro best-effort: si no hay cargas/serie, listas vacías."""
        from backend.agentes.auditoria_cartera import (correlacion_pares, mapa_exposicion, perdida_por_factor,
                                                       perdidas_por_nombre)
        exposicion = mapa_exposicion(pesos, cargas) if cargas else []
        if exposicion and bears:                       # adjunta la pérdida del NAV si falla cada supuesto
            perd = perdida_por_factor(pesos, cargas, bears)
            por_nombre = perdidas_por_nombre(pesos, cargas, bears)
            for e in exposicion:
                e.perdida = perd.get(e.factor)
                e.perdidas_nombre = por_nombre.get(e.factor, {})
        correlaciones: list = []
        tenidas = [tk for tk, w in pesos.items() if w > 0]
        if session is not None and len(tenidas) >= 2:
            try:
                from backend.agentes import precios_ajustados
                series = {tk: precios_ajustados.serie(session, tk) for tk in tenidas}
                series = {tk: s for tk, s in series.items() if s}
                vistos: set = set()
                # 120d (señal estable) primero; 60d solo para pares sin historia suficiente a 120d.
                for vent, min_obs in ((120, 40), (60, 25)):
                    for a, b, r, n in correlacion_pares(series, ventana=vent, min_obs=min_obs, umbral=0.6):
                        if (a, b) in vistos:
                            continue
                        vistos.add((a, b))
                        correlaciones.append((a, b, r, vent, n))
            except Exception:  # noqa: BLE001 — la correlación es contexto; si falla, el PM decide igual
                _log.warning("D3: no se pudo calcular la correlación empírica de las tenencias", exc_info=True)
        return exposicion, correlaciones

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
        # IA1 H4 = IA2 4.1 (23-12): las cargas de factor de las FICHAS (toda la cartera + vigentes) se cargan ANTES de
        # armar el packet. Antes se completaban después (en el bloque del candado) → en --solo-pm el PM no veía el
        # RIESGO CONJUNTO que su prompt promete, y el Auditor no recibía factores.
        _completar_cargas_desde_fichas(cargas_por_ticker)
        packet_txt = self._packet_txt(pesos_actual, caja_pct, _equity, memo_txt, hoy, scores=scores_oportunidad,
                                       session=session, cargas=cargas_por_ticker, precios=precios)

        # 3. PM decide (con las ops ya usadas en la semana para su dry-run y las alertas previas).
        _ultima = {}                       # la última propuesta del PM = la que el gate/Auditor acaba de revisar

        # 3bis. Verificación CIEGA (F3, doc 83 §4): solo sobre lo que el PM quiere COMPRAR/AUMENTAR. El canal ciego
        # re-extrae la evidencia primaria SIN ver el dossier; si no reconcilia (FAIL) el gate bloquea el aumento.
        # 30-12 (IA2 H9; corrida 29-12): antes corría DESPUÉS de que el PM emitía → validar_ips le decía "autorizado" y
        # el gate real bloqueaba ON por la ciega: el PM escribió "validadas sin recortes" y nunca lo supo. Y un nombre
        # nuevo de la re-decisión no pasaba por la ciega. Ahora: UN cache por corrida, que llenan validar_ips, la
        # decisión y las re-decisiones (cada ticker se verifica una vez). Fail-open ante error (no tumba el ciclo); la
        # AUSENCIA de verificación no es PASS (no desbloquea nada: el gate solo frena los FAIL explícitos).
        ciego_vered: dict[str, str] = {}
        self.decision._ciego_notas = getattr(self.decision, "_ciego_notas", None) or {}

        def _ciego(tickers) -> dict[str, str]:
            nuevos = sorted({t.upper() for t in (tickers or [])} - set(ciego_vered))
            if self.verif_ciego_fn is not None and nuevos:
                try:
                    from backend.agentes.ficha_store import StoreFichas
                    vcs = self.verif_ciego_fn(nuevos, StoreFichas().todos(), hoy.isoformat())
                    for tk, vc in vcs.items():
                        ciego_vered[tk.upper()] = vc.veredicto
                        self.decision._ciego_notas[tk.upper()] = "; ".join(
                            f"{d.campo}: {d.nota}" for d in vc.discrepancias if d.tipo != "incompleta")
                        if vc.veredicto != "PASS":
                            _log.warning("verificación ciega %s = %s: %s", tk, vc.veredicto,
                                         "; ".join(f"{d.campo}({d.severidad})" for d in vc.discrepancias))
                except Exception as e:  # noqa: BLE001 — la verificación ciega no debe tumbar el ciclo
                    _log.warning("verificación ciega falló (fail-open): %s", e)
            return ciego_vered

        def _validar_gate(pesos: dict[str, float]) -> dict:
            # IA1 H11 (23-12): validar_ips corre el MISMO gate que la orden real, en seco (no registra nada).
            c = self._candado_inputs() if self.candado_on else (None, None, {}, {})
            _ciego([t for t, w in pesos.items() if w > pesos_actual.get(t, pesos_actual.get(t.upper(), 0.0)) + 1e-9])
            r = _gate_en_seco(self.decision, pesos, pesos_actual, contexto=contexto, flags=flags, hoy=hoy,
                              cargas=cargas_por_ticker, comprable=c[0], pipeline_fresco=self.pipeline_fresco,
                              admis=c[1], clase=c[3], verifs=verifs, nav=_equity, precios=precios,
                              ciego=dict(ciego_vered))
            r.update(tabla_por_nombre(r.get("pesos_autorizados") or {}, _puentes()))
            return r

        _cache_puentes: dict = {}

        def _puentes() -> dict:
            if not _cache_puentes:
                try:
                    from backend.agentes.ficha_store import StoreFichas
                    for tk_f, f in StoreFichas().todos().items():
                        if getattr(f, "puente", None) is not None:
                            _cache_puentes[tk_f.upper()] = (f.puente.retorno_esperado, f.puente.perdida_bear)
                except Exception:  # noqa: BLE001 — la tabla es contexto del dry-run
                    _log.warning("validar_ips: no pude leer los puentes de las fichas", exc_info=True)
            return _cache_puentes

        # 29-12: cuánto del NAV es UNA acción de cada tenencia (CSU.TO = 1,9%: el 11% que eligió dos veces no existía).
        _lote = ({t: precios[t.upper()] / _equity for t in pesos_actual if (precios.get(t.upper()) or 0) > 0}
                 if _equity and _equity > 0 else {})

        def _pm(feedback: str = "", **kw):
            d = self.pm.decidir(dossiers=dossiers, cartera_actual=pesos_actual, caja_actual=caja_pct,
                                contexto=contexto, memo_macro=memo_txt, hit_rate_resumen=hr,
                                ops_semana_previas=ops_previas, alertas_previas=alertas_previas,
                                packet_txt=packet_txt, feedback=feedback, validar_gate_fn=_validar_gate,
                                lote_pct=_lote, **kw)
            if d is not None:
                _ultima["d"] = d
            return d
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
        _encolados_pm: set[str] = set()
        self._encolar_solicitudes(getattr(decision, "solicitudes_deep", None) or [], _encolados_pm)

        # 3bis. Verificación ciega de lo que la decisión compra (lo que ya pasó por validar_ips sale del cache).
        if decision is not None:
            _ciego([a.ticker for a in decision.acciones if a.accion in ("comprar", "aumentar")])

        # 3ter. CANDADO (F1, doc 85): comprable = ficha VIGENTE en zona COMPRA + datos limpios (lo computa el store).
        # Se consulta AL MOMENTO DEL GATE (no del packet). pipeline_fresco = dead-man's-switch (opt-in vía caller).
        comprable_tk: dict[str, bool] | None = None
        admis_duro_tk: dict[str, bool] | None = None
        zonas_tk: dict[str, str] = {}
        clase_tk_ficha: dict[str, str] = {}
        filings_nuevos: dict[str, bool] = {}   # IA1: filing posterior a la última decisión → etiqueta cambios_opinion
        if self.candado_on:
            comprable_tk, admis_duro_tk, zonas_tk, clase_tk_ficha = self._candado_inputs()

        # D.1 (re-audit IA1): el contexto AUXILIAR de cambios_opinion (filings_nuevos) va en SU PROPIO try — un
        # fallo acá NO debe vaciar comprable_tk/admis_duro_tk ni bloquear las compras (no es admisibilidad). Mide
        # si la evidencia de la ficha (conocido_hasta) es posterior a la última decisión sobre el nombre.
        try:
            from backend.agentes.ficha_store import StoreFichas as _SF
            from backend.eval.cambios_opinion import previas_desde_ledger as _prev_fn
            _prev = _prev_fn(self.decision.ledger)
            for tk, f in _SF().todos().items():
                ch, pv = getattr(f, "conocido_hasta", None), _prev.get(tk.upper())
                if ch and pv and str(ch) > str(pv.ciclo):
                    filings_nuevos[tk.upper()] = True
        except Exception:  # noqa: BLE001 — contexto auxiliar; no afecta la admisibilidad
            _log.warning("no pude computar filings_nuevos (contexto cambios_opinion)", exc_info=True)

        # TRAZA para el ledger y el Auditor (auditoría tanda 2, IA1 P0.3 / IA2 #6): hash + veredicto + estado de ficha +
        # convicción del Analista de TODO lo que tiene dossier (no solo las VIGENTES). NO toca `verifs` (gate).
        traza: dict[str, dict] = {}
        try:
            from backend.agentes.ficha_store import StoreFichas as _SFt
            from backend.agentes.packet_pm import _lineas_puente
            _estados = {tk.upper(): getattr(f, "estado", None) for tk, f in _SFt().todos().items()}
            _cache = getattr(self.research, "cache", None)
            for tk, e in ((_cache.todos() if _cache is not None else {}) or {}).items():
                tku = tk.upper()
                _dz = getattr(e, "dossier", None)
                traza[tku] = {"hash": getattr(e, "hash", None),
                              "verif": getattr(getattr(e, "verif", None), "veredicto", None),
                              "conviccion_analista": getattr(_dz, "conviccion_0_1", None),
                              "estado_ficha": _estados.get(tku),
                              # IA1 H7 (23-12): el Auditor ve lo que el dossier ya trae (red flags + catalizadores)
                              "red_flags": [f"{r.tipo}[{r.severidad}]" for r in (getattr(_dz, "red_flags", None) or [])][:6],
                              "catalizadores": [f"{c.fecha_esperada or 's/f'} {c.descripcion[:100]}"
                                                for c in (getattr(_dz, "catalizadores", None) or [])][:4]}
            for tku, est in _estados.items():
                traza.setdefault(tku, {"estado_ficha": est})
            # IA1+IA2 (consulta forward-looking 23-12): el Auditor puede objetar la ESPERA → necesita ver qué rinde cada
            # ficha vigente que el PM no compró. Contexto, no regla (no hay cuota ni ranking que decida).
            for tku, f in _SFt().todos().items():
                if getattr(f, "estado", None) == "VIGENTE" and getattr(f, "puente", None) is not None:
                    traza.setdefault(tku.upper(), {}).update(
                        ret_esp=f.puente.retorno_esperado, bear=f.puente.perdida_bear,
                        zona=getattr(getattr(f, "latido", None), "zona", None), clase=getattr(f, "clase_d4", None),
                        # 30-12 (IA1 H7 = IA2 H4): las líneas ⚖ que ve el PM (instrumentos YA incluidos por escenario,
                        # ajustes del balance). Sin ellas el Auditor trató el autorizado de SMCI como emisión nueva.
                        lineas_puente=_lineas_puente(f))
            for tku in hashes:                                  # lo de ESTE ciclo manda sobre el cache
                traza.setdefault(tku, {})["hash"] = hashes[tku]
            for tku in verifs:
                traza.setdefault(tku, {})["verif"] = verifs[tku]
            for tku, ls in (self._novedades or {}).items():      # el Auditor ve qué salió DESPUÉS del deep
                traza.setdefault(tku.upper(), {})["novedades"] = list(ls)[:3]
            if self._caja_info:                                     # IA2 #8: el Auditor ve cuánto rinde/cuesta la caja
                from backend.agentes.costo_caja import render_caja
                traza.setdefault("CAJA", {})["caja"] = " ".join(x.strip() for x in render_caja(self._caja_info))
        except Exception:  # noqa: BLE001 — la traza es registro, no admisibilidad: un fallo no frena la decisión
            _log.warning("no pude armar la traza de dossiers para el ledger", exc_info=True)

        # 4. Gate duro del IPS + Auditor + ledger; re-propuesta UNA vez si el gate rechaza aumentos (1d). Y, si el
        # Auditor objeta (media+), el PM REEVALÚA una vez (doc 85): mantiene refutando o modifica (reevaluar_auditor_fn).
        res_dec = self.decision.procesar(
            decision, cartera_actual=pesos_actual, caja_actual=caja_pct, contexto=contexto, ciclo=ciclo,
            hoy=hoy, precios=precios, dossier_hash_por_ticker=hashes, verif_por_ticker=verifs,
            comprable_por_ticker=comprable_tk, pipeline_fresco=self.pipeline_fresco,
            admisible_duro_por_ticker=admis_duro_tk, nav_usd=_equity,
            flags_por_ticker=flags, ciego_por_ticker=ciego_vered, verif_ciego_fn=_ciego,
            clasif_por_ticker=clasif_por_ticker, bull_por_ticker=bull_por_ticker,
            cargas_por_ticker=cargas_por_ticker,
            factores_por_ticker={tk: [f for f, c in cg.items() if c and c > 0] for tk, cg in cargas_por_ticker.items()},
            memo_macro=memo_txt, repropuesta_fn=lambda holg: _pm(feedback=_fmt_holguras(holg)),
            reevaluar_auditor_fn=lambda objs: _pm(feedback=_fmt_objeciones(objs, previa=_ultima.get("d")),
                                                  feedback_titulo=TITULO_AUDITOR),
            zonas_por_ticker=zonas_tk, clase_por_ticker=clase_tk_ficha,
            falsador_dossier_por_ticker=fals_dossier, filings_nuevos=filings_nuevos, traza_por_ticker=traza)

        # 4-bucle. Los deeps de la decisión FINAL (tras re-evaluar por el Auditor / re-propuesta) también van a la cola.
        self._encolar_solicitudes(getattr(res_dec, "solicitudes_deep_final", None) or [], _encolados_pm)

        # 4bis. NADA se invierte solo (directiva operador 2026-12-09): el código ya NO aparca el residual en
        # ETFs ("no comprar ETFs porque no sabemos qué hacer con la plata"). El PM decide TODO el capital —
        # empresas, y el residual que no despliega queda en CAJA (su decisión, justificada en razon_timing). El
        # `_estacionar` queda disponible solo para la cartera de CONTROL (benchmark), no para el libro del PM.
        # (Paso 2: que el PM pueda comprar ETFs de la canasta como acción EXPLÍCITA y justificada.)

        # 5. Paper + persistir alertas para la corrida siguiente (item 5).
        paper = ejecutar_paper(session, res_dec, precios=precios, fecha_fill=hoy, comision=comision,
                               decision_ids=res_dec.decision_id_por_ticker, precios_meta=precios_meta,
                               diferido=self.fills_diferidos, ciclo=ciclo)
        res_dec.alertas += list(getattr(paper, "redondeos", None) or [])   # el PM lo ve en la próxima corrida
        if getattr(paper, "ordenes", None):
            res_dec.alertas.append(
                "órdenes enviadas (se llenan a la apertura de la próxima sesión de cada plaza, con costo; si la próxima "
                "corrida opera antes de que se llenen, las reemplaza: incluí en tus pesos lo que quieras mantener): "
                + ", ".join(f"{o['lado']} {o['ticker']} {o['shares']} acc" for o in paper.ordenes))
        self._guardar_alertas(res_dec.alertas)

        # IA2 6.8: la decisión FINAL (tras re-propuesta / re-evaluación por el Auditor), no la primera propuesta.
        return ResultadoRunner(research=research, decision=_ultima.get("d") or decision, resultado_decision=res_dec,
                               paper=paper, hit_rate_resumen=hr,
                               dossiers_considerados=[d.ticker for d, _ in dossiers])


def _completar_cargas_desde_fichas(cargas_por_ticker: dict) -> None:
    """r12 #2: cargas de factor de TODA la cartera desde las fichas (no solo lo re-analizado). Best-effort."""
    try:
        from backend.agentes.ficha_store import StoreFichas
        for tk, f in StoreFichas().todos().items():
            fc = getattr(f, "factores_carga", None)
            if fc and tk.upper() not in cargas_por_ticker:
                cargas_por_ticker[tk.upper()] = dict(fc)
    except Exception:  # noqa: BLE001 — si no se puede, el gate igual es fail-closed para aumentos sin cargas
        _log.warning("no pude completar las cargas de factor desde las fichas", exc_info=True)


def tabla_por_nombre(pesos: dict[str, float], puentes: dict) -> dict:
    """30-12 (IA2 H8): lo que la cartera autorizada implica, por nombre — peso, retorno esperado y pérdida bear de la
    ficha, y cuánto del NAV cuesta ese bear (peso × |bear|) — más el total. Datos, no un tope."""
    filas, ret_pond, costo_total, sin_ficha = [], 0.0, 0.0, []
    for t, w in sorted(pesos.items(), key=lambda kv: -kv[1]):
        ret, bear = puentes.get(t.upper(), (None, None))
        costo = round(w * abs(bear), 4) if isinstance(bear, (int, float)) else None
        filas.append({"ticker": t, "peso": round(w, 4), "ret_esp": ret, "bear": bear, "costo_bear_nav": costo})
        if isinstance(ret, (int, float)):
            ret_pond += w * ret
        else:
            sin_ficha.append(t)
        costo_total += costo or 0.0
    return {"por_nombre": filas,
            "resumen_por_nombre": {"invertido": round(sum(pesos.values()), 4),
                                   "ret_esp_aporte_nav": round(ret_pond, 4),
                                   "costo_bear_total_nav": round(costo_total, 4),
                                   **({"sin_ficha": sin_ficha} if sin_ficha else {})}}


def _gate_en_seco(orq, pesos: dict[str, float], cartera: dict[str, float], *, contexto, flags, hoy, cargas, comprable,
                  pipeline_fresco, admis, clase, verifs, nav, precios: dict[str, float] | None = None,
                  ciego: dict[str, str] | None = None) -> dict:
    """validar_ips = el gate real (IA1 H11, 23-12). Arma las órdenes que llevan de `cartera` a `pesos` y corre
    `OrquestadorDecision._gate` (lectura pura: no registra ni ejecuta). Devuelve lo que se autorizaría."""
    from backend.agentes.schemas import AgentMeta, Falsador, PMAccion, PMDecision
    acciones = []
    for tk in sorted(set(pesos) | set(cartera)):
        w, cur = float(pesos.get(tk, 0.0)), float(cartera.get(tk, 0.0))
        if abs(w - cur) <= 0.001:      # una diferencia de redondeo (0,1% del NAV) no es una orden
            continue
        acc = ("comprar" if cur <= 0 else "aumentar") if w > cur else ("vender" if w <= 0 else "recortar")
        acciones.append(PMAccion(ticker=tk, accion=acc, peso_objetivo=min(max(w, 0.0), 1.0), conviccion_0_1=0.5,
                                 por_que_ese_tamano="(validar_ips)", tesis="(validar_ips)",
                                 falsador=Falsador(afirmacion="(validar_ips)", fecha_limite="2099-12-31",
                                                   que_lo_mataria="(validar_ips)"),
                                 que_me_haria_vender="(validar_ips en seco)"))
    dec = PMDecision(meta=AgentMeta(agent="pm", prompt_version="validar_ips", model="-"), acciones=acciones,
                     respuestas_flags=[], operar_ahora=True, razon_timing="validar_ips")
    orq._nav_usd = nav
    orq._precios_usd = {t.upper(): p for t, p in (precios or {}).items()}   # acciones enteras, igual que la orden real
    r = orq._gate(dec, dict(cartera), contexto, flags or {}, hoy, {t.upper(): v for t, v in (ciego or {}).items()},
                  cargas, comprable, pipeline_fresco, admis, clase or {}, verifs)
    return {"pesos_autorizados": {t: round(w, 4) for t, w in sorted(r.pesos_finales.items())},
            "caja_autorizada": round(r.caja_final, 4), "clip": r.clip, "rechazo_agregado": r.no_action,
            "recortes_y_bloqueos": list(r.alertas)}
