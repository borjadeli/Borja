"""SEC EDGAR client — fuente oficial de financials + insider activity + filings.

Endpoints usados:
- https://www.sec.gov/files/company_tickers.json (ticker ↔ CIK)
- https://data.sec.gov/submissions/CIK{10}.json (filings recientes)
- https://data.sec.gov/api/xbrl/companyfacts/CIK{10}.json (XBRL fundamentals)

Requisitos SEC:
- User-Agent identificable con email (doc: edgar.sec.gov/os-information.htm).
- Máx 10 req/s (respetado con cache en disco de 24h para companyfacts).

Diseño: si la API falla, se loguea y se devuelve None/estructura vacía.
Nunca raisea al llamador.
"""
from __future__ import annotations

import json
import re
import time
import xml.etree.ElementTree as ET
from dataclasses import asdict, dataclass, field
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any

from curl_cffi import requests as cffi_requests
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type

from backend.config import get_settings
from backend.utils import get_logger, utcnow

log = get_logger(__name__)

_BASE_TICKERS = "https://www.sec.gov/files/company_tickers.json"
_BASE_SUBMISSIONS = "https://data.sec.gov/submissions/CIK{cik10}.json"
_BASE_COMPANYFACTS = "https://data.sec.gov/api/xbrl/companyfacts/CIK{cik10}.json"

_CACHE_DIR = Path(__file__).resolve().parent.parent.parent / "data" / "cache" / "edgar"
_CACHE_TTL_HOURS = 24
_MIN_REQ_INTERVAL = 0.11  # 10 req/s conservador


# ---------- Data classes (contrato estable para el Analista) ----------

@dataclass
class FinancialsQuarterly:
    ticker: str
    cik: str | None = None
    quarters: list[dict[str, Any]] = field(default_factory=list)  # ordenado viejo → nuevo
    cash: float | None = None
    total_debt: float | None = None
    fcf_ttm: float | None = None
    capex_ttm: float | None = None
    sbc_ttm: float | None = None      # stock-based compensation (add-back no-cash del CFO)
    diluted_shares_qtrs: list[float] = field(default_factory=list)  # weighted-avg diluidas por trimestre
    margen_bruto_ultimo: float | None = None
    margen_bruto_tendencia: list[float] = field(default_factory=list)
    revenue_ttm: float | None = None
    revenue_qtrs: list[float] = field(default_factory=list)
    organic_growth_yoy: float | None = None
    burn_rate_monthly: float | None = None
    shares_outstanding: float | None = None
    shares_as_of: str | None = None   # fecha 'end' del dato de shares (para flag de stale, doc 30)
    rpo: float | None = None          # Remaining Performance Obligations = backlog contratado no reconocido
    rpo_as_of: str | None = None      # fecha 'end' del RPO (vigencia del término operable, doc 28 §1)
    fuente: str = "SEC EDGAR"


@dataclass
class Form4Activity:
    ticker: str
    compras_netas_90d: float = 0.0  # USD comprado a MERCADO (código P) en la ventana
    ventas_ejecutivos_90d: float = 0.0  # USD vendido a MERCADO (código S) en la ventana
    transacciones: list[dict[str, Any]] = field(default_factory=list)
    ventana_dias: int = 90
    compradores: int = 0            # Form 4 DISTINTOS con compra neta (proxy de CLUSTER: varios insiders comprando)
    compras_oportunistas_90d: float = 0.0  # USD comprado DISCRECIONAL (NO bajo plan 10b5-1) — la señal que predice
    compradores_c_suite: int = 0    # de los compradores, cuántos son C-suite (CEO/CFO/Pres/COO) — rol de mayor señal

    @property
    def net_usd(self) -> float:
        """Neto de compra/venta a mercado (código P − S) — el insumo de Pilar 3 (plata propia)."""
        return self.compras_netas_90d - self.ventas_ejecutivos_90d


@dataclass
class RecentFiling:
    tipo: str  # 10-Q, 10-K, 8-K, 4, etc.
    fecha: datetime
    accession_number: str
    primary_doc: str
    url: str
    items: str = ""   # ítems del 8-K separados por coma (p.ej. "1.01,2.02,9.01"); "" si no aplica


# ---------- Session y cache ----------

_session = None
_last_req = 0.0


def _get_session():
    global _session
    if _session is None:
        _session = cffi_requests.Session(impersonate="chrome")
    return _session


def _rate_limit():
    global _last_req
    now = time.time()
    elapsed = now - _last_req
    if elapsed < _MIN_REQ_INTERVAL:
        time.sleep(_MIN_REQ_INTERVAL - elapsed)
    _last_req = time.time()


def _cache_path(key: str) -> Path:
    _CACHE_DIR.mkdir(parents=True, exist_ok=True)
    safe = key.replace("/", "_").replace(":", "_")
    return _CACHE_DIR / f"{safe}.json"


def _cache_read(key: str) -> dict | None:
    path = _cache_path(key)
    if not path.exists():
        return None
    age_hours = (time.time() - path.stat().st_mtime) / 3600
    if age_hours > _CACHE_TTL_HOURS:
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return None


def _cache_write(key: str, data: dict) -> None:
    try:
        _cache_path(key).write_text(json.dumps(data), encoding="utf-8")
    except Exception as e:
        log.warning("cache_write(%s) fallo: %s", key, e)


@retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(multiplier=1, min=1, max=8),
    retry=retry_if_exception_type((Exception,)),
    reraise=False,
)
def _fetch(url: str) -> dict | None:
    _rate_limit()
    settings = get_settings()
    headers = {
        "User-Agent": settings.edgar_user_agent,
        "Accept-Encoding": "gzip, deflate",
        "Accept": "application/json",
        "Host": url.split("/")[2],
    }
    r = _get_session().get(url, headers=headers, timeout=20)
    if r.status_code == 429:
        raise RuntimeError("EDGAR 429 Too Many Requests")
    r.raise_for_status()
    return r.json()


@retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(multiplier=1, min=1, max=8),
    retry=retry_if_exception_type((Exception,)),
    reraise=False,
)
def _fetch_text(url: str, max_chars: int = 5_000_000) -> str | None:
    """Como _fetch pero devuelve el cuerpo crudo (HTML/texto) de un documento.

    Para los documentos de filing (10-K), que no son JSON. Trunca a ~5 MB para
    no cargar a memoria un documento patológico en el thread único. Los lectores de inline XBRL (portada, balance,
    holding) piden `_MAX_INLINE`: un 10-K grande pasa los 5 MB y el corte caía antes del balance/Schedule II.
    """
    _rate_limit()
    settings = get_settings()
    headers = {
        "User-Agent": settings.edgar_user_agent,
        "Accept-Encoding": "gzip, deflate",
        "Accept": "text/html,application/xhtml+xml,text/plain",
        "Host": url.split("/")[2],
    }
    r = _get_session().get(url, headers=headers, timeout=30)
    if r.status_code == 429:
        raise RuntimeError("EDGAR 429 Too Many Requests")
    r.raise_for_status()
    return (r.text or "")[:max_chars]


def texto_documento_sec(url: str, max_chars: int = 3_000_000) -> str | None:
    """Texto PLANO de un documento archivado en sec.gov (exhibit/filing), cacheado por URL. Solo sec.gov: el
    Verificador lo usa para contrastar LITERAL un número central contra el documento que la empresa presentó ante la
    SEC (2026-12-22, caso POET: MD&A trimestral en un 6-K, sin XBRL). None si no es sec.gov o si EDGAR falla."""
    import hashlib
    if not url or "sec.gov/" not in url.lower():
        return None
    key = f"doc_sec_v1_{hashlib.md5(url.encode('utf-8')).hexdigest()}"
    cached = _cache_read(key)
    if cached is not None:
        return cached.get("texto") or None
    try:
        html = _fetch_text(url, max_chars=max_chars) or ""
    except Exception as e:  # noqa: BLE001 — sin el documento el contraste simplemente no corre (fail-closed)
        log.warning("texto_documento_sec(%s) falló: %s", url, e)
        return None
    txt = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", html)
    txt = re.sub(r"<[^>]+>", " ", txt)
    txt = (txt.replace("&#160;", " ").replace("&nbsp;", " ").replace("&#8217;", "'").replace("&rsquo;", "'")
           .replace("&amp;", "&").replace("&#x2019;", "'"))
    txt = re.sub(r"\s+", " ", txt).strip()
    if txt:
        _cache_write(key, {"url": url, "texto": txt})
    return txt or None


# ---------- Ticker → CIK ----------

_ticker_map_cache: dict[str, str] | None = None
_titulos_cache: dict[str, str] | None = None


def _company_tickers_raw() -> dict | None:
    cached = _cache_read("company_tickers")
    if cached is None:
        cached = _fetch(_BASE_TICKERS)
        if cached is None:
            return None
        _cache_write("company_tickers", cached)
    return cached


def _load_ticker_map() -> dict[str, str]:
    global _ticker_map_cache
    if _ticker_map_cache is not None:
        return _ticker_map_cache
    cached = _company_tickers_raw()
    if cached is None:
        return {}
    # estructura: {"0":{"cik_str":320193,"ticker":"AAPL","title":"Apple Inc."},...}
    mapping: dict[str, str] = {}
    for _, row in (cached or {}).items():
        if isinstance(row, dict) and "ticker" in row and "cik_str" in row:
            mapping[row["ticker"].upper()] = str(row["cik_str"]).zfill(10)
    _ticker_map_cache = mapping
    return mapping


