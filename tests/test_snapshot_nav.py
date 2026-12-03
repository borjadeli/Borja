"""Tests del snapshot del NAV fiel v2 (Bloque 1). Puros: SQLite in-memory, sin red."""
from __future__ import annotations

from datetime import date

import pytest
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session

from backend.ledger import core
from backend.ledger.models import NxSnapshot, crear_tablas
from backend.agentes import snapshot_nav as sn


@pytest.fixture
def session() -> Session:
    engine = create_engine("sqlite:///:memory:", future=True)
    crear_tablas(engine)
    s = Session(engine, future=True)
    core.depositar(s, 100_000.0, date(2026, 1, 1))
    return s


def test_snapshot_con_posicion_marca_a_mercado(session):
    core.registrar_fill(session, ticker="AAA", lado="buy", shares=10, precio=100.0, fecha_fill=date(2026, 1, 2))
    snap = sn.tomar_snapshot_fiel(session, {"AAA": 120.0}, date(2026, 1, 2))
    assert snap is not None
    assert snap.equity == pytest.approx(99_000 + 10 * 120)     # caja 99k + 1200
    assert snap.pnl_modelado == pytest.approx(snap.equity - 100_000)
    assert snap.n_posiciones == 1


def test_snapshot_todo_caja(session):
    snap = sn.tomar_snapshot_fiel(session, {}, date(2026, 1, 2))
    assert snap is not None
    assert snap.equity == pytest.approx(100_000)
    assert snap.pnl_modelado == pytest.approx(0.0)


def test_idempotente_por_dia(session):
    assert sn.tomar_snapshot_fiel(session, {}, date(2026, 1, 2)) is not None
    assert sn.tomar_snapshot_fiel(session, {}, date(2026, 1, 2)) is None   # mismo día → no duplica
    assert len(list(session.execute(select(NxSnapshot)).scalars())) == 1


def test_guard_anti_blip_sin_precio(session):
    core.registrar_fill(session, ticker="AAA", lado="buy", shares=10, precio=100.0, fecha_fill=date(2026, 1, 2))
    snap = sn.tomar_snapshot_fiel(session, {}, date(2026, 1, 2))   # falta precio de AAA tenida
    assert snap is None
    assert list(session.execute(select(NxSnapshot)).scalars()) == []


def test_capital_externo_suma_depositos(session):
    assert sn.capital_externo(session) == pytest.approx(100_000)
