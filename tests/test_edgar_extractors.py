"""Extractores de balance robustos (deuda multi-tag, caja+ST inv, shares recientes) — auditoría 2026-08."""
from backend.services import edgar


def _facts(**tags):
    """Minimal companyfacts: cada tag → un valor instantáneo (end 2026-03-31, sin start)."""
    return {"facts": {"us-gaap": {t: {"units": {"USD": [{"end": "2026-03-31", "val": float(v)}]}}
                                   for t, v in tags.items()}}}


def _facts_shares(rows):
    """rows: tag → (end, val). Para outstanding/issued (instantáneo)."""
    return {"facts": {"us-gaap": {t: {"units": {"shares": [{"end": end, "val": float(v)}]}}
                                  for t, (end, v) in rows.items()}}}


def test_debt_rollup_parcial_usa_familias():
    # AAOI: LongTermDebt=34 (parcial) vs convertibles 129.5 + current 41.2 = 170.7 → familias.
    f = _facts(LongTermDebt=34e6, ConvertibleLongTermNotesPayable=129.5e6, LongTermDebtCurrent=41.2e6)
    assert abs(edgar._extract_total_debt(f) - 170.7e6) < 1e5


def test_debt_rollup_completo_gana_a_familias_que_solapan():
    # COHR: rollup 3193 completo; familias solaparían (LongTermDebtNoncurrent ya incluye convertibles).
    f = _facts(LongTermDebt=3193.8e6, LongTermDebtNoncurrent=3193.8e6, ConvertibleDebtNoncurrent=980e6)
    assert abs(edgar._extract_total_debt(f) - 3193.8e6) < 1e5


def test_debt_solo_convertibles():
    # VRNS: sin rollup estándar, solo convertibles.
    f = _facts(ConvertibleDebtNoncurrent=453.3e6)
    assert abs(edgar._extract_total_debt(f) - 453.3e6) < 1e5


def test_cash_incluye_short_term_investments():
    # S: cash 153 + ST inv 503.6 = 656.6 (el piso debe ser líquido, no net cash).
    f = _facts(CashAndCashEquivalentsAtCarryingValue=153.2e6, ShortTermInvestments=503.6e6)
    assert abs(edgar._extract_cash(f) - 656.8e6) < 1e5


def test_cash_combinado_parcial_no_gana():
    # AAOI: tag combinado parcial (8M) no le gana a caja real (439.7M).
    f = _facts(CashCashEquivalentsAndShortTermInvestments=8.2e6,
               CashAndCashEquivalentsAtCarryingValue=439.7e6)
    assert abs(edgar._extract_cash(f) - 439.7e6) < 1e5


def test_shares_mas_reciente_gana_al_dei_stale():
    # LEU: EntityCommonStockSharesOutstanding congelado en 2022 (13.67M); Issued 2025 = 19.66M gana.
    f = _facts_shares({
        "EntityCommonStockSharesOutstanding": ("2022-03-01", 13.67e6),
        "CommonStockSharesIssued": ("2025-12-31", 19.66e6),
    })
    val, asof = edgar._extract_shares(f)
    assert abs(val - 19.66e6) < 1e4
    assert asof == "2025-12-31"                 # devuelve también la fecha del dato elegido (para stale)


# --- Form 4 real: parseo de compra/venta a MERCADO (código P/S), doc 14 §Pilar3 ---
_FORM4_XML = """<?xml version="1.0"?>
<ownershipDocument>
  <nonDerivativeTransaction>
    <transactionCoding><transactionCode>P</transactionCode></transactionCoding>
    <transactionAmounts>
      <transactionShares><value>1000</value></transactionShares>
      <transactionPricePerShare><value>10.00</value></transactionPricePerShare>
      <transactionAcquiredDisposedCode><value>A</value></transactionAcquiredDisposedCode>
    </transactionAmounts>
  </nonDerivativeTransaction>
  <nonDerivativeTransaction>
    <transactionCoding><transactionCode>S</transactionCode></transactionCoding>
    <transactionAmounts>
      <transactionShares><value>400</value></transactionShares>
      <transactionPricePerShare><value>25.00</value></transactionPricePerShare>
      <transactionAcquiredDisposedCode><value>D</value></transactionAcquiredDisposedCode>
    </transactionAmounts>
  </nonDerivativeTransaction>
  <nonDerivativeTransaction>
    <transactionCoding><transactionCode>A</transactionCode></transactionCoding>
    <transactionAmounts>
      <transactionShares><value>5000</value></transactionShares>
      <transactionPricePerShare><value>0</value></transactionPricePerShare>
      <transactionAcquiredDisposedCode><value>A</value></transactionAcquiredDisposedCode>
    </transactionAmounts>
  </nonDerivativeTransaction>
</ownershipDocument>"""


