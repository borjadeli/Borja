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
from datetime import date, timedelta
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
        if rt and t and (t == rt or t.startswith(rt + " ") or rt.startswith(t + " ")
                         or (len(rt) >= 60 and t.startswith(rt))):    # titular recortado (el motivo guarda 120)
            return True
    return False


def registrar_revisada(ticker: str, titulo: str, *, motivo: str, por: str, url: str = "",
                       hoy: date | None = None, path: Path | str | None = None) -> bool:
    """Anota un titular como YA REVISADO para ese ticker (no vuelve a abrir la ficha). Lo llama el mantenimiento al
    liberar una noticia inmaterial (bug 28-12, AVAV: la liberación no lo anotaba y el monitor la volvía a cerrar con
    el MISMO titular). Idempotente: si ya estaba, no escribe. Devuelve True si lo agregó."""
    from types import SimpleNamespace
    p = Path(path) if path else REVISADAS_PATH
    data = cargar_revisadas(p)
    lst = data.setdefault(str(ticker).upper(), [])
    if not (titulo or "").strip() or ya_revisada(SimpleNamespace(titulo=titulo, url=url), lst):
        return False
    lst.append({"titulo": titulo.strip(), "url": url, "revisado": (hoy or date.today()).isoformat(), "por": por,
                "motivo": motivo})
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    return True


# --- ¿el titular NOMBRA a la empresa? -----------------------------------------------------------------------------
# El RSS de Yahoo por ticker mezcla notas "relacionadas" (SPXC bajo CARR, ERock bajo VST, Nvidia bajo SMCI/IREN/NBIS,
# Marvell bajo COHR/CRDO/LITE) y Google News trae empresas parecidas (Hepsiburada para "HIMS stock"): ~20 de las 73
# alertas de prensa del log hasta el 22-12 eran de OTRA empresa y cerraban el candado de una ficha sana. Regla: un
# titular cuenta solo si nombra el ticker o el nombre de la empresa.

# Palabras finales que no identifican a la empresa (forma legal) — se recortan del final del nombre.
_SUFIJOS_LEGALES = frozenset({
    "inc", "incorporated", "corp", "corporation", "co", "company", "ltd", "limited", "plc", "llc", "lp", "sa", "se",
    "ag", "nv", "n", "v", "kk", "spa", "ab", "asa", "oyj", "holdings", "holding", "group", "de", "nj", "and", "the",
})
# Primeras palabras demasiado comunes para valer solas ("Applied" = Applied Materials, "Constellation" = Constellation
# Energy, "Powell" = el presidente de la Fed): para esas hace falta el nombre completo o el ticker.
_PRIMERA_GENERICA = frozenset({
    "american", "applied", "advanced", "general", "global", "international", "national", "united", "first", "new",
    "energy", "power", "digital", "century", "sterling", "carrier", "galaxy", "expand", "uranium", "constellation",
    "oscar", "powell", "data", "cloud", "quantum", "rocket", "space", "nuclear", "solar", "micro", "standard",
    "summit", "alpha", "apex", "pacific", "atlantic", "north", "south", "east", "west", "central", "capital",
    "southern", "western", "eastern", "northern", "great", "royal", "union", "liberty", "pioneer", "frontier",
    "titan", "atlas", "vista", "core", "prime", "smart", "silicon", "health", "medical", "rare", "lithium",
    "copper", "gold", "silver", "metals", "mining", "electric", "precision", "integrated", "universal", "blue",
    "green", "black", "golden", "star", "iron", "steel", "auto", "security", "defense", "clean", "future", "vision",
    "edge", "peak", "bridge", "crown", "federal", "state", "home", "life", "care", "harbor", "insight", "target",
    "super", "poet",
})
_PREFIJO_BOLSA = r"(?:NYSE(?:\s*American)?|NASDAQ|Nasdaq|AMEX|TSX(?:V)?|ASX|LSE|HKEX|TYO)"


def _palabras(t: str) -> list[str]:
    return re.sub(r"[^a-z0-9]+", " ", (t or "").lower().replace("&", " and ")).split()


