"""Parte C §7 (doc 93) — cambios de opinión del PM.

Se REGISTRA siempre que hay un cambio material (no por 6%→5.8%). El PM PUEDE cambiar sin dato nuevo (corrección
intelectual) — NO se exige un filing. El aporte de §7:
- **Etiqueta determinista** `dato_nuevo` vs `misma_lectura`: hubo dato nuevo si apareció un filing posterior a la
  última decisión sobre el nombre, o el precio se movió más que `umbral_precio`. Si no → "cambió sin dato nuevo"
  (legítimo, pero es lo que el Auditor mira). Definición objetiva (IA2, brief 2 §6: igual para todos, sin
  interpretar).
- **Disparadores del Auditor** (intervención SELECTIVA, no en cada decisión): apertura, liquidación, rotación,
  cambio sustancial de tesis, o contradecir una predicción propia aún vigente.
- La **pregunta** del Auditor es económica: "¿la nueva decisión está justificada vs la anterior Y vs las
  alternativas de hoy?" — NO "¿es consistente con su pasado?". Sin veto. Puro, determinista, $0.
"""
from __future__ import annotations

from dataclasses import dataclass

# Tipos de cambio que ameritan la mirada del Auditor (§7).
_DISPARAN_AUDITOR = ("apertura", "liquidacion", "rotacion", "cambio_tesis")


@dataclass
class DecisionPrevia:
    accion: str
    tesis: str
    peso: float
    precio: float | None
    ciclo: str                       # fecha de la última decisión (YYYY-MM-DD)
    falsador_pendiente: bool = False  # tiene un falsador aún vigente (no vencido, no resuelto)


@dataclass
class CambioOpinion:
    ticker: str
    tipo: str                        # apertura | liquidacion | aumento | recorte | cambio_tesis | contradice_prediccion
    etiqueta: str                    # dato_nuevo | misma_lectura
    requiere_auditor: bool
    detalle: str


def _norm(s: str) -> str:
    return " ".join((s or "").lower().split())


def _hubo_dato_nuevo(ticker: str, prev: DecisionPrevia, precio_hoy: float | None,
                     filings_nuevos: dict, umbral_precio: float) -> bool:
    """Objetivo (IA2): filing posterior a la última decisión, o |movimiento de precio| > umbral."""
    if filings_nuevos.get(ticker.upper()):
        return True
    if prev.precio and precio_hoy and prev.precio > 0:
        if abs(precio_hoy / prev.precio - 1.0) > umbral_precio:
            return True
    return False


def detectar_cambios(acciones_nuevas, previas: dict, *, precios_hoy: dict | None = None,
                     filings_nuevos: dict | None = None, umbral_peso: float = 0.03,
                     umbral_precio: float = 0.15) -> list[CambioOpinion]:
    """Detecta cambios MATERIALES entre la decisión nueva y la última sobre cada nombre. `acciones_nuevas` =
    objetos con .ticker/.accion/.peso_objetivo/.tesis; `previas` = {ticker: DecisionPrevia}. Puro."""
    precios_hoy = {t.upper(): p for t, p in (precios_hoy or {}).items()}
    filings_nuevos = {t.upper(): v for t, v in (filings_nuevos or {}).items()}
    out: list[CambioOpinion] = []
    for a in acciones_nuevas:
        tk = a.ticker.upper()
        prev = previas.get(tk)
        peso_nuevo = float(getattr(a, "peso_objetivo", 0.0) or 0.0)
        tesis_nueva = getattr(a, "tesis", "") or ""
        accion = (getattr(a, "accion", "") or "").lower()

        tipo = None
        detalle = ""
        if prev is None:
            if accion in ("comprar", "aumentar") and peso_nuevo > 0:
                tipo, detalle = "apertura", f"abre {tk} al {peso_nuevo:.1%} (sin decisión previa)"
        else:
            if accion in ("vender",) or peso_nuevo <= 1e-9:
                tipo, detalle = "liquidacion", f"liquida {tk} (venía {prev.peso:.1%})"
            elif _norm(tesis_nueva) and _norm(prev.tesis) and _norm(tesis_nueva) != _norm(prev.tesis):
                tipo, detalle = "cambio_tesis", f"{tk}: tesis nueva distinta de la anterior"
            elif abs(peso_nuevo - prev.peso) > umbral_peso:
                direc = "aumento" if peso_nuevo > prev.peso else "recorte"
                tipo = direc
                detalle = f"{tk}: {prev.peso:.1%} → {peso_nuevo:.1%}"
            # NOTA (IA1): NO se marca "contradice_prediccion" por tener un falsador PENDIENTE. Pendiente ≠
            # contradicho: si la tesis es "firma contrato antes de junio" y estamos en febrero, aumentar porque
            # cayó el precio es racional. Contradecir la propia predicción exige que el falsador esté RESUELTO
            # como disparado (tesis falsada) y aun así aumente — eso necesita el estado de resolución, no "pendiente".

        if tipo is None:
            continue
        etiqueta = ("dato_nuevo" if (prev is not None and _hubo_dato_nuevo(tk, prev, precios_hoy.get(tk),
                                                                           filings_nuevos, umbral_precio))
                    else "misma_lectura")
        # apertura sin previa no se etiqueta "misma_lectura" (no había opinión anterior que contradecir)
        if prev is None:
            etiqueta = "nueva"
        requiere = tipo in _DISPARAN_AUDITOR or (tipo in ("aumento", "recorte") and etiqueta == "misma_lectura")
        out.append(CambioOpinion(ticker=tk, tipo=tipo, etiqueta=etiqueta, requiere_auditor=requiere,
                                 detalle=detalle))
    return out


def previas_desde_ledger(ledger) -> dict[str, DecisionPrevia]:
    """Arma {ticker: DecisionPrevia} con la última decisión ejecutada de cada nombre + si su falsador sigue
    pendiente (no resuelto). Reusa el ledger de decisiones (sin red, sin LLM)."""
    resueltos = set(ledger.resoluciones_falsador().keys())
    ultima: dict[str, object] = {}
    for d in ledger.decisiones():
        if d.ejecutada:
            ultima[d.ticker.upper()] = d
    out = {}
    for tk, d in ultima.items():
        out[tk] = DecisionPrevia(accion=d.accion, tesis=d.tesis, peso=d.peso_resultante, precio=d.precio,
                                 ciclo=d.ciclo, falsador_pendiente=(d.decision_id not in resueltos
                                                                    and bool(d.falsador_afirmacion)))
    return out


def render_para_auditor(cambios: list[CambioOpinion]) -> str:
    """Texto para el canal `cartera_analisis` del Auditor: solo los cambios que lo ameritan + la pregunta §7."""
    rel = [c for c in cambios if c.requiere_auditor]
    if not rel:
        return ""
    L = ["CAMBIOS DE OPINIÓN (el PM cambió vs su última decisión — revisá SOLO la justificación económica, NO la "
         "consistencia con su pasado):"]
    for c in rel:
        marca = " [SIN dato nuevo: cambió de lectura]" if c.etiqueta == "misma_lectura" else ""
        L.append(f"  · [{c.tipo}] {c.detalle}{marca}")
    L.append("Pregunta: ¿la nueva decisión está justificada económicamente vs la anterior Y vs las alternativas "
             "de hoy? (cambiar de opinión es legítimo; objetá solo si NO lo está).")
    return "\n".join(L)