def test_parse_form4_solo_compra_venta_a_mercado():
    txs = edgar._parse_form4(_FORM4_XML)
    # P: +1000×10=+10000 · S: −400×25=−10000 · A (grant, precio 0): EXCLUIDO
    assert [t["code"] for t in txs] == ["P", "S"]
    assert txs[0]["usd"] == 10000.0 and txs[1]["usd"] == -10000.0


def test_parse_form4_xml_basura_no_rompe():
    assert edgar._parse_form4("<no-es-form4/>") == []


# review IA1: una COMPRA (P) en una OFERTA/PIPE (footnote lo delata) NO es convicción a mercado → se excluye.
_FORM4_OFERTA_XML = """<?xml version="1.0"?>
<ownershipDocument>
  <nonDerivativeTransaction>
    <transactionCoding><transactionCode>P</transactionCode></transactionCoding>
    <transactionAmounts>
      <transactionShares><value>50000</value></transactionShares>
      <transactionPricePerShare><value>2.00</value><footnoteId id="F1"/></transactionPricePerShare>
    </transactionAmounts>
    <footnoteId id="F1"/>
  </nonDerivativeTransaction>
  <nonDerivativeTransaction>
    <transactionCoding><transactionCode>P</transactionCode></transactionCoding>
    <transactionAmounts>
      <transactionShares><value>1000</value></transactionShares>
      <transactionPricePerShare><value>10.00</value></transactionPricePerShare>
    </transactionAmounts>
  </nonDerivativeTransaction>
  <footnotes>
    <footnote id="F1">Shares acquired in a private placement at the offering price.</footnote>
  </footnotes>
</ownershipDocument>"""


def test_parse_form4_excluye_compra_en_oferta():
    txs = edgar._parse_form4(_FORM4_OFERTA_XML)
    # la compra en el private placement (F1) se excluye; solo cuenta la compra a MERCADO (1000×10).
    assert [t["code"] for t in txs] == ["P"] and txs[0]["usd"] == 10000.0
    assert edgar._parse_form4("basura {") == []


# Form 4 con rol (reportingOwnerRelationship) + flag 10b5-1 (aff10b5One) → rol/planificada por transacción.
_FORM4_ROL_XML = """<?xml version="1.0"?>
<ownershipDocument>
  <reportingOwner><reportingOwnerRelationship>
    <isOfficer>1</isOfficer><officerTitle>Chief Executive Officer</officerTitle>
  </reportingOwnerRelationship></reportingOwner>
  <aff10b5One>1</aff10b5One>
  <nonDerivativeTransaction>
    <transactionCoding><transactionCode>P</transactionCode></transactionCoding>
    <transactionAmounts>
      <transactionShares><value>1000</value></transactionShares>
      <transactionPricePerShare><value>10.00</value></transactionPricePerShare>
    </transactionAmounts>
  </nonDerivativeTransaction>
</ownershipDocument>"""


def test_parse_form4_captura_rol_y_plan_10b5_1():
    txs = edgar._parse_form4(_FORM4_ROL_XML)
    assert txs[0]["rol"] == "c_suite" and txs[0]["planificada"] is True


def test_get_insider_activity_separa_oportunista_y_c_suite(monkeypatch):
    from backend.services.edgar import RecentFiling
    from datetime import datetime
    monkeypatch.setattr(edgar, "_cache_read", lambda k: None)
    monkeypatch.setattr(edgar, "_cache_write", lambda k, d: None)
    monkeypatch.setattr(edgar, "get_recent_filings",
                        lambda t, **k: [RecentFiling("4", datetime(2026, 6, 1), "a-1", "d.xml", "u/xslF345X06/o.xml")])
    monkeypatch.setattr(edgar, "_fetch_text", lambda u: _FORM4_ROL_XML)
    a = edgar.get_insider_activity("X", dias=365)
    # compra del CEO pero bajo plan 10b5-1 → cuenta como compra, pero NO como oportunista; C-suite sí.
    assert a.compras_netas_90d == 10000.0 and a.compras_oportunistas_90d == 0.0 and a.compradores_c_suite == 1


