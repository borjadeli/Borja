"""Inbox de DISCOVERY desde cuentas seguidas (X / Substack / Reddit) — doc 90, "encontrar la 191".

Las 3 IAs convergieron: seguir a inversores/especialistas NO para copiarles, sino para que **soplen nombres que el
scanner ni sabe que existen**. Y una regla dura (coincide con `descubrimiento.py`, r6 #3): **una mención social NO es
evidencia** — es un LEAD. El sistema la usa solo para decidir A QUÉ MIRAR; después busca la fuente primaria él solo.

Ruteo de cada ticker nombrado por una cuenta del roster:
- NUEVO (no en el universo) → **lead**: se encola a la `ResearchQueue` EXISTENTE (origen=`inbox:<fuente>`, P2); el
  drenaje/discovery lo investiga con el MISMO comité. La mención es el `origen`, NUNCA entra como prueba ni como score.
- CONOCIDO (ya en el universo) → se ANOTA (un nombre que ya seguimos recibiendo atención); sin acción.

Determinista, $0 (sin LLM, sin red en el core). La ingesta automática (RSS de Substack/Reddit) es un agregado posterior;
el core es manual-first (anda para X, que no tiene RSS) — el operador pega el post y el sistema extrae/rutea.
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path

_PATH = Path(__file__).resolve().parent.parent.parent / "data" / "inbox_discovery.jsonl"

# Un cashtag EXPLÍCITO ($XYZ) es la señal confiable de que un inversor nombra un ticker (sirve para nombres NUEVOS).
# Un token suelto en mayúsculas es ruido (AI, CEO, US) → solo se toma si matchea un ticker CONOCIDO (no inventar del inglés).
_CASHTAG = re.compile(r"\$([A-Za-z]{1,5})(?:\.[A-Za-z]{1,2})?\b")
_TOKEN = re.compile(r"\b([A-Z]{2,5})\b")
# cashtags que NO son tickers (jerga/siglas frecuentes en posts financieros)
_FALSOS = {"USD", "CEO", "CFO", "COO", "AI", "US", "ETF", "IPO", "EPS", "SEC", "YOY", "FY", "Q1", "Q2", "Q3", "Q4",
           "ATH", "YTD", "EV", "FCF", "TAM", "GDP", "FED", "CPI", "AH", "PM", "DD", "TLDR"}


def extraer_tickers(texto: str, *, conocidos=None) -> list[str]:
    """Tickers nombrados en un post. Los CASHTAGS ($XYZ) se toman siempre (nombres nuevos y conocidos); los tokens
    sueltos en mayúsculas SOLO si matchean el universo `conocidos` (para no confundir palabras en inglés con tickers).
    Devuelve la lista ordenada y en mayúsculas. $0."""
    texto = texto or ""
    out = {m.group(1).upper() for m in _CASHTAG.finditer(texto)} - _FALSOS
    if conocidos:
        conocidos = {t.upper() for t in conocidos}
        out |= {tok for tok in _TOKEN.findall(texto) if tok in conocidos}
    return sorted(out)


@dataclass
class ResultadoInbox:
    fuente: str
    leads: list[str] = field(default_factory=list)       # nuevos (no en universo) → encolados a research
    conocidos: list[str] = field(default_factory=list)   # ya en el universo → anotados, sin acción


def _registrar(record: dict, path: Path | str | None = None) -> None:
    p = Path(path or _PATH)
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(record, ensure_ascii=False) + "\n")


def procesar_post(*, texto: str, fuente: str, universo, fecha: str | None = None, url: str | None = None,
                  precio_en_mencion: dict | None = None, encolar_fn=None, path: Path | str | None = None) -> ResultadoInbox:
    """Procesa UN post de una cuenta del roster: extrae tickers, rutea (lead→research / conocido→anota) y loguea
    append-only. `encolar_fn(ticker, *, origen, prioridad, motivo)` = ResearchQueue.encolar (inyectable para tests).
    `precio_en_mencion`: {ticker: precio} opcional (para medir el track record de la cuenta más adelante). $0."""
    universo = {t.upper() for t in universo}
    precio_en_mencion = precio_en_mencion or {}
    fecha = fecha or datetime.now(timezone.utc).date().isoformat()
    res = ResultadoInbox(fuente=fuente)
    for tk in extraer_tickers(texto, conocidos=universo):
        es_lead = tk not in universo
        if es_lead:
            res.leads.append(tk)
            if encolar_fn is not None:
                encolar_fn(tk, origen=f"inbox:{fuente}", prioridad="P2",
                           motivo=f"mencionado por {fuente} ({fecha})" + (f" {url}" if url else ""))
        else:
            res.conocidos.append(tk)
        _registrar({"tipo": "mencion", "ts": datetime.now(timezone.utc).isoformat(), "fecha": fecha,
                    "fuente": fuente, "ticker": tk, "clase": "lead" if es_lead else "conocido",
                    "url": url, "precio_en_mencion": precio_en_mencion.get(tk)}, path)
    return res


def registrar_post(*, fuente: str, titulo: str, url: str | None, fecha: str, n_tickers: int,
                   path: Path | str | None = None) -> None:
    """Loga un POST nuevo de una cuenta (digest de lectura), haya o no extraído tickers. Así los autores que escriben
    en PROSA (sin cashtags) igual quedan visibles para que el operador los lea. Append-only."""
    _registrar({"tipo": "post", "ts": datetime.now(timezone.utc).isoformat(), "fecha": fecha, "fuente": fuente,
                "titulo": titulo, "url": url, "n_tickers": n_tickers}, path)


def posts_recientes(path: Path | str | None = None, *, limite_fecha: str | None = None) -> list[dict]:
    """Posts logueados (digest de lectura), más recientes primero; opcional desde `limite_fecha` (YYYY-MM-DD)."""
    out = [m for m in leer_menciones(path) if m.get("tipo") == "post"
           and (limite_fecha is None or m.get("fecha", "") >= limite_fecha)]
    out.sort(key=lambda m: m.get("fecha", ""), reverse=True)
    return out


def leer_menciones(path: Path | str | None = None) -> list[dict]:
    p = Path(path or _PATH)
    if not p.exists():
        return []
    out = []
    for ln in p.read_text(encoding="utf-8").splitlines():
        ln = ln.strip()
        if ln:
            try:
                out.append(json.loads(ln))
            except json.JSONDecodeError:
                continue
    return out


def leads_pendientes(path: Path | str | None = None) -> list[dict]:
    """Agrega los leads (nuevos, no en universo) por ticker: cuántas cuentas lo nombraron y cuáles. Ordena por cantidad
    de fuentes DISTINTAS desc (un nombre que nombran 3 cuentas distintas pesa más que uno que repite 1 cuenta). Nota: la
    señal es 'varias cuentas INDEPENDIENTES', no 'muchos posts' (IA2: deduplicar fuentes, no publicaciones)."""
    agg: dict[str, dict] = {}
    for m in leer_menciones(path):
        if m.get("clase") != "lead":
            continue
        tk = m["ticker"]
        a = agg.setdefault(tk, {"ticker": tk, "fuentes": set(), "menciones": 0, "ultima": ""})
        a["fuentes"].add(m.get("fuente"))
        a["menciones"] += 1
        a["ultima"] = max(a["ultima"], m.get("fecha", ""))
    filas = [{"ticker": a["ticker"], "n_fuentes": len(a["fuentes"]), "fuentes": sorted(a["fuentes"]),
              "menciones": a["menciones"], "ultima": a["ultima"]} for a in agg.values()]
    filas.sort(key=lambda f: (f["n_fuentes"], f["ultima"]), reverse=True)   # más fuentes distintas / más reciente primero
    return filas
