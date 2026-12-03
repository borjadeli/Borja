"""Carteras de CONTROL persistentes (spec IA-2 A.2) — la vara para medir si el comité AGREGA.

Cada cartera de control (opus_solo, ew_pass, ew_universo, spy, etf_*, pm_solo_en_zona…) lleva su PROPIA caja y
tenencias, arrastradas ciclo a ciclo, igual que el PM. Usa el **mismo simulador de fills**
(`core.aplicar_evento`) y el **mismo gate IPS en código** (`agentes/ips.py`) que el PM — misma lógica, distinta
tabla. Está AISLADA del ledger fiel del PM (`nx_fill`): un bug de control nunca puede tocar el NAV fiel que
Bloque 1 blindó. Las corporate actions son hechos de MERCADO y se leen de la tabla única `nx_corporate_action`.

`aplicar_objetivo` es el corazón: toma los pesos-objetivo que una cartera "quiere", los pasa por el gate IPS
(rechazo por nombre → se registra con motivo, acceptance T3 = opus_solo elige GOOG → rechazo; violación
AGREGADA → NO_ACTION, como el PM) y simula los fills que llevan el estado actual hacia el objetivo admitido.
"""
from __future__ import annotations

import math
from datetime import date

from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.agentes.ips import IPS, ContextoTicker, Violacion
from backend.ledger import core
from backend.ledger.models import NxControlCash, NxControlFill, NxControlRechazo, NxCorporateAction

# Modelo de ejecución (spec A.1): slippage igual para TODAS (10bps si la orden < 1% ADV, 30bps si no o si el
# ADV es desconocido → conservador) + comisión explícita. Mismo número que backend/seleccion/deploy.py.
SLIPPAGE_BPS_CHICO = 10.0
SLIPPAGE_BPS_GRANDE = 30.0
COMISION_POR_ACCION = 0.005
COMISION_MIN = 1.0


def costo_ejecucion(lado: str, shares: float, precio: float,
                    adv_usd: float | None = None) -> tuple[float, float, float]:
    """Devuelve (slippage_bps, precio_efectivo, comision) para una orden. El slippage empeora el precio (sube
    en compra, baja en venta). ADV desconocido → 30bps (no se premia liquidez que no se pudo verificar)."""
    notional = shares * precio
    chico = adv_usd is not None and adv_usd > 0 and notional < 0.01 * adv_usd
    slip_bps = SLIPPAGE_BPS_CHICO if chico else SLIPPAGE_BPS_GRANDE
    slip = slip_bps / 10_000.0
    precio_ef = precio * (1.0 + slip) if lado == "buy" else precio * (1.0 - slip)
    comision = max(COMISION_MIN, COMISION_POR_ACCION * shares)
    return slip_bps, precio_ef, comision


# ---------------------------- Escritura (append-only) ----------------------------

def depositar_control(session: Session, cartera: str, monto: float, fecha: date,
                      tipo: str = "deposito_inicial", nota: str | None = None) -> NxControlCash:
    if not math.isfinite(monto):
        raise ValueError("monto no finito")
    mov = NxControlCash(cartera=cartera, fecha=fecha, tipo=tipo, monto=monto, nota=nota)
    session.add(mov)
    session.flush()
    return mov


def registrar_fill_control(session: Session, cartera: str, *, ticker: str, lado: str, shares: float,
                           precio: float, comision: float = 0.0, slippage_bps: float = 0.0,
                           fecha_fill: date, nota: str | None = None) -> NxControlFill:
    ticker = ticker.upper()
    if lado not in ("buy", "sell"):
        raise ValueError(f"lado inválido: {lado!r}")
    if not (math.isfinite(shares) and math.isfinite(precio) and math.isfinite(comision)):
        raise ValueError("shares/precio/comisión deben ser finitos")
    if shares <= 0 or precio <= 0:
        raise ValueError("shares y precio deben ser > 0")
    if not float(shares).is_integer():
        raise ValueError(f"shares debe ser entero (acciones reales): {shares}")
    if lado == "sell":
        tenidas = proyectar_control(session, cartera, hasta=fecha_fill)["posiciones"].get(ticker)
        tenidas = tenidas.shares if tenidas else 0.0
        if shares > tenidas + 1e-9:
            raise ValueError(f"sobreventa {cartera}: {shares:g} > tenencia {tenidas:g} de {ticker}")
    bruto = shares * precio
    cash_delta = -(bruto + comision) if lado == "buy" else (bruto - comision)
    fill = NxControlFill(cartera=cartera, ticker=ticker, lado=lado, shares=shares, precio=precio,
                         comision=comision, slippage_bps=slippage_bps, cash_delta=cash_delta,
                         fecha_fill=fecha_fill, nota=nota)
    session.add(fill)
    session.flush()
    return fill


