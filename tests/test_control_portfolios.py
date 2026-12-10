"""Tests del motor de carteras de CONTROL (spec IA-2 A.2). Puros: SQLite in-memory, sin red.

Cubre: persistencia entre ciclos, aislamiento del ledger fiel del PM, slippage 10/30bps de A.1, y el camino
de RECHAZO por nombre (mcap > $60B / fuera de universo → rechazo registrado con motivo) que prepara T3.
"""
from __future__ import annotations

from datetime import date

import pytest
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session

from backend.agentes.ips import IPS, ContextoTicker
from backend.ledger import core
from backend.ledger.models import NxControlRechazo, NxFill, crear_tablas
from backend.eval import control_ledger as cl


@pytest.fixture
def session() -> Session:
    engine = create_engine("sqlite:///:memory:", future=True)
    crear_tablas(engine)
    return Session(engine, future=True)


@pytest.fixture
def ips() -> IPS:
    return IPS.cargar()   # config/ips.yaml real (peso_max 20%, mcap $150M-$60B)


def _ctx(mcap: float, adv: float | None = None) -> ContextoTicker:
    return ContextoTicker(market_cap=mcap, adv_usd=adv)


# --------------------------------- contabilidad / slippage ---------------------------------

def test_costo_ejecucion_slippage_10_vs_30():
    # orden < 1% ADV → 10bps, el precio de compra sube 0.10%
    slip, pef, com = cl.costo_ejecucion("buy", 10, 100.0, adv_usd=1_000_000.0)   # notional 1000 < 10000
    assert slip == 10.0
    assert pef == pytest.approx(100.10)
    assert com == pytest.approx(1.0)        # max($1, 0.005*10=0.05)
    # orden >= 1% ADV → 30bps
    slip, pef, _ = cl.costo_ejecucion("buy", 10, 100.0, adv_usd=50_000.0)        # 1000 >= 500
    assert slip == 30.0 and pef == pytest.approx(100.30)
    # ADV desconocido → conservador 30bps; venta baja el precio
    slip, pef, _ = cl.costo_ejecucion("sell", 10, 100.0, adv_usd=None)
    assert slip == 30.0 and pef == pytest.approx(99.70)


def test_proyectar_control_aislado_del_ledger_fiel(session):
    # un fill de control NO aparece en el ledger fiel del PM (aislamiento duro)
    cl.depositar_control(session, "opus_solo", 100_000.0, date(2026, 1, 1))
    cl.registrar_fill_control(session, "opus_solo", ticker="AAA", lado="buy", shares=100,
                              precio=50.0, comision=1.0, fecha_fill=date(2026, 1, 2))
    est = cl.proyectar_control(session, "opus_solo", {"AAA": 60.0})
    assert est["posiciones"]["AAA"].shares == 100
    assert est["equity"] == pytest.approx(100_000.0 - 5001.0 + 6000.0)   # caja + valor
    # el ledger fiel del PM sigue vacío
    assert list(session.execute(select(NxFill)).scalars()) == []
    assert core.proyectar(session)["equity"] == 0.0


def test_carteras_independientes(session):
    cl.depositar_control(session, "ew_pass", 10_000.0, date(2026, 1, 1))
    cl.depositar_control(session, "spy", 10_000.0, date(2026, 1, 1))
    cl.registrar_fill_control(session, "ew_pass", ticker="AAA", lado="buy", shares=10,
                              precio=100.0, fecha_fill=date(2026, 1, 2))
    assert "AAA" in cl.proyectar_control(session, "ew_pass")["posiciones"]
    assert cl.proyectar_control(session, "spy")["posiciones"] == {}
    assert cl.proyectar_control(session, "spy")["caja"] == pytest.approx(10_000.0)


# --------------------------------- gate IPS: rechazo + NO_ACTION ---------------------------------

def test_rechazo_gigante_sobre_cap_tipo_goog(session, ips):
    """T3 (prep): una cartera elige GOOG (mcap $2T) al 15% → rechazo registrado; el resto se ejecuta.
    OJO con el IPS vivo: `gigantes_comprables: true` → un gigante NO se rechaza por rango de mcap, sino por
    exceder su cap propio (peso_max_gigante 10%). Igual prueba el camino de rechazo-con-motivo."""
    cl.depositar_control(session, "opus_solo", 100_000.0, date(2026, 1, 1))
    res = cl.aplicar_objetivo(
        session, "opus_solo",
        pesos_objetivo={"GOOG": 0.15, "SMALL": 0.10},
        precios={"GOOG": 150.0, "SMALL": 20.0},
        contexto={"GOOG": _ctx(2_000e9), "SMALL": _ctx(1e9)},
        ips=ips, fecha=date(2026, 1, 2))
    reglas = {t: r for t, r, _ in res["rechazos"]}
    assert reglas.get("GOOG") == "peso_max_nombre"      # 15% > cap de gigante 10%
    assert "GOOG" not in [t for t, _, _ in res["fills"]]
    assert any(t == "SMALL" and lado == "buy" for t, lado, _ in res["fills"])
    rech = list(session.execute(select(NxControlRechazo)).scalars())
    assert [(r.cartera, r.ticker, r.regla) for r in rech] == [("opus_solo", "GOOG", "peso_max_nombre")]
    pos = cl.proyectar_control(session, "opus_solo", {"SMALL": 20.0})["posiciones"]
    assert "GOOG" not in pos and "SMALL" in pos


