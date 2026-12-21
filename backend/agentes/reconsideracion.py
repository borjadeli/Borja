"""RECONSIDERACIÓN de los nombres VENDIDOS (auditoría tanda 2, IA1 §11): un evento vuelve a abrir la investigación,
el PM decide. NUNCA recompra sola.

IA1: "que el sistema recuerde por qué salió de una empresa, pero nunca vuelva a investigar si desaparecieron las
razones de aquella salida" es otro sesgo a caja. El PM ya escribe, al vender, una condición del tipo "vender fue un
error si SEMAS autoriza Tucumã…" (ERO) o "si el 10-K FY2026 muestra FCF sin factoring…" (HIMS). Pero una vez vendida,
la ficha queda EN_REVISION y nada la vigila: ni el monitor de noticias ni las novedades del packet miran a los vendidos.

Acá, determinista y $0:
  · qué nombres vendió el PM (última decisión EJECUTADA = vender a 0, sin recompra posterior, no en cartera);
  · para el PACKET: fecha y precio de venta, la condición que dejó escrita, y las novedades desde la venta;
  · para el DESPERTAR: un filing NUEVO (últimos 7 días, posterior a la venta) que trae información de negocio —
    periódico, 6-K, u 8-K de resultados / acuerdos / M&A / otros eventos— despierta al PM UNA vez.
El regreso a zona de COMPRA ya despierta por el latido (cualquier ficha, vigente o no) → no se duplica acá.
Para recomprar, el gate exige ficha VIGENTE → el camino es SOLICITAR_DEEP.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, timedelta

_PERIODICOS = {"10-Q", "10-K", "20-F", "40-F"}
# acuerdos, M&A, resultados, otros eventos. 5.02 (directivos) NO despierta: medido sobre los vendidos reales, los 3
# casos eran nombramientos de directorio (ruido que costaría una corrida del PM); igual aparece en la sección.
_ITEMS_8K = {"1.01", "1.02", "2.01", "2.02", "8.01"}
_FORMS_VIGILADOS = ("10-Q", "10-K", "20-F", "40-F", "6-K", "8-K")
LOOKBACK_DIAS = 7                # < ventana de dedup del ciclo (7) → un filing despierta una sola vez
VENTANA_DIAS = 365


@dataclass
class Vendida:
    ticker: str
    fecha_venta: str
    precio_venta: float | None
    tesis: str = ""
    condicion: str = ""            # el falsador que escribió el PM al vender = su condición de reconsideración
    fecha_limite: str | None = None
    novedades: list[str] = field(default_factory=list)
    precio_hoy: float | None = None
    estado_ficha: str | None = None
    zona: str | None = None


def vendidas(eventos: list[dict], *, hoy: date, tenencias=(), ventana_dias: int = VENTANA_DIAS) -> list[Vendida]:
    """Nombres cuya ÚLTIMA decisión ejecutada es vender a 0 (sin compra/aumento ejecutado después), que no están en
    cartera y se vendieron dentro de `ventana_dias`. Más reciente primero."""
    ten = {str(t).upper() for t in (tenencias or ())}
    decs = sorted((e for e in eventos or [] if e.get("tipo") == "decision" and e.get("ejecutada")
                   and str(e.get("ticker", "")).upper() not in ("", "CAJA")),
                  key=lambda e: str(e.get("ts") or e.get("ciclo") or ""))
    ultima: dict[str, dict] = {}
    for e in decs:
        tk, acc = str(e["ticker"]).upper(), e.get("accion")
        peso = e.get("peso_resultante", e.get("peso_objetivo"))
        if acc == "vender" and (peso is None or float(peso) <= 1e-9):
            ultima[tk] = e
        elif acc in ("comprar", "aumentar"):
            ultima.pop(tk, None)
    out = []
    for tk, e in ultima.items():
        fv = str(e.get("ciclo") or e.get("ts") or "")[:10]
        if tk in ten or not fv or (hoy - date.fromisoformat(fv)).days > ventana_dias:
            continue
        out.append(Vendida(ticker=tk, fecha_venta=fv, precio_venta=e.get("precio"), tesis=e.get("tesis") or "",
                           condicion=e.get("falsador_afirmacion") or "", fecha_limite=e.get("falsador_fecha_limite")))
    return sorted(out, key=lambda v: v.fecha_venta, reverse=True)


def _despierta(fl) -> bool:
    tipo = getattr(fl, "tipo", "") or ""
    if tipo in _PERIODICOS or tipo == "6-K":
        return True
    if tipo == "8-K":
        its = {i.strip() for i in (getattr(fl, "items", "") or "").split(",") if i.strip()}
        return bool(its & _ITEMS_8K)
    return False


def motivos_despertar(vend: list[Vendida], *, filings_fn, hoy: date, lookback_dias: int = LOOKBACK_DIAS) -> list[str]:
    """Motivos de DESPERTAR: un filing con información de negocio de un vendido, posterior a la venta y de los
    últimos `lookback_dias`. `filings_fn(ticker)` → RecentFiling. Best-effort por nombre."""
    desde = (hoy - timedelta(days=lookback_dias)).isoformat()
    r: list[str] = []
    for v in vend:
        try:
            fls = filings_fn(v.ticker) or []
        except Exception:  # noqa: BLE001 — un nombre sin EDGAR no tumba el resto
            continue
        for fl in fls:
            f = getattr(fl, "fecha", None)
            fiso = (f.date() if hasattr(f, "date") else f).isoformat() if f else None
            if not fiso or fiso <= v.fecha_venta or fiso <= desde or not _despierta(fl):
                continue
            its = getattr(fl, "items", "") or ""
            r.append(f"{v.ticker} (vendida el {v.fecha_venta}): {fl.tipo} del {fiso}"
                     + (f" ítems {its}" if its else "") + " — ¿se cumple tu condición para reconsiderarla?")
    return r


def para_packet(vend: list[Vendida], fichas: dict, *, novedades_fn=None, precios: dict | None = None) -> list[Vendida]:
    """Completa precio de hoy / estado / zona (de la ficha, si hay) y las novedades DESDE LA VENTA.
    `novedades_fn(fichas_stub) -> {TK: [líneas]}` (la de `novedades_post_deep`, con el corte = fecha de venta)."""
    from types import SimpleNamespace
    for v in vend:
        f = (fichas or {}).get(v.ticker)
        lat = getattr(f, "latido", None) if f is not None else None
        v.precio_hoy = (getattr(lat, "precio", None) if lat else None) or (precios or {}).get(v.ticker)
        v.zona = getattr(lat, "zona", None) if lat else None
        v.estado_ficha = getattr(f, "estado", None) if f is not None else None
    if novedades_fn is not None and vend:
        stubs = {v.ticker: SimpleNamespace(fecha_deep=v.fecha_venta, conocido_hasta="",
                                           nombre=getattr((fichas or {}).get(v.ticker), "nombre", None))
                 for v in vend}
        try:
            nov = novedades_fn(stubs) or {}
        except Exception:  # noqa: BLE001 — contexto
            nov = {}
        for v in vend:
            v.novedades = list(nov.get(v.ticker, []))
    return vend


def render_vendidas(vend: list[Vendida]) -> list[str]:
    if not vend:
        return []
    L = ["VENDIDAS — ¿REABRIR? (lo que vendiste en los últimos 12 meses, con la condición que dejaste escrita al vender "
         "y lo que salió DESPUÉS. Si una novedad cumple o acerca tu condición, pedí SOLICITAR_DEEP con esa hipótesis; "
         "no se recompra sin ficha vigente):"]
    for v in vend:
        px = ""
        if v.precio_venta and v.precio_hoy:
            px = f" · hoy ${v.precio_hoy:,.2f} ({v.precio_hoy / v.precio_venta - 1:+.1%})"
        fic = f" · ficha {v.estado_ficha}/{v.zona or '—'}" if v.estado_ficha else " · sin ficha"
        venta = f"${v.precio_venta:,.2f}" if v.precio_venta else "—"
        L.append(f"- {v.ticker} vendida el {v.fecha_venta} a {venta}{px}{fic}")
        if v.condicion:
            L.append(f"    tu condición al vender: «{v.condicion[:300]}»"
                     + (f" (hasta {v.fecha_limite})" if v.fecha_limite else ""))
        for n in v.novedades:
            L.append(f"    · {n}")
    L.append("")
    return L


def motivos_reales(*, hoy: date | None = None, tenencias=()) -> list[str]:
    """Caller real del ciclo diario: ledger de producción + submissions de EDGAR ($0)."""
    from backend.agentes.ledger_decisiones import LedgerDecisiones
    from backend.services.edgar import get_recent_filings
    hoy = hoy or date.today()
    vend = vendidas(LedgerDecisiones()._eventos(), hoy=hoy, tenencias=tenencias)
    return motivos_despertar(vend, hoy=hoy,
                             filings_fn=lambda t: get_recent_filings(t, tipos=_FORMS_VIGILADOS, dias=LOOKBACK_DIAS + 3))


def packet_real(eventos: list[dict], fichas: dict, tenencias, *, precios: dict | None = None,
                hoy: date | None = None) -> list[Vendida]:
    """Caller real del packet: vendidos del ledger + novedades desde la venta (RSS + EDGAR, $0). Más corto que el
    de las tenencias (3 titulares de 14 días, 3 filings): son 12 nombres y el foco es la condición, no el flujo."""
    from backend.agentes.novedades_post_deep import novedades_reales
    hoy = hoy or date.today()
    return para_packet(vendidas(eventos, hoy=hoy, tenencias=tenencias), fichas, precios=precios,
                       novedades_fn=lambda stubs: novedades_reales(stubs, dias_noticias=14, dias_filings=370,
                                                                   max_titulares=3, max_filings=3))
