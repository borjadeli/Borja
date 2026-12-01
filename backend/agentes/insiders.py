"""Señal de INSIDERS (smart money, Fase discovery — doc 90 §5 'cambiar la fuente de señal').

El pipeline v2 IGNORABA la compra/venta de insiders (el parser `get_insider_activity` existía pero solo lo usaba el
ranking v1 NEUTRALIZADO). La compra de insiders a MERCADO es la señal de smart money más TEMPRANA (el ejecutivo compra
su propia acción y lo filea en ~2 días, antes de que la web lo discuta) — a diferencia de 13F (45d de lag) o las tesis
en X (a menudo ya consenso). Acá se convierte en una señal del discovery: un nombre con compra de insiders AGRUPADA
(varios ejecutivos = cluster) sube como candidato a deep y entra como contexto del Analista.

Qué es señal y qué NO (evidencia):
- La VENTA de insiders es RUIDO (venden por diversificación, impuestos, liquidez) → NO penaliza, solo informa.
- La COMPRA a mercado (código P) es la señal; más fuerte si es CLUSTER (varios insiders) y de MONTO material.
- La compra OPORTUNISTA (discrecional) predice el retorno; la RUTINARIA (plan 10b5-1 programado) NO
  (Cohen-Malloy-Pomorski 2012) → la señal fuerte exige compra oportunista, no solo monto.
- El ROL pondera: una compra del CEO/CFO (C-suite) pesa más que la de un director o un 10%-owner pasivo.
- Grants/ejercicios/tax y las compras en OFERTA/PIPE ya se excluyen en el parser. Determinista, $0 (red = caller).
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
    c_suite: int = 0               # de los compradores, cuántos C-suite (CEO/CFO/Pres/COO)


def clasificar_insider(*, net_usd: float, compradores: int, compras_usd: float | None = None,
                       oportunista_usd: float | None = None, c_suite: int = 0) -> SenalInsider:
    """Clasifica la actividad de insiders. `net_usd` = compras − ventas a mercado; `compradores` = Form 4 distintos con
    compra neta (cluster); `compras_usd` = compras brutas (materialidad). `oportunista_usd` = compra discrecional (no
    10b5-1) — es la que habilita la señal FUERTE; si es None se asume todo oportunista (compat). `c_suite` = cuántos
    compradores son CEO/CFO/Pres/COO (rol de mayor señal)."""
    compra_ref = compras_usd if compras_usd is not None else net_usd
    # la materialidad para la señal FUERTE se mide sobre la compra OPORTUNISTA (la que predice), no la bruta.
    opp = oportunista_usd if oportunista_usd is not None else compra_ref
    sufijo_rol = f" ({c_suite} C-suite)" if c_suite else ""
    # contexto: si hubo ventas concurrentes (neto negativo pese a comprar), se INFORMA pero NO borra la señal de compra
    # — la venta es ruido (impuestos/diversificación/10b5-1), la compra oportunista es la señal (Cohen-Malloy-Pomorski).
    ctx_venta = f" [hubo ventas: neto ${net_usd:,.0f}]" if net_usd < 0 and compra_ref >= _MIN_COMPRA_USD else ""
    # La COMPRA se evalúa PRIMERO y sobre las compras (no el neto): una venta concurrente no debe tapar un cluster.
    if opp >= _FUERTE_USD and compradores >= _CLUSTER_MIN:
        clase = "COMPRA_FUERTE"                       # cluster + monto OPORTUNISTA fuerte = la mejor señal temprana
        nota = f"CLUSTER oportunista: {compradores} insiders compraron ${opp:,.0f} discrecional{sufijo_rol}{ctx_venta}"
    elif compra_ref >= _MIN_COMPRA_USD and compradores >= 1:
        clase = "COMPRA"                              # compra material, pero sin cluster oportunista fuerte
        rutina = "" if opp >= _MIN_COMPRA_USD else " (mayormente programada 10b5-1)"
        nota = f"{compradores} insider(s) compraron ${compra_ref:,.0f} a mercado{sufijo_rol}{rutina}{ctx_venta}"
    elif net_usd <= -_MIN_COMPRA_USD:
        clase = "VENTA"                               # solo ventas (sin cluster de compra) → NO penaliza, se informa
        nota = f"venta neta de insiders ${abs(net_usd):,.0f} (ruido: no penaliza)"
    else:
        clase = "NEUTRAL"
        nota = "sin compra de insiders material"
    return SenalInsider(clase=clase, net_usd=net_usd, compradores=compradores, bonus=_BONUS[clase], nota=nota,
                        c_suite=c_suite)


def senal_desde_activity(activity) -> SenalInsider:
    """Desde un `Form4Activity` (edgar.get_insider_activity) → SenalInsider."""
    return clasificar_insider(net_usd=float(getattr(activity, "net_usd", 0.0) or 0.0),
                              compradores=int(getattr(activity, "compradores", 0) or 0),
                              compras_usd=float(getattr(activity, "compras_netas_90d", 0.0) or 0.0),
                              oportunista_usd=(float(activity.compras_oportunistas_90d)
                                               if getattr(activity, "compras_oportunistas_90d", None) is not None
                                               else None),
                              c_suite=int(getattr(activity, "compradores_c_suite", 0) or 0))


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
