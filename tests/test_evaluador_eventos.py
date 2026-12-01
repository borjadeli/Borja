"""Fase 2 (triangulación núcleo) — evaluar (paga 1 vez) + aplicar consecuencias (idempotente, recuperable).
El chequeo web real (evaluar_fn) va mockeado: $0."""
from types import SimpleNamespace as _NS

from backend.agentes.evaluador_eventos import aplicar_consecuencias, drenar_eventos
from backend.agentes.evento_ledger import EventoLedger


def _ev(tk, tier="REVISION", items=None, accession="a"):
    return _NS(ticker=tk, tipo="8-K", tier=tier, items=items or [], fecha="2026-11-20", accession=accession, nota="")


def test_drenaje_evalua_y_guarda_evidencia_sin_rutear(tmp_path):
    led = EventoLedger(tmp_path / "ev.jsonl")
    led.registrar([_ev("MP", items=["2.02"], accession="a1"),
                   _ev("ASTS", tier="TRIAGE", items=["8.01"], accession="a2")])
    def _fake(ev, *, tesis_resumen=""):
        if ev.ticker == "MP":
            return {"material": True, "consecuencia": "revalidar", "confianza": "alta", "que_cambio": "demanda",
                    "fuente_url": "u", "resumen": "r", "cost_usd": 0.1}
        return {"material": True, "consecuencia": "alerta", "confianza": "baja", "que_cambio": "contrato rumoreado",
                "fuente_url": "", "resumen": "r2", "cost_usd": 0.1}
    out = drenar_eventos(led, evaluar_fn=_fake, cap=5)
    assert out["evaluados"] == 2 and abs(out["costo"] - 0.2) < 1e-9
    # la evidencia quedó guardada (no se re-paga); aún no se aplicó la consecuencia
    pa = led.pendientes_de_accion()
    assert {e.ticker for e in pa} == {"MP", "ASTS"}
    mp = next(e for e in pa if e.ticker == "MP")
    assert mp.que_cambio == "demanda" and mp.confianza == "alta"


def test_aplicar_consecuencias_cierra_candado_y_alerta(tmp_path):
    led = EventoLedger(tmp_path / "ev.jsonl")
    led.registrar([_ev("MP", items=["2.02"], accession="a1"),
                   _ev("ASTS", tier="TRIAGE", items=["8.01"], accession="a2")])
    led.marcar_evaluado("MP|a1", material=True, consecuencia="revalidar", confianza="alta", que_cambio="demanda")
    led.marcar_evaluado("ASTS|a2", material=True, consecuencia="alerta", confianza="baja", que_cambio="contrato")
    encolados, cerrados, alertas = [], [], []
    acc = aplicar_consecuencias(led, encolar_fn=lambda tk, m: encolados.append(tk),
                                cerrar_candado_fn=lambda tk: cerrados.append(tk),
                                alerta_fn=lambda t: alertas.append(t))
    assert acc["revalidar"] == ["MP"] and cerrados == ["MP"] and encolados == ["MP"]   # revalidar cierra el candado
    assert len(alertas) == 1 and "ASTS" in alertas[0]                                  # la alerta llega
    # idempotente: ya aplicadas → no se repiten
    acc2 = aplicar_consecuencias(led, encolar_fn=lambda tk, m: encolados.append(tk),
                                 cerrar_candado_fn=lambda tk: cerrados.append(tk), alerta_fn=lambda t: alertas.append(t))
    assert acc2["revalidar"] == [] and encolados == ["MP"]   # no re-encola


def test_accion_perdida_se_recupera_el_ciclo_siguiente(tmp_path):
    # review IA1 #9: si la consecuencia falla (encolar lanza), el evento NO queda 'aplicado' → se reintenta.
    led = EventoLedger(tmp_path / "ev.jsonl")
    led.registrar([_ev("MP", items=["2.02"], accession="a1")])
    led.marcar_evaluado("MP|a1", material=True, consecuencia="revalidar", confianza="alta")
    def _falla(tk, m): raise RuntimeError("cola caída")
    aplicar_consecuencias(led, encolar_fn=_falla)
    assert len(led.pendientes_de_accion()) == 1          # NO se marcó aplicada → persiste
    ok = []
    aplicar_consecuencias(led, encolar_fn=lambda tk, m: ok.append(tk))
    assert ok == ["MP"] and led.pendientes_de_accion() == []   # el ciclo siguiente la recupera


def test_lead_sin_fuente_oficial_no_se_descarta(tmp_path):
    led = EventoLedger(tmp_path / "ev.jsonl")
    led.registrar([_ev("RXRX", tier="TRIAGE", items=["7.01"], accession="a1")])
    def _fake(ev, *, tesis_resumen=""):
        return {"material": True, "consecuencia": "revalidar", "confianza": "baja", "cost_usd": 0.1}
    drenar_eventos(led, evaluar_fn=_fake, cap=5)
    acc = aplicar_consecuencias(led, encolar_fn=lambda tk, m: None)
    assert acc["revalidar"] == ["RXRX"]       # confianza baja igual abre revisión


def test_drenaje_excluye_fichas_en_revision(tmp_path):
    # review IA2 #8: no gastar Haiku en eventos de nombres que ya están EN_REVISION (los cubre la reval por estado).
    led = EventoLedger(tmp_path / "ev.jsonl")
    led.registrar([_ev("MP", items=["2.02"], accession="a1"), _ev("OKLO", items=["2.02"], accession="a2")])
    visto = []
    def _fake(ev, *, tesis_resumen=""):
        visto.append(ev.ticker); return {"material": False, "consecuencia": "nada", "cost_usd": 0.0}
    drenar_eventos(led, evaluar_fn=_fake, cap=5, excluir={"MP"})
    assert visto == ["OKLO"]      # MP (EN_REVISION) se salteó
