"""Carteras de control DETERMINISTAS (spec IA-2 A.2.iii) — las varas sin LLM.

Ninguna decide nada: son objetivos de peso mecánicos que el motor (`control_ledger`) convierte en fills. Van
SIN gate IPS (`con_gate=False`): son REFERENCIAS de mercado, no estrategias — el rango de market cap y el tope
de posiciones del IPS no les aplica (si no, el gate vaciaría a SPY y a ew_universo). Aíslan cada fuente de
valor del comité:
- `spy` / `etf_<cuello>` — índice amplio + ETF temático del cuello. ¿El picking le gana al mercado y al tema?
- `ew_universo` — equal-weight de TODO el universo admisible (mcap en rango), rebalanceo mensual. El valor de
  tener criterio vs. comprar todo.
- `ew_pass` — equal-weight de los nombres en PASS del ciclo. El valor de la SELECCIÓN (sin el sizing del PM).
  Entra al pasar a PASS, sale al perderlo. (El "o quedar BLOQUEADA" se cablea cuando exista BLOQUEADA, paso 3.)
"""
from __future__ import annotations

from datetime import date

from sqlalchemy.orm import Session

from backend.agentes.ips import IPS, ContextoTicker
from backend.eval import control_ledger as cl


def etf_de_cuello(ips: IPS, cuello: str | None) -> str:
    """Mapeo fijo versionado cuello → ETF (pregunta abierta #2 del spec). Vive en config/ips.yaml
    (`estacionamiento.etfs_por_cluster` + `etf_default`), la MISMA tabla que usa el estacionamiento."""
    est = ips.cfg.get("estacionamiento", {}) or {}
    mapa = {k.lower(): v for k, v in (est.get("etfs_por_cluster", {}) or {}).items()}
    default = est.get("etf_default", "SPY")
    return mapa.get((cuello or "").lower(), default)


def _admisible(ctx: ContextoTicker | None, ips: IPS) -> bool:
    """mcap dentro del rango del IPS (para ew_universo). Sin dato de mcap → se excluye (fail-closed)."""
    if ctx is None or ctx.market_cap is None:
        return False
    return (float(ips.cfg.get("market_cap_min_usd", 0))
            <= ctx.market_cap <= float(ips.cfg.get("market_cap_max_usd", 1e18)))


def correr_benchmark(session: Session, cartera: str, ticker: str, *, precios: dict[str, float],
                     contexto: dict[str, ContextoTicker], fecha: date) -> dict:
    """Mantiene `ticker` al 100% (índice amplio o ETF del cuello). Sin gate; las corporate actions (splits/
    dividendos del ETF) las aplica el motor desde la tabla única."""
    return cl.aplicar_objetivo(session, cartera, pesos_objetivo={ticker.upper(): 1.0},
                               precios=precios, contexto=contexto, ips=None, fecha=fecha, con_gate=False)


def correr_ew(session: Session, cartera: str, nombres: list[str], *, precios: dict[str, float],
              contexto: dict[str, ContextoTicker], fecha: date) -> dict:
    """Equal-weight de `nombres` (ya filtrados por quien llama: universo admisible para ew_universo, nombres
    PASS para ew_pass). Sin gate. Lista vacía → todo a caja (se vende lo que hubiera)."""
    nombres = [t.upper() for t in nombres if t]
    w = 1.0 / len(nombres) if nombres else 0.0
    pesos = {t: w for t in nombres}
    return cl.aplicar_objetivo(session, cartera, pesos_objetivo=pesos, precios=precios,
                               contexto=contexto, ips=None, fecha=fecha, con_gate=False)


def correr_ew_universo(session: Session, nombres: list[str], *, precios: dict[str, float],
                       contexto: dict[str, ContextoTicker], ips: IPS, fecha: date) -> dict:
    """ew_universo: equal-weight de los nombres con mcap en el rango del IPS (admisibilidad, no el gate full)."""
    admisibles = [t.upper() for t in nombres if _admisible(contexto.get(t.upper()), ips)]
    return correr_ew(session, "ew_universo", admisibles, precios=precios, contexto=contexto, fecha=fecha)


def correr_canasta(session: Session, *, precios: dict[str, float],
                   contexto: dict[str, ContextoTicker], ips: IPS, fecha: date) -> dict:
    """Canasta de ETFs con pesos FIJOS del operador (`ips.estacionamiento.canasta_default`) — el BENCHMARK del PM:
    ¿el PM le GANA a simplemente tener la canasta temática fija? Operacionaliza la directiva 'ETF = comparable,
    no se compra' (el PM NO la compra; acá se mide como control). Sin gate (son ETFs, referencia de mercado).
    Rebalancea a los pesos fijos cada vez que se la corre."""
    canasta = (ips.cfg.get("estacionamiento", {}) or {}).get("canasta_default", {}) or {}
    pesos = {t.upper(): float(w) for t, w in canasta.items() if w and float(w) > 0}
    return cl.aplicar_objetivo(session, "canasta", pesos_objetivo=pesos, precios=precios,
                               contexto=contexto, ips=None, fecha=fecha, con_gate=False)
