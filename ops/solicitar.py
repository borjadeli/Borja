"""Input del operador (doc 85 F2/§5) — pasar tickers a la cola de investigación.

    .venv/bin/python -m ops.solicitar research OKLO   # deep en el próximo cupo (P1, carril operador)
    .venv/bin/python -m ops.solicitar watch RXRX      # a observación (P2)
    .venv/bin/python -m ops.solicitar review MP        # reconsiderar una tesis existente (P1)
    .venv/bin/python -m ops.solicitar watch X --forzar # encolar aunque esté fuera de la banda de market cap del IPS

El ticker del operador SALTA la selección del discovery, NO sus filtros: va por el MISMO comité + verificador
ciego cuando se drena la cola, y para COMPRARLO tiene que pasar liquidez + IPS (el gate). Fuera del mapa se
analiza igual. $0 (solo encola; el deep lo corre el drenaje de la cola).
Operador 2026-12-23: "si no se puede comprar ni la analicemos" → un ticker FUERA de la banda de market cap del IPS
NO se encola (salvo posiciones o `--forzar`); el goteo aplica la misma regla a todo lo que ya está en la cola.
"""
from __future__ import annotations

import sys

from backend.agentes.research_queue import ResearchQueue

_COMANDOS = {
    "research": ("P1", "deep en el próximo cupo"),
    "watch": ("P2", "observación + scoring"),
    "review": ("P1", "reconsiderar tesis existente"),
}


def main() -> int:
    args = sys.argv[1:]
    forzar = "--forzar" in args
    args = [a for a in args if a != "--forzar"]
    if len(args) < 2 or args[0].lower() not in _COMANDOS:
        print("uso: ops.solicitar {research|watch|review} TICKER [motivo...] [--forzar]")
        return 1
    cmd = args[0].lower()
    ticker = args[1].upper()
    motivo = " ".join(args[2:]) if len(args) > 2 else ""
    prioridad, desc = _COMANDOS[cmd]
    if not forzar:
        from backend.agentes.goteo import no_comprable_fn
        from ops.poller import _posiciones
        fuera = no_comprable_fn(posiciones=_posiciones())(ticker)
        if fuera:
            print(f"NO encolado {ticker}: {fuera}. (Si igual lo querés analizar: --forzar)")
            return 2
    q = ResearchQueue()
    req = q.encolar(ticker, origen="OPERADOR", prioridad=prioridad, motivo=motivo or desc)
    # ① (auditoría): el alta del operador también entra al universo (nx_empresa) — antes iba solo a la cola→ficha.
    try:
        from backend.agentes.universo import asegurar_candidata
        from backend.database import session_scope
        with session_scope() as s:
            if asegurar_candidata(s, ticker, fuente="operador"):
                print(f"  (creada Candidata {ticker} en el universo)")
    except Exception as e:  # noqa: BLE001 — no debe tumbar el encolado
        print(f"  aviso: no pude crear la Candidata en el universo: {e}")
    print(f"{cmd.upper()} {ticker} → cola (id {req.id}, {prioridad}, origen {req.origen}). "
          f"Se analiza en el próximo drenaje; para COMPRARLO tiene que pasar liquidez + IPS.")
    print(f"pendientes: {[(r.ticker, r.prioridad) for r in q.pendientes()]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
