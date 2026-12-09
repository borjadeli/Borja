"""Estacionamiento en ETFs temáticos (r7a #1): el residual sin margen de seguridad va a ETFs, nunca a nombres;
se desarma primero al aparecer un nombre; y los ETFs no cuentan como posición en el IPS."""
from backend.agentes.estacionamiento import (aplicar_estacionamiento, pesos_canasta_fija,
                                             pesos_estacionamiento, tickers_parking)
from backend.agentes.ips import ContextoTicker, IPS

_CFG = {
    "estacionamiento": {
        "activo": True, "etf_default": "SPY",
        "etfs_por_cluster": {"nuclear": "URA", "semis": "SMH", "defensa": "ITA"},
    }
}

# Parte D paso 1: canasta estratégica de pesos FIJOS del operador (reemplaza el reparto por clusters_peso).
_CFG_CANASTA = {
    "estacionamiento": {
        "activo": True, "etf_default": "SPY",
        "etfs_por_cluster": {"nuclear": "URA", "semis": "SMH"},     # presente pero IGNORADO si hay canasta
        "canasta_default": {"SMH": 0.30, "URA": 0.25, "ITA": 0.20, "COPX": 0.15, "SPY": 0.10},
    }
}


def test_tickers_parking():
    assert tickers_parking(_CFG) == {"URA", "SMH", "ITA", "SPY"}


def test_tickers_parking_incluye_canasta():
    assert tickers_parking(_CFG_CANASTA) == {"SMH", "URA", "ITA", "COPX", "SPY"}


def test_pesos_canasta_fija_normaliza():
    # residual 0.5 repartido por pesos fijos que suman 1.0
    out = pesos_canasta_fija(0.5, {"SMH": 0.30, "URA": 0.25, "ITA": 0.20, "COPX": 0.15, "SPY": 0.10})
    assert out == {"SMH": 0.15, "URA": 0.125, "ITA": 0.10, "COPX": 0.075, "SPY": 0.05}
    assert abs(sum(out.values()) - 0.5) < 1e-9
    assert pesos_canasta_fija(0.0, {"SMH": 1.0}) == {}        # sin residual → vacío


def test_canasta_fija_manda_sobre_clusters_peso():
    """Con canasta_default, el residual se reparte por los pesos FIJOS — NO por clusters_peso (pro-cíclico)."""
    # clusters_peso sesgado a semis; la canasta igual reparte por sus pesos fijos
    finales, caja = aplicar_estacionamiento({"OKLO": 0.5}, {"semis": 99.0, "nuclear": 1.0}, _CFG_CANASTA)
    # residual 0.5 por la canasta fija: SMH 0.15, URA 0.125, ITA 0.10, COPX 0.075, SPY 0.05
    assert finales["SMH"] == 0.15 and finales["URA"] == 0.125 and finales["COPX"] == 0.075
    assert abs(caja) < 1e-6                                   # todo invertido (nombres + canasta)


def test_sin_nombres_el_residual_va_a_etfs():
    # sin nombres con margen de seguridad → todo el residual a ETFs ponderados por cluster, NADA a nombres
    finales, caja = aplicar_estacionamiento({}, {"nuclear": 2.0, "semis": 1.0}, _CFG)
    assert set(finales) == {"URA", "SMH"}
    assert abs(finales["URA"] - 2 / 3) < 1e-6 and abs(finales["SMH"] - 1 / 3) < 1e-6
    assert abs(caja) < 1e-6                                   # desplegado 100% en ETFs
    assert all(not tk.isalpha() or tk in ("URA", "SMH") for tk in finales)  # no hay nombres


def test_aparece_nombre_se_desarma_el_etf():
    clusters = {"nuclear": 1.0}
    sin = aplicar_estacionamiento({}, clusters, _CFG)[0]
    con = aplicar_estacionamiento({"OKLO": 0.6}, clusters, _CFG)[0]
    assert sin["URA"] == 1.0                                  # sin nombres: todo al ETF
    assert con["OKLO"] == 0.6 and abs(con["URA"] - 0.4) < 1e-6   # el nombre entra, el ETF se achica (no la caja)


def test_caja_macro_no_se_aparca():
    # la caja macro-justificada NO se parkea: residual = 1 − nombres − caja_macro
    finales, caja = aplicar_estacionamiento({"MP": 0.3}, {"nuclear": 1.0}, _CFG, caja_macro=0.2)
    assert abs(finales["URA"] - 0.5) < 1e-6 and abs(caja - 0.2) < 1e-6


def test_estacionamiento_inactivo_no_agrega_etfs():
    finales, caja = aplicar_estacionamiento({"MP": 0.3}, {"nuclear": 1.0}, {"estacionamiento": {"activo": False}})
    assert finales == {"MP": 0.3} and abs(caja - 0.7) < 1e-6


def test_cluster_sin_etf_va_al_default():
    out = pesos_estacionamiento(1.0, {"biotech": 1.0}, etfs_por_cluster={"nuclear": "URA"}, etf_default="SPY")
    assert out == {"SPY": 1.0}


