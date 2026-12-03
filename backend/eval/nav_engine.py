"""Motor ÚNICO de NAV y métricas del libro fiel v2 (Bloque 1 — spec IA-2 A.1/A.3).

UNA sola función calcula la performance del `pm`: lee la curva de NAV FIEL de `nx_snapshot` (poblada a diario
por `job_paper_v2_snapshot`) y deriva las métricas estándar. `performance.md`, el dashboard y la comparación con
los controles llaman acá — se termina la divergencia 2x (índice weight-based vs ledger fiel).

Decisión del operador (2026-12-03): la caja NO rinde (rendirle sería inventar retorno; si querés rendimiento es
una decisión de inversión y aparece como posición). El TWR ajusta por flujos externos (depósitos/retiros), no por
el valor de la caja ociosa.
"""
from __future__ import annotations

from dataclasses import dataclass, field

from datetime import date

from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.ledger import core
from backend.ledger.models import NxCashMovimiento, NxCorporateAction, NxSnapshot


@dataclass
class PuntoCurva:
    fecha: str                    # ISO
    equity: float
    caja: float
    valor_posiciones: float
    exposicion: float             # valor_posiciones / equity (0 si equity<=0)
    flujo_externo: float          # depósitos/retiros de ESA fecha (para el TWR)


def curva_fiel(session: Session) -> list[PuntoCurva]:
    """Serie diaria del NAV fiel desde nx_snapshot, con el flujo externo de cada fecha (para TWR correcto)."""
    snaps = list(session.execute(select(NxSnapshot).order_by(NxSnapshot.fecha)).scalars())
    flujo_por_fecha: dict = {}
    for m in session.execute(select(NxCashMovimiento)).scalars():
        if "deposito" in m.tipo or "retiro" in m.tipo:
            flujo_por_fecha[m.fecha] = flujo_por_fecha.get(m.fecha, 0.0) + m.monto
    out: list[PuntoCurva] = []
    for s in snaps:
        eq = s.equity or 0.0
        vp = s.valor_posiciones or 0.0
        out.append(PuntoCurva(fecha=s.fecha.isoformat(), equity=eq, caja=s.caja or 0.0,
                              valor_posiciones=vp, exposicion=(vp / eq if eq > 0 else 0.0),
                              flujo_externo=flujo_por_fecha.get(s.fecha, 0.0)))
    return out


@dataclass
class Metricas:
    retorno_total: float | None            # TWR acumulado (None si <2 puntos)
    exposicion_media: float
    retorno_invertido: float | None        # TWR de la parte invertida (retorno diario ÷ exposición previa)
    drawdown_max: float                    # sobre el NAV total (<=0)
    n_puntos: int
    twr_diario: list[float] = field(default_factory=list)


def metricas(curva: list[PuntoCurva]) -> Metricas:
    """TWR diario encadenado ajustando por flujos externos: r_t = (equity_t − flujo_t)/equity_{t-1} − 1.
    `retorno_invertido` divide el retorno del día por la exposición del día anterior (mide la selección, no la caja)."""
    if len(curva) < 2:
        exp0 = curva[0].exposicion if curva else 0.0
        return Metricas(retorno_total=None, exposicion_media=exp0, retorno_invertido=None,
                        drawdown_max=0.0, n_puntos=len(curva))
    twr_d: list[float] = []
    inv_d: list[float] = []
    for prev, cur in zip(curva, curva[1:]):
        if prev.equity <= 0:
            twr_d.append(0.0); inv_d.append(0.0); continue
        r = (cur.equity - cur.flujo_externo) / prev.equity - 1.0
        twr_d.append(r)
        inv_d.append(r / prev.exposicion if prev.exposicion > 1e-9 else 0.0)
    acum = 1.0
    for r in twr_d:
        acum *= (1.0 + r)
    inv_acum = 1.0
    for r in inv_d:
        inv_acum *= (1.0 + r)
    # drawdown sobre el NAV (equity) total
    pico = curva[0].equity
    dd = 0.0
    for p in curva:
        pico = max(pico, p.equity)
        if pico > 0:
            dd = min(dd, p.equity / pico - 1.0)
    return Metricas(retorno_total=round(acum - 1.0, 6),
                    exposicion_media=round(sum(p.exposicion for p in curva) / len(curva), 6),
                    retorno_invertido=round(inv_acum - 1.0, 6),
                    drawdown_max=round(dd, 6), n_puntos=len(curva), twr_diario=twr_d)


