"""Tests del data pack assembler (v2 Fase 3). Sin red — se inyecta el snapshot/fuentes."""
from dataclasses import dataclass
from datetime import date

from backend.agentes import data_pack as dp
from backend.agentes.provenance import DataKind

AS_OF = date(2026, 10, 26)


@dataclass
class FakeSnap:
    ticker: str
    precio_actual: float | None
    volumen_diario_promedio_30d: float | None
    market_cap: float | None
    shares_outstanding: float | None = None
    currency: str = "USD"
    max_52s: float | None = None
    min_52s: float | None = None


def _fuente_fake(snap):
    return lambda tk, as_of: dp.fuente_mercado(tk, as_of, snapshot_fn=lambda _t: snap)


def test_ultimo_filing_periodico_estructural():
    # doc 101 (fino IA): el proxy es ESTRUCTURAL por document_type, no "xbrl" in source.name.
    from backend.agentes.provenance import DataPoint, Source
    def _p(known, doc, kind=DataKind.ORIGINAL):
        return DataPoint(entity="X", metric="m", value=1.0, kind=kind, known_at=known,
                         source=Source(name="n", document_type=doc))
    puntos = [
        _p(date(2026, 5, 7), "10-Q"),                                   # filing periódico (viejo)
        _p(date(2026, 9, 30), "10-K"),                                  # filing periódico MÁS NUEVO
        _p(date(2026, 11, 1), "8-K"),                                   # evento, NO periódico → se ignora
        _p(date(2026, 12, 1), "serie", kind=DataKind.DERIVED),          # serie derivada (known_at=hoy) → se ignora
    ]
    assert dp.ultimo_filing_periodico(puntos) == date(2026, 9, 30)      # el 10-K, no el 8-K ni la serie
    assert dp.ultimo_filing_periodico([]) is None


def test_fuente_mercado_tagea_procedencia():
    snap = FakeSnap("OKLO", precio_actual=50.0, volumen_diario_promedio_30d=3e7,
                    market_cap=4.9e9, shares_outstanding=1e8)
    pack = dp.ensamblar("oklo", as_of=AS_OF, fuentes=[_fuente_fake(snap)], fuentes_derivadas=[])
    metrics = {p.metric: p for p in pack.puntos}
    assert pack.ticker == "OKLO"
    assert metrics["market_cap"].value == 4.9e9
    assert metrics["market_cap"].kind == DataKind.ORIGINAL        # vino del feed
    assert all(p.known_at == AS_OF for p in pack.puntos)          # point-in-time
    assert metrics["precio"].source.document_type == "api"


def test_fuente_mercado_emite_52s_y_caida_desde_maximo():
    # doc 101/IA2: el máximo-52s y la caída desde el pico van al pack como DATO FIJO (el Analista los buscaba,
    # a veces mal — tomó el precio del ATM como pico en ICHR). caída = precio/máximo − 1 (ratio).
    snap = FakeSnap("ICHR", precio_actual=25.0, volumen_diario_promedio_30d=3e7, market_cap=9.4e8,
                    shares_outstanding=3.7e7, max_52s=113.58, min_52s=20.0)
    pack = dp.ensamblar("ICHR", as_of=AS_OF, fuentes=[_fuente_fake(snap)], fuentes_derivadas=[])
    m = {p.metric: p for p in pack.puntos}
    assert m["max_52s"].value == 113.58 and m["min_52s"].value == 20.0
    assert m["caida_desde_maximo"].value == round(25.0 / 113.58 - 1, 4)   # ≈ -0.78 (no el −65% mal medido)
    assert m["caida_desde_maximo"].kind == DataKind.DERIVED


def test_market_cap_derivado_si_falta_en_el_feed():
    snap = FakeSnap("X", precio_actual=10.0, volumen_diario_promedio_30d=2e6,
                    market_cap=None, shares_outstanding=5e8)
    pack = dp.ensamblar("X", as_of=AS_OF, fuentes=[_fuente_fake(snap)])
    mc = next(p for p in pack.puntos if p.metric == "market_cap")
    assert mc.value == 10.0 * 5e8
    assert mc.kind == DataKind.DERIVED
    assert mc.inputs == ["precio", "shares_outstanding"]          # deja rastro de insumos


def test_snapshot_none_no_rompe():
    pack = dp.ensamblar("X", as_of=AS_OF, fuentes=[_fuente_fake(None)], fuentes_derivadas=[])
    assert pack.puntos == []


def test_fuente_que_falla_no_tumba_el_pack():
    def rota(tk, as_of):
        raise RuntimeError("boom")
    snap = FakeSnap("X", 10.0, 2e6, 1e9, 1e8)
    pack = dp.ensamblar("X", as_of=AS_OF, fuentes=[rota, _fuente_fake(snap)])
    assert any(p.metric == "market_cap" for p in pack.puntos)     # la buena igual entró


def test_datapoint_no_defaultea_a_confirmed_filing():
    # auditoría P1: un DataPoint sin `verification` NO debe quedar como confirmed_by_filing (marcaría datos de
    # mercado como "confirmados por filing"). Default seguro = None (no aseverado).
    from backend.agentes.provenance import DataPoint, Source
    p = DataPoint(entity="OKLO", metric="precio", value=27.37, source=Source(name="Yahoo", document_type="api"))
    assert p.verification is None