def get_company_title(ticker: str) -> str | None:
    """Razón social registrada en la SEC (`title` de company_tickers.json), p.ej. "Hims & Hers Health, Inc.".
    None si el ticker no está (extranjeras sin SEC) o la descarga falla. Mismo JSON cacheado que `get_cik`."""
    global _titulos_cache
    try:
        if _titulos_cache is None:
            raw = _company_tickers_raw()
            if raw is None:
                return None
            _titulos_cache = {str(r["ticker"]).upper(): str(r.get("title") or "")
                              for r in raw.values() if isinstance(r, dict) and r.get("ticker")}
        return _titulos_cache.get(ticker.upper().replace(".", "-")) or None
    except Exception as e:  # noqa: BLE001
        log.warning("get_company_title(%s) fallo: %s", ticker, e)
        return None


def get_cik(ticker: str) -> str | None:
    """Devuelve CIK de 10 dígitos para el ticker dado."""
    try:
        return _load_ticker_map().get(ticker.upper())
    except Exception as e:
        log.warning("get_cik(%s) fallo: %s", ticker, e)
        return None


# ---------- Company facts (fundamentals XBRL) ----------

def _get_companyfacts(cik10: str) -> dict | None:
    key = f"companyfacts_{cik10}"
    cached = _cache_read(key)
    if cached is not None:
        return cached
    data = _fetch(_BASE_COMPANYFACTS.format(cik10=cik10))
    if data:
        _cache_write(key, data)
    return data


def _extract_concept(facts: dict, tag: str, unit: str = "USD") -> list[dict]:
    """Devuelve lista de valores del concepto us-gaap o dei si existen."""
    for ns in ("us-gaap", "dei"):
        try:
            units = facts.get("facts", {}).get(ns, {}).get(tag, {}).get("units", {})
            if unit in units:
                return units[unit] or []
            if units:
                # tomar primer unit disponible (shares)
                return list(units.values())[0] or []
        except Exception:
            continue
    return []


def _revenue_concept(facts: dict) -> list[dict]:
    """Concatena entries de TODOS los tags de revenue conocidos.

    Empresas cambian tags en el tiempo (ej. Revenues → RevenueFromContract...
    con la adopción de ASC 606 en 2018-19). Concatenar asegura continuidad.
    La deduplicación posterior por end-date elige la entry correcta.
    """
    merged: list[dict] = []
    for tag in (
        "Revenues",
        "RevenueFromContractWithCustomerExcludingAssessedTax",
        "RevenueFromContractWithCustomerIncludingAssessedTax",
        "SalesRevenueNet",
    ):
        data = _extract_concept(facts, tag)
        if data:
            merged.extend(data)
    return merged


def _is_quarterly(entry: dict) -> bool:
    """Un entry es un Q si es 10-Q y fp in Q1/Q2/Q3, o es el Q4 derivado de 10-K (start-end ~90d)."""
    if entry.get("form") not in ("10-Q", "10-K", "10-K/A", "10-Q/A"):
        return False
    try:
        start = datetime.fromisoformat(entry["start"])
        end = datetime.fromisoformat(entry["end"])
        delta_days = (end - start).days
        return 80 <= delta_days <= 100  # ~90 días
    except Exception:
        return False


def _quarterize_flow(entries: list[dict]) -> list[dict]:
    """Reconstruye trimestres de conceptos de FLUJO (revenue, income, OCF, capex) de-acumulando los
    períodos YTD. Los 10-Q/10-K reportan acumulado desde el inicio del año fiscal (3M/6M/9M/12M) y el
    **Q4 standalone NUNCA se reporta** (solo el 10-K anual) → sin esto falta el Q4 y el TTM se arma
    sobre 4 trimestres NO consecutivos. Q_n = YTD_n − YTD_{n-1}, solo si el delta abarca ~90 días."""
    es = [e for e in entries if e.get("start") and e.get("end") and e.get("val") is not None]
    # Agrupar por START: los períodos acumulados de un mismo año fiscal comparten el inicio (el FY
    # start), sea calendario o no (COHR jul, S ene). Agrupar por año calendario del end desalinea los
    # FY no calendario. Cada grupo con un start común es la escalera acumulada 3M/6M/9M/12M de ese FY.
    by_start: dict[str, list] = {}
    for e in es:
        by_start.setdefault(e["start"], []).append(e)
    out: list[dict] = []
    for lst in by_start.values():
        by_end: dict[str, dict] = {}                 # dedup por end dentro del grupo (última filing gana)
        for e in lst:
            k = e["end"]
            if k not in by_end or e.get("accn", "") > by_end[k].get("accn", ""):
                by_end[k] = e
        cum = sorted(by_end.values(), key=lambda e: e["end"])
        prev_val, prev_end = 0.0, None
        for e in cum:
            span_start = prev_end or e["start"]
            try:
                days = (datetime.fromisoformat(e["end"]) - datetime.fromisoformat(span_start)).days
            except (ValueError, TypeError):
                prev_val, prev_end = e["val"], e["end"]
                continue
            if 80 <= days <= 100:
                out.append({"end": e["end"], "start": span_start, "val": e["val"] - prev_val,
                            "form": e.get("form"), "accn": e.get("accn")})
            prev_val, prev_end = e["val"], e["end"]
    return out


def _sorted_flow_quarters(entries: list[dict], n: int = 12) -> list[dict]:
    """Como _sorted_quarters pero para conceptos de FLUJO: reconstruye los trimestres faltantes
    (sobre todo Q4) de-acumulando los YTD, y prefiere el standalone reportado donde existe."""
    by_end: dict[str, dict] = {e["end"]: e for e in _quarterize_flow(entries)}
    for e in entries:                          # el trimestre reportado directo manda sobre el derivado
        if _is_quarterly(e):
            by_end[e["end"]] = e
    ordered = sorted(by_end.values(), key=lambda x: x["end"])
    return ordered[-n:]


def _sorted_quarters(entries: list[dict], n: int = 12) -> list[dict]:
    """Filtra quarters (~90 días) y deduplica por end-date.

    Dedup priority: 10-Q > 10-K > resto. En empate, el de mayor accn (más reciente).
    """
    quarterly = [e for e in entries if _is_quarterly(e)]

    def _priority(e: dict) -> tuple:
        form = e.get("form", "")
        form_rank = {"10-Q": 0, "10-Q/A": 1, "10-K": 2, "10-K/A": 3}.get(form, 9)
        return (form_rank, e.get("accn", ""))

    by_end: dict[str, dict] = {}
    for e in quarterly:
        key = e["end"]
        current = by_end.get(key)
        if current is None or _priority(e) < _priority(current):
            by_end[key] = e
    ordered = sorted(by_end.values(), key=lambda x: x["end"])
    return ordered[-n:]


def _sorted_instantaneous(entries: list[dict], n: int = 1) -> list[dict]:
    """Para balance sheet items — un valor por fecha 'end' sin 'start'."""
    instantaneous = [e for e in entries if "end" in e and "start" not in e]
    by_end: dict[str, dict] = {}
    for e in instantaneous:
        key = e["end"]
        if key not in by_end or e.get("form", "") in ("10-Q", "10-K"):
            by_end[key] = e
    ordered = sorted(by_end.values(), key=lambda x: x["end"])
    return ordered[-n:]


def _latest_inst(facts: dict, tag: str) -> float | None:
    e = _sorted_instantaneous(_extract_concept(facts, tag), n=1)
    return e[0]["val"] if e else None


def _extract_rpo(facts: dict) -> tuple[float | None, str | None]:
    """RPO agregado (RevenueRemainingPerformanceObligation) = backlog contratado NO reconocido.
    Instantáneo (as-of). Dato DURO (XBRL, sin LLM) para el escenario operable del compiler (doc 28 §1).
    El tag agregado sí está en companyfacts (verificado OKTA/TENB/LEU/BWXT/S); el desglose por banda de
    tiempo es dimensional y cae en el techo estructural → acá solo el total. Devuelve (val, fecha end)."""
    e = _sorted_instantaneous(_extract_concept(facts, "RevenueRemainingPerformanceObligation"), n=1)
    if not e:
        return None, None
    return e[0].get("val"), e[0].get("end")


def _extract_total_debt(facts: dict) -> float | None:
    """Deuda total. Los emisores la etiquetan distinto (term loan, convertibles, finance leases):
    primero un rollup total; si no existe, suma de FAMILIAS de instrumentos (cada familia = un
    instrumento, se toma el primer tag disponible → evita doble conteo del mismo instrumento)."""
    rollup = None                                # 1. rollup total (si existe y es plausible)
    for tag in ("LongTermDebtAndCapitalLeaseObligationsIncludingCurrentMaturities",
                "LongTermDebt", "DebtLongtermAndShorttermCombinedAmount"):
        v = _latest_inst(facts, tag)
        if v is not None and v > 0:
            rollup = v
            break
    familias = (                                  # 2. suma de familias (cada familia = un instrumento)
        ("SecuredLongTermDebt", "LongTermDebtNoncurrent", "SecuredDebt", "LongTermLoansPayable"),
        ("ConvertibleDebtNoncurrent", "ConvertibleLongTermNotesPayable", "ConvertibleNotesPayable",
         "ConvertibleDebtCurrent", "ConvertibleSeniorNotesNoncurrent"),
        ("SeniorNotesNoncurrent", "SeniorNotes"),
        ("LongTermDebtCurrent", "SecuredDebtCurrent"),
    )
    total, found = 0.0, False
    for fam in familias:
        for tag in fam:
            v = _latest_inst(facts, tag)
            if v is not None:
                total += v
                found = True
                break
    fam_sum = total if found else None
    # Preferir el rollup (evita el doble conteo de familias que solapan, ej. COHR), SALVO que sea
    # claramente parcial (<50% de la suma de instrumentos, ej. AAOI LongTermDebt=34 vs 170.7 real).
    if rollup is not None and fam_sum is not None:
        return rollup if rollup >= 0.5 * fam_sum else fam_sum
    return rollup if rollup is not None else fam_sum