def reconstruir_curva(session: Session, fechas: list[date], precio_fn) -> list[PuntoCurva]:
    """Reconstruye la curva de NAV FIEL para `fechas` desde los fills + `precio_fn(ticker, fecha) -> precio|None`.
    NO usa nx_snapshot → sirve para reconstruir un período histórico (resuelve la divergencia 2x con números
    reales, el test de IA-1 'reconstruir el NAV sin usar el de BORJA'). Un ticker sin precio esa fecha se asume
    al último conocido (lo resuelve el precio_fn, p.ej. `precios_ajustados.precio_mas_cercano`)."""
    flujo_por_fecha: dict = {}
    for m in session.execute(select(NxCashMovimiento)).scalars():
        if "deposito" in m.tipo or "retiro" in m.tipo:
            flujo_por_fecha[m.fecha] = flujo_por_fecha.get(m.fecha, 0.0) + m.monto
    out: list[PuntoCurva] = []
    for f in sorted(fechas):
        posiciones = core.proyectar(session, {}, hasta=f)["posiciones"]
        precios = {tk: p for tk in posiciones if (p := precio_fn(tk, f))}
        est = core.proyectar(session, precios, hasta=f)
        eq, vp = est["equity"], est["valor_posiciones"]
        out.append(PuntoCurva(fecha=f.isoformat(), equity=eq, caja=est["caja"], valor_posiciones=vp,
                              exposicion=(vp / eq if eq > 0 else 0.0),
                              flujo_externo=flujo_por_fecha.get(f, 0.0)))
    return out


@dataclass
class MovimientoAnomalo:
    ticker: str
    fecha: str
    retorno: float                # retorno diario (fracción)
    tiene_corporate_action: bool


def movimientos_anomalos(session: Session, fechas: list[date], precio_fn,
                         *, umbral: float = 0.40) -> list[MovimientoAnomalo]:
    """I6 (spec IA-2 A.1): un retorno diario |>umbral| SIN corporate action registrada ese día va a CUARENTENA
    con alerta — NO se descarta en silencio (el band-aid del índice sombra descartaba la pata y perdía el retorno;
    acá se DETECTA y se reporta). `precio_fn(ticker, fecha) -> precio|None`. Solo tickers con posición ese día."""
    cas: set[tuple[str, date]] = {
        (c.ticker.upper(), c.fecha) for c in session.execute(select(NxCorporateAction)).scalars()}
    out: list[MovimientoAnomalo] = []
    fechas = sorted(fechas)
    for prev, cur in zip(fechas, fechas[1:]):
        posiciones = core.proyectar(session, {}, hasta=cur)["posiciones"]
        for tk in posiciones:
            p0, p1 = precio_fn(tk, prev), precio_fn(tk, cur)
            if p0 and p1 and p0 > 0:
                r = p1 / p0 - 1.0
                if abs(r) > umbral:
                    tiene_ca = (tk.upper(), cur) in cas
                    out.append(MovimientoAnomalo(ticker=tk, fecha=cur.isoformat(), retorno=round(r, 4),
                                                 tiene_corporate_action=tiene_ca))
    return out


def performance_pm(session: Session) -> dict:
    """Payload único de performance del `pm` (lo consume performance.md / dashboard / comparación)."""
    curva = curva_fiel(session)
    m = metricas(curva)
    return {"curva": curva, "metricas": m}
