"""Reconciliación de medición v2 (Bloque 1 — auditorías IA-1/IA-2, 2026-12-03).

Cruza las TRES fuentes de "performance del PM" que hoy NO concilian y por eso ninguna
conclusión sobre alpha es afirmable:

1. **Ledger FIEL** (`paper_v2.db`, `nx_*`): NAV reconstruido de los fills (`core.proyectar`).
   Es la fuente sólida: log inmutable + proyección determinista + invariantes.
2. **Índice SOMBRA `pm`** (`carteras_sombra_v2.jsonl`): weight-based (pesos objetivo del PM,
   caja al 0%). Mide algo DISTINTO del ledger fiel → por eso difieren ~2x.
3. **Ledger de DECISIONES** (`ledger_decisiones_v2.jsonl`): el flag `ejecutada`, que se setea
   por delta de peso objetivo, NO por fill real → "ejecutada sin fill" (MOD/ICHR).

Todo es READ-ONLY: no escribe, no toca el camino de decisión ni al PM. Produce la evidencia
dura que pidieron IA-1 ("reconstruir el NAV sin usar el de BORJA y contrastar") e IA-2 ("fills
conciliados contra el ledger"). El fix (que el `pm` sombra derive del ledger fiel + `ejecutada`
refleje el fill) es un paso APARTE, con OK del operador.
"""
from __future__ import annotations

import json
from collections import defaultdict
from dataclasses import dataclass, field
from datetime import date, datetime
from pathlib import Path

from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.ledger import core
from backend.ledger.models import NxCashMovimiento, NxCorporateAction, NxFill, NxSnapshot

_ACCIONES_COMPRA = {"comprar", "aumentar", "abrir"}
_ACCIONES_VENTA = {"vender", "recortar", "caja", "salir"}


# ----------------------------- 1. NAV independiente -----------------------------

@dataclass
class NavIndependiente:
    """Reconstrucción de caja + shares netas SIN usar `core.proyectar` — por sumación
    directa del log, para cruzar contra la proyección oficial (cross-check de IA-1)."""
    caja: float
    shares: dict[str, float]
    dividendos: float
    n_fills: int
    n_cash_mov: int
    n_corp_actions: int


def reconstruir_independiente(session: Session) -> NavIndependiente:
    """Suma directa: caja = Σ cash_movimientos + Σ cash_delta(fills) + Σ dividendos;
    shares = por-ticker buys − sells, con splits aplicados en orden de fecha. No llama a
    `proyectar` a propósito: es una 2ª implementación para validar la 1ª."""
    movs = list(session.execute(select(NxCashMovimiento)).scalars())
    fills = list(session.execute(select(NxFill)).scalars())
    cas = list(session.execute(select(NxCorporateAction)).scalars())

    caja = sum(m.monto for m in movs) + sum(f.cash_delta for f in fills)

    # shares por ticker: replay por-ticker en orden (fill=rank 2, split=rank 1, mismo día).
    eventos: dict[str, list[tuple]] = defaultdict(list)
    for f in fills:
        eventos[f.ticker].append((f.fecha_fill, 2, f.id, "fill", f))
    for c in cas:
        eventos[c.ticker].append((c.fecha, 1, c.id, "ca", c))

    shares: dict[str, float] = {}
    dividendos = 0.0
    for tk, evs in eventos.items():
        s = 0.0
        for _fecha, _rank, _id, kind, ev in sorted(evs, key=lambda e: (e[0], e[1], e[2])):
            if kind == "fill":
                s += ev.shares if ev.lado == "buy" else -ev.shares
            elif kind == "ca":
                if ev.tipo == "split" and ev.ratio:
                    s *= ev.ratio
                elif ev.tipo == "dividendo" and ev.monto_por_accion and s > 0:
                    dividendos += s * ev.monto_por_accion
                elif ev.tipo == "cierre":
                    s = 0.0
        if abs(s) > 1e-9:
            shares[tk] = s
    caja += dividendos
    return NavIndependiente(caja=round(caja, 6), shares=shares, dividendos=round(dividendos, 6),
                            n_fills=len(fills), n_cash_mov=len(movs), n_corp_actions=len(cas))


# ----------------------------- 2. Contraste fiel -----------------------------

@dataclass
class ContrasteFiel:
    equity_proyectar: float
    caja_proyectar: float
    caja_independiente: float
    delta_caja: float                 # independiente − proyectar (debería ser ~0)
    equity_ultimo_snapshot: float | None
    fecha_ultimo_snapshot: str | None
    invariantes_ok: bool
    violaciones: list[str] = field(default_factory=list)


def contraste_fiel(session: Session, precios: dict[str, float] | None = None) -> ContrasteFiel:
    """Cruza la reconstrucción independiente contra `core.proyectar` y el último `NxSnapshot`,
    y corre los invariantes de `core.reconciliar`. Con `precios={}` el valor de posiciones es 0
    (equity≈caja); como el libro suele quedar casi todo en caja, el contraste de caja es robusto
    y price-independent."""
    precios = precios or {}
    est = core.proyectar(session, precios)
    ind = reconstruir_independiente(session)
    rec = core.reconciliar(session, precios)
    snap = session.execute(select(NxSnapshot).order_by(NxSnapshot.fecha.desc())).scalars().first()
    return ContrasteFiel(
        equity_proyectar=round(est["equity"], 6),
        caja_proyectar=round(est["caja"], 6),
        caja_independiente=ind.caja,
        delta_caja=round(ind.caja - est["caja"], 6),
        equity_ultimo_snapshot=(round(snap.equity, 6) if snap else None),
        fecha_ultimo_snapshot=(snap.fecha.isoformat() if snap else None),
        invariantes_ok=rec["ok"],
        violaciones=rec["violaciones"],
    )


