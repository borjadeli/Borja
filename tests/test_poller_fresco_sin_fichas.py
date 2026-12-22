"""Dead-man's-switch: con el store de fichas VACÍO el poller NO se marca 'fresco' (hueco 16→21-12).

El bug del 16-12 vació el store; el poller horario siguió marcando 'fresco' ("sin fichas que vigilar" → marcar) y el
ciclo diario también ('cobertura 0/0' → True). Resultado: el candado quedó abierto sin vigilancia y los 8-K de 4
nombres aparecieron con 4-8 días de atraso sin que nada avisara. Tests de CIRCUITO: los dos callers reales."""
from datetime import datetime, timedelta, timezone

from backend.agentes.poller import ResultadoPoll, puede_marcar_fresco


def test_regla_sin_fichas_no_fresco():
    ok, motivo = puede_marcar_fresco(0)
    assert ok is False and "0 fichas" in motivo
    ok, _ = puede_marcar_fresco(0, ResultadoPoll(consultados=0))     # 0/0: cobertura_ok daría True; la regla no
    assert ok is False


def test_regla_con_fichas_respeta_cobertura():
    assert puede_marcar_fresco(5, ResultadoPoll(consultados=20, errores=0))[0] is True
    ok, motivo = puede_marcar_fresco(5, ResultadoPoll(consultados=20, errores=2))   # 90% < 95%
    assert ok is False and "cobertura" in motivo
    # todas extranjeras (0 SEC consultadas) pero HAY fichas → sigue fresco (no se cierra el candado para siempre)
    assert puede_marcar_fresco(3, ResultadoPoll(consultados=0, no_sec=3))[0] is True


def _aislar(tmp_path, monkeypatch):
    import backend.agentes.ficha_store as fs
    import backend.agentes.pipeline_estado as pe
    monkeypatch.setattr(fs, "_FICHAS_PATH", tmp_path / "fichas.json")
    monkeypatch.setattr(pe, "_DEFAULT_PATH", tmp_path / "pipeline.json")
    return pe


def test_poller_horario_store_vacio_no_marca(tmp_path, monkeypatch, capsys):
    pe = _aislar(tmp_path, monkeypatch)
    import ops.poller as opoll
    opoll.correr(dias=7)                                       # store vacío (archivo inexistente)
    assert pe.PipelineEstado(tmp_path / "pipeline.json").ultimo("poller") is None
    assert "NO marco fresco" in capsys.readouterr().out


def test_poller_horario_store_vacio_no_borra_marca_previa(tmp_path, monkeypatch):
    """No 'des-marca': la marca anterior vence sola a las 26h (eso es el dead-man's-switch), no al instante."""
    pe = _aislar(tmp_path, monkeypatch)
    hace_2h = datetime.now(timezone.utc) - timedelta(hours=2)
    pe.PipelineEstado(tmp_path / "pipeline.json").marcar("poller", cuando=hace_2h)
    import ops.poller as opoll
    opoll.correr(dias=7)
    u = pe.PipelineEstado(tmp_path / "pipeline.json").ultimo("poller")
    assert u is not None and abs((u - hace_2h).total_seconds()) < 1


def test_ciclo_diario_store_vacio_no_marca(tmp_path, monkeypatch):
    """Circuito real de ciclo_diario.correr con el store vacío: no explota y NO marca fresco."""
    import backend.agentes.evento_ledger as el
    import backend.agentes.research_queue as rq
    import ops.ciclo_diario as cd
    pe = _aislar(tmp_path, monkeypatch)
    monkeypatch.setattr(el, "_PATH", tmp_path / "eventos.jsonl")
    monkeypatch.setattr(rq, "_DEFAULT_PATH", tmp_path / "queue.json")
    monkeypatch.setattr(cd, "_LOCK", tmp_path / "ciclo.lock")
    monkeypatch.setattr(cd, "_DESPERTAR", tmp_path / "despertar.json")
    monkeypatch.setattr(cd, "_EJECUTADAS", tmp_path / "salidas.json")
    monkeypatch.setattr(cd, "_MOTIVOS_NOTIF", tmp_path / "motivos.json")
    import backend.services.edgar as edgar
    import backend.services.market_data as md
    monkeypatch.setattr(edgar, "get_cik", lambda tk: "0001")
    monkeypatch.setattr(edgar, "get_recent_filings", lambda tk, **k: [])
    monkeypatch.setattr(md, "get_price_history", lambda tk, **k: [{"close": 10.0}] * 25)
    import ops.job_fichas as jf
    import ops.poller as opoll
    monkeypatch.setattr(jf, "main", lambda *a, **k: None)
    monkeypatch.setattr(opoll, "_posiciones", lambda: set())

    cd.correr(con_drenaje=False, despertar_pm=False)
    assert pe.PipelineEstado(tmp_path / "pipeline.json").ultimo("poller") is None