def _extract_cash(facts: dict) -> float | None:
    """Caja + inversiones líquidas de corto plazo. El 'piso' debe ser valor líquido, no net cash
    (excluir short-term investments hace el piso demasiado conservador — auditoría 2026-08)."""
    combined = _latest_inst(facts, "CashCashEquivalentsAndShortTermInvestments")
    # cash&equiv: elegir el tag con la fecha MÁS RECIENTE (evita el stale — LTBR quedó en 2023).
    cash_cands = []
    for t in ("CashAndCashEquivalentsAtCarryingValue",
              "CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents"):
        e = _sorted_instantaneous(_extract_concept(facts, t), n=1)
        if e:
            cash_cands.append((e[0].get("end", ""), e[0]["val"]))
    cash = max(cash_cands, key=lambda c: c[0])[1] if cash_cands else None
    sti = (_latest_inst(facts, "ShortTermInvestments")
           or _latest_inst(facts, "MarketableSecuritiesCurrent")
           or _latest_inst(facts, "AvailableForSaleSecuritiesDebtSecuritiesCurrent"))
    cash_sti = None if (cash is None and sti is None) else (cash or 0.0) + (sti or 0.0)
    # MAX: un tag combinado parcial (ej. AAOI = 8M) no le gana a caja+ST inv real.
    vals = [v for v in (combined, cash_sti) if v is not None]
    return max(vals) if vals else None


def _extract_shares(facts: dict) -> tuple[float | None, str | None]:
    """Acciones en circulación: el candidato MÁS RECIENTE (evita el dei stale — LEU quedó en 13.67M
    de 2022); en empate de fecha, prefiere outstanding/issued sobre weighted-average.
    Devuelve (valor, fecha 'end' del dato elegido) — la fecha permite flaggear shares STALE (doc 30)."""
    cands: list[tuple] = []                      # (end, val, prioridad) — prioridad menor = mejor
    for tag, prio in (("EntityCommonStockSharesOutstanding", 0), ("CommonStockSharesIssued", 1)):
        e = _sorted_instantaneous(_extract_concept(facts, tag), n=1)
        if e:
            cands.append((e[0].get("end", ""), e[0]["val"], prio))
    e = _sorted_quarters(_extract_concept(facts, "WeightedAverageNumberOfSharesOutstandingBasic"), n=1)
    if e:
        cands.append((e[0].get("end", ""), e[0]["val"], 2))
    if not cands:
        return None, None
    best = max(cands, key=lambda c: (c[0], -c[2]))
    return best[1], best[0]


def _capex_quarters(facts: dict, n: int = 8) -> list[dict]:
    """CapEx por trimestre. Los emisores lo parten en tags distintos (PP&E + Other; algunos usan
    ProductiveAssets). Suma los componentes de PP&E por end-date (complementarios); si están stale/
    ausentes, cae a otros tags. Evita tomar un tag congelado (UUUU: PP&E en 2019=0, capex real en Other)."""
    def _by(tag: str) -> dict:
        return {e["end"]: e["val"] for e in _quarterize_flow(_extract_concept(facts, tag))}
    ppe = _by("PaymentsToAcquirePropertyPlantAndEquipment")
    other = _by("PaymentsToAcquireOtherPropertyPlantAndEquipment")
    ends = set(ppe) | set(other)
    comb = [{"end": e, "start": e, "val": ppe.get(e, 0.0) + other.get(e, 0.0)} for e in ends]
    comb = [c for c in comb if c["val"]]                    # descarta ceros (tags congelados)
    if comb:
        return sorted(comb, key=lambda x: x["end"])[-n:]
    for tag in ("PaymentsToAcquireProductiveAssets", "PaymentsForCapitalImprovements",
                "PaymentsToAcquireMachineryAndEquipment"):
        d = _quarterize_flow(_extract_concept(facts, tag))
        if d:
            return sorted(d, key=lambda x: x["end"])[-n:]
    return []


@dataclass
class SerieCrecimiento:
    """Series trimestrales ALINEADAS por fecha (viejo→nuevo) para el reverse-DCF (doc 36 §3). Todo XBRL.
    revenue/gross_profit son flujos de-acumulados; diluted_shares es el promedio ponderado del período
    (para per-share: crecer emitiendo NO es crecer para el accionista)."""
    ticker: str
    fechas: list[str] = field(default_factory=list)
    revenue: list[float | None] = field(default_factory=list)
    gross_profit: list[float | None] = field(default_factory=list)
    diluted_shares: list[float | None] = field(default_factory=list)
    operating_income: list[float | None] = field(default_factory=list)   # para opex = GP − OI (ruteo, doc 42)


def _filed_hasta(entries: list[dict], as_of: str | None) -> list[dict]:
    """Filtra entries XBRL a las conocidas públicamente en `as_of` (`filed ≤ as_of`) — reconstrucción
    POINT-IN-TIME sin look-ahead (doc 40 Bloque 0.2). None = sin filtro (todas). Entry sin `filed` → se descarta
    bajo filtro (conservador: si no sé cuándo se conoció, no la uso as-of)."""
    if as_of is None:
        return entries
    return [e for e in entries if e.get("filed") and e["filed"][:10] <= as_of[:10]]


def serie_crecimiento(ticker: str, n_q: int = 16, *, as_of: str | None = None) -> SerieCrecimiento:
    """Series trimestrales alineadas (revenue, gross profit, diluted shares) por end-date, para computar
    `g_D` per-share (doc 36 §3). Reúsa `_sorted_flow_quarters` (rev/GP de-acumulados) + `_sorted_quarters`
    (diluted, promedio del período). n_q=16 → alcanza para CAGR 3FY (TTM vigente vs TTM de hace 3 años).
    `as_of` (ISO date) reconstruye la serie como se conocía en esa fecha (backtest point-in-time, filed ≤ as_of)."""
    out = SerieCrecimiento(ticker=ticker.upper())
    cik = get_cik(ticker)
    if not cik:
        return out
    facts = _get_companyfacts(cik)
    if not facts:
        return out
    rev_by = {e["end"]: e["val"] for e in _sorted_flow_quarters(_filed_hasta(_revenue_concept(facts), as_of), n=n_q + 4)}
    gp_by = {e["end"]: e["val"] for e in _sorted_flow_quarters(_filed_hasta(_extract_concept(facts, "GrossProfit"), as_of), n=n_q + 4)}
    if not gp_by:                         # fallback: GP = revenue − COGS
        cogs_by = {e["end"]: e["val"] for e in _sorted_flow_quarters(_filed_hasta(
            _extract_concept(facts, "CostOfRevenue") or _extract_concept(facts, "CostOfGoodsAndServicesSold"), as_of),
            n=n_q + 4)}
        gp_by = {end: rev_by[end] - cogs_by[end] for end in rev_by if end in cogs_by}
    dsh_by = {e["end"]: e["val"] for e in _sorted_quarters(_filed_hasta(
        _extract_concept(facts, "WeightedAverageNumberOfDilutedSharesOutstanding"), as_of), n=n_q + 4)}
    oi_by = {e["end"]: e["val"] for e in _sorted_flow_quarters(_filed_hasta(
        _extract_concept(facts, "OperatingIncomeLoss"), as_of), n=n_q + 4)}
    for end in sorted(rev_by.keys())[-n_q:]:
        out.fechas.append(end)
        out.revenue.append(rev_by.get(end))
        out.gross_profit.append(gp_by.get(end))
        out.diluted_shares.append(dsh_by.get(end))
        out.operating_income.append(oi_by.get(end))
    return out


