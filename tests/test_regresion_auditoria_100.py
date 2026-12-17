"""Regresión de la auditoría ICHR/MKSI (doc 100) con los casos REALES del export del 14/12.

Los `xfail(strict=True)` documentan huecos que el commit ce59a70 todavía no cierra: hoy fallan "como se
espera"; cuando el arreglo entre, pasan y pytest avisa (XPASS estricto = rojo) para que les saques el xfail.
Ubicación sugerida: tests/test_regresion_auditoria_100.py
"""
from datetime import date

import pytest

from backend.agentes import schemas as sc
from backend.agentes.data_pack import fuente_valuacion
from backend.agentes.provenance import DataKind, DataPoint, Source
from backend.agentes.verificador import verificar

_META = sc.AgentMeta(agent="analista", prompt_version="v1", model="claude-opus-5-5")
_ESC = sc.Escenario(tesis="t", supuestos=["a"], contraste_con_calculadoras="vs T*")
_VARA = sc.VaraExterna(tipo="competitivo", metrica="m", umbral="u", comparador="c", fuente_medicion="f",
                       accion_si_dispara="a")
_FALS = sc.Falsador(afirmacion="x", fecha_limite="2027-12-31", que_lo_mataria="y", vara_externa=_VARA)

EX99_Q3 = "https://www.sec.gov/Archives/edgar/data/0001049502/000119312526447410/mksi-ex99_1.htm"
TENQ_Q2 = "https://www.sec.gov/Archives/edgar/data/0001049502/000119312526337821/mksi-20260630.htm"
ULTIMO_FILING = date(2026, 11, 5)      # 8-K/10-Q del Q3 2026 de MKS
HOY = date(2026, 12, 15)


def _dossier(claims):
    return sc.Dossier(meta=_META, ticker="MKSI", negocio_y_posicion_cuello="WFE",
                      claims=claims, tesis_claims_soporte=[c.claim_id for c in claims],
                      valuacion_que_exige_el_precio="x", bull=_ESC, bear=_ESC, red_flags=[],
                      falsador=_FALS, conviccion_0_1=0.45)


def _claim(cid, url, metrica, valor, escala, source_date, periodo="instant"):
    return sc.Claim(claim_id=cid, contenido=f"{metrica} {valor}{escala}", tipo="hecho", source_url=url,
                    cited_text="x", source_date=source_date, known_at=source_date, materiality="central",
                    verification="confirmed_by_filing", ref_metrica=metrica, valor_num=valor, escala=escala,
                    periodo=periodo)


def _dp(metric, value, *, period_end, known_at, source="SEC XBRL", note=None, xbrl_tag=None):
    return DataPoint(entity="MKSI", metric=metric, value=value, unit="USD", kind=DataKind.ORIGINAL,
                     source=Source(name=source), period_type="instant", period_end=period_end,
                     known_at=known_at, note=note, xbrl_tag=xbrl_tag)


# --- 1. Caja MKSI: el pack desfasado coincide con el claim equivocado --------------------------------------

def test_mksi_caja_pack_desfasado_no_confirma():
    claim = _claim("c1", EX99_Q3, "cash", 511.0, "M", "2026-11-05")
    pack = {"cash": _dp("cash", 511_000_000, period_end=date(2026, 3, 31), known_at=date(2026, 5, 7))}
    r = verificar(_dossier([claim]), [EX99_Q3], pack=pack, ultimo_filing_periodico=ULTIMO_FILING, hoy=HOY)
    assert r.veredicto != "pass"


def test_mksi_caja_pack_correcto_contradice():
    # Guarda: con el pack del Q3 ($676M) la regla de contraste existente ya da FAIL.
    claim = _claim("c1", EX99_Q3, "cash", 511.0, "M", "2026-11-05")
    pack = {"cash": _dp("cash", 676_000_000, period_end=date(2026, 9, 30), known_at=ULTIMO_FILING)}
    r = verificar(_dossier([claim]), [EX99_Q3], pack=pack, ultimo_filing_periodico=ULTIMO_FILING, hoy=HOY)
    assert r.veredicto == "fail"


