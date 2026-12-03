"""Serie de precios ajustados — UNA fuente para el NAV (Bloque 1, spec IA-2 A.1).

Captura diaria forward (close + split/dividendo + `capturado_en`), porque no hay una fuente PIT limpia
(yfinance ajusta retroactivo). `precio_mas_cercano` permite reconstruir el NAV de una fecha sin dato exacto
usando el último cierre conocido ≤ esa fecha (no look-ahead). Puro/inyectable: el fetch real es un wrapper aparte.
"""
from __future__ import annotations

from datetime import date, datetime

from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.ledger.models import NxPrecioAjustado


def capturar(session: Session, ticker: str, fecha: date, cierre_ajustado: float, *,
             factor_split: float = 1.0, dividendo: float = 0.0, fuente: str | None = None,
             capturado_en: datetime | None = None) -> NxPrecioAjustado:
    """Upsert idempotente por (ticker, fecha): si ya hay, actualiza; si no, inserta. No commitea."""
    tk = ticker.upper()
    row = session.execute(
        select(NxPrecioAjustado).where(NxPrecioAjustado.ticker == tk, NxPrecioAjustado.fecha == fecha)
    ).scalars().first()
    if row is None:
        row = NxPrecioAjustado(ticker=tk, fecha=fecha)
        session.add(row)
    row.cierre_ajustado = float(cierre_ajustado)
    row.factor_split = float(factor_split)
    row.dividendo = float(dividendo)
    row.fuente = fuente
    row.capturado_en = capturado_en or datetime.utcnow()
    session.flush()
    return row


def precio(session: Session, ticker: str, fecha: date) -> float | None:
    """Precio ajustado EXACTO de (ticker, fecha), o None."""
    row = session.execute(
        select(NxPrecioAjustado.cierre_ajustado)
        .where(NxPrecioAjustado.ticker == ticker.upper(), NxPrecioAjustado.fecha == fecha)
    ).first()
    return row[0] if row else None


def precio_mas_cercano(session: Session, ticker: str, fecha: date) -> float | None:
    """Último cierre conocido ≤ `fecha` (sin look-ahead). Para valuar una posición un día sin print propio."""
    row = session.execute(
        select(NxPrecioAjustado.cierre_ajustado)
        .where(NxPrecioAjustado.ticker == ticker.upper(), NxPrecioAjustado.fecha <= fecha)
        .order_by(NxPrecioAjustado.fecha.desc())
    ).first()
    return row[0] if row else None


def serie(session: Session, ticker: str) -> dict[date, float]:
    """{fecha: cierre_ajustado} de un ticker, ordenada."""
    rows = session.execute(
        select(NxPrecioAjustado.fecha, NxPrecioAjustado.cierre_ajustado)
        .where(NxPrecioAjustado.ticker == ticker.upper())
        .order_by(NxPrecioAjustado.fecha)
    ).all()
    return {f: p for f, p in rows}


def capturar_dia(session: Session, fecha: date, precios: dict[str, float], *,
                 splits: dict[str, float] | None = None, dividendos: dict[str, float] | None = None,
                 fuente: str = "feed") -> int:
    """Captura forward del día para un set de tickers (precios ya en USD). Devuelve cuántos guardó."""
    splits = splits or {}
    dividendos = dividendos or {}
    n = 0
    for tk, px in precios.items():
        if px and px > 0:
            capturar(session, tk, fecha, px, factor_split=splits.get(tk.upper(), 1.0),
                     dividendo=dividendos.get(tk.upper(), 0.0), fuente=fuente)
            n += 1
    return n
