"""Tests de D3 — tabla curada de tasas base (doc 74). El tope P(bull) ≤ 2× la tasa base se sacó el 23-12: queda solo
la procedencia (un ancla inventada es review)."""
import backend.agentes.tasas_base as tb
from backend.agentes.tasas_base import SIN_MUESTRA, TasaBase, ancla_desconocida, filas, render_tabla, tasa_base


def test_tabla_curada_con_fuente_sin_filas_a_computar():
    fs = filas()
    assert 8 <= len(fs) <= 30                        # tabla acotada y curada
    assert all(f.fuente and 0 <= f.tasa <= 1 and f.descripcion for f in fs)
    assert all("a computar" not in f.fuente and "universo" not in f.fuente.lower() for f in fs)  # r5: sacadas
    assert tasa_base("gr_sales_50_5y").tasa < tasa_base("gr_sales_20_5y").tasa   # decae con el umbral


def test_ninguna_fila_verificada_todavia():
    assert all(not f.verificada for f in filas())


def test_flyvbjerg_nota_corregida():
    f = tasa_base("mega_ontime_onbudget")
    assert abs(f.tasa - 0.085) < 1e-9 and "tiempo+presupuesto" in f.nota and "0,5%" in f.nota


def test_ancla_desconocida_solo_mira_la_procedencia():
    assert ancla_desconocida("fila_inventada") and "inventada" in ancla_desconocida("fila_inventada")
    assert ancla_desconocida("gr_sales_30_5y") is None          # fila real: ninguna regla sobre la probabilidad
    assert ancla_desconocida(SIN_MUESTRA) is None and ancla_desconocida(None) is None


def test_render_tabla_incluye_ids_y_sin_muestra():
    t = render_tabla()
    assert "gr_sales_30_5y" in t and "mega_nuclear" in t and SIN_MUESTRA in t


# ---- integración con el Verificador ----

def _doss_bull(prob, ancla):
    from backend.agentes import schemas as sc
    meta = sc.AgentMeta(agent="analista", prompt_version="v1", model="m")
    esc = sc.Escenario(tesis="t", supuestos=["a"], contraste_con_calculadoras="c")
    vara = sc.VaraExterna(tipo="economico", metrica="ebitda", umbral="X", comparador="peers",
                          fuente_medicion="10-Q")
    return sc.Dossier(
        meta=meta, ticker="RGTI", negocio_y_posicion_cuello="QC",
        claims=[sc.Claim(claim_id="c1", contenido="x", tipo="hecho", source_url="https://sec.gov/a",
                         cited_text="c", source_date="2026-01-01", known_at="2026-01-01",
                         materiality="central", verification="confirmed_by_filing")],
        tesis_claims_soporte=["c1"], valuacion_que_exige_el_precio="T*", bull=esc, bear=esc,
        falsador=sc.Falsador(afirmacion="a", fecha_limite="2027-06-30", que_lo_mataria="x", vara_externa=vara),
        escenarios=[sc.EscenarioValuacion(nombre="bull", metrica_terminal=9e8, tipo_metrica="revenue",
                                          multiplo_salida=8, anios=5, prob=prob, ancla_tasa_base=ancla)],
        conviccion_0_1=0.5)


def test_verificador_sin_tope_2x_ni_nota_de_calibracion(monkeypatch):
    # 23-12 (IA1+IA2): sale el tope "P(bull) ≤ 2× la tasa base" — ni review con una fila verificada ni nota con una que no
    from backend.agentes.verificador import verificar
    r = verificar(_doss_bull(0.5, "gr_sales_30_5y"), ["https://sec.gov/a"])
    assert r.veredicto == "pass" and not any("calibración bull" in n for n in r.notas)
    monkeypatch.setitem(tb._TABLA, "_v", TasaBase("_v", "x", "f", 0.05, verificada=True, cita="t"))
    r = verificar(_doss_bull(0.5, "_v"), ["https://sec.gov/a"])
    assert r.veredicto == "pass" and not any("calibración" in m or "2x" in m for m in r.motivos)


def test_verificador_review_con_ancla_inventada():
    from backend.agentes.verificador import verificar
    r = verificar(_doss_bull(0.2, "fila_inventada"), ["https://sec.gov/a"])
    assert r.veredicto == "review" and any("inventada" in m for m in r.motivos)
