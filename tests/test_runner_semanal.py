"""Tests del runner semanal (v2 Fase 4, doc 55) — cablea research→PM→decisión→paper. Sin API."""
from datetime import date

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from backend.agentes.base import Agente, FakeUsage, ScriptedLLM, resp_tool
from backend.agentes.ips import IPS, ContextoTicker
from backend.agentes.ledger_decisiones import LedgerDecisiones
from backend.agentes.orquestador import DecisionOrq, ResultadoSemana
from backend.agentes.orquestador_decision import OrquestadorDecision
from backend.agentes.pm import PM
from backend.agentes.runner_semanal import RunnerSemanal
from backend.agentes.schemas import (
    AgentMeta,
    Dossier,
    Escenario,
    Falsador,
    TriageDecision,
    VerificationReport,
)
from backend.ledger import core
from backend.ledger.models import crear_tablas

F = date(2026, 10, 27)
_U = FakeUsage(input_tokens=500, output_tokens=100)


def _ips():
    return IPS({"max_posiciones": 12, "peso_max_nombre": 0.20, "max_por_sector": 0.30, "max_por_cuello": 0.35,
                "caja_min": 0.0, "caja_max": 1.0, "max_ops_semana": 9, "market_cap_min_usd": 150e6,
                "market_cap_max_usd": 60e9, "adv_min_usd": 3e6, "cap_flag_supervivencia": 0.04})


def _esc():
    return Escenario(tesis="t", supuestos=["a"], contraste_con_calculadoras="c")


def _dossier(ticker="OKLO"):
    return Dossier(meta=AgentMeta(agent="analista", prompt_version="v1", model="claude-opus-5-5"),
                   ticker=ticker, negocio_y_posicion_cuello="SMR", valuacion_que_exige_el_precio="v",
                   bull=_esc(), bear=_esc(),
                   falsador=Falsador(afirmacion="a", fecha_limite="2027-01-01", que_lo_mataria="b"),
                   conviccion_0_1=0.7)


def _verif(ticker="OKLO", veredicto="pass"):
    return VerificationReport(meta=AgentMeta(agent="verificador", prompt_version="v1", model="claude-sonnet-5-5"),
                              ticker=ticker, veredicto=veredicto)


def _research_con(ticker="OKLO", hash_="h1", veredicto="pass"):
    td = TriageDecision(meta=AgentMeta(agent="triage", prompt_version="v1", model="claude-haiku-5-5"),
                        ticker=ticker, prioridad_0_3=3, incertidumbre_0_1=0.5, research_profundo=True, motivo="x")
    dec = DecisionOrq(ticker=ticker, accion="analizado", triage=td, dossier=_dossier(ticker),
                      verif=_verif(ticker, veredicto), hash=hash_)
    return ResultadoSemana(memo=None, decisiones=[dec])


class _StubResearch:
    def __init__(self, resultado):
        self._r = resultado

    def correr_semana(self, candidatos, *, memo_macro=None, hoy=None, cupo_cobertura=0, bootstrap=False,
                      **kw):   # acepta los filtros del embudo (invertible_fn, cupo_forzados, gigante_barato_fn…)
        return self._r


def _decision_payload(acciones, operar=True):
    return {"acciones": acciones, "respuestas_flags": [], "operar_ahora": operar, "razon_timing": "evento"}


def _accion(ticker="OKLO", peso=0.1):
    return {"ticker": ticker, "accion": "comprar", "peso_objetivo": peso, "conviccion_0_1": 0.7,
            "por_que_ese_tamano": "x", "tesis": "SMRs",
            "falsador": {"afirmacion": "a", "fecha_limite": "2027-01-01", "que_lo_mataria": "b"},
            "que_me_haria_vender": "c"}


@pytest.fixture
def sesion():
    engine = create_engine("sqlite:///:memory:", future=True)
    crear_tablas(engine)
    with Session(engine, future=True) as s:
        core.depositar(s, 100_000.0, date(2026, 1, 1))
        yield s


def test_ciclo_completo_compra_y_registra(tmp_path, sesion):
    pm = PM(Agente("pm", "pm_v1", "claude-opus-5-5",
                   cliente=ScriptedLLM([resp_tool("emitir_decision", _decision_payload([_accion()]), _U)])), _ips())
    decision = OrquestadorDecision(_ips(), LedgerDecisiones(path=tmp_path / "ld.jsonl"))
    runner = RunnerSemanal(research=_StubResearch(_research_con()), pm=pm, decision=decision, alertas_path=None)

    res = runner.correr([], session=sesion, precios={"OKLO": 50.0},
                        contexto={"OKLO": ContextoTicker(sector="energia", cuello="smr",
                                                         market_cap=5e9, adv_usd=10e6)},
                        hoy=F, ciclo="2026-10-27")

    assert res.dossiers_considerados == ["OKLO"]
    assert res.resultado_decision.clip == "none" and res.resultado_decision.no_action is False
    assert res.paper.fills == [{"ticker": "OKLO", "lado": "buy", "shares": 200, "precio": 50.0}]
    # el ledger de decisiones registró con el hash del dossier
    ds = decision.ledger.decisiones()
    assert len(ds) == 1 and ds[0].dossier_hash == "h1" and ds[0].ciclo == "2026-10-27"
    # la posición quedó en el ledger fiel
    assert core.proyectar(sesion, {"OKLO": 50.0})["posiciones"]["OKLO"].shares == 200
    assert "insuficiente" in res.hit_rate_resumen


