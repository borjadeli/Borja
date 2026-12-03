"""Tests del motor único de NAV (Bloque 1 A.1/A.3). Puros: SQLite in-memory, sin red."""
from __future__ import annotations

from datetime import date

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from backend.ledger import core
from backend.ledger.models import crear_tablas
from backend.agentes import snapshot_nav as sn
from backend.agentes import precios_ajustados as pa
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


def test_reconstruir_curva_incluye_la_pata_de_salida(session):
    """La reconstrucción desde fills captura el P&L REALIZADO de la salida — la pata que el índice sombra perdía."""
    core.registrar_fill(session, ticker="AAA", lado="buy", shares=10, precio=100.0, fecha_fill=date(2026, 1, 2))
    core.registrar_fill(session, ticker="AAA", lado="sell", shares=10, precio=130.0, fecha_fill=date(2026, 1, 4))
    for f, px in [(date(2026, 1, 2), 100.0), (date(2026, 1, 3), 120.0), (date(2026, 1, 4), 130.0)]:
        pa.capturar(session, "AAA", f, px)
    fechas = [date(2026, 1, 2), date(2026, 1, 3), date(2026, 1, 4)]
    curva = ne.reconstruir_curva(session, fechas, lambda tk, f: pa.precio_mas_cercano(session, tk, f))
    # day2: 99000+1000=100000 · day3: 99000+1200=100200 · day4 (post-venta): caja 99000+1300=100300, pos 0
    assert [round(p.equity) for p in curva] == [100_000, 100_200, 100_300]
    assert curva[-1].exposicion == pytest.approx(0.0)        # salió: 100% caja


def test_i6_movimiento_anomalo_sin_corporate_action(session):
    core.registrar_fill(session, ticker="AAA", lado="buy", shares=10, precio=100.0, fecha_fill=date(2026, 1, 2))
    core.registrar_fill(session, ticker="BBB", lado="buy", shares=10, precio=100.0, fecha_fill=date(2026, 1, 2))
    # AAA: split 2:1 el day3 (registrado) → caída de precio legítima. BBB: cae 60% sin CA → cuarentena.
    core.aplicar_corporate_action(session, ticker="AAA", tipo="split", fecha=date(2026, 1, 3), ratio=2.0)
    precios = {("AAA", date(2026, 1, 2)): 100.0, ("AAA", date(2026, 1, 3)): 50.0,
               ("BBB", date(2026, 1, 2)): 100.0, ("BBB", date(2026, 1, 3)): 40.0}
    fn = lambda tk, f: precios.get((tk, f))
    anom = ne.movimientos_anomalos(session, [date(2026, 1, 2), date(2026, 1, 3)], fn)
    # ambos saltaron >40%, pero AAA tiene CA (no es alarma) y BBB no (alarma).
    por_tk = {a.ticker: a for a in anom}
    assert por_tk["AAA"].tiene_corporate_action is True
    assert por_tk["BBB"].tiene_corporate_action is False


def test_drawdown(session):
    core.registrar_fill(session, ticker="AAA", lado="buy", shares=100, precio=100.0, fecha_fill=date(2026, 1, 2))
    sn.tomar_snapshot_fiel(session, {"AAA": 100.0}, date(2026, 1, 2))   # equity 100000
    sn.tomar_snapshot_fiel(session, {"AAA": 50.0}, date(2026, 1, 3))    # equity 95000 (cae)
    sn.tomar_snapshot_fiel(session, {"AAA": 60.0}, date(2026, 1, 4))    # equity 96000 (recupera algo)
    m = ne.metricas(ne.curva_fiel(session))
    assert m.drawdown_max == pytest.approx(95_000 / 100_000 - 1)        # −5% peor punto
