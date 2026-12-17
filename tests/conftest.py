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
