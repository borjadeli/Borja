"""D4 — Calibración del Analista (doc 98, CERRADO triangulando IA1+IA2).

DOS señales distintas, NUNCA mezcladas (la clave del diseño):
- **D4-A trayectoria** (disponible YA, de los escenarios terminales que ya existen): cuánto cambió la EXIGENCIA
  para alcanzar el escenario base — `Δg = g_restante − g₀`. NO es error (tres trayectorias que terminan en el
  mismo terminal aciertan igual; llamar "error" al YoY del año 1 penaliza a los ramp-up tardíos). Se conecta con
  el *burden* que BORJA ya usa.
- **D4-B calibración** (requiere `checkpoint_12m` explícito del Analista): error real `e = (R_real−R_proy)/R_proy`.

Unidad de análisis = PRONÓSTICO ÚNICO snapshot al EMITIR (no la decisión del PM → sin sesgo de selección ni
duplicación). Vintages inmutables (anti "moving the goalposts"). Dato faltante → `UNKNOWN`, NUNCA cero.
Estrictamente INFORMATIVO: no toca score/zona/P(bull)/pesos/gate. Determinista, $0 (sin LLM).
"""
from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from datetime import date
from pathlib import Path
from statistics import median

_PRONOSTICOS_PATH = Path(__file__).resolve().parent.parent.parent / "data" / "pronosticos_v2.jsonl"
_OBSERVACIONES_PATH = Path(__file__).resolve().parent.parent.parent / "data" / "observaciones_v2.jsonl"

# Estados de una métrica para la calibración (IA2 §2 + §3): solo OK entra a los agregados.
OK, NOT_APPLICABLE, NOT_COMPARABLE, UNKNOWN = "OK", "NOT_APPLICABLE", "NOT_COMPARABLE", "UNKNOWN"


# --------------------------------------------------------------------------- snapshot del pronóstico

@dataclass
class Pronostico:
    """Snapshot INMUTABLE de un pronóstico, congelado al emitir el dossier. `forecast_id` dedup: el mismo dossier
    reusado N veces = UN pronóstico; un re-análisis con otro escenario = otra versión (otro hash)."""
    forecast_id: str
    ticker: str
    issued_at: str                       # YYYY-MM-DD (emisión del dossier)
    scenario: str                        # "base"
    metric: str                          # revenue | ebitda
    metric_basis: str                    # TTM_USD | FY_USD
    metric_0: float | None               # R₀ al emitir (TTM preferido, NO FY)
    metric_0_period_end: str | None
    metric_terminal: float | None        # R_T del escenario
    terminal_period_end: str | None      # YYYY-MM-DD del año terminal
    anios: float | None = None
    dossier_hash: str | None = None
    analyst_model: str = ""              # modelo/versión del DOSSIER (no de la decisión del PM)
    analyst_method_version: str = ""
    arquetipo: str | None = None         # congelado al emitir (arquetipo ≠ sector)
    checkpoint_12m: dict | None = None   # {tipo_metrica, valor, period_end}

    def to_dict(self) -> dict:
        return asdict(self)


def forecast_id(ticker: str, scenario: str, issued_at: str, dossier_hash: str | None) -> str:
    h = (dossier_hash or "")[:8]
    return f"{ticker.upper()}-{scenario}-{issued_at}-{h}"


def pronostico_desde_dossier(dossier, *, ticker: str, issued_at: str, metric_0: float | None,
                             metric_0_period_end: str | None, metric_basis: str = "TTM_USD",
                             dossier_hash: str | None = None, arquetipo: str | None = None) -> Pronostico | None:
    """Arma el snapshot desde un Dossier ya emitido. `metric_0` (TTM al emitir) lo trae el caller del XBRL —
    NO se deduce del dossier. Devuelve None si no hay escenario base usable."""
    escs = getattr(dossier, "escenarios", None) or []
    base = next((e for e in escs if getattr(e, "nombre", None) == "base"), None)
    if base is None:
        return None
    metric = getattr(base, "tipo_metrica", "revenue") or "revenue"
    anios = getattr(base, "anios", None)
    terminal_pe = None
    if anios:
        try:
            y, m, d = (int(x) for x in issued_at.split("-"))
            terminal_pe = date(y + int(anios), m, d).isoformat()
        except Exception:  # noqa: BLE001
            terminal_pe = None
    cp = getattr(dossier, "checkpoint_12m", None)
    cp_d = cp.model_dump() if hasattr(cp, "model_dump") else (dict(cp) if cp else None)
    meta = getattr(dossier, "meta", None)
    return Pronostico(
        forecast_id=forecast_id(ticker, "base", issued_at, dossier_hash),
        ticker=ticker.upper(), issued_at=issued_at, scenario="base", metric=metric, metric_basis=metric_basis,
        metric_0=metric_0, metric_0_period_end=metric_0_period_end,
        metric_terminal=getattr(base, "metrica_terminal", None), terminal_period_end=terminal_pe, anios=anios,
        dossier_hash=dossier_hash,
        analyst_model=getattr(meta, "model", "") or "", analyst_method_version=getattr(meta, "prompt_version", "") or "",
        arquetipo=arquetipo, checkpoint_12m=cp_d)


