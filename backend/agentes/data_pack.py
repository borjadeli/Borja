"""Data pack assembler (Capa A, v2 doc 51 §3A / doc 52 Fase 3).

Ensambla el `DataPack` de una empresa desde las fuentes DETERMINISTAS de BORJA, cada número con
procedencia (fuente, known_at, kind). El data pack es INPUT de los agentes — nunca un veredicto ni
un ranking (anti-anchoring: el Analista ve cálculos, no "lo que opina el sistema").

Arquitectura de fuentes enchufables: una `Fuente` es `(ticker, as_of) -> list[DataPoint]`. Hoy está
cableada la capa de MERCADO (market_data). Las calculadoras (owner-FCF, dilución, runway, CRR, g_D,
reverse-DCF/T*, burden) se enchufan como fuentes adicionales a medida que se conectan sus insumos
(hechos extraídos) — ver `FUENTES_DEFAULT`.
"""
from __future__ import annotations

import json
import logging
from collections.abc import Callable
from datetime import date
from pathlib import Path

from backend.agentes.provenance import DataKind, DataPack, DataPoint, Source, Verification

log = logging.getLogger("agentes.data_pack")

_OVERRIDES_PATH = Path(__file__).resolve().parent.parent.parent / "data" / "overrides_datos.json"

Fuente = Callable[[str, date], list[DataPoint]]

# Formas de filing PERIÓDICO (reportan el balance/income completo cada trimestre/año). El "último filing periódico"
# es la referencia de vigencia del Verificador: un claim financiero anterior a él está desactualizado. doc 101 (fino
# IA): proxy ESTRUCTURAL por document_type, NO por "xbrl" in source.name (frágil: incluía derivados y excluía por
# accidente a extranjeros). 20-F/40-F/6-K = reportes de emisores extranjeros.
_FORMAS_PERIODICAS = {"10-Q", "10-K", "10-Q/A", "10-K/A", "20-F", "40-F", "6-K", "20-F/A", "40-F/A"}


def ultimo_filing_periodico(puntos: list[DataPoint]) -> date | None:
    """La fecha (known_at) del filing PERIÓDICO más reciente representado en el pack. Referencia de vigencia del
    Verificador. Estructural: mira el document_type de la fuente (no el nombre), y solo hechos ORIGINAL de filing."""
    fechas = [p.known_at for p in puntos
              if p.known_at is not None and p.kind == DataKind.ORIGINAL
              and (getattr(p.source, "document_type", None) or "").upper() in _FORMAS_PERIODICAS]
    return max(fechas) if fechas else None


# Tipos de filing que señalan un EVENTO MATERIAL (no periódico): 8-K/6-K (hechos relevantes, incl. earnings y guía en
# EX-99.1 vía items 2.02/7.01/8.01) y 424B/S-3 (emisión/registro de capital). Barrido para que el Analista no omita
# eventos posteriores al último 10-Q/20-F (auditoría IA1+IA2: Ophir $650M, emisión BELFB, Enercon, recompra MKSI $500M).
_FORMS_MATERIALES = ("8-K", "8-K/A", "6-K", "6-K/A", "424B3", "424B4", "424B5", "S-3", "S-3/A")


def barrido_eventos_materiales(ticker: str, desde: "date | None", *, get_filings_fn=None, dias: int = 150) -> list[dict]:
    """Lista DETERMINISTA de filings materiales (8-K/6-K/424B/S-3) POSTERIORES al último filing periódico, para que
    el Analista los CITE o DESCARTE. Best-effort: si EDGAR no responde, devuelve [] (no tumba el pack)."""
    try:
        from backend.services.edgar import get_recent_filings
        recientes = (get_filings_fn or get_recent_filings)(ticker, tipos=_FORMS_MATERIALES, dias=dias)
    except Exception:  # noqa: BLE001
        return []
    out: list[dict] = []
    for r in recientes or []:
        f = getattr(r, "fecha", None)
        fd = f.date() if hasattr(f, "date") else f
        items = (getattr(r, "items", "") or "")
        # El 8-K de RESULTADOS (item 2.02) suele ir JUNTO o justo ANTES del 10-Q, pero su EX-99.1 trae la GUÍA del
        # próximo trimestre (que NO está en el 10-Q) → se incluye aunque sea pre-periódico (IA2: 'leer el EX-99.1').
        es_earnings = "2.02" in items
        if desde is not None and fd is not None and fd <= desde and not es_earnings:
            continue   # pre-periódico y NO es el release de resultados → ya cubierto por el 10-Q/20-F
        out.append({"tipo": getattr(r, "tipo", "?"), "fecha": (fd.isoformat() if fd else None),
                    "items": items, "url": (getattr(r, "url", "") or "")})
    out.sort(key=lambda d: d.get("fecha") or "", reverse=True)
    return out


def fuente_mercado(ticker: str, as_of: date, *, snapshot_fn: Callable | None = None,
                   fx_fn: Callable | None = None) -> list[DataPoint]:
    """Precio, market cap, ADV y shares del feed de mercado (ORIGINAL). Deriva market_cap = precio×shares
    si el feed no lo trae (DERIVED, con sus insumos).

    Soporte extranjero (doc 76): el feed da los AGREGADOS en moneda de cotización. market_cap y ADV se
    CONVIERTEN a USD (todo el sistema razona en USD: banda del IPS, sizing). El precio por acción queda en
    moneda local con su etiqueta `currency` (es un quote nativo, no un agregado USD)."""
    if snapshot_fn is None:
        from backend.services.market_data import get_price_snapshot
        snapshot_fn = get_price_snapshot
    if fx_fn is None:
        from backend.services.market_data import fx_a_usd
        fx_fn = fx_a_usd
    snap = snapshot_fn(ticker)
    if snap is None:
        return []
    tk = ticker.upper()
    src = Source(name="Yahoo Finance", document_type="api")
    from backend.services.market_data import _UNIDAD_MENOR, montos_usd
    cur = getattr(snap, "currency", "USD") or "USD"
    # unidad menor (GBp = peniques): el FX es el de la moneda MAYOR y el ADV/precio se dividen por 100 (bug 2026-12-23:
    # el ADV de Londres salía 100× inflado; el marketCap de Yahoo ya viene en GBP)
    mayor, div = _UNIDAD_MENOR.get(cur, (cur.upper(), 1.0))
    fx = fx_fn(mayor) if mayor != "USD" else 1.0    # USD por 1 unidad de la moneda MAYOR
    nota_fx = None if (cur == "USD" or not fx) else (
        f"convertido de {cur} a USD (fx={fx:.6g}" + (f", {cur} = 1/{div:g} {mayor})" if div != 1.0 else ")"))
    mc_usd, adv_usd = montos_usd(snap, fx_fn=lambda _c: fx)
    out: list[DataPoint] = []

    def add(metric: str, value, unit: str, *, currency: str = "USD", kind: DataKind = DataKind.ORIGINAL,
            inputs=None, note: str | None = None) -> None:
        if value is None:
            return
        out.append(DataPoint(entity=tk, metric=metric, value=float(value), unit=unit, currency=currency,
                             kind=kind, source=src, known_at=as_of, inputs=inputs or [], note=note))

    add("precio", snap.precio_actual, cur, currency=cur)        # per-share: queda en moneda nativa
    # máximo/mínimo de 52 semanas (moneda nativa, como el precio) + caída desde el máximo: dato FIJO que el
    # Analista necesitaba y buscaba (a veces mal — tomó el precio del ATM como pico en ICHR). doc 101/IA2.
    add("max_52s", getattr(snap, "max_52s", None), cur, currency=cur)
    add("min_52s", getattr(snap, "min_52s", None), cur, currency=cur)
    _max = getattr(snap, "max_52s", None)
    if snap.precio_actual and _max and _max > 0:
        add("caida_desde_maximo", round(snap.precio_actual / _max - 1.0, 4), "fraccion",
            kind=DataKind.DERIVED, inputs=["precio", "max_52s"],
            note="precio/máximo_52s − 1 (ratio, negativo = por debajo del máximo)")
    # agregados → USD (si no hay FX, se deja en moneda local CLARAMENTE etiquetada para no leerlo como USD)
    adv = snap.volumen_diario_promedio_30d
    add("adv_30d_usd", adv_usd if fx else adv, "USD",
        currency="USD" if fx else cur, note=nota_fx)
    add("shares_outstanding", snap.shares_outstanding, "shares")
    if snap.market_cap is not None:
        add("market_cap", mc_usd if fx else snap.market_cap, "USD",
            currency="USD" if fx else mayor, note=nota_fx)
    elif snap.precio_actual and snap.shares_outstanding:
        mc_mayor = (snap.precio_actual / div) * snap.shares_outstanding     # peniques → libras
        add("market_cap", mc_mayor * fx if fx else mc_mayor, "USD", currency="USD" if fx else mayor,
            kind=DataKind.DERIVED, inputs=["precio", "shares_outstanding"], note=nota_fx)
    return out


# --------------------------------------------------------------------------- fuente XBRL (companyfacts)

# Conceptos XBRL de primera clase (P1, doc 60: companyfacts cubre el backbone financiero point-in-time).
# INSTANT = dato de balance (último instant); ANUAL = flujo del último año fiscal (~365d).
_XBRL_INSTANT = [
    ("cash", "CashAndCashEquivalentsAtCarryingValue", "USD"),
    ("stockholders_equity", "StockholdersEquity", "USD"),
    ("goodwill", "Goodwill", "USD"),
    ("intangibles_ex_goodwill", "IntangibleAssetsNetExcludingGoodwill", "USD"),
    ("shares_outstanding", "EntityCommonStockSharesOutstanding", "shares"),
    # r7 §1 (doc 78): lente de valuación por BACKLOG CONTRATADO. RPO = ingresos de performance obligations
    # pendientes (backlog contratado, ASC 606); contract_liability = anticipos cobrados de clientes. Son
    # ORIGINAL (hecho de filing, no volátil) → entran al hash. Cobertura real a medir (Gate A, doc 78).
    ("rpo", "RevenueRemainingPerformanceObligation", "USD"),
    ("contract_liability", "ContractWithCustomerLiability", "USD"),
    # r9 mapa vivo (doc 80 §B): inventarios → señal de DISOLUCIÓN del cuello (capex↑ + inventarios↑ + margen↓
    # aparece en el tablero XBRL ANTES que en la narrativa — insight de IA3).
    ("inventarios", "InventoryNet", "USD"),
]
_CAPEX_TAGS = ["PaymentsToAcquirePropertyPlantAndEquipment", "PaymentsToAcquireProductiveAssets"]
_XBRL_ANUAL = [
    ("operating_income_loss", "OperatingIncomeLoss", "USD"),
    ("cash_used_ops", "NetCashProvidedByUsedInOperatingActivities", "USD"),
    # capex (salida de caja, valor positivo) → la quema REAL en capital-intensivas (doc 72, bug del smoke).
    ("capex", "PaymentsToAcquirePropertyPlantAndEquipment", "USD"),
    ("gross_profit", "GrossProfit", "USD"),
    ("cost_of_revenue", "CostOfRevenue", "USD"),
    # evidencia de instrumentos dilutivos (preferidas convertibles / warrants): su CONVERSIÓN a acciones NO
    # está en companyfacts (vive en las notas, Fase 2). Sirven para disparar la señal de overhang (doc 72 B1).
    ("convertible_pref_proceeds", "ProceedsFromIssuanceOfConvertiblePreferredStock", "USD"),
    ("warrant_proceeds", "ProceedsFromIssuanceOfWarrants", "USD"),
    # reading-depth (IA1/IA2, doc 101): datos que el Analista declaraba "desconocidos" pese a estar en el filing
    # citado → al pack, de XBRL. D&A (para EBITDA), dividendos y RECOMPRAS reales (asignación de caja/acciones).
    ("d_and_a", "DepreciationDepletionAndAmortization", "USD"),
    ("dividendos_pagados", "PaymentsOfDividendsCommonStock", "USD"),
    ("recompras", "PaymentsForRepurchaseOfCommonStock", "USD"),
]

# Recursos líquidos: caja + valores negociables. Los emisores TAGEAN DISTINTO lo mismo (fragmentación XBRL):
# se resuelve por candidatos, primero-encontrado. El combinado ya incluye caja+ST (MP); si no, caja + ST
# current (OKLO/RGTI) + securities noncurrent (ladder de tesorería, igual de líquido para financiar la op).
# Arregla el bug del smoke: tomábamos solo CashAndCashEquivalents ($429M en MP vs $1.452,6M reales). doc 72.
_LIQ_COMBINADO = ["CashCashEquivalentsAndShortTermInvestments"]
_MKT_SEC_CURRENT = ["DebtSecuritiesAvailableForSaleExcludingAccruedInterestCurrent",
                    "AvailableForSaleSecuritiesDebtSecuritiesCurrent", "ShortTermInvestments",
                    "MarketableSecuritiesCurrent"]