# ----------------------------- 3. Decisiones vs fills -----------------------------

@dataclass
class DesajusteDecision:
    ts: str
    ticker: str
    accion: str
    lado_esperado: str                # buy | sell
    motivo: str                       # 'ejecutada sin fill' | 'fill sin decisión ejecutada'


def _lado_esperado(accion: str) -> str | None:
    a = (accion or "").lower()
    if a in _ACCIONES_COMPRA:
        return "buy"
    if a in _ACCIONES_VENTA:
        return "sell"
    return None


def decisiones_sin_fill(decisiones: list[dict], fills: list[NxFill],
                        *, tol_dias: int = 1) -> list[DesajusteDecision]:
    """Marca decisiones `ejecutada=True` (compra/venta) que NO tienen un fill del mismo lado
    para el mismo ticker dentro de ±`tol_dias`. Caso IA-2 #8 (MOD/ICHR 2-dic ejecutada sin fill)."""
    por_tk: dict[str, list[NxFill]] = defaultdict(list)
    for f in fills:
        por_tk[f.ticker.upper()].append(f)

    out: list[DesajusteDecision] = []
    for d in decisiones:
        if not d.get("ejecutada"):
            continue
        lado = _lado_esperado(d.get("accion", ""))
        if lado is None:
            continue
        tk = (d.get("ticker") or "").upper()
        try:
            d_fecha = datetime.fromisoformat(d["ts"].replace("Z", "+00:00")).date()
        except (KeyError, ValueError):
            continue
        hay = any(f.lado == lado and abs((f.fecha_fill - d_fecha).days) <= tol_dias
                  for f in por_tk.get(tk, []))
        if not hay:
            out.append(DesajusteDecision(ts=d.get("ts", ""), ticker=tk, accion=d.get("accion", ""),
                                         lado_esperado=lado, motivo="ejecutada sin fill"))
    return out


# ----------------------------- Invariantes I2 / I3 (spec IA-2 A.1) -----------------------------

@dataclass
class ViolacionInvariante:
    invariante: str                   # 'I2' | 'I3'
    ref: str                          # decision_id o fill id
    detalle: str


def violaciones_i2_i3(decisiones: list[dict], fills: list[NxFill]) -> list[ViolacionInvariante]:
    """I2 — toda decisión `ejecutada=True` (compra/venta) tiene ≥1 fill con su `decision_id`.
    I3 — todo fill CON `decision_id` tiene un lado que coincide con la acción de su decisión
    (compra/aumento ⇒ buy; venta/recorte ⇒ sell). Los fills SIN `decision_id` (históricos,
    pre-Bloque-1) NO se cuentan como violación de I3 — se reportan aparte con `fills_sin_decision_id`.
    Nota: la ENFORCEMENT fail-closed en el ciclo vivo es un paso aparte; acá es la verificación."""
    # Régimen histórico: si NINGÚN fill tiene decision_id, el link aún no está vivo → I2/I3 no se enforcean
    # (los fills pre-Bloque-1 no lo tienen; se reportan por `fills_sin_decision_id`). Enforce desde que haya link.
    if not any(f.decision_id for f in fills):
        return []
    por_did_fills: dict[str, list[NxFill]] = defaultdict(list)
    for f in fills:
        if f.decision_id:
            por_did_fills[f.decision_id].append(f)
    accion_por_did = {d.get("decision_id"): (d.get("accion") or "") for d in decisiones if d.get("decision_id")}

    out: list[ViolacionInvariante] = []
    # I2
    for d in decisiones:
        if not d.get("ejecutada"):
            continue
        lado = _lado_esperado(d.get("accion", ""))
        did = d.get("decision_id")
        if lado is None or not did:
            continue
        if not any(f.lado == lado for f in por_did_fills.get(did, [])):
            out.append(ViolacionInvariante("I2", did,
                       f"{d.get('ticker')} {d.get('accion')} ejecutada=True sin fill {lado} con su decision_id"))
    # I3
    for f in fills:
        if not f.decision_id:
            continue
        lado_dec = _lado_esperado(accion_por_did.get(f.decision_id, ""))
        if lado_dec is not None and f.lado != lado_dec:
            out.append(ViolacionInvariante("I3", str(f.id),
                       f"fill {f.ticker} lado={f.lado} no coincide con la acción de la decisión ({lado_dec})"))
    return out


def fills_sin_decision_id(fills: list[NxFill]) -> list[NxFill]:
    """Fills sin `decision_id` (históricos pre-Bloque-1, o un camino que no lo estampa)."""
    return [f for f in fills if not f.decision_id]


# ----------------------------- Reporte -----------------------------

def _leer_decisiones(path: Path) -> list[dict]:
    if not path.exists():
        return []
    return [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]


def reporte(session: Session, decisiones_path: Path | str | None = None,
            precios: dict[str, float] | None = None) -> dict:
    """Arma el reporte de reconciliación completo (read-only)."""
    cf = contraste_fiel(session, precios)
    fills = list(session.execute(select(NxFill)).scalars())
    decisiones = _leer_decisiones(Path(decisiones_path)) if decisiones_path else []
    desajustes = decisiones_sin_fill(decisiones, fills)
    return {
        "contraste_fiel": cf,
        "desajustes_decision_fill": desajustes,
        "violaciones_i2_i3": violaciones_i2_i3(decisiones, fills),
        "fills_sin_decision_id": fills_sin_decision_id(fills),
        "n_decisiones": len(decisiones),
        "n_decisiones_ejecutadas": sum(1 for d in decisiones if d.get("ejecutada")),
        "n_fills": len(fills),
    }
