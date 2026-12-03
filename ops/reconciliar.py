"""Reconciliación de medición v2 sobre los datos reales (read-only).

    .venv/bin/python -m ops.reconciliar

Cruza ledger fiel (paper_v2.db) ↔ reconstrucción independiente ↔ ledger de decisiones.
No escribe nada. Evidencia para el Bloque 1 (auditorías IA-1/IA-2).
"""
from __future__ import annotations

from pathlib import Path

from backend.agentes.datos_reales import abrir_paper
from backend.eval import reconciliacion_v2 as rec

_DECISIONES = Path(__file__).resolve().parent.parent / "data" / "ledger_decisiones_v2.jsonl"


def main() -> None:
    session = abrir_paper()
    try:
        r = rec.reporte(session, decisiones_path=_DECISIONES)
    finally:
        session.close()

    cf = r["contraste_fiel"]
    print("=" * 72)
    print("RECONCILIACIÓN DE MEDICIÓN v2 (read-only)")
    print("=" * 72)
    print("\n[1] LEDGER FIEL — reconstrucción independiente vs core.proyectar")
    print(f"  equity (proyectar)        : {cf.equity_proyectar:,.2f}")
    print(f"  caja (proyectar)          : {cf.caja_proyectar:,.2f}")
    print(f"  caja (independiente)      : {cf.caja_independiente:,.2f}")
    print(f"  Δ caja (ind − proyectar)  : {cf.delta_caja:,.6f}   {'✓ OK' if abs(cf.delta_caja) < 1e-3 else '✗ DIVERGE'}")
    print(f"  último NxSnapshot         : equity {cf.equity_ultimo_snapshot} @ {cf.fecha_ultimo_snapshot}")
    print(f"  invariantes core.reconciliar: {'✓ OK' if cf.invariantes_ok else '✗ ' + '; '.join(cf.violaciones)}")

    print("\n[2] DECISIONES vs FILLS")
    print(f"  decisiones totales        : {r['n_decisiones']}")
    print(f"  decisiones ejecutada=True : {r['n_decisiones_ejecutadas']}")
    print(f"  fills reales              : {r['n_fills']}")
    des = r["desajustes_decision_fill"]
    print(f"  ejecutada SIN fill (heurístico fecha±1d): {len(des)}")
    for d in des:
        print(f"    - {d.ts}  {d.ticker:6} {d.accion:10} (esperaba {d.lado_esperado})  → {d.motivo}")

    print("\n[3] INVARIANTES I2/I3 (decision_id)")
    sin_did = r["fills_sin_decision_id"]
    print(f"  fills sin decision_id     : {len(sin_did)}/{r['n_fills']}  "
          f"{'(históricos pre-Bloque-1, esperado)' if sin_did else ''}")
    viol = r["violaciones_i2_i3"]
    print(f"  violaciones I2/I3         : {len(viol)}")
    for v in viol:
        print(f"    - {v.invariante}  {v.detalle}")
    print("=" * 72)


if __name__ == "__main__":
    main()
