"""Inbox de discovery (doc 90) — entrada MANUAL de lo que publican las cuentas del roster (X/Substack/Reddit).

Una mención es un LEAD, no evidencia: un ticker nuevo se encola a la ResearchQueue (el comité lo investiga solo).

  .venv/bin/python -m ops.inbox roster                                  # muestra las cuentas seguidas
  .venv/bin/python -m ops.inbox rss                                     # ingiere los Substack con RSS (automático, $0)
  .venv/bin/python -m ops.inbox add --fuente Moody [--url U] "texto…"   # procesa un post a mano: extrae tickers y rutea
  .venv/bin/python -m ops.inbox posts                                   # digest: posts nuevos ingeridos (para leer)
  .venv/bin/python -m ops.inbox leads                                   # leads pendientes (nuevos, por nº de cuentas)
"""
from __future__ import annotations

import argparse

from backend.agentes.inbox_discovery import leads_pendientes, posts_recientes, procesar_post
from backend.agentes.ingesta_rss import cargar_roster as _roster


def _universo() -> set[str]:
    from backend.agentes.universo import tickers_universo
    from backend.database import session_scope
    with session_scope() as s:
        return {t.upper() for t in tickers_universo(s)}


def main() -> int:
    ap = argparse.ArgumentParser(description="Inbox de discovery (doc 90)")
    sub = ap.add_subparsers(dest="cmd")
    sub.add_parser("roster")
    sub.add_parser("rss")
    sub.add_parser("leads")
    sub.add_parser("posts")
    a = sub.add_parser("add")
    a.add_argument("--fuente", required=True, help="nombre de la cuenta (debe estar en el roster)")
    a.add_argument("--url", default=None)
    a.add_argument("--fecha", default=None, help="YYYY-MM-DD (default hoy)")
    a.add_argument("texto", help="el texto del post (entre comillas)")
    args = ap.parse_args()

    if args.cmd == "roster":
        for c in _roster():
            print(f"  {c.get('nombre'):22} {c.get('plataforma','?'):9} {c.get('categoria','?'):13} "
                  f"prio={c.get('prioridad','?'):6} {c.get('handle') or c.get('rss') or ''}")
        return 0

    if args.cmd == "rss":
        from backend.agentes.ingesta_rss import ingerir_roster
        from backend.agentes.research_queue import ResearchQueue
        cola = ResearchQueue()
        resumen = ingerir_roster(universo=_universo(), encolar_fn=cola.encolar)
        if not resumen:
            print("(ninguna cuenta del roster tiene RSS)")
            return 0
        for fuente, n in sorted(resumen.items(), key=lambda kv: kv[1], reverse=True):
            estado = "feed caído" if n < 0 else f"{n} post(s) nuevo(s)"
            print(f"  {fuente:24} {estado}")
        print("\nLeads nuevos → ver con: ops.inbox leads")
        return 0

    if args.cmd == "posts":
        posts = posts_recientes()[:30]
        if not posts:
            print("(sin posts ingeridos todavía — corré 'ops.inbox rss')")
            return 0
        print(f"{'fecha':11}  {'fuente':24} título  (tickers)")
        for p in posts:
            marca = f"  ({p.get('n_tickers')} tk)" if p.get("n_tickers") else ""
            print(f"{p.get('fecha',''):11}  {p.get('fuente',''):24} {(p.get('titulo') or '')[:60]}{marca}")
        return 0

    if args.cmd == "leads":
        filas = leads_pendientes()
        if not filas:
            print("(sin leads pendientes)")
            return 0
        print(f"{'ticker':8} {'nº cuentas':>10} {'menciones':>9}  última       fuentes")
        for f in filas:
            print(f"{f['ticker']:8} {f['n_fuentes']:>10} {f['menciones']:>9}  {f['ultima']:11}  {', '.join(f['fuentes'])}")
        return 0

    if args.cmd == "add":
        nombres = {c.get("nombre") for c in _roster()}
        if args.fuente not in nombres:
            print(f"⚠️  '{args.fuente}' no está en el roster ({', '.join(sorted(n for n in nombres if n))}). "
                  f"Agregalo a config/roster_discovery.yaml o revisá el nombre.")
            return 1
        from backend.agentes.research_queue import ResearchQueue
        cola = ResearchQueue()
        res = procesar_post(texto=args.texto, fuente=args.fuente, universo=_universo(), fecha=args.fecha,
                            url=args.url, encolar_fn=cola.encolar)
        print(f"fuente: {res.fuente}")
        print(f"  LEADS (nuevos → encolados a research P2): {res.leads or '—'}")
        print(f"  conocidos (ya en el universo, anotados):  {res.conocidos or '—'}")
        if not res.leads and not res.conocidos:
            print("  (no se detectaron tickers — usá cashtags $XYZ para nombres nuevos)")
        return 0

    ap.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