def test_fuente_mercado_no_queda_confirmada_por_filing():
    snap = FakeSnap("OKLO", precio_actual=27.37, volumen_diario_promedio_30d=1e7,
                    market_cap=5e9, shares_outstanding=1.8e8)
    pts = dp.fuente_mercado("OKLO", date(2026, 10, 27), snapshot_fn=lambda _t: snap)
    assert pts and all(p.verification is None for p in pts)   # precios/market cap NO son confirmed_by_filing


# --------------------------------------------------------------------------- fuente_xbrl (P1 paso 1)
def _facts():
    inst = lambda val, end, filed, form, fy, fp, accn: {  # noqa: E731
        "val": val, "end": end, "filed": filed, "form": form, "fy": fy, "fp": fp, "accn": accn}
    dur = lambda val, start, end, filed, form, fy, fp, accn: {  # noqa: E731
        "val": val, "start": start, "end": end, "filed": filed, "form": form, "fy": fy, "fp": fp, "accn": accn}
    return {"facts": {
        "us-gaap": {
            "CashAndCashEquivalentsAtCarryingValue": {"units": {"USD": [
                inst(1000, "2025-12-31", "2026-03-01", "10-K", 2025, "FY", "a-fy25"),
                inst(1644, "2026-06-30", "2026-08-01", "10-Q", 2026, "Q2", "a-q2"),
            ]}},
            "OperatingIncomeLoss": {"units": {"USD": [
                dur(-139, "2025-01-01", "2025-12-31", "2026-03-01", "10-K", 2025, "FY", "a-fy25"),   # FY ~365d
                dur(-73, "2026-04-01", "2026-06-30", "2026-08-01", "10-Q", 2026, "Q2", "a-q2"),       # Q ~90d
            ]}},
        },
        "dei": {"EntityCommonStockSharesOutstanding": {"units": {"shares": [
            inst(186_000_000, "2026-08-04", "2026-08-05", "10-Q", 2026, "Q2", "a-q2")]}}},
    }}


def _xbrl(ticker, as_of):
    return dp.fuente_xbrl(ticker, as_of, companyfacts_fn=lambda _c: _facts(), cik_fn=lambda _t: "0000000000")


def test_xbrl_point_in_time_trae_lo_ultimo():
    pts = {p.metric: p for p in _xbrl("OKLO", date(2026, 10, 27))}
    assert pts["cash"].value == 1644 and pts["cash"].known_at == date(2026, 8, 1)       # Q2-26, no FY25
    assert pts["cash"].kind == DataKind.ORIGINAL and "a-q2" in pts["cash"].note
    assert pts["shares_outstanding"].value == 186_000_000


def _facts_deuda_stale():
    inst = lambda val, end, filed, form, fy, fp, accn: {  # noqa: E731
        "val": val, "end": end, "filed": filed, "form": form, "fy": fy, "fp": fp, "accn": accn}
    return {"facts": {"us-gaap": {
        # el tag PRIORITARIO (LongTermDebtNoncurrent) quedó VIEJO (2022); otro de MENOR prioridad tiene dato FRESCO
        "LongTermDebtNoncurrent": {"units": {"USD": [
            inst(723_000, "2022-03-31", "2022-03-23", "10-K", 2021, "FY", "stale")]}},
        "LongTermDebt": {"units": {"USD": [
            inst(11_901_000, "2026-09-30", "2026-11-02", "10-Q", 2026, "Q3", "fresco")]}},
    }}}


def test_xbrl_emit_primero_prefiere_fresco_sobre_stale():
    # guard de frescura (destapado por el A/B con RXRX, 2026-11): un tag prioritario STALE (2022) NO debe tapar
    # uno fresco (2026). Antes emit_primero tomaba el primero-con-dato (el stale).
    pts = {p.metric: p for p in dp.fuente_xbrl("RXRX", date(2026, 11, 19),
                                               companyfacts_fn=lambda _c: _facts_deuda_stale(), cik_fn=lambda _t: "0")}
    assert pts["long_term_debt"].value == 11_901_000            # el FRESCO, no el stale de 2022
    assert pts["long_term_debt"].known_at == date(2026, 11, 2)


def test_xbrl_anti_look_ahead():
    # as_of antes del filing del Q2 → solo se ve FY25 (filed 2026-03-01 <= as_of)
    pts = {p.metric: p for p in _xbrl("OKLO", date(2026, 5, 1))}
    assert pts["cash"].value == 1000 and pts["cash"].known_at == date(2026, 3, 1)


def test_xbrl_duracion_toma_el_ano_fiscal_no_el_trimestre():
    pts = {p.metric: p for p in _xbrl("OKLO", date(2026, 10, 27))}
    assert pts["operating_income_loss"].value == -139 and pts["operating_income_loss"].period_type == "FY"


def _facts_cashflow():
    dur = lambda val, start, end, filed, form, fy, fp, accn: {  # noqa: E731
        "val": val, "start": start, "end": end, "filed": filed, "form": form, "fy": fy, "fp": fp, "accn": accn}
    return {"facts": {"us-gaap": {
        "NetCashProvidedByUsedInOperatingActivities": {"units": {"USD": [
            dur(400, "2025-01-01", "2025-12-31", "2026-02-20", "10-K", 2025, "FY", "fy25"),     # FY2025 completo
            dur(300, "2025-01-01", "2025-09-30", "2025-11-03", "10-Q", 2025, "Q3", "9m25"),     # 9M 2025
            dur(588, "2026-01-01", "2026-09-30", "2026-11-05", "10-Q", 2026, "Q3", "9m26"),     # 9M 2026 (el último)
        ]}},
    }}}


