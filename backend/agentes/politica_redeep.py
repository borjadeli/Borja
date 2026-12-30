"""Política de RE-DEEPS de la Research Queue (operador 2026-12-22/23).

Lo dijo el operador: "no quiero un redeep, no tiene sentido a menos que hayamos cambiado muchas cosas en la manera de
evaluar" y "los redeeps ya habíamos dicho que no". Un deep es un análisis COMPLETO y CIEGO: el Analista no recibe el
motivo del pedido. Si se repite sobre una tesis reciente sin dato nuevo, se hace el mismo trabajo con el mismo método
y sale lo mismo. Caso testigo (23-12): el PM pidió re-deeps de ICHR/MKSI (deeps del 18-12) para esperar los resultados
del 4T26 (febrero). La cola los habría corrido el 28-12, antes de que ese dato exista.

Esta política decide, PEDIDO POR PEDIDO, si hay un motivo de CADENCIA para gastar el deep. NO juzga la empresa ni la
decisión de cartera: es higiene de proceso (qué se investiga y cuándo), como el dedup y el "deep fresco" de la cola.

Pasa (hay motivo):
- lo pidió el OPERADOR, o es un deep en frío (ciego a la ficha previa);
- el nombre no tiene deep (nombre nuevo) o su ficha viene de la plantilla vieja (legacy);
- la tesis tiene `DIAS_TESIS_VIEJA` días o más;
- TTL de un extranjero (no tiene filings SEC, así que el poller por evento no lo ve);
- la ficha está VENCIDA o ROTA;
- la ficha está EN_REVISION por un EVENTO posterior a la tesis: un filing material (poller), una noticia material
  (evaluador de eventos) o una caída de precio que toca la tesis (gate de contexto).
No pasa (se DESCARTA a $0, con el motivo, y el PM lo ve en su packet):
- ficha VIGENTE con tesis reciente: los resultados y eventos materiales la re-encolan solos (poller → EN_REVISION →
  revalidación; noticias → evaluador de eventos). Si al PM no lo convence el juicio de la ficha, decide con su juicio;
- ficha EN_REVISION solo por DATOS (conteo de acciones, deuda, flags del pack, Verificador): el dato se arregla en el
  dato (mantenimiento de fichas, `ops.mantenimiento_fichas`). Un deep ciego saldría igual."""
from __future__ import annotations

from datetime import date

DIAS_TESIS_VIEJA = 90          # ~un trimestre: con resultados nuevos el poller ya la habría re-encolado

# Marcas de los motivos de EN_REVISION que escriben los detectores de EVENTOS. Un test fija que cada escritor siga
# produciendo su marca: si cambia el texto en el escritor, el test lo caza.
#   - poller.py (filing material posterior a la tesis): "filing 8-K 5.02 del ... posterior a la tesis → revalidar"
#   - ciclo_diario (evaluador de eventos):               "evaluador de eventos: lead material → revalidar"
#   - ciclo_diario (gate de contexto por precio):        "caída de precio — ..." / "caída fuerte sin verificar ..."
# 28-12: faltaba "noticia material" (monitor de noticias) → la noticia se clasificaba como DATO: el goteo tenía que
# liberarla con un código de dato y la revalidación la DESCARTABA ("solo por datos") → quedaba trabada (CARR).
MARCAS_EVENTO = ("posterior a la tesis", "evaluador de eventos", "caída de precio", "caída fuerte", "noticia material")


def es_motivo_de_evento(motivo: str) -> bool:
    m = (motivo or "").lower()
    return any(marca in m for marca in MARCAS_EVENTO)


def _dias_desde(fecha: str | None, hoy: date) -> int | None:
    if not fecha:
        return None
    try:
        return (hoy - date.fromisoformat(str(fecha)[:10])).days
    except ValueError:
        return None


