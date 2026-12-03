"""Runner opus_solo PERSISTENTE (spec IA-2 A.2.ii). Sin API — ScriptedLLM + SQLite in-memory."""
from __future__ import annotations

import json
from datetime import date

import pytest
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session

from backend.agentes import opus_solo as osol
from backend.agentes.base import Agente, FakeUsage, ScriptedLLM, resp_tool
from backend.agentes.ips import IPS, ContextoTicker
from backend.eval import control_ledger as cl
from backend.ledger.models import NxControlRechazo, crear_tablas

_U = FakeUsage(input_tokens=2000, output_tokens=200)


@pytest.fixture
def session() -> Session:
    engine = create_engine("sqlite:///:memory:", future=True)
    crear_tablas(engine)
    s = Session(engine, future=True)
    cl.depositar_control(s, osol.CARTERA, 100_000.0, date(2026, 1, 1))
    return s


@pytest.fixture
def ips() -> IPS:
    return IPS.cargar()


def _cartera(posiciones):
    return {"posiciones": posiciones, "razon_caja": "resto en caja"}


def _agente(muestras):
    """Un Agente cuyo ScriptedLLM devuelve una emisión por muestra."""
    return Agente("opus_solo", "opus_solo_v1", "claude-opus-5-5",
                  cliente=ScriptedLLM([resp_tool("emitir_cartera", m, _U) for m in muestras]))


def test_opera_muestra0_gate_y_rechazo(session, ips, tmp_path):
    """3 muestras; la #0 (operada) pide GOOG 15% (gigante sobre cap) + SMALL 10% → GOOG rechazado+logueado,
    SMALL comprado. Forma end-to-end de T3 (opus_solo → gate IPS → rechazo registrado)."""
    path = tmp_path / "muestras.jsonl"
    muestras = [
        _cartera([{"ticker": "GOOG", "peso_objetivo": 0.15, "tesis": "mega"},
                  {"ticker": "SMALL", "peso_objetivo": 0.10, "tesis": "barata"}]),
        _cartera([{"ticker": "SMALL", "peso_objetivo": 0.08, "tesis": "v2"}]),
        _cartera([{"ticker": "SMALL", "peso_objetivo": 0.12, "tesis": "v3"}]),
    ]
    out = osol.correr_persistente(
        session, _agente(muestras), universo=["GOOG", "SMALL"],
        precios={"GOOG": 150.0, "SMALL": 20.0},
        contexto={"GOOG": ContextoTicker(market_cap=2_000e9), "SMALL": ContextoTicker(market_cap=1e9)},
        ips=ips, fecha=date(2026, 1, 2), muestras_path=path)

    # GOOG rechazado (operó la #0), SMALL comprado
    assert ("GOOG", "peso_max_nombre") in [(t, r) for t, r, _ in out["resumen"]["rechazos"]]
    assert any(t == "SMALL" and lado == "buy" for t, lado, _ in out["resumen"]["fills"])
    rech = list(session.execute(select(NxControlRechazo)).scalars())
    assert [(r.ticker, r.regla) for r in rech] == [("GOOG", "peso_max_nombre")]
    pos = cl.proyectar_control(session, osol.CARTERA, {"SMALL": 20.0})["posiciones"]
    assert "GOOG" not in pos and "SMALL" in pos

    # 3 muestras logueadas; solo la #0 operada
    filas = [json.loads(l) for l in path.read_text().splitlines() if l.strip()]
    assert len(filas) == 3
    assert [f["operada"] for f in filas] == [True, False, False]
    assert filas[0]["pesos"]["GOOG"] == 0.15


def test_persistencia_muestra_cartera_previa(session, ips, tmp_path):
    """Segundo ciclo: el estado previo se le MUESTRA a opus_solo (bloque 'TU CARTERA ACTUAL' + la tesis
    operada del ciclo anterior)."""
    path = tmp_path / "muestras.jsonl"
    precios = {"SMALL": 20.0}
    ctx = {"SMALL": ContextoTicker(market_cap=1e9)}
    # ciclo 1: entra SMALL 10%
    osol.correr_persistente(session, _agente([_cartera([{"ticker": "SMALL", "peso_objetivo": 0.10,
                                                         "tesis": "tesis-ciclo-1"}])] * 3),
                            universo=["SMALL"], precios=precios, contexto=ctx, ips=ips,
                            fecha=date(2026, 1, 2), n_muestras=3, muestras_path=path)
    # ciclo 2: capturamos el user prompt que recibió el LLM
    ag2 = _agente([_cartera([{"ticker": "SMALL", "peso_objetivo": 0.10, "tesis": "t"}])] * 3)
    osol.correr_persistente(session, ag2, universo=["SMALL"], precios={"SMALL": 22.0}, contexto=ctx,
                            ips=ips, fecha=date(2026, 1, 9), n_muestras=3, muestras_path=path)
    user = ag2._cliente.llamadas[0]["messages"][0]["content"]
    assert "TU CARTERA ACTUAL" in user
    assert "SMALL" in user
    assert "tesis-ciclo-1" in user        # la tesis operada del ciclo previo se re-inyecta