def _facts_pnl_dual():
    # P&L: el 10-Q taguea el 3M standalone Y el 9M acumulado con el MISMO end/filed (caso que rompía el _ytd).
    dur = lambda val, start, end, filed, form, fy, fp, accn: {  # noqa: E731
        "val": val, "start": start, "end": end, "filed": filed, "form": form, "fy": fy, "fp": fp, "accn": accn}
    return {"facts": {"us-gaap": {
        "OperatingIncomeLoss": {"units": {"USD": [
            dur(120, "2025-01-01", "2025-12-31", "2026-02-20", "10-K", 2025, "FY", "fy25"),
            dur(90, "2026-01-01", "2026-09-30", "2026-11-05", "10-Q", 2026, "Q3", "9m26"),    # 9M acumulado
            dur(30, "2026-07-01", "2026-09-30", "2026-11-05", "10-Q", 2026, "Q3", "q3only"),  # 3M standalone (mismo end/filed)
        ]}},
    }}}


def test_ytd_toma_el_acumulado_no_el_trimestre():
    # self-review (re-audit doc 101): cuando coexisten 3M y 9M con el mismo end/filed, _ytd debe tomar el 9M (duración
    # más larga), no el trimestre discreto — antes el desempate era arbitrario y podía emitir el Q3 mal etiquetado.
    pts = {p.metric: p for p in dp.fuente_xbrl("X", date(2026, 12, 1),
                                               companyfacts_fn=lambda _c: _facts_pnl_dual(), cik_fn=lambda _t: "0")}
    assert pts["operating_income_loss_ytd"].value == 90 and "9 meses" in pts["operating_income_loss_ytd"].note
    # sin 9M del año previo en los facts → el TTM NO se calcula (guarda de períodos comparables, IA2 §3)
    assert "operating_income_loss_ttm" not in pts


def test_cash_flow_ytd_y_ttm():
    # IA2 (re-audit doc 101): el cash flow en un 10-Q es acumulado YTD (9M), no trimestral. _ytd debe traer el 9M
    # más reciente (no el Q1), y _ttm = FY − YTD previo + YTD actual (así el flujo de 9M es visible/verificable).
    pts = {p.metric: p for p in dp.fuente_xbrl("MKSI", date(2026, 12, 1),
                                               companyfacts_fn=lambda _c: _facts_cashflow(), cik_fn=lambda _t: "0")}
    assert pts["cash_used_ops_ytd"].value == 588 and "9 meses" in pts["cash_used_ops_ytd"].note
    assert pts["cash_used_ops_ttm"].value == 688            # 400 FY − 300 YTD prev + 588 YTD actual
    from backend.agentes.provenance import DataKind
    assert pts["cash_used_ops_ttm"].kind == DataKind.DERIVED   # es un cálculo, no un número reportado (IA2 §3)


def test_xbrl_de_un_filing_es_confirmed_filing():
    from backend.agentes.provenance import Verification
    pts = _xbrl("OKLO", date(2026, 10, 27))
    assert all(p.verification == Verification.CONFIRMED_FILING for p in pts)   # vs Yahoo=None


# --------------------------------------------------------------------------- fuente_calculadoras (P1 paso 2)
def _dp_in(metric, value, known, unit="USD"):
    from backend.agentes.provenance import DataKind, DataPoint, Source, Verification
    return DataPoint(entity="OKLO", metric=metric, value=value, unit=unit, kind=DataKind.ORIGINAL,
                     verification=Verification.CONFIRMED_FILING, source=Source(name="SEC"),
                     known_at=known, note=f"accn={metric}")


def test_calc_runway_y_dilucion_con_linaje():
    pts = [_dp_in("cash", 1644e6, date(2026, 8, 7)), _dp_in("cash_used_ops", -82.2e6, date(2026, 3, 17)),
           _dp_in("shares_outstanding", 186e6, date(2026, 8, 7), unit="shares"),
           _dp_in("shares_outstanding_1y", 150e6, date(2025, 8, 7), unit="shares")]
    der = {p.metric: p for p in dp.fuente_calculadoras("OKLO", date(2026, 10, 27), pts)}
    rw = der["cash_runway_months"]
    assert rw.estado == "COMPUTED" and abs(rw.value - 1644e6 / (82.2e6 / 12)) < 1
    assert rw.kind == DataKind.DERIVED
    assert rw.known_at == date(2026, 8, 7)              # max(insumos) — NO look-ahead
    assert rw.stalest_input_at == date(2026, 3, 17)     # min(insumos)
    assert set(rw.inputs) == {"cash", "cash_used_ops"} and "accn=cash" in rw.input_refs
    dil = der["dilucion_12m_pct"]
    assert dil.estado == "COMPUTED" and abs(dil.value - (186 / 150 - 1) * 100) < 0.1


def test_calc_missing_emite_datapoint_explicito():
    der = {p.metric: p for p in dp.fuente_calculadoras("OKLO", date(2026, 10, 27),
                                                        [_dp_in("cash", 1000e6, date(2026, 8, 7))])}
    assert der["cash_runway_months"].value is None and der["cash_runway_months"].estado == "MISSING"


