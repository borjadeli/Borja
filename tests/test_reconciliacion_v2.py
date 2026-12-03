"""Tests de la reconciliación de medición v2 (Bloque 1). Puros: SQLite in-memory, sin red."""
from __future__ import annotations

from datetime import date

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from backend.ledger import core
from backend.ledger.models import crear_tablas
from backend.eval import reconciliacion_v2 as rec


@pytest.fixture
def session() -> Session:
    engine = create_engine("sqlite:///:memory:", future=True)
    crear_tablas(engine)
    s = Session(engine, future=True)
    core.depositar(s, 100_000.0, date(2026, 1, 1))
    return s


def test_independiente_coincide_con_proyectar(session):
    core.registrar_fill(session, ticker="AAA", lado="buy", shares=10, precio=100.0, fecha_fill=date(2026, 1, 2))
    core.registrar_fill(session, ticker="AAA", lado="sell", shares=4, precio=120.0, fecha_fill=date(2026, 1, 3))
    ind = rec.reconstruir_independiente(session)
    est = core.proyectar(session, {})
    assert ind.caja == pytest.approx(est["caja"])          # misma caja por dos implementaciones
    assert ind.shares.get("AAA") == pytest.approx(est["posiciones"]["AAA"].shares)  # 6 netas


def test_independiente_aplica_split(session):
    core.registrar_fill(session, ticker="BBB", lado="buy", shares=10, precio=100.0, fecha_fill=date(2026, 1, 2))
    core.aplicar_corporate_action(session, ticker="BBB", tipo="split", fecha=date(2026, 1, 5), ratio=2.0)
    ind = rec.reconstruir_independiente(session)
    assert ind.shares["BBB"] == pytest.approx(20.0)         # 10 × 2


def test_contraste_fiel_ok(session):
    core.registrar_fill(session, ticker="AAA", lado="buy", shares=5, precio=200.0, fecha_fill=date(2026, 1, 2))
    cf = rec.contraste_fiel(session, {})
    assert cf.invariantes_ok
    assert cf.delta_caja == pytest.approx(0.0)


def test_decision_ejecutada_sin_fill_se_marca(session):
    core.registrar_fill(session, ticker="AAA", lado="buy", shares=5, precio=200.0, fecha_fill=date(2026, 1, 2))
    fills = _fills(session)
    decisiones = [
        {"ts": "2026-01-02T10:00:00Z", "ticker": "AAA", "accion": "comprar", "ejecutada": True},   # tiene fill
        {"ts": "2026-01-02T10:00:00Z", "ticker": "ZZZ", "accion": "comprar", "ejecutada": True},   # NO tiene fill
        {"ts": "2026-01-02T10:00:00Z", "ticker": "YYY", "accion": "comprar", "ejecutada": False},  # no ejecutada → ignora
    ]
    des = rec.decisiones_sin_fill(decisiones, fills)
    assert [d.ticker for d in des] == ["ZZZ"]


def _fills(session):
    from sqlalchemy import select
    from backend.ledger.models import NxFill
    return list(session.execute(select(NxFill)).scalars())


def test_i2_ejecutada_sin_fill_con_su_decision_id(session):
    # fill con decision_id "D1"; decisión "D2" ejecutada sin fill propio → I2 viola para D2
    core.registrar_fill(session, ticker="AAA", lado="buy", shares=5, precio=10.0,
                        fecha_fill=date(2026, 1, 2), decision_id="D1")
    decisiones = [
        {"ts": "2026-01-02T10:00:00Z", "ticker": "AAA", "accion": "comprar", "ejecutada": True, "decision_id": "D1"},
        {"ts": "2026-01-02T10:00:00Z", "ticker": "BBB", "accion": "comprar", "ejecutada": True, "decision_id": "D2"},
    ]
    viol = rec.violaciones_i2_i3(decisiones, _fills(session))
    assert [v.invariante for v in viol] == ["I2"]
    assert "BBB" in viol[0].detalle


def test_i3_lado_no_coincide_con_la_accion(session):
    # decisión "comprar" (D1) pero el fill es sell → I3 viola
    core.registrar_fill(session, ticker="AAA", lado="buy", shares=5, precio=10.0,
                        fecha_fill=date(2026, 1, 2), decision_id="D0")
    core.registrar_fill(session, ticker="AAA", lado="sell", shares=5, precio=12.0,
                        fecha_fill=date(2026, 1, 3), decision_id="D1")
    decisiones = [
        {"ts": "2026-01-02T10:00:00Z", "ticker": "AAA", "accion": "comprar", "ejecutada": True, "decision_id": "D0"},
        {"ts": "2026-01-03T10:00:00Z", "ticker": "AAA", "accion": "comprar", "ejecutada": True, "decision_id": "D1"},
    ]
    viol = rec.violaciones_i2_i3(decisiones, _fills(session))
    invs = [v.invariante for v in viol]
    assert "I3" in invs                                  # el sell D1 contra una acción "comprar"
    assert any("no coincide" in v.detalle for v in viol)


def test_fills_historicos_sin_decision_id_no_violan_i3(session):
    core.registrar_fill(session, ticker="AAA", lado="buy", shares=5, precio=10.0, fecha_fill=date(2026, 1, 2))
    assert rec.violaciones_i2_i3([], _fills(session)) == []   # régimen histórico: no se enforcea
    assert len(rec.fills_sin_decision_id(_fills(session))) == 1