_MKT_SEC_NONCURRENT = ["DebtSecuritiesAvailableForSaleExcludingAccruedInterestNoncurrent",
                       "MarketableSecuritiesNoncurrent", "LongTermInvestments"]
# deuda de largo plazo (r5 item 3: parte del set dorado; también insumo futuro del equity bridge).
_DEUDA_LP = ["LongTermDebtNoncurrent", "LongTermDebt", "LongTermDebtAndCapitalLeaseObligations"]
# De los tags de deuda LP, cuáles EXCLUYEN inequívocamente la porción corriente (→ sumar debt_current es correcto,
# no doble conteo). `LongTermDebt` es un TOTAL (doc US-GAAP: "including current and noncurrent portions"). En
# cambio `LongTermDebtAndCapitalLeaseObligations` es NO-CORRIENTE ("classified as noncurrent"): FASB define un
# elemento APARTE `...IncludingCurrentMaturities` para la variante con corriente, y el sibling `...Current` capta la
# porción corriente en `_DEUDA_CORRIENTE`. Re-auditoría doc 101 (2026-12-16): estaba mal clasificado como total →
# sub-contaba la deuda corriente en el EV de un nombre que reporta la deuda bajo ese tag. doc 101 P1.1: la decisión
# es ESTRUCTURAL (DataPoint.xbrl_tag), no parseo del string de `note`.
_DEUDA_LP_NONCURRENT = {"LongTermDebtNoncurrent", "LongTermDebtAndCapitalLeaseObligations",
                        "ConvertibleDebtNoncurrent", "ConvertibleLongTermNotesPayable"}
# convertibles cuando son TODA la deuda LP del emisor (HIMS). ConvertibleNotesPayable es total (incluye la corriente).
_DEUDA_CONVERTIBLE = ["ConvertibleDebtNoncurrent", "ConvertibleLongTermNotesPayable", "ConvertibleNotesPayable"]
# del balance inline (auditoría tanda 2): prioridad total → partes, igual criterio que companyfacts.
_INLINE_DEUDA_LP = ("LongTermDebt", "LongTermDebtNoncurrent", "LongTermDebtAndCapitalLeaseObligations",
                    "ConvertibleNotesPayable", "ConvertibleDebtNoncurrent", "LineOfCredit", "SecuredDebt",
                    "NotesPayable", "OtherLongTermDebt")
_INLINE_DEUDA_CORRIENTE = ("DebtCurrent", "LongTermDebtCurrent", "ConvertibleDebtCurrent", "LinesOfCreditCurrent",
                           "ShortTermBorrowings")
# deuda CORRIENTE (vence <1 año: convertibles en corto, cuotas de préstamo, revolver). doc 100 P0.2/IA2: el EV
# la OMITÍA (usaba solo _DEUDA_LP) → subestimaba la deuda de cualquier nombre con vencimientos en el año (MKSI:
# $1.4B de convertibles en corto quedaban fuera del EV). `emit_primero` toma el tag más abarcativo disponible.
_DEUDA_CORRIENTE = ["DebtCurrent", "LongTermDebtCurrent", "LongTermDebtAndCapitalLeaseObligationsCurrent",
                    "ShortTermBorrowings"]
# Margen bruto SUPUESTO para ajustar el RPO de un pre-revenue sin ventas (versionado; conservador). El valor queda
# declarado en la nota del punto → el PM/Verificador ve que es un supuesto, no un dato.
_MARGEN_PRE_REVENUE = 0.40


def _d(s: str | None) -> date | None:
    try:
        return date.fromisoformat(s) if s else None
    except (TypeError, ValueError):
        return None


def _pit(entries: list[dict], as_of: date, *, anual: bool, dur_dias: tuple[int, int] | None = None) -> dict | None:
    """Entry POINT-IN-TIME: el más reciente con `filed <= as_of` (anti look-ahead + trae lo ÚLTIMO, no lo
    viejo — doc 60). `anual`: solo duraciones ~1 año fiscal (350-380d). `dur_dias=(lo,hi)`: filtra por
    duración (p.ej. trimestral ~80-100d). Sin ninguno: el último instant."""
    rango = (350, 380) if anual else dur_dias
    cand = []
    for e in entries:
        f = _d(e.get("filed"))
        end = _d(e.get("end"))
        if not f or not end or f > as_of:
            continue
        if rango is not None:
            start = _d(e.get("start"))
            if not start or not (rango[0] <= (end - start).days <= rango[1]):
                continue
        cand.append(e)
    return max(cand, key=lambda e: (e["end"], e["filed"])) if cand else None


def _serie_anual(entries: list[dict], as_of: date, n: int = 8) -> list[tuple[int, float]]:
    """Serie de valores ANUALES (duración ~1 año fiscal) por ejercicio, MÁS RECIENTE primero, hasta n años.
    Anti look-ahead (filed<=as_of). Dedup por año de cierre, quedándose con el valor de filing MÁS RECIENTE
    (= el valor final/reexpresado). Base para anclar la normalización en HISTORIA real, no 'de memoria' (IA1/IA2)."""
    por_ano: dict[int, dict] = {}
    for e in entries:
        f, end, start = _d(e.get("filed")), _d(e.get("end")), _d(e.get("start"))
        if not f or not end or not start or f > as_of or e.get("val") is None:
            continue
        if not (350 <= (end - start).days <= 380):     # solo anuales
            continue
        y = end.year
        if y not in por_ano or f > _d(por_ano[y]["filed"]):
            por_ano[y] = e
    return [(y, float(por_ano[y]["val"])) for y in sorted(por_ano, reverse=True)[:n]]


def _pit_cercano(entries: list[dict], as_of: date, objetivo: date) -> dict | None:
    """Instant con `filed <= as_of` cuyo `end` esté MÁS CERCA de `objetivo` (para la foto de hace ~1 año)."""
    cand = [e for e in entries if _d(e.get("filed")) and _d(e.get("end"))
            and _d(e["filed"]) <= as_of]
    return min(cand, key=lambda e: abs((_d(e["end"]) - objetivo).days)) if cand else None


# IFRS (20-F/40-F): companyfacts trae el namespace ifrs-full de las extranjeras que presentan en XBRL (ERO 40-F en USD,
# SHMD 20-F en EUR). Solo el ANUAL (los trimestres van en 6-K, sin XBRL). Auditoría tanda 2 (punto 8): el pack de ERO
# usaba Yahoo — `revenue` era TTM rotulado como anual y `revenue_fy_prev` no coincidía con ningún año del 40-F → el
# crecimiento salía de períodos mezclados y el Verificador no tenía contra qué contrastar.
_SRC_IFRS = "SEC XBRL (companyfacts, IFRS 20-F/40-F)"
_IFRS_REVENUE = ("Revenue", "RevenueFromContractsWithCustomers")
_IFRS_FLUJOS = [                                     # (métrica del pack, tags ifrs-full en orden de preferencia)
    ("gross_profit", ("GrossProfit",)),
    ("operating_income_loss", ("ProfitLossFromOperatingActivities",)),
    ("cash_used_ops", ("CashFlowsFromUsedInOperatingActivities",)),
    ("capex", ("PurchaseOfPropertyPlantAndEquipmentClassifiedAsInvestingActivities",)),
    ("dividendos_pagados", ("DividendsPaidClassifiedAsFinancingActivities",)),
    ("recompras", ("PaymentsToAcquireOrRedeemEntitysShares",)),
]
# saldos SIN uso en el EV (la caja/deuda siguen de Yahoo: más recientes que el cierre anual, y no duplican `liquidez`)
_IFRS_SALDOS = [
    ("stockholders_equity", ("EquityAttributableToOwnersOfParent", "Equity")),
    ("goodwill", ("Goodwill",)),
    ("inventarios", ("Inventories",)),
]
# un anual con cierre de hace más de ~16 meses ya no es "el último ejercicio" (SHMD: el último 20-F es FY2024) → no se
# usa como backbone (queda Yahoo, como hoy); la HISTORIA sí se emite (es ancla de normalización, no el dato vigente).
_IFRS_MAX_EDAD_DIAS = 490


def _moneda_ifrs(ifrs: dict) -> str | None:
    """Moneda de presentación: la de las entradas de revenue (la unidad más reciente si hubiera varias)."""
    mejor = None
    for tag in _IFRS_REVENUE:
        for unidad, ents in ((ifrs.get(tag) or {}).get("units") or {}).items():
            if len(unidad) != 3 or not unidad.isalpha() or not ents:
                continue
            fin = max((e.get("end") or "") for e in ents)
            if mejor is None or fin > mejor[1]:
                mejor = (unidad.upper(), fin)
    return mejor[0] if mejor else None


def _puntos_ifrs(tk: str, ifrs: dict, as_of: date, fx_fn) -> tuple[list[DataPoint], dict]:
    """Backbone ANUAL de una extranjera que presenta en IFRS: flujos del último ejercicio + saldos no-EV, en USD (FX
    del día; el monto en moneda de origen va en `valor_local`, que es lo que entra al hash). Devuelve (puntos, series
    por ejercicio en USD para la historia)."""
    moneda = _moneda_ifrs(ifrs)
    if not moneda:
        return [], {}
    fx = 1.0 if moneda == "USD" else fx_fn(moneda)
    if not fx:
        log.warning("IFRS %s: sin FX %s→USD — no se emite el backbone del filing", tk, moneda)
        return [], {}

    def ents(tags):
        for t in tags:                                    # primer tag con un anual vigente (no mezclar conceptos)
            e = ((ifrs.get(t) or {}).get("units") or {}).get(moneda) or []
            if e:
                return t, e
        return None, []

    out: list[DataPoint] = []
    nota_fx = "" if moneda == "USD" else f" · {moneda}→USD al FX de hoy ({fx:.4g}); el monto en {moneda} va en valor_local"

    def emit(metric, entry, tag, period_type):
        if entry is None or entry.get("val") is None:
            return
        v = float(entry["val"])
        out.append(DataPoint(
            entity=tk, metric=metric, value=round(v * fx, 0), unit="USD", currency="USD",
            valor_local=(v if moneda != "USD" else None), period_end=_d(entry.get("end")), period_type=period_type,
            fiscal_label=f"{entry.get('fp') or ''} {entry.get('fy') or ''}".strip() or None,
            kind=DataKind.ORIGINAL, verification=Verification.CONFIRMED_FILING,
            source=Source(name=_SRC_IFRS, document_type=entry.get("form"), published_at=_d(entry.get("end"))),
            known_at=_d(entry.get("filed")), xbrl_tag=f"ifrs-full:{tag}",
            note=f"accn={entry.get('accn')} tag=ifrs-full:{tag} · ANUAL del {entry.get('form')}{nota_fx}"))

    t_rev, rev = ents(_IFRS_REVENUE)
    series = {"revenue": [(y, v * fx) for y, v in _serie_anual(rev, as_of)]}
    for metric, tags in (("gross_profit", ("GrossProfit",)),
                         ("operating_income_loss", ("ProfitLossFromOperatingActivities",))):
        series[metric] = [(y, v * fx) for y, v in _serie_anual(ents(tags)[1], as_of)]
    cur = _pit(rev, as_of, anual=True)
    if cur is None or not _d(cur.get("end")) or (as_of - _d(cur["end"])).days > _IFRS_MAX_EDAD_DIAS:
        return [], series                                 # anual viejo → no es backbone (la historia sí)
    fin = _d(cur["end"])
    emit("revenue", cur, t_rev, "FY")
    from datetime import timedelta as _td
    anuales = [e for e in rev if _d(e.get("start")) and _d(e.get("end"))
               and 350 <= (_d(e["end"]) - _d(e["start"])).days <= 380 and _d(e["end"]) < fin]
    prev = _pit_cercano(anuales, as_of, fin - _td(days=365))
    if prev is not None:                                 # del mismo ejercicio, la versión presentada MÁS NUEVA
        prev = max((e for e in anuales if e.get("end") == prev.get("end")), key=lambda e: e.get("filed") or "")
    if prev is not None and abs((_d(prev["end"]) - (fin - _td(days=365))).days) <= 15:
        emit("revenue_fy_prev", prev, t_rev, "FY")
    for metric, tags in _IFRS_FLUJOS:
        tag, e = ents(tags)
        x = _pit(e, as_of, anual=True)
        if x is not None and _d(x.get("end")) == fin:      # MISMO ejercicio que el revenue (no mezclar años)
            emit(metric, x, tag, "FY")
    for metric, tags in _IFRS_SALDOS:
        tag, e = ents(tags)
        x = _pit(e, as_of, anual=False)
        if x is not None and _d(x.get("end")) == fin:
            emit(metric, x, tag, "instant")
    return out, series