def test_calc_not_applicable_si_genera_caja():
    # tanda 3 (revisión 22-12): "no quema caja" exige capex CONOCIDO; flujo operativo positivo sin capex → MISSING
    pts = [_dp_in("cash", 1000e6, date(2026, 8, 7)), _dp_in("cash_used_ops", 50e6, date(2026, 3, 17)),
           _dp_in("capex", 20e6, date(2026, 3, 17))]
    der = {p.metric: p for p in dp.fuente_calculadoras("OKLO", date(2026, 10, 27), pts)}
    assert der["cash_runway_months"].estado == "NOT_APPLICABLE" and der["cash_runway_months"].value is None


def test_ensamblar_dos_fases_corre_derivadas():
    orig = lambda tk, ao: [_dp_in("cash", 1200e6, date(2026, 8, 7)),  # noqa: E731
                           _dp_in("cash_used_ops", -120e6, date(2026, 3, 17))]
    pack = dp.ensamblar("OKLO", as_of=date(2026, 10, 27), fuentes=[orig])   # derivadas = default
    m = {p.metric: p for p in pack.puntos}
    assert m["cash_runway_months"].value == 120.0 and m["cash_runway_months"].kind == DataKind.DERIVED


def test_calc_liquidez_suma_valores_negociables():
    # OKLO/RGTI-style: sin tag combinado → liquidez = caja + ST current + securities noncurrent (ladder).
    # Bug del smoke (doc 72): tomábamos solo `cash` ($27,8M en RGTI) en vez de $541,3M reales.
    pts = [_dp_in("cash", 27.763e6, date(2026, 8, 7)),
           _dp_in("short_term_investments", 365.946e6, date(2026, 8, 7)),
           _dp_in("long_term_investments", 147.586e6, date(2026, 8, 7)),
           _dp_in("cash_used_ops", -58.543e6, date(2026, 3, 17)),
           _dp_in("capex", 18.676e6, date(2026, 3, 17))]
    der = {p.metric: p for p in dp.fuente_calculadoras("RGTI", date(2026, 10, 27), pts)}
    assert abs(der["liquidez"].value - 541.295e6) < 1e4
    rw = der["cash_runway_months"]                               # capex SUMA a la quema (op−capex)
    assert rw.estado == "COMPUTED"
    assert abs(rw.value - 541.295e6 / ((58.543e6 + 18.676e6) / 12)) < 0.5
    assert {"cash", "short_term_investments", "long_term_investments", "cash_used_ops", "capex"} <= set(rw.inputs)


def test_calc_liquidez_prefiere_combinado_sin_doble_contar_caja():
    # MP-style: el tag combinado ya incluye caja+ST → NO sumar `cash` otra vez (sería doble conteo).
    pts = [_dp_in("cash", 429.075e6, date(2026, 8, 7)),
           _dp_in("cash_and_sti", 1452.639e6, date(2026, 8, 7)),
           _dp_in("cash_used_ops", -155.755e6, date(2026, 3, 17)),
           _dp_in("capex", 172.375e6, date(2026, 3, 17))]
    der = {p.metric: p for p in dp.fuente_calculadoras("MP", date(2026, 10, 27), pts)}
    assert abs(der["liquidez"].value - 1452.639e6) < 1e4        # NO 429 + 1452
    assert abs(der["cash_runway_months"].value - 1452.639e6 / ((155.755e6 + 172.375e6) / 12)) < 0.5


def test_calc_runway_sin_capex_usa_solo_opex_y_avisa():
    # Si el emisor no tagea capex, no se silencia: runway sobre opex PERO la nota marca el hueco.
    pts = [_dp_in("cash", 1000e6, date(2026, 8, 7)), _dp_in("cash_used_ops", -120e6, date(2026, 3, 17))]
    rw = {p.metric: p for p in dp.fuente_calculadoras("X", date(2026, 10, 27), pts)}["cash_runway_months"]
    assert abs(rw.value - 1000e6 / (120e6 / 12)) < 0.5          # 100 meses, solo opex
    assert "capex no disponible" in rw.note


def test_calc_dilucion_overhang_marca_convertibles_invisibles():
    # doc 72 B1: un dilucion_12m_pct BAJO no debe leerse como "dilución baja" si hay convertibles/warrants
    # cuya conversión NO está en XBRL (MP: DoD preferred+warrants ITM ~9% salían con 0,49% realizado).
    pts = [_dp_in("shares_outstanding", 178.1e6, date(2026, 8, 7), unit="shares"),
           _dp_in("shares_outstanding_1y", 177.2e6, date(2025, 10, 31), unit="shares"),
           _dp_in("convertible_pref_proceeds", 299.4e6, date(2026, 3, 1)),
           _dp_in("warrant_proceeds", 189.0e6, date(2026, 3, 1))]
    der = {p.metric: p for p in dp.fuente_calculadoras("MP", date(2026, 10, 27), pts)}
    assert abs(der["dilucion_12m_pct"].value - 0.51) < 0.1                  # realizada, baja
    assert "NO incluye" in der["dilucion_12m_pct"].note                     # ventana + caveat explícito
    assert der["dilucion_overhang"].value == 1.0                           # pero la señal de overhang salta
    assert "notas del filing" in der["dilucion_overhang"].note


