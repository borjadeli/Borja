"""Señal de INSIDERS (smart money, Fase discovery — doc 90 §5 'cambiar la fuente de señal').

El pipeline v2 IGNORABA la compra/venta de insiders (el parser `get_insider_activity` existía pero solo lo usaba el
ranking v1 NEUTRALIZADO). La compra de insiders a MERCADO es la señal de smart money más TEMPRANA (el ejecutivo compra
su propia acción y lo filea en ~2 días, antes de que la web lo discuta) — a diferencia de 13F (45d de lag) o las tesis
en X (a menudo ya consenso). Acá se convierte en una señal del discovery: un nombre con compra de insiders AGRUPADA
(varios ejecutivos = cluster) sube como candidato a deep y entra como contexto del Analista.

Qué es señal y qué NO (evidencia):
- La VENTA de insiders es RUIDO (venden por diversificación, impuestos, liquidez) → NO penaliza, solo informa.
- La COMPRA a mercado (código P) es la señal; más fuerte si es CLUSTER (varios insiders) y de MONTO material.
- Grants/ejercicios/tax ya se excluyen en el parser (solo P/S). Determinista, $0 (la red la hace el caller).
"""
from __future__ import annotations

from dataclasses import dataclass

# Umbrales (versionados). Monto en USD de compra NETA a mercado en la ventana; `compradores` = Form 4 distintos.
_MIN_COMPRA_USD = 100_000.0        # piso de materialidad (por debajo = ruido de un director chico)
_CLUSTER_MIN = 2                   # ≥2 insiders comprando = cluster (la señal fuerte, no un solo nombre)
_FUERTE_USD = 500_000.0

# bonus aditivo al score de oportunidad (mismo patrón que el bonus de contratos; NUNCA multiplica el size)
_BONUS = {"COMPRA_FUERTE": 0.15, "COMPRA": 0.08, "NEUTRAL": 0.0, "VENTA": 0.0}


@dataclass
class SenalInsider:
    clase: str                     # COMPRA_FUERTE | COMPRA | NEUTRAL | VENTA
    net_usd: float
    compradores: int
    bonus: float
    nota: str


def clasificar_insider(*, net_usd: float, compradores: int, compras_usd: float | None = None) -> SenalInsider:
    """Clasifica la actividad de insiders. `net_usd` = compras − ventas a mercado; `compradores` = Form 4 distintos con
    compra neta (cluster); `compras_usd` = compras brutas (si se pasa, se usa para la materialidad en vez del neto)."""
    compra_ref = compras_usd if compras_usd is not None else net_usd
    if net_usd <= -_MIN_COMPRA_USD:
        clase = "VENTA"                               # venta neta material → NO penaliza (ruido), solo se informa
        nota = f"venta neta de insiders ${abs(net_usd):,.0f} (ruido: no penaliza)"
    elif compra_ref >= _FUERTE_USD and compradores >= _CLUSTER_MIN:
        clase = "COMPRA_FUERTE"                       # cluster + monto fuerte = la mejor señal temprana
        nota = f"CLUSTER de insiders: {compradores} compraron ${compra_ref:,.0f} a mercado"
    elif compra_ref >= _MIN_COMPRA_USD and compradores >= 1:
        clase = "COMPRA"
        nota = f"{compradores} insider(s) compraron ${compra_ref:,.0f} a mercado"
    else:
        clase = "NEUTRAL"
        nota = "sin compra de insiders material"
    return SenalInsider(clase=clase, net_usd=net_usd, compradores=compradores, bonus=_BONUS[clase], nota=nota)


def senal_desde_activity(activity) -> SenalInsider:
    """Desde un `Form4Activity` (edgar.get_insider_activity) → SenalInsider."""
    return clasificar_insider(net_usd=float(getattr(activity, "net_usd", 0.0) or 0.0),
                              compradores=int(getattr(activity, "compradores", 0) or 0),
                              compras_usd=float(getattr(activity, "compras_netas_90d", 0.0) or 0.0))


def detectar_insiders_universo(tickers, *, fetch_fn=None, dias: int = 180) -> dict[str, SenalInsider]:
    """Para cada ticker, baja el Form 4 (red) y clasifica. `fetch_fn(ticker, dias)->Form4Activity` inyectable (tests).
    Best-effort: un nombre que falla queda fuera. Devuelve solo los que dieron señal (COMPRA/COMPRA_FUERTE)."""
    if fetch_fn is None:
        from backend.services.edgar import get_insider_activity as fetch_fn   # noqa: N806
    out: dict[str, SenalInsider] = {}
    for tk in tickers:
        try:
            s = senal_desde_activity(fetch_fn(tk, dias=dias))
        except Exception:  # noqa: BLE001 — un nombre sin Form 4 / que falla no frena el barrido
            continue
        if s.clase in ("COMPRA", "COMPRA_FUERTE"):
            out[tk.upper()] = s
    return out
