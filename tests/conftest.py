"""Fixtures globales de la suite.

Aislamiento del STORE DE FICHAS (bug 2026-12-16): un test de alto nivel que llama al pipeline real
(`escribir_ficha_desde_dossier(store=None)`, `ingestar_dossier`, ciclo, runner) usa por defecto el path de PROD
`data/fichas_v2.json`. Sin aislar, el `guardar()` del store CLOBBEREA el archivo real → el PM corre con
`fichas VIGENTES=[]`. Este fixture autouse redirige el default `_FICHAS_PATH` a un tmp por test, y el guard de
`ficha_store.guardar()` corta cualquier escritura al path real bajo pytest (defensa en profundidad).
"""
import pytest


@pytest.fixture(autouse=True)
def _aislar_store_fichas(monkeypatch, tmp_path):
    import backend.agentes.ficha_store as fs
    monkeypatch.setattr(fs, "_FICHAS_PATH", tmp_path / "fichas_v2.json")


@pytest.fixture(autouse=True)
def _aislar_cola_y_registros(monkeypatch, tmp_path):
    """Mismo riesgo que el store de fichas (2026-12-21): la ingesta real ahora CIERRA pedidos de la Research Queue y
    escribe el registro por nombre del comité; el goteo prepara carpetas en data/goteo/cola. Ningún test debe tocar
    los archivos de PROD → defaults a tmp por test."""
    import backend.agentes.goteo as gt
    import backend.agentes.orquestador as orq
    import backend.agentes.research_queue as rq
    monkeypatch.setattr(rq, "_DEFAULT_PATH", tmp_path / "research_queue.json")
    monkeypatch.setattr(orq, "REGISTRO_NOMBRES_PATH", tmp_path / "corridas" / "comite_por_nombre.jsonl")
    monkeypatch.setattr(gt, "GOTEO_COLA_DIR", tmp_path / "goteo" / "cola")


@pytest.fixture(autouse=True)
def _aislar_overrides(monkeypatch, tmp_path):
    """Overrides de datos (tanda 4): ningún test lee ni escribe `data/overrides_fichas.json` de PROD."""
    import backend.agentes.overrides_fichas as ov
    monkeypatch.setattr(ov, "PATH", tmp_path / "overrides_fichas.json")


@pytest.fixture(autouse=True)
def _aislar_universo_ingesta(monkeypatch):
    """La ingesta asegura el ticker en el universo (24-12, caso SHMD): en tests, contra un ledger en memoria."""
    from contextlib import contextmanager

    from sqlalchemy import create_engine
    from sqlalchemy.orm import Session

    import ops.ingestar_dossier as ing
    from backend.ledger.models import crear_tablas
    engine = create_engine("sqlite:///:memory:", future=True)
    crear_tablas(engine)

    @contextmanager
    def _scope():
        with Session(engine, future=True) as s:
            yield s
            s.commit()
    monkeypatch.setattr(ing, "_SCOPE_UNIVERSO", _scope)
    return _scope


@pytest.fixture(autouse=True)
def _aislar_registro_corridas(monkeypatch, tmp_path):
    """30-12 (A6): el registro de cada llamada del PM y del Auditor va a tmp en los tests, nunca a data/corridas."""
    import backend.agentes.registro_corridas as rc
    monkeypatch.setattr(rc, "RAIZ", tmp_path / "corridas_llm")