def fuente_xbrl(ticker: str, as_of: date, *, companyfacts_fn=None, cik_fn=None, portada_fn=None,
                balance_fn=None, holding_fn=None, fx_fn=None) -> list[DataPoint]:
    """XBRL de SEC companyfacts como DataPoints ORIGINAL point-in-time (P1 paso 1, doc 59/60). Cada punto
    lleva `known_at`=fecha de filing (public), período y la accession en `note` (linaje). Toma SIEMPRE lo
    último disponible al `as_of` (arregla el freshness del smoke: usaba Q4-25 teniendo Q2-26)."""
    if companyfacts_fn is None or cik_fn is None:
        from backend.services.edgar import (_get_companyfacts, _revenue_concept, balance_inline, conteo_portada,
                                            get_cik, holding_parent_10k)
        cik_fn = cik_fn or get_cik
        companyfacts_fn = companyfacts_fn or _get_companyfacts
        rev_fn = _revenue_concept
        portada_fn = portada_fn or conteo_portada
        balance_fn = balance_fn or balance_inline
        holding_fn = holding_fn or holding_parent_10k
    else:
        rev_fn = None
    cik = cik_fn(ticker)
    facts = companyfacts_fn(cik) if cik else None
    if not facts:
        return []
    tk = ticker.upper()
    out: list[DataPoint] = []

    def emit(metric: str, entry: dict | None, unit: str, period_type: str, *, tag: str | None = None,
             nota_extra: str = "") -> None:
        if entry is None or entry.get("val") is None:
            return
        nota = (f"accn={entry.get('accn')}" + (f" tag={tag}" if tag else "")   # tag: qué concepto XBRL ganó (EV)
                + (f" · {nota_extra}" if nota_extra else ""))
        out.append(DataPoint(
            entity=tk, metric=metric, value=float(entry["val"]), unit=unit, currency="USD",
            period_end=_d(entry.get("end")), period_type=period_type,
            fiscal_label=f"{entry.get('fp') or ''} {entry.get('fy') or ''}".strip() or None,
            # XBRL SÍ es un filing → CONFIRMED_FILING honesto (caso legítimo, a diferencia de Yahoo=None).
            kind=DataKind.ORIGINAL, verification=Verification.CONFIRMED_FILING,
            source=Source(name="SEC XBRL (companyfacts)", document_type=entry.get("form"),
                          published_at=_d(entry.get("end"))),
            known_at=_d(entry.get("filed")), xbrl_tag=tag, note=nota))

    from backend.services.edgar import _extract_concept
    _Q = (80, 100)   # duración trimestral ~90d
    for metric, tag, unit in _XBRL_INSTANT:
        emit(metric, _pit(_extract_concept(facts, tag, unit=unit), as_of, anual=False), unit, "instant")
    # CONTEO POR CLASE desde la PORTADA del último periódico (auditoría IA1 2026-12-21): companyfacts deja afuera los
    # facts con eje de clase → OSCR/HIMS no tienen el dei ahí e IREN quedó congelado en may-26. La portada (inline
    # XBRL) trae cada clase; su SUMA es la reconciliación real que pedía la auditoría del 17-12. Reemplaza al de
    # companyfacts si es igual o más nueva. Solo en modo real (los tests inyectan companyfacts y no tocan la red).
    if portada_fn is not None:
        try:
            port = portada_fn(tk, as_of.isoformat())
        except Exception:  # noqa: BLE001 — sin portada queda el dato de companyfacts (o nada)
            port = None
        if port and port.get("total"):
            previo = next((p for p in out if p.metric == "shares_outstanding"), None)
            f_port = _d(port.get("fecha_filing"))
            if f_port and (previo is None or previo.known_at is None or f_port >= previo.known_at):
                if previo is not None:
                    out.remove(previo)
                clases = " + ".join(f"{(c.get('clase') or 'única').replace('Member', '')} {c['valor']:,.0f}"
                                    for c in port.get("clases", []))
                out.append(DataPoint(
                    entity=tk, metric="shares_outstanding", value=float(port["total"]), unit="shares",
                    currency="USD", period_end=f_port, period_type="instant",
                    kind=DataKind.ORIGINAL, verification=Verification.CONFIRMED_FILING,
                    source=Source(name=f"SEC XBRL (portada {port.get('form')}, suma de clases)",
                                  document_type=port.get("form"), published_at=f_port),
                    known_at=f_port, xbrl_tag="EntityCommonStockSharesOutstanding",
                    note=f"accn={port.get('accn')} · {clases}"))
    # capex (auditoría tanda 3, P2): algunos emisores lo taguean como PaymentsToAcquireProductiveAssets (EME: $112,8M
    # FY2025) y no tienen el tag principal → el pack no tenía capex y el FCF salía = flujo operativo. Gana el tag con
    # el ejercicio MÁS RECIENTE (un tag que el emisor dejó de usar no tapa al vigente).
    def _fy_end(t: str):
        e = _pit(_extract_concept(facts, t, unit="USD"), as_of, anual=True)
        return _d(e.get("end")) if e and e.get("val") is not None else None
    _capex_tags = [t for t in _CAPEX_TAGS if _fy_end(t)]
    _tag_capex = max(_capex_tags, key=lambda t: _fy_end(t)) if _capex_tags else _CAPEX_TAGS[0]
    for metric, tag, unit in _XBRL_ANUAL:
        if metric == "capex":
            tag = _tag_capex
        ents = _extract_concept(facts, tag, unit=unit)
        emit(metric, _pit(ents, as_of, anual=True), unit, "FY")
        # versión TRIMESTRAL (Q) del mismo flujo → contrasta claims de earnings (revenue/burn del trimestre),
        # que antes caían a REVIEW por "período distinto" (smoke #3). metric_q para no colisionar con el FY.
        emit(f"{metric}_q", _pit(ents, as_of, anual=False, dur_dias=_Q), unit, "Q")
        # IA2 (re-audit doc 101): el cash flow en un 10-Q es ACUMULADO del año (9M), no trimestral — el `_q` (filtro
        # ~90d) solo captura el Q1 y nunca muestra los 6/9 meses (de ahí el "flujo de 9M desconocido" del memo MKSI).
        # Emitir el acumulado MÁS RECIENTE (_ytd) + el TTM (FY − YTD del año previo + YTD actual) → el flujo del
        # período queda visible/verificable.
        from datetime import timedelta as _tdelta
        # re-audit self-review: NO usar _pit(anual=False) suelto — en métricas de P&L el 10-Q taguea el 3M standalone
        # Y el YTD acumulado con el MISMO end/filed → el desempate de max(end,filed) es arbitrario y podía tomar el
        # trimestre y etiquetarlo "acumulado". Tomar explícitamente el end más reciente y, a igual end, la duración
        # MÁS LARGA (= el acumulado YTD, no el trimestre).
        cands_ytd = [e for e in ents if _d(e.get("filed")) and _d(e.get("end")) and _d(e.get("start"))
                     and _d(e["filed"]) <= as_of]
        # `filed` como desempate (IA1/IA2): ante reexpresiones, preferir la última versión del mismo período.
        ytd = max(cands_ytd, key=lambda e: (_d(e["end"]), (_d(e["end"]) - _d(e["start"])).days, _d(e["filed"]))) \
            if cands_ytd else None
        s_ytd = _d(ytd.get("start")) if ytd else None
        e_ytd = _d(ytd.get("end")) if ytd else None
        if ytd and s_ytd and e_ytd:
            meses = round((e_ytd - s_ytd).days / 30.4)
            if meses < 11:                                     # no duplicar el FY (ya emitido arriba)
                emit(f"{metric}_ytd", ytd, unit, "YTD",
                     nota_extra=f"acumulado {meses} meses (el cash flow en un 10-Q es YTD, NO trimestral)")
                # TTM = FY completo − YTD del año previo + YTD actual. SOLO si los períodos son REALMENTE comparables
                # (IA2 §3): el FY debe ser el ejercicio ANTERIOR (fy.end ≈ ytd.start−1d) y el YTD previo caer a ±15d de
                # un año antes. Si no, NO se calcula (no mezclar años). Se emite como DERIVED (no ORIGINAL/CONFIRMED:
                # es un cálculo, no un número reportado — no debe "confirmar" un claim como si lo dijera el filing).
                fy = _pit(ents, as_of, anual=True)
                mismos = [x for x in ents if _d(x.get("start")) and _d(x.get("end"))
                          and abs((_d(x["end"]) - _d(x["start"])).days - (e_ytd - s_ytd).days) <= 20]
                ytd_prev = _pit_cercano(mismos, as_of, e_ytd - _tdelta(days=365))
                fy_ok = (fy and _d(fy.get("end")) and fy.get("val") is not None
                         and abs((_d(fy["end"]) - (s_ytd - _tdelta(days=1))).days) <= 15)
                prev_ok = (ytd_prev and _d(ytd_prev.get("end")) and ytd_prev.get("val") is not None
                           and abs((_d(ytd_prev["end"]) - (e_ytd - _tdelta(days=365))).days) <= 15)
                if fy_ok and prev_ok:
                    ttm = float(fy["val"]) - float(ytd_prev["val"]) + float(ytd["val"])
                    out.append(DataPoint(
                        entity=tk, metric=f"{metric}_ttm", value=round(ttm, 0), unit=unit, currency="USD",
                        kind=DataKind.DERIVED, source=Source(name="derivado:ttm", document_type="derived"),
                        known_at=_d(ytd.get("filed")), period_type="TTM",
                        note=(f"TTM (DERIVADO, no reportado) = FY {float(fy['val']) / 1e6:,.0f}M − YTD previo "
                              f"{float(ytd_prev['val']) / 1e6:,.0f}M + YTD actual {float(ytd['val']) / 1e6:,.0f}M | "
                              f"linaje accn: fy={fy.get('accn')} prev={ytd_prev.get('accn')} ytd={ytd.get('accn')}")))
    if rev_fn is not None:                            # revenue concatena tags (ASC 606); solo en modo real
        rev = rev_fn(facts)
        cur_fy = _pit(rev, as_of, anual=True)
        emit("revenue", cur_fy, "USD", "FY")
        emit("revenue_q", _pit(rev, as_of, anual=False, dur_dias=_Q), "USD", "Q")
        # revenue del FY ANTERIOR → crecimiento YoY en la lente de valuación (r7 §1). Entre las anuales, la
        # que termina más cerca de (cierre actual − 1 año). Si no hay dos FY, simplemente no se emite.
        if cur_fy and _d(cur_fy.get("end")):
            from datetime import timedelta as _td
            anuales = [e for e in rev if _d(e.get("start")) and _d(e.get("end"))
                       and 350 <= (_d(e["end"]) - _d(e["start"])).days <= 380]
            emit("revenue_fy_prev", _pit_cercano(anuales, as_of, _d(cur_fy["end"]) - _td(days=365)), "USD", "FY")

    # HISTORIA multi-año (ancla de normalización — que el Analista NO use "de memoria"; IA1/IA2 doc 101). Serie
    # por FY + promedio + récord, en la nota (el render del pack ahora muestra las notas).
    def _emit_historia(metric: str, serie: list[tuple[int, float]], etiqueta: str) -> None:
        if len(serie) < 2:
            return
        vals = [v for _, v in serie]
        prom = sum(vals) / len(vals)
        rec_y, rec_v = max(serie, key=lambda x: x[1])
        cuerpo = " · ".join(f"FY{y} {v / 1e6:,.0f}M" for y, v in serie)
        # source SIN "xbrl" en el nombre a propósito: es una serie DERIVADA (known_at=hoy), NO el último filing
        # periódico. Si dijera "xbrl", contaminaría el proxy `ultimo_filing_periodico` del Verificador/consistencia
        # (que hace max(known_at de puntos xbrl)) → marcaría HOY como el último filing y todo claim quedaría "stale".
        out.append(DataPoint(
            entity=tk, metric=metric, value=round(prom, 0), unit="USD", currency="USD", kind=DataKind.DERIVED,
            source=Source(name="serie_anual:companyfacts", document_type="serie"), known_at=as_of,
            note=(f"{etiqueta} por FY (anti look-ahead): {cuerpo} | promedio {len(serie)}a {prom / 1e6:,.0f}M · "
                  f"récord {rec_v / 1e6:,.0f}M (FY{rec_y}). value=promedio. Base para normalizar — OJO: el op income "
                  f"GAAP incluye impairments/one-offs y cambios de perímetro (M&A); para EBITDA mid-cycle usá la "
                  f"serie `ebitda_proxy_historia_fy` y ajustá los one-offs.")))
        # IA2 (re-audit doc 101): emitir el RÉCORD de la serie como valor ESTRUCTURADO → el Verificador marca si el
        # mid-cycle que el Analista guarda lo supera (un mid-cycle normalizado > récord no es normalización, es
        # optimismo; el error clase doc 100 en el campo que se guarda).
        out.append(DataPoint(
            entity=tk, metric=metric.replace("historia", "record"), value=round(rec_v, 0), unit="USD",
            currency="USD", kind=DataKind.DERIVED,
            source=Source(name="serie_anual:companyfacts", document_type="serie"), known_at=as_of,
            note=f"récord histórico de {etiqueta}: FY{rec_y} {rec_v / 1e6:,.0f}M (serie de {len(serie)} años)"))
    rev_serie = _serie_anual(rev_fn(facts), as_of) if rev_fn is not None else []
    gp_serie = _serie_anual(_extract_concept(facts, "GrossProfit", unit="USD"), as_of)
    oi_serie = _serie_anual(_extract_concept(facts, "OperatingIncomeLoss", unit="USD"), as_of)
    dna_serie: list = []
    for _t in ("DepreciationDepletionAndAmortization", "DepreciationAmortizationAndAccretionNet",
               "DepreciationAndAmortization"):
        dna_serie = _serie_anual(_extract_concept(facts, _t, unit="USD"), as_of)
        if dna_serie:
            break
    # extranjera en IFRS (20-F/40-F) sin us-gaap: backbone ANUAL del filing + su historia (punto 8, tanda 2)
    _ifrs = (facts.get("facts") or {}).get("ifrs-full") or {}
    if _ifrs and not (facts.get("facts") or {}).get("us-gaap"):
        if fx_fn is None:
            from backend.services.market_data import fx_a_usd as fx_fn
        try:
            _pts, _series = _puntos_ifrs(tk, _ifrs, as_of, fx_fn)
        except Exception as e:  # noqa: BLE001 — sin backbone IFRS queda el fallback de Yahoo, como antes
            log.warning("IFRS %s: no pude armar el backbone (%s)", tk, e)
            _pts, _series = [], {}
        out.extend(_pts)
        rev_serie = _series.get("revenue") or rev_serie
        gp_serie = _series.get("gross_profit") or gp_serie
        oi_serie = _series.get("operating_income_loss") or oi_serie
    if rev_serie:
        _emit_historia("revenue_historia_fy", rev_serie, "revenue")
    if gp_serie:
        _emit_historia("gross_profit_historia_fy", gp_serie, "gross profit")
    _emit_historia("operating_income_historia_fy", oi_serie, "operating income")
    # EBITDA proxy = op income + D&A por año (años comunes) — el método pide EBITDA mid-cycle anclado a historia.
    oi_d, dna_d, rev_d, gp_d = dict(oi_serie), dict(dna_serie), dict(rev_serie), dict(gp_serie)
    ebitda = sorted(((y, oi_d[y] + dna_d[y]) for y in oi_d if y in dna_d), reverse=True)
    if len(ebitda) >= 2:
        _emit_historia("ebitda_proxy_historia_fy", ebitda, "EBITDA proxy (op income + D&A)")
    # MÁRGENES por FY (GM% / op%) — ancla de normalización de MÁRGENES, no "de memoria" (IA1/IA2 hallazgo #1).
    anos = [y for y in sorted(set(rev_d) & set(oi_d), reverse=True)[:8] if rev_d.get(y)]
    if len(anos) >= 2:
        det = " · ".join((f"FY{y} GM{gp_d[y] / rev_d[y] * 100:.0f}%/op{oi_d[y] / rev_d[y] * 100:.0f}%"
                          if y in gp_d else f"FY{y} op{oi_d[y] / rev_d[y] * 100:.0f}%") for y in anos)
        op_prom = sum(oi_d[y] / rev_d[y] for y in anos) / len(anos) * 100
        out.append(DataPoint(
            entity=tk, metric="margenes_historia_fy", value=round(op_prom, 2), unit="pct", kind=DataKind.DERIVED,
            source=Source(name="serie_anual:companyfacts", document_type="serie"), known_at=as_of,
            note=f"márgenes por FY: {det}. value=op margin promedio {len(anos)}a. Normalizá sobre ESTO, no de memoria."))
    # Acciones de hace ~1 año (insumo de dilución); separado para no colisionar con el latest.
    sh = _extract_concept(facts, "EntityCommonStockSharesOutstanding", unit="shares")
    from datetime import timedelta
    emit("shares_outstanding_1y", _pit_cercano(sh, as_of, as_of - timedelta(days=365)), "shares", "instant")
    # Valores negociables (componentes crudos de liquidez) — primero-encontrado entre tags equivalentes. Se
    # emiten como ORIGINAL (un tag) para la lineage; la suma (liquidez) la deriva fuente_calculadoras. doc 72.
    def emit_primero(metric: str, tags: list[str], *, solo_fresco: bool = False) -> None:
        # Entre tags equivalentes: el PRIMER tag FRESCO (known_at dentro de ~400d del as_of) en orden de
        # prioridad. Si ninguno es fresco, cae al primer stale (no perdemos el dato, pero preferimos fresco).
        # Antes tomaba el primero-con-dato → un tag viejo tapaba uno fresco (p.ej. RXRX dejó de reportar
        # LongTermDebtNoncurrent en 2022 y su deuda actual vive en otro tag → emitía el stale de 2022).
        from datetime import timedelta as _td
        limite = as_of - _td(days=400)
        stale = None
        stale_tag = None
        for t in tags:
            e = _pit(_extract_concept(facts, t, unit="USD"), as_of, anual=False)
            if e and e.get("val") is not None:
                f = _d(e.get("filed"))
                if f and f >= limite:
                    emit(metric, e, "USD", "instant", tag=t)
                    return
                if stale is None:
                    stale, stale_tag = e, t
        if stale is not None and not solo_fresco:
            emit(metric, stale, "USD", "instant", tag=stale_tag)
    emit_primero("cash_and_sti", _LIQ_COMBINADO)
    emit_primero("short_term_investments", _MKT_SEC_CURRENT)
    emit_primero("long_term_investments", _MKT_SEC_NONCURRENT)
    emit_primero("long_term_debt", _DEUDA_LP)
    emit_primero("debt_current", _DEUDA_CORRIENTE)
    # CONVERTIBLES (auditoría tanda 2, HIMS): un emisor cuya única deuda son convertibles los tagea como
    # ConvertibleDebtNoncurrent / ConvertibleNotesPayable, fuera de _DEUDA_LP → el pack veía deuda $0 (EV $2,47B vs
    # $4,5B real). Solo se emite si NO hay deuda LP vigente (si la hay, el convertible ya está adentro del total) →
    # el hash del dossier cambia solo en los nombres cuya deuda estaba mal. Solo fresco: un convertible viejo pudo
    # haberse cancelado.
    _lp = next((p for p in out if p.metric == "long_term_debt"), None)
    if _lp is None or _lp.known_at is None or (as_of - _lp.known_at).days > 400:
        emit_primero("convertible_debt", _DEUDA_CONVERTIBLE, solo_fresco=True)
        _cv = next((p for p in out if p.metric == "convertible_debt"), None)
        if _cv is not None and not _cv.value:
            out.remove(_cv)                  # un convertible en 0 no aporta deuda y solo cambiaría el hash
    if balance_fn is not None:
        try:
            _bal = balance_fn(tk, as_of.isoformat())
        except Exception:  # noqa: BLE001 — sin el inline queda lo de companyfacts
            _bal = None
        if _bal:
            out.extend(_puntos_balance_inline(tk, as_of, _bal, out))
            if holding_fn is not None and _es_regulada(_bal.get("sic")):
                try:
                    _hold = holding_fn(tk, as_of.isoformat())
                except Exception:  # noqa: BLE001
                    _hold = None
                if _hold and _hold.get("caja") is not None:
                    _liq_h = float(_hold["caja"]) + float(_hold.get("inversiones") or 0.0)
                    out.append(DataPoint(
                        entity=tk, metric="liquidez_holding", value=round(_liq_h, 0), unit="USD", currency="USD",
                        period_end=_d(_hold.get("fecha_balance")), period_type="instant", kind=DataKind.DERIVED,
                        estado="COMPUTED", verification=Verification.CONFIRMED_FILING,
                        source=Source(name="SEC XBRL (10-K, estados del registrante solo)", document_type="10-K",
                                      published_at=_d(_hold.get("fecha_filing"))),
                        known_at=_d(_hold.get("fecha_filing")),
                        note=(f"caja del HOLDING (srt:ParentCompanyMember) al {_hold.get('fecha_balance')}: "
                              f"{_hold.get('tag_caja')} {float(_hold['caja'])/1e6:,.1f}M"
                              + (f" + {_hold.get('tag_inversiones')} {float(_hold['inversiones'])/1e6:,.1f}M"
                                 if _hold.get("inversiones") else "")
                              + (f" · deuda del holding {float(_hold['deuda'])/1e6:,.1f}M" if _hold.get("deuda") else "")
                              + f" · accn={_hold.get('accn')} — ANUAL (el 10-Q no lo tagea): ancla, no la caja de hoy")))
    emit("warrants_outstanding",                        # conteo de warrants vigentes (cuando está tageado)
         _pit(_extract_concept(facts, "ClassOfWarrantOrRightOutstanding", unit="shares"), as_of, anual=False),
         "shares", "instant")
    # acciones excluidas del EPS DILUIDO por antidilutivas (doc 83 F2): en empresas con pérdidas, la dilución
    # potencial de converts/preferidas/warrants SOLO aparece acá (diluido = básico). Detector de inventario.
    emit("antidilutive_shares",
         _pit(_extract_concept(facts, "AntidilutiveSecuritiesExcludedFromComputationOfEarningsPerShareAmount",
                               unit="shares"), as_of, anual=False), "shares", "instant")
    return out


