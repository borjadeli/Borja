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
from backend.agentes.ips import IPS, ContextoTicker, Violacion, fuera_de_banda, tope_por_tamano
from backend.agentes.ledger_decisiones import LedgerDecisiones
from backend.agentes.schemas import AuditReport, PMDecision

_AUMENTOS = {"comprar", "aumentar"}
_REDUCCIONES = {"vender", "recortar"}
_OPS_QUE_MUEVEN = _AUMENTOS | _REDUCCIONES
# auditoría capa de decisión (IA2 6.2a, 23-12): "mantener" y "caja" sobre un ticker CONSERVAN la posición exacta. Antes el
# gate decidía por diferencia de peso → "mantener INTR 3%" sobre un 3,013% real vendió 4 acciones, y "caja" sobre una
# tenencia la liquidaba. Mover el peso requiere comprar/aumentar/recortar/vender.
_CONSERVAN = {"mantener", "caja"}
_GRUPO_REGLAS = {"max_por_sector", "max_por_cuello"}


def aplicar_decision(cartera_actual: dict[str, float], acciones) -> dict[str, float]:
    """Cartera-objetivo NAIVE (pre-gate), para reporte."""
    pesos = {t.upper(): w for t, w in cartera_actual.items() if w > 0}
    for a in acciones:
        tk = a.ticker.upper()
        if a.accion in _CONSERVAN:          # IA2 6.2a: mantener/caja conservan la posición tal cual
            continue
        if a.accion == "vender" or a.peso_objetivo <= 0:
            pesos.pop(tk, None)
        else:
            pesos[tk] = a.peso_objetivo
    return {t: w for t, w in pesos.items() if w > 0}


def _inadmisible(ctx: ContextoTicker | None, ips: IPS) -> bool:
    """Fuera de la banda del IPS (misma regla que IPS.validar). Bug 2026-12-23: acá un gigante (>techo) era SIEMPRE
    inadmisible aunque `gigantes_comprables: true` (r6 #6 solo había tocado ips.py) → el PM nunca podía abrirlo."""
    if ctx is None:
        return False
    if fuera_de_banda(ctx.market_cap, ips.cfg):
        return True
    adv_min = float(ips.cfg.get("adv_min_usd", 0.0))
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


def tickers_demorados(auditoria: AuditReport | None, decision: PMDecision, cartera: dict[str, float],
                      pesos_finales: dict[str, float]) -> list[str]:
    """Compras que una objeción ALTA del Auditor demora 1 ciclo (auditoría tanda 3, B7 — convergencia IA1+IA2).

    Antes: una ALTA cualquiera demoraba TODOS los aumentos. El 22-12 una ALTA sobre ICHR (que el gate ya había
    bloqueado por falta de cargas de factor) frenó también AG1.DE → 100% caja. Ahora la demora es POR ORDEN:
    - ALTA con `ticker` de una orden de la decisión → demora solo ESA compra (si es un aumento).
    - ALTA con `ticker` de una tenencia que la decisión no toca → no demora compras de otros nombres.
    - ALTA SIN ticker (sobre la cartera entera) o con un ticker que no está ni en la decisión ni en la cartera (mal
      escrito: no se sabe a qué apunta) → demora TODAS las compras (fail-safe, como antes). La auditoría que no
      completó (truncación) ya viene como ALTA sin ticker → bloquea todo.
    Aumento = orden rotulada comprar/aumentar o cuyo peso final sube respecto de la cartera (como clasifica el gate)."""
    if auditoria is None:
        return []
    # R9 (operador 23-12, auditoría tanda 4 IA1+IA2): una ALTA por DISCREPANCIA DE INVERSIÓN ya no demora (el PM la
    # re-decide). Demoran solo las fallas de PROCESO (auditoría truncada / sin web: `proceso=True`, las pone el código)
    # y las de VERIFICACIÓN (un dato central que no se sostiene: hecho, no juicio).
    altas = [o for o in auditoria.objeciones if o.severidad == "alta"
             and (getattr(o, "proceso", False) or getattr(o, "tipo", "") == "verificacion_fallida")]
    if not altas:
        return []
    aumentos = [a.ticker.upper() for a in decision.acciones
                if a.accion in _AUMENTOS
                or pesos_finales.get(a.ticker.upper(), 0.0) > cartera.get(a.ticker.upper(), 0.0) + 1e-9]
    aumentos = list(dict.fromkeys(aumentos))
    conocidos = {a.ticker.upper() for a in decision.acciones} | {t.upper() for t in cartera}
    apuntadas: set[str] = set()
    for o in altas:
        tk = (getattr(o, "ticker", None) or "").strip().upper()
        if not tk or tk not in conocidos:
            return aumentos                      # alcance cartera (o ticker irreconocible) → todas, fail-safe
        apuntadas.add(tk)
    return [t for t in aumentos if t in apuntadas]


