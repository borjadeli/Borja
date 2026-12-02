"""Ingesta automática de los Substack/RSS del roster de discovery (doc 90).

Baja los feeds de las cuentas del roster que tienen RSS, extrae los tickers de cada post nuevo y los rutea por el MISMO
camino que la carga manual (`inbox_discovery.procesar_post`): ticker nuevo → ResearchQueue (lead), conocido → se anota.
Una mención sigue siendo un LEAD, no evidencia.

Reutiliza la infra de `backend/services/news.py` (feedparser + fetch curl_cffi/chrome + strip_html). Determinista, $0 de
LLM. Cursor por fuente (`data/inbox_rss_cursor.json`) para procesar SOLO lo nuevo; primera corrida limitada a los últimos
`dias_backfill` días para no inundar la cola con el histórico del feed.
"""
from __future__ import annotations

import json
from calendar import timegm
from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import feedparser
import yaml

from backend.agentes.inbox_discovery import procesar_post, registrar_post
from backend.services.news import _http_get, _strip_html

_ROSTER = Path(__file__).resolve().parent.parent.parent / "config" / "roster_discovery.yaml"
_CURSOR = Path(__file__).resolve().parent.parent.parent / "data" / "inbox_rss_cursor.json"
_DIAS_BACKFILL = 21


@dataclass
class PostRSS:
    titulo: str
    url: str
    ts: str          # ISO datetime (para el cursor: procesar solo lo posterior)
    fecha: str       # YYYY-MM-DD (para el log/motivo)
    texto: str       # título + cuerpo sin HTML (de ahí se extraen los tickers)


def _fecha_de_entry(e) -> tuple[str, str]:
    pp = e.get("published_parsed") or e.get("updated_parsed")
    dt = datetime.fromtimestamp(timegm(pp), tz=timezone.utc) if pp else datetime.now(timezone.utc)
    return dt.isoformat(), dt.date().isoformat()


def parsear_feed(xml_text: str) -> list[PostRSS]:
    """Parsea un feed RSS/Atom (Substack usa `content:encoded` con el HTML completo) → posts. Puro, testeable."""
    feed = feedparser.parse(xml_text or "")
    out: list[PostRSS] = []
    for e in feed.entries:
        titulo = (e.get("title") or "").strip()
        cont = e["content"][0].get("value", "") if e.get("content") else ""
        cont = cont or e.get("summary") or ""
        ts, fecha = _fecha_de_entry(e)
        out.append(PostRSS(titulo=titulo, url=e.get("link") or "", ts=ts, fecha=fecha,
                           texto=f"{titulo}\n{_strip_html(cont)}"))
    return out


def ingerir_fuente(fuente: str, rss_url: str, *, universo, encolar_fn=None, cursor: str | None = None,
                   dias_backfill: int = _DIAS_BACKFILL, hoy: date | None = None, http_fn=None,
                   path=None) -> tuple[list[PostRSS], str | None]:
    """Baja el feed de UNA fuente y procesa los posts nuevos (posteriores al `cursor`; en la 1ª corrida, los últimos
    `dias_backfill` días). Devuelve (posts_procesados, nuevo_cursor). Best-effort: feed caído → ([], cursor)."""
    xml = (http_fn or _http_get)(rss_url)
    if not xml:
        return [], cursor
    posts = parsear_feed(xml)
    if cursor:
        nuevos = [p for p in posts if p.ts > cursor]
    else:                                              # primera vez: solo lo reciente (no inundar con el histórico)
        limite = ((hoy or date.today()) - timedelta(days=dias_backfill)).isoformat()
        nuevos = [p for p in posts if p.fecha >= limite]
    for p in nuevos:
        res = procesar_post(texto=p.texto, fuente=fuente, universo=universo, fecha=p.fecha, url=p.url,
                            encolar_fn=encolar_fn, path=path)
        # digest de lectura: el post queda visible aunque no haya cashtags (autores de prosa no los usan).
        registrar_post(fuente=fuente, titulo=p.titulo, url=p.url, fecha=p.fecha,
                       n_tickers=len(res.leads) + len(res.conocidos), path=path)
    nuevo_cursor = max((p.ts for p in posts), default=cursor)
    return nuevos, nuevo_cursor


def cargar_roster(path=None) -> list[dict]:
    try:
        return (yaml.safe_load(Path(path or _ROSTER).read_text(encoding="utf-8")) or {}).get("cuentas", [])
    except Exception:  # noqa: BLE001
        return []


def _leer_cursores(path=None) -> dict:
    p = Path(path or _CURSOR)
    try:
        return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}
    except Exception:  # noqa: BLE001
        return {}


def _guardar_cursores(cur: dict, path=None) -> None:
    p = Path(path or _CURSOR)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(cur, ensure_ascii=False, indent=2), encoding="utf-8")


def ingerir_roster(*, universo, encolar_fn=None, roster=None, http_fn=None, hoy: date | None = None,
                   cursor_path=None, log_path=None) -> dict:
    """Driver: por cada cuenta del roster con `rss`, baja el feed e ingiere lo nuevo, persistiendo el cursor por fuente.
    Una fuente que falla NO frena a las demás. Devuelve {fuente: nº de posts nuevos procesados}."""
    roster = roster if roster is not None else cargar_roster()
    cursores = _leer_cursores(cursor_path)
    resumen: dict[str, int] = {}
    for c in roster:
        rss = c.get("rss")
        fuente = c.get("nombre")
        if not rss or not fuente:
            continue
        try:
            nuevos, nuevo_cursor = ingerir_fuente(fuente, rss, universo=universo, encolar_fn=encolar_fn,
                                                  cursor=cursores.get(fuente), hoy=hoy, http_fn=http_fn, path=log_path)
        except Exception:  # noqa: BLE001 — un feed roto no frena el barrido
            resumen[fuente] = -1
            continue
        if nuevo_cursor:
            cursores[fuente] = nuevo_cursor
        resumen[fuente] = len(nuevos)
    _guardar_cursores(cursores, cursor_path)
    return resumen
