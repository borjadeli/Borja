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
- **diferido** (30-12, IA2 H1): en producción la decisión NO se llena al precio que vio (cierre, a veces con la plaza
  cerrada): deja ÓRDENES (`NxOrden`) que `llenar_pendientes` llena a la APERTURA de la siguiente sesión de su plaza,
  con costo (`COSTO_BPS`). Una corrida que genera órdenes reemplaza las pendientes de la anterior.

Puro sobre una `Session` inyectada (SQLite in-memory en tests), igual que `ledger.core`.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta, timezone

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

# Costo por lado (spread + impacto + comisión), en bps sobre la apertura. Supuesto explícito, no medido: plazas de EE.UU.
# 10 bps; resto 25 bps (comisión local + spread de FX). Se registra en el fill (`slippage_bps`).
COSTO_BPS = {"USD": 10.0}
COSTO_BPS_OTRAS = 25.0
MAX_DIAS_PENDIENTE = 7                # sin sesión con precio en 7 días corridos → se cancela con motivo


@dataclass
class ResultadoPaper:
    fills: list[dict] = field(default_factory=list)       # {ticker, lado, shares, precio}
    demoradas: list[str] = field(default_factory=list)    # aumentos no ejecutados (demora 1 ciclo)
    sin_precio: list[str] = field(default_factory=list)   # nombres objetivo sin precio → no operados
    # auditoría corrida C (24-12): CSU.TO autorizado 11% quedaba en 9,5% (1 acción ≈ 1,9% del NAV, floor) sin que
    # nadie se lo dijera al PM. Aviso cuando el peso ejecutable queda a ≥0,5% del NAV de lo autorizado.
    redondeos: list[str] = field(default_factory=list)
    ordenes: list[dict] = field(default_factory=list)     # diferido: {ticker, lado, shares, precio_decision}
    nota: str | None = None


def ejecutar(session: Session, resultado: ResultadoDecision, *, precios: dict[str, float],
             fecha_fill: date | None = None, comision: float = 0.0,
             input_hash: str | None = None,
             decision_ids: dict[str, str] | None = None,
             precios_meta: dict[str, dict] | None = None,
             diferido: bool = False, ciclo: str | None = None,
             fecha_decision: datetime | None = None, reemplaza: str = "todas") -> ResultadoPaper:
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
    if diferido:
        res.ordenes = _registrar_ordenes(session, ordenes, caja=est["caja"], ciclo=ciclo, input_hash=input_hash,
                                         decision_ids=decision_ids, fecha_decision=fecha_decision,
                                         reemplaza=reemplaza)
        return res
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


# ------------------------------------------------------------------ órdenes diferidas (30-12, IA2 H1)

def _estado_ordenes(session: Session) -> dict[int, str]:
    from backend.ledger.models import NxOrdenEvento
    out: dict[int, str] = {}
    for ev in session.query(NxOrdenEvento).order_by(NxOrdenEvento.id).all():
        out[ev.orden_id] = ev.estado
    return out


def ordenes_pendientes(session: Session) -> list:
    from backend.ledger.models import NxOrden
    est = _estado_ordenes(session)
    return [o for o in session.query(NxOrden).order_by(NxOrden.id).all() if o.id not in est]


def _evento(session: Session, orden_id: int, estado: str, *, fill_id: int | None = None, motivo: str | None = None):
    from backend.ledger.models import NxOrdenEvento
    session.add(NxOrdenEvento(orden_id=orden_id, estado=estado, ts=datetime.now(timezone.utc).replace(tzinfo=None),
                              fill_id=fill_id, motivo=motivo))
    session.flush()


def _registrar_ordenes(session: Session, ordenes: list[_Orden], *, caja: float, ciclo: str | None,
                       input_hash: str | None, decision_ids: dict[str, str] | None,
                       fecha_decision: datetime | None, reemplaza: str = "todas") -> list[dict]:
    """Deja las órdenes de esta decisión. Las compras se acotan a la caja estimada con el precio de la decisión (la
    caja final se vuelve a chequear al llenar). Si esta decisión genera órdenes, cancela las pendientes de la anterior:
    los pesos del PM son absolutos y se calcularon sobre las tenencias reales (sin lo pendiente).
    `reemplaza="mismos"` (salida tier A): cancela solo las pendientes de los tickers que ordena."""
    from backend.ledger.models import NxOrden
    fecha_decision = (fecha_decision or datetime.now(timezone.utc)).replace(tzinfo=None)
    finales: list[_Orden] = []
    for o in ordenes:
        if o.lado == "sell":
            caja += o.shares * o.precio
        else:
            if o.shares * o.precio > caja + 1e-9:
                o.shares = int(math.floor(caja / o.precio)) if o.precio > 0 else 0
                if o.shares <= 0:
                    continue
            caja -= o.shares * o.precio
        finales.append(o)
    if not finales:
        return []
    tks = {o.ticker.upper() for o in finales}
    for vieja in ordenes_pendientes(session):
        if reemplaza == "todas" or vieja.ticker.upper() in tks:
            _evento(session, vieja.id, "cancelada", motivo=f"reemplazada por la decisión del ciclo {ciclo or '?'}")
    out = []
    for o in finales:
        session.add(NxOrden(ticker=o.ticker, lado=o.lado, shares=float(o.shares), precio_decision=o.precio,
                            fecha_decision=fecha_decision, ciclo=ciclo, input_hash=input_hash,
                            decision_id=(decision_ids or {}).get(o.ticker.upper()), nota="paper_pm"))
        out.append({"ticker": o.ticker, "lado": o.lado, "shares": o.shares, "precio_decision": o.precio})
    session.flush()
    return out


