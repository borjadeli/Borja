"""NOVEDADES POSTERIORES AL DEEP — lo que se publicó DESPUÉS de lo que vio la tesis (auditoría tanda 2, IA1 P1.1).

Caso ERO (21-12): Ero Copper publicó "Update on the Tucumã Operation" a las 11:00 UTC (nueva lectura anómala de pH,
medidas preventivas, posibles demoras de enero); el PM vendió a las 13:49 sin saberlo y el Auditor tampoco lo vio.
El monitor de noticias (`noticias_monitor`) la descartó: su clasificador por keywords no la consideró "material".

Esto NO es un candado (el candado sigue siendo `noticias_monitor` + poller, que marcan EN_REVISION). Es un canal
INFORMATIVO para el PM y el Auditor antes de decidir: por nombre, los filings y titulares POSTERIORES al corte del
deep. El determinismo solo saca el RUIDO conocido (cadenas de opciones, páginas de cotización, ratings automáticos,
movimientos de 13F); qué titular mueve un supuesto central lo juzga el PM (directiva: determinismo al mínimo).
"""
from __future__ import annotations

import re
from datetime import date

# Ruido de agregadores (scan ERO 21-12: 8 de 12 titulares eran esto). Patrones de TÍTULO, no de fuente: Yahoo y
# Google News reimprimen también los comunicados de la propia empresa, que son la señal.
_RUIDO = re.compile(
    r"(\b[A-Z]{1,6}\d{6}[CP]\d{5,}\b|\b(call|put)\s*\([A-Z]{1,6}\d{6}"          # cadenas de opciones
    r"|stock price, news, quote|historical prices|price and data|stock quote"
    r"|strategic investment guide|stock traders daily|wall street zen|true worth|complete analysis of its"
    r"|zacks rank|simply wall|short interest|stake in |shares (sold|bought|acquired) by|position in "
    r"|(buys|sells|acquires|trims|raises|lowers) (new )?(shares|stake|position|holdings)"
    r"|price target (raised|lowered|cut)|rating (reiterated|upgraded|downgraded)|gets (a )?(downgrade|upgrade)"
    r"|stock price forecast|should you buy|top .{0,40}competitors|stockinvest|stock trades (flat|higher|lower))",
    re.I)
# 30-12 (IA2 H12): un titular que solo describe el movimiento del precio (HIMS, USAR el 28-12) no dice qué supuesto
# cambió: el precio ya está en la ficha. Se saca de las novedades (si trae el porqué, el porqué viene en otro titular).
_SOLO_PRECIO = re.compile(
    r"(\b(shares?|stock)\s+(is\s+|are\s+)?(jump|jumps|jumped|soar|soars|soared|surge|surges|surged|rall(y|ies|ied)"
    r"|climb|climbs|climbed|rise|rises|rose|gain|gains|gained|fall|falls|fell|drop|drops|dropped|plunge|plunges"
    r"|plunged|slide|slides|slid|sink|sinks|sank|tumble|tumbles|tumbled|crater|craters|cratered|slump|slumps|slumped"
    r"|skyrocket|skyrockets|skyrocketed|(trading\s+)?(up|down|higher|lower))\b"
    r"|\bwhy\s+.{1,60}\s+stock\s+(is|was|has been)\b|\bstock\s+(is\s+)?(soaring|sinking|falling|rising|plunging|jumping)\b"
    r"|\b\d+(\.\d+)?%\s+(higher|lower|gain|drop|jump|plunge)\b|\b(52-week|all-time)\s+(high|low)\b)",
    re.I)
_FORMS = ("8-K", "6-K", "10-Q", "10-K", "20-F", "40-F", "S-3", "424B5", "SC 13D", "SC 13D/A")
MAX_TITULARES = 2                # IA1 H10 (23-12): de 196 novedades, 8 eran filings — filings primero, 2 titulares
MAX_FILINGS = 6                  # revisión 2026-12-21: una ficha con deep viejo no debe llenar el packet de 8-K/424B5


def _ref(f) -> str:
    """Lo último que vio la tesis: max(conocido_hasta, fecha_deep) — mismo criterio que `noticias_monitor._ref`."""
    return max(str(getattr(f, "conocido_hasta", None) or ""), str(getattr(f, "fecha_deep", None) or ""))[:10]


def _iso(x) -> str | None:
    if x is None:
        return None
    return (x.date() if hasattr(x, "date") else x).isoformat()


def _nombra(titulo: str, ticker: str, alias: list[str], fuente: str) -> bool:
    """`nombra_empresa`, pero un ticker de ≤3 letras suelto no alcanza (ENS, HBM, ON son también palabras o siglas de
    otras cosas): hace falta el nombre o la forma de ticker — "(ENS)", "$ENS", "NYSE: ENS"."""
    from backend.agentes.noticias_monitor import _PREFIJO_BOLSA, _palabras, nombra_empresa
    base = ticker.upper().split(".")[0]
    if len(base) > 3 or not alias:
        return nombra_empresa(titulo, ticker, alias, fuente=fuente)
    t = titulo.rsplit(" - ", 1)[0] if (fuente == "Google News" and " - " in titulo) else titulo
    texto = " " + " ".join(_palabras(t)) + " "
    if any(f" {a} " in texto for a in alias):
        return True
    e = re.escape(base)
    return bool(re.search(rf"\({e}\)|\${e}\b|{_PREFIJO_BOLSA}\s*:\s*{e}\b", t))


