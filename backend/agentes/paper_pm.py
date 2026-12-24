"""Paper nuevo v2 (Fase 4, doc 55 §1.5) — ejecuta una decisión del PM contra el ledger fiel.

Opera desde `ResultadoDecision` (del orquestador de decisión): traduce `pesos_finales` (fracciones objetivo
de cartera, ya pasadas por el gate del IPS) a **acciones enteras** y emite fills al ledger fiel
(`backend.ledger.core`, append-only, con proyección + P&L + reconciliación). Reemplaza al `paper_trader` v3
(mérito/sizing_final/selector/challenger), que queda congelado hasta su archivado físico.

Reglas:
- `equity` y las posiciones actuales salen del propio ledger (proyección point-in-time con `precios`).
- objetivo por nombre = `peso_final × equity` → `shares = floor(valor / precio)` (acciones enteras).
- un nombre en cartera que NO está en `pesos_finales` → se vende entero (el PM lo sacó).
- **ventas primero** (liberan caja), después compras acotadas por la caja disponible (no sobre-gira).
- **demoradas**: un aumento demorado 1 ciclo por el auditor NO se ejecuta (se mantiene el nombre como está).
- `no_action` (violación agregada) → no se ejecuta nada.

Puro sobre una `Session` inyectada (SQLite in-memory en tests), igual que `ledger.core`.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field
from datetime import date

from sqlalchemy.orm import Session

from backend.agentes.orquestador_decision import ResultadoDecision
from backend.ledger import core


@dataclass
class _Orden:
    ticker: str
    lado: str          # buy | sell
    shares: int
    precio: float


def _shares_objetivo(peso: float, equity: float, precio: float, tol: float = 1e-6) -> int:
    """Acciones enteras para un peso objetivo = floor(peso·equity/precio), pero SNAP al entero más cercano
    cuando el valor cae a ~`tol` de un entero. Un "mantener" llega acá como peso_actual = shares·precio/equity;
    el roundtrip peso→shares es floor(shares·precio/equity · equity/precio), que en flotante da p.ej. 45.9999…
    (error ~7e-15) → floor lo shaveaba a 45 → venta espuria de 1 acción cada corrida. El snap devuelve 46 sin
    romper un objetivo genuinamente fraccionario (46.8 → 46)."""
    x = peso * equity / precio
    r = round(x)
    return int(r) if abs(x - r) <= tol * max(1.0, abs(r)) else int(math.floor(x))


_TOL_REDONDEO = 0.005                 # 0,5% del NAV


@dataclass
class ResultadoPaper:
    fills: list[dict] = field(default_factory=list)       # {ticker, lado, shares, precio}
    demoradas: list[str] = field(default_factory=list)    # aumentos no ejecutados (demora 1 ciclo)
    sin_precio: list[str] = field(default_factory=list)   # nombres objetivo sin precio → no operados
    # auditoría corrida C (24-12): CSU.TO autorizado 11% quedaba en 9,5% (1 acción ≈ 1,9% del NAV, floor) sin que
    # nadie se lo dijera al PM. Aviso cuando el peso ejecutable queda a ≥0,5% del NAV de lo autorizado.
    redondeos: list[str] = field(default_factory=list)
    nota: str | None = None


def ejecutar(session: Session, resultado: ResultadoDecision, *, precios: dict[str, float],
             fecha_fill: date | None = None, comision: float = 0.0,
             input_hash: str | None = None,
             decision_ids: dict[str, str] | None = None,
             precios_meta: dict[str, dict] | None = None) -> ResultadoPaper:
    fecha_fill = fecha_fill or date.today()
    precios = {t.upper(): float(p) for t, p in precios.items() if p and math.isfinite(p) and p > 0}
    demoradas = {t.upper() for t in resultado.demoradas}

    # Se ejecuta SIEMPRE hacia `pesos_finales` (ya pasó el gate: las reducciones quedan aunque los aumentos
    # se hayan caído por violación agregada; `no_action` es informativo, no bloquea las ventas).
    est = core.proyectar(session, precios)
    equity = est["equity"]
    if equity <= 0:
        return ResultadoPaper(nota="equity <= 0 (falta depósito inicial) — no se opera")
    shares_actuales = {t: int(round(p.shares)) for t, p in est["posiciones"].items()}

    objetivo = {t.upper(): w for t, w in resultado.pesos_finales.items()}
    nombres = set(objetivo) | set(shares_actuales)

    res = ResultadoPaper()
    ordenes: list[_Orden] = []
    for tk in sorted(nombres):
        peso = objetivo.get(tk, 0.0)                      # no mencionado → objetivo 0 (venta)
        actual = shares_actuales.get(tk, 0)
        if tk not in precios:
            # sin precio NO se toca — ni comprar (no se dimensiona) ni vender (una tenencia que no se puede
            # valuar no se liquida a 0; se deja y se rebalancea cuando haya precio). Antes solo cubría la
            # compra (peso>0) → una posición tenida sin precio generaba una venta a precio 0 → fill inválido.
            res.sin_precio.append(tk)
            continue
        precio = precios.get(tk, 0.0)
        objetivo_shares = _shares_objetivo(peso, equity, precio) if peso > 0 and precio > 0 else 0

        # demora: un aumento demorado por el Auditor se MANTIENE COMO ESTÁ — ni se agranda NI se vende.
        # (bug 2026-12-03) el guard anterior solo cubría objetivo>actual; si el nombre demorado quedaba FUERA de
        # pesos_finales (objetivo 0 < actual), caía a la venta → liquidaba una tenencia por demorar su aumento
        # (caso ICHR/SANM: compradas en un ciclo, vendidas enteras al siguiente al bloquearse el aumento).
        if tk in demoradas:
            if objetivo_shares != actual:
                res.demoradas.append(tk)
            continue

        delta = objetivo_shares - actual
        w_exec = objetivo_shares * precio / equity
        if peso > 0 and abs(w_exec - peso) >= _TOL_REDONDEO:
            res.redondeos.append(f"{tk}: autorizado {peso:.1%}, queda {w_exec:.1%} por acciones enteras (1 acción = "
                                 f"{precio / equity:.1%} del NAV) — si querés otro peso, elegí uno que se pueda ejecutar")
        if delta > 0:
            ordenes.append(_Orden(tk, "buy", delta, precio))
        elif delta < 0:
            ordenes.append(_Orden(tk, "sell", -delta, precio))

    # Ventas primero (liberan caja), después compras acotadas por la caja disponible.
    ordenes.sort(key=lambda o: 0 if o.lado == "sell" else 1)
    caja = est["caja"]
    for o in ordenes:
        if o.lado == "sell":
            caja += o.shares * o.precio - comision
        else:
            costo = o.shares * o.precio + comision
            if costo > caja + 1e-9:                        # recorta la compra a lo que alcanza la caja
                asequibles = int(math.floor((caja - comision) / o.precio)) if o.precio > 0 else 0
                if asequibles <= 0:
                    continue
                o.shares = asequibles
                costo = o.shares * o.precio + comision
            caja -= costo
        m = (precios_meta or {}).get(o.ticker, {})           # auditabilidad del fill (r7a #4): moneda/nativo/FX
        core.registrar_fill(session, ticker=o.ticker, lado=o.lado, shares=o.shares, precio=o.precio,
                             comision=comision, fecha_fill=fecha_fill, input_hash=input_hash,
                             decision_id=(decision_ids or {}).get(o.ticker.upper()),   # link decisión↔fill (I2/I3)
                             nota="paper_pm", moneda=m.get("moneda"), precio_nativo=m.get("precio_nativo"),
                             fx_usado=m.get("fx_usado"))
        res.fills.append({"ticker": o.ticker, "lado": o.lado, "shares": o.shares, "precio": o.precio})
    return res
