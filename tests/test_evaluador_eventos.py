"""Fase 2 (triangulación núcleo) — drenaje del ledger de eventos: evalúa los leads por prioridad, rutea la consecuencia.
El chequeo web real (evaluar_fn) va mockeado: $0, determinista."""
from types import SimpleNamespace as _NS

from backend.agentes.evaluador_eventos import drenar_eventos
from backend.agentes.evento_ledger import EventoLedger


def _ev(tk, tier="REVISION", items=None, accession="a"):
    return _NS(ticker=tk, tipo="8-K", tier=tier, items=items or [], fecha="2026-11-20", accession=accession, nota="")


def test_drenaje_rutea_consecuencia_y_marca_el_ledger(tmp_path):
    led = EventoLedger(tmp_path / "ev.jsonl")
    led.registrar([_ev("MP", items=["2.02"], accession="a1"),
                   _ev("ASTS", tier="TRIAGE", items=["8.01"], accession="a2"),
                   _ev("WOLF", items=["2.06"], accession="a3")])

    def _fake_eval(ev, *, tesis_resumen=""):
        if ev.ticker == "MP":
            return {"material": True, "consecuencia": "revalidar", "confianza": "alta", "cost_usd": 0.1}
        if ev.ticker == "ASTS":
            return {"material": True, "consecuencia": "alerta", "confianza": "baja", "que_cambio": "contrato rumoreado",
                    "fuente_url": "x", "resumen": "r", "cost_usd": 0.1}
        return {"material": False, "consecuencia": "nada", "confianza": "media", "cost_usd": 0.1}

    out = drenar_eventos(led, evaluar_fn=_fake_eval, cap=10)
    assert out["revalidar"] == {"MP"}
    assert [a["ticker"] for a in out["alertas"]] == ["ASTS"]
    assert out["evaluados"] == 3 and abs(out["costo"] - 0.3) < 1e-9
    # los 3 quedaron EVALUADOS (fuera de pendientes); persiste
    assert EventoLedger(tmp_path / "ev.jsonl").pendientes() == []


def test_drenaje_atiende_mayor_tier_primero_bajo_cupo(tmp_path):
    led = EventoLedger(tmp_path / "ev.jsonl")
    led.registrar([_ev("A", tier="TRIAGE", items=["8.01"], accession="a1"),
                   _ev("B", tier="REVISION", items=["2.02"], accession="a2")])
    visto = []
    def _fake(ev, *, tesis_resumen=""):
        visto.append(ev.ticker); return {"material": False, "consecuencia": "nada", "confianza": "media"}
    drenar_eventos(led, evaluar_fn=_fake, cap=1)
    assert visto == ["B"]        # REVISION (mayor impacto) antes que el TRIAGE, con cupo 1


def test_lead_creible_sin_fuente_oficial_no_se_descarta(tmp_path):
    # principio del operador: material=True + confianza baja → abre revisión igual (no se tira por no ser oficial).
    led = EventoLedger(tmp_path / "ev.jsonl")
    led.registrar([_ev("RXRX", tier="TRIAGE", items=["7.01"], accession="a1")])
    def _fake(ev, *, tesis_resumen=""):
        return {"material": True, "consecuencia": "revalidar", "confianza": "baja", "cost_usd": 0.1}
    out = drenar_eventos(led, evaluar_fn=_fake, cap=5)
    assert out["revalidar"] == {"RXRX"}
