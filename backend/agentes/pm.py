"""Agente PM — Portfolio Manager (v2 Fase 4, doc 55 §1.2 + §4).

Opus 5.5. Ve dossiers vigentes (PASS/REVIEW) + cartera + memo macro + su hit-rate de falsadores + flags de
supervivencia, y decide la cartera. **El PM sizea; el determinismo NO impone tamaño** (doc 51). Recibe el
IPS como **tool de dry-run** (`validar_ips` → violaciones + holguras exactas) durante su razonamiento; el
gate final (duro) y el clip a cash los aplica el orquestador, no este agente. Su única salida es la tool
`emitir_decision` → `PMDecision`.

Sin web: el PM decide sobre evidencia ya verificada (el research agéntico lo hizo el Analista).
"""
from __future__ import annotations

import hashlib
import json
from datetime import date
from pathlib import Path

from backend.agentes.base import Agente
from backend.agentes.ips import IPS, ContextoTicker
from backend.agentes.schemas import AgentMeta, Dossier, PMDecision, VerificationReport

_PROMPT = (Path(__file__).resolve().parent.parent.parent / "prompts" / "pm_v1.md").read_text()
# r13 §3 / doc 93 §5: la versión del método se DERIVA del contenido real del prompt (hash) para que NUNCA
# quede vieja a mano — cada cambio del prompt bumpea la versión solo, y queda marcada en cada decisión del
# ledger (prompt_version), así se puede separar antes/después al medir. "pm_v2" = era con mesa de asignación +
# memoria activa + piso-por-rechazo + el PM decide empresa/caja (ETF = benchmark), vs el pm_v1 original.
PROMPT_VERSION = "pm_v2-" + hashlib.sha256(_PROMPT.encode("utf-8")).hexdigest()[:8]

_ACCION = ["comprar", "vender", "recortar", "aumentar", "mantener", "caja"]
_FLAG_ACCION = ["acepta", "reduce", "no_opera"]
_S = {"type": "string"}
_N = {"type": "number"}


def _obj(props: dict, required: list[str] | None = None) -> dict:
    return {"type": "object", "properties": props, "required": required or list(props),
            "additionalProperties": False}


def _emitir_decision_schema() -> dict:
    falsador = _obj({"afirmacion": _S, "fecha_limite": _S, "que_lo_mataria": _S})
    # Sin `dossier_hash`: el PM referencia por ticker; el orquestador rellena el hash al escribir el ledger
    # (que el LLM copie un hex de 16 chars es frágil e innecesario).
    accion = _obj({
        "ticker": _S, "accion": {"type": "string", "enum": _ACCION},
        "peso_objetivo": _N, "conviccion_0_1": _N, "por_que_ese_tamano": _S,
        "tesis": _S, "falsador": falsador, "que_me_haria_vender": _S,
    })
    respuesta_flag = _obj({"flag_id": _S, "accion": {"type": "string", "enum": _FLAG_ACCION}, "motivo": _S})
    solicitud_deep = _obj({"ticker": _S, "motivo": _S})   # SOLICITAR_DEEP (doc 85 F2)
    return _obj({
        "acciones": {"type": "array", "items": accion},
        "respuestas_flags": {"type": "array", "items": respuesta_flag},
        "solicitudes_deep": {"type": "array", "items": solicitud_deep},
        "operar_ahora": {"type": "boolean"},
        "razon_timing": _S,
    })


EMITIR_DECISION_TOOL = {
    "name": "emitir_decision",
    "description": "Emití la decisión de cartera final. Es tu única salida; llamala cuando terminaste.",
    "strict": True,
    "input_schema": _emitir_decision_schema(),
}

