"""Novedades POSTERIORES al deep (auditoría tanda 2, IA1 P1.1 — caso ERO/Tucumã): canal informativo PM+Auditor."""
from datetime import date, datetime
from types import SimpleNamespace as NS

from backend.agentes.novedades_post_deep import novedades_post_deep


def _f(fecha_deep="2026-12-21", conocido_hasta="2026-03-30", nombre="Ero Copper"):
    return NS(fecha_deep=fecha_deep, conocido_hasta=conocido_hasta, nombre=nombre, estado="VIGENTE")


def _n(titulo, dt, categoria=None):
    return NS(titulo=titulo, publicado=dt, categoria=categoria, url="u")


def _fl(tipo, dt, items=""):
    return NS(tipo=tipo, fecha=dt, items=items)


def test_ero_el_comunicado_del_mismo_dia_del_corte_entra_y_el_ruido_no():
    """El comunicado salió 11:00 del 21-12 y el deep cerró 12:00 del mismo día → por FECHA se incluye. El
    clasificador de keywords lo dejaba afuera (categoria=None): acá NO se exige categoría."""
    news = [_n("Update on the Tucumã Operation", datetime(2026, 12, 21, 11, 0)),
            _n("ERO Jan 2027 45.000 put (ERO270115P00045000) Stock Price, News, Quote & History", datetime(2026, 12, 21, 9)),
            _n("Ero Copper (NYSE:ERO) Stock Gets Downgrade from Wall Street Zen - MarketBeat", datetime(2026, 12, 21, 6)),
            _n("(ERO) Strategic Investment Guide (ERO:CA) - Stock Traders Daily", datetime(2026, 12, 21, 1)),
            _n("Ero Copper Q3 results", datetime(2026, 11, 5))]                        # anterior al corte → digerido
    out = novedades_post_deep({"ero": _f()}, news_fn=lambda t, n: news,
                              filings_fn=lambda t: [_fl("6-K", datetime(2026, 12, 21)), _fl("4", datetime(2026, 12, 21)),
                                                    _fl("6-K", datetime(2026, 11, 5))])
    assert list(out) == ["ERO"]
    txt = "\n".join(out["ERO"])
    assert "Update on the Tucumã Operation" in txt
    assert "2026-12-21 filing 6-K" in txt and "filing 4" not in txt and "2026-11-05" not in txt
    assert "put" not in txt and "Wall Street Zen" not in txt and "Strategic Investment Guide" not in txt


def test_sin_novedades_no_aparece_y_tope_de_titulares():
    news = [_n(f"Contract news {i}", datetime(2026, 12, 22, i)) for i in range(9)]
    out = novedades_post_deep({"A": _f(), "B": _f()}, news_fn=lambda t, n: news if t == "A" else [],
                              filings_fn=lambda t: [], max_titulares=3)
    assert list(out) == ["A"] and len(out["A"]) == 3
    assert out["A"][0].startswith("2026-12-22 Contract news 8")                         # lo más nuevo primero


def test_titulares_duplicados_entre_feeds_se_muestran_una_vez():
    news = [_n("Update on the Tucumã Operation", datetime(2026, 12, 21, 11)),
            _n("Update on the Tucumã Operation", datetime(2026, 12, 21, 11, 5))]
    out = novedades_post_deep({"ERO": _f()}, news_fn=lambda t, n: news, filings_fn=lambda t: [])
    assert len(out["ERO"]) == 1


def test_un_fallo_de_red_no_tumba_el_resto():
    def _news(t, n):
        if t == "A":
            raise RuntimeError("rss caído")
        return [_n("Hecho relevante", datetime(2026, 12, 22))]
    out = novedades_post_deep({"A": _f(), "B": _f()}, news_fn=_news,
                              filings_fn=lambda t: (_ for _ in ()).throw(RuntimeError("edgar caído")))
    assert list(out) == ["B"]


