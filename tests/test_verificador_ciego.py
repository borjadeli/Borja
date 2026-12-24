"""Verificador ciego (doc 83 F3): reconciliación determinista de la extracción independiente vs el dossier."""
import json

from backend.agentes.base import FakeUsage, ScriptedLLM, resp_texto
from backend.agentes.verificador_ciego import (extraer_desde_edgar, reconciliar, referencia_de_ficha,
                                               verificar_ciego, verificar_decision)


def test_pass_cuando_todo_concilia():
    ref = {"caja": 1.33e9, "deuda_total": 1.0e9, "acciones_basicas": 178e6, "n_instrumentos": 3}
    ciego = {"caja": 1.34e9, "deuda_total": 0.98e9, "acciones_basicas": 178.5e6, "n_instrumentos": 3}  # <5%
    v, discs = reconciliar(ciego, ref)
    assert v == "PASS" and discs == []


def test_fail_por_discrepancia_numerica_material():
    # el caso VST: el motor dice deuda $13,4B, la fuente primaria $19,6B → 32% > 5% → FAIL material
    ref = {"caja": 1e9, "deuda_total": 13.4e9, "acciones_basicas": 350e6, "n_instrumentos": 0}
    ciego = {"caja": 1e9, "deuda_total": 19.6e9, "acciones_basicas": 350e6, "n_instrumentos": 0}
    v, discs = reconciliar(ciego, ref)
    assert v == "FAIL"
    d = next(x for x in discs if x.campo == "deuda_total")
    assert d.severidad == "material" and d.tipo == "numerica"


def test_fail_por_instrumentos_faltantes():
    # el caso MP: el dossier no inventarió converts/preferida/warrant (0) pero el ciego encontró 3 → presencia
    ref = {"caja": 1.3e9, "deuda_total": 1e9, "acciones_basicas": 178e6, "n_instrumentos": 0}
    ciego = {"caja": 1.3e9, "deuda_total": 1e9, "acciones_basicas": 178e6, "n_instrumentos": 3}
    v, discs = reconciliar(ciego, ref)
    # 24-12: REVIEW con el detalle (la materialidad es juicio del PM/Auditor), no FAIL
    assert v == "REVIEW"
    assert any(d.campo == "n_instrumentos" and d.severidad == "menor" and "ficha 0 vs fuente primaria 3" in d.nota
               for d in discs)


def test_fail_por_deuda_nueva_posterior_no_reflejada():
    # el caso IESC/DBM: el ciego no pudo leer el balance (nums null) PERO capturó $525M de deuda nueva en un 8-K
    # posterior → la referencia ($0) no la refleja → FAIL temporal (balance stale), aunque los numéricos sean null.
    ref = {"caja": 77.3e6, "deuda_total": 0.0, "acciones_basicas": 19.9e6, "n_instrumentos": 0}
    ciego = {"caja": None, "deuda_total": None, "acciones_basicas": None, "n_instrumentos": None,
             "deuda_nueva_posterior": 525e6, "adquisicion_posterior": True}
    v, discs = reconciliar(ciego, ref)
    assert v == "FAIL"
    assert any(d.campo == "deuda_nueva_posterior" and d.severidad == "material" for d in discs)
    assert any(d.campo == "adquisicion_posterior" for d in discs)


def test_review_por_dato_faltante():
    ref = {"caja": 1e9, "deuda_total": 1e9, "acciones_basicas": 178e6, "n_instrumentos": 2}
    ciego = {"caja": 1e9, "deuda_total": None, "acciones_basicas": 178e6, "n_instrumentos": 2}  # no extrajo deuda
    v, discs = reconciliar(ciego, ref)
    assert v == "REVIEW" and any(d.tipo == "incompleta" for d in discs)


def test_fail_premisa_no_sostenida():
    ref = {"caja": 1e9, "deuda_total": 1e9, "acciones_basicas": 178e6, "n_instrumentos": 0, "premisa": "tiene el contrato"}
    ciego = {"caja": 1e9, "deuda_total": 1e9, "acciones_basicas": 178e6, "n_instrumentos": 0,
             "premisa_sostenida": False, "premisa_nota": "no hay 8-K del contrato"}
    v, discs = reconciliar(ciego, ref)
    # 24-12: juicio sobre una lectura acotada → REVIEW con la nota (lo juzgan PM y Auditor), no FAIL
    assert v == "REVIEW" and any(d.campo == "premisa_tesis" and "no hay 8-K" in d.nota for d in discs)


class _F:
    def __init__(self, tipo, items, url):
        self.tipo, self.items, self.fecha, self.url = tipo, items, "2026-11-01", url


def test_extractor_ciego_con_llm_scripted():
    # el extractor baja filings (inyectados) y un modelo (scripted) extrae los hechos SIN ver el dossier
    payload = {"caja": 1.33e9, "deuda_total": 1.0e9, "acciones_basicas": 178e6, "n_instrumentos": 3,
               "instrumentos_nota": "conv 2030, preferida DoD, warrant", "premisa_sostenida": True,
               "premisa_nota": "el 10-Q confirma el PPA", "eventos_posteriores": "ninguno"}
    cli = ScriptedLLM([resp_texto(json.dumps(payload), FakeUsage(input_tokens=5000, output_tokens=200))])
    hechos, costo = extraer_desde_edgar(
        "MP", "2026-11-16", premisa_pregunta="¿tiene el acuerdo con el DoD?", cliente=cli,
        filings_fn=lambda tk: [_F("10-Q", "", "u-10q"), _F("8-K", "1.01", "u-8k")],
        fetch_fn=lambda url: "texto del filing")
    assert hechos["acciones_basicas"] == 178e6 and hechos["n_instrumentos"] == 3 and costo >= 0.0