# Dry-run del IPS: pesos es un mapa dinámico ticker→fracción → tool NO-strict (additionalProperties number).
VALIDAR_IPS_TOOL = {
    "name": "validar_ips",
    "description": ("Validá una cartera-objetivo contra el IPS ANTES de emitir. Pasá `pesos` (ticker→fracción "
                    "0-1) y `ops_semana`. Devuelve caja resultante + violaciones con holgura exacta + `gate`: los pesos "
                    "que el gate autorizaría y qué recorta o bloquea (los flags sin responder cuentan como no resueltos: "
                    "si los respondés en emitir_decision, ese tope no aplica)."),
    "input_schema": {
        "type": "object",
        "properties": {
            "pesos": {"type": "object", "additionalProperties": {"type": "number"}},
            "ops_semana": {"type": "integer"},
        },
        "required": ["pesos"],
    },
}

# doc 101 (IA2): el dossier estructurado es un ÍNDICE conciso; el MEMO del Turno 1 es la profundidad. El PM lo lee
# bajo demanda para los nombres de decisión material (por eso se puede recortar la prosa del dossier sin perder info).
LEER_MEMO_TOOL = {
    "name": "leer_memo",
    "description": ("Leé el MEMO de investigación COMPLETO (prosa, la fuente de verdad del análisis) de un nombre, "
                    "para profundizar más allá de los campos del dossier. Pasá `ticker`. Usalo en los nombres sobre "
                    "los que vas a tomar una decisión material ANTES de dimensionar."),
    "input_schema": {"type": "object", "properties": {"ticker": {"type": "string"}}, "required": ["ticker"]},
}


