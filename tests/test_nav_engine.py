"""Tests del motor único de NAV (Bloque 1 A.1/A.3). Puros: SQLite in-memory, sin red."""
from __future__ import annotations

from datetime import date

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from backend.ledger import core
from backend.ledger.models import crear_tablas
from backend.agentes import snapshot_nav as sn
from backend.eval import nav_engine as ne


@pytest.fixture
def session() -> Session:
    engine = create_engine("sqlite:///:memory:", future=True)
    crear_tablas(engine)
    s = Session(engine, future=True)
    core.depositar(s, 100_000.0, date(2026, 1, 1))
    return s


def test_curva_y_retorno_total(session):
    core.registrar_fill(session, ticker="AAA", lado="buy", shares=10, precio=100.0, fecha_fill=date(2026, 1, 2))
    sn.tomar_snapshot_fiel(session, {"AAA": 100.0}, date(2026, 1, 2))   # equity 100000
    sn.tomar_snapshot_fiel(session, {"AAA": 120.0}, date(2026, 1, 3))   # equity 100200
    curva = ne.curva_fiel(session)
    assert [p.equity for p in curva] == pytest.approx([100_000, 100_200])
    m = ne.metricas(curva)
    assert m.retorno_total == pytest.approx(0.002)          # 100200/100000 − 1
    assert m.retorno_invertido == pytest.approx(0.2)        # 0.002 / exposición previa (0.01)
    assert m.exposicion_media > 0


def test_twr_ajusta_por_flujo_externo(session):
    core.registrar_fill(session, ticker="AAA", lado="buy", shares=10, precio=100.0, fecha_fill=date(2026, 1, 2))
    sn.tomar_snapshot_fiel(session, {"AAA": 100.0}, date(2026, 1, 2))   # equity 100000
    core.depositar(session, 50_000.0, date(2026, 1, 3), tipo="deposito")  # aporte externo ese día
    sn.tomar_snapshot_fiel(session, {"AAA": 120.0}, date(2026, 1, 3))   # equity 100200 + 50000 = 150200
    m = ne.metricas(ne.curva_fiel(session))
    assert m.retorno_total == pytest.approx(0.002)          # el depósito NO cuenta como retorno (no 0.502)


def test_un_solo_punto_sin_retorno(session):
    sn.tomar_snapshot_fiel(session, {}, date(2026, 1, 2))
    m = ne.metricas(ne.curva_fiel(session))
    assert m.retorno_total is None and m.n_puntos == 1


def test_drawdown(session):
    core.registrar_fill(session, ticker="AAA", lado="buy", shares=100, precio=100.0, fecha_fill=date(2026, 1, 2))
    sn.tomar_snapshot_fiel(session, {"AAA": 100.0}, date(2026, 1, 2))   # equity 100000
    sn.tomar_snapshot_fiel(session, {"AAA": 50.0}, date(2026, 1, 3))    # equity 95000 (cae)
    sn.tomar_snapshot_fiel(session, {"AAA": 60.0}, date(2026, 1, 4))    # equity 96000 (recupera algo)
    m = ne.metricas(ne.curva_fiel(session))
    assert m.drawdown_max == pytest.approx(95_000 / 100_000 - 1)        # −5% peor punto