def registrar_rechazo(session: Session, cartera: str, *, ticker: str, fecha: date,
                      regla: str, detalle: str | None = None) -> NxControlRechazo:
    r = NxControlRechazo(cartera=cartera, ticker=ticker.upper(), fecha=fecha, regla=regla, detalle=detalle)
    session.add(r)
    session.flush()
    return r


# ---------------------------- Proyección (log → estado) ----------------------------

def _eventos_ordenados_control(session: Session, cartera: str) -> list[tuple]:
    """Log de la cartera en orden cronológico determinista: misma fecha → caja, luego corporate actions
    (hechos de mercado, tabla única), luego fills. Idéntico orden a core._eventos_ordenados."""
    eventos: list[tuple] = []
    for m in session.execute(select(NxControlCash).where(NxControlCash.cartera == cartera)).scalars():
        eventos.append((m.fecha, 0, m.id, "cash", m))
    for c in session.execute(select(NxCorporateAction)).scalars():
        eventos.append((c.fecha, 1, c.id, "ca", c))
    for f in session.execute(select(NxControlFill).where(NxControlFill.cartera == cartera)).scalars():
        eventos.append((f.fecha_fill, 2, f.id, "fill", f))
    eventos.sort(key=lambda e: (e[0], e[1], e[2]))
    return eventos


def proyectar_control(session: Session, cartera: str, precios: dict | None = None,
                      hasta: date | None = None) -> dict:
    """Estado (caja, posiciones, equity) de una cartera de control. Reusa core.aplicar_evento — el MISMO
    simulador de fills que el PM. Devuelve {caja, posiciones, valor_posiciones, equity, realized_pnl}."""
    precios = {k.upper(): v for k, v in (precios or {}).items()}
    caja = 0.0
    pos: dict[str, core.Posicion] = {}
    for _fecha, _rank, _id, kind, ev in _eventos_ordenados_control(session, cartera):
        if hasta is not None and _fecha > hasta:
            continue
        caja = core.aplicar_evento(caja, pos, kind, ev)
    posiciones = {t: pp for t, pp in pos.items() if pp.shares > 0}
    valor_posiciones = sum(pp.shares * precios.get(t, 0.0) for t, pp in posiciones.items())
    return {"caja": caja, "posiciones": posiciones, "valor_posiciones": valor_posiciones,
            "equity": caja + valor_posiciones,
            "realized_pnl": sum(pp.realized_pnl for pp in pos.values())}


# ---------------------------- Rebalanceo hacia un objetivo ----------------------------

def _ticker_de(v: Violacion) -> str:
    """El ticker de una Violacion local_simple está al inicio del detalle ('GOOG: ...')."""
    return v.detalle.split(":", 1)[0].strip().upper()


