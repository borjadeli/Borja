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


def drenar_eventos(ledger, *, evaluar_fn=evaluar_evento, tesis_fn=None, cap: int = 5, excluir=None) -> dict:
    """Atiende hasta `cap` eventos PENDIENTES del ledger (mayor impacto + MÁS VIEJOS primero → sin starvation, review
    IA1 #10.4), los evalúa (web) y GUARDA la evidencia en el ledger. `excluir` = tickers a saltear (review IA2 #8: los
    que YA están EN_REVISION los cubre la revalidación por estado → no gastar Haiku). NO rutea la consecuencia acá: eso
    lo hace `aplicar_consecuencias` (idempotente, recuperable — review IA1 #9). Devuelve {evaluados, costo}."""
    tesis_fn = tesis_fn or (lambda _tk: "")
    excl = {t.upper() for t in (excluir or set())}
    pend = sorted([e for e in ledger.pendientes() if e.ticker.upper() not in excl],
                  key=lambda e: (_TIER_PRIO.get(e.tier, 9), e.registrado, e.ticker))[:max(0, cap)]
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
        ledger.marcar_evaluado(ev.clave, material=bool(r.get("material")), consecuencia=r.get("consecuencia", "nada"),
                               confianza=r.get("confianza"), que_cambio=r.get("que_cambio"),
                               fuente_url=r.get("fuente_url"), resumen=r.get("resumen"))
    return {"evaluados": evaluados, "costo": round(costo, 6)}


def aplicar_consecuencias(ledger, *, encolar_fn, cerrar_candado_fn=None, alerta_fn=None) -> dict:
    """Ejecuta las consecuencias de los eventos EVALUADOS cuya acción aún no se aplicó (idempotente, recuperable):
    `revalidar` → encolar_fn(ticker, motivo) + cerrar_candado_fn(ticker) (review IA1 #10.2: revalidar DEBE cerrar el
    candado) · `alerta` → alerta_fn(texto). Marca accion_aplicada SOLO si se aplicó OK. Devuelve {revalidar, alertas}."""
    revalidar: list[str] = []
    alertas: list[str] = []
    for e in ledger.pendientes_de_accion():
        tk = e.ticker.upper()
        try:
            if e.consecuencia == "revalidar":
                motivo = f"evento {e.tipo}{e.items or ''} material ({e.confianza}): {(e.que_cambio or e.resumen or '')[:120]}"
                encolar_fn(tk, motivo)
                if cerrar_candado_fn is not None:
                    cerrar_candado_fn(tk)              # cierra el candado hasta re-deepear
                revalidar.append(tk)
            elif e.consecuencia == "alerta":
                txt = f"{tk}: {(e.que_cambio or e.resumen or 'evento material')} [conf {e.confianza}]{(' ' + e.fuente_url) if e.fuente_url else ''}"
                if alerta_fn is not None:
                    alerta_fn(txt)
                alertas.append(txt)
            ledger.marcar_accion_aplicada(e.clave)     # solo tras aplicar OK → un fallo se reintenta el próximo ciclo
        except Exception:  # noqa: BLE001 — un fallo al aplicar no tumba el resto; el evento queda pendiente de acción
            continue
    return {"revalidar": revalidar, "alertas": alertas}
