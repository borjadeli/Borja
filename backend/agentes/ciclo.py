"""run_cycle (doc 85 F1-F2/§9) — el pipeline diario encadenado que hace correr al PM solo.

Encadena, idempotente: poller (vigila + invalida vigencia + reglas de salida) → latido (zonas + alertas) →
drenaje de la cola → decide si DESPERTAR al PM (cambio de zona / deep terminado en COMPRA / regla de salida) →
PM solo si hay motivo. Núcleo PURO (funciones inyectables); el ops cablea lo real. El orden importa: si el PM
corre antes del drenaje, decide con fichas viejas. Un reinicio NO debe duplicar (lock + idempotencia en el ops).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date


@dataclass
class ResultadoCiclo:
    poller: dict = field(default_factory=dict)       # {en_revision, eventos, salidas}
    cambios_zona: list[dict] = field(default_factory=list)
    deeps_hechos: list[dict] = field(default_factory=list)
    motivos_despertar: list[str] = field(default_factory=list)
    desperto_pm: bool = False
    pm_resultado: object | None = None


def razones_despertar(*, cambios_zona, deeps_hechos, salidas, tenencias: set[str] | None = None) -> list[str]:
    """Doc 85 §3: el PM corre (además del semanal) si algo cambió — zona de una posición, un deep que terminó en
    COMPRA, o una regla de salida que se disparó. 'No hacer nada' sigue siendo válido.
    30-12 (operador: "no tiene sentido correrlo tanto"): con `tenencias`, un cambio de zona solo despierta si es de una
    TENENCIA. Que un nombre del universo cruce de zona por precio (el 29-12: ZETA, EQT, 034020.KS, ELIX.L) lo ve el
    comité del domingo o la próxima corrida que despierte por otra causa; la zona es información, no una orden.
    `tenencias=None` = criterio anterior (todo cambio de zona)."""
    ten = None if tenencias is None else {t.upper() for t in tenencias}
    r: list[str] = []
    for c in (cambios_zona or []):
        if ten is not None and str(c.get("ticker") or "").upper() not in ten:
            continue
        z = (c.get("zona") or "").upper()
        if z == "COMPRA":
            r.append(f"{c.get('ticker')} entró a COMPRA")
        elif z in ("RECORTE", "SALIDA"):
            r.append(f"{c.get('ticker')} entró a {z}")
    for d in (deeps_hechos or []):
        if (d.get("zona") or "").upper() == "COMPRA":
            r.append(f"deep de {d.get('ticker')} → COMPRA")
    for s in (salidas or []):
        r.append(f"regla de salida tier {getattr(s, 'tier', '?')} en {getattr(s, 'ticker', '?')} ({getattr(s, 'accion', '?')})")
    return r


def motivo_cupo_renovado(*, fecha_ultimo_pm: date | None, sesiones_previas: int, max_ops: int,
                         hoy: date) -> str | None:
    """28-12: la última corrida del PM decidió con el cupo semanal de operaciones (`max_ops_semana`, semana ISO) ya
    agotado → no pudo comprar ni aumentar, y lo que quería quedó en su razonamiento. Cuando la semana cambia, el cupo
    se renueva pero nada lo despertaba (zona / deep / salida) → esperaba al comité del domingo. Despierta UNA vez:
    en cuanto el PM corre en la semana nueva, la condición deja de cumplirse. `sesiones_previas` = sesiones con ops
    de esa semana ANTES de la última corrida (lo que ella vio). No decide nada: el PM re-decide con cupo."""
    if fecha_ultimo_pm is None or fecha_ultimo_pm.isocalendar()[:2] == hoy.isocalendar()[:2]:
        return None
    if sesiones_previas < max_ops:
        return None
    return (f"se renovó el cupo semanal de operaciones: tu corrida del {fecha_ultimo_pm.isoformat()} decidió con el "
            f"cupo agotado ({sesiones_previas} de {max_ops} sesiones), así que no podía comprar ni aumentar; esta "
            f"semana sí")


def correr_ciclo(*, poller_fn, latido_fn, drenar_fn, pm_fn=None, forzar_pm: bool = False,
                 tenencias_fn=None) -> ResultadoCiclo:
    """Encadena las etapas (inyectables) y decide el despertar. `poller_fn()`→{en_revision,eventos,salidas};
    `latido_fn()`→[cambios_zona]; `drenar_fn()`→[deeps_hechos]; `pm_fn(motivos)`→resultado (opcional). `forzar_pm`
    = corrida semanal (despierta aunque no haya motivo). El PM corre DESPUÉS del drenaje (fichas frescas)."""
    res = ResultadoCiclo()
    res.poller = poller_fn() or {}
    res.cambios_zona = latido_fn() or []
    res.deeps_hechos = drenar_fn() or []
    ten = None
    if tenencias_fn is not None:
        try:
            ten = set(tenencias_fn() or [])
        except Exception:  # noqa: BLE001 — sin la lista de tenencias, criterio anterior (despierta de más, no de menos)
            ten = None
    res.motivos_despertar = razones_despertar(
        cambios_zona=res.cambios_zona, deeps_hechos=res.deeps_hechos, salidas=res.poller.get("salidas") or [],
        tenencias=ten)
    if pm_fn is not None and (forzar_pm or res.motivos_despertar):
        res.desperto_pm = True
        res.pm_resultado = pm_fn(res.motivos_despertar)
    return res