def costo_bps(moneda: str | None) -> float:
    return COSTO_BPS.get((moneda or "USD").upper(), COSTO_BPS_OTRAS)


def llenar_pendientes(session: Session, *, apertura_fn, hoy: date | None = None, comision: float = 0.0,
                      max_dias: int = MAX_DIAS_PENDIENTE) -> dict:
    """Llena las órdenes pendientes a la apertura de la PRIMERA sesión de su plaza con fecha local POSTERIOR a la fecha
    (UTC) de la decisión. `apertura_fn(ticker, despues_de: date)` → {fecha, apertura_usd, apertura_nativa, moneda, fx}
    o None si esa sesión todavía no existe. Ventas primero; compras acotadas a la caja. Precio de fill = apertura ±
    costo por lado. Devuelve {"fills": [...], "canceladas": [...], "pendientes": [...]}. Idempotente."""
    hoy = hoy or date.today()
    pend = ordenes_pendientes(session)
    out = {"fills": [], "canceladas": [], "pendientes": []}
    if not pend:
        return out
    aperturas: dict[int, dict] = {}
    for o in pend:
        try:
            ap = apertura_fn(o.ticker, o.fecha_decision.date())
        except Exception:  # noqa: BLE001 — sin precio hoy se reintenta en la próxima corrida
            ap = None
        if ap and ap.get("apertura_usd") and ap["apertura_usd"] > 0:
            aperturas[o.id] = ap
        elif (hoy - o.fecha_decision.date()).days > max_dias:
            _evento(session, o.id, "cancelada", motivo=f"sin sesión con precio en {max_dias} días desde la decisión")
            out["canceladas"].append({"ticker": o.ticker, "lado": o.lado, "shares": int(o.shares),
                                      "motivo": "sin sesión con precio"})
        else:
            out["pendientes"].append({"ticker": o.ticker, "lado": o.lado, "shares": int(o.shares)})
    listas = sorted((o for o in pend if o.id in aperturas), key=lambda o: (0 if o.lado == "sell" else 1,
                                                                          aperturas[o.id]["fecha"], o.id))
    for o in listas:
        ap = aperturas[o.id]
        bps = costo_bps(ap.get("moneda"))
        signo = 1.0 if o.lado == "buy" else -1.0
        precio = ap["apertura_usd"] * (1.0 + signo * bps / 10_000.0)
        shares = int(o.shares)
        est = core.proyectar(session, hasta=ap["fecha"])
        if o.lado == "sell":
            pos = est["posiciones"].get(o.ticker.upper())
            shares = min(shares, int(round(pos.shares)) if pos else 0)
        else:
            if shares * precio + comision > est["caja"] + 1e-9:
                shares = int(math.floor((est["caja"] - comision) / precio)) if precio > 0 else 0
        if shares <= 0:
            _evento(session, o.id, "cancelada", motivo="sin caja o sin tenencia al llenar")
            out["canceladas"].append({"ticker": o.ticker, "lado": o.lado, "shares": int(o.shares),
                                      "motivo": "sin caja o sin tenencia al llenar"})
            continue
        fill = core.registrar_fill(session, ticker=o.ticker, lado=o.lado, shares=shares, precio=precio,
                                   comision=comision, slippage_bps=bps, fecha_fill=ap["fecha"],
                                   fecha_decision=o.fecha_decision, input_hash=o.input_hash,
                                   decision_id=o.decision_id, nota=f"paper_pm · orden {o.id} · apertura",
                                   moneda=ap.get("moneda"), precio_nativo=ap.get("apertura_nativa"),
                                   fx_usado=ap.get("fx"))
        _evento(session, o.id, "llenada", fill_id=fill.id,
                motivo=None if shares == int(o.shares) else f"parcial: {shares} de {int(o.shares)}")
        out["fills"].append({"ticker": o.ticker, "lado": o.lado, "shares": shares, "precio": round(precio, 4),
                             "fecha": ap["fecha"].isoformat(), "precio_decision": o.precio_decision})
    return out


def apertura_real(ticker: str, despues_de: date) -> dict | None:
    """Apertura de la primera sesión con fecha LOCAL de la plaza posterior a `despues_de` (Yahoo, barras diarias; la
    fecha local sale del `gmtoffset` de la plaza). En USD con el FX de hoy. None si esa sesión todavía no está."""
    from backend.services.market_data import _fetch_yahoo_chart, fx_a_usd, precio_a_usd
    payload = _fetch_yahoo_chart(ticker, range_="1mo", interval="1d") or {}
    r0 = ((payload.get("chart") or {}).get("result") or [None])[0] or {}
    meta = r0.get("meta") or {}
    off = int(meta.get("gmtoffset") or 0)
    moneda = meta.get("currency") or "USD"
    q = (((r0.get("indicators") or {}).get("quote")) or [{}])[0]
    opens = q.get("open") or []
    for i, ts in enumerate(r0.get("timestamp") or []):
        op = opens[i] if i < len(opens) else None
        if not op:
            continue
        f_local = (datetime.fromtimestamp(ts, timezone.utc) + timedelta(seconds=off)).date()
        if f_local <= despues_de:
            continue
        usd = precio_a_usd(float(op), moneda)
        if not usd:
            return None
        return {"fecha": f_local, "apertura_usd": usd, "apertura_nativa": float(op), "moneda": moneda,
                "fx": (usd / float(op)) if moneda.upper() != "USD" else 1.0}
    return None