# --------------------------------------------------------------------------- estados + señales

def estado_metrica(metric: str, metric_0, metric_terminal, *, ajustado: bool = False) -> str:
    """Clasifica si la métrica es calibrable por CAGR (IA2 §2). EBITDA ajustado no reconcilia con XBRL →
    NOT_COMPARABLE; EBITDA/revenue ≤0 → NOT_APPLICABLE (no hay CAGR); dato faltante → UNKNOWN."""
    if ajustado:
        return NOT_COMPARABLE
    if metric_0 is None or metric_terminal is None:
        return UNKNOWN
    if metric_0 <= 0 or metric_terminal <= 0:
        return NOT_APPLICABLE
    return OK


def cagr(r0: float | None, rt: float | None, t_anios: float | None) -> float | None:
    """(rt/r0)^(1/t) − 1. None si falta dato, r0≤0, rt≤0 o t≤0 (fail-closed, nunca imputa)."""
    if r0 is None or rt is None or t_anios is None or r0 <= 0 or rt <= 0 or t_anios <= 0:
        return None
    return (rt / r0) ** (1.0 / t_anios) - 1.0


def trayectoria(pron: Pronostico, *, r_t: float | None, t_transcurrido_anios: float) -> dict:
    """D4-A: cuánto cambió la EXIGENCIA. g₀ = CAGR(R₀→R_T, T); g_restante = CAGR(R_t→R_T, T−t); Δg = g_restante−g₀.
    `r_t` = métrica comparable (TTM) del reporte. NO es error: Δg>0 = alcanzar el base ahora exige MÁS crecimiento."""
    est = estado_metrica(pron.metric, pron.metric_0, pron.metric_terminal)
    if est != OK:
        return {"estado": est, "g_0": None, "g_restante": None, "delta_g": None}
    T = pron.anios
    g_0 = cagr(pron.metric_0, pron.metric_terminal, T)
    t_rest = (T - t_transcurrido_anios) if T is not None else None
    if r_t is None or r_t <= 0 or t_rest is None or t_rest <= 0:
        return {"estado": UNKNOWN, "g_0": g_0, "g_restante": None, "delta_g": None}
    g_rest = cagr(r_t, pron.metric_terminal, t_rest)
    delta = (g_rest - g_0) if (g_rest is not None and g_0 is not None) else None
    return {"estado": OK, "g_0": _r(g_0), "g_restante": _r(g_rest), "delta_g": _r(delta)}


def error_checkpoint(pron: Pronostico, *, r_real: float | None) -> dict:
    """D4-B: error real vs el pronóstico EXPLÍCITO a 12m. e = (R_real − R_proy)/R_proy. Sin checkpoint o sin
    dato real → UNKNOWN (NUNCA cero ni error imputado)."""
    cp = pron.checkpoint_12m or {}
    proy = cp.get("valor")
    if proy is None or proy == 0 or r_real is None:
        return {"estado": UNKNOWN, "error": None, "proyectado": proy, "real": r_real}
    return {"estado": OK, "error": _r((r_real - proy) / abs(proy)), "proyectado": proy, "real": r_real}


def error_ingenuo(r_0: float | None, r_real: float | None) -> float | None:
    """Vara INGENUA (IA1+IA2): el pronóstico 'el nivel de hoy se mantiene' (sin crecimiento). Su error relativo
    es contra qué se mide la HABILIDAD del Analista: si no le gana a esto, el PM debe saberlo."""
    if r_0 is None or r_real is None or r_0 == 0:
        return None
    return _r((r_real - r_0) / abs(r_0))


def rank_correlation(pares: list[tuple[float, float]]) -> float | None:
    """Spearman (correlación de rangos) entre crecimiento PROYECTADO y REALIZADO entre nombres (IA1: mide
    HABILIDAD, no sesgo — si ordena bien, sirve aunque esté sesgado). None si <3 pares."""
    pares = [(a, b) for a, b in pares if a is not None and b is not None]
    n = len(pares)
    if n < 3:
        return None
    def rangos(vals):
        orden = sorted(range(n), key=lambda i: vals[i])
        r = [0.0] * n
        i = 0
        while i < n:                                   # rangos MEDIOS para empates (Spearman correcto, IA1)
            j = i
            while j + 1 < n and vals[orden[j + 1]] == vals[orden[i]]:
                j += 1
            rango_medio = (i + j) / 2.0 + 1.0          # promedio de las posiciones 1-based [i..j]
            for k in range(i, j + 1):
                r[orden[k]] = rango_medio
            i = j + 1
        return r
    ra, rb = rangos([p[0] for p in pares]), rangos([p[1] for p in pares])
    ma, mb = sum(ra) / n, sum(rb) / n
    cov = sum((ra[i] - ma) * (rb[i] - mb) for i in range(n))
    va = sum((x - ma) ** 2 for x in ra) ** 0.5
    vb = sum((x - mb) ** 2 for x in rb) ** 0.5
    return _r(cov / (va * vb)) if va > 0 and vb > 0 else None