def test_calc_sin_overhang_no_inventa_la_senal():
    # OKLO-style: dilución por equity directo (sin convertibles/warrants) → NO se emite la señal (no falso +)
    pts = [_dp_in("shares_outstanding", 186e6, date(2026, 8, 7), unit="shares"),
           _dp_in("shares_outstanding_1y", 156e6, date(2025, 11, 7), unit="shares")]
    der = {p.metric: p for p in dp.fuente_calculadoras("OKLO", date(2026, 10, 27), pts)}
    assert abs(der["dilucion_12m_pct"].value - 19.23) < 0.3                 # dilución realizada visible
    assert "dilucion_overhang" not in der


def test_xbrl_resuelve_valores_negociables_por_candidatos():
    facts = _facts()
    g = facts["facts"]["us-gaap"]
    g["DebtSecuritiesAvailableForSaleExcludingAccruedInterestCurrent"] = {"units": {"USD": [
        {"val": 820, "end": "2026-06-30", "filed": "2026-08-01", "form": "10-Q", "fy": 2026, "fp": "Q2", "accn": "c"}]}}
    g["DebtSecuritiesAvailableForSaleExcludingAccruedInterestNoncurrent"] = {"units": {"USD": [
        {"val": 541, "end": "2026-06-30", "filed": "2026-08-01", "form": "10-Q", "fy": 2026, "fp": "Q2", "accn": "n"}]}}
    pts = {p.metric: p for p in dp.fuente_xbrl("OKLO", date(2026, 10, 27),
                                               companyfacts_fn=lambda _c: facts, cik_fn=lambda _t: "0")}
    assert pts["short_term_investments"].value == 820 and pts["long_term_investments"].value == 541
    from backend.agentes.provenance import Verification
    assert pts["short_term_investments"].verification == Verification.CONFIRMED_FILING   # ORIGINAL de un tag


def test_xbrl_emite_version_trimestral_de_flujos():
    facts = _facts()
    # agrego un op-loss trimestral (~90d) al fake
    facts["facts"]["us-gaap"]["OperatingIncomeLoss"]["units"]["USD"].append(
        {"val": -73, "start": "2026-04-01", "end": "2026-06-30", "filed": "2026-08-01",
         "form": "10-Q", "fy": 2026, "fp": "Q2", "accn": "a-q2b"})
    pts = {(p.metric, p.period_type): p for p in dp.fuente_xbrl(
        "OKLO", date(2026, 10, 27), companyfacts_fn=lambda _c: facts, cik_fn=lambda _t: "0")}
    assert ("operating_income_loss", "FY") in pts        # FY (−139, del 10-K)
    assert ("operating_income_loss_q", "Q") in pts       # Q (−73, del 10-Q)
    assert pts[("operating_income_loss_q", "Q")].value == -73


def test_serie_anual_dedup_reexpresion_y_orden():
    # serie anual: más reciente primero, dedup por FY quedándose con el filing más nuevo (valor reexpresado).
    def e(fy, val, filed):
        return {"val": val, "start": f"{fy}-01-01", "end": f"{fy}-12-31", "filed": filed}
    entries = [e(2022, 100, "2023-02-01"), e(2023, 120, "2024-02-01"),
               e(2023, 125, "2025-02-01"), e(2024, 90, "2025-02-01")]   # 2023 reexpresado a 125
    assert dp._serie_anual(entries, date(2025, 6, 1)) == [(2024, 90.0), (2023, 125.0), (2022, 100.0)]
    # anti look-ahead: un FY cuyo filed es posterior al as_of no entra.
    assert dp._serie_anual(entries, date(2024, 6, 1)) == [(2023, 120.0), (2022, 100.0)]


def test_render_pack_muestra_la_nota():
    from backend.agentes.analista import _render_pack
    from backend.agentes.provenance import DataKind as _DK
    from backend.agentes.provenance import DataPoint as _DP
    from backend.agentes.provenance import Source as _S
    pack = dp.DataPack(ticker="X", as_of=AS_OF, puntos=[
        _DP(entity="X", metric="revenue_historia_fy", value=100.0, unit="USD", kind=_DK.DERIVED,
            source=_S(name="SEC XBRL (companyfacts)"), known_at=AS_OF,
            note="revenue por FY: FY2024 90M · FY2023 125M | récord 125M (FY2023)")])
    txt = _render_pack(pack)
    assert "revenue por FY" in txt and "FY2023 125M" in txt       # la nota (historia) llega al Analista


def _facts_2anos():
    dur = lambda val, start, end, filed, fy: {  # noqa: E731
        "val": val, "start": start, "end": end, "filed": filed, "form": "10-K", "fy": fy, "fp": "FY", "accn": f"a{fy}"}
    fy = lambda tag, v24, v25: {tag: {"units": {"USD": [  # noqa: E731
        dur(v24, "2024-01-01", "2024-12-31", "2025-02-01", 2024),
        dur(v25, "2025-01-01", "2025-12-31", "2026-02-01", 2025)]}}}
    return {"facts": {"us-gaap": {
        **fy("OperatingIncomeLoss", 100_000_000, 140_000_000),
        **fy("GrossProfit", 200_000_000, 260_000_000),
        **fy("DepreciationDepletionAndAmortization", 30_000_000, 35_000_000)}}}


