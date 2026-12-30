"""Agente Auditor (v2 Fase 4, doc 55 §1.3 + §4.4) — cuestiona al PM, SIN veto.

Opus 5.5, contexto separado, sin web. Revisa una `PMDecision` y emite objeciones como **predicciones
falsables** (se puntúan ex-post en el ledger; tras N desacuerdos se decide con datos si merece veto —no a
priori). El Auditor NO reescribe la cartera ni impone tamaños. Lo que es número (turnover/holding/
concentración) lo maneja el IPS; el Auditor aporta el juicio que el número no captura (p.ej. "N nombres =
1 apuesta macro"). La demora de 1 ciclo ante objeción alta sobre un AUMENTO la aplica el orquestador.
"""
from __future__ import annotations

from datetime import date
from pathlib import Path

from backend.agentes.base import Agente
from backend.agentes.ips import Violacion
from backend.agentes.schemas import AuditObjecion, AuditReport, PMDecision

PROMPT_VERSION = "auditor_v1"
_PROMPT = (Path(__file__).resolve().parent.parent.parent / "prompts" / "auditor_v1.md").read_text()

# D5 (doc 74): tipos de concentración/coherencia + los 4 hallazgos de la búsqueda web adversarial.
_TIPO = ["concentracion", "coherencia_memo_peso", "coherencia", "rotacion", "verificacion_fallida",
         "violacion_ips", "omision_material", "evento_proximo", "clausula_filing", "competidor"]
_SEV = ["alta", "media", "baja"]
_S = {"type": "string"}
_MAX_OBJECIONES = 3                   # materialidad (IA2): máx 3/nombre, o el PM aprende a ignorarlas

# web acotada (IA2): búsqueda PARA REFUTAR, no para entender → pocas, dirigidas por checklist.
# tanda 3 (B3, diagnóstico 22-12): con web_search_20260209 el modelo lanza las búsquedas desde código, de a varias
# (4 en un paso + 1 de prueba) → con max_uses=5 la 2ª ronda fallaba "Server tool use limit exceeded" y el Auditor
# concluía que la web "no estuvo disponible". 12 = dos rondas reales (~$0,12 de búsquedas como máximo).
WEB_SEARCH_TOOL = {"type": "web_search_20260209", "name": "web_search", "max_uses": 12}


def _obj(props: dict) -> dict:
    return {"type": "object", "properties": props, "required": list(props), "additionalProperties": False}


_PAYLOAD_SCHEMA = _obj({
    "objeciones": {"type": "array", "items": _obj({
        "tipo": {"type": "string", "enum": _TIPO},
        "detalle": _S,
        "severidad": {"type": "string", "enum": _SEV},
        # tanda 3 (B7): a qué orden apunta — ticker EXACTO como figura en la decisión, o null si es sobre la
        # cartera/decisión entera. Una ALTA con ticker demora solo esa compra; null demora todas.
        "ticker": {"type": ["string", "null"]},
    })},
    "devuelve_al_pm": {"type": "boolean"},
})

EMITIR_AUDITORIA_TOOL = {
    "name": "emitir_auditoria",
    "description": "Emití tus objeciones (máx 3, materiales). Es tu única salida; llamala cuando terminaste.",
    "input_schema": _PAYLOAD_SCHEMA,
}


def _pct(x) -> str:
    return f"{x:.1%}" if isinstance(x, (int, float)) else "—"