def test_form4_raw_xml_url_saca_prefijo_xsl():
    u = "https://www.sec.gov/Archives/edgar/data/1/000199/xslF345X06/ownership.xml"
    assert edgar._form4_raw_xml_url(u) == "https://www.sec.gov/Archives/edgar/data/1/000199/ownership.xml"


def test_get_insider_activity_net_usd(monkeypatch):
    from backend.services.edgar import RecentFiling
    from datetime import datetime
    monkeypatch.setattr(edgar, "_cache_read", lambda k: None)
    monkeypatch.setattr(edgar, "_cache_write", lambda k, d: None)
    monkeypatch.setattr(edgar, "get_recent_filings",
                        lambda t, **k: [RecentFiling("4", datetime(2026, 6, 1), "a-1", "d.xml", "u/xslF345X06/o.xml")])
    monkeypatch.setattr(edgar, "_fetch_text", lambda u: _FORM4_XML)
    a = edgar.get_insider_activity("X", dias=365)
    assert a.compras_netas_90d == 10000.0 and a.ventas_ejecutivos_90d == 10000.0
    assert a.net_usd == 0.0                                   # +10000 compra − 10000 venta


# --------------------------------------------------------------------------- conteo por clase desde la portada
# Auditoría IA1 2026-12-21: companyfacts deja afuera los facts con eje de clase (OSCR/HIMS sin dei, IREN congelado).
def _ctx(cid, *dims):
    mems = "".join(f'<xbrldi:explicitMember dimension="{d}">{m}</xbrldi:explicitMember>' for d, m in dims)
    seg = f"<xbrli:segment>{mems}</xbrli:segment>" if mems else ""
    return f'<xbrli:context id="{cid}"><xbrli:entity>{seg}</xbrli:entity></xbrli:context>'


def _fact(cid, txt, scale=None):
    sc = f' scale="{scale}"' if scale is not None else ""
    return f'<ix:nonFraction name="dei:EntityCommonStockSharesOutstanding" contextRef="{cid}"{sc}>{txt}</ix:nonFraction>'


_AX = "us-gaap:StatementClassOfStockAxis"


def test_portada_suma_clases_con_escala_y_dedup():
    # estilo OSCR: dos clases informadas en MILES (scale=3); el inline XBRL repite el fact de la clase A
    html = (_ctx("c-2", (_AX, "us-gaap:CommonClassAMember")) + _ctx("c-3", (_AX, "us-gaap:CommonClassBMember"))
            + _fact("c-2", "275,510", 3) + _fact("c-3", "35,176", 3) + _fact("c-2", "275,510", 3))
    filas = edgar._parse_portada_acciones(html)
    assert sorted((f["clase"], f["valor"]) for f in filas) == [("CommonClassAMember", 275_510_000.0),
                                                               ("CommonClassBMember", 35_176_000.0)]


def test_portada_total_sin_dimension_no_se_suma_dos_veces():
    html = (_ctx("t") + _ctx("a", (_AX, "us-gaap:CommonClassAMember")) + _ctx("b", (_AX, "us-gaap:CommonClassBMember"))
            + _fact("t", "310,686,000") + _fact("a", "275,510,000") + _fact("b", "35,176,000"))
    assert sum(f["valor"] for f in edgar._parse_portada_acciones(html)) == 310_686_000.0   # no 621M


def test_portada_descarta_contexto_de_otra_entidad():
    # co-registrante (LegalEntityAxis): sus acciones son de OTRA entidad → no entran a la suma
    html = (_ctx("c-1") + _ctx("sub", ("dei:LegalEntityAxis", "x:OpCoMember"))
            + _fact("c-1", "100,000,000") + _fact("sub", "40,000,000"))
    assert [f["valor"] for f in edgar._parse_portada_acciones(html)] == [100_000_000.0]


