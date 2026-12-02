"""Log persistente de eventos del poller v2 (alimenta /eventos). Append-only + dedup + orden."""
from backend.agentes import eventos_log


def test_roundtrip_y_orden(tmp_path):
    p = tmp_path / "ev.jsonl"
    eventos_log.registrar([
        {"ts": "2026-12-02T10:00:00", "ticker": "MP", "tipo": "8-K", "tier": "REVISION", "items": ["1.01"], "fecha": "2026-12-01", "nota": ""},
        {"ts": "2026-12-02T11:00:00", "ticker": "LEU", "tipo": "REGLA_SALIDA", "tier": "DURO", "items": [], "fecha": None, "nota": "vender: quiebra", "es_salida": True},
    ], path=p)
    out = eventos_log.leer(path=p)
    assert [r["ticker"] for r in out] == ["LEU", "MP"]   # más reciente primero (por ts)


def test_dedup_no_duplica_el_mismo_evento(tmp_path):
    p = tmp_path / "ev.jsonl"
    rec = {"ts": "2026-12-02T10:00:00", "ticker": "MP", "tipo": "8-K", "tier": "REVISION", "items": ["1.01"], "fecha": "2026-12-01", "nota": ""}
    assert eventos_log.registrar([rec], path=p) == 1
    # el mismo filing reaparece en la ventana de 7d en la corrida siguiente (otro ts) → NO se vuelve a escribir
    assert eventos_log.registrar([{**rec, "ts": "2026-12-02T11:00:00"}], path=p) == 0
    assert len(eventos_log.leer(path=p)) == 1


def test_lee_vacio_si_no_existe(tmp_path):
    assert eventos_log.leer(path=tmp_path / "nope.jsonl") == []


def test_ignora_lineas_corruptas(tmp_path):
    p = tmp_path / "ev.jsonl"
    p.write_text('{"ts":"2026-12-02T10:00:00","ticker":"MP"}\nNO-ES-JSON\n', encoding="utf-8")
    out = eventos_log.leer(path=p)
    assert len(out) == 1 and out[0]["ticker"] == "MP"
