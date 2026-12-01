"""Tests del presupuesto MENSUAL persistente + logging de costos (v2 Fase 4, P0.4). Sin API."""
import json
from datetime import date, datetime

from sqlalchemy import create_engine
from sqlalchemy.orm import Session

import backend.agentes.base as base
from backend.agentes.base import Agente, FakeUsage, ScriptedLLM
from backend.agentes.presupuesto import gastado_mes_usd, ledger_mensual
from backend.models import Base, LLMCall


def _sesion():
    e = create_engine("sqlite:///:memory:", future=True)
    Base.metadata.create_all(e)
    return Session(e, future=True)


def test_gastado_mes_suma_solo_el_mes_corriente():
    s = _sesion()
    s.add(LLMCall(agent="analista", model="m", cost_usd=1.5, timestamp=datetime(2026, 10, 5)))
    s.add(LLMCall(agent="pm", model="m", cost_usd=0.5, timestamp=datetime(2026, 10, 20)))
    s.add(LLMCall(agent="bear", model="m", cost_usd=9.0, timestamp=datetime(2026, 9, 30)))  # mes anterior
    s.flush()
    assert gastado_mes_usd(date(2026, 10, 27), session=s) == 2.0


def test_ledger_mensual_descuenta_lo_gastado_del_tope():
    s = _sesion()
    s.add(LLMCall(agent="analista", model="m", cost_usd=30.0, timestamp=datetime(2026, 10, 10)))
    s.flush()
    ld = ledger_mensual(40.0, date(2026, 10, 27), session=s)
    assert ld.sobre_semanal == 10.0            # 40 tope − 30 gastado este mes = 10 restante
    assert ld.disponible(para_evento=True) == 10.0


def test_gastado_mes_sin_datos_es_cero():
    assert gastado_mes_usd(date(2026, 10, 27), session=_sesion()) == 0.0


def test_agente_con_cliente_inyectado_NO_loguea(monkeypatch):
    # El gate: con ScriptedLLM (tests) no se toca la DB; solo el cliente real registra en llm_calls.
    registrados = []
    monkeypatch.setattr(base, "_persistir_costo", lambda meta: registrados.append(meta))
    schema = {"type": "object", "properties": {"a": {"type": "integer"}}, "required": ["a"],
              "additionalProperties": False}
    ag = Agente("x", "v1", "claude-haiku-5-5", cliente=ScriptedLLM([(json.dumps({"a": 1}), FakeUsage())]))
    ag.estructurado(system="s", user="u", payload_schema=schema)
    assert registrados == []


# --------------------------------------------------------------------------- P0 r2 item 4
import backend.agentes.presupuesto as presupuesto  # noqa: E402
from backend.agentes.presupuesto import ledger_bootstrap  # noqa: E402


def test_4a_ritmo_semanal_al_inicio_del_mes():
    s = _sesion()                                  # gasto 0; 1-oct → 5 semanas → 40/5 = 8
    ld = ledger_mensual(40.0, date(2026, 10, 1), session=s)
    assert ld.sobre_semanal == 8.0 and ld.tope_evento_usd == 40.0   # agendado al ritmo; eventos tocan el mes


def test_4b_ledger_bootstrap_tope_propio():
    ld = ledger_bootstrap(25.0)
    assert ld.sobre_semanal == 25.0


def test_4c_fail_closed_si_no_se_lee_el_gasto(monkeypatch):
    monkeypatch.setattr(presupuesto, "gastado_mes_usd", lambda *a, **k: None)   # lectura falla
    ld = presupuesto.ledger_mensual(40.0, date(2026, 10, 1))
    assert ld.sobre_semanal == 0.0 and ld.modo() == "solo_reuso"    # no se gasta, solo reutilización


def test_disponible_para_cola_capea_contra_el_mes():
    from backend.agentes.presupuesto import disponible_para_cola
    # tope mes 100, reserva comité 25, gastado 60 → quedan 15 para la cola; el tope diario 6 manda (min).
    assert disponible_para_cola(gastado_mes=60.0, tope_mes=100.0, reserva_comite=25.0, tope_diario=6.0) == 6.0
    # gastado 90 → quedan −15 → 0 (no arriesga el colchón del comité).
    assert disponible_para_cola(gastado_mes=90.0, tope_mes=100.0, reserva_comite=25.0, tope_diario=6.0) == 0.0
    # gastado 72 → quedan 3 < tope diario 6 → 3 (el mes manda).
    assert disponible_para_cola(gastado_mes=72.0, tope_mes=100.0, reserva_comite=25.0, tope_diario=6.0) == 3.0
    # sin lectura del mes → FAIL-CLOSED: 0 (review IA2 #4, no arriesgar el mes).
    assert disponible_para_cola(gastado_mes=None, tope_mes=100.0, reserva_comite=25.0, tope_diario=6.0) == 0.0