def test_fact_nil_autocerrado_no_se_come_al_siguiente():
    """Revisión 2026-12-21: un `<ix:nonFraction …/>` auto-cerrado (nil) hacía que la regex de apertura/cierre tomara
    el contenido del fact SIGUIENTE → la clase B quedaba con el valor de la A y la A desaparecía."""
    nil = '<ix:nonFraction name="dei:EntityCommonStockSharesOutstanding" contextRef="b" unitRef="shares" xsi:nil="true"/>'
    html = (_ctx("a", (_AX, "us-gaap:CommonClassAMember")) + _ctx("b", (_AX, "us-gaap:CommonClassBMember"))
            + nil + _fact("a", "275,510,000"))
    assert [(f["clase"], f["valor"]) for f in edgar._parse_portada_acciones(html)] == [("CommonClassAMember",
                                                                                         275_510_000.0)]


def test_portada_sin_inline_xbrl_devuelve_vacio():
    assert edgar._parse_portada_acciones("<html><body>10-Q sin inline XBRL</body></html>") == []


# --------------------------------------------------------------------------- balance desde el inline XBRL
# Auditoría tanda 2 (2026-12-21): deuda DIMENSIONAL (LMND/General Catalyst) y pasivos/compromisos en tags PROPIOS
# (HIMS adquisiciones, IREN capex) que companyfacts no trae.
def _ictx(cid, inst, *dims):
    mems = "".join(f'<xbrldi:explicitMember dimension="{d}">{m}</xbrldi:explicitMember>' for d, m in dims)
    seg = f"<xbrli:segment>{mems}</xbrli:segment>" if mems else ""
    return (f'<xbrli:context id="{cid}"><xbrli:entity>{seg}</xbrli:entity>'
            f'<xbrli:period><xbrli:instant>{inst}</xbrli:instant></xbrli:period></xbrli:context>')


def _ifact(name, cid, txt, unit="usd", scale=6):
    return f'<ix:nonFraction name="{name}" contextRef="{cid}" unitRef="{unit}" scale="{scale}">{txt}</ix:nonFraction>'


_BAL = "2026-09-30"
_DIA = "us-gaap:DebtInstrumentAxis"


def _html_balance(*facts, extra_ctx=""):
    base = (_ictx("b", _BAL) + _ictx("p", "2025-12-31") + extra_ctx
            + _ifact("us-gaap:Assets", "b", "1,000") + _ifact("us-gaap:Liabilities", "b", "600")
            + _ifact("us-gaap:Assets", "p", "900"))
    return base + "".join(facts)


def test_balance_inline_deuda_dimensional_suma_un_valor_por_instrumento():
    # estilo HIMS: LongTermDebt solo por instrumento (2030 + 2032); LMND: un solo miembro (General Catalyst)
    ctx = (_ictx("n30", _BAL, (_DIA, "x:Notes2030Member")) + _ictx("n32", _BAL, (_DIA, "x:Notes2032Member"))
           + _ictx("n30t", _BAL, (_DIA, "x:Notes2030Member"), ("us-gaap:LongtermDebtTypeAxis", "us-gaap:ConvertibleDebtMember")))
    html = _html_balance(_ifact("us-gaap:LongTermDebt", "n30", "977.2"), _ifact("us-gaap:LongTermDebt", "n32", "390.2"),
                         _ifact("us-gaap:LongTermDebt", "n30t", "977.2"), extra_ctx=ctx)
    b = edgar._parse_balance_inline(html)
    assert b["fecha_balance"] == _BAL
    assert round(b["deuda"]["LongTermDebt"]["valor"]) == 1_367_400_000      # 977,2 + 390,2 (sin contar dos veces 2030)
    assert len(b["deuda"]["LongTermDebt"]["miembros"]) == 2


def test_balance_inline_prefiere_el_valor_sin_dimension_y_usa_la_fecha_del_balance():
    ctx = _ictx("d", _BAL, (_DIA, "x:TermLoanMember"))
    html = _html_balance(_ifact("us-gaap:LongTermDebt", "b", "500"), _ifact("us-gaap:LongTermDebt", "d", "300"),
                         _ifact("us-gaap:LongTermDebt", "p", "450"), extra_ctx=ctx)
    assert edgar._parse_balance_inline(html)["deuda"]["LongTermDebt"] == {"valor": 500e6, "miembros": None}