def get_financials_quarterly(ticker: str, periodos: int = 8) -> FinancialsQuarterly:
    """Revenue, margen bruto, cash, deuda, FCF por trimestre desde XBRL EDGAR."""
    result = FinancialsQuarterly(ticker=ticker.upper())
    cik = get_cik(ticker)
    if not cik:
        log.warning("get_financials_quarterly(%s): CIK no encontrado", ticker)
        return result
    result.cik = cik

    facts = _get_companyfacts(cik)
    if not facts:
        return result

    # Revenue (quarterly) — de-acumulando YTD (reconstruye Q4 y trimestres faltantes)
    rev_entries = _sorted_flow_quarters(_revenue_concept(facts), n=periodos + 4)

    # COGS / Gross profit
    gp_entries = _sorted_flow_quarters(_extract_concept(facts, "GrossProfit"), n=periodos + 4)
    cogs_entries = []
    if not gp_entries:
        cogs_entries = _sorted_flow_quarters(
            _extract_concept(facts, "CostOfRevenue") or _extract_concept(facts, "CostOfGoodsAndServicesSold"),
            n=periodos + 4,
        )

    # Operating / Net income
    op_entries = _sorted_flow_quarters(_extract_concept(facts, "OperatingIncomeLoss"), n=periodos)
    ni_entries = _sorted_flow_quarters(_extract_concept(facts, "NetIncomeLoss"), n=periodos)

    # Index by end-date
    def _by_end(lst: list[dict]) -> dict[str, float]:
        return {e["end"]: e["val"] for e in lst}

    rev_by = _by_end(rev_entries)
    gp_by = _by_end(gp_entries)
    cogs_by = _by_end(cogs_entries)
    op_by = _by_end(op_entries)
    ni_by = _by_end(ni_entries)

    ends_ordered = sorted(rev_by.keys())[-periodos:]
    for end in ends_ordered:
        rev = rev_by.get(end)
        gp = gp_by.get(end)
        if gp is None and rev is not None and cogs_by.get(end) is not None:
            gp = rev - cogs_by[end]
        margen = round(gp / rev * 100, 2) if (rev and gp) else None
        result.quarters.append({
            "fecha": end,
            "revenue": rev,
            "gross_profit": gp,
            "operating_income": op_by.get(end),
            "net_income": ni_by.get(end),
            "margen_bruto_pct": margen,
        })

    revs = [q["revenue"] for q in result.quarters if q["revenue"]]
    if len(revs) >= 4:
        result.revenue_ttm = sum(revs[-4:])
    result.revenue_qtrs = revs

    margenes = [q["margen_bruto_pct"] for q in result.quarters if q["margen_bruto_pct"] is not None]
    result.margen_bruto_tendencia = margenes[-4:]
    if margenes:
        result.margen_bruto_ultimo = margenes[-1]

    # Crecimiento YoY proxy
    if len(revs) >= 5 and revs[-5] > 0:
        result.organic_growth_yoy = round((revs[-1] / revs[-5] - 1) * 100, 2)

    # Balance sheet (helpers robustos — ver auditoría 2026-08: deuda multi-tag, caja+ST inv, shares recientes)
    result.cash = _extract_cash(facts)
    result.total_debt = _extract_total_debt(facts)
    sh, sh_asof = _extract_shares(facts)
    if sh is not None:
        result.shares_outstanding = sh
        result.shares_as_of = sh_asof
    result.rpo, result.rpo_as_of = _extract_rpo(facts)   # backlog contratado (doc 28 §1)

    # FCF trailing 4Q = OperatingCashFlow - CapEx
    ocf = _sorted_flow_quarters(_extract_concept(facts, "NetCashProvidedByUsedInOperatingActivities"), n=8)
    capex = _capex_quarters(facts, n=8)     # suma componentes PP&E + fallback; evita tags congelados
    ocf_by = _by_end(ocf)
    capex_by = _by_end(capex)
    # FCF por trimestre en cada quarter (para el gate/margen de valuación, doc 28 §3): OCF − CapEx.
    for q in result.quarters:
        end = q.get("fecha")
        if end in ocf_by:
            q["ocf"] = ocf_by[end]
            q["fcf"] = ocf_by[end] - capex_by.get(end, 0.0)
        else:
            q["ocf"] = None
            q["fcf"] = None
    fcf_vals = []
    for end in sorted(ocf_by.keys())[-4:]:
        if end in capex_by:
            fcf_vals.append(ocf_by[end] - capex_by[end])  # capex es positivo en XBRL
        else:
            fcf_vals.append(ocf_by[end])
    if fcf_vals:
        result.fcf_ttm = sum(fcf_vals)
        if result.fcf_ttm < 0:
            result.burn_rate_monthly = abs(result.fcf_ttm) / 12
    # CapEx TTM (para el cross-validator: capex nulo con revenue material = tag faltante).
    caps = [capex_by[end] for end in sorted(ocf_by.keys())[-4:] if end in capex_by]
    result.capex_ttm = sum(caps) if caps else None

    # Acciones diluidas por trimestre (weighted-avg) — para la trayectoria de dilución (doc 31 §5).
    # NO es aditivo (es un promedio del período) → _sorted_quarters (standalone ~90d), NO de-acumular.
    dsh = _sorted_quarters(_extract_concept(facts, "WeightedAverageNumberOfDilutedSharesOutstanding"), n=8)
    result.diluted_shares_qtrs = [e["val"] for e in dsh]

    # SBC TTM — costo real para el accionista (dilución); owner_fcf = FCF − SBC (auditoría build 2026-08).
    sbc_raw = (_extract_concept(facts, "ShareBasedCompensation")
               or _extract_concept(facts, "AllocatedShareBasedCompensationExpense")
               or _extract_concept(facts, "ShareBasedCompensationExpense"))
    sbc = _sorted_flow_quarters(sbc_raw, n=8)
    sbc_by = _by_end(sbc)
    sbc_vals = [sbc_by[end] for end in sorted(sbc_by.keys())[-4:]]
    result.sbc_ttm = sum(sbc_vals) if len(sbc_vals) >= 4 else None

    return result


# ---------- Submissions (filings recientes + Form 4) ----------

def _get_submissions(cik10: str) -> dict | None:
    # submissions se actualizan más seguido → cache más corto
    key = f"submissions_{cik10}"
    cached = _cache_read(key)
    if cached is not None:
        age_h = (time.time() - _cache_path(key).stat().st_mtime) / 3600
        if age_h < 2:
            return cached
    data = _fetch(_BASE_SUBMISSIONS.format(cik10=cik10))
    if data:
        _cache_write(key, data)
    return data


_FORMS_PORTADA = ("10-Q", "10-K", "20-F", "40-F")
_MAX_INLINE = 30_000_000          # revisión 2026-12-21: el 10-Q de MKSI ya pesa 4,6 MB; un 10-K grande pasa los 5 MB


def _sin_autocerrados(html: str) -> str:
    """Saca los `<ix:nonFraction …/>` auto-cerrados (facts nil): con la regex de apertura/cierre se 'comerían' el fact
    SIGUIENTE y le asignarían su valor a otro concepto. Hoy los nil vienen con contenido vacío (ya se saltean), pero
    el formato auto-cerrado es válido en inline XBRL."""
    return re.sub(r"<ix:nonFraction\b[^>]*/>", "", html, flags=re.I)


def _parse_portada_acciones(html: str) -> list[dict]:
    """Facts `dei:EntityCommonStockSharesOutstanding` del inline XBRL de un filing: [{valor, contexto, clase}]. Una
    fila por CLASE (contexto); aplica `scale` (OSCR los informa en miles). Sin inline XBRL → [].
    Guardas contra el doble conteo al SUMAR: (1) un contexto con otra dimensión que no sea la de clase (p.ej.
    dei:LegalEntityAxis de un co-registrante) es OTRA entidad → se descarta; (2) si conviven un fact SIN dimensión y
    facts por clase, y el primero ≈ la suma de las clases (±1%), es el TOTAL ya sumado → se descarta."""
    import re as _re
    html = _sin_autocerrados(html)
    ctx_clase: dict[str, str | None] = {}
    ctx_ajeno: set[str] = set()
    for m in _re.finditer(r'<xbrli:context\b[^>]*\bid="([^"]+)"[^>]*>(.*?)</xbrli:context>', html, _re.S):
        dims = _re.findall(r'<xbrldi:explicitMember[^>]*\bdimension="([^"]+)"[^>]*>([^<]+)</xbrldi:explicitMember>',
                           m.group(2))
        if any(not d.endswith("StatementClassOfStockAxis") for d, _ in dims):
            ctx_ajeno.add(m.group(1))
        elif dims:
            ctx_clase[m.group(1)] = dims[0][1].strip().split(":")[-1]
    filas: dict[str, dict] = {}
    for m in _re.finditer(r'<ix:nonFraction\b([^>]*)>(.*?)</ix:nonFraction>', html, _re.S | _re.I):
        attrs = m.group(1)
        if 'name="dei:EntityCommonStockSharesOutstanding"' not in attrs:
            continue
        ctx = (_re.search(r'contextRef="([^"]+)"', attrs) or [None, None])[1]
        sc = _re.search(r'scale="(-?\d+)"', attrs)
        txt = _re.sub(r"<[^>]+>", "", m.group(2)).replace(",", "").replace(" ", "").strip()
        try:
            val = float(txt) * (10 ** int(sc.group(1)) if sc else 1)
        except ValueError:
            continue
        if ctx and ctx not in filas and ctx not in ctx_ajeno:   # el inline XBRL repite el fact (dedup por contexto)
            filas[ctx] = {"valor": val, "contexto": ctx, "clase": ctx_clase.get(ctx)}
    por_clase = [f for f in filas.values() if f["clase"]]
    # (3) auditoría tanda 4 (IA1 §7.2, H1 ZETA): un miembro de clase COMBINADO (CommonClassAAndCommonClassBMember) es
    # el total de las otras clases con dimensión → se sumaba dos veces (510,9M vs 255,5M). Se descarta la fila que ≈
    # la suma de las DEMÁS (±1%) solo si hay ≥3 filas (con 2 clases válidas, como VICR, nunca se toca ninguna).
    if len(por_clase) >= 3:
        for f in sorted(por_clase, key=lambda x: -x["valor"]):
            resto = sum(g["valor"] for g in por_clase if g is not f)
            if resto > 0 and abs(f["valor"] - resto) <= 0.01 * resto:
                filas = {k: v for k, v in filas.items() if v is not f}
                por_clase = [g for g in por_clase if g is not f]
                break
    sin_dim = [f for f in filas.values() if not f["clase"]]
    if por_clase and len(sin_dim) == 1:
        suma = sum(f["valor"] for f in por_clase)
        if suma > 0 and abs(sin_dim[0]["valor"] - suma) <= 0.01 * suma:
            return por_clase
    return list(filas.values())


def conteo_portada(ticker: str, as_of: str | None = None) -> dict | None:
    """Acciones en circulación de la PORTADA del último 10-Q/10-K/20-F/40-F presentado hasta `as_of`, SUMANDO todas
    las clases (dei:EntityCommonStockSharesOutstanding del inline XBRL). Es la reconciliación real por clase que
    companyfacts no permite: los facts con eje de clase quedan FUERA de companyfacts (OSCR/HIMS no tienen el dei ahí;
    IREN quedó congelado en may-26). Devuelve {total, clases, form, fecha_filing, accn} o None."""
    cik = get_cik(ticker)
    sub = _get_submissions(cik) if cik else None
    rec = (sub or {}).get("filings", {}).get("recent", {})
    for i, form in enumerate(rec.get("form", [])):
        if form not in _FORMS_PORTADA:
            continue
        fecha = rec["filingDate"][i]
        if as_of and fecha > as_of:
            continue
        accn = rec["accessionNumber"][i]
        key = f"portada_{accn}"
        cached = _cache_read(key)
        if cached is None:
            url = (f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{accn.replace('-', '')}/"
                   f"{rec['primaryDocument'][i]}")
            filas = _parse_portada_acciones(_fetch_text(url, max_chars=_MAX_INLINE) or "")
            cached = {"clases": filas, "form": form, "fecha_filing": fecha, "accn": accn}
            _cache_write(key, cached)
        if not cached.get("clases"):
            return None                                     # el último periódico no trae el dato → no inventar
        return {**cached, "total": sum(f["valor"] for f in cached["clases"])}
    return None


