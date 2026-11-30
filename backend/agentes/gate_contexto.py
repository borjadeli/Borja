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
