"""Event study de señales de smart money (doc 90 §7) — ¿la señal PREDICE retorno?

La métrica correcta NO es "¿la señal llevó el nombre a zona de compra?" (circular: mide alineación con BORJA, no alpha).
Es el RETORNO FORWARD desde la fecha del FILING, en EXCESO sobre un control (benchmark sector/size), a varios horizontes.
Esto se puede reconstruir point-in-time con el histórico de EDGAR (Form 4 / 13D estructurados hace 15+ años) → se mide
HOY, sin esperar corridas futuras (IA1+IA2).

Este módulo es PURO (sin red): recibe los eventos ya detectados y las series de precio, y computa el estudio. El fetch
(EDGAR + precios) vive en `ops/backtest_smart_money.py`. Separar así permite testear el cálculo con datos sintéticos.

Convenciones para no mentirle al backtest:
- La ENTRADA es el primer día con precio ON OR AFTER la fecha del filing (no se usa info previa al evento).
- El EXCESO es sobre el MISMO horizonte del benchmark (control), para no confundir beta de mercado con alpha de señal.
- Un evento sin suficiente precio forward (nombre deslistado, serie corta) se DESCARTA, no se imputa 0.
"""
from __future__ import annotations

import statistics
from bisect import bisect_left
from dataclasses import dataclass, field
from datetime import date, timedelta


@dataclass(frozen=True)
class EventoSenal:
    """Un evento de smart money point-in-time. `fecha` = fecha del FILING (cuándo fue público, no cuándo ocurrió)."""
    ticker: str
    fecha: date
    tipo: str                         # insider_oportunista | insider_cluster | sc_13d | sc_13g
    monto_usd: float = 0.0
    nota: str = ""


@dataclass
class ResumenHorizonte:
    horizonte_dias: int
    n: int
    exceso_medio: float | None        # media del retorno en EXCESO sobre el control
    exceso_mediana: float | None
    hit_rate: float | None            # fracción de eventos con exceso > 0
    bruto_medio: float | None         # retorno bruto medio (sin restar control) — para contexto


@dataclass
class ResumenEventStudy:
    tipo: str
    n_eventos: int                    # eventos con al menos un horizonte computable
    por_horizonte: dict[int, ResumenHorizonte] = field(default_factory=dict)


def _precio_en_o_despues(fechas_ord: list[date], precios: dict[date, float], objetivo: date) -> float | None:
    """Primer precio con fecha ON OR AFTER `objetivo` (día hábil siguiente si cae en fin de semana/feriado). None si no
    hay ninguna fecha ≥ objetivo en la serie (el horizonte cae fuera del rango con datos)."""
    i = bisect_left(fechas_ord, objetivo)
    if i >= len(fechas_ord):
        return None
    return precios[fechas_ord[i]]


def forward_return(precios: dict[date, float], evento: date, horizonte_dias: int) -> float | None:
    """Retorno forward de `evento` a `evento + horizonte_dias`, entrando/saliendo al primer día con precio ≥ cada
    fecha. None si falta la entrada o la salida (serie corta). Puro."""
    if not precios:
        return None
    fechas = sorted(precios)
    p_in = _precio_en_o_despues(fechas, precios, evento)
    p_out = _precio_en_o_despues(fechas, precios, evento + timedelta(days=horizonte_dias))
    if p_in is None or p_out is None or p_in <= 0:
        return None
    return p_out / p_in - 1.0


def exceso_sobre_control(precios: dict[date, float], control: dict[date, float], evento: date,
                         horizonte_dias: int) -> float | None:
    """Retorno forward del nombre MENOS el del control (benchmark) sobre el mismo horizonte. None si falta cualquiera
    de los dos (no se imputa: un evento sin control no mide alpha)."""
    r = forward_return(precios, evento, horizonte_dias)
    rc = forward_return(control, evento, horizonte_dias)
    if r is None or rc is None:
        return None
    return r - rc


def estudiar_eventos(eventos: list[EventoSenal], precios_por_tk: dict[str, dict[date, float]],
                     control: dict[date, float], *, horizontes=(30, 90, 180, 365)) -> ResumenEventStudy:
    """Agrega el exceso de retorno forward de un conjunto de eventos del MISMO tipo, por horizonte. `precios_por_tk`:
    ticker→{fecha:precio}. `control`: serie del benchmark (sector/size). Puro, $0."""
    tipo = eventos[0].tipo if eventos else ""
    por_h: dict[int, list[tuple[float, float]]] = {h: [] for h in horizontes}   # (exceso, bruto)
    eventos_validos: set[tuple[str, date]] = set()
    for ev in eventos:
        precios = precios_por_tk.get(ev.ticker.upper()) or precios_por_tk.get(ev.ticker) or {}
        for h in horizontes:
            exc = exceso_sobre_control(precios, control, ev.fecha, h)
            bruto = forward_return(precios, ev.fecha, h)
            if exc is not None and bruto is not None:
                por_h[h].append((exc, bruto))
                eventos_validos.add((ev.ticker.upper(), ev.fecha))
    resumen = ResumenEventStudy(tipo=tipo, n_eventos=len(eventos_validos))
    for h in horizontes:
        vals = por_h[h]
        if not vals:
            resumen.por_horizonte[h] = ResumenHorizonte(h, 0, None, None, None, None)
            continue
        exc = [x[0] for x in vals]
        bruto = [x[1] for x in vals]
        resumen.por_horizonte[h] = ResumenHorizonte(
            horizonte_dias=h, n=len(vals),
            exceso_medio=round(statistics.fmean(exc), 4),
            exceso_mediana=round(statistics.median(exc), 4),
            hit_rate=round(sum(1 for e in exc if e > 0) / len(exc), 4),
            bruto_medio=round(statistics.fmean(bruto), 4),
        )
    return resumen


def formatear_resumen(resumen: ResumenEventStudy) -> str:
    """Una tabla legible del event study (para el print del harness)."""
    lineas = [f"[{resumen.tipo}] n={resumen.n_eventos} eventos con precio forward"]
    lineas.append(f"  {'horizonte':>10} {'n':>5} {'exc_medio':>10} {'exc_med':>9} {'hit':>6} {'bruto':>8}")
    for h, r in sorted(resumen.por_horizonte.items()):
        if r.n == 0:
            lineas.append(f"  {str(h) + 'd':>10} {0:>5}   (sin datos)")
            continue
        lineas.append(f"  {str(h) + 'd':>10} {r.n:>5} {r.exceso_medio:>+10.2%} {r.exceso_mediana:>+9.2%} "
                      f"{r.hit_rate:>6.0%} {r.bruto_medio:>+8.2%}")
    return "\n".join(lineas)
