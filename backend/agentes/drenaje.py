"""Drenaje de la Research Queue (doc 85 F2/§4) — cierra el bucle: cola → comité → ficha.

Toma las solicitudes PENDIENTE por prioridad (P0 primero), y mientras haya presupuesto corre el deep de cada una
(`deep_fn`, inyectable: en real = comité Analista→Bear→Verificador + backfill de la ficha). Marca cada solicitud
HECHO con el resultado (estado de ficha + zona) o DESCARTADO. Núcleo PURO (el deep_fn hace la red/LLM).
"""
from __future__ import annotations

from dataclasses import dataclass

from backend.agentes.base import PresupuestoAgotado

# Errores TRANSITORIOS (infra/facturación): NO descartan el nombre — se reintenta. Un error de crédito o rate-limit
# además FRENA el drenaje (si no hay crédito, cada deep siguiente falla igual y borraría toda la cola — el bug del
# 2026-11-24: 58 nombres del operador descartados en fila por "credit balance too low").
_TRANSITORIOS = ("credit balance", "rate limit", "rate_limit", "429", "overloaded", "timeout", "timed out",
                 "connection", "econnreset", "500", "502", "503", "504", "internal server error",
                 "service unavailable", "temporarily")
_FRENA_DRENAJE = ("credit balance", "rate limit", "rate_limit", "429", "overloaded", "insufficient")


def _es_transitorio(msg: str) -> bool:
    m = msg.lower()
    return any(k in m for k in _TRANSITORIOS)


def _frena_drenaje(msg: str) -> bool:
    m = msg.lower()
    return any(k in m for k in _FRENA_DRENAJE)


@dataclass
class ResultadoDrenaje:
    corridos: list[dict]          # [{ticker, estado_ficha, zona, costo}]
    saltados: list[dict]          # [{ticker, motivo}] (sin presupuesto / transitorios)
    costo_total: float = 0.0


# Campos del resultado de un deep que se PERSISTEN en la solicitud (incidente 2026-12-21: antes se guardaba solo
# {estado_ficha, zona} y se tiraban veredicto/motivos/modo que el deep SÍ devolvía → un FAIL o un deep sin dossier
# quedaba "HECHO" sin rastro de por qué).
_CAMPOS_RESULTADO = ("estado_ficha", "zona", "veredicto", "modo", "motivos", "flags", "stop_reason")


def drenar(queue, *, deep_fn, presupuesto_disponible: float, costo_estimado: float = 2.0,
           max_n: int | None = None, cubierto_fn=None, fichas_politica: dict | None = None) -> ResultadoDrenaje:
    """`queue` = ResearchQueue. `deep_fn(ticker, *, ciego) -> {estado_ficha, zona, costo, veredicto, modo, ...}`.
    Reserva el costo estimado ANTES de cada deep (no rompe el presupuesto). Devuelve el resultado; marca las
    solicitudes. `cubierto_fn(req) -> str | None`: si devuelve un motivo, la solicitud YA quedó cubierta por un deep
    POSTERIOR a su creación (p.ej. un deep por goteo) → se cierra HECHO a $0 sin volver a pagar el mismo análisis.
    `fichas_politica` ({TICKER: Ficha}): si se pasa, después de cerrar lo cubierto se DESCARTAN los re-deeps sin motivo
    de cadencia (`politica_redeep`, operador 2026-12-23). Mismo filtro que el goteo."""
    res = ResultadoDrenaje(corridos=[], saltados=[])
    restante = float(presupuesto_disponible or 0.0)
    pend = queue.pendientes()
    if cubierto_fn is not None:
        quedan = []
        for req in pend:
            try:
                motivo = cubierto_fn(req)
            except Exception:  # noqa: BLE001 — ante la duda, NO se cierra (se corre el deep)
                motivo = None
            if motivo:
                queue.marcar(req.id, "HECHO", costo_usd=0.0, resultado={"cubierto_por": motivo})
                res.saltados.append({"ticker": req.ticker, "motivo": f"cubierto: {motivo}"})
            else:
                quedan.append(req)
        pend = quedan
    if fichas_politica is not None:
        from backend.agentes.politica_redeep import depurar
        for d in depurar(queue, fichas_politica):
            res.saltados.append({"ticker": d["ticker"], "motivo": f"sin motivo de deep: {d['motivo']}"})
        vivos = {r.id for r in queue.pendientes()}
        pend = [r for r in pend if r.id in vivos]
    if max_n is not None:
        pend = pend[:max_n]
    for req in pend:
        if restante < costo_estimado:                 # reserva peor-caso: sin presupuesto → a cola (no se rompe)
            res.saltados.append({"ticker": req.ticker, "motivo": "sin presupuesto"})
            continue
        queue.marcar(req.id, "CORRIENDO")
        try:
            r = deep_fn(req.ticker, ciego=req.ciego_a_ficha_previa) or {}
        except PresupuestoAgotado as e:   # review IA1 P0: el tope global NO debe DESCARTAR la solicitud → PENDIENTE + frená
            queue.marcar(req.id, "PENDIENTE")
            res.saltados.append({"ticker": req.ticker, "motivo": f"presupuesto del mes agotado (reintenta): {str(e)[:120]}"})
            res.saltados.append({"ticker": "*", "motivo": "drenaje FRENADO (tope global del mes)"})
            break
        except Exception as e:  # noqa: BLE001 — un deep que falla no tumba el drenaje
            msg = str(e)
            if _es_transitorio(msg):
                queue.marcar(req.id, "PENDIENTE")   # infra/crédito → NO se descarta: queda para reintentar
                res.saltados.append({"ticker": req.ticker, "motivo": f"transitorio (reintenta): {msg[:120]}"})
                if _frena_drenaje(msg):             # sin crédito/rate-limit: todo lo que siga falla igual → frená
                    res.saltados.append({"ticker": "*", "motivo": "drenaje FRENADO (crédito/rate-limit agotado)"})
                    break
                continue
            queue.marcar(req.id, "DESCARTADO", resultado={"error": msg[:200]})   # terminal (ticker inválido/sin datos)
            res.saltados.append({"ticker": req.ticker, "motivo": f"deep falló: {msg}"})
            continue
        costo = float(r.get("costo", 0.0) or 0.0)
        restante -= costo
        res.costo_total += costo
        resultado = {k: r.get(k) for k in _CAMPOS_RESULTADO if r.get(k) not in (None, [], "")}
        queue.marcar(req.id, "HECHO", costo_usd=costo, resultado=resultado)
        res.corridos.append({"ticker": req.ticker, **resultado, "costo": costo})
    return res