def _nucleo(nombre: str) -> list[str]:
    """Nombre sin la forma legal, en palabras normalizadas: "Ichor Holdings, Ltd." → ["ichor"]."""
    w = _palabras(nombre)
    while w and w[-1] in _SUFIJOS_LEGALES:
        w.pop()
    while w and w[0] == "the":
        w.pop(0)
    return w


def nombre_busqueda(nombre: str | None) -> str | None:
    """Nombre para la consulta de Google News, sin la forma legal y con su grafía: "Hims & Hers Health, Inc." →
    "Hims & Hers Health". None si no queda nada."""
    toks = (nombre or "").split()
    while toks and (not _palabras(toks[-1]) or all(p in _SUFIJOS_LEGALES for p in _palabras(toks[-1]))):
        toks.pop()
    out = " ".join(toks).strip(" ,.;/")
    return out or None


def alias_empresa(nombres) -> list[str]:
    """Frases (normalizadas) que cuentan como "el titular nombra a la empresa": el nombre sin forma legal y, si tiene
    más de una palabra, la primera sola cuando es distintiva (≥4 letras y no genérica: "Marvell", "Centrus", "Hims")."""
    out: list[str] = []
    for n in nombres or []:
        w = _nucleo(n)
        if not w:
            continue
        cands = [" ".join(w)]
        if len(w) > 1 and len(w[0]) >= 4 and w[0] not in _PRIMERA_GENERICA:
            cands.append(w[0])
        if len(w) > 1 and len(w[0]) <= 3 and len(w[1]) >= 4:
            cands.append(w[0] + w[1][:4])     # 30-12: marcas contraídas ("ON Semiconductor" → "onsemi")
        for c in cands:
            if c not in out:
                out.append(c)
    return out


def _menciona_ticker(titulo: str, ticker: str) -> bool:
    tk = (ticker or "").upper()
    cands = [tk]
    base = tk.split(".")[0]
    if "." in tk and len(base) >= 2 and any(ch.isalpha() for ch in base):
        cands.append(base)                    # CSU.TO → "CSU"; una base numérica (3445.T, 0522.HK) no vale sola
    for c in cands:
        e = re.escape(c)
        if len(c) == 1:
            # "S" o "T" sueltos aparecen en "U.S." o "S&P": exigir forma de ticker
            pat = rf"\({e}\)|\${e}\b|{_PREFIJO_BOLSA}\s*:\s*{e}\b"
        else:
            if len(c) <= 2 and titulo.isupper():
                continue                      # titular en mayúsculas: "ON" / "MP" pueden ser palabras
            pat = rf"(?<![A-Za-z0-9.&]){e}(?![A-Za-z0-9&]|\.[A-Za-z])"
        if re.search(pat, titulo):
            return True
    return False


def nombra_empresa(titulo: str, ticker: str, alias: list[str], *, fuente: str = "") -> bool:
    """¿El titular nombra a la empresa (ticker, con mayúsculas, o alguno de sus `alias`)? A los de Google News se les
    saca el " - Fuente" del final antes de mirar."""
    t = titulo or ""
    if fuente == "Google News" and " - " in t:
        t = t.rsplit(" - ", 1)[0]
    if _menciona_ticker(t, ticker):
        return True
    texto = " " + " ".join(_palabras(t)) + " "
    return any(f" {a} " in texto for a in alias or [])


NOMBRES_CACHE = Path("data/cache/nombres_empresa.json")


def _nombres_nx() -> dict[str, str]:
    from backend.database import session_scope
    from backend.ledger.models import NxEmpresa
    with session_scope() as s:
        return {e.ticker.upper(): e.nombre for e in s.query(NxEmpresa).all() if e.nombre}