def test_packet_y_render_muestran_la_seccion():
    from backend.agentes.packet_pm import construir_packet, render_packet
    pack = construir_packet(fichas={}, posiciones={}, caja_pct=1.0, equity=100000.0, as_of=date(2026, 12, 21),
                            novedades={"ero": ["2026-12-21 Update on the Tucumã Operation"], "X": []})
    assert pack.novedades == {"ERO": ["2026-12-21 Update on the Tucumã Operation"]}
    txt = render_packet(pack)
    assert "NOVEDADES POSTERIORES AL DEEP" in txt and "Update on the Tucumã Operation" in txt
    assert "NOVEDADES POSTERIORES" not in render_packet(construir_packet(fichas={}, posiciones={}, caja_pct=1.0,
                                                                         equity=1.0, as_of=date(2026, 12, 21)))


def test_auditor_ve_las_novedades_en_la_linea_de_la_accion():
    from backend.agentes.auditor import _render_decision
    from tests.test_orquestador_decision import _accion, _decision
    txt = _render_decision(_decision([_accion("ERO", 0.0, "vender")]),
                           {"ERO": {"novedades": ["2026-12-21 Update on the Tucumã Operation"]}})
    assert "NOVEDADES post-deep" in txt and "Tucumã" in txt


def test_runner_pide_novedades_de_tenencias_y_vigentes_y_las_pone_en_el_packet(tmp_path, monkeypatch):
    """El runner llama a `novedades_fn` con tenencias + fichas VIGENTES (no con lo que no puede operar) y el texto
    del packet trae la sección; además quedan guardadas para la traza del Auditor."""
    from backend.agentes import ficha_store
    from backend.agentes.base import Agente
    from backend.agentes.ledger_decisiones import LedgerDecisiones
    from backend.agentes.orquestador_decision import OrquestadorDecision
    from backend.agentes.pm import PM
    from backend.agentes.runner_semanal import RunnerSemanal
    from tests.test_packet_pm import _ficha
    from tests.test_runner_semanal import F, ScriptedLLM, _StubResearch, _ips, _research_con

    held, vig, rev = _ficha("MP", 50.0), _ficha("OKLO", 18.0), _ficha("ICHR", 30.0)
    rev.estado = "EN_REVISION"
    monkeypatch.setattr(ficha_store.StoreFichas, "todos", lambda self: {"MP": held, "OKLO": vig, "ICHR": rev})
    pedidos = []

    def _nov(fichas):
        pedidos.append(sorted(fichas))
        return {"MP": ["2026-12-21 filing 8-K ítems 1.01"]}

    pm = PM(Agente("pm", "pm_v1", "claude-opus-5-5", cliente=ScriptedLLM([])), _ips())
    decision = OrquestadorDecision(_ips(), LedgerDecisiones(path=tmp_path / "ld.jsonl"))
    runner = RunnerSemanal(research=_StubResearch(_research_con()), pm=pm, decision=decision, alertas_path=None,
                           novedades_fn=_nov)
    out = runner._packet_txt({"MP": 0.06}, 0.94, 100_000.0, "memo", F)
    assert pedidos == [["MP", "OKLO"]]                     # ICHR EN_REVISION no es operable hoy → no se pide
    assert "NOVEDADES POSTERIORES AL DEEP" in out and "filing 8-K ítems 1.01" in out
    assert runner._novedades == {"MP": ["2026-12-21 filing 8-K ítems 1.01"]}


def test_filings_con_tope_y_aviso_del_resto():
    fls = [_fl("8-K", datetime(2026, 12, d)) for d in range(1, 11)]
    out = novedades_post_deep({"A": _f(fecha_deep="2026-11-01", conocido_hasta="2026-09-30")},
                              news_fn=lambda t, n: [], filings_fn=lambda t: fls, max_filings=3)
    assert out["A"][:3] == ["2026-12-10 filing 8-K", "2026-12-09 filing 8-K", "2026-12-08 filing 8-K"]
    assert out["A"][3] == "(+7 filings más desde 2026-11-01)"
