"""Fase 2 (triangulación núcleo) — gate de contexto por precio: qué fichas chequear (det, $0) + el ruteo del chequeo."""
from types import SimpleNamespace as _NS

from backend.agentes.gate_contexto import nombres_a_chequear


def _f(estado="VIGENTE"):
    return _NS(estado=estado)


def test_selecciona_caidas_fuertes_vigentes_mayor_primero():
    fichas = {"A": _f(), "B": _f(), "C": _f(), "ROTA": _f("EN_REVISION")}
    var = {"A": -0.25, "B": -0.05, "C": -0.40, "ROTA": -0.50}   # B no cae lo suficiente; ROTA no es VIGENTE
    out = nombres_a_chequear(fichas, lambda tk: var.get(tk), umbral_caida=0.15, cap=5)
    assert out == ["C", "A"]          # mayor caída primero; B afuera (−5%); ROTA afuera (no VIGENTE)


def test_cap_limita_cuantas():
    fichas = {t: _f() for t in ("A", "B", "C", "D")}
    var = {"A": -0.5, "B": -0.4, "C": -0.3, "D": -0.2}
    assert nombres_a_chequear(fichas, lambda tk: var[tk], umbral_caida=0.15, cap=2) == ["A", "B"]


def test_sin_dato_de_precio_no_rompe():
    fichas = {"A": _f(), "B": _f()}
    assert nombres_a_chequear(fichas, lambda tk: None, umbral_caida=0.15) == []
