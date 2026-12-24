"""Puente de ingesta de dossiers hechos fuera de la API medida (ops.ingestar_dossier). Verifica que:
- las fuentes para el Verificador salen de las citas del dossier + archivo,
- el flujo reusa Verificador→caché→ficha (mockeando pack y verificador, hermético),
- un FAIL del Verificador marca la ficha ROTA (mismo contrato que el deep pago)."""
from __future__ import annotations

import json

import backend.agentes.schemas as sc
from ops import ingestar_dossier as ing

_META = sc.AgentMeta(agent="analista", prompt_version="v1", model="flat")
_ESC = sc.Escenario(tesis="t", supuestos=["a"], contraste_con_calculadoras="c")
_FALS = sc.Falsador(afirmacion="a", fecha_limite="2027-01-01", que_lo_mataria="b")


def _dossier(ticker="OKLO"):
    c1 = sc.Claim(claim_id="c1", contenido="x", tipo="hecho", source_url="https://sec.gov/a",
                  cited_text="c", materiality="central", verification="confirmed_by_filing")
    c2 = sc.Claim(claim_id="c2", contenido="y", tipo="hecho", source_url="https://ir.co/b",
                  cited_text="d", materiality="soporte", verification="confirmed_by_filing")
    return sc.Dossier(meta=_META, ticker=ticker, negocio_y_posicion_cuello="n", claims=[c1, c2],
                      tesis_claims_soporte=["c1"], valuacion_que_exige_el_precio="T*", bull=_ESC, bear=_ESC,
                      falsador=_FALS, conviccion_0_1=0.5)


def test_fuentes_de_dossier_mas_archivo(tmp_path):
    d = _dossier()
    f = tmp_path / "urls.txt"
    f.write_text("# comentario\nhttps://extra.com/x\nhttps://sec.gov/a\n", encoding="utf-8")
    fuentes = ing._fuentes_de(d, str(f))
    assert "https://sec.gov/a" in fuentes and "https://ir.co/b" in fuentes and "https://extra.com/x" in fuentes
    assert fuentes == sorted(set(fuentes))        # dedup + ordenado (sec.gov/a aparece en ambos, una sola vez)


def test_fuentes_solo_dossier():
    assert ing._fuentes_de(_dossier(), None) == ["https://ir.co/b", "https://sec.gov/a"]


class _Pack:
    puntos = []


def test_ingesta_no_persiste_en_modo_comparar(monkeypatch):
    # --comparar / persistir=False: corre el Verificador pero NO toca caché ni ficha.
    monkeypatch.setattr(ing.dp, "ensamblar", lambda tk, as_of=None: _Pack())
    vr = sc.VerificationReport(meta=_META, ticker="OKLO", checks=[], veredicto="pass")
    monkeypatch.setattr(ing, "_verificar_contra_pack", lambda *a, **k: vr)
    res = ing.ingestar("OKLO", _dossier(), ["https://sec.gov/a"], persistir=False)
    assert res["veredicto"] == "pass" and "verif" in res and "estado_ficha" not in res


def test_ingestar_rechaza_ticker_mismatch():
    # IA1 §3 (re-audit): ingestar() aborta si el dossier es de otra empresa (no asignar escenarios ajenos).
    import pytest
    with pytest.raises(ValueError, match="ticker mismatch"):
        ing.ingestar("MKSI", _dossier("OKLO"), [], persistir=True)


def test_ingesta_fail_marca_rota(monkeypatch):
    monkeypatch.setattr(ing.dp, "ensamblar", lambda tk, as_of=None: _Pack())
    vr = sc.VerificationReport(meta=_META, ticker="OKLO", checks=[], veredicto="fail",
                               motivos=["claim central sin procedencia"])
    monkeypatch.setattr(ing, "_verificar_contra_pack", lambda *a, **k: vr)
    escrito = {}
    import backend.agentes.ficha_store as fs
    monkeypatch.setattr(fs, "escribir_ficha_desde_dossier",
                        lambda tk, dossier, vered, **k: escrito.update(tk=tk, vered=vered))
    res = ing.ingestar("OKLO", _dossier(), [], persistir=True)
    assert res["estado_ficha"] == "ROTA" and escrito["vered"] == "fail"


def test_fixB_pasa_citas_nativas_al_verificador(monkeypatch):
    # Fix B (paridad goteo↔BORJA): _verificar_contra_pack reenvía las citas NATIVAS al Verificador (chequeo literal P1.2).
    from datetime import date
    cap = {}
    monkeypatch.setattr(ing, "verificar", lambda dossier, fuentes, **kw: cap.update(kw) or
                        sc.VerificationReport(meta=_META, ticker="OKLO", checks=[], veredicto="pass"))
    citas = [{"url": "https://sec.gov/a", "cited_text": "revenue was $100M"}]
    ing._verificar_contra_pack(_dossier(), ["https://sec.gov/a"], _Pack(), date.today(), citas)
    assert cap.get("citas_nativas") == citas


