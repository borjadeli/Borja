"""Tests de los chequeos de cartera del Auditor (v2 doc 70 D3). Puros, sin API."""
from backend.agentes.auditoria_cartera import (exposicion_ponderada, exposicion_por_factor, factores_excedidos,
                                               perdida_por_shock, render_para_auditor, tesis_cambiada)


def test_exposicion_ponderada_con_cargas():
    # F4 (doc 83 §3): Exposure_f = Σ w·s. carga plena (1.0) pesa todo; secundaria (0.5) la mitad.
    pesos = {"OKLO": 0.12, "NBIS": 0.20, "MP": 0.10}
    cargas = {"OKLO": {"ai_datacenter_capex": 1.0}, "NBIS": {"ai_datacenter_capex": 0.5},
              "MP": {"politica_industrial_us": 1.0, "ai_datacenter_capex": 0.5}}
    exp = exposicion_ponderada(pesos, cargas)
    assert abs(exp["ai_datacenter_capex"] - (0.12 + 0.10 + 0.05)) < 1e-9     # 0.12 + 0.20×0.5 + 0.10×0.5 = 0.27
    assert abs(exp["politica_industrial_us"] - 0.10) < 1e-9


def test_factores_excedidos_y_cap():
    pesos = {"OKLO": 0.20, "NBIS": 0.20}
    cargas = {"OKLO": {"ai_datacenter_capex": 1.0}, "NBIS": {"ai_datacenter_capex": 1.0}}
    over, holg = factores_excedidos(pesos, cargas, cap=0.30)                 # 0.40 > 0.30
    assert "ai_datacenter_capex" in over and holg[0].regla == "max_por_factor"
    assert factores_excedidos(pesos, cargas, cap=0.50)[0] == set()          # 0.40 < 0.50 → nada


def test_perdida_por_shock():
    # dos nombres con el mismo tag pueden perder distinto (20% vs 65%) — el shock lo distingue, el tag no
    pesos = {"OKLO": 0.10, "MP": 0.10}
    perdidas = {"OKLO": {"capex_ia": 0.65}, "MP": {"capex_ia": 0.20}}
    assert abs(perdida_por_shock(pesos, perdidas, "capex_ia") - (0.10 * 0.65 + 0.10 * 0.20)) < 1e-9


def test_exposicion_por_factor_detecta_concentracion_oculta():
    pesos = {"OKLO": 0.1, "SMR": 0.1, "NNE": 0.1, "MP": 0.1}   # 3 del mismo cuello nuclear
    factores = {"OKLO": ["cuello:SMR"], "SMR": ["cuello:SMR"], "NNE": ["cuello:SMR"],
                "MP": ["cuello:tierras_raras"]}
    exp = exposicion_por_factor(pesos, factores, umbral=0.25)
    assert len(exp) == 1 and exp[0].factor == "cuello:SMR" and abs(exp[0].peso - 0.3) < 1e-9
    assert set(exp[0].tickers) == {"OKLO", "SMR", "NNE"}


def test_exposicion_ignora_bajo_umbral():
    pesos = {"A": 0.1, "B": 0.1}
    factores = {"A": ["f1"], "B": ["f2"]}
    assert exposicion_por_factor(pesos, factores, umbral=0.30) == []


class _Dec:
    def __init__(self, ticker, accion, tesis, ts):
        self.ticker, self.accion, self.tesis = ticker, accion, tesis
        from datetime import datetime
        self.ts = datetime.fromisoformat(ts)


class _Ledger:
    def __init__(self, decs): self._d = decs
    def decisiones(self): return self._d


def test_tesis_cambiada_detecta_el_switch():
    led = _Ledger([
        _Dec("OKLO", "comprar", "opción regulatoria sobre SMR para data centers", "2026-10-01T00:00:00"),
        _Dec("OKLO", "mantener", "ahora el valor está en el negocio de isótopos", "2026-11-01T00:00:00"),
    ])
    out = tesis_cambiada(led, {"OKLO"})
    assert len(out) == 1 and out[0]["ticker"] == "OKLO"
    assert "isótopos" in out[0]["tesis_actual"]


def test_tesis_estable_no_se_marca():
    led = _Ledger([
        _Dec("OKLO", "comprar", "misma tesis", "2026-10-01T00:00:00"),
        _Dec("OKLO", "mantener", "misma tesis", "2026-11-01T00:00:00"),
    ])
    assert tesis_cambiada(led, {"OKLO"}) == []


def test_render_para_auditor():
    from backend.agentes.auditoria_cartera import ExposicionFactor
    txt = render_para_auditor([ExposicionFactor("cuello:SMR", 0.3, ["OKLO", "SMR"])],
                              [{"ticker": "X", "tesis_entrada": "a", "tesis_actual": "b"}])
    assert "cuello:SMR" in txt and "TESIS CAMBIADA" in txt


# --------------------------------------------------------------------------- D3 (doc 95 §3)