def test_historia_emite_serie_y_no_contamina_el_proxy_de_freshness():
    # la serie anual (DERIVED, known_at=hoy) NO debe contar como "último filing XBRL" (bug destapado en la
    # revalidación 2026-12-16: marcaba HOY como el último filing → todo claim quedaba stale).
    pts = dp.fuente_xbrl("X", date(2026, 10, 26), companyfacts_fn=lambda _c: _facts_2anos(), cik_fn=lambda _t: "0")
    m = {p.metric: p for p in pts}
    assert m["operating_income_historia_fy"].value == 120_000_000.0       # promedio (100M+140M)/2
    assert "FY2025 140M" in (m["operating_income_historia_fy"].note or "")
    assert "xbrl" not in m["operating_income_historia_fy"].source.name.lower()   # no contamina el filtro
    assert m["gross_profit_historia_fy"].value == 230_000_000.0           # (200M+260M)/2
    assert m["ebitda_proxy_historia_fy"].value == 152_500_000.0           # (100+30)+(140+35) /2 = (130+175)/2
    xbrl_knowns = [p.known_at for p in pts if "xbrl" in (p.source.name or "").lower()]
    assert date(2026, 10, 26) not in xbrl_knowns                          # la serie (known_at hoy) queda afuera


def test_calc_liquidez_excluye_componente_rancio_por_period_end():
    # P0.4 (IA1/IA2): un ST investments de un balance VIEJO (2018) NO se suma a la caja de hoy (2026) → afuera.
    from backend.agentes.provenance import DataKind, DataPoint, Source
    def mk(metric, val, pe):
        return DataPoint(entity="MKSI", metric=metric, value=val, unit="USD", kind=DataKind.ORIGINAL,
                         source=Source(name="SEC XBRL"), period_end=pe, known_at=date(2026, 11, 2))
    pts = [mk("cash", 676e6, date(2026, 9, 30)), mk("short_term_investments", 219.8e6, date(2018, 12, 31))]
    liq = next(p for p in dp.fuente_calculadoras("MKSI", date(2026, 11, 2), pts) if p.metric == "liquidez")
    assert liq.value == 676e6                                   # el ST de 2018 queda AFUERA (no 895,8M)
    assert "short_term_investments" in (liq.note or "")         # y la exclusión queda registrada


def test_calc_emite_fcf_explicito():
    # reading-depth (IA1/IA2): FCF = OCF − capex va al pack (anti "FCF desconocido" cuando OCF/capex están).
    pts = [_dp_in("cash_used_ops", 588e6, date(2026, 11, 2)), _dp_in("capex", 40e6, date(2026, 11, 2))]
    der = {p.metric: p for p in dp.fuente_calculadoras("MKSI", date(2026, 11, 2), pts)}
    assert der["fcf"].value == 548e6                            # 588 − 40, explícito


def test_barrido_eventos_filtra_por_ultimo_periodico():
    """#1 auditoría IA1+IA2: el barrido lista solo filings materiales POSTERIORES al último filing periódico."""
    from datetime import datetime
    from types import SimpleNamespace as NS
    filings = [
        NS(tipo="8-K",   fecha=datetime(2026, 12, 16), items="1.01,2.01", url="u1"),   # posterior → entra
        NS(tipo="8-K",   fecha=datetime(2026, 10, 1),  items="5.02",      url="u2"),   # pre-periódico, NO earnings → fuera
        NS(tipo="8-K",   fecha=datetime(2026, 10, 28), items="2.02,9.01", url="u2b"),  # pre-periódico pero EARNINGS (guía) → entra
        NS(tipo="424B5", fecha=datetime(2026, 12, 10), items="",          url="u3"),   # posterior → entra
    ]
    ev = dp.barrido_eventos_materiales("X", date(2026, 11, 3), get_filings_fn=lambda *a, **k: filings)
    fechas = {e["fecha"] for e in ev}
    assert fechas == {"2026-12-16", "2026-12-10", "2026-10-28"}     # el 5.02 pre-periódico queda afuera; el earnings entra
    assert ev[0]["fecha"] == "2026-12-16" and "1.01" in ev[0]["items"]   # ordenado desc por fecha


def test_barrido_eventos_best_effort_sin_red():
    """Si el fetch de filings falla, el barrido devuelve [] (no tumba el pack)."""
    def _boom(*a, **k):
        raise RuntimeError("edgar caído")
    assert dp.barrido_eventos_materiales("X", date(2026, 11, 3), get_filings_fn=_boom) == []


def test_ensamblar_no_dispara_barrido_con_fuentes_stub():
    """Un test con fuentes inyectadas NO debe pegarle a EDGAR por el barrido (solo producción o eventos_fn explícito)."""
    pack = dp.ensamblar("X", as_of=AS_OF, fuentes=[lambda t, a: []], fuentes_derivadas=[])
    assert pack.eventos_recientes == []
    from types import SimpleNamespace as NS
    pack2 = dp.ensamblar("X", as_of=AS_OF, fuentes=[lambda t, a: []], fuentes_derivadas=[],
                         eventos_fn=lambda *a, **k: [NS(tipo="8-K", fecha=date(2026, 12, 1), items="2.01", url="u")])
    assert len(pack2.eventos_recientes) == 1 and pack2.eventos_recientes[0]["tipo"] == "8-K"


