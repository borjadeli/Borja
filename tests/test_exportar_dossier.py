"""Export de un dossier cacheado (ops.exportar_dossier) — la contraparte de ingestar_dossier.
Verifica que el export incluye el memo + veredicto y que el JSON re-valida contra schemas.Dossier (round-trip)."""
from __future__ import annotations

import json
from datetime import date

import backend.agentes.schemas as sc
from backend.agentes.orquestador import CacheDossiers
from ops import exportar_dossier as exp

_META = sc.AgentMeta(agent="analista", prompt_version="v1", model="flat")
_ESC = sc.Escenario(tesis="t", supuestos=["a"], contraste_con_calculadoras="c")
_FALS = sc.Falsador(afirmacion="a", fecha_limite="2027-01-01", que_lo_mataria="b")


def _dossier(ticker="OKLO", memo="memo profundo de OKLO"):
    c1 = sc.Claim(claim_id="c1", contenido="x", tipo="hecho", source_url="https://sec.gov/a",
                  cited_text="c", materiality="central", verification="confirmed_by_filing")
    return sc.Dossier(meta=_META, ticker=ticker, negocio_y_posicion_cuello="n", claims=[c1],
                      tesis_claims_soporte=["c1"], valuacion_que_exige_el_precio="T*", bull=_ESC, bear=_ESC,
                      falsador=_FALS, conviccion_0_1=0.5, memo=memo)


def _verif(veredicto="pass"):
    return sc.VerificationReport(meta=_META, ticker="OKLO", veredicto=veredicto, motivos=["m1"])


def _cache_con(tmp_path, dossier):
    path = tmp_path / "cache.json"
    c = CacheDossiers(path)
    c.guardar(dossier.ticker, "hash123", dossier, _verif(), date(2026, 12, 15))
    return path


def test_export_incluye_memo_y_veredicto(tmp_path, monkeypatch):
    monkeypatch.setattr(exp, "_CACHE_PATH", _cache_con(tmp_path, _dossier()))
    payload = exp.exportar("OKLO")
    assert payload is not None
    assert payload["veredicto"] == "pass"
    assert payload["dossier"]["memo"] == "memo profundo de OKLO"
    assert payload["hash"] == "hash123"


def test_export_round_trip_revalida_como_dossier(tmp_path, monkeypatch):
    # el JSON exportado tiene que volver a validar como schemas.Dossier (ingestar_dossier lo re-toma tal cual).
    monkeypatch.setattr(exp, "_CACHE_PATH", _cache_con(tmp_path, _dossier()))
    payload = exp.exportar("OKLO")
    d2 = sc.Dossier.model_validate(payload["dossier"])
    assert d2.ticker == "OKLO" and d2.memo == "memo profundo de OKLO"


def test_export_sin_cache_devuelve_none(tmp_path, monkeypatch):
    monkeypatch.setattr(exp, "_CACHE_PATH", tmp_path / "vacio.json")
    assert exp.exportar("ZZZ") is None
    assert exp.main(["ZZZ"]) == 1


def test_main_escribe_salida_y_memo_aparte(tmp_path, monkeypatch):
    monkeypatch.setattr(exp, "_CACHE_PATH", _cache_con(tmp_path, _dossier()))
    out = tmp_path / "ichr.json"
    memo_md = tmp_path / "ichr_memo.md"
    assert exp.main(["OKLO", "--salida", str(out), "--memo-aparte", str(memo_md)]) == 0
    reload = json.loads(out.read_text(encoding="utf-8"))
    assert reload["dossier"]["ticker"] == "OKLO"
    assert memo_md.read_text(encoding="utf-8").startswith("memo profundo")
