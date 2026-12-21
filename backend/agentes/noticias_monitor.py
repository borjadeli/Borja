"""Monitor de NOTICIAS (prensa) de los nombres vigilados — el hueco que EDGAR no cubre.

EDGAR solo tiene filings y con lag (el 8-K se presenta hasta 4 días hábiles después del evento; una noticia
material —p.ej. se cae un contrato con un cliente grande, o la contraparte lo anuncia— sale en PRENSA primero y
puede no generar un filing propio de la empresa chica). Este monitor baja RSS (Yahoo + Google News, $0, sin LLM)
de cada ficha vigilada y, si hay un titular MATERIAL nuevo (posterior a lo que vio el deep), marca la ficha
EN_REVISION — igual que un 8-K REVISION en el poller (`poller.pollear`). Eso cierra el candado hasta re-deepear;
el LLM recién entra en el deep. Aditivo: no cambia el poller de EDGAR, corre en paralelo.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date

# Categorías que invalidan o mueven la tesis → cierran el candado. 'insider' se ignora (ruido: la venta de
# insiders no dice nada, igual que en el carril de smart money).
_CATEGORIAS_MATERIALES = ("negativo", "contrato")


@dataclass
class EventoNoticia:
    ticker: str
    titulo: str
    fecha: str                     # iso date de publicación (o de hoy si el feed no la trae)
    categoria: str                 # "negativo" | "contrato"
    keywords: list[str] = field(default_factory=list)
    url: str = ""


def _ref(f) -> str:
    """Lo último que vio la tesis: max(conocido_hasta, fecha_deep). Un titular anterior a esto ya está digerido."""
    return max(getattr(f, "conocido_hasta", None) or "", getattr(f, "fecha_deep", None) or "")


def noticias_materiales(fichas: dict, *, news_fn, hoy: date | None = None) -> tuple[list[str], list[EventoNoticia]]:
    """Núcleo puro. `news_fn(ticker, nombre)` → lista de NewsItem (inyectable para test). Marca EN_REVISION
    (muta `ficha.estado` in-place, como `poller.pollear`; el caller persiste) las VIGENTES con un titular
    material POSTERIOR a su `ref`. Devuelve (en_revision, eventos)."""
    hoy = hoy or date.today()
    en_revision: list[str] = []
    eventos: list[EventoNoticia] = []
    for tk, f in (fichas or {}).items():
        try:
            items = news_fn(tk, getattr(f, "nombre", None)) or []
        except Exception:  # noqa: BLE001 — un fallo de RSS en un nombre no tumba el resto
            continue
        ref = _ref(f)
        nuevos = []
        for it in items:
            if getattr(it, "categoria", None) not in _CATEGORIAS_MATERIALES:
                continue
            pub = getattr(it, "publicado", None)
            fiso = pub.date().isoformat() if pub else None
            # solo lo POSTERIOR a lo que vio el deep (evita re-marcar noticias ya digeridas). Sin fecha → se incluye.
            if fiso and ref and fiso <= ref[:10]:
                continue
            nuevos.append((it, fiso))
        if not nuevos:
            continue
        for it, fiso in nuevos:
            eventos.append(EventoNoticia(
                ticker=tk.upper(), titulo=getattr(it, "titulo", "") or "",
                fecha=fiso or hoy.isoformat(), categoria=it.categoria,
                keywords=list(getattr(it, "keywords_match", None) or []), url=getattr(it, "url", "") or ""))
        if getattr(f, "estado", None) == "VIGENTE":
            f.estado = "EN_REVISION"
            _it, _fiso = nuevos[-1]
            f.motivos_revision = list(getattr(f, "motivos_revision", None) or []) + [
                f"noticia material ({getattr(_it, 'categoria', '?')}, {_fiso or hoy.isoformat()}): "
                f"{(getattr(_it, 'titulo', '') or '')[:120]}"]
            en_revision.append(tk.upper())
    return en_revision, eventos
