"""Smoke de INTEGRACIÓN del Bloque 1: ejercita el camino REAL decisión→fill→snapshot→invariantes,
no la lógica pura aislada. Caza bugs de CABLEADO (el tipo que los unit tests no ven). In-memory, sin red."""
from __future__ import annotations

from datetime import date

import pytest
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session

from backend.ledger import core
from backend.ledger.models import NxFill, crear_tablas
from backend.agentes.orquestador_decision import ResultadoDecision
from backend.agentes.paper_pm import ejecutar as ejecutar_paper
from backend.agentes import snapshot_nav as sn
from backend.eval import reconciliacion_v2 as rec


@pytest.fixture
def session() -> Session:
    engine = create_engine("sqlite:///:memory:", future=True)
    crear_tablas(engine)
    s = Session(engine, future=True)
    core.depositar(s, 100_000.0, date(2026, 1, 1))
    return s


def test_camino_completo_estampa_decision_id_y_cumple_invariantes(session):
    # ResultadoDecision como la emite el orquestador: pesos_finales + el mapa ticker→decision_id.
    res = ResultadoDecision(pesos_objetivo={"AAA": 0.1}, pesos_finales={"AAA": 0.1},
                            caja_final=0.9, clip="none", no_action=False)
    res.decision_id_por_ticker = {"AAA": "DID-AAA-1"}

    rp = ejecutar_paper(session, res, precios={"AAA": 100.0}, fecha_fill=date(2026, 1, 2),
                        decision_ids=res.decision_id_por_ticker)
    session.commit()

    # (a) el fill REALMENTE quedó estampado con su decision_id (cableado orquestador→paper_pm→core).
    fills = list(session.execute(select(NxFill)).scalars())
    assert len(fills) == 1 and fills[0].lado == "buy" and fills[0].decision_id == "DID-AAA-1"

    # (b) I2/I3 se cumplen: la decisión ejecutada tiene su fill del lado correcto.
    decisiones = [{"ts": "2026-01-02T10:00:00Z", "ticker": "AAA", "accion": "comprar",
                   "ejecutada": True, "decision_id": "DID-AAA-1"}]
    assert rec.violaciones_i2_i3(decisiones, fills) == []

    # (c) el snapshot fiel se puebla y marca a mercado.
    snap = sn.tomar_snapshot_fiel(session, {"AAA": 110.0}, date(2026, 1, 2))
    assert snap is not None
    assert snap.equity == pytest.approx(90_000 + 100 * 110)    # caja 90k (gastó 10k) + 100 acc × 110
    assert snap.n_posiciones == 1


def test_compra_bloqueada_no_vende_la_tenencia(session):
    """Regresión del espíritu de 2c755b6 / I3 (T9): un nombre tenido cuyo aumento NO entra a pesos_finales
    pero que el gate mantiene en pesos_finales al peso actual NO se vende."""
    # tenencia inicial de AAA.
    res1 = ResultadoDecision(pesos_objetivo={"AAA": 0.1}, pesos_finales={"AAA": 0.1},
                             caja_final=0.9, clip="none", no_action=False)
    ejecutar_paper(session, res1, precios={"AAA": 100.0}, fecha_fill=date(2026, 1, 2))
    session.commit()
    tenidas = core.proyectar(session, {})["posiciones"]["AAA"].shares

    # ciclo siguiente: el gate mantiene AAA al MISMO peso (aumento bloqueado → cand=tras_red lo deja igual).
    res2 = ResultadoDecision(pesos_objetivo={"AAA": 0.2}, pesos_finales={"AAA": 0.1},
                             caja_final=0.9, clip="agregada", no_action=True)
    rp = ejecutar_paper(session, res2, precios={"AAA": 100.0}, fecha_fill=date(2026, 1, 3))
    session.commit()

    # NO se generó ninguna venta; la tenencia quedó intacta.
    assert not any(f["lado"] == "sell" for f in rp.fills)
    assert core.proyectar(session, {})["posiciones"]["AAA"].shares == pytest.approx(tenidas)