def test_mapa_exposicion_con_tickers_y_intensidad():
    from backend.agentes.auditoria_cartera import mapa_exposicion
    pesos = {"OKLO": 0.12, "NBIS": 0.20, "MP": 0.10}
    cargas = {"OKLO": {"ai_capex": 1.0}, "NBIS": {"ai_capex": 0.5}, "MP": {"politica_us": 1.0, "ai_capex": 0.0}}
    mapa = mapa_exposicion(pesos, cargas)
    ai = next(e for e in mapa if e.factor == "ai_capex")
    assert abs(ai.peso - (0.12 + 0.10)) < 1e-9          # 0.12 + 0.20×0.5; MP con intensidad 0 NO suma ni figura
    assert set(ai.tickers) == {"OKLO", "NBIS"}
    assert mapa[0].peso >= mapa[-1].peso                # ordenado desc


def test_correlacion_pares_sobre_fechas_comunes():
    import math
    from datetime import date, timedelta
    from backend.agentes.auditoria_cartera import correlacion_pares
    base = date(2026, 1, 1)
    fechas = [base + timedelta(days=i) for i in range(60)]
    rr = [0.02 * math.sin(i) + 0.001 for i in range(60)]           # retornos VARIABLES (varianza > 0)
    a, b, c = {}, {}, {}
    pa = pb = pc = 100.0
    for i, f in enumerate(fechas):
        a[f], b[f], c[f] = pa, pb, pc
        pa *= 1 + rr[i]; pb *= 1 + rr[i]; pc *= 1 - rr[i]          # B = mismo retorno (r≈1); C = opuesto (r≈-1)
    pares = correlacion_pares({"A": a, "B": b, "C": c}, ventana=50, min_obs=20, umbral=0.6)
    d = {(x, y): r for x, y, r, _ in pares}
    assert d[("A", "B")] > 0.99
    assert d[("A", "C")] < -0.99


def test_correlacion_pares_omite_pocos_datos():
    from datetime import date, timedelta
    from backend.agentes.auditoria_cartera import correlacion_pares
    fechas = [date(2026, 1, 1) + timedelta(days=i) for i in range(5)]
    a = {f: 100.0 + i for i, f in enumerate(fechas)}
    b = {f: 200.0 + i for i, f in enumerate(fechas)}
    assert correlacion_pares({"A": a, "B": b}, ventana=50, min_obs=20, umbral=0.6) == []   # <20 obs → nada


def test_packet_rinde_riesgo_conjunto():
    from backend.agentes.auditoria_cartera import ExposicionFactor
    from backend.agentes.packet_pm import PaquetePM, render_packet
    pack = PaquetePM(as_of="2026-12-10", data_cutoff="2026-12-10", equity=100000.0, caja_pct=0.2, etf_pct=0.0,
                     exposicion_supuestos=[ExposicionFactor("ai_capex", 0.45, ["OKLO", "NBIS"], perdida=0.12)],
                     correlaciones=[("OKLO", "NBIS", 0.82, 120, 95)])
    txt = render_packet(pack)
    assert "RIESGO CONJUNTO" in txt and "ai_capex: 45%" in txt and "si falla: −12.0% del NAV" in txt
    assert "OKLO~NBIS: r=0.82 (120d, 95 obs)" in txt
    assert "capex de IA" in txt            # pregunta de estrés presente


def test_idiosincratico_exento_del_cap():
    # doc 99 Fase 1: `idiosincratico` es una carga VÁLIDA (el nombre está clasificado → pasa el fail-closed del
    # gate) pero NO acumula exposición → EXENTO del cap. Un nombre con driver real (regulatorio_salud) sí suma.
    from backend.agentes.auditoria_cartera import exposicion_ponderada, factores_excedidos
    pesos = {"OSCR": 0.03, "XX": 0.10, "YY": 0.12, "OKLO": 0.20, "NBIS": 0.15}
    cargas = {"OSCR": {"regulatorio_salud": 1.0}, "XX": {"idiosincratico": 1.0}, "YY": {"idiosincratico": 1.0},
              "OKLO": {"ai_datacenter_capex": 1.0}, "NBIS": {"ai_datacenter_capex": 1.0}}
    exp = exposicion_ponderada(pesos, cargas)
    assert "idiosincratico" not in exp                       # 22% en idiosincratico, pero NO figura (exento)
    assert abs(exp["regulatorio_salud"] - 0.03) < 1e-9       # driver real sí suma
    assert abs(exp["ai_datacenter_capex"] - 0.35) < 1e-9
    over, _ = factores_excedidos(pesos, cargas, cap=0.30)
    assert over == {"ai_datacenter_capex"}                   # solo el driver real excedido; idiosincratico nunca cappea


def test_perdida_por_factor():
    from backend.agentes.auditoria_cartera import perdida_por_factor
    pesos = {"OKLO": 0.10, "NBIS": 0.10}
    cargas = {"OKLO": {"ai_capex": 1.0}, "NBIS": {"ai_capex": 0.5}}
    bears = {"OKLO": -0.60, "NBIS": -0.40}       # perdida_bear fraccional (<0)
    p = perdida_por_factor(pesos, cargas, bears)
    # ai_capex: 0.10·1.0·0.60 + 0.10·0.5·0.40 = 0.06 + 0.02 = 0.08 → 8% del NAV si falla el capex de IA
    assert abs(p["ai_capex"] - 0.08) < 1e-9
    assert perdida_por_factor(pesos, cargas, {}) == {}   # sin bears → sin cálculo (no inventa)
