"""Tests del paper nuevo v2 (Fase 4, doc 55 §1.5). Ledger fiel SQLite in-memory, sin API."""
from datetime import date

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from backend.agentes.orquestador_decision import ResultadoDecision
from backend.agentes.paper_pm import ejecutar
from backend.ledger import core
from backend.ledger.models import crear_tablas

CAPITAL = 100_000.0
F = date(2026, 10, 27)


@pytest.fixture
def sesion():
    engine = create_engine("sqlite:///:memory:", future=True)
    crear_tablas(engine)
    with Session(engine, future=True) as s:
        core.depositar(s, CAPITAL, date(2026, 1, 1))
        yield s


def _res(pesos_finales, *, no_action=False, demoradas=None):
    return ResultadoDecision(pesos_objetivo=dict(pesos_finales), pesos_finales=dict(pesos_finales),
                             caja_final=round(1 - sum(pesos_finales.values()), 6),
                             clip="none", no_action=no_action, demoradas=demoradas or [])


def test_compra_traduce_peso_a_shares_enteras(sesion):
    r = ejecutar(sesion, _res({"OKLO": 0.1}), precios={"OKLO": 50.0}, fecha_fill=F)
    assert r.fills == [{"ticker": "OKLO", "lado": "buy", "shares": 200, "precio": 50.0}]
    est = core.proyectar(sesion, {"OKLO": 50.0})
    assert est["posiciones"]["OKLO"].shares == 200 and est["caja"] == pytest.approx(90_000)


def test_nombre_que_sale_del_libro_se_vende_entero(sesion):
    core.registrar_fill(sesion, ticker="OKLO", lado="buy", shares=200, precio=50, fecha_fill=F)
    r = ejecutar(sesion, _res({}), precios={"OKLO": 50.0}, fecha_fill=F)   # OKLO ya no está en el objetivo
    assert r.fills == [{"ticker": "OKLO", "lado": "sell", "shares": 200, "precio": 50.0}]
    assert core.proyectar(sesion, {"OKLO": 50.0})["posiciones"] == {}


def test_tenencia_sin_precio_no_se_vende_a_cero(sesion):
    # regresión (smoke extranjero BESI.AS): el paper tenía OKLO y la corrida solo trajo precio de BESI.AS →
    # OKLO sin precio generaba una VENTA a precio 0 → fill inválido. Sin precio: no se toca (ni vende ni compra).
    core.registrar_fill(sesion, ticker="OKLO", lado="buy", shares=100, precio=50, fecha_fill=F)
    r = ejecutar(sesion, _res({"BESI.AS": 0.1}), precios={"BESI.AS": 150.0}, fecha_fill=F)  # sin precio de OKLO
    assert "OKLO" in r.sin_precio                                  # reportada, no vendida
    assert all(f["ticker"] != "OKLO" for f in r.fills)             # no se generó orden de OKLO
    assert any(f["ticker"] == "BESI.AS" and f["lado"] == "buy" for f in r.fills)  # el nuevo sí entra
    assert core.proyectar(sesion, {"OKLO": 50.0})["posiciones"]["OKLO"].shares == 100  # OKLO intacta


def test_ventas_antes_de_compras_y_tope_de_caja(sesion):
    core.registrar_fill(sesion, ticker="A", lado="buy", shares=1000, precio=10, fecha_fill=F)
    r = ejecutar(sesion, _res({"B": 0.9}), precios={"A": 10.0, "B": 100.0}, fecha_fill=F)
    assert [f["lado"] for f in r.fills] == ["sell", "buy"]      # venta primero
    assert r.fills[0]["ticker"] == "A" and r.fills[1] == {"ticker": "B", "lado": "buy", "shares": 900, "precio": 100.0}
    est = core.proyectar(sesion, {"B": 100.0})
    assert est["posiciones"]["B"].shares == 900 and "A" not in est["posiciones"]


def test_aumento_demorado_no_se_ejecuta(sesion):
    core.registrar_fill(sesion, ticker="OKLO", lado="buy", shares=100, precio=50, fecha_fill=F)
    r = ejecutar(sesion, _res({"OKLO": 0.2}, demoradas=["OKLO"]), precios={"OKLO": 50.0}, fecha_fill=F)
    assert r.fills == [] and r.demoradas == ["OKLO"]
    assert core.proyectar(sesion, {"OKLO": 50.0})["posiciones"]["OKLO"].shares == 100   # sin cambios


