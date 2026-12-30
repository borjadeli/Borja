"""Mantenimiento de fichas EN_REVISION sin deep (operador 2026-12-23). Ver backend/agentes/mantenimiento_fichas.py.
Lo usa la sesión desatendida del goteo (Paso 0 de `ops/prompts_programados/goteo_cola.md`) y la consola.

    .venv/bin/python -m ops.mantenimiento_fichas listar                # EN_REVISION sin revisar (JSON)
    .venv/bin/python -m ops.mantenimiento_fichas leer TK               # texto de los filings citados + portada/filings recientes
    .venv/bin/python -m ops.mantenimiento_fichas liberar TK --codigo EVENTO_INMATERIAL --nota "..." --fuente URL
    .venv/bin/python -m ops.mantenimiento_fichas liberar TK --codigo DATO_CORREGIDO --acciones 413388132 --nota "..." --fuente URL
    .venv/bin/python -m ops.mantenimiento_fichas dejar TK --decision DEEP_POR_EVENTO --nota "..."
    .venv/bin/python -m ops.mantenimiento_fichas nota TK --nota "..." --fuente URL   # nota de datos, sin tocar números
    .venv/bin/python -m ops.mantenimiento_fichas log [--dias 7]       # lo hecho (para el resumen al operador)
"""
from __future__ import annotations

import argparse
import json
import re
import sys


def _fichas() -> dict:
    from backend.agentes.ficha_store import StoreFichas
    return {tk.upper(): f for tk, f in StoreFichas().todos().items()}


def _tenencias() -> set[str]:
    try:
        from ops.poller import _posiciones
        return {t.upper() for t in _posiciones()}
    except Exception:  # noqa: BLE001
        return set()


def cmd_listar() -> int:
    from backend.agentes.mantenimiento_fichas import pendientes
    print(json.dumps(pendientes(_fichas(), tenencias=_tenencias()), ensure_ascii=False, indent=2, default=str))
    return 0


