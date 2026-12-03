"""Snapshot diario del NAV FIEL del libro v2 (Bloque 1 — auditorías IA-1/IA-2, 2026-12-03).

Hallazgo de la reconciliación: el job de MtM diario (`job_paper_snapshot`) marca el libro v1
CONGELADO (`paper_pnl`), no el libro v2 (`paper_v2.db`, `nx_*`). Por eso `nx_snapshot` estaba
VACÍO y la única curva de performance era el índice sombra weight-based (que diverge ~2x del
ledger fiel). Esto crea la curva de NAV FIEL (fill-based) que pedía IA-1: "valuación de todas
las posiciones, incluso cuando no hay decisiones".

Puro/inyectable para test; idempotente por día; guard anti-blip (no pisa un NAV bueno con un
marcado flat por una falla de red). NO toca el camino de decisión ni al PM: solo MIDE.
"""
from __future__ import annotations

from datetime import date

from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.ledger import core
from backend.ledger.models import NxCashMovimiento, NxSnapshot
from backend.utils import get_logger

log = get_logger(__name__)


def capital_externo(session: Session) -> float:
    """Capital neto aportado desde afuera (depósitos − retiros) — base para el pnl_modelado.
    Los fills NO cuentan (mueven caja vía cash_delta, no vía NxCashMovimiento)."""
    movs = session.execute(select(NxCashMovimiento)).scalars()
    return sum(m.monto for m in movs if ("deposito" in m.tipo or "retiro" in m.tipo))


def _ya_hay_snapshot(session: Session, fecha: date) -> bool:
    return session.execute(
        select(NxSnapshot.id).where(NxSnapshot.fecha == fecha)).first() is not None


def tomar_snapshot_fiel(session: Session, precios: dict[str, float], fecha: date,
                        *, benchmark: float | None = None) -> NxSnapshot | None:
    """Toma el snapshot del NAV fiel para `fecha` (idempotente: si ya existe uno ese día, no
    duplica). Guard anti-blip: si falta el precio de alguna posición tenida, NO snapshotea
    (un NAV bueno no se pisa con un marcado incompleto). Devuelve el snapshot o None.
    NO commitea — el caller decide."""
    if _ya_hay_snapshot(session, fecha):
        return None
    est = core.proyectar(session, precios, hasta=fecha)
    faltan = set(est["posiciones"]) - {t.upper() for t in precios}
    if faltan:
        log.warning("snapshot_nav — faltan precios de %s; se omite el snapshot (no piso el NAV)", sorted(faltan))
        return None
    return core.snapshot(session, fecha=fecha, precios=precios, benchmark=benchmark,
                         capital_inicial=capital_externo(session))


def correr_snapshot_fiel(fecha: date | None = None, *, snapshot_fn=None) -> dict | None:
    """IO wrapper: abre el libro v2, cotiza las posiciones tenidas + SPY, snapshotea y commitea.
    Reusado por el job diario. Devuelve {equity, caja, pnl, n_posiciones} o None (vacío/omitido)."""
    from backend.agentes.datos_reales import abrir_paper, precios_de, recolectar_snapshots
    fecha = fecha or date.today()
    session = abrir_paper()
    try:
        tenidas = list(core.proyectar(session, {})["posiciones"].keys())
        snaps = recolectar_snapshots(tenidas + ["SPY"], snapshot_fn=snapshot_fn) if snapshot_fn \
            else recolectar_snapshots(tenidas + ["SPY"])
        precios = precios_de(snaps)
        # captura forward de la serie de precios ajustados (Bloque 1 A.1): el mismo job que marca el NAV guarda el
        # cierre del día → `nx_precio_ajustado` se puebla hacia adelante (no hay PIT; capturamos point-in-time).
        from backend.agentes.precios_ajustados import capturar_dia
        capturar_dia(session, fecha, precios, fuente="feed")
        bench = precios.pop("SPY", None)
        snap = tomar_snapshot_fiel(session, precios, fecha, benchmark=bench)
        if snap is None:
            session.commit()        # el snapshot se omitió (guard), pero los precios capturados SÍ se guardan
            return None
        session.commit()
        log.info("snapshot_nav — equity=$%.0f pnl=%s n_pos=%d",
                 snap.equity, (f"{snap.pnl_modelado:+.2f}" if snap.pnl_modelado is not None else "n/a"),
                 snap.n_posiciones)
        return {"equity": snap.equity, "caja": snap.caja, "pnl_modelado": snap.pnl_modelado,
                "n_posiciones": snap.n_posiciones}
    finally:
        session.close()