def test_sombra_p1_opt_in_registra_sin_tocar_autoridad(tmp_path, sesion, monkeypatch):
    # la perilla ON corre la pasada en sombra y escribe el log; NO cambia la decisión (mismo fill que sin sombra).
    import backend.agentes.shadow_log as sl
    spath = tmp_path / "shadow_p1.jsonl"
    monkeypatch.setattr(sl, "_PATH", spath)
    pm = PM(Agente("pm", "pm_v1", "claude-opus-5-5",
                   cliente=ScriptedLLM([resp_tool("emitir_decision", _decision_payload([_accion()]), _U)])), _ips())
    decision = OrquestadorDecision(_ips(), LedgerDecisiones(path=tmp_path / "ld.jsonl"))
    runner = RunnerSemanal(research=_StubResearch(_research_con()), pm=pm, decision=decision, alertas_path=None,
                           sombra_p1_on=True)
    res = runner.correr([], session=sesion, precios={"OKLO": 50.0},
                        contexto={"OKLO": ContextoTicker(sector="energia", cuello="smr", market_cap=5e9, adv_usd=10e6)},
                        hoy=F, ciclo="2026-10-27")
    import json
    recs = [json.loads(l) for l in spath.read_text().splitlines()]
    assert any(r["ticker"] == "OKLO" for r in recs)                      # se registró la sombra
    assert res.paper.fills == [{"ticker": "OKLO", "lado": "buy", "shares": 200, "precio": 50.0}]  # autoridad intacta


def test_sombra_p1_off_por_default_no_escribe(tmp_path, sesion, monkeypatch):
    import backend.agentes.shadow_log as sl
    spath = tmp_path / "shadow_p1.jsonl"
    monkeypatch.setattr(sl, "_PATH", spath)
    pm = PM(Agente("pm", "pm_v1", "claude-opus-5-5",
                   cliente=ScriptedLLM([resp_tool("emitir_decision", _decision_payload([_accion()]), _U)])), _ips())
    decision = OrquestadorDecision(_ips(), LedgerDecisiones(path=tmp_path / "ld.jsonl"))
    runner = RunnerSemanal(research=_StubResearch(_research_con()), pm=pm, decision=decision, alertas_path=None)
    runner.correr([], session=sesion, precios={"OKLO": 50.0},
                  contexto={"OKLO": ContextoTicker(sector="energia", cuello="smr", market_cap=5e9, adv_usd=10e6)},
                  hoy=F, ciclo="2026-10-27")
    assert not spath.exists()                                            # perilla off → ni toca el log


def test_p0b_persiste_ficha_dentro_de_correr_antes_del_gate(tmp_path, sesion, monkeypatch):
    # P0-B (triangulación núcleo): la ficha de la empresa recién investigada se persiste DENTRO de correr(), ANTES
    # de que el PM/gate decidan — antes se escribía después → el candado leía la ficha del ciclo anterior.
    import backend.agentes.ficha_store as fs
    monkeypatch.setattr(fs, "_FICHAS_PATH", tmp_path / "fichas.json")
    # datos_fn simula el pack (acciones/precio/conocido_hasta) para que la ficha se pueda escribir.
    datos = {"acciones": 100e6, "deuda_neta": 0.0, "precio": 50.0, "conocido_hasta": "2026-10-20"}
    pm = PM(Agente("pm", "pm_v1", "claude-opus-5-5",
                   cliente=ScriptedLLM([resp_tool("emitir_decision", _decision_payload([_accion()]), _U)])), _ips())
    decision = OrquestadorDecision(_ips(), LedgerDecisiones(path=tmp_path / "ld.jsonl"))
    runner = RunnerSemanal(research=_StubResearch(_research_con()), pm=pm, decision=decision, alertas_path=None,
                           datos_fn=lambda tk, *, as_of: datos)
    runner.correr([], session=sesion, precios={"OKLO": 50.0},
                  contexto={"OKLO": ContextoTicker(sector="energia", cuello="smr", market_cap=5e9, adv_usd=10e6)},
                  hoy=F, ciclo="2026-10-27")
    # la ficha del nombre investigado quedó escrita en el store (durante correr), con el conocido_hasta del pack.
    f = fs.StoreFichas(tmp_path / "fichas.json").get("OKLO")
    assert f is not None and f.conocido_hasta == "2026-10-20"