def _limpiar(html: str) -> str:
    t = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", html or "")
    t = re.sub(r"<[^>]+>", " ", t)
    t = re.sub(r"&#x?[0-9a-fA-F]+;|&nbsp;|&amp;", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def _url_filing(rec: dict, i: int, cik: str) -> str:
    return (f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{rec['accessionNumber'][i].replace('-', '')}/"
            f"{rec['primaryDocument'][i]}")


def cmd_leer(ticker: str, max_chars: int) -> int:
    """Para EVENTO: el texto de cada filing citado en los motivos (desde el primer 'Item'). Para DATO: la portada del
    último periódico por clase + los filings posteriores a lo que vio la tesis (424B/S-1/S-3/8-K/10-Q/10-K/6-K)."""
    from backend.agentes.mantenimiento_fichas import filings_citados, tipo_de_motivo
    from backend.services.edgar import _fetch_text, _get_submissions, conteo_portada, get_cik
    tk = ticker.upper()
    f = _fichas().get(tk)
    if f is None:
        print(f"{tk}: no hay ficha")
        return 1
    motivos = list(f.motivos_revision or [])
    print(f"{tk} · estado {f.estado} · deep {f.fecha_deep} · conocido_hasta {f.conocido_hasta} · acciones "
          f"{f.acciones:,.0f} · deuda_neta {f.deuda_neta:,.0f}")
    for m in motivos:
        print(f"  motivo [{tipo_de_motivo(m)}]: {m}")
    if "." in tk or tk[:1].isdigit():
        print("extranjera (sin filings SEC): verificá en el regulador/IR de la empresa con WebFetch.")
        return 0
    cik = get_cik(tk)
    sub = _get_submissions(cik) if cik else None
    rec = (sub or {}).get("filings", {}).get("recent", {})
    if not rec:
        print("sin submissions de EDGAR (¿sin CIK?)")
        return 0
    for ref in filings_citados(motivos):
        for i, form in enumerate(rec.get("form", [])):
            if form == ref["form"] and rec["filingDate"][i] == ref["fecha"]:
                url = _url_filing(rec, i, cik)
                txt = _limpiar(_fetch_text(url) or "")
                m = re.search(r"(?i)\bitem\s+\d+\.\d{2}\b", txt)     # 8-K/6-K: arranca en el primer Item
                k = m.start() if m else 0
                print(f"\n=== {form} {rec.get('items', [''] * 9999)[i]} del {ref['fecha']} · {url}")
                print(txt[k:k + max_chars] if txt else "(no pude leer el documento)")
    if any(tipo_de_motivo(m) == "DATO" for m in motivos) or f.datos_conflicted:
        try:
            p = conteo_portada(tk)
        except Exception as e:  # noqa: BLE001 — sin portada se listan igual los filings
            print(f"portada: error {e}")
            p = None
        if p:
            print(f"\n=== PORTADA {p.get('form')} del {p.get('fecha_filing')} (accn {p.get('accn')}): total "
                  f"{p.get('total'):,.0f}")
            for c in p.get("clases") or []:
                print(f"    {c}")
            print("    ⚠ si una fila es la COMBINADA de varias clases (p.ej. 'ClassAAndClassB'), el total la cuenta dos veces")
        desde = str(f.conocido_hasta or f.fecha_deep or "")[:10]
        print(f"\n=== filings desde {desde or '?'} (para conteo/deuda posteriores a la tesis):")
        for i, form in enumerate(rec.get("form", [])):
            if rec["filingDate"][i] < desde:
                break
            if form.startswith(("424B", "S-1", "S-3", "8-K", "10-Q", "10-K", "6-K", "20-F", "40-F", "SC 13")):
                print(f"    {rec['filingDate'][i]} {form:8} {rec.get('items', [''] * 9999)[i]:12} {_url_filing(rec, i, cik)}")
    return 0


def cmd_liberar(a) -> int:
    from backend.agentes.mantenimiento_fichas import liberar
    try:
        r = liberar(a.ticker, codigos=a.codigo, nota=a.nota, fuente=a.fuente, actor=a.actor,
                    acciones=a.acciones, deuda_neta=a.deuda_neta)
    except ValueError as e:
        print(f"NO liberada: {e}")
        return 2
    print(json.dumps(r, ensure_ascii=False, default=str))
    return 0


def cmd_dejar(a) -> int:
    from backend.agentes.mantenimiento_fichas import dejar
    try:
        r = dejar(a.ticker, decision=a.decision, nota=a.nota, actor=a.actor)
    except ValueError as e:
        print(f"NO registrada: {e}")
        return 2
    print(json.dumps(r, ensure_ascii=False, default=str))
    return 0


def cmd_nota(a) -> int:
    from backend.agentes.mantenimiento_fichas import anotar
    try:
        r = anotar(a.ticker, nota=a.nota, fuente=a.fuente, actor=a.actor)
    except ValueError as e:
        print(f"NO registrada: {e}")
        return 2
    print(json.dumps(r, ensure_ascii=False, default=str))
    return 0


def cmd_log(dias: int) -> int:
    from backend.agentes.mantenimiento_fichas import recientes
    for e in recientes(dias=dias):
        if e.get("tipo") == "libera":
            an, de = e.get("antes") or {}, e.get("despues") or {}
            print(f"{e['ts'][:16]} LIBERA {e['ticker']} ({','.join(e.get('codigos', []))}, {e.get('actor')}): "
                  f"{an.get('zona')}→{de.get('zona')} · {e.get('nota', '')[:160]}")
        elif e.get("tipo") == "nota":
            print(f"{e['ts'][:16]} NOTA   {e['ticker']} ({e.get('actor')}): {e.get('nota', '')[:160]}")
        else:
            print(f"{e['ts'][:16]} DEJA   {e['ticker']} ({e.get('decision')}, {e.get('actor')}): {e.get('nota', '')[:160]}")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="ops.mantenimiento_fichas")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("listar")
    p = sub.add_parser("leer")
    p.add_argument("ticker")
    p.add_argument("--max-chars", type=int, default=6000)
    p = sub.add_parser("liberar")
    p.add_argument("ticker")
    p.add_argument("--codigo", action="append", required=True)
    p.add_argument("--nota", required=True)
    p.add_argument("--fuente", required=True)
    p.add_argument("--acciones", type=float)
    p.add_argument("--deuda-neta", type=float, dest="deuda_neta")
    p.add_argument("--actor", default="consola")
    p = sub.add_parser("dejar")
    p.add_argument("ticker")
    p.add_argument("--decision", required=True)
    p.add_argument("--nota", required=True)
    p.add_argument("--actor", default="consola")
    p = sub.add_parser("nota")
    p.add_argument("ticker")
    p.add_argument("--nota", required=True)
    p.add_argument("--fuente", required=True)
    p.add_argument("--actor", default="consola")
    p = sub.add_parser("log")
    p.add_argument("--dias", type=int, default=7)
    a = ap.parse_args(argv)
    if a.cmd == "listar":
        return cmd_listar()
    if a.cmd == "leer":
        return cmd_leer(a.ticker, a.max_chars)
    if a.cmd == "liberar":
        return cmd_liberar(a)
    if a.cmd == "dejar":
        return cmd_dejar(a)
    if a.cmd == "nota":
        return cmd_nota(a)
    return cmd_log(a.dias)


if __name__ == "__main__":
    sys.exit(main())
