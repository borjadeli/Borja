"""Hook en vivo de la sombra P1 (doc 91 §8.ter): corre P1 en sombra por cada decisión real, append-only, SIN autoridad."""
from types import SimpleNamespace as _NS

import pytest

from backend.agentes.hook_sombra import (_d_de_accion, construir_records_sombra, registrar_sombra_de_decision)
from backend.agentes.ips import IPS


def _accion(ticker, accion, peso=0.0):
    return _NS(ticker=ticker, accion=accion, peso_objetivo=peso, dossier_hash=None)


def _decision(acciones):
    return _NS(acciones=acciones)


def _cfg():
    return IPS.cargar().cfg


def test_mapea_vocabulario_pm_a_sombra():
    d = _d_de_accion(_accion("X", "comprar", 0.08), verif="PASS", ctx=_NS(sector="E&P"), falsador_estructurado=False)
    assert d["accion"] == "abrir" and d["peso_objetivo"] == 0.08 and d["sig"]["sector"] == "E&P"
    assert _d_de_accion(_accion("Y", "recortar"), verif=None, ctx=None, falsador_estructurado=False)["accion"] == "reducir"
    assert _d_de_accion(_accion("Z", "caja"), verif=None, ctx=None, falsador_estructurado=False)["accion"] == "salir"


def test_apertura_sin_campos_economicos_queda_fail_closed():
    # una apertura (comprar) sin banda/falsador/métrica/tier estructurados (los emite el Analista, gated) → P1 NO autoriza.
    recs = construir_records_sombra(_decision([_accion("X", "comprar", 0.08)]),
                                    verifs={"X": "PASS"}, contexto={"X": _NS(sector="software")},
                                    fals_dossier={}, cfg=_cfg(), ciclo="2026-12-01")
    assert len(recs) == 1
    r = recs[0]
    assert r["shadow"]["permiso"] != "EJECUTAR"            # fail-closed: faltan campos portantes
    assert r["cambiaria_la_decision"] is True              # bloquea/difiere una compra → cambia la propuesta
    assert r["data_quality"]["missing_fields"]             # registra QUÉ faltó


def test_una_venta_no_se_bloquea_por_datos_faltantes():
    # las reducciones/salidas DIFIEREN o pasan ante info faltante, no se atrapan (asimetría fail-closed).
    recs = construir_records_sombra(_decision([_accion("X", "vender")]),
                                    verifs={"X": "FAIL"}, contexto={}, fals_dossier={}, cfg=_cfg(), ciclo="c1")
    assert recs[0]["shadow"]["permiso"] != "BLOQUEAR"      # vender nunca lo bloquea la falta de datos económicos


def test_registra_append_only_y_devuelve_cuenta(tmp_path):
    p = tmp_path / "shadow.jsonl"
    n = registrar_sombra_de_decision(_decision([_accion("X", "comprar", 0.08), _accion("Y", "mantener")]),
                                     verifs={"X": "PASS"}, contexto={"X": _NS(sector="E&P")},
                                     fals_dossier={}, cfg=_cfg(), ciclo="c1", path=p)
    assert n == 2 and p.exists()
    # append-only: una segunda corrida suma líneas, no reemplaza
    registrar_sombra_de_decision(_decision([_accion("Z", "comprar", 0.05)]),
                                 verifs={"Z": "PASS"}, contexto={}, fals_dossier={}, cfg=_cfg(), ciclo="c2", path=p)
    assert sum(1 for _ in p.open()) == 3


def test_best_effort_no_rompe_la_decision(monkeypatch, tmp_path):
    # si el logger explota, el hook NO propaga (la decisión real no se afecta) → devuelve 0.
    import backend.agentes.hook_sombra as hs
    monkeypatch.setattr(hs, "construir_records_sombra", lambda *a, **k: (_ for _ in ()).throw(RuntimeError("boom")))
    n = registrar_sombra_de_decision(_decision([_accion("X", "comprar", 0.08)]),
                                     verifs={}, contexto={}, fals_dossier={}, cfg=_cfg(), ciclo="c1", path=tmp_path / "s.jsonl")
    assert n == 0


def test_sin_acciones_no_escribe(tmp_path):
    p = tmp_path / "s.jsonl"
    assert registrar_sombra_de_decision(_decision([]), verifs={}, contexto={}, fals_dossier={}, cfg=_cfg(),
                                        ciclo="c1", path=p) == 0
    assert not p.exists()
