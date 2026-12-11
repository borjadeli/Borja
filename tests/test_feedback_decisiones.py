"""Parte C Capa 2 (doc 93 §4/§5) — feedback económico de las decisiones del PM. Puro, sin API/DB."""
from dataclasses import dataclass

from backend.eval.feedback_decisiones import (excedente_contrafactual, feedback_por_nombre, matriz_hipotesis,
                                              retorno_desde, track_por_tipo)


@dataclass
class _Dec:
    ticker: str
    accion: str
    ciclo: str
    precio: float
    decision_id: str
    ejecutada: bool = True


class _Led:
    def __init__(self, decs, resol=None):
        self._decs = decs
        self._resol = resol or {}

    def decisiones(self):
        return self._decs

    def resoluciones_falsador(self):
        return self._resol


def test_retorno_y_excedente():
    assert abs(retorno_desde(100, 120) - 0.20) < 1e-9
    assert retorno_desde(0, 120) is None and retorno_desde(100, None) is None
    assert excedente_contrafactual("comprar", 0.20) == 0.20       # vs caja (rinde 0)
    assert excedente_contrafactual("vender", 0.20) == -0.20       # vendió y subió → perdió
    assert excedente_contrafactual("recortar", -0.30) == 0.30     # recortó y cayó → acertó
    assert excedente_contrafactual("mantener", 0.10) is None      # sin contrafáctual limpio


def test_feedback_toma_la_ULTIMA_decision_ejecutada():
    led = _Led([_Dec("OKLO", "comprar", "2026-10-01", 20.0, "d1"),
                _Dec("OKLO", "aumentar", "2026-11-01", 25.0, "d2"),           # la última ejecutada
                _Dec("MP", "comprar", "2026-10-01", 50.0, "d3", ejecutada=False)])  # NO ejecutada → se ignora
    fb = {f.ticker: f for f in feedback_por_nombre(led, {"OKLO": 30.0})}
    assert fb["OKLO"].accion == "aumentar" and abs(fb["OKLO"].ret_desde_decision - 0.20) < 1e-9  # 30/25−1
    assert abs(fb["OKLO"].excedente - 0.20) < 1e-9
    assert "MP" not in fb                                           # decisión no ejecutada no cuenta


def test_feedback_tesis_correcta_desde_resolucion():
    led = _Led([_Dec("A", "comprar", "c", 10.0, "d1"), _Dec("B", "comprar", "c", 10.0, "d2")],
               resol={"d1": "no_disparado", "d2": "disparado"})
    fb = {f.ticker: f for f in feedback_por_nombre(led, {"A": 11.0, "B": 9.0})}
    assert fb["A"].tesis_correcta is True       # no_disparado = la tesis se sostuvo
    assert fb["B"].tesis_correcta is False       # disparado = tesis falsada


def test_track_por_tipo_promedia_por_empresa_y_marca_ruido():
    # 3 compras de X (todas +10%) + 1 de Y (+30%): promedio-por-empresa-primero = (0.10+0.30)/2 = 0.20
    decs = [_Dec("X", "comprar", "c", 100.0, f"x{i}") for i in range(3)]
    decs.append(_Dec("Y", "comprar", "c", 100.0, "y1"))
    # misma última por ticker: X y Y con un solo precio hoy → una decisión-última por ticker
    led = _Led(decs)
    tr = track_por_tipo(led, {"X": 110.0, "Y": 130.0})[0]
    assert tr["accion"] == "comprar"
    assert abs(tr["excedente_medio"] - 0.20) < 1e-9 and tr["n_empresas"] == 2
    assert tr["ruido"] is True                   # <5 empresas → ruido


def test_matriz_hipotesis_2x2_y_pendiente():
    led = _Led([_Dec("A", "comprar", "c", 10.0, "d1"),    # tesis correcta + subió
                _Dec("B", "comprar", "c", 10.0, "d2"),    # tesis correcta + bajó (timing/mercado)
                _Dec("C", "comprar", "c", 10.0, "d3"),    # tesis incorrecta + bajó
                _Dec("D", "comprar", "c", 10.0, "d4")],   # sin resolver → pendiente
               resol={"d1": "no_disparado", "d2": "no_disparado", "d3": "disparado"})
    m = matriz_hipotesis(led, {"A": 12.0, "B": 8.0, "C": 7.0, "D": 11.0})
    assert m["correcta_pos"] == 1 and m["correcta_neg"] == 1 and m["incorrecta_neg"] == 1
    assert m["incorrecta_pos"] == 0 and m["pendiente"] == 1
