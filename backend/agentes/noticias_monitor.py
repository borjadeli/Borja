"""Monitor de NOTICIAS (prensa) de los nombres vigilados — el hueco que EDGAR no cubre.

EDGAR solo tiene filings y con lag (el 8-K se presenta hasta 4 días hábiles después del evento; una noticia
material —p.ej. se cae un contrato con un cliente grande, o la contraparte lo anuncia— sale en PRENSA primero y
puede no generar un filing propio de la empresa chica). Este monitor baja RSS (Yahoo + Google News, $0, sin LLM)
de cada ficha vigilada y, si hay un titular MATERIAL nuevo (posterior a lo que vio el deep), marca la ficha
EN_REVISION — igual que un 8-K REVISION en el poller (`poller.pollear`). Eso cierra el candado hasta re-deepear;
el LLM recién entra en el deep. Aditivo: no cambia el poller de EDGAR, corre en paralelo.
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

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


REVISADAS_PATH = Path("data/noticias_revisadas.json")


def _norm_titulo(t: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", (t or "").lower()).strip()


def cargar_revisadas(path: Path | str | None = None) -> dict[str, list[dict]]:
    """Titulares YA REVISADOS y descartados como no materiales (operador / revisión), por ticker:
    `{"NRG": [{"titulo": ..., "url": ..., "revisado": "2026-12-22", "motivo": ...}]}`. Archivo ausente/corrupto → {}."""
    p = Path(path) if path else REVISADAS_PATH
    try:
        data = json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}
    except (OSError, ValueError):
        return {}
    return {str(k).upper(): list(v or []) for k, v in (data or {}).items()} if isinstance(data, dict) else {}


def ya_revisada(item, revisadas_tk: list[dict]) -> bool:
    """¿Este titular ya se revisó? Mismo URL, o mismo título normalizado. Tolera el sufijo " - Fuente" que agrega
    Google News (la misma nota llega por Yahoo sin sufijo y por Google con él: caso NRG/Trefis 21-12)."""
    url = getattr(item, "url", "") or ""
    t = _norm_titulo(getattr(item, "titulo", "") or "")
    for r in revisadas_tk or []:
        if url and url == (r.get("url") or ""):
            return True
        rt = _norm_titulo(r.get("titulo") or "")
        if rt and t and (t == rt or t.startswith(rt + " ") or rt.startswith(t + " ")):
            return True
    return False


def noticias_materiales(fichas: dict, *, news_fn, hoy: date | None = None,
                        revisadas: dict[str, list[dict]] | None = None) -> tuple[list[str], list[EventoNoticia]]:
    """Núcleo puro. `news_fn(ticker, nombre)` → lista de NewsItem (inyectable para test). Marca EN_REVISION
    (muta `ficha.estado` in-place, como `poller.pollear`; el caller persiste) las VIGENTES con un titular
    material POSTERIOR a su `ref`. Devuelve (en_revision, eventos).
    `revisadas` (auditoría tanda 3, B1): un titular que ya se revisó y se descartó NO reabre la ficha (antes un titular
    genérico de Trefis volvía a poner NRG EN_REVISION en cada corrida hasta el próximo deep)."""
    hoy = hoy or date.today()
    revisadas = revisadas or {}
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
            if ya_revisada(it, revisadas.get(str(tk).upper(), [])):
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