# --------------------------------------------------------------------------- conteo por clase (portada del periódico)
def _portada(total, fecha, clases=None):
    return lambda _tk, _asof: {"total": total, "form": "10-Q", "fecha_filing": fecha, "accn": "p-1",
                               "clases": clases or [{"clase": "CommonClassAMember", "valor": total}]}


def test_portada_mas_nueva_reemplaza_el_conteo_de_companyfacts():
    # auditoría IA1 2026-12-21 (OSCR): la portada trae A+B; reemplaza al dei de companyfacts (186M, 2026-08-05)
    clases = [{"clase": "CommonClassAMember", "valor": 275_510_000.0}, {"clase": "CommonClassBMember", "valor": 35_176_000.0}]
    pts = dp.fuente_xbrl("OSCR", date(2026, 12, 1), companyfacts_fn=lambda _c: _facts(), cik_fn=lambda _t: "0",
                         portada_fn=_portada(310_686_000.0, "2026-11-05", clases))
    sh = [p for p in pts if p.metric == "shares_outstanding"]
    assert len(sh) == 1 and sh[0].value == 310_686_000.0 and sh[0].known_at == date(2026, 11, 5)
    assert "CommonClassA 275,510,000 + CommonClassB 35,176,000" in sh[0].note and "portada" in sh[0].source.name


def test_portada_mas_vieja_no_pisa_a_companyfacts():
    pts = dp.fuente_xbrl("OKLO", date(2026, 10, 27), companyfacts_fn=lambda _c: _facts(), cik_fn=lambda _t: "0",
                         portada_fn=_portada(150_000_000.0, "2026-05-01"))
    sh = [p for p in pts if p.metric == "shares_outstanding"]
    assert len(sh) == 1 and sh[0].value == 186_000_000                    # se queda el de companyfacts (más nuevo)


def test_portada_que_falla_deja_el_dato_de_companyfacts():
    def _boom(_tk, _asof):
        raise TimeoutError("SEC caída")
    pts = dp.fuente_xbrl("OKLO", date(2026, 10, 27), companyfacts_fn=lambda _c: _facts(), cik_fn=lambda _t: "0",
                         portada_fn=_boom)
    assert [p.value for p in pts if p.metric == "shares_outstanding"] == [186_000_000]


# --------------------------------------------------------------------------- deuda que el pack no veía (tanda 2)
def _bal(deuda=None, pasivos=None, compromisos=None, sic=None, fecha_balance="2026-09-30"):
    return lambda _tk, _asof: {"fecha_balance": fecha_balance, "fecha_filing": "2026-11-05", "form": "10-Q",
                               "accn": "b-1", "sic": sic, "deuda": deuda or {}, "pasivos_ext": pasivos or [],
                               "compromisos": compromisos or []}


def _facts_sin_deuda():
    f = _facts()
    for t in list(f["facts"]["us-gaap"]):
        if "Debt" in t:
            del f["facts"]["us-gaap"][t]
    return f


def _pack_con(facts, balance_fn, mc=3e9):
    from backend.agentes.provenance import DataPoint, Source
    pts = dp.fuente_xbrl("X", date(2026, 12, 1), companyfacts_fn=lambda _c: facts, cik_fn=lambda _t: "0",
                         balance_fn=balance_fn)
    pts.append(DataPoint(entity="X", metric="market_cap", value=mc, unit="USD", kind=DataKind.ORIGINAL,
                         source=Source(name="feed"), known_at=date(2026, 12, 1)))
    pts += dp.fuente_calculadoras("X", date(2026, 12, 1), pts)          # mismo orden que ensamblar:
    pts += dp.fuente_valuacion("X", date(2026, 12, 1), pts)             # calculadoras → valuación → consistencia
    pts += dp.fuente_consistencia("X", date(2026, 12, 1), pts, filings_fn=lambda _t: [])
    return {p.metric: p for p in pts}


def test_deuda_dimensional_del_inline_entra_cuando_companyfacts_no_la_trae():
    # LMND: General Catalyst como us-gaap:LongTermDebt con DebtInstrumentAxis → companyfacts lo descarta
    pts = _pack_con(_facts_sin_deuda(), _bal(deuda={"LongTermDebt": {"valor": 231.6e6,
                                                                     "miembros": ["CustomerInvestmentAgreementMember 231,600,000"]}}))
    assert pts["long_term_debt"].value == 231.6e6 and "inline" in pts["long_term_debt"].note
    assert pts["deuda_total"].value == 231.6e6


def test_inline_no_pisa_deuda_vigente_de_companyfacts_del_mismo_balance():
    f = _facts_sin_deuda()
    f["facts"]["us-gaap"]["LongTermDebtNoncurrent"] = {"units": {"USD": [
        {"end": "2026-09-30", "val": 500e6, "filed": "2026-11-05", "form": "10-Q", "accn": "cf"}]}}
    pts = _pack_con(f, _bal(deuda={"LongTermDebt": {"valor": 999e6, "miembros": None}}))
    assert pts["long_term_debt"].value == 500e6                      # companyfacts ya trae ese balance → manda


