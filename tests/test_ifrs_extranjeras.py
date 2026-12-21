"""Extranjeras: backbone IFRS del 20-F/40-F + hash estable ante el FX (auditoría tanda 2, punto 8 — ERO/SHMD)."""
from datetime import date

from backend.agentes import data_pack as dp
from backend.agentes.orquestador import hash_pack
from backend.agentes.provenance import DataKind, DataPoint, Source

HOY = date(2026, 12, 21)


def _fy(val, y, filed):
    return {"val": val, "start": f"{y}-01-01", "end": f"{y}-12-31", "filed": filed, "form": "40-F", "accn": f"a{y}"}


def _facts(moneda="USD", fy_ult=2025, filed="2026-03-30"):
    def u(*ents):
        return {"units": {moneda: list(ents)}}
    return {"facts": {"dei": {}, "ifrs-full": {
        "RevenueFromContractsWithCustomers": u(_fy(470.3e6, fy_ult - 1, "2025-03-06"), _fy(470.3e6, fy_ult - 1, filed),
                                               _fy(785.8e6, fy_ult, filed)),
        "GrossProfit": u(_fy(181e6, fy_ult - 1, filed), _fy(344.6e6, fy_ult, filed)),
        "ProfitLossFromOperatingActivities": u(_fy(109e6, fy_ult - 1, filed), _fy(270.6e6, fy_ult, filed)),
        "CashFlowsFromUsedInOperatingActivities": u(_fy(395.1e6, fy_ult, filed)),
        "PurchaseOfPropertyPlantAndEquipmentClassifiedAsInvestingActivities": u(_fy(262.8e6, fy_ult - 1, filed)),
        "Equity": u({"val": 937.9e6, "end": f"{fy_ult}-12-31", "filed": filed, "form": "40-F", "accn": "x"}),
    }}}


def _pts(facts, fx=1.07):
    return dp.fuente_xbrl("ERO", HOY, companyfacts_fn=lambda c: facts, cik_fn=lambda t: "1", fx_fn=lambda m: fx)


def test_backbone_anual_del_40f_mismo_ejercicio():
    pts = {p.metric: p for p in _pts(_facts())}
    assert pts["revenue"].value == 785.8e6 and pts["revenue"].period_type == "FY"
    assert pts["revenue"].source.name == dp._SRC_IFRS and pts["revenue"].known_at == date(2026, 3, 30)
    assert pts["revenue_fy_prev"].value == 470.3e6 and pts["revenue_fy_prev"].known_at == date(2026, 3, 30)
    assert pts["operating_income_loss"].value == 270.6e6 and pts["cash_used_ops"].value == 395.1e6
    assert "capex" not in pts                       # el único capex es de OTRO ejercicio → no se mezcla
    assert "revenue_historia_fy" in pts and "margenes_historia_fy" in pts


def test_moneda_no_usd_convierte_y_guarda_el_monto_local():
    pts = {p.metric: p for p in _pts(_facts("EUR"), fx=1.07)}
    assert pts["revenue"].value == round(785.8e6 * 1.07) and pts["revenue"].valor_local == 785.8e6


def test_anual_viejo_no_es_backbone_pero_deja_la_historia():
    pts = {p.metric: p for p in _pts(_facts(fy_ult=2024, filed="2026-02-13"))}   # caso SHMD: último 20-F = FY2024
    assert "revenue" not in pts and "revenue_historia_fy" in pts


def test_yahoo_con_backbone_ifrs_aporta_balance_y_ttm_aparte(monkeypatch):
    import backend.services.market_data as md
    monkeypatch.setattr(md, "financials_yahoo", lambda tk: {
        "currency": "USD", "revenue": 1215.7e6, "revenue_fy_prev": 670.2e6, "operating_income_loss": 483.6e6,
        "gross_profit": 561.3e6, "cash": 114.1e6, "total_debt": 488.2e6, "shares": 104e6, "period_end": "2025-12-31",
        "local": {}})
    base = _pts(_facts())
    extra = {p.metric: p for p in dp.fuente_financials_yahoo("ERO", HOY, base)}
    assert set(extra) == {"revenue_ttm", "liquidez", "long_term_debt", "shares_outstanding"}
    assert extra["revenue_ttm"].period_type == "TTM"


def test_hash_de_extranjera_no_cambia_con_el_fx(monkeypatch):
    import backend.services.market_data as md

    def _fy_yahoo(fx):
        return lambda tk: {"currency": "EUR", "fx": fx, "revenue": 66.9e6 * fx, "revenue_fy_prev": 0.0,
                           "operating_income_loss": None, "gross_profit": None, "cash": 3.79e6 * fx,
                           "total_debt": None, "shares": None, "period_end": "2025-12-31",
                           "local": {"revenue": 66.9e6, "cash": 3.79e6, "revenue_fy_prev": 0.0}}

    class _P:
        def __init__(self, puntos):
            self.puntos = puntos
    hs = []
    for fx in (1.0699, 1.0812):
        monkeypatch.setattr(md, "financials_yahoo", _fy_yahoo(fx))
        pts = dp.fuente_financials_yahoo("SHMD", HOY, [])
        assert "revenue_fy_prev" not in {p.metric for p in pts}           # el 0 de Yahoo no entra como hecho
        hs.append(hash_pack(_P(pts)))
    assert hs[0] == hs[1]
    us = [DataPoint(entity="X", metric="revenue", value=1e6, kind=DataKind.ORIGINAL, source=Source(name="SEC"),
                    known_at=HOY)]
    assert hash_pack(_P(us)) == hash_pack(_P([p.model_copy() for p in us]))   # US: el string no cambia
