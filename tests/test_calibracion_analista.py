"""D4 — Calibración del Analista (doc 98). Tests de aceptación (IA2 §7). Puro, sin API/DB."""
from dataclasses import dataclass, field

from backend.eval.calibracion_analista import (NOT_APPLICABLE, NOT_COMPARABLE, OK, UNKNOWN, LedgerCalibracion,
                                               Pronostico, agregar, cagr, error_checkpoint, error_ingenuo,
                                               estado_metrica, pronostico_desde_dossier, rank_correlation,
                                               trayectoria)


@dataclass
class _Esc:
    nombre: str
    metrica_terminal: float
    tipo_metrica: str = "revenue"
    anios: int = 3
    multiplo_salida: float = 10.0
    prob: float = 0.3


@dataclass
class _Meta:
    model: str = "opus-5-5"
    prompt_version: str = "analista_v1"


@dataclass
class _Doss:
    escenarios: list
    meta: _Meta = field(default_factory=_Meta)
    checkpoint_12m: dict | None = None


def _pron(**kw):
    base = dict(forecast_id="OKLO-base-2026-12-10-abc", ticker="OKLO", issued_at="2026-12-10", scenario="base",
                metric="revenue", metric_basis="TTM_USD", metric_0=100.0, metric_0_period_end="2026-09-30",
                metric_terminal=200.0, terminal_period_end="2029-12-10", anios=3)
    base.update(kw)
    return Pronostico(**base)


# -------- snapshot desde el dossier --------

def test_pronostico_desde_dossier_arma_snapshot_y_terminal():
    d = _Doss([_Esc("bull", 300), _Esc("base", 200, anios=3), _Esc("bear", 80)],
              checkpoint_12m={"tipo_metrica": "revenue", "valor": 125.0, "period_end": "2027-12-10"})
    p = pronostico_desde_dossier(d, ticker="OKLO", issued_at="2026-12-10", metric_0=100.0,
                                 metric_0_period_end="2026-09-30", dossier_hash="abc12345", arquetipo="infra")
    assert p.metric == "revenue" and p.metric_terminal == 200 and p.anios == 3
    assert p.terminal_period_end == "2029-12-10"        # issued_at + anios
    assert p.analyst_model == "opus-5-5" and p.arquetipo == "infra"
    assert p.checkpoint_12m["valor"] == 125.0
    assert p.forecast_id == "OKLO-base-2026-12-10-abc12345"


# -------- D4-A trayectoria (NO es error) --------

def test_trayectoria_crecimiento_constante_delta_cero():
    p = _pron()
    tr = trayectoria(p, r_t=126.0, t_transcurrido_anios=1.0)   # 100→126 = +26%, en línea con g_0
    assert tr["estado"] == OK
    assert abs(tr["g_0"] - 0.2599) < 0.01
    assert abs(tr["delta_g"]) < 0.01                            # exigencia casi sin cambio


def test_trayectoria_aceleracion_tardia_exige_mas_no_es_error():
    p = _pron()
    tr = trayectoria(p, r_t=100.0, t_transcurrido_anios=1.0)    # se quedó plano → falta más para llegar a 200
    assert tr["estado"] == OK and tr["delta_g"] > 0.1           # mayor EXIGENCIA restante
    assert "error" not in tr                                    # NO lo llamamos error (acierta igual al terminal)


def test_trayectoria_sin_dato_de_reporte_es_unknown():
    assert trayectoria(_pron(), r_t=None, t_transcurrido_anios=1.0)["estado"] == UNKNOWN


# -------- estados de métrica (EBITDA) --------

def test_estado_ebitda_negativo_y_ajustado():
    assert estado_metrica("ebitda", -50.0, 100.0) == NOT_APPLICABLE
    assert estado_metrica("ebitda", 50.0, 100.0, ajustado=True) == NOT_COMPARABLE
    assert estado_metrica("revenue", None, 100.0) == UNKNOWN
    assert estado_metrica("revenue", 100.0, 200.0) == OK


def test_trayectoria_ebitda_negativo_not_applicable():
    p = _pron(metric="ebitda", metric_0=-10.0, metric_terminal=50.0)
    assert trayectoria(p, r_t=5.0, t_transcurrido_anios=1.0)["estado"] == NOT_APPLICABLE


# -------- D4-B calibración (error real) --------

