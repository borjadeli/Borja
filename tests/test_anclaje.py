"""Test de anclaje (punto 10): pack ciego al precio + comparación con el motor de la ficha."""
import json
from datetime import date, datetime

from backend.agentes.provenance import DataKind, DataPoint, Source
from ops import medir_anclaje as ta


def _p(metric, inputs=(), kind=DataKind.ORIGINAL):
    return DataPoint(entity="X", metric=metric, value=1.0, kind=kind, source=Source(name="t"), inputs=list(inputs))


def test_pack_ciego_saca_el_precio_y_todo_lo_que_deriva_de_el():
    from backend.agentes.data_pack import DataPack
    pk = DataPack(ticker="X", as_of=date(2026, 12, 21), puntos=[
        _p("precio"), _p("market_cap"), _p("cash"), _p("revenue"), _p("liquidez", ["cash"], DataKind.DERIVED),
        _p("enterprise_value", ["market_cap", "liquidez"], DataKind.DERIVED),
        _p("x_sobre_ev", ["enterprise_value"], DataKind.DERIVED),          # derivado de un derivado del precio
        _p("ev_rpo", [], DataKind.DERIVED)])                                 # sin linaje, por nombre
    ciego, fuera = ta.pack_ciego(pk)
    assert {p.metric for p in ciego.puntos} == {"cash", "revenue", "liquidez"}
    assert {"precio", "market_cap", "enterprise_value", "x_sobre_ev", "ev_rpo"} <= set(fuera)


def test_comparar_usa_el_motor_de_la_ficha_al_precio_del_deep(tmp_path):
    from backend.agentes.ficha import EscenarioF, calcular_puente
    esc = [EscenarioF("bull", 300e6, 10, 3, 0.25), EscenarioF("base", 200e6, 10, 3, 0.5),
           EscenarioF("bear", 80e6, 8, 3, 0.25)]
    pu, _, _ = calcular_puente(esc, precio=40.0, deuda_neta=0.0, acciones=50e6, dilucion_total=0.0, clase="satelite")

    class _F:
        puente, escenarios, fecha_deep, deuda_neta, acciones = pu, esc, "2026-12-18", 0.0, 50e6
        dilucion_total, clase_d4, instrumentos = 0.0, "satelite", []
    d = tmp_path / "ICHR"
    d.mkdir()
    ciego = [{"nombre": "bull", "metrica_terminal": 600e6, "multiplo_salida": 10, "anios": 3, "prob": 0.25},
             {"nombre": "base", "metrica_terminal": 400e6, "multiplo_salida": 10, "anios": 3, "prob": 0.5},
             {"nombre": "bear", "metrica_terminal": 160e6, "multiplo_salida": 8, "anios": 3, "prob": 0.25,
              "tipo_metrica": "ebitda"}]                                     # campos extra del schema: se ignoran
    (d / "escenarios_ciego.json").write_text(json.dumps(ciego))
    hist = lambda tk, period: [{"date": datetime(2026, 12, 18), "close": 20.0}, {"date": datetime(2026, 12, 21), "close": 40.0}]
    filas = ta.comparar(tmp_path, fichas={"ICHR": _F()}, hist_fn=hist)
    assert len(filas) == 1 and filas[0]["precio_deep"] == 20.0               # escala el precio de la ficha al día del deep
    assert abs(filas[0]["ev_ciego"] / filas[0]["ev_orig"] - 2.0) < 1e-6      # métrica terminal doble, sin deuda → E[V] doble
    assert abs(filas[0]["delta_log_ev"] - 0.693) < 0.001