def _render_dossiers(dossiers: list[tuple[Dossier, VerificationReport]],
                     contexto: dict[str, ContextoTicker] | None = None) -> str:
    if not dossiers:
        return "(sin dossiers vigentes)"
    # Sin puente propio (IA2, consulta forward-looking 23-12): acá corría un 2º motor (`futuro.puente_economico`) con
    # hurdle 15% para todas las clases y la caja neta terminal del base en los tres escenarios (WULF: −$13,3B también
    # en bull y bear) → el PM veía dos "qué exige el precio" distintos. La valuación por acción es UNA: la de la ficha,
    # que el paquete muestra por escenario. `contexto` queda en la firma por compatibilidad de los callers.
    from backend.agentes.analista import es_marco_sectorial
    out = []
    for d, v in dossiers:
        # marca de migración (doc 99): un dossier anterior al marco sectorial trae su análisis de posición
        # enmarcado en "cuello", no en sector → el PM lo sabe y lo trata con cautela (no confunde un dossier
        # legacy con uno enriquecido). Se completa en el próximo deep/delta.
        legacy_sector = not es_marco_sectorial(getattr(d.meta, "prompt_version", ""))
        marca_legacy = ("\n- ⚠️ CONTEXTO SECTORIAL LEGACY: dossier anterior al marco sectorial (doc 99); el "
                        "análisis de posición está enmarcado en 'cuello', NO en sector/cadena de valor — tratá su "
                        "contexto de sector/competencia con cautela y pedí un deep si lo necesitás para decidir."
                        if legacy_sector else "")
        inv = d.invertibilidad
        inv_txt = ""
        if inv is not None:
            inv_txt = (
                f"\n- INVERTIBILIDAD [{inv.analyst_classification}] · riesgo {inv.riesgo_remanente} · "
                f"tracción {inv.traccion_0_4}/4\n"
                f"  · inflexión de valor: {inv.next_value_inflection} (~{inv.months_to_inflection}m)\n"
                f"  · funded: {inv.milestone_funding_coverage} | estrés: {inv.stress_funding_gap}\n"
                f"  · qué exige el precio (cualitativo): {inv.price_implied_requirements}\n"
                f"  · test de atraso: {inv.test_de_atraso}")
        # doc 101 — bloque UNDERWRITING estructurado del método nuevo: arquetipo + métrica obligatoria (banda) +
        # mid-cycle normalizado + mecanismo de pérdida permanente. El PM lo necesita para sizar bajo el arquetipo.
        uw = getattr(d, "underwriting", None)
        uw_txt = ""
        if uw is not None:
            p = []
            if uw.arquetipo_confirmado:
                p.append(f"arquetipo {uw.arquetipo_confirmado}")
            if uw.metrica_obligatoria_nombre:
                banda = (f" [{uw.metrica_obligatoria_bajo}–{uw.metrica_obligatoria_alto}]"
                         if (uw.metrica_obligatoria_bajo is not None or uw.metrica_obligatoria_alto is not None) else "")
                p.append(f"métrica obligatoria {uw.metrica_obligatoria_nombre}{banda}")
            if uw.mid_cycle_metrica_usd:
                p.append(f"mid-cycle {uw.mid_cycle_tipo or ''} ${uw.mid_cycle_metrica_usd / 1e6:,.0f}M")
            if uw.permanent_loss_mechanism:
                p.append(f"pérdida permanente si: {uw.permanent_loss_mechanism}")
            incompleto = " ⚠ underwriting INCOMPLETE (no sizar grande sobre esto)" if uw.status != "COMPLETE" else ""
            if p or incompleto:
                uw_txt = "\n- Underwriting: " + " · ".join(p) + incompleto
        # falsador COMPUESTO: además del principal, los secundarios (doc 101 §3.3) — el PM ve el cuadro completo.
        fs = getattr(d, "falsadores_secundarios", None) or []
        fals2_txt = ("\n- Falsadores secundarios: "
                     + "; ".join(f"{f.afirmacion} (límite {f.fecha_limite})" for f in fs)) if fs else ""
        # checkpoint ~12m (doc 98): la proyección explícita que habilita calibrar el año 1 (no solo el terminal).
        chk = getattr(d, "checkpoint_12m", None)
        chk_txt = (f"\n- Checkpoint 12m: {chk.tipo_metrica} ${chk.valor / 1e6:,.0f}M "
                   f"al {chk.period_end or '~12m'}") if (chk is not None and chk.valor is not None) else ""
        # observaciones del Verificador que NO gatean (procedencia no ideal, etc.) → CONTEXTO para el PM: una cifra
        # citada de press release/IR en vez del cuerpo del filing llega igual, marcada, y el PM decide (operador 2026-12-17).
        # IA1 H10 (23-12): las observaciones del Verificador ya salen en el packet (salían dos veces); acá van los
        # CATALIZADORES con fecha, que el PM no veía (GPU 2.0 de IREN al 31-dic, voto de SMCI del 4-feb).
        cats = getattr(d, "catalizadores", None) or []
        notas_txt = ("\n- Catalizadores: " + "; ".join(f"{c.fecha_esperada or 's/f'} {c.descripcion}" for c in cats)
                     if cats else "")
        # 30-12 (IA1 H5 + IA2 H10/H12): la cola que el bull promedia (NO suma al valor esperado de la ficha) y el
        # historial de quien asigna el capital. Antes quedaban solo en la prosa del memo.
        de, hc = (getattr(d, "desenlace_excepcional", None) or "").strip(), (getattr(d, "historial_capital", None) or "").strip()
        if de:
            notas_txt += f"\n- Desenlace excepcional (ya contado en el bull lo que diga; no suma al E[V]): {de}"
        if hc:
            notas_txt += f"\n- Historial de quien asigna el capital: {hc}"
        out.append(
            f"### {d.ticker}  [{v.veredicto.upper()}]  (convicción analista {d.conviccion_0_1:.2f})"
            f"{marca_legacy}\n"
            f"- Negocio/posición: {d.negocio_y_posicion}\n"
            f"- Valuación que exige el precio: {d.valuacion_que_exige_el_precio}\n"
            f"- Bull: {d.bull.tesis}\n- Bear: {d.bear.tesis}\n"
            f"- Falsador del analista: {d.falsador.afirmacion} (límite {d.falsador.fecha_limite})\n"
            f"- Red flags: {', '.join(f'{r.tipo}[{r.severidad}]' for r in d.red_flags) or 'ninguna'}"
            f"{uw_txt}{fals2_txt}{chk_txt}{inv_txt}{notas_txt}")
    return "\n\n".join(out)