def test_demorada_fuera_de_pesos_finales_no_se_vende(sesion):
    # bug 2026-12-03: una tenencia cuyo AUMENTO fue demorado/bloqueado queda FUERA de pesos_finales; no debe
    # liquidarse (antes se vendía entera por "no mencionado → objetivo 0"). Un nombre demorado se mantiene.
    core.registrar_fill(sesion, ticker="ICHR", lado="buy", shares=202, precio=29, fecha_fill=F)
    r = ejecutar(sesion, _res({}, no_action=True, demoradas=["ICHR"]), precios={"ICHR": 29.8}, fecha_fill=F)
    assert r.fills == []                                   # NO se vende
    assert core.proyectar(sesion, {"ICHR": 29.8})["posiciones"]["ICHR"].shares == 202   # se mantiene


def test_no_action_igual_ejecuta_las_reducciones(sesion):
    # no_action (aumentos bloqueados por violación agregada) NO frena las ventas: pesos_finales manda.
    core.registrar_fill(sesion, ticker="OKLO", lado="buy", shares=200, precio=50, fecha_fill=F)
    r = ejecutar(sesion, _res({}, no_action=True), precios={"OKLO": 50.0}, fecha_fill=F)  # OKLO sale → venta
    assert r.fills == [{"ticker": "OKLO", "lado": "sell", "shares": 200, "precio": 50.0}]
    assert core.proyectar(sesion, {"OKLO": 50.0})["posiciones"] == {}


def test_nombre_sin_precio_no_se_opera(sesion):
    r = ejecutar(sesion, _res({"XYZ": 0.1}), precios={}, fecha_fill=F)
    assert r.fills == [] and r.sin_precio == ["XYZ"]


def test_snap_mata_el_drift_de_flotante():
    # bug 2026-12-09 (SANM): un "mantener" llega como peso_actual = shares·precio/equity; el roundtrip
    # floor(peso·equity/precio) da 45.9999… (error ~7e-15) → floor shaveaba a 45 → venta espuria de 1 acción
    # CADA corrida (SANM sangró 47→44). Triple real que shavea: shares=46, precio=157.595, equity=96000.
    from backend.agentes.paper_pm import _shares_objetivo
    equity, precio = 96_000.0, 157.595
    peso = 46 * precio / equity                                  # peso de un "mantener" de 46 acciones
    import math
    assert math.floor(peso * equity / precio) == 45             # el floor crudo shavea (bug)
    assert _shares_objetivo(peso, equity, precio) == 46         # el snap lo recupera
    assert _shares_objetivo(46.8 * precio / equity, equity, precio) == 46   # no rompe un objetivo fraccionario


def test_mantener_no_gotea_shares(sesion):
    # integración: un "mantener" (peso objetivo == peso actual) no genera fill ni toca la posición.
    from backend.agentes.runner_semanal import cartera_desde_ledger
    core.registrar_fill(sesion, ticker="SANM", lado="buy", shares=46, precio=150.0, fecha_fill=F)
    precios = {"SANM": 157.595}                                   # precio ≠ costo → equity ≠ costo (ruta real)
    pesos, _caja, _eq = cartera_desde_ledger(sesion, precios)     # peso actual exacto (la ruta del "mantener")
    r = ejecutar(sesion, _res(pesos), precios=precios, fecha_fill=F)
    assert r.fills == []                                          # NO vende
    assert core.proyectar(sesion, precios)["posiciones"]["SANM"].shares == 46


def test_equity_cero_sin_deposito():
    engine = create_engine("sqlite:///:memory:", future=True)
    crear_tablas(engine)
    with Session(engine, future=True) as s:
        r = ejecutar(s, _res({"OKLO": 0.1}), precios={"OKLO": 50.0}, fecha_fill=F)
        assert r.fills == [] and r.nota and "equity" in r.nota


def test_aviso_cuando_la_accion_entera_deja_el_peso_lejos_de_lo_autorizado(sesion):
    # corrida C (24-12): CSU.TO a ~$1.909 = 1,9% del NAV por acción → autorizado 11% quedaba 9,5% sin aviso
    r = ejecutar(sesion, _res({"CSU.TO": 0.11, "OKLO": 0.10}), precios={"CSU.TO": 1909.0, "OKLO": 50.0}, fecha_fill=F)
    assert len(r.redondeos) == 1 and r.redondeos[0].startswith("CSU.TO: autorizado 11.0%, queda 9.5%")