def test_verificar_decision_solo_sobre_aumentos():
    # el canal ciego corre SOLO sobre los nombres a comprar; devuelve {ticker: VerificacionCiega} para el gate.
    from backend.agentes.ficha import Ficha, Instrumento

    def _ficha(tk, n_instr):
        return Ficha(ticker=tk, nivel="BANCA", clase_d4="satelite", cuello=None, cobertura_datos="FULL",
                     tesis_resumen="proveedor del cuello", dossier_id=None, visto_hasta=None, estado="VIGENTE",
                     tope_duro=None, escenarios=[], dilucion_total=0.0, deuda_neta=1e9, acciones=178e6, caja=0.3e9,
                     instrumentos=[Instrumento(f"i{k}", "convertible") for k in range(n_instr)])
    fichas = {"MP": _ficha("MP", 0), "VST": _ficha("VST", 2)}   # MP inventario vacío (el dossier no los puso)
    # extractor stub: para MP el ciego encuentra 3 instrumentos (el dossier decía 0) → FAIL
    def _extractor(tk, cutoff, premisa):
        n = {"MP": 3, "VST": 2}[tk]
        return {"caja": 0.3e9, "deuda_total": 1.3e9, "acciones_basicas": 178e6, "n_instrumentos": n}, 0.04
    out = verificar_decision(["MP"], fichas, extractor=_extractor)      # solo MP (el aumento)
    assert set(out) == {"MP"} and out["MP"].veredicto == "REVIEW"       # 3≠0 → REVIEW con detalle (24-12)
    assert referencia_de_ficha(fichas["VST"])["n_instrumentos"] == 2    # referencia bien armada desde la ficha


def test_orquestacion_inyectando_extractor():
    # verificar_ciego NO le pasa los valores de referencia al extractor (anti-anclaje): el extractor solo ve ticker+cutoff
    visto = {}
    def _extraer(ticker, cutoff):
        visto["args"] = (ticker, cutoff)
        return {"caja": 1.3e9, "deuda_total": 1e9, "acciones_basicas": 178e6, "n_instrumentos": 3}, 0.02
    ref = {"caja": 1.3e9, "deuda_total": 1e9, "acciones_basicas": 178e6, "n_instrumentos": 0}
    vc = verificar_ciego("MP", ref, extraer_fn=_extraer, cutoff="2026-11-16")
    assert visto["args"] == ("MP", "2026-11-16")              # el extractor NO recibió la referencia
    assert vc.veredicto == "REVIEW" and vc.confiable is False and vc.costo_usd == 0.02


def test_adquisicion_posterior_sola_es_review_no_fail():
    # corrida C (24-12): MKSI quedó bloqueada porque `adquisicion_conocida` nunca se completaba; el dossier ya modelaba
    # la venta de Ophir. El canal ciego no puede saber si la ficha la refleja → REVIEW con aviso, no FAIL.
    ref = {"caja": 1e9, "deuda_total": 1e9, "acciones_basicas": 178e6, "n_instrumentos": 2}
    ciego = {"caja": 1e9, "deuda_total": 1e9, "acciones_basicas": 178e6, "n_instrumentos": 2,
             "adquisicion_posterior": True}
    v, discs = reconciliar(ciego, ref)
    assert v == "REVIEW" and any(d.campo == "adquisicion_posterior" and d.severidad == "menor" for d in discs)


def test_diferencia_numerica_moderada_es_review_y_grande_es_fail():
    # 24-12: 5-25% suele ser definición (leases/convertibles/fecha) → REVIEW con los dos valores; >25% (VST) → FAIL
    ref = {"caja": 1e9, "deuda_total": 10e9, "acciones_basicas": 350e6, "n_instrumentos": 0}
    v, discs = reconciliar({**ref, "deuda_total": 11.5e9}, ref)
    assert v == "REVIEW" and "ficha" in discs[0].nota and "fuente primaria" in discs[0].nota
    assert reconciliar({**ref, "deuda_total": 14e9}, ref)[0] == "FAIL"


def test_sin_filings_es_na_no_review():
    vc = verificar_ciego("CSU.TO", {"caja": 1e9}, extraer_fn=lambda t, c: ({}, 0.0))
    assert vc.veredicto == "N/A" and vc.discrepancias == []


def test_extractor_lee_el_balance_del_periodico_y_los_8k():
    from backend.agentes import verificador_ciego as vc
    vistos = []
    cli = ScriptedLLM([resp_texto(json.dumps({"caja": 1e9}), FakeUsage(input_tokens=10, output_tokens=5))])
    vc.extraer_desde_edgar("MKSI", None, cliente=cli,
                           filings_fn=lambda tk: [_F("8-K", "2.01", "u-8k"), _F("10-Q", "", "u-10q"),
                                                  _F("10-K", "", "u-10k")],
                           fetch_fn=lambda url: vistos.append(url) or "texto")
    assert vistos == ["u-10q", "u-8k"]          # solo el último periódico (no también el 10-K) + los 8-K
