"""Goteo de la Research Queue — los deeps de BORJA corren en el plan flat (operador 2026-12-21). Ver
backend/agentes/goteo.py. Lo usa la corrida programada `ops/prompts_programados/goteo_cola.md` (y el operador a mano).

    .venv/bin/python -m ops.goteo_cola estado                  # pendientes + progreso de cada carpeta
    .venv/bin/python -m ops.goteo_cola preparar [--max 3]      # cierra cubiertos, elige los próximos y arma carpetas
    .venv/bin/python -m ops.goteo_cola agendar                 # agenda la corrida de goteo ya (si hay pendientes)
    .venv/bin/python -m ops.goteo_cola despertar TK1 [TK2 ...] # tras ingerir: despierta al PM si corresponde

`preparar` imprime JSON [{ticker, req_id, dir, extranjera, progreso}] — la SELECCIÓN es determinista (prioridad +
antigüedad de la cola); el agente no elige qué nombres investigar. La ingesta real (`ops.ingestar_dossier`) cierra
el pedido en la cola. `despertar` usa el criterio del ciclo diario (deep → COMPRA) + tenencias, y corre el DESPERTAR
estándar (`ops.correr_semana_v2 --solo-pm`, ~$1 de API: el PM sigue corriendo por la API de BORJA).
"""
from __future__ import annotations

import argparse
import json
import sys


def _fichas() -> dict:
    from backend.agentes.ficha_store import StoreFichas
    return {tk.upper(): f for tk, f in StoreFichas().todos().items()}


def cmd_preparar(max_n: int) -> int:
    from backend.agentes.goteo import no_comprable_fn, preparar, seleccionar
    from backend.agentes.research_queue import ResearchQueue
    from ops.poller import _posiciones
    q = ResearchQueue()
    # no se gasta un deep en lo que el IPS no deja comprar (operador 2026-12-23); las posiciones quedan exentas
    elegidos = seleccionar(q, _fichas(), max_n=max_n, no_comprable=no_comprable_fn(posiciones=_posiciones()))
    out = []
    for req in elegidos:
        try:
            out.append(preparar(req))
        except Exception as e:  # noqa: BLE001 — un ticker sin datos no frena a los demás
            out.append({"ticker": req.ticker, "req_id": req.id, "error": str(e)[:200]})
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0


def cmd_estado() -> int:
    from backend.agentes.goteo import carpeta_de
    from backend.agentes.research_queue import ResearchQueue
    pend = ResearchQueue().pendientes()
    print(f"{len(pend)} pedido(s) PENDIENTE (orden de goteo):")
    for r in pend:
        d = carpeta_de(r)
        pasos = [n for n in ("input_t1.md", "memo.md", "citas.json", "dossier.json", "_comparar.txt")
                 if (d / n).exists()]
        print(f"  {r.prioridad} {r.ticker:9} {r.creado[:10]} {','.join(r.origen):22} "
              f"{'carpeta: ' + '/'.join(pasos) if pasos else 'sin empezar'}")
    return 0


def cmd_agendar() -> int:
    from backend.agentes.goteo import agendar_goteo
    gid = agendar_goteo()
    print(f"agendado: {gid}" if gid else "nada que agendar (cola vacía o ya hay una corrida de goteo activa hoy)")
    return 0


def cmd_despertar(tickers: list[str]) -> int:
    from backend.agentes.goteo import razones_despertar_goteo
    try:
        from ops.poller import _posiciones
        tenencias = {t.upper() for t in _posiciones()}
    except Exception:  # noqa: BLE001
        tenencias = set()
    razones = razones_despertar_goteo(tickers, _fichas(), tenencias)
    if not razones:
        print("sin motivo para despertar al PM (ningún deep en COMPRA ni de una tenencia) — válido: no hacer nada.")
        return 0
    print("despierto al PM: " + "; ".join(razones))
    from backend.agentes.disparar_comite import disparar_comite
    r = disparar_comite(solo_pm=True)
    print(f"PM (solo-pm): ok={r.get('ok')} rc={r.get('returncode')}\n{r.get('resumen', '')}")
    return 0 if r.get("ok") else 1


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("preparar")
    p.add_argument("--max", type=int, default=None)
    sub.add_parser("estado")
    sub.add_parser("agendar")
    d = sub.add_parser("despertar")
    d.add_argument("tickers", nargs="*")
    a = ap.parse_args(argv)
    if a.cmd == "preparar":
        from backend.agentes.goteo import MAX_POR_CORRIDA
        return cmd_preparar(a.max if a.max is not None else MAX_POR_CORRIDA)
    if a.cmd == "estado":
        return cmd_estado()
    if a.cmd == "agendar":
        return cmd_agendar()
    return cmd_despertar(a.tickers)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