def novedades_post_deep(fichas: dict, *, news_fn, filings_fn, hoy: date | None = None,
                        max_titulares: int = MAX_TITULARES, max_filings: int = MAX_FILINGS,
                        nombres: dict[str, list[str]] | None = None) -> dict[str, list[str]]:
    """{TICKER: [líneas]} con lo publicado DESPUÉS del corte del deep de cada ficha. `news_fn(ticker, nombre)` →
    NewsItem; `filings_fn(ticker)` → RecentFiling (inyectables). Best-effort por nombre: un fallo de red en uno no
    tumba al resto. Solo devuelve los nombres que TIENEN novedades.
    `nombres` ({TICKER: [nombres]}, de `noticias_monitor.cargar_nombres`): 30-12 (IA2 H12) un titular que no nombra a
    la empresa (ni ticker ni nombre) se descarta — HBM recibía noticias de memoria HBM y ENS de otra empresa. Sin
    `nombres` para un ticker, no se filtra por emisor (criterio anterior)."""
    from backend.agentes.noticias_monitor import _norm_titulo, alias_empresa
    hoy = hoy or date.today()
    nombres = {str(k).upper(): v for k, v in (nombres or {}).items()}
    out: dict[str, list[str]] = {}
    for tk, f in (fichas or {}).items():
        tku, ref = tk.upper(), _ref(f)
        lineas: list[str] = []
        try:
            fls = []
            for fl in filings_fn(tku) or []:
                fiso = _iso(getattr(fl, "fecha", None))
                tipo = getattr(fl, "tipo", "") or ""
                if tipo in _FORMS and fiso and (not ref or fiso >= ref):
                    its = getattr(fl, "items", "") or ""
                    fls.append((fiso, f"{fiso} filing {tipo}" + (f" ítems {its}" if its else "")))
            fls.sort(reverse=True)
            lineas += [t for _f, t in fls[:max_filings]]
            if len(fls) > max_filings:
                lineas.append(f"(+{len(fls) - max_filings} filings más desde {ref or 'el corte'})")
        except Exception:  # noqa: BLE001
            pass
        try:
            vistos, tit = set(), []
            ns = list(nombres.get(tku) or [])
            alias = alias_empresa(ns) if ns else None
            for it in news_fn(tku, getattr(f, "nombre", None) or (ns[0] if ns else None)) or []:
                titulo = (getattr(it, "titulo", "") or "").strip()
                fuente = getattr(it, "fuente", "") or ""
                fiso = _iso(getattr(it, "publicado", None))
                # dedupe (IA2 H12: IREN y SMCI repetidos): sin el " - Fuente" de Google News y sin puntuación
                sin_fuente = titulo.rsplit(" - ", 1)[0] if (fuente == "Google News" and " - " in titulo) else titulo
                clave = _norm_titulo(sin_fuente)[:70]
                # el MISMO día del corte se incluye: la comparación es por fecha y el deep pudo cerrarse antes de la
                # noticia (ERO: comunicado 11:00 UTC, dossier 12:00 UTC del 21-12 → "<= ref" lo descartaba).
                if not titulo or _RUIDO.search(titulo) or clave in vistos or (ref and fiso and fiso < ref):
                    continue
                if _SOLO_PRECIO.search(sin_fuente):
                    continue
                if alias is not None and not _nombra(titulo, tku, alias, fuente):
                    continue
                vistos.add(clave)
                cat = getattr(it, "categoria", None)
                tit.append((fiso or hoy.isoformat(), f"{fiso or '¿fecha?'} {'[' + cat + '] ' if cat else ''}{titulo[:140]}"))
            lineas += [t for _f, t in sorted(tit, reverse=True)[:max_titulares]]
        except Exception:  # noqa: BLE001
            pass
        if lineas:
            out[tku] = lineas
    return out


def novedades_reales(fichas: dict, *, dias_noticias: int = 30, dias_filings: int = 120,
                     max_titulares: int = MAX_TITULARES, max_filings: int = MAX_FILINGS) -> dict[str, list[str]]:
    """El caller real (red, $0, sin LLM): RSS Yahoo+Google (`news.get_news_for_ticker`) + submissions de EDGAR."""
    from backend.services import edgar, news
    nombres = None
    try:
        from backend.agentes.noticias_monitor import cargar_nombres
        nombres = cargar_nombres([str(t).upper() for t in (fichas or {})])
    except Exception:  # noqa: BLE001 — sin nombres, no se filtra por emisor (criterio anterior)
        nombres = None
    return novedades_post_deep(
        fichas,
        news_fn=lambda t, n: news.get_news_for_ticker(t, n, dias=dias_noticias, limit=100),
        filings_fn=lambda t: edgar.get_recent_filings(t, tipos=_FORMS, dias=dias_filings),
        max_titulares=max_titulares, max_filings=max_filings, nombres=nombres)
