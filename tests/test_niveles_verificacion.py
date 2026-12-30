"""Niveles de verificación (auditoría tanda 2, IA1 §10): cuántos números se contrastaron y contra qué."""
from datetime import date

from backend.agentes import schemas as sc
from backend.agentes.provenance import DataKind, DataPoint, Source
from backend.agentes.verificador import resumen_verificacion, texto_verificacion, verificar
from tests.test_bear_verificador import _dossier

_META = sc.AgentMeta(agent="verificador", prompt_version="v1", model="det")


def _dp(value, fuente):
    return DataPoint(entity="ERO", metric="liquidez", value=value, unit="USD", kind=DataKind.ORIGINAL,
                     source=Source(name=fuente), period_type="instant")


def _claim_num(cid="c1"):
    return sc.Claim(claim_id=cid, contenido="liquidez $114M", tipo="hecho", source_url="https://sec.gov/a",
                    cited_text="x", source_date="2026-03-30", known_at="2026-03-30", materiality="central",
                    verification="confirmed_by_filing", ref_metrica="liquidez", valor_num=114.0, escala="M",
                    periodo="instant")


def test_match_contra_yahoo_no_se_etiqueta_como_xbrl():
    """Caso ERO: la referencia del pack era Yahoo quoteSummary; el motivo decía 'XBRL: coincide'."""
    r = verificar(_dossier([_claim_num()], soporte=["c1"]), ["https://sec.gov/a"],
                  pack={"liquidez": _dp(114_053_000, "Yahoo quoteSummary")})
    ch = r.checks[0]
    assert ch.motivo.startswith("dato de mercado (Yahoo quoteSummary): coincide") and ch.ref_fuente == "Yahoo quoteSummary"
    res = resumen_verificacion(r)
    assert (res["vs_filing"], res["vs_mercado"], res["nivel"]) == (0, 1, "numérica vs dato de mercado")
    xb = verificar(_dossier([_claim_num()], soporte=["c1"]), ["https://sec.gov/a"],
                   pack={"liquidez": _dp(114_053_000, "SEC XBRL (companyfacts)")})
    assert xb.checks[0].motivo.startswith("XBRL: coincide")
    assert resumen_verificacion(xb)["vs_filing"] == 1


def _rep(ticker, motivos, numeros_ok=None):
    checks = [sc.Check(claim_id=f"c{i}", procedencia_ok=True, numeros_ok=(numeros_ok or {}).get(i, True),
                       es_declaracion_corporativa=False, dato_vigente=True, motivo=m) for i, m in enumerate(motivos)]
    return sc.VerificationReport(meta=_META, ticker=ticker, checks=checks, veredicto="pass")


def test_texto_distingue_pass_con_numeros_de_pass_documental():
    hims = _rep("HIMS", ["XBRL: coincide (8.9e8 ≈ 8.9e8)"] * 3 + ["procedencia trazable (primaria_regulatoria)"] * 5)
    ero = _rep("ERO", ["procedencia trazable (primaria_regulatoria)"] * 8)
    assert texto_verificacion(resumen_verificacion(hims)) == "admisión técnica PASS · cobertura numérica 3/8 vs filing"
    assert texto_verificacion(resumen_verificacion(ero)) == \
        "admisión técnica PASS · cobertura numérica: ninguna (0/8; solo documental)"


def test_reporte_viejo_de_extranjera_sin_sec_no_cuenta_como_filing():
    viejo = _rep("BESI.AS", ["XBRL: coincide (1 ≈ 1)", "XBRL: difiere: claim 2 vs XBRL 3", "procedencia trazable (x)"],
                 numeros_ok={1: False})
    res = resumen_verificacion(viejo)
    assert (res["vs_filing"], res["vs_mercado"], res["contradicen"]) == (0, 1, 1)
    assert texto_verificacion(res) == ("admisión técnica PASS · cobertura numérica: 0 vs filing, 1/3 solo vs dato de mercado · 1 no coincide "
                                       "(c1: XBRL: difiere: claim 2 vs XBRL 3)")


def test_30dic_el_rotulo_dice_que_claim_no_coincide_y_que_dice():
    """IA2 H6 (AG1.DE): "1 contradicen" sin decir cuál. El claim c8 corregía un dato del pack (TTM mal rotulado)."""
    from types import SimpleNamespace as NS
    rep = _rep("AG1.DE", ["procedencia trazable (x)", "dato de mercado (Yahoo quoteSummary): difiere: claim 8.751e+09 "
                                                     "vs XBRL 1.001e+10"], numeros_ok={1: False})
    dos = NS(claims=[NS(claim_id="c1", contenido="Ingresos FY2025 €8.172,6M; el revenue del pack es el TTM mal rotulado")])
    txt = texto_verificacion(resumen_verificacion(rep, dos))
    assert "1 no coincide (c1 «Ingresos FY2025 €8.172,6M; el revenue del pack es el TTM" in txt
    assert "difiere: claim 8.751e+09" in txt


def test_el_packet_muestra_el_nivel_en_la_linea_de_la_ficha():
    from backend.agentes.packet_pm import construir_packet, render_packet
    from tests.test_packet_pm import _ficha
    pack = construir_packet(fichas={"OKLO": _ficha("OKLO", 18.0)}, posiciones={}, caja_pct=1.0, equity=1e5,
                            as_of=date(2026, 12, 21),
                            dossiers={"OKLO": {"fecha": "2026-12-21", "veredicto": "pass",
                                               "verificacion": "PASS · solo documental (0/8 números contrastados)"}})
    assert "verif PASS · solo documental (0/8 números contrastados)" in render_packet(pack)
