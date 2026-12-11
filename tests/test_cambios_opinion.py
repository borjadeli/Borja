"""Parte C §7 (doc 93) — cambios de opinión del PM. Puro, sin API/DB."""
from dataclasses import dataclass

from backend.eval.cambios_opinion import (DecisionPrevia, detectar_cambios, previas_desde_ledger,
                                          render_para_auditor)


@dataclass
class _Acc:
    ticker: str
    accion: str
    peso_objetivo: float
    tesis: str = ""


def _prev(**kw):
    base = dict(accion="comprar", tesis="tesis original", peso=0.08, precio=100.0, ciclo="2026-10-01")
    base.update(kw)
    return DecisionPrevia(**base)


def test_apertura_sin_previa():
    c = detectar_cambios([_Acc("OKLO", "comprar", 0.06, "SMR barato")], {}, precios_hoy={"OKLO": 20})
    assert len(c) == 1 and c[0].tipo == "apertura" and c[0].etiqueta == "nueva" and c[0].requiere_auditor


def test_liquidacion_dispara_auditor():
    c = detectar_cambios([_Acc("MP", "vender", 0.0, "salgo")], {"MP": _prev()}, precios_hoy={"MP": 105})
    assert c[0].tipo == "liquidacion" and c[0].requiere_auditor


def test_cambio_tesis_con_dato_nuevo_por_filing():
    prev = {"ICHR": _prev(tesis="expansión de márgenes", peso=0.05)}
    c = detectar_cambios([_Acc("ICHR", "mantener", 0.05, "recuperación cíclica")], prev,
                         precios_hoy={"ICHR": 102}, filings_nuevos={"ICHR": True})
    assert c[0].tipo == "cambio_tesis" and c[0].etiqueta == "dato_nuevo" and c[0].requiere_auditor


def test_aumento_sin_dato_nuevo_es_misma_lectura_y_dispara():
    prev = {"RKLB": _prev(tesis="misma", peso=0.05, precio=100.0)}
    c = detectar_cambios([_Acc("RKLB", "aumentar", 0.12, "misma")], prev, precios_hoy={"RKLB": 103})  # +3% < 15%
    assert c[0].tipo == "aumento" and c[0].etiqueta == "misma_lectura" and c[0].requiere_auditor


def test_aumento_con_movimiento_de_precio_es_dato_nuevo():
    prev = {"RKLB": _prev(tesis="misma", peso=0.05, precio=100.0)}
    c = detectar_cambios([_Acc("RKLB", "aumentar", 0.12, "misma")], prev, precios_hoy={"RKLB": 130})  # +30% > 15%
    assert c[0].etiqueta == "dato_nuevo"


def test_falsador_pendiente_no_es_contradiccion():
    # IA1: tener un falsador PENDIENTE no es contradecirlo (ej: "firma antes de junio" y es febrero). Aumentar
    # es un cambio de PESO normal (aumento), NO "contradice_prediccion".
    prev = {"MP": _prev(peso=0.05, tesis="tesis original", falsador_pendiente=True)}
    c = detectar_cambios([_Acc("MP", "aumentar", 0.10, "tesis original")], prev, precios_hoy={"MP": 101})
    assert c[0].tipo == "aumento"          # cambio de peso normal, NO contradicción
    assert all(x.tipo != "contradice_prediccion" for x in c)


def test_cambio_de_peso_menor_al_umbral_no_cuenta():
    prev = {"MP": _prev(peso=0.08)}
    c = detectar_cambios([_Acc("MP", "mantener", 0.082, "tesis original")], prev, precios_hoy={"MP": 100})
    assert c == []            # 8%→8.2% no es material


def test_render_para_auditor_solo_relevantes_y_pregunta():
    cambios = detectar_cambios([_Acc("MP", "vender", 0.0, "x")], {"MP": _prev()}, precios_hoy={"MP": 100})
    txt = render_para_auditor(cambios)
    assert "CAMBIOS DE OPINIÓN" in txt and "liquidacion" in txt
    assert "vs las alternativas" in txt and "consistencia con su pasado" in txt


def test_previas_desde_ledger():
    @dataclass
    class _Dec:
        ticker: str
        accion: str
        tesis: str
        peso_resultante: float
        precio: float
        ciclo: str
        decision_id: str
        falsador_afirmacion: str = "si no firma contrato"
        ejecutada: bool = True

    class _Led:
        def decisiones(self):
            return [_Dec("MP", "comprar", "t1", 0.05, 50.0, "2026-10-01", "d1"),
                    _Dec("MP", "aumentar", "t2", 0.08, 55.0, "2026-11-01", "d2")]   # la última
        def resoluciones_falsador(self):
            return {}        # d2 sin resolver → falsador pendiente

    prev = previas_desde_ledger(_Led())
    assert prev["MP"].accion == "aumentar" and prev["MP"].peso == 0.08 and prev["MP"].falsador_pendiente is True