def motivo_de_deep(req, ficha, *, hoy: date | None = None) -> tuple[bool, str]:
    """(pasa, motivo). `req` = DeepRequest de la cola; `ficha` = la Ficha actual del ticker o None."""
    hoy = hoy or date.today()
    origen = [str(o).upper() for o in (getattr(req, "origen", None) or [])]
    if "OPERADOR" in origen:
        return True, "pedido del operador"
    if getattr(req, "ciego_a_ficha_previa", False):
        return True, "deep en frío (ciego a la ficha previa)"
    if ficha is None or not getattr(ficha, "fecha_deep", None):
        return True, "nombre sin deep"
    if getattr(ficha, "contexto_sectorial_legacy", False):
        return True, "ficha de la plantilla vieja (legacy)"
    dias = _dias_desde(getattr(ficha, "fecha_deep", None), hoy)
    if dias is not None and dias >= DIAS_TESIS_VIEJA:
        return True, f"tesis vieja ({dias} días)"
    if "TTL" in origen:
        return True, "extranjera sin filings SEC: revalidación por tiempo"
    estado = getattr(ficha, "estado", None)
    if estado in ("VENCIDA", "ROTA"):
        return True, f"ficha {estado}"
    fd = str(getattr(ficha, "fecha_deep", ""))[:10]
    if estado == "EN_REVISION":
        eventos = [m for m in (getattr(ficha, "motivos_revision", None) or []) if es_motivo_de_evento(m)]
        if eventos:
            return True, f"evento posterior a la tesis: {str(eventos[-1])[:160]}"
        return False, (f"ficha EN_REVISION solo por DATOS (deep del {fd}): el dato se arregla en el dato "
                       "(mantenimiento de fichas); un deep ciego con el mismo método sale igual")
    return False, (f"ficha {estado or '?'} con deep del {fd} ({dias if dias is not None else '?'} días) y sin dato "
                   "nuevo: los resultados y eventos materiales la re-encolan solos (poller / evaluador de eventos)")


def depurar(queue, fichas: dict, *, hoy: date | None = None) -> list[dict]:
    """DESCARTA (a $0, con el motivo) los pedidos PENDIENTE sin motivo de deep. Devuelve [{ticker, id, origen,
    motivo}] de lo descartado. `fichas` = {TICKER: Ficha}. Ante un error con un pedido, NO se descarta (se corre)."""
    fuera = []
    for req in list(queue.pendientes()):
        try:
            pasa, motivo = motivo_de_deep(req, (fichas or {}).get(str(req.ticker).upper()), hoy=hoy)
        except Exception:  # noqa: BLE001 — ante la duda, el pedido sigue (no se pierde un deep por un bug acá)
            continue
        if pasa:
            continue
        queue.marcar(req.id, "DESCARTADO", costo_usd=0.0,
                     resultado={"sin_motivo_de_deep": motivo, "politica": "politica_redeep (operador 2026-12-23)"})
        fuera.append({"ticker": str(req.ticker).upper(), "id": req.id, "origen": list(req.origen), "motivo": motivo})
    return fuera


def pedidos_recientes(queue, *, origen: str = "PM", dias: int = 14, hoy: date | None = None,
                      estado_actual: dict[str, str] | None = None) -> list[dict]:
    """Los pedidos de `origen` creados en los últimos `dias`, con su estado y resultado: así el PM ve qué pasó con
    lo que pidió (antes no lo veía y volvía a pedir lo mismo, o creía que un deep estaba en camino).
    `estado_actual` {TK: estado de la ficha HOY}: el resultado guarda el estado al terminar el deep; el 28-12 el PM leía
    "DLO … ficha EN_REVISION" cuando ya estaba VIGENTE (IA2 H13). Se muestra el de hoy."""
    hoy = hoy or date.today()
    estado_actual = {t.upper(): e for t, e in (estado_actual or {}).items() if e}
    out = []
    for r in getattr(queue, "_reqs", []) or []:
        if origen not in (r.origen or []):
            continue
        d = _dias_desde(r.creado, hoy)
        if d is None or d > dias:
            continue
        res = r.resultado or {}
        est = estado_actual.get(str(r.ticker).upper()) or res.get("estado_ficha")
        detalle = (res.get("sin_motivo_de_deep") or res.get("cubierto_por") or res.get("cancelado_por")
                   or res.get("no_comprable") or (f"ficha {est} (hoy)" if est else ""))
        out.append({"ticker": r.ticker, "creado": str(r.creado)[:10], "estado": r.estado, "detalle": str(detalle)[:220]})
    return sorted(out, key=lambda x: x["creado"], reverse=True)          # lo más reciente primero (el packet recorta)


def pedidos_pm_real() -> list[dict]:
    """Para el packet del PM (caller real): depura la cola con las fichas de HOY (así el PM ve el destino real de lo
    que pidió, no un PENDIENTE que igual se iba a descartar) y devuelve sus pedidos recientes."""
    from backend.agentes.ficha_store import StoreFichas
    from backend.agentes.research_queue import ResearchQueue
    q = ResearchQueue()
    fichas = {tk.upper(): f for tk, f in StoreFichas().todos().items()}
    depurar(q, fichas)
    return pedidos_recientes(q, estado_actual={tk: getattr(f, "estado", None) for tk, f in fichas.items()})
