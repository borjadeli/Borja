"""Parte C Capa 2 (doc 93 §4/§5/§12.3) — feedback económico de las decisiones del PM.

Cierra el lazo de aprendizaje: el PM ve cómo le fue en sus decisiones pasadas → decide mejor. Determinista, $0.
Tres dimensiones INDEPENDIENTES (nunca un score único, §4):
- **A. Resultado vs CONTRAFÁCTUAL** (no P&L absoluto): comprar/aumentar → vs CAJA (rinde 0) · vender/recortar →
  vs SEGUIR TENIENDO. El retorno se mide **desde la ÚLTIMA decisión** (resetea el contador — anti-disposición:
  "con el precio de hoy, ¿la tendría?"), NUNCA desde la compra ni como PnL de entrada (doc 93 §3).
- **B. Track por tipo de decisión** (§5): excedente medio/mediana + n + n empresas, con caveats de ruido.
- **C. Calidad de la hipótesis** (§4.C, lo más importante para una estrategia fundamental): matriz tesis
  correcta/incorrecta (falsador resuelto) × retorno +/−. Separa "la tesis se cumplió" de "ganó/perdió plata".

NO induce sobreconfianza: todo con n + aviso; con n chico es ruido (§5).
"""
from __future__ import annotations

from dataclasses import dataclass
from statistics import median

# Contrafáctual determinista por tipo de acción (§4.A). mantener/caja no tienen contrafáctual limpio (vs caja
# metería beta de mercado) → informativo, fuera del track de excedente.
_VS_CAJA = ("comprar", "aumentar")          # el valor de la decisión = retorno del nombre (la caja rinde 0)
_VS_TENER = ("vender", "recortar")          # el valor = −retorno (si subió tras vender, perdiste; si cayó, ganaste)


def retorno_desde(precio_decision: float | None, precio_hoy: float | None) -> float | None:
    """Retorno del nombre DESDE la última decisión (no desde la compra). None si falta precio o es ≤0."""
    if not precio_decision or not precio_hoy or precio_decision <= 0 or precio_hoy <= 0:
        return None
    return precio_hoy / precio_decision - 1.0


def excedente_contrafactual(accion: str, ret: float | None) -> float | None:
    """Excedente vs el contrafáctual del tipo de acción (§4.A). None para mantener/caja (sin vara limpia)."""
    if ret is None:
        return None
    if accion in _VS_CAJA:
        return round(ret, 6)
    if accion in _VS_TENER:
        return round(-ret, 6)
    return None


@dataclass
class FeedbackNombre:
    ticker: str
    accion: str
    ciclo: str
    ret_desde_decision: float | None       # retorno del nombre desde la última decisión (NO desde la compra)
    excedente: float | None                # vs contrafáctual (comprar=ret · vender=−ret)
    tesis_correcta: bool | None            # falsador resuelto: no_disparado=True · disparado=False · None=pendiente


def feedback_por_nombre(ledger, precios_hoy: dict[str, float]) -> list[FeedbackNombre]:
    """Para cada ticker, su ÚLTIMA decisión ejecutada y cómo le fue desde entonces (anti-disposición: desde la
    última decisión, no desde la compra). `ledger` = LedgerDecisiones; `precios_hoy` = {ticker: precio}."""
    precios_hoy = {t.upper(): p for t, p in precios_hoy.items()}
    resol = ledger.resoluciones_falsador()
    ultima: dict[str, object] = {}
    for d in ledger.decisiones():
        if d.ejecutada:
            ultima[d.ticker.upper()] = d           # decisiones() viene en orden cronológico → queda la última
    out = []
    for tk, d in ultima.items():
        ret = retorno_desde(d.precio, precios_hoy.get(tk))
        estado = resol.get(d.decision_id)
        correcta = None if estado is None else (estado == "no_disparado")
        out.append(FeedbackNombre(ticker=tk, accion=d.accion, ciclo=d.ciclo, ret_desde_decision=ret,
                                  excedente=excedente_contrafactual(d.accion, ret), tesis_correcta=correcta))
    return out


def track_por_tipo(ledger, precios_hoy: dict[str, float]) -> list[dict]:
    """§5: track record por TIPO de decisión — excedente medio + mediana + n + n empresas. Promedia por EMPRESA
    primero (que un nombre con muchas decisiones no domine) y agrega. Solo tipos con contrafáctual limpio."""
    fb = [f for f in feedback_por_nombre(ledger, precios_hoy) if f.excedente is not None]
    por_emp: dict[tuple, list[float]] = {}
    for f in fb:
        por_emp.setdefault((f.accion, f.ticker), []).append(f.excedente)
    emp_prom = {k: sum(v) / len(v) for k, v in por_emp.items()}
    grupos: dict[str, list[float]] = {}
    empresas: dict[str, set] = {}
    for (accion, tk), e in emp_prom.items():
        grupos.setdefault(accion, []).append(e)
        empresas.setdefault(accion, set()).add(tk)
    out = []
    for accion, es in grupos.items():
        n = len(es)
        out.append({"accion": accion, "excedente_medio": round(sum(es) / n, 4),
                    "excedente_mediana": round(median(es), 4), "n_empresas": len(empresas[accion]),
                    # aviso honesto: con pocas empresas es ruido, no calificación del PM (§5)
                    "ruido": len(empresas[accion]) < 5})
    return sorted(out, key=lambda r: -r["n_empresas"])


def matriz_hipotesis(ledger, precios_hoy: dict[str, float]) -> dict:
    """§4.C: matriz 2×2 tesis correcta/incorrecta × retorno +/− (+ pendientes). El aprendizaje valioso es
    'la tesis se cumplió pero el retorno fue negativo' (timing/mercado) vs 'la tesis falló' — NO 'perdí plata'.
    OJO (IA1): "correcta" = el falsador se RESOLVIÓ como no_disparado (su condición de muerte NO se cumplió),
    no una demostración de que la tesis sea correcta; los falsadores aún no vencidos entran como `pendiente`."""
    fb = feedback_por_nombre(ledger, precios_hoy)
    m = {"correcta_pos": 0, "correcta_neg": 0, "incorrecta_pos": 0, "incorrecta_neg": 0, "pendiente": 0}
    for f in fb:
        if f.tesis_correcta is None or f.ret_desde_decision is None:
            m["pendiente"] += 1
            continue
        pos = f.ret_desde_decision >= 0
        clave = ("correcta_" if f.tesis_correcta else "incorrecta_") + ("pos" if pos else "neg")
        m[clave] += 1
    return m