def test_convertibles_son_la_deuda_cuando_no_hay_deuda_lp():
    # HIMS: toda la deuda LP son convertibles (ConvertibleDebtNoncurrent) → antes deuda $0 y EV subestimado
    f = _facts_sin_deuda()
    f["facts"]["us-gaap"]["ConvertibleDebtNoncurrent"] = {"units": {"USD": [
        {"end": "2026-09-30", "val": 1_367.4e6, "filed": "2026-11-09", "form": "10-Q", "accn": "cv"}]}}
    pts = _pack_con(f, None)
    assert pts["deuda_total"].value == 1_367.4e6


def test_avisos_de_tags_propios_y_aseguradora_son_derived_y_no_cambian_el_hash():
    from backend.agentes.orquestador import hash_pack
    from backend.agentes.provenance import DataKind as K
    sin = _pack_con(_facts(), None)
    con = _pack_con(_facts(), _bal(pasivos=[{"nombre": "x:DeferredAcquisitionPayableCurrent", "valor": 478.6e6,
                                             "tipo": "adquisicion"}],
                                   compromisos=[{"nombre": "x:CapitalExpenditureCommitments", "valor": 18.9e9}],
                                   sic="6324"))
    assert con["pasivos_tags_propios"].kind == K.DERIVED and con["compromisos_tags_propios"].kind == K.DERIVED
    assert {"flag_pasivos_fuera_de_deuda", "flag_compromisos_fuera_de_balance", "flag_liquidez_regulada"} <= set(con)
    assert not {"flag_pasivos_fuera_de_deuda", "flag_liquidez_regulada"} & set(sin)

    class _P:
        def __init__(self, d):
            self.puntos = list(d.values())
    assert hash_pack(_P(sin)) == hash_pack(_P(con))                   # los avisos no re-encolan deeps


def test_inline_prefiere_total_sin_dimension_y_si_no_la_suma_mas_grande_marcada_parcial():
    # MU: total sin dimensión gana a una suma dimensional parcial
    pts = _pack_con(_facts_sin_deuda(), _bal(deuda={
        "LongTermDebt": {"valor": 2_792e6, "miembros": ["Bono2032 997", "Bono2041 497"]},
        "LongTermDebtAndCapitalLeaseObligations": {"valor": 4_388e6, "miembros": None}}))
    assert pts["long_term_debt"].value == 4_388e6 and "flag_deuda_dimensional_parcial" not in pts
    # APLD: solo dimensionales → la suma MÁS GRANDE (las notas, no solo el convertible) + aviso de posible parcial
    pts = _pack_con(_facts_sin_deuda(), _bal(deuda={
        "LongTermDebt": {"valor": 276.6e6, "miembros": ["ConvertibleNotesMember 276,600,000"]},
        "LongTermDebtNoncurrent": {"valor": 6_263.9e6, "miembros": ["MediumTermNotesMember 6,263,947,000"]}}))
    assert pts["long_term_debt"].value == 6_263.9e6 and "flag_deuda_dimensional_parcial" in pts


def test_suma_dimensional_parcial_nunca_baja_una_deuda_total_previa():
    # HROW: companyfacts trae $300M de un balance anterior; el inline solo tiene una suma por instrumento de $292,7M
    f = _facts_sin_deuda()
    f["facts"]["us-gaap"]["LongTermDebt"] = {"units": {"USD": [
        {"end": "2026-06-30", "val": 300e6, "filed": "2026-08-07", "form": "10-Q", "accn": "cf"}]}}
    pts = _pack_con(f, _bal(deuda={"LongTermDebt": {"valor": 292.7e6, "miembros": ["Notes2030 292,700,000"]}}))
    assert pts["long_term_debt"].value == 300e6


def test_aseguradora_trae_la_caja_del_holding_como_ancla_en_el_aviso():
    from backend.agentes.provenance import DataPoint, Source
    hold = lambda _tk, _a: {"fecha_balance": "2025-12-31", "caja": 335.9e6, "tag_caja": "CashAndCashEquivalentsAtCarryingValue",  # noqa: E731
                            "inversiones": None, "deuda": 430.1e6, "form": "10-K", "fecha_filing": "2026-02-13", "accn": "h"}
    pts = dp.fuente_xbrl("OSCR", date(2026, 12, 1), companyfacts_fn=lambda _c: _facts(), cik_fn=lambda _t: "0",
                         balance_fn=_bal(sic="6324"), holding_fn=hold)
    pts.append(DataPoint(entity="OSCR", metric="market_cap", value=7.8e9, unit="USD", kind=DataKind.ORIGINAL,
                         source=Source(name="feed"), known_at=date(2026, 12, 1)))
    pts += dp.fuente_consistencia("OSCR", date(2026, 12, 1), pts, filings_fn=lambda _t: [])
    idx = {p.metric: p for p in pts}
    assert idx["liquidez_holding"].value == 335.9e6 and idx["liquidez_holding"].kind == DataKind.DERIVED
    assert "ANCLA verificable" in idx["flag_liquidez_regulada"].note and "335.9M" in idx["flag_liquidez_regulada"].note
    # una no regulada no consulta el holding
    pts2 = dp.fuente_xbrl("X", date(2026, 12, 1), companyfacts_fn=lambda _c: _facts(), cik_fn=lambda _t: "0",
                          balance_fn=_bal(sic="3823"), holding_fn=lambda *_a: 1 / 0)
    assert not any(p.metric == "liquidez_holding" for p in pts2)