def _es_regulada(sic) -> bool:
    """SIC de aseguradora (63xx) o banco (60xx): la liquidez consolidada incluye float/capital regulado."""
    try:
        v = int(sic)
    except (TypeError, ValueError):
        return False
    return 6000 <= v < 6100 or 6300 <= v < 6400


def _puntos_balance_inline(tk: str, as_of: date, bal: dict, previos: list[DataPoint]) -> list[DataPoint]:
    """Puntos desde el balance inline XBRL del último periódico (auditoría tanda 2, IA1 P0.2 / IA2 #1 y 5a).
    (1) DEUDA: si companyfacts no trae deuda LP de ese balance (no la tiene o es de un balance anterior) — caso LMND,
    deuda con General Catalyst tageada con DebtInstrumentAxis, que companyfacts descarta — reemplaza long_term_debt
    (y debt_current si también falta). ORIGINAL: es un hecho del filing.
    (2) AVISOS (DERIVED → fuera del hash del dossier): pasivos en tags PROPIOS (adquisiciones/earn-outs/préstamos,
    HIMS $733,8M), compromisos (capex de IREN $18,9B) y el SIC (aseguradoras: liquidez regulada). La clasificación
    por nombre es heurística → se MUESTRAN, no se suman a la deuda: el Analista decide si son deuda económica."""
    out: list[DataPoint] = []
    pe, f_fil = _d(bal.get("fecha_balance")), _d(bal.get("fecha_filing"))
    if pe is None:
        return out
    src = Source(name=f"SEC XBRL (inline del {bal.get('form')}, balance)", document_type=bal.get("form"),
                 published_at=f_fil)
    deuda = bal.get("deuda") or {}

    def _viejo(metric: str) -> tuple[bool, DataPoint | None]:
        prev = next((p for p in previos if p.metric == metric), None)
        return (prev is None or prev.period_end is None or prev.period_end < pe), prev

    def _reemplazar(metric: str, tags: tuple[str, ...]) -> bool:
        # 1º un TOTAL sin dimensión (en orden de prioridad); si solo hay facts dimensionales, la suma MÁS GRANDE —
        # una suma por instrumento puede ser PARCIAL (APLD: LongTermDebt solo tagea los convertibles $277M y las
        # notas $6.264M están en LongTermDebtNoncurrent; MU: unos bonos $2.792M vs total sin dimensión $4.388M).
        cands = [t for t in tags if t in deuda and deuda[t].get("valor")]
        tag = next((t for t in cands if not deuda[t].get("miembros")), None)
        if tag is None and cands:
            tag = max(cands, key=lambda t: deuda[t]["valor"])
        if tag is None:
            return False
        viejo, prev = _viejo(metric)
        if not viejo:
            return False
        nuevo = float(deuda[tag]["valor"])
        if prev is not None and prev.value is not None:
            if abs(prev.value - nuevo) <= max(1e6, 0.005 * abs(prev.value)):
                return False                 # mismo valor → se queda el de companyfacts (no cambia el hash por nada)
            if deuda[tag].get("miembros") and nuevo < prev.value:
                return False                 # una suma dimensional es un PISO: nunca BAJA una deuda total previa (HROW)
        if prev is not None:
            previos.remove(prev)
        mie = deuda[tag].get("miembros")
        out.append(DataPoint(entity=tk, metric=metric, value=float(deuda[tag]["valor"]), unit="USD", currency="USD",
                             period_end=pe, period_type="instant", kind=DataKind.ORIGINAL,
                             verification=Verification.CONFIRMED_FILING, source=src, known_at=f_fil, xbrl_tag=tag,
                             note=(f"accn={bal.get('accn')} tag={tag} · inline XBRL (companyfacts no lo trae"
                                   + (f"; DIMENSIONAL, puede ser PARCIAL: {', '.join(mie)}" if mie else "") + ")")))
        return True

    conv = next((p for p in previos if p.metric == "convertible_debt" and p.value), None)
    if conv is None or conv.period_end is None or conv.period_end < pe:
        if _reemplazar("long_term_debt", _INLINE_DEUDA_LP):
            if conv is not None:
                previos.remove(conv)
            _reemplazar("debt_current", _INLINE_DEUDA_CORRIENTE)

    def _aviso(metric: str, items: list[dict], que: str) -> None:
        tot = sum(float(i["valor"]) for i in items)
        if not items or not tot:
            return
        det = " + ".join(f"{i['nombre']} {float(i['valor'])/1e6:,.1f}M" for i in items)
        out.append(DataPoint(entity=tk, metric=metric, value=round(tot, 0), unit="USD", currency="USD",
                             period_end=pe, period_type="instant", kind=DataKind.DERIVED, estado="COMPUTED",
                             verification=Verification.CONFIRMED_FILING, source=src, known_at=f_fil,
                             note=f"{que} (tags propios, inline XBRL accn={bal.get('accn')}): {det}"))
    _aviso("pasivos_tags_propios", bal.get("pasivos_ext") or [],
           "pasivos FUERA de la deuda del pack (adquisiciones/earn-outs/préstamos)")
    _aviso("compromisos_tags_propios", bal.get("compromisos") or [], "compromisos fuera de balance")
    try:
        sic = int(bal.get("sic")) if bal.get("sic") else None
    except (TypeError, ValueError):
        sic = None
    if sic:
        out.append(DataPoint(entity=tk, metric="sic", value=float(sic), unit="code", currency=None,
                             kind=DataKind.DERIVED, estado="COMPUTED", source=Source(name="SEC submissions",
                             document_type="metadata"), known_at=f_fil, note=f"SIC {sic}"))
    return out