def test_error_checkpoint_y_unknown_sin_checkpoint():
    p = _pron(checkpoint_12m={"tipo_metrica": "revenue", "valor": 125.0, "period_end": "2027-12-10"})
    r = error_checkpoint(p, r_real=110.0)
    assert r["estado"] == OK and abs(r["error"] - (-0.12)) < 0.001     # (110−125)/125
    assert error_checkpoint(_pron(checkpoint_12m=None), r_real=110.0)["estado"] == UNKNOWN
    assert error_checkpoint(p, r_real=None)["estado"] == UNKNOWN       # XBRL ausente → UNKNOWN, no cero


def test_cagr_fail_closed():
    assert cagr(100, 200, 0) is None and cagr(0, 200, 3) is None and cagr(100, -5, 3) is None


def test_error_ingenuo_vara_de_habilidad():
    assert abs(error_ingenuo(100.0, 110.0) - 0.10) < 1e-9


# -------- rank correlation (habilidad) --------

def test_rank_correlation_ordena_bien():
    # proyectado y realizado ordenan igual → spearman ≈ 1
    pares = [(0.1, 0.12), (0.2, 0.25), (0.3, 0.28), (0.4, 0.5)]
    assert rank_correlation(pares) > 0.79
    assert rank_correlation([(0.1, 0.1), (0.2, 0.2)]) is None     # <3 pares


# -------- agregación (sesgo + MAE + mediana; por empresa primero) --------

def test_agregar_sesgo_mae_mediana():
    # Analista A: +30/−30 (sesgo 0, mae 30) peor que B: −5/−5 (sesgo −5, mae 5)
    obs = [{"arquetipo": "A", "ticker": "X", "estado": OK, "error": 0.30, "period_end": "p1"},
           {"arquetipo": "A", "ticker": "Y", "estado": OK, "error": -0.30, "period_end": "p1"},
           {"arquetipo": "B", "ticker": "Z", "estado": OK, "error": -0.05, "period_end": "p1"},
           {"arquetipo": "B", "ticker": "W", "estado": OK, "error": -0.05, "period_end": "p1"}]
    ag = {r["arquetipo"]: r for r in agregar(obs, por="arquetipo")}
    assert abs(ag["A"]["sesgo"]) < 1e-9 and abs(ag["A"]["mae"] - 0.30) < 1e-9
    assert abs(ag["B"]["sesgo"] - (-0.05)) < 1e-9 and abs(ag["B"]["mae"] - 0.05) < 1e-9
    assert ag["A"]["n_empresas"] == 2


def test_agregar_una_empresa_no_domina():
    # 5 reportes de X (todos +40%) + 1 de Y (0%): el promedio-por-empresa-primero da sesgo (0.40+0)/2 = 0.20,
    # no 0.33 (que sería si los 6 reportes pesaran igual y X dominara).
    obs = [{"arquetipo": "A", "ticker": "X", "estado": OK, "error": 0.40, "period_end": f"p{i}"} for i in range(5)]
    obs.append({"arquetipo": "A", "ticker": "Y", "estado": OK, "error": 0.0, "period_end": "q1"})
    r = agregar(obs, por="arquetipo")[0]
    assert abs(r["sesgo"] - 0.20) < 1e-9 and r["n_empresas"] == 2 and r["n_obs"] == 6


def test_agregar_excluye_unknown_e_inorganico():
    obs = [{"arquetipo": "A", "ticker": "X", "estado": OK, "error": 0.1, "period_end": "p1"},
           {"arquetipo": "A", "ticker": "Y", "estado": UNKNOWN, "error": None, "period_end": "p1"},
           {"arquetipo": "A", "ticker": "Z", "estado": OK, "error": 0.9, "inorganico": True, "period_end": "p1"}]
    r = agregar(obs, por="arquetipo")[0]
    assert r["n_empresas"] == 1 and abs(r["sesgo"] - 0.1) < 1e-9     # solo X


# -------- stores: dedup (mismo dossier N veces = 1; mismo reporte 2× = 1) --------

def test_dedup_pronostico_y_observacion(tmp_path):
    led = LedgerCalibracion(tmp_path / "pron.jsonl", tmp_path / "obs.jsonl")
    p = _pron()
    assert led.registrar_pronostico(p) is True
    assert led.registrar_pronostico(p) is False        # mismo forecast_id (dossier reusado) → NO duplica
    assert len(led.pronosticos()) == 1
    o = {"forecast_id": p.forecast_id, "period_end": "2027-03-31", "estado": OK, "error": -0.1}
    assert led.registrar_observacion(o) is True
    assert led.registrar_observacion(dict(o)) is False  # mismo reporte 2× → 1 observación
    assert len(led.observaciones()) == 1