# --------------------------------------------------------------------------- balance desde el inline XBRL
# Auditoría tanda 2 (IA1 P0.2 / IA2 #1 y 5a, 2026-12-21): companyfacts deja afuera (a) los facts DIMENSIONALES (LMND
# tagea su deuda con General Catalyst como us-gaap:LongTermDebt con DebtInstrumentAxis → el pack veía deuda $0) y
# (b) los tags PROPIOS de la empresa (HIMS: pagos diferidos de adquisiciones + earn-outs por $733,8M; IREN: compromisos
# de capex por $18,9B). Se leen del inline XBRL del último periódico. Los pasivos/compromisos de tags propios son
# AVISO (clasificación por nombre = heurística): el pack los muestra, no los suma a la deuda.
_DEUDA_INLINE = ("LongTermDebt", "LongTermDebtNoncurrent", "LongTermDebtAndCapitalLeaseObligations",
                 "ConvertibleNotesPayable", "ConvertibleDebtNoncurrent", "LineOfCredit", "SecuredDebt", "NotesPayable",
                 "OtherLongTermDebt", "DebtCurrent", "LongTermDebtCurrent", "ConvertibleDebtCurrent",
                 "LinesOfCreditCurrent", "ShortTermBorrowings")
_NS_ESTANDAR = {"us-gaap", "dei", "srt", "ifrs-full", "country", "currency", "exch", "naics", "sic", "stpr", "ecd"}
_RE_PASIVO_ADQ = re.compile(r"(Acquisition\w*(Payable|Liabilit|Consideration|Obligation)|DeferredAcquisition|EarnOut"
                            r"|ContingentConsideration|DeferredConsideration|DeferredPurchasePrice)", re.I)
_RE_DEUDA_EXT = re.compile(r"(Borrowing|LoansPayable|NotesPayable|Financing(Agreement|Obligation|Liabilit)|Debt)", re.I)
_RE_COMPROMISO = re.compile(r"(Commitment|PurchaseObligation)", re.I)
_RE_NO_SALDO = re.compile(r"(FairValue|Disclosure|Maturit|Capacity|Limit|Rate|Interest|Percent|Number|Term|Securities"
                          r"|Receivable|Asset|Expense|Proceeds|Payment|Repayment|Increase|Decrease|Amortiz|Gain|Loss"
                          r"|Cost|Issuance|Discount|Premium)", re.I)
_html_periodico_cache: dict[str, str] = {}


def _ultimo_periodico(ticker: str, as_of: str | None) -> dict | None:
    """Último 10-Q/10-K/20-F/40-F presentado hasta `as_of`: {form, fecha, accn, url, cik, sic} o None."""
    cik = get_cik(ticker)
    sub = _get_submissions(cik) if cik else None
    rec = (sub or {}).get("filings", {}).get("recent", {})
    for i, form in enumerate(rec.get("form", [])):
        if form not in _FORMS_PORTADA or (as_of and rec["filingDate"][i] > as_of):
            continue
        accn = rec["accessionNumber"][i]
        return {"form": form, "fecha": rec["filingDate"][i], "accn": accn, "cik": cik, "sic": (sub or {}).get("sic"),
                "url": (f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{accn.replace('-', '')}/"
                        f"{rec['primaryDocument'][i]}")}
    return None


def _html_periodico(url: str) -> str:
    if url not in _html_periodico_cache:                  # una sola descarga por proceso (portada + balance)
        _html_periodico_cache[url] = _fetch_text(url, max_chars=_MAX_INLINE) or ""
    return _html_periodico_cache[url]


def _parse_balance_inline(html: str) -> dict:
    """Del inline XBRL de un periódico: fecha del balance (instant más frecuente entre los facts us-gaap sin
    dimensión), deuda us-gaap a esa fecha (si un concepto solo viene con dimensión, suma un valor por miembro del eje
    de instrumento) y pasivos/compromisos en tags PROPIOS sin dimensión."""
    html = _sin_autocerrados(html)
    ctx: dict[str, tuple[str | None, dict]] = {}
    for m in re.finditer(r'<xbrli:context\b[^>]*\bid="([^"]+)"[^>]*>(.*?)</xbrli:context>', html, re.S):
        inst = re.search(r"<xbrli:instant>([^<]+)<", m.group(2))
        dims = dict(re.findall(r'<xbrldi:explicitMember[^>]*\bdimension="([^"]+)"[^>]*>([^<]+)</xbrldi:explicitMember>',
                               m.group(2)))
        if "typedMember" in m.group(2):
            dims["_typed"] = "1"
        ctx[m.group(1)] = (inst.group(1).strip() if inst else None, dims)
    facts: list[tuple[str, str, str | None, dict, float]] = []     # (ns, nombre, instant, dims, valor)
    for m in re.finditer(r"<ix:nonFraction\b([^>]*)>(.*?)</ix:nonFraction>", html, re.S | re.I):
        a = m.group(1)
        nm = re.search(r'name="([^":]+):([^"]+)"', a)
        cr = re.search(r'contextRef="([^"]+)"', a)
        un = (re.search(r'unitRef="([^"]+)"', a) or [None, ""])[1].lower()
        if not nm or not cr or "usd" not in un or "share" in un:   # solo MONTOS en USD (no precio/acción)
            continue
        txt = re.sub(r"<[^>]+>", "", m.group(2)).replace(",", "").replace(" ", "").strip()
        sc = re.search(r'scale="(-?\d+)"', a)
        try:
            val = float(txt) * (10 ** int(sc.group(1)) if sc else 1)
        except ValueError:
            continue
        if 'sign="-"' in a:
            val = -val
        inst, dims = ctx.get(cr.group(1), (None, {}))
        if inst:
            facts.append((nm.group(1), nm.group(2), inst, dims, val))
    fechas: dict[str, int] = {}
    for ns, _n, inst, dims, _v in facts:
        if ns == "us-gaap" and not dims:
            fechas[inst] = fechas.get(inst, 0) + 1
    if not fechas:
        return {}
    f_bal = max(fechas, key=lambda d: (fechas[d], d))
    deuda: dict[str, dict] = {}
    for tag in _DEUDA_INLINE:
        filas = [(dims, v) for ns, n, inst, dims, v in facts if ns == "us-gaap" and n == tag and inst == f_bal]
        if not filas:
            continue
        sin_dim = [v for dims, v in filas if not dims]
        if sin_dim:
            deuda[tag] = {"valor": sin_dim[0], "miembros": None}
            continue
        ejes = [e for e in ("us-gaap:DebtInstrumentAxis", "us-gaap:LongtermDebtTypeAxis", "us-gaap:ShortTermDebtTypeAxis")
                if any(e in dims for dims, _ in filas)]
        if not ejes:
            continue                                           # otra dimensión (p.ej. entidad) → no es el total
        por_miembro: dict[str, float] = {}
        for dims, v in filas:
            mem = dims.get(ejes[0])
            if mem is not None:
                por_miembro[mem] = max(por_miembro.get(mem, v), v)
        if por_miembro:
            deuda[tag] = {"valor": sum(por_miembro.values()),
                          "miembros": [f"{k.split(':')[-1]} {v:,.0f}" for k, v in por_miembro.items()]}
    pasivos, compromisos, vistos = [], [], set()
    for ns, n, inst, dims, v in facts:
        if ns in _NS_ESTANDAR or dims or inst != f_bal or (ns, n) in vistos or not v:
            continue
        vistos.add((ns, n))
        if _RE_COMPROMISO.search(n):
            compromisos.append({"nombre": f"{ns}:{n}", "valor": v})
        elif _RE_NO_SALDO.search(n):
            continue
        elif _RE_PASIVO_ADQ.search(n):
            pasivos.append({"nombre": f"{ns}:{n}", "valor": v, "tipo": "adquisicion"})
        elif _RE_DEUDA_EXT.search(n):
            pasivos.append({"nombre": f"{ns}:{n}", "valor": v, "tipo": "deuda"})
    return {"fecha_balance": f_bal, "deuda": deuda, "pasivos_ext": pasivos, "compromisos": compromisos}


def balance_inline(ticker: str, as_of: str | None = None) -> dict | None:
    """Balance del último periódico desde su inline XBRL (ver `_parse_balance_inline`) + form/fecha/accn/sic.
    Cacheado por accession. None si no hay periódico o no trae inline XBRL."""
    ult = _ultimo_periodico(ticker, as_of)
    if ult is None:
        return None
    key = f"balance_inline_v2_{ult['accn']}"
    cached = _cache_read(key)
    if cached is None:
        cached = {**_parse_balance_inline(_html_periodico(ult["url"])), "form": ult["form"],
                  "fecha_filing": ult["fecha"], "accn": ult["accn"], "sic": ult["sic"]}
        _cache_write(key, cached)
    return cached if cached.get("fecha_balance") else None


# Caja/deuda del HOLDING (parent-only) — aseguradoras/bancos (auditoría tanda 2, IA2 #1 caso OSCR): la liquidez
# consolidada incluye el float y el capital REGULADO de las subsidiarias. El 10-K trae los estados del registrante
# solo ("Condensed Financial Information of Registrant", Schedule II), tageados con srt:ParentCompanyMember. Es ANUAL
# (el 10-Q no lo tagea) → es un ANCLA verificable, no la caja de hoy.
_HOLDING_CAJA = ("CashAndCashEquivalentsAtCarryingValue", "CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents")
_HOLDING_INV = ("ShortTermInvestments", "AvailableForSaleSecuritiesDebtSecurities", "MarketableSecuritiesCurrent")
_HOLDING_DEUDA = ("LongTermDebt", "LongTermDebtNoncurrent")