def test_pm_sin_accion_no_opera(tmp_path, sesion):
    pm = PM(Agente("pm", "pm_v1", "claude-opus-5-5",
                   cliente=ScriptedLLM([resp_tool("emitir_decision", _decision_payload([], operar=False), _U)])),
            _ips())
    decision = OrquestadorDecision(_ips(), LedgerDecisiones(path=tmp_path / "ld.jsonl"))
    runner = RunnerSemanal(research=_StubResearch(_research_con()), pm=pm, decision=decision, alertas_path=None)

    res = runner.correr([], session=sesion, precios={"OKLO": 50.0},
                        contexto={"OKLO": ContextoTicker(sector="energia")}, hoy=F)
    assert res.paper.fills == [] and decision.ledger.decisiones() == []
    assert core.proyectar(sesion, {"OKLO": 50.0})["posiciones"] == {}


def test_solo_pm_usa_cache_sin_comite(tmp_path, sesion, monkeypatch):
    # DESPERTAR (r10 P0-3 / doc 85): solo_pm=True NO corre el comité; el PM decide sobre las fichas VIGENTES
    # con los dossiers del CACHE. Si el runner intentara correr el comité, el stub revienta.
    import backend.agentes.ficha_store as fs
    from backend.agentes.orquestador import _Entrada

    class _FakeFicha:
        def __init__(self, ticker, estado):
            self.ticker, self.estado = ticker, estado

    class _FakeStore:
        def __init__(self, *a, **k):
            pass

        def todos(self):
            return {"OKLO": _FakeFicha("OKLO", "VIGENTE")}

    monkeypatch.setattr(fs, "StoreFichas", _FakeStore)

    class _CacheStub:
        def todos(self):
            return {"OKLO": _Entrada(hash="h9", fecha=F, dossier=_dossier(), verif=_verif())}

    class _ResearchSoloPM:
        cache = _CacheStub()

        def correr_semana(self, *a, **k):
            raise AssertionError("solo_pm NO debe correr el comité")

    pm = PM(Agente("pm", "pm_v1", "claude-opus-5-5",
                   cliente=ScriptedLLM([resp_tool("emitir_decision", _decision_payload([_accion()]), _U)])), _ips())
    decision = OrquestadorDecision(_ips(), LedgerDecisiones(path=tmp_path / "ld.jsonl"))
    runner = RunnerSemanal(research=_ResearchSoloPM(), pm=pm, decision=decision, alertas_path=None)

    res = runner.correr([], session=sesion, precios={"OKLO": 50.0},
                        contexto={"OKLO": ContextoTicker(sector="energia", cuello="smr",
                                                         market_cap=5e9, adv_usd=10e6)},
                        hoy=F, ciclo="c", solo_pm=True)
    # el PM vio el dossier del CACHE (no del comité) y la compra se registró con SU hash
    assert res.dossiers_considerados == ["OKLO"]
    ds = decision.ledger.decisiones()
    assert len(ds) == 1 and ds[0].dossier_hash == "h9"


def test_r2_alertas_se_persisten(tmp_path, sesion):
    # el PM compra un nombre INADMISIBLE (market cap > 60B) → el gate no lo abre y genera alerta → se persiste
    pm = PM(Agente("pm", "pm_v1", "claude-opus-5-5",
                   cliente=ScriptedLLM([resp_tool("emitir_decision", _decision_payload([_accion()]), _U)])), _ips())
    decision = OrquestadorDecision(_ips(), LedgerDecisiones(path=tmp_path / "ld.jsonl"))
    ruta = tmp_path / "alertas.json"
    runner = RunnerSemanal(research=_StubResearch(_research_con()), pm=pm, decision=decision, alertas_path=ruta)
    runner.correr([], session=sesion, precios={"OKLO": 50.0},
                  contexto={"OKLO": ContextoTicker(sector="energia", cuello="smr", market_cap=70e9, adv_usd=10e6)},
                  hoy=F, ciclo="c")
    assert ruta.exists() and "inadmisible" in ruta.read_text(encoding="utf-8")


def test_fix0_packet_falla_fuerte_no_mudo(tmp_path, sesion, monkeypatch, caplog):
    """Fix 0 (spec Parte C §0): si armar el PM Decision Packet falla, NO se traga el error en silencio —
    loguea ERROR con traceback (antes el PM decidía ciego y nadie se enteraba). Igual devuelve "" para no
    tumbar el ciclo."""
    import logging

    from backend.agentes import ficha_store, packet_pm

    pm = PM(Agente("pm", "pm_v1", "claude-opus-5-5", cliente=ScriptedLLM([])), _ips())
    decision = OrquestadorDecision(_ips(), LedgerDecisiones(path=tmp_path / "ld.jsonl"))
    runner = RunnerSemanal(research=_StubResearch(_research_con()), pm=pm, decision=decision, alertas_path=None)
    monkeypatch.setattr(ficha_store.StoreFichas, "todos", lambda self: ["ficha-no-vacia"])

    def _boom(**kw):
        raise RuntimeError("boom de prueba")

    monkeypatch.setattr(packet_pm, "construir_packet", _boom)
    with caplog.at_level(logging.ERROR):
        out = runner._packet_txt({"OKLO": 0.1}, 0.9, 100_000.0, "memo", F)
    assert out == ""                                              # no tumba el ciclo
    assert any("SIN memoria ni fichas" in r.message for r in caplog.records)   # pero NO en silencio
