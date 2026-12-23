"""Operador 2026-12-23: piso de market cap $150M→$50M + carril MICRO (<$300M → cap 5%, espejo de gigantes 10%) +
"si no se puede comprar ni la analicemos" (el goteo/solicitar descartan lo que está fuera de banda). Incluye el bug
del orquestador: un gigante era SIEMPRE inadmisible aunque `gigantes_comprables: true` (r6 #6 solo tocó ips.py)."""
from types import SimpleNamespace

from backend.agentes import goteo as gt
from backend.agentes.ips import IPS, ContextoTicker, fuera_de_banda, tope_por_tamano
from backend.agentes.ledger_decisiones import LedgerDecisiones
from backend.agentes.orquestador_decision import OrquestadorDecision
from backend.agentes.research_queue import ResearchQueue
from backend.agentes.schemas import AgentMeta, Falsador, PMAccion, PMDecision

_CFG = {"peso_max_nombre": 0.20, "market_cap_min_usd": 50e6, "market_cap_max_usd": 60e9,
        "gigantes_comprables": True, "peso_max_gigante": 0.10, "micro_cap_usd": 300e6, "peso_max_micro": 0.05}


# --------------------------------------------------------------------------- reglas puras

def test_tope_por_tamano_tres_carriles():
    assert tope_por_tamano(120e6, _CFG) == (0.05, "micro")
    assert tope_por_tamano(5e9, _CFG) == (0.20, "")
    assert tope_por_tamano(200e9, _CFG) == (0.10, "gigante")
    assert tope_por_tamano(None, _CFG) == (0.20, "")              # sin dato → el general (no inventa)
    assert tope_por_tamano(300e6, _CFG) == (0.20, "")             # el umbral micro es estricto (<)


def test_sin_config_micro_no_hay_carril_micro():
    cfg = {k: v for k, v in _CFG.items() if k not in ("micro_cap_usd", "peso_max_micro")}
    assert tope_por_tamano(60e6, cfg) == (0.20, "")


def test_fuera_de_banda():
    assert fuera_de_banda(30e6, _CFG)                             # bajo el piso de $50M
    assert not fuera_de_banda(60e6, _CFG)
    assert not fuera_de_banda(200e9, _CFG)                        # gigante con carril ON → admisible
    assert fuera_de_banda(200e9, {**_CFG, "gigantes_comprables": False})
    assert not fuera_de_banda(None, _CFG)


def test_config_viva_tiene_piso_50m_y_carril_micro():
    cfg = IPS.cargar().cfg
    assert float(cfg["market_cap_min_usd"]) == 50e6
    assert float(cfg["micro_cap_usd"]) == 300e6 and float(cfg["peso_max_micro"]) == 0.05


def test_ips_validar_marca_micro_sobre_5pct():
    ips = IPS(_CFG)
    viol = ips.validar({"WATR.L": 0.08}, {"WATR.L": ContextoTicker(market_cap=60e6)}, caja=0.92)
    assert any(v.regla == "peso_max_nombre" and "micro" in v.detalle for v in viol)
    assert not ips.validar({"WATR.L": 0.05}, {"WATR.L": ContextoTicker(market_cap=60e6)}, caja=0.95)


# --------------------------------------------------------------------------- orquestador de decisión

def _orq(tmp_path):
    cfg = {**_CFG, "max_posiciones": 12, "max_por_sector": 1.0, "max_por_cuello": 1.0, "caja_min": 0.0,
           "caja_max": 1.0, "max_ops_semana": 9, "adv_min_usd": 0}
    return OrquestadorDecision(IPS(cfg), LedgerDecisiones(path=tmp_path / "ld.jsonl"))


def _decision(ticker, peso):
    a = PMAccion(ticker=ticker, accion="comprar", peso_objetivo=peso, conviccion_0_1=0.7, por_que_ese_tamano="x",
                 tesis="t", falsador=Falsador(afirmacion="a", fecha_limite="2027-01-01", que_lo_mataria="b"),
                 que_me_haria_vender="c")
    return PMDecision(meta=AgentMeta(agent="pm", prompt_version="pm_v1", model="claude-opus-5-5"),
                      acciones=[a], operar_ahora=True, respuestas_flags=[], razon_timing="evento")