def test_rechazo_fuera_de_rango_mcap(session, ips):
    """Nombre sub-$150M (debajo del piso de market cap) → market_cap_rango, el camino fuera-de-universo puro."""
    cl.depositar_control(session, "opus_solo", 100_000.0, date(2026, 1, 1))
    res = cl.aplicar_objetivo(
        session, "opus_solo", pesos_objetivo={"NANO": 0.05},
        precios={"NANO": 3.0}, contexto={"NANO": _ctx(50e6)},   # $50M < $150M
        ips=ips, fecha=date(2026, 1, 2))
    assert ("NANO", "market_cap_rango") in [(t, r) for t, r, _ in res["rechazos"]]
    assert res["fills"] == []


def test_rechazo_peso_sobre_cap(session, ips):
    cl.depositar_control(session, "opus_solo", 100_000.0, date(2026, 1, 1))
    res = cl.aplicar_objetivo(
        session, "opus_solo",
        pesos_objetivo={"AAA": 0.50},            # 50% > peso_max 20%
        precios={"AAA": 100.0}, contexto={"AAA": _ctx(1e9)},
        ips=ips, fecha=date(2026, 1, 2))
    assert ("AAA", "peso_max_nombre") in [(t, r) for t, r, _ in res["rechazos"]]
    assert res["fills"] == []


def test_rebalanceo_persiste_entre_ciclos(session, ips):
    cl.depositar_control(session, "ew_pass", 100_000.0, date(2026, 1, 1))
    # ciclo 1: entra AAA al 10%
    cl.aplicar_objetivo(session, "ew_pass", pesos_objetivo={"AAA": 0.10},
                        precios={"AAA": 100.0}, contexto={"AAA": _ctx(1e9)},
                        ips=ips, fecha=date(2026, 1, 2))
    est1 = cl.proyectar_control(session, "ew_pass", {"AAA": 100.0})
    assert est1["posiciones"]["AAA"].shares == pytest.approx(99, abs=2)   # ~10000/100.3
    # ciclo 2: sale AAA (objetivo vacío) → se vende, arrastra la caja
    cl.aplicar_objetivo(session, "ew_pass", pesos_objetivo={},
                        precios={"AAA": 110.0}, contexto={"AAA": _ctx(1e9)},
                        ips=ips, fecha=date(2026, 1, 3))
    est2 = cl.proyectar_control(session, "ew_pass", {"AAA": 110.0})
    assert est2["posiciones"] == {}
    assert est2["equity"] > 100_000.0 - 500.0   # ganó algo (subió 10%), neto de costos


# --------------------------------- canasta (benchmark del PM) ---------------------------------

def test_canasta_control_pesos_fijos_sin_gate(session, ips):
    # Andamiaje de medición: la canasta de control = BENCHMARK del PM (¿le gana a tener la canasta fija?). Pesos
    # FIJOS del operador (ips.estacionamiento.canasta_default), SIN gate — los ETF tienen mcap>$60B y un gate los
    # vaciaría. Operacionaliza la directiva 'ETF = comparable, no se compra' (acá se mide como control).
    from backend.eval import control_portfolios as cp
    cl.depositar_control(session, "canasta", 100_000.0, date(2026, 1, 1))
    precios = {"SMH": 250.0, "URA": 35.0, "ITA": 140.0, "COPX": 45.0, "SPY": 600.0}
    ctx = {t: _ctx(80e9) for t in precios}                 # mcap >$60B a propósito: el gate los rechazaría
    cp.correr_canasta(session, precios=precios, contexto=ctx, ips=ips, fecha=date(2026, 1, 2))
    est = cl.proyectar_control(session, "canasta", precios)
    eq = est["equity"]
    pesos = {t: p.shares * precios[t] / eq for t, p in est["posiciones"].items()}
    assert abs(pesos["SMH"] - 0.30) < 0.02 and abs(pesos["URA"] - 0.25) < 0.02
    assert abs(pesos["ITA"] - 0.20) < 0.02 and abs(pesos["COPX"] - 0.15) < 0.02 and abs(pesos["SPY"] - 0.10) < 0.02
    assert list(session.execute(select(NxControlRechazo)).scalars()) == []   # SIN gate → ningún rechazo