# --------------------------------------------------------------------------- fuente derivada (calculadoras)

def fuente_calculadoras(ticker: str, as_of: date, puntos: list[DataPoint]) -> list[DataPoint]:
    """Calculadoras P1-A como DERIVED sobre los DataPoints del pack (NO re-pega a edgar; doc 59). Emite
    SIEMPRE un DataPoint explícito (COMPUTED / MISSING / NOT_APPLICABLE) para que el Analista no invente."""
    tk = ticker.upper()
    idx = {p.metric: p for p in puntos}
    cash, burn = idx.get("cash"), idx.get("cash_used_ops")
    combined, sti, lti = idx.get("cash_and_sti"), idx.get("short_term_investments"), idx.get("long_term_investments")
    capex = idx.get("capex")
    sh, sh1y = idx.get("shares_outstanding"), idx.get("shares_outstanding_1y")
    out: list[DataPoint] = []

    # liquidez = recursos líquidos reales = (combinado caja+ST | caja + ST) + valores negociables noncurrent
    # (ladder de tesorería). Arregla el bug del smoke: MP salía $429M (solo caja) vs $1.452,6M reales. doc 72.
    _cands = [combined] if (combined and combined.value is not None) else \
             [p for p in (cash, sti) if p and p.value is not None]
    if lti and lti.value is not None:
        _cands.append(lti)
    # P0.4 (IA1/IA2): un componente de BALANCE de un período VIEJO (p.ej. ST investments de 2018) NO se suma a la
    # caja de hoy — inflaba la liquidez/EV (MKSI +$219,8M del 2018; ICHR +$98,7M del 2021). Solo entran los
    # componentes cuyo `period_end` está cerca (±120d) del balance MÁS RECIENTE entre ellos; el rancio queda AFUERA.
    _ref_pe = max((p.period_end for p in _cands if getattr(p, "period_end", None)), default=None)

    def _mismo_balance(p) -> bool:
        pe = getattr(p, "period_end", None)
        return _ref_pe is None or pe is None or abs((_ref_pe - pe).days) <= 120
    liq_comp = [p for p in _cands if _mismo_balance(p)]
    rancios = [p.metric for p in _cands if not _mismo_balance(p)]
    liq_val = sum(p.value for p in liq_comp) if liq_comp else None
    if liq_val is not None:
        nota = "caja + valores negociables (ST + ladder de tesorería)"
        if rancios:
            nota += f" — EXCLUIDOS por rancios (balance viejo): {', '.join(rancios)}"
        out.append(DataPoint.derivado(tk, "liquidez", round(liq_val, 0), unit="USD", formula_id="liquidez:v2",
                                      insumos=liq_comp, note=nota))

    # quema REAL de caja = flujo operativo − capex (capex positivo = salida). En capital-intensivas el capex
    # DOMINA la quema; medir solo con opex sobreestima la pista (bug del smoke MP/OKLO, doc 72). El runway usa
    # la liquidez completa como numerador y la quema FCF (op−capex) como divisor; lineage = componentes crudos.
    burn_total = None
    # auditoría tanda 3 (P2): capex AUSENTE o de OTRO período ≠ capex cero. Antes FCF = flujo operativo − 0 (TGB, EME:
    # FCF = OCF de $1.302M con capex real de $113M). Para el FCF el capex sirve solo si es del mismo ejercicio que el
    # flujo. Para la PISTA (supervivencia) se usa lo más conservador disponible: un capex de otro ejercicio entra como
    # ESTIMACIÓN (marcada), y sin capex no se afirma "no quema caja" (revisión de código 22-12).
    _pe_b, _pe_c = getattr(burn, "period_end", None), getattr(capex, "period_end", None)
    capex_ok = bool(capex and capex.value is not None
                    and (_pe_b is None or _pe_c is None or abs((_pe_b - _pe_c).days) <= 120))
    capex_rancio = capex if (capex is not None and capex.value is not None and not capex_ok) else None
    if burn and burn.value is not None:
        if capex_ok:
            fcf_v = burn.value - capex.value
            # FCF explícito al pack (reading-depth, IA1/IA2): el Analista declaraba "FCF desconocido" pese a tener OCF
            # y capex en el filing citado → acá está, derivado. Positivo = genera; negativo = quema.
            out.append(DataPoint.derivado(tk, "fcf", round(fcf_v, 0), unit="USD", formula_id="fcf:v1",
                                          insumos=[burn, capex],
                                          note="FCF = flujo operativo − capex (está acá: no lo declares desconocido)"))
        else:
            out.append(DataPoint.derivado(tk, "fcf", None, unit="USD", formula_id="fcf:v1", insumos=[burn],
                                          estado="MISSING",
                                          note=(f"capex NO disponible para el ejercicio del flujo operativo → FCF NO "
                                                f"calculable acá (NO es igual al flujo operativo {burn.value:,.0f}); "
                                                f"sacá el capex del filing")))
    cap_rw = capex if capex_ok else capex_rancio            # para la pista: el rancio como estimación conservadora
    if burn and burn.value is not None:
        burn_total = burn.value - (cap_rw.value if cap_rw is not None else 0.0)
    run_ins = liq_comp + [p for p in (burn, cap_rw) if p and p.value is not None]

    if liq_val is None or burn_total is None:
        falta = "liquidez" if liq_val is None else "cash_used_ops"
        out.append(DataPoint.derivado(tk, "cash_runway_months", None, unit="meses", formula_id="runway:v2",
                                      insumos=run_ins, estado="MISSING", note=f"falta insumo: {falta}"))
    elif burn_total >= 0 and cap_rw is None:
        out.append(DataPoint.derivado(tk, "cash_runway_months", None, unit="meses", formula_id="runway:v2",
                                      insumos=run_ins, estado="MISSING",
                                      note=(f"flujo operativo {burn.value:,.0f} positivo pero capex DESCONOCIDO: no se "
                                            f"puede afirmar que no quema caja")))
    elif burn_total >= 0:
        out.append(DataPoint.derivado(tk, "cash_runway_months", None, unit="meses", formula_id="runway:v2",
                                      insumos=run_ins, estado="NOT_APPLICABLE",
                                      note="flujo libre (operativo − capex) no-negativo: no quema caja"
                                           + (f" (capex de otro ejercicio, {cap_rw.period_end}, como estimación)"
                                              if cap_rw is capex_rancio and cap_rw is not None else "")))
    else:
        meses = round(liq_val / (abs(burn_total) / 12.0), 1)
        cap = cap_rw.value if cap_rw is not None else 0.0
        if cap_rw is None:
            aviso = "  ⚠ capex no disponible: solo opex (la pista real es MENOR)"
        elif cap_rw is capex_rancio:
            aviso = f"  ⚠ capex de otro ejercicio ({cap_rw.period_end}) usado como estimación"
        else:
            aviso = ""
        out.append(DataPoint.derivado(tk, "cash_runway_months", meses, unit="meses", formula_id="runway:v2",
                                      insumos=run_ins,
                                      note=(f"liquidez {liq_val:,.0f} / quema FCF {abs(burn_total):,.0f}/año "
                                            f"(operativo {burn.value:,.0f} − capex {cap:,.0f}){aviso}")))

    # dilucion_12m_pct = (acciones hoy / acciones -1y − 1). Dilución REALIZADA TTM (cover-page SEC), con la
    # ventana EXPLÍCITA. NO incluye el overhang de convertibles/warrants (ver dilucion_overhang). doc 72 B1.
    if sh and sh.value and sh1y and sh1y.value:
        dil = round((sh.value / sh1y.value - 1.0) * 100, 2)
        out.append(DataPoint.derivado(tk, "dilucion_12m_pct", dil, unit="pct", formula_id="dilucion_12m:v1",
                                      insumos=[sh, sh1y],
                                      note=(f"ventana {sh1y.period_end}→{sh.period_end}; dilución REALIZADA, "
                                            f"NO incluye conversión de preferidas/warrants")))
    else:
        out.append(DataPoint.derivado(tk, "dilucion_12m_pct", None, unit="pct", formula_id="dilucion_12m:v1",
                                      insumos=[p for p in (sh, sh1y) if p], estado="MISSING",
                                      note="falta serie de acciones (actual o −1y)"))

    # overhang dilutivo que companyfacts NO cuantifica a nivel de acciones (preferidas convertibles, warrants):
    # su conversión vive en las NOTAS (Fase 2). Señal binaria para que un dilucion_12m_pct bajo NO se lea como
    # "dilución baja" — el bug del smoke: MP (DoD preferred+warrants ITM, ~9%) salía con 0,49%. doc 72 B1.
    conv, warr, warr_out = idx.get("convertible_pref_proceeds"), idx.get("warrant_proceeds"), idx.get("warrants_outstanding")
    evid = [p for p in (conv, warr, warr_out) if p and p.value]
    if evid:
        detalle = ", ".join(f"{p.metric}={p.value:,.0f}" for p in evid)
        out.append(DataPoint.derivado(tk, "dilucion_overhang", 1.0, unit="flag", formula_id="overhang:v1",
                                      insumos=evid,
                                      note=(f"instrumentos convertibles/warrants presentes ({detalle}); su "
                                            f"CONVERSIÓN a acciones NO está en XBRL → dilucion_12m_pct (realizada) "
                                            f"NO lo incluye. El Analista debe leer las notas del filing")))

    # runway bajo ESTRÉS (doc 70 D4): la quema puede ser peor que la histórica → escenario de supervivencia.
    # Sobre la liquidez completa y la quema FCF (op−capex), igual que el runway base (doc 72).
    if liq_val is not None and burn_total is not None and burn_total < 0:
        from backend.agentes.futuro import meses_runway
        r = meses_runway(liq_val, burn_total, estres=1.3)
        if r.valor is not None:
            out.append(DataPoint.derivado(tk, "cash_runway_months_stress", r.valor, unit="meses",
                                          formula_id="runway_stress:v2", insumos=run_ins,
                                          note="estrés 1.3x la quema FCF (operativo − capex)"))
    return out