def _parse_holding(html: str) -> dict:
    html = _sin_autocerrados(html)
    ctx: dict[str, str] = {}
    for m in re.finditer(r'<xbrli:context\b[^>]*\bid="([^"]+)"[^>]*>(.*?)</xbrli:context>', html, re.S):
        mems = re.findall(r"<xbrldi:explicitMember[^>]*>([^<]+)</xbrldi:explicitMember>", m.group(2))
        inst = re.search(r"<xbrli:instant>([^<]+)<", m.group(2))
        if inst and len(mems) == 1 and mems[0].strip().endswith("ParentCompanyMember"):   # SOLO el eje del holding
            ctx[m.group(1)] = inst.group(1).strip()
    vals: dict[tuple[str, str], float] = {}
    for m in re.finditer(r"<ix:nonFraction\b([^>]*)>(.*?)</ix:nonFraction>", html, re.S | re.I):
        a = m.group(1)
        nm, cr = re.search(r'name="us-gaap:([^"]+)"', a), re.search(r'contextRef="([^"]+)"', a)
        if not nm or not cr or cr.group(1) not in ctx:
            continue
        sc = re.search(r'scale="(-?\d+)"', a)
        try:
            v = float(re.sub(r"<[^>]+>", "", m.group(2)).replace(",", "").strip()) * (10 ** int(sc.group(1)) if sc else 1)
        except ValueError:
            continue
        vals.setdefault((nm.group(1), ctx[cr.group(1)]), -v if 'sign="-"' in a else v)
    if not vals:
        return {}
    f = max(d for _t, d in vals)

    def primero(tags):
        return next(((t, vals[(t, f)]) for t in tags if (t, f) in vals), (None, None))
    tc, caja = primero(_HOLDING_CAJA)
    ti, inv = primero(_HOLDING_INV)
    td, deuda = primero(_HOLDING_DEUDA)
    return {"fecha_balance": f, "caja": caja, "tag_caja": tc, "inversiones": inv, "tag_inversiones": ti,
            "deuda": deuda, "tag_deuda": td}


def holding_parent_10k(ticker: str, as_of: str | None = None) -> dict | None:
    """Caja/inversiones/deuda del HOLDING (srt:ParentCompanyMember) del último 10-K ≤ as_of. None si no lo tagea."""
    cik = get_cik(ticker)
    sub = _get_submissions(cik) if cik else None
    rec = (sub or {}).get("filings", {}).get("recent", {})
    for i, form in enumerate(rec.get("form", [])):
        if form != "10-K" or (as_of and rec["filingDate"][i] > as_of):
            continue
        accn = rec["accessionNumber"][i]
        key = f"holding_10k_v1_{accn}"
        cached = _cache_read(key)
        if cached is None:
            url = (f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{accn.replace('-', '')}/"
                   f"{rec['primaryDocument'][i]}")
            cached = {**_parse_holding(_fetch_text(url, max_chars=_MAX_INLINE) or ""), "form": form,
                      "fecha_filing": rec["filingDate"][i],
                      "accn": accn}
            _cache_write(key, cached)
        return cached if cached.get("caja") is not None else None
    return None


# --------------------------------------------------------------------------- filings del POLLER (candado)
# Auditoría tanda 2 (IA1 P1 / punto 8, caso ERO): el poller pedía solo formularios US → los 6-K/20-F/40-F de los
# emisores extranjeros nunca llegaban (el clasificador ya los sabía tratar). El 6-K es COMODÍN: el de resultados
# (estados financieros / MD&A) equivale a un 10-Q y debe cerrar el candado; un comunicado suelto (ERO ~1 cada 2-3
# semanas) es TRIAGE, como un 8-K 8.01 — si cerrara el candado, ERO viviría EN_REVISION con re-deeps en loop.
FORMS_POLLER = ("8-K", "10-Q", "10-K", "S-1", "S-3", "424B5", "424B3", "424B4",
                "6-K", "20-F", "40-F", "F-1", "F-3")
# Medido sobre los 6-K reales de ERO y SHMD (2025-12 → 2026-12): índice → los trimestrales de ERO (q1..q4, MD&A + FS)
# y el "third quarter" de SHMD; sin falsos positivos (la convocatoria a la asamblea de ERO tenía 5 exhibits: por eso
# NO se cuenta la cantidad de exhibits). Si el índice no alcanza, se lee el comienzo del EX-99.
_RE_6K_FIN_IDX = re.compile(r"(financial statements|interim|md&a|management.?s discussion|discussion and analysis"
                            r"|q[1-4]x|\bq[1-4]\b|quarter|half.?year|semi.?annual|annual.?report"
                            r"|financial (results|report)|fsx\d{4})", re.I)
_RE_6K_FIN_DOC = re.compile(r"(statements? of financial position|balance sheets?|condensed (consolidated )?interim"
                            r"|three months ended|six months ended|nine months ended"
                            r"|statements? of (income|operations|cash flows|comprehensive))", re.I)
_RE_FILA_INDICE = re.compile(r'<td scope="row">([^<]*)</td>\s*<td scope="row"><a href="[^"]+">([^<]+)</a></td>'
                             r'\s*<td scope="row">([^<]*)</td>')


def _clasificar_6k(indice_html: str, leer_doc) -> str:
    """'FS' si el 6-K trae estados financieros / resultados (≈ periódico), '' si es un comunicado suelto. Puro salvo
    `leer_doc(nombre) -> str` (el comienzo del primer EX-99). El exhibit cuenta si trae ≥2 marcas distintas."""
    filas = _RE_FILA_INDICE.findall(indice_html or "")
    if _RE_6K_FIN_IDX.search(" ".join(f"{d} {n}" for d, n, _t in filas)):
        return "FS"
    ex99 = [n for _d, n, t in filas if t.strip().upper().startswith("EX-99")]
    if ex99:
        marcas = {m.group(0).lower() for m in _RE_6K_FIN_DOC.finditer(leer_doc(ex99[0]) or "")}
        if len(marcas) >= 2:
            return "FS"
    return ""


def clase_6k(ticker: str, accession: str) -> str:
    """Clasificación de un 6-K ('FS' | ''), cacheada por accession. Lanza si EDGAR falla (el poller lo cuenta)."""
    key = f"clase_6k_v1_{accession}"
    cached = _cache_read(key)
    if cached is not None:
        return cached.get("clase", "")
    cik = get_cik(ticker)
    base = f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{accession.replace('-', '')}/"
    idx = _fetch_text(f"{base}{accession}-index.htm") or ""
    clase = _clasificar_6k(idx, lambda nombre: _fetch_text(base + nombre, max_chars=400_000))
    _cache_write(key, {"clase": clase})
    return clase


def filings_poller(ticker: str, dias: int = 7) -> list["RecentFiling"]:
    """Filings que vigila el poller (US + extranjeras). Los 6-K salen con `items='FS'` si son de resultados."""
    out = get_recent_filings(ticker, tipos=FORMS_POLLER, dias=dias)
    for f in out:
        if f.tipo == "6-K":
            try:
                f.items = clase_6k(ticker, f.accession_number)
            except Exception as e:  # noqa: BLE001
                # fail-closed POR NOMBRE, no global: un 6-K que no se pudo clasificar se trata como de resultados
                # (cierra el candado de ESE nombre). Si lanzara, el poller lo contaría como error → baja la cobertura
                # → el dead-man's-switch frenaría TODAS las compras por un documento raro. No se cachea: reintenta.
                log.warning("no pude clasificar el 6-K %s de %s (%s) → se trata como de resultados",
                            f.accession_number, ticker, e)
                f.items = "FS"
    return out


def get_recent_filings(ticker: str, tipos: tuple[str, ...] = ("10-Q", "10-K", "8-K", "4"),
                       dias: int = 90) -> list[RecentFiling]:
    """Filings recientes filtrados por tipo."""
    cik = get_cik(ticker)
    if not cik:
        return []
    sub = _get_submissions(cik)
    if not sub:
        return []
    recent = sub.get("filings", {}).get("recent", {})
    if not recent:
        return []
    forms = recent.get("form", [])
    dates = recent.get("filingDate", [])
    accns = recent.get("accessionNumber", [])
    prim_docs = recent.get("primaryDocument", [])
    items_l = recent.get("items", [])

    result: list[RecentFiling] = []
    cutoff = utcnow() - timedelta(days=dias)
    for i, form in enumerate(forms):
        if form not in tipos:
            continue
        try:
            fecha = datetime.fromisoformat(dates[i])
        except Exception:
            continue
        if fecha < cutoff:
            continue
        accn = accns[i]
        prim = prim_docs[i] if i < len(prim_docs) else ""
        accn_clean = accn.replace("-", "")
        url = f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{accn_clean}/{prim}"
        items = items_l[i] if i < len(items_l) else ""
        result.append(RecentFiling(tipo=form, fecha=fecha, accession_number=accn, primary_doc=prim,
                                   url=url, items=items))
    return result


# Códigos de transacción Form 4 que son compra/venta A MERCADO (plata propia, señal discrecional).
# Se EXCLUYE todo lo demás: A (grant/award), M (ejercicio de opción), F (retención p/ impuestos),
# G (regalo), C (conversión), X (ejercicio in-the-money)… no informan convicción del insider.
_FORM4_MERCADO = {"P": 1.0, "S": -1.0}   # P = compra abierta (+), S = venta abierta (−)


def _form4_raw_xml_url(url: str) -> str:
    """El `primaryDocument` de un Form 4 es el render XSL (HTML); el XML crudo está en la misma carpeta
    SIN el prefijo `xslF345X0N/`. Ej: `.../accn/xslF345X06/ownership.xml` → `.../accn/ownership.xml`."""
    return re.sub(r"xslF345X\d+/", "", url)


# Footnotes que delatan que un código P NO es compra a mercado sino participación en una OFERTA/colocación (PIPE,
# follow-on, registered direct). Review IA1: un insider comprando a precio de oferta es DILUCIÓN, no convicción a
# mercado — en biotech/small caps es una fuente grande de FALSOS POSITIVOS. Se excluye.
_FORM4_OFERTA = ("private placement", "placement agreement", "offering", "pipe", "registered direct",
                 "subscription agreement", "purchase agreement", "underwrit", "public offering",
                 "colocación", "oferta")