def test_balance_inline_clasifica_tags_propios_y_filtra_lo_que_no_es_saldo():
    html = _html_balance(
        _ifact("hims:DeferredAcquisitionPayableCurrent", "b", "478.6"),
        _ifact("hims:EarnOutConsiderationNoncurrent", "b", "84.1"),
        _ifact("hims:EarnOutLiabilitiesFairValueDisclosureCurrent", "b", "23.6"),   # disclosure duplicada → afuera
        _ifact("iren:CapitalExpenditureCommitments", "b", "18,947"),
        _ifact("iren:LongTermDebtMaturityAfterYearFour", "b", "6,431"),             # cronograma → afuera
        _ifact("mksi:ConvertibleDebtCappedCallsInitialPricePerShare", "b", "154.32", unit="usdPerShare", scale=0),
        _ifact("hims:DeferredAcquisitionPayableCurrent", "p", "100"))               # comparativo viejo → afuera
    b = edgar._parse_balance_inline(html)
    assert sorted((p["nombre"], p["tipo"]) for p in b["pasivos_ext"]) == [
        ("hims:DeferredAcquisitionPayableCurrent", "adquisicion"), ("hims:EarnOutConsiderationNoncurrent", "adquisicion")]
    assert [c["nombre"] for c in b["compromisos"]] == ["iren:CapitalExpenditureCommitments"]


def test_balance_inline_sin_xbrl_devuelve_vacio():
    assert edgar._parse_balance_inline("<html>sin inline</html>") == {}


def test_holding_parent_only_toma_solo_el_contexto_del_registrante():
    # OSCR: Schedule II del 10-K (srt:ParentCompanyMember); un contexto con OTRO eje además del holding no cuenta
    ax = "dei:LegalEntityAxis"
    html = (_ictx("h25", "2025-12-31", (ax, "srt:ParentCompanyMember")) + _ictx("h24", "2024-12-31", (ax, "srt:ParentCompanyMember"))
            + _ictx("hx", "2025-12-31", (ax, "srt:ParentCompanyMember"), ("us-gaap:StatementBusinessSegmentsAxis", "x:SegMember"))
            + _ifact("us-gaap:CashAndCashEquivalentsAtCarryingValue", "h25", "335,923", scale=3)
            + _ifact("us-gaap:CashAndCashEquivalentsAtCarryingValue", "h24", "97,384", scale=3)
            + _ifact("us-gaap:CashAndCashEquivalentsAtCarryingValue", "hx", "999,999", scale=3)
            + _ifact("us-gaap:LongTermDebtNoncurrent", "h25", "430,095", scale=3))
    h = edgar._parse_holding(html)
    assert (h["fecha_balance"], h["caja"], h["deuda"]) == ("2025-12-31", 335_923_000.0, 430_095_000.0)


def test_portada_clase_combinada_no_se_suma_dos_veces():
    """Auditoría tanda 4 (IA1 §7.2, H1): ZETA informa A, B y el miembro combinado A+B → 510,9M en vez de 255,5M."""
    ab = (_AX, "zeta:CommonClassAAndCommonClassBMember")
    html = (_ctx("a", (_AX, "us-gaap:CommonClassAMember")) + _ctx("b", (_AX, "us-gaap:CommonClassBMember"))
            + _ctx("ab", ab) + _fact("a", "231,820,551") + _fact("b", "23,638,426") + _fact("ab", "255,458,977"))
    assert sum(f["valor"] for f in edgar._parse_portada_acciones(html)) == 255_458_977.0
    # control (VICR): dos clases válidas, ninguna es la suma de la otra → se suman las dos
    html2 = (_ctx("a", (_AX, "us-gaap:CommonClassAMember")) + _ctx("b", (_AX, "us-gaap:CommonClassBMember"))
             + _fact("a", "34,268,000") + _fact("b", "11,881,000"))
    assert sum(f["valor"] for f in edgar._parse_portada_acciones(html2)) == 46_149_000.0