def fuente_valuacion(ticker: str, as_of: date, puntos: list[DataPoint]) -> list[DataPoint]:
    """Lente de valuación (r7 §1, doc 78): la valuación PRIORIZA, no solo frena. EV + múltiplos + FCF yield +
    crecimiento + cobertura de backlog contratado, como DERIVED sobre los puntos del pack (no re-pega). TODO
    depende de precio/market_cap → DERIVED, queda FUERA del hash de reutilización (hash_pack ya lo excluye).
    Cada métrica emite COMPUTED / MISSING / NOT_APPLICABLE para que el Analista no invente. Los PERCENTILES
    por cuello NO van acá (necesitan la sección transversal del universo → embudo, r7 §3)."""
    tk = ticker.upper()
    idx = {p.metric: p for p in puntos}
    out: list[DataPoint] = []

    def val(m):
        p = idx.get(m)
        return p.value if (p and p.value is not None) else None

    def emit(metric, value, unit, fid, insumos, *, estado="COMPUTED", note=None):
        out.append(DataPoint.derivado(tk, metric, value, unit=unit, formula_id=fid,
                                      insumos=[p for p in insumos if p], estado=estado, note=note))

    mc, liq, debt = idx.get("market_cap"), idx.get("liquidez"), idx.get("long_term_debt")
    debt_cur = idx.get("debt_current")
    # auditoría tanda 3 (P1): "un tag rancio no manda" — pero tampoco se borra deuda en silencio. Un componente de deuda
    # cuyo último balance es >180 días más viejo que el balance de HOY (el de la caja) dejó de reportarse en ese tag.
    # - Si hay un reemplazo FRESCO para el mismo rol (convertible que es toda la deuda LP) → se usa el fresco. Caso S:
    #   LongTermDebtNoncurrent $0 de 2022 tapaba $1.408M de convertible del 10-Q de oct-26 → deuda $0.
    # - Si no hay reemplazo → se MANTIENE (sacarlo bajaría la deuda: la dirección peligrosa, p.ej. EXE $875M de deuda
    #   corriente del 1T) y se MARCA en la nota para que el Analista lo verifique contra el filing.
    _ref_bal = max((x.period_end for x in (idx.get("cash"), idx.get("cash_and_sti"), idx.get("convertible_debt"),
                                           debt, debt_cur) if x is not None and getattr(x, "period_end", None)),
                   default=None)

    def _rancio(x) -> bool:
        pe = getattr(x, "period_end", None)
        return x is not None and _ref_bal is not None and pe is not None and (_ref_bal - pe).days > 180

    def _desc(x, nombre) -> str:
        return f"{getattr(x, 'xbrl_tag', None) or nombre} {x.value or 0:,.0f} al {x.period_end}"
    reemplazados, marcados = [], []
    _tag_reemplazado = None
    _conv = idx.get("convertible_debt")
    _conv_fresco = _conv is not None and not _rancio(_conv)
    if debt is None and _conv_fresco:                     # HIMS: los convertibles son TODA la deuda LP
        debt = _conv
    elif _rancio(debt) and _conv_fresco:                  # S: el LP rancio lo reemplaza el convertible fresco
        reemplazados.append(_desc(debt, "long_term_debt"))
        _tag_reemplazado = getattr(debt, "xbrl_tag", None)
        debt = _conv
    elif _rancio(debt):
        marcados.append(_desc(debt, "long_term_debt"))
    if _rancio(debt_cur):
        marcados.append(_desc(debt_cur, "debt_current"))
    _nota_rancia = ((f" — REEMPLAZADO por rancio (balance de hoy {_ref_bal}): {'; '.join(reemplazados)} → se usó el "
                     f"convertible fresco" if reemplazados else "")
                    + (f" — ⚠ componente RANCIO (balance viejo vs el de hoy {_ref_bal}), se mantiene sin reemplazo: "
                       f"{'; '.join(marcados)} — verificá contra el último filing" if marcados else ""))
    mc_v, liq_v = val("market_cap"), val("liquidez")
    debt_lp_v, debt_cur_v = ((debt.value if debt is not None and debt.value is not None else 0.0),
                             (debt_cur.value if debt_cur is not None and debt_cur.value is not None else 0.0))

    # EV = market cap + deuda TOTAL − liquidez. OJO con el DOBLE CONTEO (IA2, doc 101): el tag `LongTermDebt` YA
    # incluye la porción corriente, así que sumarle `debt_current` la cuenta dos veces (regresión de mi fix B del
    # doc 100 §8: MKSI daba 3,85B total + 1,4B corriente = doble). La corriente se suma SOLO si la deuda LP vino
    # del tag NONCURRENT (que inequívocamente la excluye); si vino de un tag total, ya está adentro.
    lp_noncurrent = debt is None or getattr(debt, "xbrl_tag", None) in _DEUDA_LP_NONCURRENT
    # revisión 22-12: si el convertible reemplazó a un LP NO-corriente rancio, la deuda corriente fresca se sigue sumando
    # (antes se sumaba con el LP rancio; el tag del convertible no decide si la corriente ya está adentro).
    if _tag_reemplazado in _DEUDA_LP_NONCURRENT:
        lp_noncurrent = True
    debt_v = debt_lp_v + (debt_cur_v if lp_noncurrent else 0.0)   # deuda TOTAL
    # re-audit IA1 §2 (P0): UNA sola deuda total/neta determinista → el EV, la ficha y las calculadoras consumen
    # ESTO (no recalculan con solo long_term_debt). Antes backfill_fichas hacía deuda_neta = long_term_debt −
    # liquidez, omitiendo la corriente → ficha ≠ EV (material en nombres con deuda corriente grande, ej. MKSI $1,4B).
    emit("deuda_total", round(debt_v, 0), "USD", "deuda_total:v1", [debt, debt_cur],
         note=((f"LP {debt_lp_v:,.0f} + corriente {(debt_cur_v if lp_noncurrent else 0.0):,.0f}" if debt is not None
                else "solo corriente (sin deuda LP en XBRL)") + _nota_rancia))
    if liq_v is not None:
        emit("deuda_neta", round(debt_v - liq_v, 0), "USD", "deuda_neta:v1", [debt, debt_cur, liq],
             note=f"deuda total {debt_v:,.0f} − liquidez {liq_v:,.0f} (misma deuda que el EV)")
    ev = None
    if mc_v is not None and liq_v is not None:
        ev = mc_v + debt_v - liq_v
        if debt is None:
            det = f"deuda {debt_v:,.0f} (solo corriente; ⚠ sin deuda LP en XBRL)"
        elif lp_noncurrent:
            falta = "" if (debt_cur and debt_cur.value is not None) else " ⚠ sin deuda corriente"
            det = f"deuda {debt_v:,.0f} (LP no-corriente {debt_lp_v:,.0f} + corriente {debt_cur_v:,.0f}{falta})"
        else:
            det = f"deuda {debt_v:,.0f} (tag total, ya incluye la corriente)"
        emit("enterprise_value", round(ev, 0), "USD", "ev:v2", [mc, debt, debt_cur, liq],
             note=f"market_cap {mc_v:,.0f} + {det} − liquidez {liq_v:,.0f}")
    else:
        emit("enterprise_value", None, "USD", "ev:v2", [mc, debt, debt_cur, liq], estado="MISSING",
             note=f"falta insumo: {'market_cap' if mc_v is None else 'liquidez'}")

    rev, rev_v = idx.get("revenue"), val("revenue")
    gross, gross_v = idx.get("gross_profit"), val("gross_profit")

    # EV/revenue y EV/gross: NOT_APPLICABLE si no hay denominador positivo (pre-revenue → mandan backlog
    # contratado y caja, no el múltiplo de ventas). MISSING si falta el EV.
    def multiplo(metric, denom_p, denom_v, label, fid):
        if ev is None:
            emit(metric, None, "x", fid, [mc, debt, liq, denom_p], estado="MISSING", note="falta EV")
        elif denom_v is None:
            emit(metric, None, "x", fid, [denom_p], estado="MISSING", note=f"falta {label}")
        elif denom_v <= 0:
            emit(metric, None, "x", fid, [denom_p], estado="NOT_APPLICABLE",
                 note=f"{label} ≤ 0 (pre-revenue / sin margen): el múltiplo de ventas no aplica")
        else:
            emit(metric, round(ev / denom_v, 2), "x", fid, [mc, debt, liq, denom_p],
                 note=f"EV {ev:,.0f} / {label} {denom_v:,.0f}")
    multiplo("ev_revenue", rev, rev_v, "revenue FY", "ev_revenue:v1")
    multiplo("ev_gross_profit", gross, gross_v, "gross profit FY", "ev_gross:v1")

    # FCF yield = FCF / market cap, FCF = flujo operativo − capex (mismo FCF que usa el runway). NOT_APPLICABLE
    # si FCF ≤ 0 (quema): no hay yield; ahí manda el runway, no la valuación por caja.
    op, op_v = idx.get("cash_used_ops"), val("cash_used_ops")
    capex, capex_v = idx.get("capex"), (val("capex") or 0.0)
    if op_v is None or mc_v is None or mc_v <= 0:
        emit("fcf_yield", None, "pct", "fcf_yield:v1", [op, capex, mc], estado="MISSING",
             note="falta flujo operativo o market cap")
    else:
        fcf = op_v - capex_v
        if fcf <= 0:
            emit("fcf_yield", None, "pct", "fcf_yield:v1", [op, capex, mc], estado="NOT_APPLICABLE",
                 note=f"FCF {fcf:,.0f} ≤ 0 (quema caja): sin yield positivo")
        else:
            emit("fcf_yield", round(fcf / mc_v * 100, 2), "pct", "fcf_yield:v1", [op, capex, mc],
                 note=f"FCF {fcf:,.0f} (op {op_v:,.0f} − capex {capex_v:,.0f}) / market cap {mc_v:,.0f}")

    # crecimiento de revenue YoY (FY vs FY previo). Proxy determinista; el 4Q-vs-4Q necesita serie (diferido).
    rev_prev, rev_prev_v = idx.get("revenue_fy_prev"), val("revenue_fy_prev")
    if rev_v is not None and rev_prev_v and rev_prev_v > 0:
        emit("revenue_growth_yoy", round((rev_v / rev_prev_v - 1) * 100, 1), "pct", "rev_growth_yoy:v1",
             [rev, rev_prev], note=f"revenue FY {rev_v:,.0f} vs FY previo {rev_prev_v:,.0f}")
    else:
        emit("revenue_growth_yoy", None, "pct", "rev_growth_yoy:v1", [rev, rev_prev], estado="MISSING",
             note="falta revenue de dos años fiscales")

    # backlog contratado (RPO): EV/RPO, cobertura (RPO/revenue) y valor contratado ajustado por margen bruto
    # (insumo del margen de seguridad, §4). RPO ausente = MISSING explícito (el modo de falla a medir, Gate A).
    rpo, rpo_v = idx.get("rpo"), val("rpo")
    if ev is not None and rpo_v and rpo_v > 0:
        emit("ev_rpo", round(ev / rpo_v, 2), "x", "ev_rpo:v1", [mc, debt, liq, rpo],
             note=f"EV {ev:,.0f} / RPO {rpo_v:,.0f}")
    elif rpo_v is None:
        emit("ev_rpo", None, "x", "ev_rpo:v1", [rpo], estado="MISSING", note="sin RPO en XBRL (backlog no tageado)")
    if rpo_v and rev_v and rev_v > 0:
        emit("backlog_coverage", round(rpo_v / rev_v, 2), "x", "backlog_cov:v1", [rpo, rev],
             note=f"RPO {rpo_v:,.0f} / revenue FY {rev_v:,.0f} = años de revenue contratados")
    if rpo_v and rev_v and rev_v > 0 and gross_v is not None:
        margen = gross_v / rev_v
        emit("valor_contratado_ajustado", round(rpo_v * margen, 0), "USD", "valor_contratado:v1",
             [rpo, gross, rev], note=f"RPO {rpo_v:,.0f} × margen bruto {margen:.0%}")
    elif rpo_v and (not rev_v or rev_v <= 0):
        # PRE-REVENUE con contrato firme (RPO) pero SIN ventas para derivar margen → margen SUPUESTO declarado.
        # Auditoría 2026-11-27: sin esto un pre-revenue con backlog quedaba sin valor_contratado → score None →
        # invisible al PM (justo la cola power-law: SMR/espacio/biotech). El margen asumido queda explícito en la nota.
        emit("valor_contratado_ajustado", round(rpo_v * _MARGEN_PRE_REVENUE, 0), "USD", "valor_contratado:v1",
             [rpo], note=f"RPO {rpo_v:,.0f} × margen SUPUESTO {_MARGEN_PRE_REVENUE:.0%} (pre-revenue, sin ventas)")
    elif rpo_v:
        emit("valor_contratado_ajustado", None, "USD", "valor_contratado:v1", [rpo, gross, rev],
             estado="MISSING", note="RPO presente pero sin margen bruto (gross/revenue) para ajustar")

    return out