def _es_compra_en_oferta(texto: str) -> bool:
    t = (texto or "").lower()
    return any(k in t for k in _FORM4_OFERTA)


# Una compra bajo un plan 10b5-1 es PROGRAMADA (se fijó con antelación, no reacciona a información nueva) → es RUTINA,
# no convicción oportunista. Cohen-Malloy-Pomorski (2012): las compras OPORTUNISTAS (discrecionales) predicen el retorno;
# las rutinarias no. El flag está en <aff10b5One> (Form 4 post-2022) o en un footnote que menciona el plan.
_FORM4_PLANIFICADA = ("10b5-1", "10b5–1", "rule 10b5", "trading plan", "pursuant to a plan")
# Títulos que marcan C-suite (mayor señal que un director o un 10%-owner pasivo).
_FORM4_C_SUITE = ("chief exec", "ceo", "chief financ", "cfo", "president", "chief oper", "coo", "chairman", "founder")


def _es_planificada(texto: str) -> bool:
    t = (texto or "").lower()
    return any(k in t for k in _FORM4_PLANIFICADA)


def _rol_reportante(root) -> str:
    """Rol del insider (reportingOwnerRelationship) → c_suite | officer | director | ten_pct | other."""
    rel = root.find(".//reportingOwner/reportingOwnerRelationship")
    if rel is None:
        return "other"
    def _si(tag: str) -> bool:
        return (rel.findtext(tag) or "").strip().lower() in ("1", "true")
    title = (rel.findtext("officerTitle") or "").lower()
    if _si("isOfficer") and any(k in title for k in _FORM4_C_SUITE):
        return "c_suite"
    if _si("isOfficer"):
        return "officer"
    if _si("isDirector"):
        return "director"
    if _si("isTenPercentOwner"):
        return "ten_pct"
    return "other"


def _parse_form4(xml_text: str) -> list[dict]:
    """Transacciones NO derivadas A MERCADO (código P/S) de un Form 4 → [{code, usd_firmado}]. Ignora
    grants/ejercicios/tax/regalos (no son compra/venta discrecional). Review IA1: excluye las COMPRAS en OFERTA/PIPE
    (código P a precio de oferta = dilución, no convicción). `usd_firmado` > 0 compra, < 0 venta."""
    try:
        root = ET.fromstring(xml_text)
    except Exception:
        return []
    foot = {fn.get("id"): (fn.text or "") for fn in root.findall(".//footnotes/footnote")}
    rol = _rol_reportante(root)
    doc_planificada = (root.findtext(".//aff10b5One") or "").strip().lower() in ("1", "true")
    out: list[dict] = []
    for t in root.findall(".//nonDerivativeTransaction"):
        code = (t.findtext(".//transactionCoding/transactionCode") or "").strip()
        signo = _FORM4_MERCADO.get(code)
        if signo is None:
            continue
        try:
            shares = float(t.findtext(".//transactionShares/value") or 0)
            price = float(t.findtext(".//transactionPricePerShare/value") or 0)
        except (ValueError, TypeError):
            continue
        usd = shares * price
        if usd <= 0:                          # sin precio (grant embebido) o basura → no computa
            continue
        refs = [fid.get("id") for fid in t.findall(".//footnoteId")]
        notas = " ".join(foot.get(r, "") for r in refs)
        # review IA1: una COMPRA (P) cuyos footnotes hablan de oferta/placement es participación en la ampliación de
        # capital (precio de oferta), NO convicción a mercado → se excluye (en venta no aplica: la S igual informa).
        if signo > 0 and _es_compra_en_oferta(notas):
            continue
        # oportunista = discrecional (NO bajo plan 10b5-1): la que predice el retorno. Rutina = planificada.
        planificada = doc_planificada or _es_planificada(notas)
        out.append({"code": code, "usd": signo * usd, "rol": rol, "planificada": planificada})
    return out


def get_insider_activity(ticker: str, dias: int = 180, max_filings: int = 60) -> Form4Activity:
    """Form 4 real: parsea el XML de cada filing y suma compra/venta A MERCADO (código P/S) en USD.

    `net_usd` = comprado − vendido a mercado (plata propia) → insumo de Pilar 3 (Ejecución por evidencia).
    Solo P/S (compra/venta discrecional); grants, ejercicios y tax-withholding NO cuentan. Cacheado por
    (ticker, ventana) 24h — el XML de un Form 4 es inmutable, y así una re-evaluación no re-baja 60 docs.
    `max_filings` acota el costo de red (los más recientes primero)."""
    key = f"insider_{ticker.upper()}_{dias}"
    cached = _cache_read(key)
    if cached is not None:
        return Form4Activity(**cached)
    form4s = get_recent_filings(ticker, tipos=("4",), dias=dias)
    compras = ventas = oportunistas = 0.0
    txs: list[dict] = []
    compradores = 0                              # Form 4 distintos con compra NETA (cada Form 4 = un insider)
    compradores_c_suite = 0
    for f in form4s[:max_filings]:
        xml = _fetch_text(_form4_raw_xml_url(f.url))
        if not xml:
            continue
        neto_filing = 0.0
        rol_filing = "other"
        for tx in _parse_form4(xml):
            if tx["usd"] > 0:
                compras += tx["usd"]
                if not tx.get("planificada"):    # compra discrecional (no 10b5-1) = oportunista (la que predice)
                    oportunistas += tx["usd"]
            else:
                ventas += -tx["usd"]
            neto_filing += tx["usd"]
            rol_filing = tx.get("rol", "other")
            txs.append({"fecha": f.fecha.isoformat(), "code": tx["code"], "usd": round(tx["usd"], 2),
                        "rol": tx.get("rol", "other"), "planificada": bool(tx.get("planificada"))})
        if neto_filing > 0:                      # este insider terminó comprando neto en la ventana
            compradores += 1
            if rol_filing == "c_suite":
                compradores_c_suite += 1
    act = Form4Activity(ticker=ticker.upper(), compras_netas_90d=round(compras, 2),
                        ventas_ejecutivos_90d=round(ventas, 2), transacciones=txs, ventana_dias=dias,
                        compradores=compradores, compras_oportunistas_90d=round(oportunistas, 2),
                        compradores_c_suite=compradores_c_suite)
    _cache_write(key, asdict(act))
    return act


def get_shares_outstanding(ticker: str) -> float | None:
    """Último valor reportado de shares outstanding — para computar market cap."""
    f = get_financials_quarterly(ticker, periodos=1)
    return f.shares_outstanding


def get_ipo_date(ticker: str) -> datetime | None:
    """Aproxima la fecha de IPO usando el filing más antiguo en submissions.json."""
    cik = get_cik(ticker)
    if not cik:
        return None
    sub = _get_submissions(cik)
    if not sub:
        return None
    recent = sub.get("filings", {}).get("recent", {})
    files_pages = sub.get("filings", {}).get("files", []) or []
    fechas: list[datetime] = []
    for d in (recent.get("filingDate") or []):
        try:
            fechas.append(datetime.fromisoformat(d))
        except Exception:
            continue
    # Si hay páginas históricas, no se cargan acá (alcanza con la "recent" para detectar IPO < 2y).
    if not fechas:
        return None
    return min(fechas)


def count_capital_raise_filings(ticker: str, dias: int = 730) -> dict:
    """Cuenta filings S-1, S-3, 424B en los últimos N días — proxy de Capital Raise Risk.

    S-1/S-3 son shelf registrations (potencial dilución).
    424B es prospectus supplement (oferta concreta).
    """
    filings = get_recent_filings(ticker, tipos=("S-1", "S-3", "S-3ASR", "424B5", "424B3", "424B4"), dias=dias)
    s_filings = [f for f in filings if f.tipo.startswith("S-")]
    prospectus = [f for f in filings if f.tipo.startswith("424B")]
    return {
        "ticker": ticker.upper(),
        "ventana_dias": dias,
        "shelf_total": len(s_filings),
        "prospectus_total": len(prospectus),
        "ultimo_shelf_fecha": s_filings[0].fecha.isoformat() if s_filings else None,
        "ultimo_prospectus_fecha": prospectus[0].fecha.isoformat() if prospectus else None,
    }


def get_dilution_pct_3y(ticker: str) -> float | None:
    """% de dilución de shares en ~3 años. None si no hay datos suficientes.

    Lee la serie de CommonStockSharesOutstanding desde companyfacts y compara
    el valor más reciente contra uno de hace 36 meses (±6 meses tolerancia).
    """
    cik = get_cik(ticker)
    if not cik:
        return None
    facts = _get_companyfacts(cik)
    if not facts:
        return None
    candidates = (
        "CommonStockSharesOutstanding",
        "EntityCommonStockSharesOutstanding",
        "CommonStockSharesIssued",
    )
    entries: list[dict] = []
    for tag in candidates:
        e = _extract_concept(facts, tag, unit="shares")
        if e:
            entries = e
            break
    if not entries:
        return None
    # ordenar por fecha 'end' descendente
    entries_sorted = sorted(
        [x for x in entries if x.get("end") and x.get("val")],
        key=lambda x: x["end"],
        reverse=True,
    )
    if not entries_sorted:
        return None
    actual = entries_sorted[0].get("val")
    actual_fecha = datetime.fromisoformat(entries_sorted[0]["end"])
    objetivo = actual_fecha - timedelta(days=3 * 365)
    # Buscar la entrada cuya fecha esté más cerca a "hace 3 años"
    pasado_entry = min(
        entries_sorted,
        key=lambda x: abs((datetime.fromisoformat(x["end"]) - objetivo).days),
        default=None,
    )
    if not pasado_entry:
        return None
    delta_dias = abs((datetime.fromisoformat(pasado_entry["end"]) - objetivo).days)
    if delta_dias > 365:
        return None  # tolerancia de ±1 año
    pasado = pasado_entry.get("val")
    if not actual or not pasado:
        return None
    return round(((actual - pasado) / pasado) * 100.0, 2)


