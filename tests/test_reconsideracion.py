"""Reconsideración de los nombres VENDIDOS (auditoría tanda 2, IA1 §11): un evento despierta al PM; nunca recompra."""
from datetime import date, datetime
from types import SimpleNamespace as NS

from backend.agentes.reconsideracion import (Vendida, motivos_despertar, para_packet, render_vendidas, vendidas)

HOY = date(2026, 12, 28)


def _d(tk, accion, ciclo, peso=0.0, ejecutada=True, **kw):
    return {"tipo": "decision", "ts": f"{ciclo}T15:00:00Z", "ciclo": ciclo, "ticker": tk, "accion": accion,
            "peso_objetivo": peso, "peso_resultante": peso, "ejecutada": ejecutada, **kw}


def test_vendidas_ultima_decision_ejecutada_sin_recompra():
    ev = [_d("ERO", "comprar", "2026-12-01", 0.05), _d("ERO", "vender", "2026-12-21", precio=20.64,
          falsador_afirmacion="vender fue un error si SEMAS autoriza Tucumã", falsador_fecha_limite="2027-12-21"),
          _d("MP", "vender", "2026-11-13"), _d("MP", "comprar", "2026-12-10", 0.03),          # recomprada → afuera
          _d("OSCR", "recortar", "2026-12-17", 0.025),                                       # recorte ≠ venta
          _d("HIMS", "vender", "2026-12-21", ejecutada=False),                               # no ejecutada → afuera
          _d("OKLO", "vender", "2025-11-01"),                                                # fuera de la ventana
          _d("SANM", "vender", "2026-12-14"),
          {"tipo": "decision", "ts": "2026-12-21T15:00:00Z", "ciclo": "2026-12-21", "ticker": "CAJA",
           "accion": "caja", "peso_objetivo": 1.0, "ejecutada": False}]
    v = vendidas(ev, hoy=HOY, tenencias={"SANM"})                                            # SANM en cartera
    assert [x.ticker for x in v] == ["ERO"]
    assert v[0].precio_venta == 20.64 and "SEMAS" in v[0].condicion and v[0].fecha_limite == "2027-12-21"


def _fl(tipo, dt, items=""):
    return NS(tipo=tipo, fecha=dt, items=items)


def test_despierta_solo_con_filing_de_negocio_nuevo_posterior_a_la_venta():
    v = [Vendida("ERO", "2026-12-21", 20.64), Vendida("EXE", "2026-12-02", 88.17)]
    fls = {"ERO": [_fl("6-K", datetime(2026, 12, 22)),                       # 6-K nuevo → despierta
                   _fl("6-K", datetime(2026, 12, 21))],                      # el mismo día de la venta: ya lo vio
           "EXE": [_fl("8-K", datetime(2026, 12, 23), "5.02,9.01"),          # directorio → NO despierta
                   _fl("8-K", datetime(2026, 12, 24), "7.01,9.01"),          # Reg FD → NO
                   _fl("8-K", datetime(2026, 12, 26), "2.02,9.01"),          # resultados → SÍ
                   _fl("10-Q", datetime(2026, 12, 10)),                      # fuera del lookback de 7 días
                   _fl("4", datetime(2026, 12, 27))]}                        # insider → NO
    m = motivos_despertar(v, filings_fn=lambda t: fls[t], hoy=HOY)
    assert m == ["ERO (vendida el 2026-12-21): 6-K del 2026-12-22 — ¿se cumple tu condición para reconsiderarla?",
                 "EXE (vendida el 2026-12-02): 8-K del 2026-12-26 ítems 2.02,9.01 — ¿se cumple tu condición para "
                 "reconsiderarla?"]


def test_un_fallo_de_edgar_no_tumba_el_resto():
    v = [Vendida("A", "2026-12-01", 1.0), Vendida("B", "2026-12-01", 1.0)]

    def _f(t):
        if t == "A":
            raise RuntimeError("EDGAR caído")
        return [_fl("10-Q", datetime(2026, 12, 27))]
    assert [x.split(" ")[0] for x in motivos_despertar(v, filings_fn=_f, hoy=HOY)] == ["B"]


def test_packet_trae_condicion_precio_y_novedades_desde_la_venta():
    v = [Vendida("ERO", "2026-12-21", 20.64, condicion="si SEMAS autoriza Tucumã", fecha_limite="2027-12-21"),
         Vendida("EME", "2026-12-17", 678.49)]
    ficha = NS(estado="VIGENTE", latido=NS(precio=19.9, zona="RECORTE"), nombre="Ero Copper")
    pedidos = []

    def _nov(stubs):
        pedidos.append({t: s.fecha_deep for t, s in stubs.items()})
        return {"ERO": ["2026-12-21 Update on the Tucumã Operation"]}
    out = para_packet(v, {"ERO": ficha}, novedades_fn=_nov, precios={"EME": 700.0})
    assert pedidos == [{"ERO": "2026-12-21", "EME": "2026-12-17"}]        # el corte de las novedades = la venta
    txt = "\n".join(render_vendidas(out))
    assert "ERO vendida el 2026-12-21 a $20.64 · hoy $19.90 (-3.6%) · ficha VIGENTE/RECORTE" in txt
    assert "tu condición al vender: «si SEMAS autoriza Tucumã» (hasta 2027-12-21)" in txt
    assert "Update on the Tucumã Operation" in txt
    assert "EME vendida el 2026-12-17 a $678.49 · hoy $700.00 (+3.2%) · sin ficha" in txt
    assert render_vendidas([]) == []


def test_runner_pone_la_seccion_en_el_packet(tmp_path, monkeypatch):
    from backend.agentes import ficha_store
    from backend.agentes.base import Agente
    from backend.agentes.ledger_decisiones import LedgerDecisiones
    from backend.agentes.orquestador_decision import OrquestadorDecision
    from backend.agentes.pm import PM
    from backend.agentes.runner_semanal import RunnerSemanal
    from tests.test_packet_pm import _ficha
    from tests.test_runner_semanal import F, ScriptedLLM, _StubResearch, _ips, _research_con

    monkeypatch.setattr(ficha_store.StoreFichas, "todos", lambda self: {"MP": _ficha("MP", 50.0)})
    llamadas = []

    def _rc(eventos, fichas, tenencias, precios):
        llamadas.append((sorted(fichas), sorted(tenencias), precios))
        return [Vendida("ERO", "2026-12-21", 20.64, condicion="si SEMAS autoriza Tucumã")]
    pm = PM(Agente("pm", "pm_v1", "claude-opus-5-5", cliente=ScriptedLLM([])), _ips())
    decision = OrquestadorDecision(_ips(), LedgerDecisiones(path=tmp_path / "ld.jsonl"))
    runner = RunnerSemanal(research=_StubResearch(_research_con()), pm=pm, decision=decision, alertas_path=None,
                           reconsideracion_fn=_rc)
    out = runner._packet_txt({"MP": 0.06}, 0.94, 100_000.0, "memo", F, precios={"ERO": 19.9})
    assert llamadas == [(["MP"], ["MP"], {"ERO": 19.9})]
    assert "VENDIDAS — ¿REABRIR?" in out and "si SEMAS autoriza Tucumã" in out