# 8-K que CAMBIAN el balance (deuda/acciones) y NO están en companyfacts hasta el próximo 10-Q:
# 2.01 = adquisición/disposición completada · 2.03 = obligación financiera directa (deuda nueva) ·
# 3.02 = venta de equity no registrada (dilución) → DUROS: el balance cambió de verdad → bloquea.
# 1.01 = acuerdo material (amplio) → puede o no tocar el balance → advisory (scan 2026-11-17: 11/14 eran duros,
# 3 eran 1.01-solo y posiblemente ruido). El conjunto detecta el agujero que mordió en IESC/DBM.
_ITEMS_8K_BALANCE_DURO = {"2.01", "2.03", "3.02"}
_ITEMS_8K_BALANCE = _ITEMS_8K_BALANCE_DURO | {"1.01"}


def fuente_consistencia(ticker: str, as_of: date, puntos: list[DataPoint],
                        filings_fn=None) -> list[DataPoint]:
    """Chequeos de consistencia AUTOMÁTICOS sobre cada pack (r6 #4 'verificar siempre'): sin leer el filing,
    cruza las fuentes que tenemos y marca banderas CONFLICTED que el Analista/Verificador ven. Barato,
    determinista, para TODOS los nombres. NO reemplaza al set dorado (métricas solo-XBRL sin contraparte).
    `filings_fn` (inyectable para test) lista filings recientes para el check de frescura del balance (#5)."""
    tk = ticker.upper()
    src = Source(name="consistencia:v1", document_type="calculadora")
    out: list[DataPoint] = []

    def flag(nombre: str, nota: str, refs: list[str] | None = None) -> None:
        out.append(DataPoint(entity=tk, metric=f"flag_{nombre}", value=1.0, unit="flag",
                             kind=DataKind.DERIVED, estado="CONFLICTED", source=src, known_at=as_of, note=nota,
                             input_refs=list(refs or [])))

    def _es_xbrl(p):
        return "xbrl" in (p.source.name or "").lower()

    # 1) ACCIONES: feed (Yahoo) vs XBRL. Divergencia alta → dilución no capturada o error de extracción.
    shares = [p for p in puntos if p.metric == "shares_outstanding" and p.value]
    feed_sh = next((p.value for p in shares if not _es_xbrl(p)), None)
    xbrl_sh = next((p.value for p in shares if _es_xbrl(p)), None)
    if feed_sh and xbrl_sh:
        div = abs(feed_sh - xbrl_sh) / max(feed_sh, xbrl_sh)
        if div > 0.25:
            flag("shares_divergentes", f"acciones feed={feed_sh:,.0f} vs XBRL={xbrl_sh:,.0f} "
                 f"(dif {div:.0%}) → posible dilución no capturada o error de extracción")

    # 2) ESCALA: un market cap sospechosamente chico ⇒ error de escala (el mismo que mordió en el puente).
    mc = next((p.value for p in puntos if p.metric == "market_cap" and p.value is not None), None)
    if mc is not None and 0 < mc < 1e6:
        flag("market_cap_escala", f"market cap ${mc:,.0f} sospechosamente chico → ¿error de escala/moneda?")

    # 2b) MARKET CAP INTERNO (P0.5, doc 91): market_cap vs precio×acciones del MISMO feed. Divergencia → estructura
    # multi-clase o error de escala → el EV/valuación NO es confiable (caso GLXY: el market cap cuenta TODAS las
    # clases y shares_outstanding es solo clase A → mc/precio=584M vs 189M reportadas). Lo caza sin XBRL. Solo cuando
    # precio y market_cap están en la MISMA moneda (si difieren es conversión FX, no inconsistencia — las extranjeras
    # ya son 2ª clase de datos). IA2: la falta de reconciliación del equity debe BLOQUEAR la valuación.
    p_precio = next((p for p in puntos if p.metric == "precio" and p.value), None)
    p_mc = next((p for p in puntos if p.metric == "market_cap" and p.value is not None), None)
    if (p_precio and p_mc and feed_sh and feed_sh > 0 and p_precio.value > 0
            and getattr(p_precio, "currency", None) == getattr(p_mc, "currency", None)):
        implied = p_mc.value / p_precio.value
        div_mc = abs(implied - feed_sh) / max(implied, feed_sh)
        if div_mc > 0.25:
            flag("market_cap_no_reconcilia", f"market cap ${p_mc.value:,.0f} implica ~{implied:,.0f} acciones a "
                 f"${p_precio.value:,.2f}, pero el feed reporta {feed_sh:,.0f} (dif {div_mc:.0%}) → multi-clase o "
                 f"error de escala; EV/valuación NO confiable (reconciliar antes de valuar/comprar)")

    # 3) FRESCURA: el último filing XBRL es viejo → los fundamentales pueden estar vencidos.
    knowns = [p.known_at for p in puntos if p.known_at and _es_xbrl(p)]
    if knowns and (as_of - max(knowns)).days > 400:
        flag("datos_viejos", f"último filing XBRL {max(knowns)} (> 400 días) → fundamentales posiblemente vencidos")

    # 4) REVENUE SOSPECHOSO (r7a, hallazgo del dry-run con GLXY): revenue FY desproporcionado vs market cap.
    # GLXY mostraba $60B de "revenue" (ventas crypto grossed-up / notional, no ventas económicas) con market
    # cap $9B → EV/revenue de ganga falsa que el PM podría leer mal. Umbral 5×: un revenue > 5 veces el market
    # cap es muy raro legítimamente (un distribuidor de bajo margen llega a ~3-4×). NO gatea; bandera CONFLICTED
    # advisory para que el Analista/Verificador lo miren (un falso positivo cuesta 2 segundos de revisión).
    rev = next((p.value for p in puntos if p.metric == "revenue" and p.value is not None), None)
    if rev is not None and mc is not None and mc > 0 and rev > 5 * mc:
        flag("revenue_sospechoso", f"revenue FY ${rev:,.0f} > 5× market cap ${mc:,.0f} ({rev/mc:.0f}×) → "
             f"¿revenue grossed-up/notional, no ventas económicas? (EV/revenue sería una ganga falsa)")

    # 6) INSTRUMENTOS DILUTIVOS A INVENTARIAR (doc 83 F2): acciones antidilutivas excluidas del EPS significativas
    # vs las básicas → hay converts/preferidas/warrants cuyo inventario el dossier DEBE tener (si no, el bear y el
    # conteo de acciones quedan mal, como MP). Advisory: le dice al Analista "inventariá estos instrumentos".
    anti = next((p.value for p in puntos if p.metric == "antidilutive_shares" and p.value), None)
    base_sh = xbrl_sh or feed_sh
    if anti and base_sh and anti > 0.10 * base_sh:
        flag("instrumentos_dilutivos", f"acciones antidilutivas excluidas del EPS = {anti:,.0f} ({anti/base_sh:.0%} "
             f"de las básicas) → hay converts/preferidas/warrants; el dossier DEBE inventariarlos (doc 83 F2)")

    # 5) BALANCE DESACTUALIZADO (2026-11, hallazgo IESC/DBM): el balance (deuda/acciones) sale de XBRL
    # periódico, cuyo último punto es el 10-Q/K. Un 8-K con ítem 2.01/2.03/1.01 POSTERIOR a ese XBRL cambia el
    # balance y NO aparece en companyfacts hasta el próximo 10-Q → la deuda/acciones del pack están vencidas.
    # Caza el agujero que un LLM+web externo vio y nuestro comité no (ningún agente re-mira EDGAR por el balance).
    if knowns:
        ref = max(knowns)                                    # fecha del último XBRL (el balance del pack)
        try:
            if filings_fn is None:
                from backend.services.edgar import get_recent_filings
                filings_fn = lambda t: get_recent_filings(t, tipos=("8-K",), dias=300)  # noqa: E731
            posteriores, duros = [], False
            for f in filings_fn(tk):
                its = set((getattr(f, "items", "") or "").replace(" ", "").split(","))
                fdt = getattr(f, "fecha", None)
                fd = fdt.date() if hasattr(fdt, "date") else fdt
                hit = its & _ITEMS_8K_BALANCE
                if hit and fd and fd > ref:
                    posteriores.append((fd, hit, getattr(f, "accession_number", "")))
                    duros = duros or bool(hit & _ITEMS_8K_BALANCE_DURO)
            if posteriores:
                posteriores.sort(reverse=True)
                det = "; ".join(f"{d} ítems {sorted(i)} ({a})" for d, i, a in posteriores[:3])
                if duros:   # 2.01/2.03/3.02 → el balance cambió (adquisición/deuda/emisión) → CONFLICTED (bloquea)
                    # refs ESTRUCTURADAS "fecha|accession" de TODOS los 8-K duros (no solo los 3 del texto): la ficha
                    # chequea si el deep ya los leyó y reconcilió (2026-12-22, caso MTZ) sin parsear la nota.
                    flag("balance_desactualizado",
                         f"hay 8-K material POSTERIOR al último XBRL ({ref}): {det} → la deuda/acciones del pack "
                         f"pueden estar vencidas (adquisición/deuda/emisión fuera de companyfacts); RECONCILIAR antes de comprar",
                         refs=[f"{str(d)[:10]}|{a}" for d, i, a in posteriores if i & _ITEMS_8K_BALANCE_DURO])
                else:       # solo 1.01 (acuerdo material amplio) → ADVISORY (no bloquea; precisión, scan 2026-11-17)
                    flag("balance_revisar",
                         f"hay 8-K 1.01 (acuerdo material) POSTERIOR al último XBRL ({ref}): {det} → puede o no "
                         f"tocar el balance; el Analista lo mira, no bloquea")
        except Exception as e:  # noqa: BLE001 — sin red igual devuelve el resto de los checks
            log.warning("check de frescura del balance falló para %s: %s", tk, e)

    # 7) LO QUE LA DEUDA/LIQUIDEZ DEL PACK NO VE (auditoría tanda 2, IA1 P0.2 / IA2 #1 y 5a-b). ADVISORY: no bloquea;
    # le dice al Analista qué tiene que resolver con cita en el dossier (determinismo informa, el Analista decide).
    def _pt(m):
        return next((p for p in puntos if p.metric == m and p.value is not None), None)
    _mc_v = mc if mc else None
    pas, comp, sic_p, liq_p = _pt("pasivos_tags_propios"), _pt("compromisos_tags_propios"), _pt("sic"), _pt("liquidez")
    if pas and (_mc_v is None or abs(pas.value) >= 0.02 * _mc_v):
        flag("pasivos_fuera_de_deuda",
             f"pasivos por ${pas.value/1e6:,.0f}M en tags PROPIOS que la deuda del pack NO incluye — {pas.note} → si son "
             f"deuda económica (pagos diferidos de adquisiciones, earn-outs, préstamos), inventarialos en el dossier con "
             f"cita y restalos en el puente (el EV/deuda neta del pack NO los descuenta)")
    if comp and (_mc_v is None or abs(comp.value) >= 0.10 * _mc_v):
        flag("compromisos_fuera_de_balance",
             f"compromisos por ${comp.value/1e6:,.0f}M fuera de balance — {comp.note} → el plan de funding y el FCF de "
             f"los escenarios tienen que cubrirlos (capex comprometido = salida de caja futura, no opcional)")
    _lp_dim = next((p for p in puntos if p.metric in ("long_term_debt", "debt_current")
                    and "PARCIAL" in (p.note or "")), None)
    if _lp_dim is not None:
        flag("deuda_dimensional_parcial",
             f"la deuda del pack ({_lp_dim.metric} ${_lp_dim.value/1e6:,.0f}M) sale de facts DIMENSIONALES del inline "
             f"XBRL — puede ser PARCIAL (solo los instrumentos tageados en ese concepto): {_lp_dim.note} → confirmá la "
             f"deuda total contra el balance del filing")
    if sic_p and _es_regulada(sic_p.value):
        _liq = f"${liq_p.value/1e6:,.0f}M" if liq_p else "la del pack"
        _hold = _pt("liquidez_holding")
        _ancla = (f" ANCLA verificable: {_hold.note}." if _hold else
                  " (el 10-K no tagea los estados del holding solo → no hay ancla determinista).")
        flag("liquidez_regulada",
             f"SIC {sic_p.value:.0f} (aseguradora/banco): la liquidez consolidada ({_liq}) incluye float y capital "
             f"REGULADO de las subsidiarias — NO es caja del accionista → el EV y la deuda neta del pack NO sirven para "
             f"el puente; el dossier debe declarar la caja del holding (no regulada) con cita.{_ancla}")

    return out