def _render_flags(dossiers: list[tuple[Dossier, VerificationReport]]) -> tuple[str, list[str]]:
    flags: list[str] = []
    lineas: list[str] = []
    for _d, v in dossiers:
        for f in v.flags_supervivencia:
            fid = f"{v.ticker}:{f}"
            flags.append(fid)
            lineas.append(f"- {fid}")
    return ("\n".join(lineas) if lineas else "(sin flags de supervivencia)"), flags


class PM:
    def __init__(self, agente: Agente, ips: IPS):
        self.ag = agente
        self.ips = ips

    def _handler_leer_memo(self, memos: dict[str, str]):
        def _leer(entrada: dict) -> str:
            tk = str(entrada.get("ticker", "")).upper()
            return memos.get(tk) or f"(no hay memo persistido para {tk} — decidí con los campos del dossier)"
        return _leer

    def _handler_validar(self, contexto: dict[str, ContextoTicker], ops_previas: int,
                         cartera_actual: dict[str, float] | None = None, gate_fn=None):
        actual = {t.upper(): float(w) for t, w in (cartera_actual or {}).items() if w and w > 0}

        def _validar(entrada: dict) -> str:
            pesos = {k.upper(): float(val) for k, val in (entrada.get("pesos") or {}).items()
                     if _finito(val) and float(val) > 0}
            # ops ya USADAS en la semana vienen del LEDGER, no del input del PM (auditoría r2 item 2). El gate
            # suma 1 SESIÓN solo si la propuesta cambia la cartera (hay_reduccion or ok); el dry-run antes sumaba
            # +1 SIEMPRE → le decía al PM que un "mantener" violaba max_ops (B1, triangulación 2026-12-09). Comparo
            # contra la cartera actual con tolerancia de redondeo (0,5%): sin cambios → no consume sesión.
            tickers = set(pesos) | set(actual)
            cambia = any(abs(pesos.get(t, 0.0) - actual.get(t, 0.0)) > 0.005 for t in tickers)
            ops = ops_previas + (1 if cambia else 0)
            # Los ETFs de la canasta que el PM compra EXPLÍCITO cuentan como posición (consumen caja), igual que
            # en el gate (directiva 2026-12-09: el ETF es una decisión del PM, no relleno automático).
            caja = round(1.0 - sum(pesos.values()), 6)
            viol = self.ips.validar(pesos, contexto, caja=caja, ops_semana=ops)
            gate = None
            if gate_fn is not None:
                # IA1 H11 = IA2 (23-12): el chequeo del IPS solo no ve clase, liquidez, factor, flags ni el candado (IREN
                # al 15%: "admisible", y el gate la recortaba a 10%). Con el gate real el PM ve lo que se autorizaría.
                try:
                    gate = gate_fn(pesos)
                except Exception as e:  # noqa: BLE001 — el dry-run no debe tumbar la decisión
                    gate = {"error": f"no pude correr el gate en seco: {e}"}
            return json.dumps({
                "caja_resultante": caja,
                "cartera_cambia": cambia,
                "admisible": self.ips.admisible(viol),
                "violaciones": [{"regla": x.regla, "detalle": x.detalle, "holgura": x.holgura, "tipo": x.tipo}
                                for x in viol],
                # igual que el gate: max_ops_semana solo bloquea aumentos/compras; las REDUCCIONES se ejecutan siempre.
                "nota": "Las reducciones (ventas/recortes) se ejecutan SIEMPRE aunque max_ops_semana esté consumido; "
                        "el tope solo bloquea compras nuevas y aumentos.",
                **({"gate": gate} if gate is not None else {}),
            }, ensure_ascii=False)
        return _validar

    def decidir(self, *, dossiers: list[tuple[Dossier, VerificationReport]],
                cartera_actual: dict[str, float], caja_actual: float,
                contexto: dict[str, ContextoTicker], memo_macro: str = "",
                hit_rate_resumen: str = "", ops_semana_previas: int = 0,
                alertas_previas: list[str] | None = None, feedback: str = "",
                packet_txt: str = "", max_tokens: int = 16384, validar_gate_fn=None,
                feedback_titulo: str = "EL GATE DEL IPS RECHAZÓ TU PROPUESTA ANTERIOR (re-proponé UNA vez)",
                lote_pct: dict[str, float] | None = None) -> PMDecision:
        flags_txt, _flags = _render_flags(dossiers)
        lote_pct = lote_pct or {}

        def _lote(t: str) -> str:
            # 29-12: una acción ≥0,5% del NAV → solo existen los múltiplos de ese peso (CSU.TO 1,9%: 9,5% / 11,4%).
            lp = lote_pct.get(t) or 0.0
            return f" (1 acción = {lp:.1%} del NAV: solo se pueden ejecutar múltiplos de ese peso)" if lp >= 0.005 else ""
        cartera_txt = ("\n".join(f"- {t}: {w:.1%}{_lote(t)}" for t, w in sorted(cartera_actual.items()))
                       or "(cartera vacía)")
        alertas_txt = ("\n".join(f"- {a}" for a in alertas_previas) if alertas_previas
                       else "(sin alertas pendientes)")
        extra = ""
        if feedback:
            # auditoría tanda 4 (IA2, verificado): el título era SIEMPRE "el gate rechazó", también cuando el que
            # cuestionaba era el Auditor (que no veta) → empujaba al PM a retroceder. El caller dice quién devuelve.
            extra += f"\n=== {feedback_titulo} ===\n{feedback}\n"
        packet_bloque = (f"=== PAQUETE DE DECISIÓN (memoria viva: fichas, zonas, banca, oportunidades, alertas; "
                         f"doc 80 §G) ===\n{packet_txt}\n\n") if packet_txt else ""
        # PROMPT CACHING (operador 2026-12-22, B4 tanda 3): el paquete es ~110K tokens y se pagaba ENTERO en cada vuelta
        # del loop (leer_memo/validar_ips) y otra vez en la re-decisión tras el Auditor (~340K tokens a precio lleno por
        # decisión). Bloque ESTABLE (idéntico en la decisión y en la re-decisión de la misma corrida) con cache_control +
        # bloque VARIABLE (feedback del gate/Auditor + instrucción) DESPUÉS del breakpoint → las vueltas siguientes y la
        # re-decisión leen el paquete del caché (5% del precio). Nada del contenido cambia: solo se parte en dos bloques.
        estable = (
            f"Fecha de hoy: {date.today().isoformat()}\n\n"
            f"{packet_bloque}"
            f"=== CARTERA ACTUAL (caja {caja_actual:.1%}) ===\n{cartera_txt}\n\n"
            f"=== ALERTAS DE LA CORRIDA ANTERIOR (resolvé o tené en cuenta) ===\n{alertas_txt}\n\n"
            f"=== MEMO MACRO ===\n{memo_macro or '(sin memo)'}\n\n"
            f"=== TU TRACK RECORD (información, no instrucción) ===\n{hit_rate_resumen or '(sin histórico aún)'}\n\n"
            f"=== DOSSIERS VIGENTES ===\n{_render_dossiers(dossiers, contexto)}\n\n"
            f"=== FLAGS DE SUPERVIVENCIA (respondé a cada uno) ===\n{flags_txt}\n"
        )
        variable = (
            f"{extra}\n"
            f"Para los nombres de decisión material, leé su análisis completo con leer_memo(ticker) antes de "
            f"dimensionar. Después usá validar_ips para chequear tu propuesta y llamá a emitir_decision."
        )
        user = [{"type": "text", "text": estable, "cache_control": {"type": "ephemeral"}},
                {"type": "text", "text": variable}]
        # leer_memo: disponible si algún dossier trae memo (doc 101). El dossier es índice; el memo, la profundidad.
        memos = {d.ticker.upper(): d.memo for d, _ in dossiers if getattr(d, "memo", None)}
        tools = [VALIDAR_IPS_TOOL, EMITIR_DECISION_TOOL]
        manejadores = {"validar_ips": self._handler_validar(contexto, ops_semana_previas, cartera_actual,
                                                            gate_fn=validar_gate_fn)}
        if memos:
            tools.insert(1, LEER_MEMO_TOOL)
            manejadores["leer_memo"] = self._handler_leer_memo(memos)
        from backend.agentes import registro_corridas
        llamadas: list = []
        payload, meta = self.ag.conversacion_tools(
            system=_PROMPT, user=user, tools=tools, emisor="emitir_decision",
            manejadores=registro_corridas.envolver_manejadores(manejadores, llamadas), max_tokens=max_tokens,
        )
        # 30-12 (A6, IA1+IA2): el input completo, las herramientas y la salida de esta llamada, para reconstruirla.
        registro_corridas.guardar("pm", system=_PROMPT, user=user, salida=payload, meta=meta, herramientas=llamadas)
        if payload is None:                         # no emitió ni tras el empujón → NO_ACTION explícito
            return PMDecision(meta=meta, acciones=[], respuestas_flags=[], operar_ahora=False,
                              razon_timing="el PM no emitió una decisión (sin acción)")
        invalidos = []
        for a in payload.get("acciones", []):
            # IA2 6.2b (23-12): un peso ausente o fuera de [0,1] en una orden que MUEVE capital no se reinterpreta (antes
            # ausente → 0 = liquidar; 3 → 1,0 = tope del IPS). mantener/caja/vender no usan el peso → 0 si falta.
            w = a.get("peso_objetivo")
            if a.get("accion") in ("comprar", "aumentar", "recortar"):
                if not _finito(w) or not (0.0 <= float(w) <= 1.0):
                    invalidos.append(f"{a.get('ticker')} {a.get('accion')} peso={w!r}")
                    a["peso_objetivo"] = 0.0
                else:
                    a["peso_objetivo"] = float(w)
            else:
                a["peso_objetivo"] = _clamp(w if w is not None else 0.0)
            a["conviccion_0_1"] = _clamp(a.get("conviccion_0_1", 0.0))
        if invalidos:
            payload["operar_ahora"] = False
            payload["razon_timing"] = (f"decisión incompleta: peso inválido en {', '.join(invalidos)} (debe ser una "
                                       f"fracción 0-1) → no se opera esta corrida. " + str(payload.get("razon_timing") or ""))
        # ROBUSTEZ (2026-12-14): `operar_ahora` es el ÚLTIMO campo del schema; si la salida se trunca
        # (p.ej. max_tokens con muchas fichas) la API devuelve el tool_use parcial y este bool se pierde →
        # crasheaba toda la corrida (igual que pasó con razon_timing, ver schemas.py). Sin este campo la
        # decisión está incompleta: default SEGURO = NO operar (no ejecutar un set de acciones posiblemente
        # parcial); el orquestador no despliega capital y queda registrado el porqué.
        if "operar_ahora" not in payload:
            payload["operar_ahora"] = False
            if not payload.get("razon_timing"):
                payload["razon_timing"] = ("decisión incompleta: el PM no emitió 'operar_ahora' (probable "
                                           "truncación de la salida) → no se opera esta corrida")
        return PMDecision.model_validate({"meta": meta.model_dump(), **payload})


def _finito(x) -> bool:
    try:
        f = float(x)
        return f == f and f not in (float("inf"), float("-inf"))
    except (TypeError, ValueError):
        return False


def _clamp(x, lo: float = 0.0, hi: float = 1.0) -> float:
    return max(lo, min(hi, float(x))) if _finito(x) else lo