def test_fixB_sin_citas_marca_cobertura_parcial(monkeypatch):
    # Fix B: sin citas nativas el goteo verifica MENOS que BORJA → la ficha lo dice honestamente (no finge paridad).
    import backend.agentes.ficha_store as fs
    import ops.backfill_fichas as bf
    monkeypatch.setattr(ing.dp, "ensamblar", lambda tk, as_of=None: _Pack())
    monkeypatch.setattr(ing, "_verificar_contra_pack",
                        lambda *a, **k: sc.VerificationReport(meta=_META, ticker="OKLO", checks=[], veredicto="pass"))
    monkeypatch.setattr(ing, "hash_pack", lambda p: "h")

    class _Cache:
        def __init__(self, *a): pass
        def guardar(self, *a, **k): pass
    monkeypatch.setattr(ing, "CacheDossiers", _Cache)
    monkeypatch.setattr(bf, "_datos_de_pack", lambda tk, as_of=None: {})
    cap = {}
    monkeypatch.setattr(fs, "escribir_ficha_desde_dossier",
                        lambda tk, dossier, vered, **k: cap.update(notas=k.get("notas")) or None)
    ing.ingestar("OKLO", _dossier(), ["https://sec.gov/a"], citas=None, persistir=True)
    assert any("cobertura de verificación PARCIAL" in n for n in (cap["notas"] or []))
    cap.clear()
    ing.ingestar("OKLO", _dossier(), ["https://sec.gov/a"],
                 citas=[{"url": "https://sec.gov/a", "cited_text": "x"}], persistir=True)
    assert not any("cobertura de verificación PARCIAL" in n for n in (cap["notas"] or []))


def test_main_rechaza_ticker_que_no_coincide(tmp_path, capsys):
    p = tmp_path / "d.json"
    p.write_text(json.dumps(_dossier("OKLO").model_dump(mode="json")), encoding="utf-8")
    assert ing.main(["MP", str(p)]) == 1          # el dossier es de OKLO, se pidió MP → rechaza


def test_main_adjunta_memo_de_archivo(tmp_path, monkeypatch):
    # Flujo goteo (doc 101): --memo adjunta el análisis en prosa al dossier → se persiste al cache (leer_memo del PM).
    p = tmp_path / "d.json"
    p.write_text(json.dumps(_dossier("OKLO").model_dump(mode="json")), encoding="utf-8")
    m = tmp_path / "memo.md"
    m.write_text("Análisis profundo de OKLO: la tesis es X, el puente exige Y, falsador Z.", encoding="utf-8")
    capturado = {}
    monkeypatch.setattr(ing, "ingestar", lambda tk, dossier, fuentes, **k:
                        capturado.update(memo=dossier.memo) or {"veredicto": "pass", "motivos": []})
    ing.main(["OKLO", str(p), "--memo", str(m)])
    assert capturado["memo"] and capturado["memo"].startswith("Análisis profundo de OKLO")


def test_goteo_estampa_la_version_del_marco_sectorial():
    """Bug 2026-12-21: la plantilla del goteo estampaba `metodo_2026-12` → los deeps frescos le llegaban al PM como
    'contexto sectorial LEGACY'. La ingesta estampa la versión real del prompt vigente (solo a dossiers flat)."""
    from backend.agentes.analista import PROMPT_VERSION, es_marco_sectorial
    d = _dossier()
    d.meta = d.meta.model_copy(update={"prompt_version": "metodo_2026-12"})
    ing._normalizar_version_goteo(d)
    assert d.meta.prompt_version == "analista_v1_flat-" + PROMPT_VERSION.rsplit("-", 1)[-1]
    assert es_marco_sectorial(d.meta.prompt_version)
    pago = _dossier()
    pago.meta = sc.AgentMeta(agent="analista", prompt_version="analista_v1", model="claude-opus-5-5")
    ing._normalizar_version_goteo(pago)                     # un deep pago NO se toca (su versión es la que es)
    assert pago.meta.prompt_version == "analista_v1"


def test_ingesta_asegura_el_ticker_en_el_universo(_aislar_universo_ingesta):
    # 24-12 (caso SHMD): una ficha ingerida por el goteo sin pasar por ops.solicitar quedaba fuera de nx_empresa
    from backend.ledger.models import NxEmpresa
    ing._asegurar_universo("ACME")
    ing._asegurar_universo("ACME")                       # idempotente
    with _aislar_universo_ingesta() as s:
        e = s.get(NxEmpresa, "ACME")
        assert e is not None and e.fuente_ingreso == "goteo"