FuenteDerivada = Callable[[str, date, list[DataPoint]], list[DataPoint]]

# Fuentes ORIGINAL (traen datos crudos) y DERIVADAS (calculadoras sobre esos datos). Dos fases: las
# derivadas reciben los puntos ya reunidos (consumen DataPoints del pack, no re-pegan a la fuente; doc 59).
def fuente_financials_yahoo(ticker: str, as_of: date, puntos: list[DataPoint]) -> list[DataPoint]:
    """FALLBACK para tickers SIN XBRL (extranjeros sin SEC): financials ANUALES vía Yahoo quoteSummary. Solo
    llena las métricas financieras que NO vinieron del XBRL → NO-OP para US (y sin red). Fuente de MENOR
    confianza: NO point-in-time, NO verificable por filing (el Verificador la clasifica como débil por la Source)."""
    presentes = {p.metric for p in puntos if p.value is not None}
    # backbone IFRS (20-F/40-F, `fuente_xbrl`): los FLUJOS anuales ya vienen del filing → Yahoo aporta solo el BALANCE
    # (más reciente que el cierre anual) y el TTM como dato aparte. Un backbone US-GAAP → no-op (y sin red), como antes.
    ifrs = any(p.source is not None and p.source.name == _SRC_IFRS for p in puntos)
    if not ifrs and {"revenue", "operating_income_loss", "gross_profit", "liquidez", "long_term_debt"} & presentes:
        return []                                    # ya hay backbone XBRL → no tocar (no-op)
    from backend.services.market_data import financials_yahoo
    fy = financials_yahoo(ticker.upper())
    if not fy:
        return []
    tk = ticker.upper()
    src = Source(name="Yahoo quoteSummary", document_type="api")
    nota = (f"ANUAL/TTM — NO point-in-time, SIN verificación XBRL (ticker extranjero sin SEC; "
            f"moneda origen {fy.get('currency')}, convertido a USD)")
    # known_at ESTABLE = cierre del ejercicio fiscal (NO 'hoy'): así el hash del dossier (hash_pack incluye
    # known_at de los ORIGINAL) NO cambia a diario → el dossier extranjero se REUSA y no se re-deepea cada semana
    # (bug IA2). Re-deep solo si cambia el dato o el ejercicio. Fallback a as_of si Yahoo no trae la fecha.
    known = as_of
    pe = fy.get("period_end")
    if pe:
        try:
            known = date.fromisoformat(str(pe)[:10])
        except Exception:  # noqa: BLE001
            known = as_of
    out: list[DataPoint] = []
    local = fy.get("local") or {}
    extranjera_fx = (fy.get("currency") or "USD") != "USD"

    def add(metric, value, unit="USD", *, clave=None, period_type=None, nota_p=None):
        if value is not None and metric not in presentes:
            vl = local.get(clave or metric) if (extranjera_fx and unit == "USD") else None
            out.append(DataPoint(entity=tk, metric=metric, value=float(value), unit=unit, currency="USD",
                                 valor_local=(float(vl) if vl is not None else None), period_type=period_type,
                                 kind=DataKind.ORIGINAL, source=src, known_at=known, note=nota_p or nota))
    if ifrs:
        # totalRevenue de Yahoo es TTM (no el anual): con el anual del filing en `revenue`, va APARTE y etiquetado.
        add("revenue_ttm", fy.get("revenue"), clave="revenue", period_type="TTM",
            nota_p=(f"TTM de Yahoo (NO point-in-time, NO verificable por filing; moneda origen {fy.get('currency')}). "
                    f"El anual del 20-F/40-F está en `revenue`; los trimestres viven en los 6-K (sin XBRL)."))
    else:
        add("revenue", fy.get("revenue"))
        # Yahoo devuelve 0 cuando no tiene el año previo (SHMD): un revenue previo de 0 en una operativa no es un hecho
        if (fy.get("revenue_fy_prev") or 0) > 0:
            add("revenue_fy_prev", fy.get("revenue_fy_prev"))
        add("operating_income_loss", fy.get("operating_income_loss"))
        add("gross_profit", fy.get("gross_profit"))
    add("liquidez", fy.get("cash"), clave="cash")
    add("long_term_debt", fy.get("total_debt"), clave="total_debt")
    if fy.get("shares") and "shares_outstanding" not in presentes:
        add("shares_outstanding", fy.get("shares"), "shares")
    return out


FUENTES_DEFAULT: list[Fuente] = [fuente_mercado, fuente_xbrl]
# Orden: calculadoras (liquidez/runway) → valuación (usa liquidez para el EV) → consistencia AL FINAL
# (consume los puntos de todas las demás).
FUENTES_DERIVADAS_DEFAULT: list[FuenteDerivada] = [fuente_financials_yahoo, fuente_calculadoras,
                                                   fuente_valuacion, fuente_consistencia]


def _cargar_overrides() -> dict:
    try:
        return json.loads(_OVERRIDES_PATH.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return {}
    except Exception as e:  # noqa: BLE001 — un archivo de overrides roto no debe tumbar el pack
        log.warning("overrides_datos.json ilegible: %s", e)
        return {}


def aplicar_overrides(ticker: str, as_of: date, puntos: list[DataPoint]) -> list[DataPoint]:
    """Correcciones manuales de datos CON PROCEDENCIA (manual-first, v2). Cuando una fuente automática NO
    puede traer un dato correcto (p.ej. companyfacts no expone la deuda de CRWV post-Q1, tagueada fuera del
    estándar GAAP), el operador/analista lo corrige en `data/overrides_datos.json` citando el filing primario.
    El punto reemplaza al automático ANTES de las calculadoras derivadas (EV, ev_revenue…) para que recalculen
    sobre el dato correcto. Salvaguardas: (1) anti look-ahead (known_at <= as_of); (2) AUTO-RETIRO por
    EQUIVALENCIA — si la fuente automática trae un punto más fresco Y económicamente equivalente (±10%), el
    override se retira solo (cuando el extractor alcanza el dato real, la corrección deja de pisar sin tener que
    borrarla). Si el automático fresco difiere MATERIALMENTE, el override se MANTIENE y se marca CONFLICTED: puede
    ser otra definición de la métrica (deuda total vs no-corriente) y retirarlo subestimaría el EV (doc 100 P0.2)."""
    ovr = _cargar_overrides().get(ticker.upper())
    if not ovr:
        return puntos
    for metric, o in ovr.items():
        ka = _d(o.get("known_at"))
        if ka and ka > as_of:                                   # anti look-ahead: aún no visible
            continue
        existentes = [p for p in puntos if p.metric == metric]
        fresco = max((p for p in existentes if p.known_at), key=lambda p: p.known_at, default=None)
        if fresco and ka and fresco.known_at > ka:
            # RETIRO por EQUIVALENCIA ECONÓMICA, no solo por fecha (doc 100 P0.2): el override se retira cuando el
            # automático más fresco trae un valor EQUIVALENTE (±10%). Si el automático difiere MATERIALMENTE, el
            # override puede estar capturando OTRA definición de la métrica (caso MKSI: el override es deuda TOTAL
            # $3.85B y el XBRL fresco sería deuda NO-CORRIENTE $2.38B) → NO se retira en silencio (subestimaría el
            # EV): se MANTIENE y se marca CONFLICTED para que alguien revise si el override quedó obsoleto o si es
            # otra magnitud.
            ov_val, fv = o.get("value"), fresco.value
            equivalente = (ov_val not in (None, 0) and fv is not None
                           and abs(fv - ov_val) <= 0.10 * abs(ov_val))
            if equivalente:
                log.info("override %s/%s retirado: automático %s (%s) ≈ override %s (equivalente)",
                         ticker, metric, fresco.known_at, fv, ov_val)
                continue
            puntos.append(DataPoint(
                entity=ticker.upper(), metric=f"flag_override_vs_auto_{metric}", value=1.0, unit="flag",
                kind=DataKind.DERIVED, estado="CONFLICTED",
                source=Source(name="consistencia:override", document_type="calculadora"), known_at=as_of,
                note=(f"override manual de {metric}={ov_val:,.0f} MANTENIDO pese a un automático más fresco "
                      f"({fresco.known_at}) de {fv:,.0f} — difieren {abs(fv - ov_val) / abs(ov_val):.0%}; "
                      f"¿otra definición (p.ej. deuda total vs no-corriente) o override obsoleto? revisar.")))
        src = Source(name=o.get("source_name", "override manual"), url=o.get("source_url"),
                     document_type=o.get("document_type", "filing"), published_at=_d(o.get("published_at")))
        dp = DataPoint(entity=ticker.upper(), metric=metric, value=o.get("value"),
                       unit=o.get("unit", "USD"), currency=o.get("currency", "USD"),
                       period_end=_d(o.get("period_end")), period_type=o.get("period_type"),
                       fiscal_label=o.get("fiscal_label"), kind=DataKind.ORIGINAL,
                       verification=Verification(o["verification"]) if o.get("verification") else None,
                       source=src, known_at=ka,
                       note=("OVERRIDE MANUAL — " + (o.get("note") or "")).strip())
        puntos = [p for p in puntos if p.metric != metric] + [dp]
    return puntos


def ensamblar(ticker: str, *, as_of: date | None = None, fuentes: list[Fuente] | None = None,
              fuentes_derivadas: list[FuenteDerivada] | None = None, eventos_fn=None) -> DataPack:
    """Reúne el DataPack en dos fases: ORIGINAL (mercado, XBRL) y luego DERIVADAS (calculadoras sobre los
    puntos ya reunidos). Una fuente que falla NO tumba el pack (se loguea) — best-effort, declara lo que tiene."""
    as_of = as_of or date.today()
    usa_defaults = fuentes is None        # ensamblaje de producción → dispara el barrido de eventos (EDGAR, cacheado)
    fuentes = fuentes if fuentes is not None else FUENTES_DEFAULT
    fuentes_derivadas = fuentes_derivadas if fuentes_derivadas is not None else FUENTES_DERIVADAS_DEFAULT
    puntos: list[DataPoint] = []
    for f in fuentes:
        try:
            puntos.extend(f(ticker, as_of))
        except Exception as e:  # noqa: BLE001 — una fuente rota no debe tumbar el pack
            log.warning("fuente %s falló para %s: %s", getattr(f, "__name__", f), ticker, e)
    puntos = aplicar_overrides(ticker, as_of, puntos)   # correcciones manuales con procedencia, ANTES de derivar
    for fd in fuentes_derivadas:
        try:
            puntos.extend(fd(ticker, as_of, puntos))
        except Exception as e:  # noqa: BLE001
            log.warning("fuente derivada %s falló para %s: %s", getattr(fd, "__name__", fd), ticker, e)
    # Barrido de eventos materiales posteriores al último filing periódico (auditoría IA1+IA2). Solo en el
    # ensamblaje de producción (fuentes default) o si el caller inyecta `eventos_fn` (tests): un test con fuentes
    # stub no debe pegarle a EDGAR por el barrido. Best-effort: nunca tumba el pack.
    eventos: list[dict] = []
    if usa_defaults or eventos_fn is not None:
        try:
            eventos = barrido_eventos_materiales(ticker, ultimo_filing_periodico(puntos), get_filings_fn=eventos_fn)
        except Exception as e:  # noqa: BLE001
            log.warning("barrido de eventos materiales falló para %s: %s", ticker, e)
    return DataPack(ticker=ticker.upper(), as_of=as_of, puntos=puntos, eventos_recientes=eventos)
