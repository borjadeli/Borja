"""P1 (triangulación núcleo): radar del universo persistente → el PM diario (despertar) carga la última shortlist."""
from datetime import date

from backend.agentes.oportunidad import FilaScore
from backend.agentes.radar_store import cargar_radar, guardar_radar


def test_guardar_y_cargar_radar(tmp_path):
    p = tmp_path / "radar.json"
    scores = [FilaScore("A", "nuclear", 0.8, 0.9, 0.7, 0.6, 1.0, brecha_raw=0.12, market_cap=5e9),
              FilaScore("B", "fotonica", 0.5, 0.5, 0.5, 0.5, 1.0)]
    guardar_radar(scores, hoy=date(2026, 11, 30), path=p)
    cargadas, as_of = cargar_radar(path=p)
    assert as_of == "2026-11-30" and [f.ticker for f in cargadas] == ["A", "B"]
    assert cargadas[0].brecha_raw == 0.12 and cargadas[0].market_cap == 5e9   # los datos crudos sobreviven


def test_cargar_radar_inexistente_es_vacio(tmp_path):
    cargadas, as_of = cargar_radar(path=tmp_path / "no.json")
    assert cargadas == [] and as_of is None
