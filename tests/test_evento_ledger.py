"""Fase 2 (triangulación núcleo) — ledger de eventos persistente: nada detectado se olvida; 7.01/8.01 = leads pendientes."""
from types import SimpleNamespace as _NS

from backend.agentes.evento_ledger import EventoLedger


def _ev(tk, tipo="8-K", tier="REVISION", items=None, fecha="2026-11-20", accession="a1", nota=""):
    return _NS(ticker=tk, tipo=tipo, tier=tier, items=items or [], fecha=fecha, accession=accession, nota=nota)


def test_registra_dedup_y_persiste(tmp_path):
    p = tmp_path / "ev.jsonl"
    led = EventoLedger(p)
    nuevos = led.registrar([_ev("MP", items=["2.02"]), _ev("OKLO", items=["1.01"], accession="a2")])
    assert {e.ticker for e in nuevos} == {"MP", "OKLO"}
    # dedup: el mismo accession no se agrega de nuevo
    assert led.registrar([_ev("MP", items=["2.02"])]) == []
    # persistió: un ledger nuevo sobre el mismo archivo ve los 2
    assert len(EventoLedger(p).pendientes()) == 2


def test_ignora_tier_ignorar(tmp_path):
    led = EventoLedger(tmp_path / "ev.jsonl")
    assert led.registrar([_ev("X", tier="IGNORAR")]) == []


def test_7_01_8_01_quedan_como_leads_pendientes(tmp_path):
    # 7.01/8.01 (guidance/novedad) NO se descartan: entran como PENDIENTE para que la capa web/LLM los evalúe.
    led = EventoLedger(tmp_path / "ev.jsonl")
    led.registrar([_ev("ASTS", tier="TRIAGE", items=["8.01"], accession="g1"),
                   _ev("RKLB", tier="TRIAGE", items=["7.01"], accession="g2")])
    pend = {e.ticker for e in led.pendientes()}
    assert pend == {"ASTS", "RKLB"}


def test_marcar_evaluado_sale_de_pendientes(tmp_path):
    p = tmp_path / "ev.jsonl"
    led = EventoLedger(p)
    (reg,) = led.registrar([_ev("MP", items=["2.02"])])
    led.marcar_evaluado(reg.clave, material=True, consecuencia="revalidar")
    assert led.pendientes() == []
    # persistió el estado EVALUADO
    led2 = EventoLedger(p)
    assert led2.pendientes() == [] and led2._por_clave[reg.clave].material is True