def test_fy_flujo_cerrado_no_es_dato_viejo():
    # re-audit doc 101 (operador: "son todas empresas públicas, la info está"): un flujo de AÑO FISCAL CERRADO
    # (periodo="FY") que matchea el XBRL NO debe anularse como "dato viejo" solo porque su dato del pack (del 10-K)
    # es anterior al último 10-Q. Caso real: C6 de ICHR (FCF FY2025) caía a REVIEW pese a coincidir con el XBRL.
    claim = _claim("c6", TENQ_Q2, "revenue", 947.6, "M", "2026-02-20", periodo="FY")
    pack = {"revenue": _dp("revenue", 947_652_000, period_end=date(2025, 12, 31), known_at=date(2026, 2, 20))}
    r = verificar(_dossier([claim]), [TENQ_Q2], pack=pack, ultimo_filing_periodico=ULTIMO_FILING, hoy=HOY)
    assert r.veredicto == "pass"                       # confirmado por XBRL (el FY cerrado no se vence)
    assert not any("dato viejo" in m for m in r.motivos)


def test_instant_sigue_venciendo_aunque_matchee():
    # contraparte (protección MKSI intacta): un SALDO point-in-time (periodo="instant") cuyo dato del pack es
    # anterior al último filing SÍ se anula como stale aunque matchee (el 10-Q nuevo lo supersede).
    claim = _claim("c1", EX99_Q3, "cash", 511.0, "M", "2026-05-07", periodo="instant")
    pack = {"cash": _dp("cash", 511_000_000, period_end=date(2026, 3, 31), known_at=date(2026, 5, 7))}
    r = verificar(_dossier([claim]), [EX99_Q3], pack=pack, ultimo_filing_periodico=ULTIMO_FILING, hoy=HOY)
    assert r.veredicto != "pass"


# --- 2. Override circular: el mismo flujo escribe el override y el claim que lo "confirma" ------------------

def test_override_manual_no_autoconfirma():
    claim = _claim("c1", TENQ_Q2, "long_term_debt", 4.05, "B", "2026-08-06")
    pack = {"long_term_debt": _dp("long_term_debt", 4_050_000_000, period_end=date(2026, 9, 30),
                                  known_at=ULTIMO_FILING, source="override manual",
                                  note="OVERRIDE MANUAL — deuda total")}
    r = verificar(_dossier([claim]), [TENQ_Q2], pack=pack, ultimo_filing_periodico=ULTIMO_FILING, hoy=HOY)
    assert r.veredicto != "pass"


# --- 3. EV sin deuda corriente (por eso MKSI daba $2,38B de deuda) -----------------------------------------

def test_ev_incluye_deuda_corriente():
    q3 = dict(period_end=date(2026, 9, 30), known_at=ULTIMO_FILING)
    # la deuda LP viene del tag NONCURRENT (2.377B excluye lo corriente) → el EV suma la corriente aparte. Si
    # viniera del tag total `LongTermDebt` (que ya la incluye), NO se suma (fix del doble conteo, IA2 doc 101).
    puntos = [_dp("market_cap", 13_458_000_000, **q3), _dp("liquidez", 676_000_000, **q3),
              _dp("long_term_debt", 2_377_000_000, xbrl_tag="LongTermDebtNoncurrent", **q3),
              _dp("debt_current", 1_400_000_000, **q3)]
    ev = next(p for p in fuente_valuacion("MKSI", HOY, puntos) if p.metric == "enterprise_value")
    assert ev.value == pytest.approx(13_458e6 + 2_377e6 + 1_400e6 - 676e6, rel=0.001)


