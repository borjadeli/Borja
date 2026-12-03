"""Carteras de control DETERMINISTAS (spec IA-2 A.2.iii). Puros: SQLite in-memory, sin red."""
from __future__ import annotations

from datetime import date

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from backend.agentes.ips import IPS, ContextoTicker
from backend.eval import control_ledger as cl
from backend.eval import control_portfolios as cp
from backend.ledger.models import crear_tablas


@pytest.fixture
def session() -> Session:
    engine = create_engine("sqlite:///:memory:", future=True)
    crear_tablas(engine)
    return Session(engine, future=True)


@pytest.fixture
def ips() -> IPS:
    return IPS.cargar()


def _ctx(mcap):
    return ContextoTicker(market_cap=mcap)


def test_etf_de_cuello_usa_mapeo_de_ips(ips):
    assert cp.etf_de_cuello(ips, "nuclear") == "URA"
    assert cp.etf_de_cuello(ips, "defensa") == "ITA"
    assert cp.etf_de_cuello(ips, "cuello-inexistente") == "SPY"   # etf_default


def test_benchmark_spy_entra_sin_gate(session, ips):
    """SPY tiene mcap >> $60B: con gate lo rechazaría. El benchmark lo mantiene al 100% igual (sin gate)."""
    cl.depositar_control(session, "spy", 100_000.0, date(2026, 1, 1))
    res = cp.correr_benchmark(session, "spy", "SPY", precios={"SPY": 500.0},
                              contexto={"SPY": _ctx(500_000e9)}, fecha=date(2026, 1, 2))
    assert res["rechazos"] == [] and res["no_action"] is False
    assert any(t == "SPY" and lado == "buy" for t, lado, _ in res["fills"])
    pos = cl.proyectar_control(session, "spy", {"SPY": 500.0})["posiciones"]
    assert pos["SPY"].shares == pytest.approx(199, abs=1)   # ~100000/500.15


def test_ew_universo_filtra_por_mcap(session, ips):
    """ew_universo equal-weightea solo los admisibles (mcap en rango); descarta el gigante y el micro."""
    cl.depositar_control(session, "ew_universo", 100_000.0, date(2026, 1, 1))
    precios = {"AAA": 100.0, "BBB": 50.0, "BIG": 200.0, "TINY": 2.0}
    ctx = {"AAA": _ctx(1e9), "BBB": _ctx(2e9), "BIG": _ctx(2_000e9), "TINY": _ctx(10e6)}
    cp.correr_ew_universo(session, list(precios), precios=precios, contexto=ctx, ips=ips,
                          fecha=date(2026, 1, 2))
    pos = cl.proyectar_control(session, "ew_universo", precios)["posiciones"]
    assert set(pos) == {"AAA", "BBB"}            # BIG y TINY fuera de rango → excluidos
    # ~50% cada uno → valores parejos
    v_aaa = pos["AAA"].shares * precios["AAA"]
    v_bbb = pos["BBB"].shares * precios["BBB"]
    assert v_aaa == pytest.approx(v_bbb, rel=0.05)


def test_ew_pass_entra_y_sale(session, ips):
    """ew_pass: entra al PASS (ciclo 1) y sale al perderlo (ciclo 2, nombre ya no está en la lista)."""
    cl.depositar_control(session, "ew_pass", 100_000.0, date(2026, 1, 1))
    precios = {"AAA": 100.0, "BBB": 50.0}
    ctx = {"AAA": _ctx(1e9), "BBB": _ctx(1e9)}
    cp.correr_ew(session, "ew_pass", ["AAA", "BBB"], precios=precios, contexto=ctx, fecha=date(2026, 1, 2))
    assert set(cl.proyectar_control(session, "ew_pass", precios)["posiciones"]) == {"AAA", "BBB"}
    # ciclo 2: AAA pierde PASS (solo BBB en la lista) → se vende AAA
    cp.correr_ew(session, "ew_pass", ["BBB"], precios=precios, contexto=ctx, fecha=date(2026, 1, 9))
    assert set(cl.proyectar_control(session, "ew_pass", precios)["posiciones"]) == {"BBB"}


def test_ew_vacio_va_todo_a_caja(session, ips):
    cl.depositar_control(session, "ew_pass", 100_000.0, date(2026, 1, 1))
    cp.correr_ew(session, "ew_pass", ["AAA"], precios={"AAA": 100.0}, contexto={"AAA": _ctx(1e9)},
                 fecha=date(2026, 1, 2))
    cp.correr_ew(session, "ew_pass", [], precios={"AAA": 100.0}, contexto={"AAA": _ctx(1e9)},
                 fecha=date(2026, 1, 3))
    est = cl.proyectar_control(session, "ew_pass", {"AAA": 100.0})
    assert est["posiciones"] == {}
    assert est["caja"] > 90_000.0