# --------------------------------------------------------------------------- agregación (IA2 §6)

def agregar(observaciones: list[dict], *, por: str = "arquetipo") -> list[dict]:
    """Agrega errores: sesgo medio + MAE relativo + mediana (los tres: +30/−30 tiene sesgo 0 pero es peor que
    −5/−5). Solo entran estado OK y orgánicos. **Por EMPRESA primero, después por `por`** (que una empresa con
    muchos reportes no domine). Reporta n_obs y n_empresas (5 reportes de 1 empresa ≠ de 5)."""
    vivos = [o for o in observaciones if o.get("estado") == OK and not o.get("inorganico")
             and o.get("error") is not None]
    # 1. promedio por empresa dentro de cada grupo (evita el dominio de una empresa ruidosa)
    por_emp: dict[tuple, list[float]] = {}
    for o in vivos:
        clave = (o.get(por) or "?", o["ticker"].upper())
        por_emp.setdefault(clave, []).append(float(o["error"]))
    # 2. por empresa: sesgo = media FIRMADA; mae = media de |error| (el |·| se toma ANTES de promediar firmados,
    #    si no un +30/−30 de la misma empresa se cancelaría a MAE 0 — bug cazado por IA1).
    emp_sesgo = {clave: (sum(v) / len(v)) for clave, v in por_emp.items()}
    emp_mae = {clave: (sum(abs(e) for e in v) / len(v)) for clave, v in por_emp.items()}
    grupos: dict[str, list[float]] = {}
    grupos_mae: dict[str, list[float]] = {}
    empresas: dict[str, set] = {}
    obs_count: dict[str, int] = {}
    for (g, tk) in por_emp:
        grupos.setdefault(g, []).append(emp_sesgo[(g, tk)])
        grupos_mae.setdefault(g, []).append(emp_mae[(g, tk)])
        empresas.setdefault(g, set()).add(tk)
    for o in vivos:
        obs_count[o.get(por) or "?"] = obs_count.get(o.get(por) or "?", 0) + 1
    out = []
    for g, errs in grupos.items():
        out.append({por: g, "sesgo": _r(sum(errs) / len(errs)),
                    "mae": _r(sum(grupos_mae[g]) / len(grupos_mae[g])), "mediana": _r(median(errs)),
                    "n_empresas": len(empresas[g]), "n_obs": obs_count.get(g, 0)})
    return sorted(out, key=lambda r: -r["n_obs"])


def _r(x):
    return round(x, 4) if isinstance(x, (int, float)) else x


# --------------------------------------------------------------------------- stores append-only

class LedgerCalibracion:
    """Pronósticos (al EMITIR) + observaciones (por reporte), append-only, con dedup. Inyectá paths para tests."""

    def __init__(self, pron_path: Path | str | None = None, obs_path: Path | str | None = None):
        self.pron_path = Path(pron_path or _PRONOSTICOS_PATH)
        self.obs_path = Path(obs_path or _OBSERVACIONES_PATH)

    def _leer(self, path: Path) -> list[dict]:
        if not path.exists():
            return []
        return [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]

    def registrar_pronostico(self, pron: Pronostico) -> bool:
        """Dedup por forecast_id: el mismo dossier reusado NO crea un pronóstico nuevo. Devuelve True si escribió."""
        ids = {p.get("forecast_id") for p in self._leer(self.pron_path)}
        if pron.forecast_id in ids:
            return False
        self.pron_path.parent.mkdir(parents=True, exist_ok=True)
        with self.pron_path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(pron.to_dict(), ensure_ascii=False) + "\n")
        return True

    def registrar_observacion(self, obs: dict) -> bool:
        """Dedup por (forecast_id, period_end): el mismo reporte procesado 2× = una observación."""
        clave = (obs.get("forecast_id"), obs.get("period_end"))
        existentes = {(o.get("forecast_id"), o.get("period_end")) for o in self._leer(self.obs_path)}
        if clave in existentes:
            return False
        self.obs_path.parent.mkdir(parents=True, exist_ok=True)
        with self.obs_path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(obs, ensure_ascii=False) + "\n")
        return True

    def pronosticos(self) -> list[dict]:
        return self._leer(self.pron_path)

    def observaciones(self) -> list[dict]:
        return self._leer(self.obs_path)