def test_hay_margen_mes_fail_closed():
    from backend.agentes.presupuesto import hay_margen_mes
    assert hay_margen_mes(cap_mes=100.0, gastado_mes=60.0, no_persistido=0.0) is True    # queda margen
    assert hay_margen_mes(cap_mes=100.0, gastado_mes=100.0, no_persistido=0.0) is False  # en el tope
    assert hay_margen_mes(cap_mes=100.0, gastado_mes=90.0, no_persistido=15.0) is False  # + gasto no persistido
    assert hay_margen_mes(cap_mes=100.0, gastado_mes=None) is False                      # fail-closed: no se lee → no gasta


def test_gate_presupuesto_aborta_sobre_el_tope(monkeypatch):
    # el backstop aborta una llamada real cuando el mes alcanzó el tope (fail-closed si no se lee).
    from backend.agentes.base import Agente, PresupuestoAgotado
    import backend.agentes.presupuesto as pres
    monkeypatch.setattr(pres, "_CAP_MES_CACHE", 100.0)
    monkeypatch.setattr(pres, "gastado_mes_usd", lambda *a, **k: 120.0)   # ya pasado el tope
    ag = Agente("analista", "v1", "claude-opus-5-5")                      # cliente real (None) → aplica el gate
    import pytest
    with pytest.raises(PresupuestoAgotado):
        ag.estructurado(system="s", user="u", payload_schema={"type": "object"})


def test_cap_mes_none_es_fail_closed(monkeypatch):
    # review IA1 #4.4: si no se puede leer el cap del IPS → None → el gate ABORTA (no asume $100 permisivo).
    import backend.agentes.presupuesto as pres
    from backend.agentes.base import PresupuestoAgotado
    monkeypatch.setattr(pres, "_CAP_MES_CACHE", None)
    monkeypatch.setattr(pres, "cap_mes", lambda: None)
    import pytest
    with pytest.raises(PresupuestoAgotado):
        pres.verificar_tope_o_abortar("test")


def test_reserva_para_agentes_de_decision(monkeypatch):
    # review IA2 #4: con gasto=90 y tope=100 (reserva 15): el RESEARCH se corta (90 > 100-15=85) pero el comité
    # de DECISIÓN sigue (90 < 100). Así el comité no muere a mitad de mes.
    import backend.agentes.presupuesto as pres
    from backend.agentes.base import PresupuestoAgotado
    monkeypatch.setattr(pres, "_CAP_MES_CACHE", 100.0)
    monkeypatch.setattr(pres, "cap_mes", lambda: 100.0)
    monkeypatch.setattr(pres, "_reserva_decision", lambda: 15.0)
    monkeypatch.setattr(pres, "gastado_mes_usd", lambda *a, **k: 90.0)
    import pytest
    # research (analista/evaluador) → abortado (90 > 85)
    with pytest.raises(PresupuestoAgotado):
        pres.verificar_tope_o_abortar("analista")
    with pytest.raises(PresupuestoAgotado):
        pres.verificar_tope_o_abortar("evaluador-eventos")
    # decisión (pm/auditor/triage) → NO aborta (90 < 100)
    pres.verificar_tope_o_abortar("pm")
    pres.verificar_tope_o_abortar("auditor")
    pres.verificar_tope_o_abortar("triage")


def test_acumulador_no_persistido_resetea_por_mes(monkeypatch):
    # review IA2: el acumulador de gasto no-persistido se resetea al cambiar de mes (no arrastra meses previos).
    import backend.agentes.presupuesto as pres
    monkeypatch.setattr(pres, "_mes_actual", lambda: "2026-11")
    pres._GASTO_NO_PERSISTIDO = 0.0; pres._GASTO_NP_MES = ""
    pres.registrar_gasto_no_persistido(5.0)
    assert pres._GASTO_NO_PERSISTIDO == 5.0
    monkeypatch.setattr(pres, "_mes_actual", lambda: "2026-12")   # cambió el mes
    pres.registrar_gasto_no_persistido(2.0)
    assert pres._GASTO_NO_PERSISTIDO == 2.0                       # reseteó (no 7.0)
