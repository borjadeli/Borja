"""Señal de ACTIVISMO / smart money institucional (Fase discovery — doc 90 §5).

Un SC 13D se filea cuando un inversor cruza el 5% de una empresa CON intención activista (influir en la gestión) — en
~10 días del cruce. Es smart money TEMPRANO y DURO: alguien con convicción tomó una posición grande y lo dice. Más
rápido que el 13F (45d de lag, pasivo) y más fuerte que el consenso de la web.

El SC 13D ya se baja en el barrido del universo pero NADIE lo usaba (el score no lo miraba, el event_monitor no lo
clasificaba). Acá se convierte en una señal del discovery: un nombre con un SC 13D FRESCO sube como candidato a deep
(bonus al score). El SC 13G (pasivo, sin intención activista) es señal más débil → bonus menor. Determinista, $0 de LLM
(solo red; la PRESENCIA + frescura del filing es la señal, sin parsear el contenido). El QUIÉN (qué activista, su track
record) es un refinamiento posterior — requiere parsear el 13D o cruzar con un roster.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import date

_FRESCO_DIAS = 90                 # un 13D de los últimos ~3 meses sigue siendo material
_BONUS_13D = 0.10                 # activista (intención de influir) — señal fuerte
_BONUS_13D_A = 0.06              # enmienda (sube/baja participación) — menos nuevo
_BONUS_13G = 0.04               # pasivo (>5% sin activismo, cruce NUEVO) — señal débil
_BONUS_13G_A = 0.02             # enmienda pasiva (no es cruce nuevo del 5%) — señal muy débil

# Gestores puramente PASIVOS (index/ETF): un 13G suyo es mecánico (cruzan el 5% por TAMAÑO, no por convicción) → ruido.
# IA2: excluir gestores pasivos puros del 13G. Se aplica si el filing trae el nombre del filer (`.titular`/`.filer`);
# si no viene, no se puede filtrar (RecentFiling no lo trae hoy — requiere parsear el header del 13G).
_GESTORES_PASIVOS = ("blackrock", "vanguard", "state street", "ssga", "fmr ", "fidelity", "geode",
                     "dimensional fund", "northern trust", "charles schwab", "invesco", "ishares")


def _es_gestor_pasivo(nombre: str) -> bool:
    n = (nombre or "").lower()
    return bool(n) and any(k in n for k in _GESTORES_PASIVOS)


@dataclass
class SenalActivismo:
    clase: str                   # ACTIVISTA | ENMIENDA | PASIVO | PASIVO_ENMIENDA
    tipo_filing: str
    dias_desde: int
    bonus: float
    nota: str


# EDGAR etiqueta estos filings de DOS formas: "SC 13G/A" (histórico) y "SCHEDULE 13G/A" (desde ~2025). Hay que pedir
# y clasificar AMBAS — si no, se MUTEAN los filings frescos (los recientes vienen como "SCHEDULE ..."), que son justo
# los que la señal mira. Bug cazado al verificar contra EDGAR real (MP: los 13G de 2026 son todos "SCHEDULE 13G/A").
_TIPOS_EDGAR_13 = ("SC 13D", "SC 13D/A", "SC 13G", "SC 13G/A",
                   "SCHEDULE 13D", "SCHEDULE 13D/A", "SCHEDULE 13G", "SCHEDULE 13G/A")


def _tipo_a_clase(tipo: str) -> tuple[str, float] | None:
    t = (tipo or "").upper().replace(" ", "").replace("SCHEDULE", "SC")   # "SCHEDULE 13G/A" → "SC13G/A"
    if t.startswith("SC13D/A"):
        return "ENMIENDA", _BONUS_13D_A
    if t.startswith("SC13D"):
        return "ACTIVISTA", _BONUS_13D
    if t.startswith("SC13G/A"):          # enmienda pasiva: no es un cruce nuevo del 5% → señal muy débil
        return "PASIVO_ENMIENDA", _BONUS_13G_A
    if t.startswith("SC13G"):
        return "PASIVO", _BONUS_13G
    return None


def clasificar_activismo(filings, *, hoy: date | None = None, frescos_dias: int = _FRESCO_DIAS) -> SenalActivismo | None:
    """Del conjunto de filings de un nombre, toma el SC 13D/G FRESCO más RELEVANTE (activista > enmienda > pasivo) y
    lo clasifica. `filings` = lista con `.tipo` y `.fecha` (RecentFiling). Un 13G de un gestor PASIVO conocido
    (index/ETF) se ignora si el filing trae el nombre del filer. None si no hay 13D/G fresco. $0."""
    hoy = hoy or date.today()
    mejor: SenalActivismo | None = None
    for f in (filings or []):
        cl = _tipo_a_clase(getattr(f, "tipo", ""))
        if cl is None:
            continue
        clase, bonus = cl
        # un 13G/13G/A de un gestor pasivo puro (BlackRock/Vanguard/…) es ruido mecánico → se descarta (si hay nombre).
        if clase in ("PASIVO", "PASIVO_ENMIENDA"):
            titular = getattr(f, "titular", None) or getattr(f, "filer", None) or ""
            if _es_gestor_pasivo(titular):
                continue
        fecha = getattr(f, "fecha", None)
        try:
            d = fecha.date() if hasattr(fecha, "date") else date.fromisoformat(str(fecha)[:10])
        except Exception:  # noqa: BLE001
            continue
        dias = (hoy - d).days
        if dias < 0 or dias > frescos_dias:
            continue
        s = SenalActivismo(clase=clase, tipo_filing=getattr(f, "tipo", ""), dias_desde=dias, bonus=bonus,
                           nota=f"{clase.lower()} {getattr(f, 'tipo', '')} hace {dias}d (>5% declarado)")
        if mejor is None or s.bonus > mejor.bonus:
            mejor = s
    return mejor


def detectar_activismo_universo(tickers, *, filings_fn=None, hoy: date | None = None) -> dict[str, SenalActivismo]:
    """Para cada ticker, baja los SC 13D/G (red) y clasifica. `filings_fn(ticker)->[RecentFiling]` inyectable (tests).
    Best-effort. Devuelve solo los que tienen un 13D/G fresco."""
    if filings_fn is None:
        from backend.services.edgar import get_recent_filings
        filings_fn = lambda tk: get_recent_filings(tk, tipos=_TIPOS_EDGAR_13, dias=_FRESCO_DIAS + 10)  # noqa: E731
    out: dict[str, SenalActivismo] = {}
    for tk in tickers:
        try:
            s = clasificar_activismo(filings_fn(tk), hoy=hoy)
        except Exception:  # noqa: BLE001 — un nombre que falla no frena el barrido
            continue
        if s is not None:
            out[tk.upper()] = s
    return out