def _render_alternativas(decision: PMDecision, cartera: dict[str, float], traza: dict[str, dict] | None,
                         n: int = 5) -> str:
    """IA1+IA2 (consulta forward-looking 23-12): el Auditor no veía qué quedó AFUERA → no podía auditar la espera.
    Las fichas VIGENTES con retorno esperado que no están en cartera ni con peso en la decisión, las n de mayor retorno.
    Es contexto: el Auditor objeta solo si el análisis del PM no explica por qué esperar."""
    dentro = {t.upper() for t, w in (cartera or {}).items() if w} | {
        a.ticker.upper() for a in decision.acciones if a.peso_objetivo > 0}
    filas = [(t, v) for t, v in (traza or {}).items()
             if t != "CAJA" and t not in dentro and v.get("estado_ficha") == "VIGENTE" and v.get("ret_esp") is not None]
    filas.sort(key=lambda x: -x[1]["ret_esp"])
    caja = (traza or {}).get("CAJA", {}).get("caja")
    out = [f"- {t}: retorno esperado {v['ret_esp']:.1%}/a · bear {_pct(v.get('bear'))} · zona {v.get('zona') or '—'} · "
           f"clase {v.get('clase') or '—'}"
           + (f" · catalizadores: {'; '.join(v['catalizadores'])}" if v.get("catalizadores") else "")
           for t, v in filas[:n]]
    if caja:
        out.append(f"- (caja: {caja})")
    return "\n".join(out) or "(sin fichas vigentes fuera de la cartera)"


def _render_decision(decision: PMDecision, traza: dict[str, dict] | None = None) -> str:
    """Una línea por acción. Con `traza` (auditoría tanda 2): la convicción del ANALISTA junto a la del PM (IA2: el
    Auditor citaba 0,60 del PM como si fuera la del memo, 0,40) y el estado de la ficha si NO es VIGENTE (IA1 §9:
    una venta sobre una ficha en revisión merece la pregunta de sobre qué evidencia se decidió)."""
    if not decision.acciones:
        return "(sin acciones — el PM no opera)"
    traza = traza or {}

    def _extra(tk: str) -> str:
        tz = traza.get(tk.upper(), {})
        out = []
        if tz.get("conviccion_analista") is not None:
            out.append(f"Analista {float(tz['conviccion_analista']):.2f}")
        if tz.get("estado_ficha") and tz["estado_ficha"] != "VIGENTE":
            out.append(f"ficha {tz['estado_ficha']}")
        if (tz.get("verif") or "").lower() in ("review", "fail"):
            out.append(f"verif {str(tz['verif']).upper()}")
        if tz.get("caja"):        # IA2 #8: rendimiento de la caja + costo de oportunidad vs el benchmark
            out.append(str(tz["caja"]))
        if tz.get("novedades"):   # IA1 P1.1: qué salió DESPUÉS del deep (¿lo consideró el PM?)
            out.append("NOVEDADES post-deep: " + " | ".join(str(x)[:110] for x in tz["novedades"]))
        return (" · " + " · ".join(out)) if out else ""
    def _detalle(a) -> str:
        # IA1 H7 = IA2 5.1 (23-12): el Auditor objetaba como "omitido" lo que el falsador ya decía (DOJ/SMCI) porque no
        # lo veía. Ahora recibe, de cada orden, el porqué del tamaño, el falsador, la salida y lo que trae el dossier.
        tz = traza.get(a.ticker.upper(), {})
        L = [f"    por qué ese tamaño: {a.por_que_ese_tamano}",
             f"    falsador: {a.falsador.afirmacion} (límite {a.falsador.fecha_limite}) · qué me haría vender: "
             f"{a.que_me_haria_vender}"]
        qm = (getattr(a.falsador, "que_lo_mataria", "") or "").strip()
        if qm and qm not in (a.falsador.afirmacion or ""):     # 30-12 (IA1 H1): el umbral puede estar acá
            L.append(f"    lo que mataría la tesis: {qm}")
        if tz.get("ret_esp") is not None or tz.get("bear") is not None:
            L.append(f"    ficha: retorno esperado {_pct(tz.get('ret_esp'))}/a · bear {_pct(tz.get('bear'))}")
        # 30-12 (IA1 H7 = IA2 H4): las mismas líneas ⚖ que ve el PM (instrumentos YA incluidos en el valor por escenario y
        # ajustes del balance). Sin ellas el 28-12 trató el aumento del autorizado de SMCI como una emisión nueva.
        for lp in (tz.get("lineas_puente") or []):
            L.append(f"    ⚖ {lp}")
        if tz.get("red_flags"):
            L.append(f"    red flags del dossier: {', '.join(tz['red_flags'])}")
        if tz.get("catalizadores"):
            L.append(f"    catalizadores del dossier: {'; '.join(tz['catalizadores'])}")
        return "\n" + "\n".join(L)
    return "\n".join(
        f"- {a.ticker}: {a.accion} → peso_objetivo {a.peso_objetivo:.1%} (convicción PM {a.conviccion_0_1:.2f}"
        f"{_extra(a.ticker)}); tesis: {a.tesis}" + (_detalle(a) if a.accion != "caja" or a.ticker != "CAJA" else "")
        for a in decision.acciones)


