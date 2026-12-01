"""Smoke de INTEGRACIÓN del ciclo diario (review IA1+IA2: 'tests con los callers de producción, dependencias
mockeadas, $0'). Ejercita el CABLEADO real de ciclo_diario.correr — poller → ledger → evaluador → gate de contexto →
revalidaciones — con red (EDGAR/market) y LLM mockeados. Es donde se escaparon los 2 peores bugs (TypeError que
apagaba 4 bloques · washing EN_REVISION), que los 1279 unit tests NO cazaron por probar funciones aisladas."""
from datetime import datetime, timezone

import pytest

from backend.agentes.ficha import backfill_desde_dossier
from backend.agentes.ficha_store import StoreFichas


def _ficha(ticker, precio, *, estado="VIGENTE", fecha_deep=None, clase="satelite"):
    from tests.test_packet_pm import _Dossier, _Inv, _E, _Fals, _ESC
    dossier = _Dossier(_Inv(clase), [_E(**e) for e in _ESC], _Fals("x", "2027-06-30"))
    dossier.meta = type("M", (), {"created_at": datetime(2026, 10, 1, tzinfo=timezone.utc)})()
    f = backfill_desde_dossier(ticker, dossier, deuda_neta=0.0, acciones=100e6, precio=precio)
    f.estado = estado
    f.fecha_deep = fecha_deep           # None → ejercita el desempate str/tuple del ranking (#13.2)
    return f


def test_ciclo_diario_wiring_no_explota(tmp_path, monkeypatch):
    # --- aislar TODOS los stores a tmp ---
    import backend.agentes.ficha_store as fs
    import backend.agentes.evento_ledger as el
    import backend.agentes.research_queue as rq
    import backend.agentes.pipeline_estado as pe
    import ops.ciclo_diario as cd
    monkeypatch.setattr(fs, "_FICHAS_PATH", tmp_path / "fichas.json")
    monkeypatch.setattr(el, "_PATH", tmp_path / "eventos.jsonl")
    monkeypatch.setattr(rq, "_DEFAULT_PATH", tmp_path / "queue.json")
    monkeypatch.setattr(pe, "_DEFAULT_PATH", tmp_path / "pipeline.json")
    monkeypatch.setattr(cd, "_LOCK", tmp_path / "ciclo.lock")
    monkeypatch.setattr(cd, "_DESPERTAR", tmp_path / "despertar.json")
    monkeypatch.setattr(cd, "_EJECUTADAS", tmp_path / "salidas.json")
    monkeypatch.setattr(cd, "_MOTIVOS_NOTIF", tmp_path / "motivos.json")

    # --- fichas: una EN_REVISION SIN fecha_deep (TypeError), una VIGENTE que CAE fuerte (gate), una EXTRANJERA (cobertura) ---
    store = StoreFichas(tmp_path / "fichas.json")
    store.set(_ficha("MP", 18.0, estado="EN_REVISION", fecha_deep=None))   # trabada, sin fecha → el ranking no debe crashear
    store.set(_ficha("OKLO", 10.0, estado="VIGENTE", fecha_deep="2026-10-01"))   # cayó (abajo) → gate la revisa
    store.set(_ficha("BESI.AS", 50.0, estado="VIGENTE"))                   # extranjera → no_sec, no rompe cobertura
    store.guardar()

    # --- mock de RED (EDGAR + market) ---
    import backend.services.edgar as edgar
    import backend.services.market_data as md
    monkeypatch.setattr(edgar, "get_cik", lambda tk: None if ("." in tk) else "0001")   # extranjera sin CIK
    class _FF:
        def __init__(s, tipo, items, fecha): s.tipo, s.items, s.fecha, s.accession_number = tipo, items, fecha, "ac1"
    monkeypatch.setattr(edgar, "get_recent_filings",
                        lambda tk, **k: [_FF("8-K", "1.01", "2026-11-28")] if tk == "OKLO" else [])
    # OKLO cae −30% en las últimas ruedas
    serie = [{"close": 14.0}] * 20 + [{"close": 10.0}]
    monkeypatch.setattr(md, "get_price_history", lambda tk, **k: serie if tk == "OKLO" else [{"close": 50.0}] * 25)

    # --- mock del LLM (evaluador + gate de contexto): sin gastar ---
    import backend.agentes.evaluador_eventos as ee
    import backend.agentes.gate_contexto as gc
    monkeypatch.setattr(ee, "evaluar_evento",
                        lambda ev, **k: {"material": True, "consecuencia": "revalidar", "confianza": "alta", "cost_usd": 0.0})
    monkeypatch.setattr(gc, "contexto_de_precio",
                        lambda tk, **k: {"tesis_afectada": True, "razon": "perdió contrato", "confianza": "media", "fuente_url": "u"})

    # --- mock de lo caro que NO queremos en el smoke (latido real + posiciones) ---
    import ops.job_fichas as jf
    import ops.poller as opoll
    monkeypatch.setattr(jf, "main", lambda *a, **k: None)
    monkeypatch.setattr(opoll, "_posiciones", lambda: set())

    # === EJECUTA EL CICLO REAL (sin drenaje LLM, sin despertar PM) ===
    cd.correr(con_drenaje=False, despertar_pm=False)   # NO debe lanzar: el wiring aguanta

    # === el cableado produjo los efectos esperados ===
    fichas2 = StoreFichas(tmp_path / "fichas.json").todos()
    # OKLO: el 8-K 1.01 lo registró en el ledger Y la caída + gate la cerró (EN_REVISION)
    assert fichas2["OKLO"].estado == "EN_REVISION"
    # el ledger capturó el evento de OKLO y lo evaluó (ya no pendiente)
    from backend.agentes.evento_ledger import EventoLedger
    led = EventoLedger(tmp_path / "eventos.jsonl")
    assert any(e.ticker == "OKLO" for e in led._por_clave.values())
    # la revalidación se encoló (consecuencia del evento material + del gate)
    q = rq.ResearchQueue(tmp_path / "queue.json")
    assert "OKLO" in {r.ticker for r in q.pendientes()}
    # el pipeline quedó marcado fresco (la extranjera NO rompió la cobertura)
    assert pe.PipelineEstado(tmp_path / "pipeline.json").fresco("poller") is True
