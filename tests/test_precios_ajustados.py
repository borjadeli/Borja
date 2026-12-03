"""Tests de la serie de precios ajustados (Bloque 1 A.1). Puros: SQLite in-memory, sin red."""
from __future__ import annotations

from datetime import date

import pytest
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session

from backend.ledger.models import NxPrecioAjustado, crear_tablas
from backend.agentes import precios_ajustados as pa


@pytest.fixture
def session() -> Session:
    engine = create_engine("sqlite:///:memory:", future=True)
    crear_tablas(engine)
    return Session(engine, future=True)


def test_capturar_es_idempotente(session):
    pa.capturar(session, "AAA", date(2026, 1, 2), 100.0, fuente="feed")
    pa.capturar(session, "AAA", date(2026, 1, 2), 101.0, fuente="feed")   # mismo ticker/fecha → actualiza
    filas = list(session.execute(select(NxPrecioAjustado)).scalars())
    assert len(filas) == 1 and filas[0].cierre_ajustado == pytest.approx(101.0)


def test_precio_exacto_y_mas_cercano(session):
    pa.capturar(session, "AAA", date(2026, 1, 2), 100.0)
    pa.capturar(session, "AAA", date(2026, 1, 5), 110.0)
    assert pa.precio(session, "AAA", date(2026, 1, 2)) == pytest.approx(100.0)
    assert pa.precio(session, "AAA", date(2026, 1, 3)) is None                 # exacto: no hay
    assert pa.precio_mas_cercano(session, "AAA", date(2026, 1, 3)) == pytest.approx(100.0)  # último ≤ fecha
    assert pa.precio_mas_cercano(session, "AAA", date(2026, 1, 1)) is None     # sin dato previo


def test_capturar_dia_cuenta(session):
    n = pa.capturar_dia(session, date(2026, 1, 2), {"AAA": 100.0, "BBB": 0.0, "CCC": 50.0})
    assert n == 2                                                              # BBB con precio 0 se saltea