def test_ev_no_doble_cuenta_cuando_lp_es_tag_total():
    # IA2 doc 101: si long_term_debt vino del tag TOTAL (LongTermDebt, que YA incluye la porción corriente),
    # NO se suma debt_current (regresión que introdujo mi fix B). MKSI real: 13229 + 3850 − 676 = 16403, no 17577.
    q3 = dict(period_end=date(2026, 9, 30), known_at=ULTIMO_FILING)
    puntos = [_dp("market_cap", 13_229_000_000, **q3), _dp("liquidez", 676_000_000, **q3),
              _dp("long_term_debt", 3_850_000_000, xbrl_tag="LongTermDebt", **q3),
              _dp("debt_current", 1_400_000_000, **q3)]
    ev = next(p for p in fuente_valuacion("MKSI", HOY, puntos) if p.metric == "enterprise_value")
    assert ev.value == pytest.approx(13_229e6 + 3_850e6 - 676e6, rel=0.001)   # NO suma los 1,4B corrientes


def test_deuda_neta_unica_incluye_corriente_igual_que_ev():
    # IA1 §2 (re-audit): la deuda_neta determinista del pack incluye la corriente (misma deuda total que el EV) →
    # la ficha deja de usar long_term_debt − liquidez (que omitía la corriente).
    q3 = dict(period_end=date(2026, 9, 30), known_at=ULTIMO_FILING)
    puntos = [_dp("market_cap", 10_000_000_000, **q3), _dp("liquidez", 500_000_000, **q3),
              _dp("long_term_debt", 2_000_000_000, xbrl_tag="LongTermDebtNoncurrent", **q3),
              _dp("debt_current", 300_000_000, **q3)]
    out = {p.metric: p for p in fuente_valuacion("X", HOY, puntos)}
    assert out["deuda_total"].value == pytest.approx(2_300_000_000, rel=0.001)     # LP 2000 + corriente 300
    assert out["deuda_neta"].value == pytest.approx(1_800_000_000, rel=0.001)       # − liquidez 500
    assert out["enterprise_value"].value == pytest.approx(10_000e6 + 2_300e6 - 500e6, rel=0.001)  # misma deuda


def test_mid_cycle_sobre_record_se_marca():
    # IA2 (re-audit doc 101): un mid-cycle normalizado por ENCIMA del récord histórico de la serie → NOTA (es
    # expansión, no normalización — error clase doc 100 en el campo guardado).
    uw = sc.Underwriting(mid_cycle_metrica_usd=1.3e9, mid_cycle_tipo="ebitda", status="COMPLETE")
    d = _dossier([_claim("c1", EX99_Q3, "cash", 511.0, "M", "2026-11-05")])
    d.underwriting = uw
    pack = {"cash": _dp("cash", 511_000_000, period_end=date(2026, 9, 30), known_at=ULTIMO_FILING),
            "ebitda_proxy_record_fy": _dp("ebitda_proxy_record_fy", 1_040_000_000,
                                          period_end=date(2025, 12, 31), known_at=ULTIMO_FILING)}
    r = verificar(d, [EX99_Q3], pack=pack, ultimo_filing_periodico=ULTIMO_FILING, hoy=HOY)
    assert any("mid-cycle" in n and "SUPERA" in n for n in r.notas)


def test_ev_capital_lease_es_noncurrent_suma_corriente():
    # re-audit doc 101 (BUG-1): `LongTermDebtAndCapitalLeaseObligations` es NO-CORRIENTE ("classified as noncurrent"
    # en US-GAAP; FASB tiene `...IncludingCurrentMaturities` aparte para la variante total). Estaba mal clasificado
    # como total → el EV sub-contaba la deuda corriente. Ahora suma debt_current como con LongTermDebtNoncurrent.
    q3 = dict(period_end=date(2026, 9, 30), known_at=ULTIMO_FILING)
    puntos = [_dp("market_cap", 10_000_000_000, **q3), _dp("liquidez", 500_000_000, **q3),
              _dp("long_term_debt", 2_000_000_000, xbrl_tag="LongTermDebtAndCapitalLeaseObligations", **q3),
              _dp("debt_current", 300_000_000, **q3)]
    ev = next(p for p in fuente_valuacion("X", HOY, puntos) if p.metric == "enterprise_value")
    assert ev.value == pytest.approx(10_000e6 + 2_000e6 + 300e6 - 500e6, rel=0.001)   # SÍ suma la corriente