@dataclass
class ResultadoDecision:
    pesos_objetivo: dict[str, float]
    pesos_finales: dict[str, float]
    caja_final: float
    clip: str                                  # none | local_simple | agregada
    no_action: bool                            # True si cayeron aumentos (agregado)
    auditoria: AuditReport | None = None
    # tanda 3 (B5): la 1ª auditoría, cuando el PM re-decidió y hubo re-auditoría (si no, None: `auditoria` es la única)
    auditoria_inicial: AuditReport | None = None
    demoradas: list[str] = field(default_factory=list)
    alertas: list[str] = field(default_factory=list)
    entradas_fuera_de_zona: list[str] = field(default_factory=list)   # aumentos admitidos NO en zona COMPRA (r11 P1-4)
    holguras: list[Violacion] = field(default_factory=list)   # para la re-propuesta del PM
    decision_ids: list[str] = field(default_factory=list)
    decision_id_por_ticker: dict[str, str] = field(default_factory=dict)   # ticker→decision_id (link fill↔decisión, I2/I3)
    reevaluado_por_auditor: bool = False     # el PM re-decidió tras una objeción media+ del Auditor (doc 85)
    # deeps de la decisión FINAL (tras re-propuesta/re-evaluación): el runner encola también estos (bug 2026-12-21:
    # solo se encolaban los de la 1ª propuesta → MOD, pedido tras aceptar al Auditor, no entraba a la cola).
    solicitudes_deep_final: list = field(default_factory=list)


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
                 memo_macro: str = "", repropuesta_fn=None, reevaluar_auditor_fn=None, nav_usd: float | None = None,
                 zonas_por_ticker: dict[str, str] | None = None,
                 clase_por_ticker: dict[str, str] | None = None,
                 falsador_dossier_por_ticker: dict[str, dict] | None = None,
                 filings_nuevos: dict[str, bool] | None = None,
                 traza_por_ticker: dict[str, dict] | None = None,
                 verif_ciego_fn=None) -> ResultadoDecision:
        hoy = hoy or date.today()
        self._nav_usd = nav_usd           # NAV en USD para el límite pct_adv_max (lo lee `_gate`)
        # TRAZA (auditoría tanda 2, IA1 P0.3 / IA2 #6): hash + veredicto + estado de la ficha + convicción del Analista
        # de TODO lo que tiene dossier, incluidas las fichas NO VIGENTES. Solo para el LEDGER y el Auditor — NO entra a
        # `verifs` (que autoriza compras en el gate: ampliarlo aflojaría el candado). Las ventas de HIMS/OSCR del 21-12
        # quedaron sin dossier_hash ni verif_veredicto porque `verifs`/`hashes` solo traían las VIGENTES.
        self._traza = {t.upper(): dict(v) for t, v in (traza_por_ticker or {}).items()}
        # P0.2 (doc 91): falsador ESTRUCTURADO del dossier por ticker (fuente de verdad, no el texto libre del PM).
        fals_dossier = {t.upper(): v for t, v in (falsador_dossier_por_ticker or {}).items()}
        cartera = {t.upper(): w for t, w in cartera_actual.items() if w > 0}
        precios = {t.upper(): p for t, p in (precios or {}).items()}
        self._precios_usd = precios       # acciones enteras en `_gate` (los mismos precios que usa el paper)
        hashes = {t.upper(): h for t, h in (dossier_hash_por_ticker or {}).items()}
        verifs = {t.upper(): v for t, v in (verif_por_ticker or {}).items()}
        flags = {t.upper(): list(f) for t, f in (flags_por_ticker or {}).items()}
        ciego = {t.upper(): v for t, v in (ciego_por_ticker or {}).items()}   # F3: veredicto del Verificador ciego

        def _ciego_de(dec) -> dict[str, str]:
            # 30-12 (IA2 H9): un nombre que aparece recién en la re-decisión también pasa por la ciega (antes el 2º gate
            # reusaba el dict de la 1ª propuesta y el nombre nuevo entraba sin esa verificación).
            if verif_ciego_fn is not None and dec is not None:
                nuevos = [a.ticker for a in dec.acciones if a.accion in _AUMENTOS and a.ticker.upper() not in ciego]
                if nuevos:
                    ciego.update({t.upper(): v for t, v in (verif_ciego_fn(nuevos) or {}).items()})
            return ciego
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

        # operar_ahora=False → no se ejecuta capital. Risk3 (directiva 'la caja se justifica IGUAL que una
        # empresa', triangulación 2026-12-09): si la caja es MATERIAL y cambió vs la última decisión, el Auditor
        # igual revisa la decisión de CAJA (ya recibe operar_ahora + razon_timing). Selectivo (no cada hold
        # diario) y acotado a 1 llamada (no vuelve al PM) para acotar el costo.
        if not decision.operar_ahora:
            res = ResultadoDecision(pesos_objetivo=aplicar_decision(cartera, decision.acciones),
                                    pesos_finales=dict(cartera), caja_final=caja_actual, clip="none",
                                    no_action=False, alertas=["PM no opera ahora (operar_ahora=False)"])
            if self._debe_auditar_caja(caja_actual):
                res.auditoria = self._auditar(res, decision, cartera, caja_actual, contexto, memo_macro, verifs,
                                              factores=factores_por_ticker, clasif=clasif_por_ticker,
                                              precios=precios, filings_nuevos=filings_nuevos)
                objs = [o for o in (res.auditoria.objeciones if res.auditoria else [])
                        if o.severidad in ("media", "alta")]
                res.alertas += [f"Auditor cuestiona la caja ({o.severidad}): {o.detalle}" for o in objs]
                # A9 (auditoría IA1+IA2 2026-12-17): asimetría cerrada. Antes la rama de operar devolvía las objeciones
                # media+ al PM pero la de INACCIÓN no → el PM recibía una objeción material a su caja sin tener que
                # responderla. Ahora una objeción ALTA a la caja MATERIAL le vuelve UNA vez (bounded, +1 llamada): el
                # PM puede MANTENER la caja (por escrito) o decidir DEPLOYAR (pasa por el MISMO gate, con `verifs`).
                # 30-12 (IA2 H9): mismo umbral que la rama de operar (MEDIA o ALTA). Antes solo una ALTA le volvía: una
                # omisión material de igual calidad tenía menos chance de corregir una espera que una compra.
                if objs and reevaluar_auditor_fn is not None:
                    nueva = reevaluar_auditor_fn(res.auditoria.objeciones)
                    if nueva is not None and nueva.operar_ahora:
                        aud1 = res.auditoria
                        res = self._gate(nueva, cartera, contexto, flags, hoy, _ciego_de(nueva), cargas, comprable,
                                         pipeline_fresco, admis_duro, clase_tk, verifs)
                        res.reevaluado_por_auditor = True
                        res.auditoria_inicial = aud1
                        res.auditoria = self._auditar(res, nueva, cartera, caja_actual, contexto, memo_macro, verifs,
                                                      factores=factores_por_ticker, clasif=clasif_por_ticker,
                                                      precios=precios, filings_nuevos=filings_nuevos)
                        res.demoradas = tickers_demorados(res.auditoria, nueva, cartera, res.pesos_finales)
                        res.alertas += _alertas_ronda_final(res.auditoria)
                        self._registrar(res, nueva, cartera, precios, hashes, verifs, ciclo, bull=bull_por_ticker,
                                        zonas=zonas_por_ticker, fals_dossier=fals_dossier, contexto=contexto)
                        return res
                    if nueva is not None:
                        res.reevaluado_por_auditor = True
                        res.alertas.append("PM reevaluó tras la objeción ALTA del Auditor y MANTIENE la caja (por escrito)")
            self._registrar(res, decision, cartera, precios, hashes, verifs, ciclo, bull=bull_por_ticker, zonas=zonas_por_ticker, fals_dossier=fals_dossier, contexto=contexto)
            return res

        res = self._gate(decision, cartera, contexto, flags, hoy, _ciego_de(decision), cargas, comprable, pipeline_fresco, admis_duro, clase_tk, verifs)

        # 1d: re-propuesta UNA vez con las holguras exactas; si no hay válida, NO_ACTION sobre esos aumentos.
        if res.no_action and repropuesta_fn is not None:
            nueva = repropuesta_fn(res.holguras)
            if nueva is not None and not nueva.operar_ahora:
                # IA2 6.1 (23-12): la re-propuesta que dice NO operar (o se truncó → operar_ahora=False) se RESPETA. Antes
                # iba directo al gate y sus pesos se ejecutaban igual (75 acciones de SMCI en la prueba de IA2).
                res = ResultadoDecision(pesos_objetivo=aplicar_decision(cartera, nueva.acciones),
                                        pesos_finales=dict(cartera), caja_final=caja_actual, clip="none",
                                        no_action=False, alertas=list(res.alertas) + [
                                            "PM re-propuso tras el gate y decidió NO operar ahora → no se ejecuta nada"])
                self._registrar(res, nueva, cartera, precios, hashes, verifs, ciclo, bull=bull_por_ticker,
                                zonas=zonas_por_ticker, fals_dossier=fals_dossier, contexto=contexto)
                return res
            if nueva is not None:
                res2 = self._gate(nueva, cartera, contexto, flags, hoy, _ciego_de(nueva), cargas, comprable, pipeline_fresco, admis_duro, clase_tk, verifs)
                res, decision = res2, nueva

        # El Auditor cuestiona la decisión que pasó el gate.
        res.auditoria = self._auditar(res, decision, cartera, caja_actual, contexto, memo_macro, verifs,
                                      factores=factores_por_ticker, clasif=clasif_por_ticker,
                                      precios=precios, filings_nuevos=filings_nuevos)
        # doc 85 + directiva del operador: una objeción MEDIA+ del Auditor le VUELVE al PM → re-decide (puede
        # MANTENER su decisión o MODIFICARLA, por escrito). UNA sola vuelta (sin loop infinito; +1 llamada al PM).
        objs_media = [o for o in (res.auditoria.objeciones if res.auditoria else []) if o.severidad in ("media", "alta")]
        if objs_media and reevaluar_auditor_fn is not None:
            aud1 = res.auditoria
            nueva = reevaluar_auditor_fn(res.auditoria.objeciones)
            if nueva is not None:
                if not nueva.operar_ahora:    # el PM, ante la objeción, decide NO operar → se RESPETA (no ejecuta nada)
                    res = ResultadoDecision(pesos_objetivo=aplicar_decision(cartera, nueva.acciones),
                                            pesos_finales=dict(cartera), caja_final=caja_actual, clip="none",
                                            no_action=False, reevaluado_por_auditor=True, auditoria=res.auditoria,
                                            alertas=["PM reevaluó tras el Auditor y decidió NO operar ahora"])
                    self._registrar(res, nueva, cartera, precios, hashes, verifs, ciclo, bull=bull_por_ticker, zonas=zonas_por_ticker, fals_dossier=fals_dossier, contexto=contexto)
                    return res
                # P0-gate-2 (triangulación núcleo): el re-gate post-Auditor DEBE usar el MISMO contexto de autorización
                # que las otras rondas — faltaba `verifs` → la re-evaluación corría sin la autoridad de verificación
                # (un FAIL podía dejar de bloquear en la 2ª vuelta). Todos los caminos aplican el mismo contexto.
                res = self._gate(nueva, cartera, contexto, flags, hoy, _ciego_de(nueva), cargas, comprable, pipeline_fresco, admis_duro, clase_tk, verifs)
                decision = nueva
                res.reevaluado_por_auditor = True
                # re-auditar la decisión REVISADA (queda en el ledger; NO vuelve a loopear aunque objete). La 1ª
                # auditoría se conserva (tanda 3, B5: antes se pisaba y no quedaba en ningún lado).
                res.auditoria_inicial = aud1
                res.auditoria = self._auditar(res, decision, cartera, caja_actual, contexto, memo_macro, verifs,
                                              factores=factores_por_ticker, clasif=clasif_por_ticker,
                                              precios=precios, filings_nuevos=filings_nuevos)
                res.alertas += _alertas_ronda_final(res.auditoria)
        # ALTA en la auditoría final → demora 1 ciclo LAS COMPRAS A LAS QUE APUNTA (tanda 3, B7: antes una ALTA sobre
        # ICHR, ya bloqueada por el gate, demoró también AG1.DE → 100% caja por una regla, no por juicio).
        res.demoradas = tickers_demorados(res.auditoria, decision, cartera, res.pesos_finales)
        self._registrar(res, decision, cartera, precios, hashes, verifs, ciclo, bull=bull_por_ticker, zonas=zonas_por_ticker, fals_dossier=fals_dossier, contexto=contexto)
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
        cap_flag = float(self.ips.cfg.get("cap_flag_supervivencia", peso_max))
        banda = float(self.ips.cfg.get("banda_peso_existente", 0.03))
        clase_tk = clase_tk or {}      # r12 #1: clase efectiva por ticker (cap duro)
        alertas: list[str] = []
        clip_local = False

        # doc 100 (IA2) — SUFICIENCIA (no restricción de sizing): una compra/aumento sin `que_me_haria_vender`
        # concreto es una decisión sin plan de salida. El prompt lo pide OBLIGATORIO, pero el campo es un str y
        # "—"/vacío pasaban; acá se MARCA para el Auditor (no bloquea — el PM decide el tamaño, el determinismo no).
        _placeholder = {"", "-", "—", "n/a", "na", "nada", "tbd", "?", "."}
        for a in decision.acciones:
            if a.accion in _AUMENTOS:
                v = (getattr(a, "que_me_haria_vender", "") or "").strip()
                if len(v) < 5 or v.lower() in _placeholder:
                    alertas.append(f"{a.ticker.upper()}: compra/aumento SIN 'que_me_haria_vender' concreto — "
                                   f"falta el plan de salida (suficiencia, lo revisa el Auditor)")
        # 29-12 (corrida 28-12): las 10 posiciones salieron con el falsador en prosa ("la rampa o la financiación
        # fallan"), sin métrica ni umbral, contra el prompt. Misma suficiencia: se MARCA (no bloquea). validar_ips
        # arma acciones de relleno sin falsador → no aplica ahí.
        if decision.meta.prompt_version != "validar_ips":
            from backend.agentes.ledger_decisiones import tiene_umbral
            sin_umbral = [a.ticker.upper() for a in decision.acciones
                          if not tiene_umbral(a.falsador.afirmacion, getattr(a.falsador, "que_lo_mataria", ""))]
            if sin_umbral:
                alertas.append(f"falsador SIN métrica ni umbral en {', '.join(sin_umbral)} — tu prompt lo pide con "
                               f"métrica + umbral + fecha; así no se puede resolver (suficiencia, lo revisa el Auditor)")

        # 1. Reducciones (siempre) y aumentos aparte.
        pesos = dict(cartera)
        aumentos: dict[str, float] = {}
        hay_reduccion = False
        for a in decision.acciones:
            tk = a.ticker.upper()
            cur = cartera.get(tk, 0.0)
            if a.accion in _CONSERVAN:          # IA2 6.2a: no mueve el peso (ni redondeos ni liquidaciones)
                continue
            tgt = 0.0 if a.accion == "vender" else a.peso_objetivo
            # review IA1 P0 #8: clasificar por el CAMBIO DE PESO, NO por la etiqueta — si el PM rotula 'recortar' pero
            # el peso SUBE (0%→8%), es un AUMENTO y debe pasar por el gate (una etiqueta inconsistente no lo saltea).
            if tgt < cur - 1e-9:
                pesos.pop(tk, None) if tgt <= 0 else pesos.__setitem__(tk, tgt)
                hay_reduccion = True
            elif tgt > cur + 1e-9:
                aumentos[tk] = tgt
            # tgt == cur (mantener / recorte-a-sí-mismo) → ni reduce ni aumenta.
        tras_red = {t: w for t, w in pesos.items() if w > 0}

        # 2. Clip de aumentos: AUTORIDAD DE VERIFICACIÓN (P0.1, doc 91) + CANDADO (F1/doc 85 + r10) +
        #    verificación ciega (F3) + admisibilidad + cap + flag.
        ciego = ciego or {}
        verifs = {t.upper(): (v or "").lower() for t, v in (verifs or {}).items()}
        admis = admis_duro if admis_duro is not None else comprable
        candado_on = comprable is not None   # opt-in: solo aplica si el caller pasó comprable_por_ticker
        if candado_on and not pipeline_fresco:   # DEAD MAN'S SWITCH: sin poller vivo no se confía en ninguna vigencia
            alertas.append("PIPELINE_CAIDO — el poller no corrió (>26h); fail-closed: NINGUNA compra/aumento se abre")
        from backend.agentes.estacionamiento import tickers_parking
        _parking = tickers_parking(self.ips.cfg)   # ETFs de la canasta: exentos de peso_max/sector + turnover (son beta)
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
            _nota_ciego = (getattr(self, "_ciego_notas", None) or {}).get(tk)
            if ciego.get(tk) == "REVIEW" and _nota_ciego:
                alertas.append(f"{tk}: verificación ciega REVIEW — {_nota_ciego} (lo juzgan el PM y el Auditor)")
            # P0.1 (doc 91) — AUTORIDAD DE VERIFICACIÓN: el veredicto del Verificador manda, el PM no lo anula.
            # FAIL → bloqueo DURO (el PM no puede tratarlo como PASS). REVIEW → se MARCA (BORJA permite actuar con
            # REVIEW pero "no terminás con una posición grande"). La apertura sin dossier ya la cubre el CANDADO.
            v = verifs.get(tk, "")
            if v == "fail":
                alertas.append(f"{tk}: Verificador FAIL — autoridad de verificación: NO se abre/aumenta (el PM no lo anula)")
                continue
            if v == "review":        # dato para el Auditor; no fija tamaño (IA1 H5, 23-12)
                alertas.append(f"{tk}: Verificador REVIEW — verificación parcial (entrada/aumento marcado)")
            if _inadmisible(contexto.get(tk), self.ips):
                alertas.append(f"{tk}: inadmisible (market cap/ADV) — no se abre/aumenta")
                continue
            # cap por TAMAÑO (gigante 10% · micro <$300M 5% · resto 20%) — la misma función que IPS.validar
            tope, etiq_tam = tope_por_tamano(getattr(contexto.get(tk), "market_cap", None), self.ips.cfg)
            if etiq_tam and tgt > tope + 1e-9:
                alertas.append(f"{tk}: cap por tamaño ({etiq_tam} ≤ {tope:.0%}) — recortado de {tgt:.0%}")
            # LIQUIDEZ (IPS pct_adv_max, auditoría tanda 4 IA1 §7.4): la posición no supera el X% del ADV. Estaba
            # declarado en el IPS y NO se aplicaba en ningún lado (el piso de market cap se bajó a $50M contando con
            # él). Tope de peso = pct × ADV_usd / NAV_usd. Sin ADV: una micro (o sin market cap) NO se abre — es
            # justo el caso que el límite protege —; el resto pasa con alerta. Sin NAV (tests/llamadas viejas) no aplica.
            pct_adv = self.ips.cfg.get("pct_adv_max")
            nav = getattr(self, "_nav_usd", None)
            if pct_adv and nav and nav > 0:
                ctx_tk = contexto.get(tk)
                adv = getattr(ctx_tk, "adv_usd", None)
                mc = getattr(ctx_tk, "market_cap", None)
                if adv is None or adv <= 0:
                    if mc is None or mc < float(self.ips.cfg.get("micro_cap_usd", 0) or 0):
                        alertas.append(f"{tk}: sin dato de ADV — el límite de liquidez ({float(pct_adv):.0%} del ADV) "
                                       f"no se puede verificar en una micro/sin market cap: no se abre/aumenta")
                        continue
                    alertas.append(f"{tk}: sin dato de ADV — límite de liquidez NO verificado (revisá el volumen)")
                else:
                    tope_adv = float(pct_adv) * adv / nav
                    if tope_adv < tope:
                        if tgt > tope_adv + 1e-9:
                            alertas.append(f"{tk}: límite de LIQUIDEZ ({float(pct_adv):.0%} del ADV ${adv / 1e3:,.0f}k "
                                           f"= {tope_adv:.1%} del NAV) — recortado de {tgt:.1%}")
                        tope = tope_adv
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
                # 24-12 (IA1 H1): la zona es un dato; la entrada fuera de zona se MIDE aparte, no pide una justificación extra
                alertas.append(f"{tk}: entrada fuera de zona COMPRA (dato; se mide aparte)")
            if _flag_no_resuelto(tk, flags.get(tk, []), decision.respuestas_flags):
                tope = min(tope, cap_flag)
                alertas.append(f"{tk}: flag de supervivencia no resuelto → tope {tope:.0%}")
            if tgt > tope + 1e-9:                     # clip al techo PRIMERO
                tgt, clip_local = tope, True
            # 29-12 (corrida 28-12): ACCIONES ENTERAS. El paper compra floor(peso·NAV/precio); CSU.TO (1 acción = 1,9%
            # del NAV) quedó "autorizado 11%" en el ledger y el paper lo dejó en 9,5%, dos veces. Se redondea ACÁ con
            # la misma función del paper: el ledger registra lo ejecutable y el PM lo ve en validar_ips. Es ejecución
            # (el lote), no criterio de tamaño. Sin precio o sin NAV (tests/llamadas viejas) no aplica.
            px = (getattr(self, "_precios_usd", None) or {}).get(tk)
            nav_e = getattr(self, "_nav_usd", None)
            if px and px > 0 and nav_e and nav_e > 0:
                from backend.agentes.paper_pm import _TOL_REDONDEO, _shares_objetivo
                n_acc = _shares_objetivo(tgt, nav_e, px)
                w_exec = n_acc * px / nav_e
                if abs(w_exec - tgt) >= _TOL_REDONDEO:
                    cur = cartera.get(tk, 0.0)
                    sig = (n_acc + 1) * px / nav_e
                    if w_exec <= cur + 1e-9:
                        alertas.append(f"{tk}: {tgt:.1%} no es ejecutable en acciones enteras (1 acción = "
                                       f"{px / nav_e:.1%} del NAV) — queda en {cur:.1%}, sin operar; el siguiente "
                                       f"peso posible es {sig:.1%}")
                        continue
                    alertas.append(f"{tk}: {tgt:.1%} no es ejecutable en acciones enteras (1 acción = "
                                   f"{px / nav_e:.1%} del NAV) — se autoriza {w_exec:.1%}; el siguiente posible es "
                                   f"{sig:.1%}")
                    tgt = w_exec
            # PISO por posición = GUÍA, no gate (operador 2026-12-11, tras auditoría IA1⊕IA2 — el piso DURO
            # producía caja mecánica: excluía bears anchos y bloqueaba el carril de opcionalidad). El determinismo
            # NO decide el tamaño ni fuerza concentración (el norte): una opcionalidad deliberada (<piso) o un
            # nombre de bear ancho PUEDEN entrar. El prompt le pide al PM ≥piso y evitar stubs 1-2%; acá solo se
            # MARCA para el Auditor (el invariante post-trade igual señala los stubs). El gate solo pone CAPS.
            # re-audit IA1 (A.1): un AUMENTO que un cap recorta POR DEBAJO del peso actual NO debe convertirse en
            # una VENTA accidental (regresión del piso→guía: antes el piso lo rechazaba). Se rechaza el aumento y
            # queda el peso actual — una reducción por riesgo tiene que ser una decisión EXPLÍCITA, no un efecto
            # colateral del clipping.
            if tgt <= cartera.get(tk, 0.0) + 1e-9:
                alertas.append(f"{tk}: aumento recortado por cap a {tgt:.1%} ≤ peso actual "
                               f"{cartera.get(tk, 0.0):.1%} — NO se abre como venta (reducir es decisión explícita)")
                continue
            ok[tk] = tgt

        # 3. Drift trim de existentes (banda). Los ETFs de la canasta están EXENTOS del peso_max (son beta
        # diversificada pre-aprobada, igual que en IPS.validar) → no se recortan por peso.
        cand = {**tras_red, **ok}
        for tk, w in list(cand.items()):
            tope_tk = tope_por_tamano(getattr(contexto.get(tk), "market_cap", None), self.ips.cfg)[0]
            if tk not in aumentos and tk not in _parking and w > tope_tk + banda + 1e-9:
                cand[tk], clip_local = tope_tk, True
                if tk in tras_red:      # IA2 6.6: si no, los pasos 4/4bis reconstruyen desde tras_red y lo deshacen
                    tras_red[tk] = tope_tk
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
                    if fac_over & {f for f, c in (cargas.get(tk, {}) or {}).items() if c and c > 0}:   # carga POSITIVA (IA2 6.6)
                        del ok[tk]
                        caidos = True
                holguras += holg_fac
                cand = {t: w for t, w in {**tras_red, **ok}.items() if w > 0}

        # 5. Agregado GLOBAL (caja/ops-sesión/turnover-rotación/max_pos): bloquea TODOS los aumentos restantes.
        # Los ETFs ahora son posiciones DELIBERADAS del PM (ya no relleno automático, directiva 2026-12-09) →
        # cuentan como capital invertido en la caja: para comprar un nombre sin caja, el PM VENDE el ETF (su
        # decisión). (Esto deja sin efecto el band-aid B1, que los trataba como caja disponible porque el código
        # los auto-parkeaba; ese supuesto ya no aplica.) `_rotacion` sí los excluye del turnover (rebalanceo de
        # la canasta no es churn de tesis).
        caja_cand = round(1.0 - sum(cand.values()), 6)
        ops_sesiones = self.ledger.sesiones_ops_en_semana(hoy) + (1 if (hay_reduccion or ok) else 0)
        # 30-12 (A5): la rotación de esta corrida + la ya autorizada en la semana (el tope es SEMANAL).
        rot = round(_rotacion(cartera, cand, excluir=_parking)
                    + self.ledger.rotacion_en_semana(hoy, excluir=_parking), 6)
        glob = [v for v in self.ips.validar(cand, contexto, caja=caja_cand, ops_semana=ops_sesiones,
                                            turnover=rot)
                if v.tipo == "agregada" and v.regla not in _GRUPO_REGLAS]
        if glob and ok:
            holguras += glob
            caidos = True
            ok = {}
            cand = {t: w for t, w in tras_red.items() if w > 0}
            caja_cand = round(1.0 - sum(cand.values()), 6)

        # Sin piso por posición ni invariante de stubs (auditoría capa de decisión IA1 H5 = IA2 2.1, 23-12): las alertas
        # de "debajo del piso" volvían en cada corrida al PM y al Auditor y funcionaban como una tabla de tamaños.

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
                 factores=None, clasif=None, precios=None, filings_nuevos=None):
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
        # Parte C §7 (doc 93): cambios de opinión vs la última decisión + etiqueta determinista dato_nuevo/
        # misma_lectura. El Auditor los mira SELECTIVAMENTE (solo la justificación económica, no la consistencia).
        from backend.eval.cambios_opinion import (detectar_cambios, previas_desde_ledger,
                                                  render_para_auditor as _render_cambios)
        cambios = detectar_cambios(decision.acciones, previas_desde_ledger(self.ledger), precios_hoy=precios or {},
                                   filings_nuevos=filings_nuevos or {})
        txt_cambios = _render_cambios(cambios)
        if txt_cambios:
            cartera_analisis += "\n\n" + txt_cambios
        return self.auditor.auditar(
            decision, cartera_actual=cartera, caja_actual=caja_actual,
            memo_macro=memo_macro, verif_por_ticker=verifs, ips_violaciones=viol,
            cartera_analisis=(_render_autorizada(res, decision) + cartera_analisis),
            traza_por_ticker=getattr(self, "_traza", {}),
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

    def _debe_auditar_caja(self, caja_actual: float) -> bool:
        """Risk3: ¿el Auditor debe revisar esta decisión de caja? Sí si la caja supera el umbral MATERIAL del IPS.
        Antes exigía ADEMÁS un cambio >10pp vs la última decisión → una caja alta ESTABLE (p.ej. 91%) nunca
        disparaba (hallazgo convergente IA1+IA2, 2026-12-17: 'una caja alta y estable nunca se audita'). Bajo la
        directiva 'la caja se justifica IGUAL que una empresa', una caja material merece el mismo escrutinio que
        una concentración en un nombre, se mueva o no. El costo se acota porque el PM no corre a diario sobre un
        libro estable (el scheduler lo despierta por causa)."""
        if self.auditor is None:
            return False
        umbral = float(self.ips.cfg.get("caja_revision_umbral", 0.50))
        return caja_actual > umbral

    def _registrar(self, res, decision, cartera, precios, hashes, verifs, ciclo, bull=None, zonas=None,
                   fals_dossier=None, contexto=None) -> None:
        bull = bull or {}
        zonas = zonas or {}
        fals_dossier = fals_dossier or {}   # P0.2: falsador estructurado del dossier por ticker (fuente de verdad)
        fuera = set(getattr(res, "entradas_fuera_de_zona", []) or [])
        motivos = _motivos_gate(res, decision, cartera)
        for i, a in enumerate(decision.acciones):
            tk = a.ticker.upper()
            resultante = res.pesos_finales.get(tk, 0.0)
            # r13: una compra DEMORADA por el Auditor (objeción ALTA) no la hace el paper → NO es ejecutada,
            # aunque el peso resultante diera cambio. Si no, la memoria la muestra como comprada (el PM cree que
            # tiene algo que nunca compró) y cuenta como op. El ticker demorado NO cuenta como ejecutado.
            ejecutada = tk not in res.demoradas and abs(resultante - cartera.get(tk, 0.0)) > 1e-9
            tz = getattr(self, "_traza", {}).get(tk, {})
            did = self.ledger.registrar_decision(
                a.model_copy(update={"dossier_hash": hashes.get(tk) or a.dossier_hash or tz.get("hash")}),
                ciclo=ciclo, peso_resultante=resultante, ejecutada=ejecutada, clip=res.clip,
                precio=precios.get(tk), verif_veredicto=verifs.get(tk) or tz.get("verif"),
                estado_ficha=tz.get("estado_ficha"), ips_hash=self.ips.hash(),
                prompt_version=decision.meta.prompt_version,
                metodo_version=str(self.ips.cfg.get("metodo_version", "")), model=decision.meta.model,
                auditoria=res.auditoria if i == 0 else None, bull=bull.get(tk),
                fuera_de_zona=(tk in fuera), zona_al_entrar=zonas.get(tk),
                reevaluado=getattr(res, "reevaluado_por_auditor", False),
                falsador_dossier=fals_dossier.get(tk), motivo_gate=motivos.get(tk))
            self._id_append(res, did)
            res.decision_id_por_ticker[tk] = did    # link fill↔decisión (I2/I3): el último gana si un tk se repite
        # B5 (triangulación 2026-12-09 + directiva 'la caja se justifica igual que una empresa'): persistir la
        # decisión a nivel CARTERA (razon_timing + plan + deeps) que antes solo vivía en el stdout y se perdía.
        res.solicitudes_deep_final = list(decision.solicitudes_deep or [])
        self.ledger.registrar_cartera(
            ciclo=ciclo, operar_ahora=decision.operar_ahora, razon_timing=decision.razon_timing,
            cartera_previa=cartera, cartera_deseada=res.pesos_objetivo, cartera_autorizada=res.pesos_finales,
            caja_final=res.caja_final, deeps_pedidos=[s.ticker for s in decision.solicitudes_deep],
            clip=res.clip, restricciones=[v.regla for v in (getattr(res, "holguras", []) or [])],
            metodo_version=str(self.ips.cfg.get("metodo_version", "")),
            auditoria_inicial=getattr(res, "auditoria_inicial", None) or getattr(res, "auditoria", None),
            auditoria_final=(getattr(res, "auditoria", None) if getattr(res, "auditoria_inicial", None) else None),
            demoradas=list(getattr(res, "demoradas", []) or []), motivos_gate=motivos)
        # HOOK EN SOMBRA (doc 91 §8.ter): corre P1 en sombra y lo registra append-only. NO toca autoridad ni `res`.
        # Gated por el flag del IPS; best-effort (un fallo del logger NO afecta la decisión ya registrada arriba).
        if self.ips.cfg.get("hook_sombra_p1"):
            from backend.agentes.hook_sombra import registrar_sombra_de_decision
            registrar_sombra_de_decision(decision, verifs=verifs, contexto=contexto, fals_dossier=fals_dossier,
                                         cfg=self.ips.cfg, ciclo=ciclo)

    @staticmethod
    def _id_append(res: ResultadoDecision, did: str) -> None:
        res.decision_ids.append(did)


_BLOQUEO = ("no se abre", "NO se abre", "bloque", "recortado", "no es ejecutable", "fail-closed", "inadmisible",
            "FAIL", "candado")


def _motivos_gate(res, decision, cartera: dict[str, float]) -> dict[str, str]:
    """30-12 (IA2 H2; corridas 24 y 29-12): por qué no se autorizó lo que el PM pidió, por nombre. El 29-12 el PM pidió
    ON 2% y quedó en 0% con `restricciones=[]` y `clip=none` en el ledger: la causa (verificación ciega FAIL) solo vivía
    en el archivo de alertas. Se guarda la alerta del gate de ESE nombre (la de bloqueo si hay), la demora del Auditor
    o la regla agregada del IPS. Solo donde lo autorizado difiere de lo pedido."""
    if not decision.operar_ahora:
        return {}
    obj, fin = res.pesos_objetivo or {}, res.pesos_finales or {}
    out: dict[str, str] = {}
    for a in decision.acciones:
        tk = a.ticker.upper()
        if a.accion in _CONSERVAN or abs(obj.get(tk, 0.0) - fin.get(tk, 0.0)) <= 1e-4:
            continue
        if tk in (getattr(res, "demoradas", None) or []):
            out[tk] = "demorada un ciclo por una objeción ALTA del Auditor"
            continue
        propias = [x[len(tk) + 1:].strip() for x in (res.alertas or []) if x.startswith(f"{tk}:")]
        bloqueo = [x for x in propias if any(k in x for k in _BLOQUEO)]
        if bloqueo or propias:
            out[tk] = (bloqueo or propias)[-1][:240]
        elif getattr(res, "holguras", None):
            out[tk] = "límite agregado del IPS: " + ", ".join(sorted({h.regla for h in res.holguras}))
        else:
            out[tk] = "sin causa registrada"
    return out


def _flag_no_resuelto(ticker: str, flags: list[str], respuestas) -> bool:
    if not flags:
        return False
    resueltos = {r.flag_id for r in respuestas if getattr(r, "accion", None) != "no_opera"}
    # IA2 6.5 (23-12): solo el identificador COMPLETO resuelve. Antes una respuesta a "material_weakness" (genérica, o la de
    # TE) liberaba también el tope de SMCI.
    return any(f"{ticker}:{f}" not in resueltos for f in flags)


def _alertas_ronda_final(aud) -> list[str]:
    """IA1 H8 (auditoría capa de decisión, 23-12): las objeciones MEDIA/ALTA de la ronda FINAL del Auditor (la que ya no
    vuelve al PM) quedan como alertas de la corrida siguiente. Antes no llegaban a nadie (caso DOJ/SMCI)."""
    out = []
    for o in (getattr(aud, "objeciones", None) or []):
        if o.severidad in ("media", "alta"):
            det = (o.detalle or "").strip()
            out.append(f"Auditor, ronda final sin respuesta ({o.severidad}, {o.ticker or 'cartera'}): "
                       f"{det[:500]}{'…' if len(det) > 500 else ''}")
    return out


def _render_autorizada(res, decision) -> str:
    """IA2 5.1 (23-12): el Auditor ve la cartera que el gate AUTORIZÓ y dónde difiere de lo que propuso el PM."""
    fin = res.pesos_finales or {}
    dif = []
    for a in decision.acciones:
        tk = a.ticker.upper()
        if a.accion in ("comprar", "aumentar", "recortar") and abs(fin.get(tk, 0.0) - a.peso_objetivo) > 1e-4:
            dif.append(f"{tk} propuesto {a.peso_objetivo:.1%} → autorizado {fin.get(tk, 0.0):.1%}")
    txt = "CARTERA AUTORIZADA POR EL GATE: " + (", ".join(f"{t} {w:.1%}" for t, w in sorted(fin.items())) or "(vacía)")
    txt += f" · caja {res.caja_final:.1%}"
    if dif:
        txt += "\nDiferencias con la propuesta: " + "; ".join(dif)
    return txt + "\n\n"