def aplicar_objetivo(session: Session, cartera: str, *, pesos_objetivo: dict[str, float],
                     precios: dict[str, float], contexto: dict[str, ContextoTicker], ips: IPS | None,
                     fecha: date, ops_semana: int = 0, con_gate: bool = True) -> dict:
    """Lleva la cartera de control hacia `pesos_objetivo` (fracción de equity por ticker). Camino:
      1. estado actual (persistente) + limpieza del objetivo (sin precio → se descarta; pesos < 0 → 0).
      2. [con_gate] gate POR NOMBRE (ips.validar sobre {tk: w}): violación local_simple (market cap, peso_max,
         ADV) → el nombre se DESCARTA y se registra el rechazo con motivo (acceptance T3).
      3. [con_gate] gate AGREGADO sobre los sobrevivientes: violación agregada → NO_ACTION (el código no elige
         qué recortar, igual que el PM) — se registra y se arrastra el estado previo sin fills.
      4. simular fills (vender primero, comprar después acotado por caja) con slippage/comisión de A.1.
    `con_gate=False` (benchmarks/ew: spy, etf-cuello, ew_universo, ew_pass) salta el gate: son REFERENCIAS de
    mercado, no estrategias — el mcap/max_posiciones del IPS no aplica (si no, el gate las vaciaría).
    Devuelve un resumen {equity, rechazos, no_action, fills}."""
    precios = {k.upper(): v for k, v in precios.items()}
    contexto = {k.upper(): v for k, v in contexto.items()}
    est = proyectar_control(session, cartera, precios, hasta=fecha)
    equity = est["equity"]
    resumen = {"equity": equity, "rechazos": [], "no_action": False, "fills": []}
    if equity <= 0:
        return resumen

    # 1. limpieza
    objetivo = {t.upper(): max(0.0, float(w)) for t, w in pesos_objetivo.items()
                if math.isfinite(w) and precios.get(t.upper())}
    objetivo = {t: w for t, w in objetivo.items() if w > 0}

    if con_gate:
        if ips is None:
            raise ValueError("con_gate=True requiere un IPS")
        # 2. gate por nombre
        admitido: dict[str, float] = {}
        for tk, w in objetivo.items():
            viol = ips.validar({tk: w}, {tk: contexto.get(tk, ContextoTicker())},
                               caja=1.0 - w, ops_semana=0)
            locales = [v for v in viol if v.tipo == "local_simple"]
            if locales:
                v = locales[0]
                registrar_rechazo(session, cartera, ticker=tk, fecha=fecha,
                                  regla=v.regla, detalle=v.detalle)
                resumen["rechazos"].append((tk, v.regla, v.detalle))
            else:
                admitido[tk] = w

        # 3. gate agregado sobre los sobrevivientes
        caja_obj = 1.0 - sum(admitido.values())
        viol_agg = ips.validar(admitido, {t: contexto.get(t, ContextoTicker()) for t in admitido},
                               caja=caja_obj, ops_semana=ops_semana)
        if IPS.hay_agregada(viol_agg):
            registrar_rechazo(session, cartera, ticker="*", fecha=fecha, regla="agregada_no_action",
                              detalle="; ".join(f"{v.regla}:{v.detalle}" for v in viol_agg
                                                 if v.tipo == "agregada"))
            resumen["no_action"] = True
            return resumen
    else:
        admitido = dict(objetivo)      # benchmarks/ew: sin gate, el objetivo se ejecuta tal cual

    # 4. simular fills: objetivo en shares (enteras) vs tenencia actual
    tenidas = {t: p.shares for t, p in est["posiciones"].items()}
    objetivo_shares: dict[str, int] = {}
    for tk, w in admitido.items():
        objetivo_shares[tk] = int(math.floor(w * equity / precios[tk])) if precios[tk] > 0 else 0
    tickers = set(tenidas) | set(objetivo_shares)

    ventas = []   # (tk, n)
    compras = []  # (tk, n)
    for tk in tickers:
        delta = objetivo_shares.get(tk, 0) - int(round(tenidas.get(tk, 0.0)))
        if delta < 0:
            ventas.append((tk, -delta))
        elif delta > 0:
            compras.append((tk, delta))

    caja = est["caja"]
    for tk, n in ventas:
        if tk not in precios:
            continue
        adv = contexto.get(tk, ContextoTicker()).adv_usd
        slip_bps, precio_ef, comision = costo_ejecucion("sell", n, precios[tk], adv)
        f = registrar_fill_control(session, cartera, ticker=tk, lado="sell", shares=float(n),
                                   precio=precio_ef, comision=comision, slippage_bps=slip_bps,
                                   fecha_fill=fecha, nota="rebalanceo control")
        caja += f.cash_delta
        resumen["fills"].append((tk, "sell", n))
    # comprar acotado por la caja disponible (floor a lo asequible, como paper_pm)
    for tk, n in compras:
        adv = contexto.get(tk, ContextoTicker()).adv_usd
        slip_bps, precio_ef, _c0 = costo_ejecucion("buy", n, precios[tk], adv)
        # cuántas puedo pagar: n*precio_ef + comision(n) <= caja ; comisión ~lineal → resolver por floor
        asequibles = n
        while asequibles > 0:
            comision = max(COMISION_MIN, COMISION_POR_ACCION * asequibles)
            if asequibles * precio_ef + comision <= caja + 1e-9:
                break
            asequibles -= 1
        if asequibles <= 0:
            continue
        f = registrar_fill_control(session, cartera, ticker=tk, lado="buy", shares=float(asequibles),
                                   precio=precio_ef, comision=max(COMISION_MIN, COMISION_POR_ACCION * asequibles),
                                   slippage_bps=slip_bps, fecha_fill=fecha, nota="rebalanceo control")
        caja += f.cash_delta
        resumen["fills"].append((tk, "buy", asequibles))
    return resumen