def test_ips_excluye_etfs_de_max_posiciones():
    ips = IPS(cfg={"max_posiciones": 3, "peso_max_nombre": 1.0,
                   "estacionamiento": {"activo": True, "etf_default": "SPY",
                                       "etfs_por_cluster": {"nuclear": "URA"}}})
    ctx: dict = {}
    # 3 nombres + 1 ETF de parking → NO viola max_posiciones (el ETF no cuenta)
    pesos = {"A": 0.2, "B": 0.2, "C": 0.2, "URA": 0.4}
    assert not any(v.regla == "max_posiciones" for v in ips.validar(pesos, ctx, caja=0.0))
    # 4 nombres + ETF → sí viola (4 > 3), el ETF sigue sin contar
    pesos2 = {"A": 0.2, "B": 0.2, "C": 0.2, "D": 0.1, "URA": 0.3}
    assert any(v.regla == "max_posiciones" for v in ips.validar(pesos2, ctx, caja=0.0))


def test_runner_estaciona_residual_en_etfs():
    # el runner aparca el residual que el PM no desplegó, ponderado por el sector de los nombres con convicción
    from backend.agentes.ips import ContextoTicker, IPS
    from backend.agentes.orquestador_decision import ResultadoDecision
    from backend.agentes.runner_semanal import RunnerSemanal

    class _Dec:
        ips = IPS(cfg={"estacionamiento": {"activo": True, "etf_default": "SPY",
                                           "etfs_por_cluster": {"nuclear": "URA", "semis": "SMH"}}})
    r = RunnerSemanal.__new__(RunnerSemanal)       # evita __init__ (solo usamos _estacionar)
    r.decision = _Dec()
    res = ResultadoDecision(pesos_objetivo={}, pesos_finales={"OKLO": 0.3}, caja_final=0.7,
                            clip="none", no_action=False)
    r._estacionar(res, {"OKLO": ContextoTicker(sector="nuclear")})
    assert res.pesos_finales["OKLO"] == 0.3
    assert abs(res.pesos_finales["URA"] - 0.7) < 1e-6      # residual → URA (sector nuclear del único nombre)
    assert abs(res.caja_final) < 1e-6


def test_runner_canasta_fija_despliega_sin_clusters():
    # r13 B8: con canasta fija y SIN clusters (contexto sin sectores), la canasta igual se despliega
    # (antes cortaba antes de tiempo y el residual quedaba en caja).
    from backend.agentes.ips import ContextoTicker, IPS
    from backend.agentes.orquestador_decision import ResultadoDecision
    from backend.agentes.runner_semanal import RunnerSemanal

    class _Dec:
        ips = IPS(cfg={"estacionamiento": {"activo": True, "etf_default": "SPY",
                                           "canasta_default": {"SMH": 0.60, "URA": 0.40}}})
    r = RunnerSemanal.__new__(RunnerSemanal)
    r.decision = _Dec()
    res = ResultadoDecision(pesos_objetivo={}, pesos_finales={}, caja_final=1.0, clip="none", no_action=False)
    r._estacionar(res, {})                                   # contexto vacío → sin clusters
    assert abs(res.pesos_finales["SMH"] - 0.60) < 1e-6 and abs(res.pesos_finales["URA"] - 0.40) < 1e-6
    assert abs(res.caja_final) < 1e-6                         # la canasta absorbió el residual, no quedó en caja


def test_runner_respeta_caja_objetivo_del_pm():
    # r13 caja deliberada: el PM decide dejar 20% en caja PURA → NO se aparca; solo el resto va a la canasta.
    from backend.agentes.ips import ContextoTicker, IPS
    from backend.agentes.orquestador_decision import ResultadoDecision
    from backend.agentes.runner_semanal import RunnerSemanal

    class _Dec:
        ips = IPS(cfg={"estacionamiento": {"activo": True, "etf_default": "SPY",
                                           "canasta_default": {"SMH": 1.0}}})
    r = RunnerSemanal.__new__(RunnerSemanal)
    r.decision = _Dec()
    res = ResultadoDecision(pesos_objetivo={}, pesos_finales={"OKLO": 0.5}, caja_final=0.5,
                            clip="none", no_action=False)
    r._estacionar(res, {"OKLO": ContextoTicker(sector="nuclear")}, caja_objetivo=0.2)
    assert abs(res.pesos_finales["SMH"] - 0.3) < 1e-6      # residual = 1 − 0.5 nombres − 0.2 caja → canasta
    assert abs(res.caja_final - 0.2) < 1e-6                # la caja que el PM pidió se respeta (no se aparca)


def test_runner_sin_nombres_diversifica_por_universo():
    from backend.agentes.ips import ContextoTicker, IPS
    from backend.agentes.orquestador_decision import ResultadoDecision
    from backend.agentes.runner_semanal import RunnerSemanal

    class _Dec:
        ips = IPS(cfg={"estacionamiento": {"activo": True, "etf_default": "SPY",
                                           "etfs_por_cluster": {"nuclear": "URA", "semis": "SMH"}}})
    r = RunnerSemanal.__new__(RunnerSemanal)
    r.decision = _Dec()
    res = ResultadoDecision(pesos_objetivo={}, pesos_finales={}, caja_final=1.0, clip="none", no_action=False)
    ctx = {"A": ContextoTicker(sector="nuclear"), "B": ContextoTicker(sector="semis")}
    r._estacionar(res, ctx)
    assert abs(res.pesos_finales["URA"] - 0.5) < 1e-6 and abs(res.pesos_finales["SMH"] - 0.5) < 1e-6