def cargar_nombres(tickers, *, nx_fn=None, sec_fn=None, yahoo_fn=None, cache_path: Path | str | None = None,
                   hoy: date | None = None) -> dict[str, list[str]]:
    """Nombres de cada empresa, para el filtro de relevancia y la consulta de Google News. Las fichas no traen el
    nombre: sale del roster (`nx_empresa`), de la razón social de la SEC y, si ninguno lo tiene (extranjeras), de
    Yahoo, guardado en `data/cache/nombres_empresa.json` (se refresca a los 30 días). Una fuente caída da menos
    nombres, nunca un error: sin nombre el filtro acepta solo titulares con el ticker."""
    hoy = hoy or date.today()
    if nx_fn is None:
        nx_fn = _nombres_nx
    if sec_fn is None:
        from backend.services.edgar import get_company_title as sec_fn
    if yahoo_fn is None:
        from backend.services.market_data import nombre_yahoo as yahoo_fn
    try:
        nx = {str(k).upper(): v for k, v in (nx_fn() or {}).items()}
    except Exception:  # noqa: BLE001
        nx = {}
    cp = Path(cache_path) if cache_path else NOMBRES_CACHE
    try:
        cache = json.loads(cp.read_text(encoding="utf-8")) if cp.exists() else {}
    except (OSError, ValueError):
        cache = {}
    cache_cambio = False
    out: dict[str, list[str]] = {}
    for tk in tickers or []:
        tk = str(tk).upper()
        ns: list[str] = []
        for fuente in (lambda: nx.get(tk), lambda: sec_fn(tk)):
            try:
                n = fuente()
            except Exception:  # noqa: BLE001
                n = None
            if n and n not in ns:
                ns.append(n)
        if not ns:
            c = cache.get(tk) or {}
            vigente = c.get("nombre") and (c.get("fecha") or "") >= (hoy - timedelta(days=30)).isoformat()
            if not vigente:
                try:
                    n = yahoo_fn(tk)
                except Exception:  # noqa: BLE001
                    n = None
                if n:
                    cache[tk] = {"nombre": n, "fecha": hoy.isoformat()}
                    cache_cambio = True
            if (cache.get(tk) or {}).get("nombre"):
                ns.append(cache[tk]["nombre"])
        if ns:
            out[tk] = ns
    if cache_cambio:
        try:
            cp.parent.mkdir(parents=True, exist_ok=True)
            cp.write_text(json.dumps(cache, ensure_ascii=False, indent=1), encoding="utf-8")
        except OSError:
            pass
    return out


def noticias_materiales(fichas: dict, *, news_fn, hoy: date | None = None,
                        revisadas: dict[str, list[dict]] | None = None,
                        nombres: dict[str, list[str]] | None = None,
                        descartados: list | None = None) -> tuple[list[str], list[EventoNoticia]]:
    """Núcleo puro. `news_fn(ticker, nombre)` → lista de NewsItem (inyectable para test). Marca EN_REVISION
    (muta `ficha.estado` in-place, como `poller.pollear`; el caller persiste) las VIGENTES con un titular
    material POSTERIOR a su `ref`. Devuelve (en_revision, eventos).
    `revisadas` (auditoría tanda 3, B1): un titular que ya se revisó y se descartó NO reabre la ficha (antes un titular
    genérico de Trefis volvía a poner NRG EN_REVISION en cada corrida hasta el próximo deep).
    `nombres` ({TICKER: [nombres]}, de `cargar_nombres`): un titular material que NO nombra a la empresa (ni ticker
    ni nombre) se descarta; si se pasa `descartados`, se le agregan (ticker, titulo) para el log."""
    hoy = hoy or date.today()
    revisadas = revisadas or {}
    nombres = nombres or {}
    en_revision: list[str] = []
    eventos: list[EventoNoticia] = []
    for tk, f in (fichas or {}).items():
        ns = list(nombres.get(str(tk).upper()) or [])
        if getattr(f, "nombre", None) and f.nombre not in ns:
            ns.append(f.nombre)
        alias = alias_empresa(ns)
        try:
            items = news_fn(tk, nombre_busqueda(ns[0]) if ns else None) or []
        except Exception:  # noqa: BLE001 — un fallo de RSS en un nombre no tumba el resto
            continue
        ref = _ref(f)
        nuevos = []
        for it in items:
            if getattr(it, "categoria", None) not in _CATEGORIAS_MATERIALES:
                continue
            if ya_revisada(it, revisadas.get(str(tk).upper(), [])):
                continue
            if not nombra_empresa(getattr(it, "titulo", "") or "", str(tk), alias,
                                  fuente=getattr(it, "fuente", "") or ""):
                if descartados is not None:
                    descartados.append((str(tk).upper(), getattr(it, "titulo", "") or ""))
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