def test_orquestador_recorta_micro_a_5pct(tmp_path):
    res = _orq(tmp_path).procesar(_decision("ITECH.ST", 0.12), cartera_actual={}, caja_actual=1.0,
                                  contexto={"ITECH.ST": ContextoTicker(sector="x", market_cap=84e6)}, ciclo="c")
    assert res.pesos_finales.get("ITECH.ST") == 0.05
    assert any("cap por tamaño (micro" in a for a in res.alertas)


def test_orquestador_gigante_comprable_entra_al_10pct(tmp_path):
    # antes: _inadmisible tiraba TODO gigante ("inadmisible (market cap/ADV)") aunque el carril estuviera ON
    res = _orq(tmp_path).procesar(_decision("MU", 0.15), cartera_actual={}, caja_actual=1.0,
                                  contexto={"MU": ContextoTicker(sector="semis", market_cap=150e9)}, ciclo="c")
    assert res.pesos_finales.get("MU") == 0.10
    assert not any("inadmisible" in a for a in res.alertas)


def test_orquestador_bajo_el_piso_no_abre(tmp_path):
    res = _orq(tmp_path).procesar(_decision("SCE.DE", 0.03), cartera_actual={}, caja_actual=1.0,
                                  contexto={"SCE.DE": ContextoTicker(sector="x", market_cap=26e6)}, ciclo="c")
    assert "SCE.DE" not in res.pesos_finales
    assert any("inadmisible" in a for a in res.alertas)


# --------------------------------------------------------------------------- no se analiza lo que no se compra

def test_no_comprable_fn_exime_posiciones_y_sin_dato():
    mc = {"SCE.DE": 26e6, "VLX.L": 1.2e9, "HELD": 20e6}
    f = gt.no_comprable_fn(cfg=_CFG, posiciones={"HELD"}, mcap_fn=lambda tk: mc.get(tk))
    assert "fuera de la banda" in f("SCE.DE")
    assert f("VLX.L") is None
    assert f("HELD") is None                                      # posición: hay que poder revisarla
    assert f("SNG.DE") is None                                    # sin market cap → no se descarta


def test_goteo_descarta_no_comprables_sin_gastar_deep(tmp_path):
    q = ResearchQueue(tmp_path / "q.json")
    q.encolar("SCE.DE", origen="OPERADOR", prioridad="P2")
    q.encolar("VLX.L", origen="OPERADOR", prioridad="P2")
    q.encolar("MRO.L", origen="OPERADOR", prioridad="P2")
    mc = {"SCE.DE": 26e6, "VLX.L": 1.2e9, "MRO.L": 10e9}
    f = gt.no_comprable_fn(cfg=_CFG, posiciones=set(), mcap_fn=lambda tk: mc.get(tk))
    elegidos = gt.seleccionar(q, {}, max_n=2, no_comprable=f)
    assert [r.ticker for r in elegidos] == ["VLX.L", "MRO.L"]     # SCE no ocupa un lugar del cupo
    sce = next(r for r in q._reqs if r.ticker == "SCE.DE")
    assert sce.estado == "DESCARTADO" and "no_comprable" in sce.resultado


def test_solicitar_no_encola_fuera_de_banda(tmp_path, monkeypatch, capsys):
    import backend.agentes.research_queue as rq
    import ops.poller
    import ops.solicitar as sol
    monkeypatch.setattr(ops.poller, "_posiciones", lambda: set())
    monkeypatch.setattr(gt, "no_comprable_fn",
                        lambda **kw: (lambda tk: "market cap $26M fuera de la banda" if tk == "SCE.DE" else None))
    q = ResearchQueue(tmp_path / "q.json")
    monkeypatch.setattr(rq, "ResearchQueue", lambda *a, **k: q)
    monkeypatch.setattr(sol, "ResearchQueue", lambda *a, **k: q)
    monkeypatch.setattr("sys.argv", ["x", "watch", "SCE.DE"])
    assert sol.main() == 2 and q.pendientes() == []
    assert "NO encolado SCE.DE" in capsys.readouterr().out
