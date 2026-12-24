"""PM aislado (24-12): la comparación entre decisiones usa la misma semántica que el gate."""
import json

from ops.pm_aislado import comparar, distancia, pesos_de_decision


def test_pesos_de_decision_mantener_conserva_y_vender_saca():
    cartera = {"CSU.TO": 0.095, "INTR": 0.03, "SMCI": 0.02}
    dec = {"acciones": [{"ticker": "CSU.TO", "accion": "aumentar", "peso_objetivo": 0.11},
                        {"ticker": "INTR", "accion": "mantener", "peso_objetivo": 0.05},     # no mueve
                        {"ticker": "SMCI", "accion": "vender", "peso_objetivo": 0.0},
                        {"ticker": "MKSI", "accion": "caja", "peso_objetivo": 0.0},          # espera
                        {"ticker": "CAJA", "accion": "caja", "peso_objetivo": 0.86}]}
    p = pesos_de_decision(dec, cartera)
    assert p == {"CSU.TO": 0.11, "INTR": 0.03, "CAJA": 0.86}


def test_distancia_y_comparar(tmp_path):
    assert distancia({"A": 0.1, "CAJA": 0.9}, {"A": 0.1, "CAJA": 0.9}) == 0
    assert abs(distancia({"A": 0.1, "CAJA": 0.9}, {"B": 0.1, "CAJA": 0.9}) - 0.1) < 1e-9
    (tmp_path / "meta.json").write_text(json.dumps({"capturado": "x", "cartera_actual": {}}))
    for i, w in enumerate((0.05, 0.03), 1):
        (tmp_path / f"decision_{i}.json").write_text(json.dumps(
            {"acciones": [{"ticker": "A", "accion": "comprar", "peso_objetivo": w}], "meta": {"cost_usd": 3.0}}))
    txt = comparar(tmp_path)
    assert "distancia #1↔#2: 2.0%" in txt and "CAJA" in txt