def get_shares_growth(ticker: str) -> dict:
    """Crecimiento REALIZADO de acciones a 12 y 24 meses (doc 31 §5, eje dilución construible hoy).

    Regla defensiva multi-clase (triangulación 2026-08): companyfacts puede traer varias entries por la
    misma fecha `end` (una por clase de acción). Para cada fecha se SUMA el conjunto de valores distintos
    del filing más reciente (accn) → total de acciones de la portada. **Sumar clases neutraliza el
    artefacto Up-C**: si Class B se convierte en A, A sube y B baja pero el TOTAL A+B queda plano (la
    conversión no es dilución económica — era el "236%/año" espurio de SMR). Cuando se detecta ≥2 clases
    simultáneas se marca `up_c_suspect` igual: no siempre companyfacts trae todas las clases, así que el
    consumidor debe anclar en burn_yield forward y tratar el número como informativo, no decisorio.

    Devuelve {g_12m, g_24m (fracción, no %), fuente, up_c_suspect, as_of} — campos None si no computable.
    """
    vacio = {"g_12m": None, "g_24m": None, "fuente": None, "up_c_suspect": False, "as_of": None}
    cik = get_cik(ticker)
    if not cik:
        return vacio
    facts = _get_companyfacts(cik)
    if not facts:
        return vacio
    raw: list[dict] = []
    fuente = None
    for tag in ("EntityCommonStockSharesOutstanding", "CommonStockSharesOutstanding", "CommonStockSharesIssued"):
        e = _extract_concept(facts, tag, unit="shares")
        if e:
            raw, fuente = e, f"dei:{tag}"
            break
    if not raw:
        return vacio
    # end -> accn -> set(vals distintos). Solo instantáneos (cover-page/balance: 'end' sin 'start').
    by_end_accn: dict[str, dict[str, set]] = {}
    for x in raw:
        if x.get("end") and x.get("val") and "start" not in x:
            by_end_accn.setdefault(x["end"], {}).setdefault(x.get("accn") or "", set()).add(x["val"])
    serie: list[tuple[str, float]] = []            # (end, total shares) una fila por fecha
    up_c = False
    for end, accns in by_end_accn.items():
        vals = accns[max(accns)]                   # el filing más reciente para esa fecha
        if len(vals) >= 2:                         # ≥2 clases simultáneas → Up-C/multi-clase
            up_c = True
        serie.append((end, float(sum(vals))))      # suma de clases = total (neutraliza B→A)
    if len(serie) < 2:
        return {**vacio, "fuente": fuente, "up_c_suspect": up_c}
    serie.sort(key=lambda p: p[0])
    as_of, actual = serie[-1]
    actual_fecha = datetime.fromisoformat(as_of)

    def _delta(dias: int) -> float | None:
        objetivo = actual_fecha - timedelta(days=dias)
        cand = min(serie, key=lambda p: abs((datetime.fromisoformat(p[0]) - objetivo).days))
        if abs((datetime.fromisoformat(cand[0]) - objetivo).days) > 75:   # tolerancia ±75d (desfasaje filing)
            return None
        base = cand[1]
        if not base or base <= 0:
            return None
        return round((actual - base) / base, 4)

    return {"g_12m": _delta(365), "g_24m": _delta(730), "fuente": fuente,
            "up_c_suspect": up_c, "as_of": as_of}


def get_related_party_pct(ticker: str) -> dict:
    """Fracción del revenue que viene de PARTE RELACIONADA — DETERMINISTA desde XBRL (sin LLM).

    Separa el caso dominante (SMR: Fluor ~92%) del inmaterial (SDGR ~0.005%, MTSI ~0.14%) que casi todo
    10-Q tiene. `RevenueFromRelatedParties` (flujo) se cuarteriza y se alinea por `end` con el revenue
    total (`_revenue_concept`). Se toma el trimestre MÁS RECIENTE con rp>0; si ese no es el último Q, la
    relación terminó (SMR: Fluor divistió) → `stale=True` (el operador ve el flag). Si no hay tag →
    pct=None (nombres text-only con related-party inmaterial → correctamente NO se excluyen).

    Devuelve {pct, rp_amount, total, xbrl, as_of, stale}. Reemplaza el hecho binario del LLM (que
    sobre-disparaba ante cualquier mención de related-party sin juzgar materialidad).
    """
    vacio = {"pct": None, "rp_amount": None, "total": None, "xbrl": False, "as_of": None, "stale": False}
    cik = get_cik(ticker)
    if not cik:
        return vacio
    facts = _get_companyfacts(cik)
    if not facts:
        return vacio
    rp_raw = _extract_concept(facts, "RevenueFromRelatedParties")
    if not rp_raw:
        return vacio                                   # sin tag XBRL → related-party inmaterial/ausente
    # Revenue total por PERÍODO EXACTO (start,end) — el numerador y el denominador deben ser el MISMO
    # período (así el ratio es correcto sea 3M/6M/FY). Es la alineación que verifican los filings.
    rev_by = {}
    for e in _revenue_concept(facts):
        if e.get("start") and e.get("end") and e.get("val"):
            rev_by[(e["start"], e["end"])] = e["val"]
    pares = []                                          # (end, rp_val, total) de períodos con rp>0 alineados
    for e in rp_raw:
        tot = rev_by.get((e.get("start"), e.get("end")))
        if e.get("val") and tot and tot > 0:
            pares.append((e["end"], e["val"], tot))
    if not pares:
        return {**vacio, "xbrl": True}
    pares.sort()
    end, rp_val, total = pares[-1]                      # el período MÁS RECIENTE con rp>0
    ult_rev = max((k[1] for k in rev_by), default=end)  # revenue más nuevo → medir antigüedad del rp
    try:
        gap = (datetime.fromisoformat(ult_rev[:10]) - datetime.fromisoformat(end[:10])).days
    except (ValueError, TypeError):
        gap = 0
    if gap > 730:                                       # rp >2 años más viejo que el revenue → histórico, ignorar
        return {**vacio, "xbrl": True, "as_of": end, "stale": True}
    return {"pct": round(rp_val / total, 4), "rp_amount": rp_val, "total": total,
            "xbrl": True, "as_of": end, "stale": gap > 100}


# ---------- Going concern (Fase 0 migración — fuga activa → CRR-crítico) ----------

# Términos que, pegados a "substantial doubt", indican que la duda fue NEGADA o
# disuelta (no hay going concern real). Filtran los falsos positivos más comunes.
# Word-boundary para no fallar cuando la negación abre la ventana (sin espacio
# previo) y para cubrir variantes (alleviate/alleviated/alleviating).
_GC_NEGACION_RE = re.compile(
    r"\b(no|not|without|any|no longer|"
    r"alleviat\w*|eliminat\w*|mitigat\w*|removed|relieved|resolved)\b",
    re.IGNORECASE,
)


def _scan_going_concern(text: str | None) -> tuple[bool, str | None]:
    """Detecta lenguaje afirmativo de going concern (ASC 205-40) en un filing.

    Función pura y testeable. La firma dura es la coexistencia de "substantial
    doubt" y "going concern" en proximidad, descartando las formas negadas
    ("no substantial doubt … going concern", "plans alleviate the substantial
    doubt"). Conservadora a propósito: un falso positivo fuerza CRR-crítico
    (→ Eliminada), así que prioriza precisión sobre recall.

    Devuelve (detectado, snippet_evidencia).
    """
    if not text:
        return False, None
    clean = re.sub(r"<[^>]+>", " ", text)        # tags HTML
    clean = re.sub(r"&#?\w+;", " ", clean)        # entidades HTML
    clean = re.sub(r"\s+", " ", clean).strip()
    if not clean:
        return False, None

    for m in re.finditer(r"substantial doubt", clean, re.IGNORECASE):
        start, end = m.start(), m.end()
        # Proximidad: "going concern" hasta 200 chars antes o después.
        around = clean[max(0, start - 200):end + 200].lower()
        if "going concern" not in around:
            continue
        # Guarda de negación: 45 chars antes de "substantial doubt".
        pre = clean[max(0, start - 45):start]
        if _GC_NEGACION_RE.search(pre):
            continue
        snippet = clean[max(0, start - 70):end + 130].strip()
        return True, snippet
    return False, None


def detect_going_concern(ticker: str) -> dict:
    """Busca going concern afirmativo en el último 10-K del ticker.

    Resultado cacheado por accession number (un filing es inmutable). Nunca
    raisea: si EDGAR no responde devuelve detected=False, igual que el resto
    del módulo.

    Devuelve {detected, evidencia, filing_url, filing_fecha}.
    """
    result = {"detected": False, "evidencia": None, "filing_url": None, "filing_fecha": None}
    try:
        filings = get_recent_filings(ticker, tipos=("10-K", "10-K/A"), dias=420)
        if not filings:
            return result
        latest = max(filings, key=lambda f: f.fecha)
        cache_key = f"going_concern_{latest.accession_number}"
        cached = _cache_read(cache_key)
        if cached is not None:
            return cached

        result["filing_url"] = latest.url
        result["filing_fecha"] = latest.fecha.isoformat()
        text = _fetch_text(latest.url)
        detected, snippet = _scan_going_concern(text)
        if detected:
            result["detected"] = True
            result["evidencia"] = (
                f"going concern en {latest.tipo} ({latest.fecha.date()}): \"…{snippet}…\""
            )
        _cache_write(cache_key, result)
    except Exception as e:  # noqa: BLE001
        log.warning("detect_going_concern(%s) falló: %s", ticker, e)
    return result


def ping() -> bool:
    """Healthcheck: verifica que el mapa de tickers se puede cargar."""
    try:
        m = _load_ticker_map()
        return bool(m) and len(m) > 1000
    except Exception:
        return False
