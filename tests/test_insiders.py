"""Señal de insiders (smart money, doc 90): clasifica compra a mercado; la VENTA es ruido (no penaliza). $0."""
from types import SimpleNamespace as _NS

from backend.agentes.insiders import (clasificar_insider, detectar_insiders_universo, senal_desde_activity)


def test_cluster_de_compra_es_senal_fuerte():
    s = clasificar_insider(net_usd=800_000, compradores=3, compras_usd=800_000)
    assert s.clase == "COMPRA_FUERTE" and s.bonus > 0 and "CLUSTER" in s.nota


def test_una_compra_material_es_compra():
    s = clasificar_insider(net_usd=150_000, compradores=1, compras_usd=150_000)
    assert s.clase == "COMPRA" and s.bonus > 0


def test_compra_chica_es_neutral():
    s = clasificar_insider(net_usd=20_000, compradores=1, compras_usd=20_000)
    assert s.clase == "NEUTRAL" and s.bonus == 0.0


def test_venta_es_ruido_no_penaliza():
    # la venta de insiders NO penaliza (venden por impuestos/diversificación); se informa, bonus 0, nunca negativo.
    s = clasificar_insider(net_usd=-900_000, compradores=0)
    assert s.clase == "VENTA" and s.bonus == 0.0 and "no penaliza" in s.nota


def test_cluster_requiere_varios_compradores():
    # monto fuerte pero UN solo insider → COMPRA, no COMPRA_FUERTE (el cluster es lo que la hace fuerte).
    s = clasificar_insider(net_usd=900_000, compradores=1, compras_usd=900_000)
    assert s.clase == "COMPRA"


def test_compra_rutinaria_10b5_1_no_es_fuerte():
    # cluster + monto, pero TODO bajo plan 10b5-1 (oportunista=0) → NO es señal fuerte (Cohen-Malloy-Pomorski).
    s = clasificar_insider(net_usd=800_000, compradores=3, compras_usd=800_000, oportunista_usd=0.0)
    assert s.clase == "COMPRA" and "programada" in s.nota


def test_compra_oportunista_habilita_fuerte():
    # el monto fuerte que SÍ es discrecional (no 10b5-1) habilita COMPRA_FUERTE.
    s = clasificar_insider(net_usd=800_000, compradores=3, compras_usd=800_000, oportunista_usd=800_000, c_suite=2)
    assert s.clase == "COMPRA_FUERTE" and "oportunista" in s.nota and "C-suite" in s.nota and s.c_suite == 2


def test_oportunista_none_asume_todo_discrecional():
    # compat: sin dato de oportunista (Form 4 viejo, sin flag 10b5-1) se asume todo discrecional.
    s = clasificar_insider(net_usd=800_000, compradores=3, compras_usd=800_000)
    assert s.clase == "COMPRA_FUERTE"


def test_cluster_de_compra_no_lo_borra_una_venta_concurrente():
    # MP real: 6 insiders compran $4.1M oportunista pero hay ventas por $12.8M → neto negativo. La venta es RUIDO:
    # NO debe tapar el cluster de compras. Debe salir COMPRA_FUERTE (informando el contexto de venta), no VENTA.
    s = clasificar_insider(net_usd=-8_685_047, compradores=6, compras_usd=4_116_808,
                           oportunista_usd=4_116_808, c_suite=5)
    assert s.clase == "COMPRA_FUERTE" and s.bonus > 0 and "hubo ventas" in s.nota and s.c_suite == 5


def test_solo_ventas_sin_cluster_sigue_siendo_venta():
    # sin compra material (compradores 0) y neto vendedor → VENTA (informa, no penaliza). No cambia.
    s = clasificar_insider(net_usd=-900_000, compradores=0, compras_usd=0.0)
    assert s.clase == "VENTA" and s.bonus == 0.0


def test_senal_desde_activity():
    act = _NS(net_usd=600_000, compradores=2, compras_netas_90d=600_000,
              compras_oportunistas_90d=600_000, compradores_c_suite=1)
    s = senal_desde_activity(act)
    assert s.clase == "COMPRA_FUERTE" and s.c_suite == 1


def test_senal_desde_activity_rutinaria():
    # la actividad trae monto pero oportunista=0 (todo 10b5-1) → degrada a COMPRA.
    act = _NS(net_usd=600_000, compradores=2, compras_netas_90d=600_000,
              compras_oportunistas_90d=0.0, compradores_c_suite=0)
    assert senal_desde_activity(act).clase == "COMPRA"


def test_detectar_universo_devuelve_solo_los_con_senal():
    data = {"MP": _NS(net_usd=700_000, compradores=3, compras_netas_90d=700_000),   # fuerte
            "OKLO": _NS(net_usd=-500_000, compradores=0, compras_netas_90d=0),       # venta → no entra
            "WOLF": _NS(net_usd=5_000, compradores=1, compras_netas_90d=5_000)}      # chica → no entra
    out = detectar_insiders_universo(["MP", "OKLO", "WOLF"], fetch_fn=lambda tk, dias: data[tk])
    assert set(out) == {"MP"} and out["MP"].clase == "COMPRA_FUERTE"


def test_bonus_insider_sube_el_score_de_oportunidad():
    # el bonus de insiders se SUMA al score (como el de contratos) → el nombre sube en el discovery.
    from backend.agentes.oportunidad import candidato_desde_metricas, rankear_oportunidades
    base = candidato_desde_metricas("A", cluster="x",
                                    metricas={"enterprise_value": 4e9, "revenue": 1e9, "revenue_growth_yoy": 25.0})
    con_ins = candidato_desde_metricas("B", cluster="x",
                                       metricas={"enterprise_value": 4e9, "revenue": 1e9, "revenue_growth_yoy": 25.0})
    con_ins.bonus = 0.15        # como lo setearía _seleccion_oportunidad con una COMPRA_FUERTE de insiders
    filas = {f.ticker: f for f in rankear_oportunidades([base, con_ins])}
    assert filas["B"].score > filas["A"].score      # el mismo nombre con insiders comprando rankea más alto