class Auditor:
    def __init__(self, agente: Agente):
        self.ag = agente

    def auditar(self, decision: PMDecision, *, cartera_actual: dict[str, float], caja_actual: float,
                memo_macro: str = "", verif_por_ticker: dict[str, str] | None = None,
                ips_violaciones: list[Violacion] | None = None, cartera_analisis: str = "",
                controles_deterministas: list[str] | None = None, max_tokens: int = 8192,
                traza_por_ticker: dict[str, dict] | None = None) -> AuditReport:
        cartera_txt = ("\n".join(f"- {t}: {w:.1%}" for t, w in sorted(cartera_actual.items()))
                       or "(cartera vacía)")
        _v = {t: (v or "").lower() for t, v in (verif_por_ticker or {}).items()}
        fails = [t for t, v in _v.items() if v == "fail"]
        fails_txt = ", ".join(fails) if fails else "(ninguno con FAIL)"
        # P1.4 — CONTROLES DETERMINISTAS (capa 1): lo que el código YA detectó en el gate (bloqueos por verificación,
        # stubs sub-piso, datos no reconciliados, entradas fuera de zona). El auditor NO debe ignorarlos.
        ctrl_txt = ("\n".join(f"- {c}" for c in controles_deterministas)
                    if controles_deterministas else "(el código no reportó controles disparados)")
        viol_txt = ("\n".join(f"- {x.regla}: {x.detalle} ({x.tipo})" for x in ips_violaciones)
                    if ips_violaciones else "(sin violaciones del IPS)")
        alt_txt = _render_alternativas(decision, cartera_actual, traza_por_ticker)
        user = (
            f"Fecha de hoy: {date.today().isoformat()}\n\n"
            f"=== CARTERA ACTUAL (caja {caja_actual:.1%}) ===\n{cartera_txt}\n\n"
            f"=== MEMO MACRO ===\n{memo_macro or '(sin memo)'}\n\n"
            f"=== DECISIÓN DEL PM (operar_ahora={decision.operar_ahora}) ===\n{_render_decision(decision, traza_por_ticker)}\n"
            f"Timing: {decision.razon_timing}\n\n"
            f"=== NOMBRES CON VERIFICACIÓN FALLIDA (FAIL) ===\n{fails_txt}\n\n"
            f"=== CONTROLES DETERMINISTAS (capa 1 — el código YA los detectó; NO los ignores) ===\n{ctrl_txt}\n\n"
            f"=== VIOLACIONES DEL IPS DETECTADAS POR EL CÓDIGO ===\n{viol_txt}\n\n"
            f"=== ANÁLISIS DE CARTERA (concentración por factor de tesis · tesis cambiadas) ===\n"
            f"{cartera_analisis or '(sin señales de cartera)'}\n\n"
            f"=== FICHAS VIGENTES QUE EL PM NO COMPRÓ (las de mayor retorno esperado; contexto, no una lista de compra) "
            f"===\n{alt_txt}\n\n"
            f"Aplicá la MISMA vara económica a todos los nombres, comprados y esperados. Mirá primero si el dossier ya "
            f"trae el riesgo (falsador, red flags, catalizadores de cada orden). Buscá en la web en las dos direcciones "
            f"(checklist: eventos vinculantes ≤90d, cláusulas de filings, cambios de guidance/capex, competidor o "
            f"acuerdo nuevo, y el nombre no comprado de mayor retorno). Después llamá a emitir_auditoria. No vetás: objetás con "
            f"predicciones falsables; máx {_MAX_OBJECIONES}, cada una material (cambia un número de D1, un "
            f"falsador o una clasificación), con evidencia (url) y consecuencia. En cada objeción poné `ticker`: el "
            f"ticker EXACTO de la orden a la que apunta (como figura en la decisión), o null si es sobre la cartera o "
            f"la decisión entera — también si objetás la ESPERA (el PM dejó afuera un nombre que su propio análisis "
            f"sostiene): ticker null y el nombre en el detalle. Esperar es una decisión que se audita como comprar. Una objeción tuya (aun ALTA) NO demora la compra: vuelve al PM, que re-decide UNA "
            f"vez. Solo demora una falla de verificación (`verificacion_fallida`: un dato central no se sostiene)."
        )
        payload, _fuentes, meta = self.ag.agentico(
            system=_PROMPT, user=user, tools=[WEB_SEARCH_TOOL, EMITIR_AUDITORIA_TOOL],
            emisor="emitir_auditoria", max_tokens=max_tokens)
        from backend.agentes import registro_corridas            # 30-12 (A6): input completo + salida + fuentes web
        registro_corridas.guardar("auditor", system=_PROMPT, user=user, salida=payload, meta=meta,
                                  herramientas=[{"tool": "web_search", "fuentes": _fuentes}])
        # IA2 (doc 101): el Auditor NO debe aprobar en SILENCIO por truncación/no-emisión. En Opus 5.5 el thinking
        # comparte el tope de tokens; si la respuesta se corta, `agentico` devuelve None. Antes `payload or {}` lo
        # volvía "sin objeciones" (que se lee como 'todo OK') → el Auditor se auto-silenciaba. Fail-safe: una
        # objeción ALTA explícita (el orquestador demora los aumentos) en vez de vía libre. (max_tokens 2048→8192
        # para que la truncación sea rara, no la norma.)
        if payload is None:
            return AuditReport(
                meta=meta, devuelve_al_pm=True,
                objeciones=[AuditObjecion(
                    tipo="coherencia", severidad="alta", proceso=True,
                    detalle="auditoría NO completó (posible truncación: thinking + salida excedieron max_tokens) — "
                            "la decisión NO se puede dar por auditada; reintentar con más tokens antes de ejecutar aumentos")])
        payload["objeciones"] = (payload.get("objeciones") or [])[:_MAX_OBJECIONES]   # materialidad: cap duro
        # tanda 3 (IA1, B3): una auditoría de COMPRAS que no hizo NINGUNA búsqueda no chequeó eventos externos → no se
        # da por completa (igual que la truncación): ALTA sin ticker → el orquestador demora las compras 1 ciclo.
        # Es un control de PROCESO (como el fail-safe de arriba), no un juicio sobre la decisión.
        if (meta.web_searches or 0) == 0 and any(a.accion in ("comprar", "aumentar") for a in decision.acciones):
            payload["objeciones"].append({
                "tipo": "omision_material", "severidad": "alta", "ticker": None, "proceso": True,
                "detalle": "auditoría SIN búsqueda web (0 búsquedas ejecutadas): no se chequearon eventos externos de "
                           "las compras → la decisión no se da por auditada; las compras se demoran 1 ciclo"})
        payload.setdefault("devuelve_al_pm", bool(payload["objeciones"]))
        return AuditReport.model_validate({"meta": meta.model_dump(), **payload})
