"""PM Decision Packet (r9, doc 80 §G · P2): armado determinista con corte congelado + alertas."""
from dataclasses import dataclass
from datetime import date

from backend.agentes.ficha import backfill_desde_dossier, recalcular
from backend.agentes.oportunidad import FilaScore
from backend.agentes.packet_pm import (PaquetePM, ResumenPosicion, construir_packet,
                                        mesa_asignacion, render_packet)

_ESC = [{"nombre": "bear", "metrica_terminal": 200e6, "multiplo_salida": 5, "anios": 4, "prob": 0.25},
        {"nombre": "base", "metrica_terminal": 500e6, "multiplo_salida": 8, "anios": 4, "prob": 0.50},
        {"nombre": "bull", "metrica_terminal": 900e6, "multiplo_salida": 12, "anios": 4, "prob": 0.25}]


@dataclass
class _Inv:
    analyst_classification: str


@dataclass
class _E:
    nombre: str
    metrica_terminal: float
    multiplo_salida: float
    anios: int
    prob: float


@dataclass
class _Fals:
    afirmacion: str
    fecha_limite: str


@dataclass
class _Dossier:
    invertibilidad: _Inv
    escenarios: list
    falsador: object
    dilucion_esperada_pct: float = 0.0
    negocio_y_posicion_cuello: str = "Proveedor del cuello X."


def _ficha(ticker, precio, clase="satelite"):
    d = _Dossier(_Inv(clase), [_E(**e) for e in _ESC], _Fals("no logra el contrato", "2027-06-30"))
    return backfill_desde_dossier(ticker, d, deuda_neta=0.0, acciones=100e6, precio=precio)


def test_packet_arma_posiciones_banca_y_alertas():
    held = _ficha("MP", 50.0)        # caro → zona RECORTE → alerta de recorte
    banca = _ficha("OKLO", 18.0)     # barato → zona COMPRA (no tenencia) → candidata a entrada
    fichas = {"MP": held, "OKLO": banca}
    scores = [FilaScore("NUEVA", "nuclear", 0.8, 0.9, 0.7, 0.5, 1.0)]
    pack = construir_packet(fichas=fichas, posiciones={"MP": 0.06}, caja_pct=0.5, equity=100000.0,
                            scores=scores, decisiones_previas=[{"ticker": "MP", "accion": "mantener", "tesis": "x"}],
                            as_of=date(2026, 11, 13))
    assert pack.data_cutoff == "2026-11-13"                    # corte congelado
    assert [r.ticker for r in pack.posiciones] == ["MP"] and pack.posiciones[0].zona == "RECORTE"
    assert [r.ticker for r in pack.banca_en_zona] == ["OKLO"]  # ficha en COMPRA, no tenencia
    assert any(a["tipo"] == "recorte" and a["ticker"] == "MP" for a in pack.alertas)
    assert any(a["tipo"] == "entrada" and a["ticker"] == "OKLO" for a in pack.alertas)
    assert [o["ticker"] for o in pack.oportunidades_top] == ["NUEVA"]   # ficha-less top score


def test_render_memoria_por_nombre_capa1():
    """Capa 1 (Parte C + r13 B2/B5): muestra tesis ORIGINAL de entrada + última (con si se ejecutó) + falsador
    (marcado vencido). NO muestra objeciones (no atribuidas por ticker). Sin precio de entrada."""
    memoria = [{"ticker": "OKLO",
                "original": {"ciclo": "2026-10-01", "tesis": "SMR con offtake contratado"},
                "ultima": {"ciclo": "2026-11-01", "accion": "aumentar", "tesis": "aceleró el backlog",
                           "conviccion": 0.8, "ejecutada": False},
                "falsador": {"afirmacion": "se frena el backlog", "fecha": "2026-01-01", "vencido": True}}]
    pack = construir_packet(fichas={}, posiciones={}, caja_pct=1.0, equity=100000.0,
                            decisiones_previas=memoria, as_of=date(2026, 11, 13))
    txt = render_packet(pack)
    assert "MEMORIA POR NOMBRE" in txt
    assert "tesis ORIGINAL de entrada (2026-10-01)" in txt and "SMR con offtake" in txt
    assert "última (2026-11-01): aumentar [NO ejecutada" in txt      # el PM ve que el gate la frenó (B5)
    assert "tu falsador: se frena el backlog" in txt and "VENCIDO" in txt   # falsador vencido marcado (B5)
    assert "objeciones del Auditor" not in txt                        # B2: no se muestran (mal atribuidas)


def _rp(tk, peso, ret, bear, zona="MANTENER"):
    return ResumenPosicion(ticker=tk, peso=peso, nivel="CORE", estado_tesis="VIGENTE", zona=zona,
                           retorno_esperado=ret, perdida_bear=bear, exige_el_precio=None, precio=10.0,
                           gatillo_compra=8.0, gatillo_recorte=15.0)


def test_mesa_asignacion_compara_ordena_y_baseline():
    """Parte D paso 2: tenencias + candidatas + canasta + caja en UNA tabla, ordenada por ret/riesgo
    (información, no decisión), con la canasta y la caja como baseline al final."""
    pack = PaquetePM(as_of="2026-11-13", data_cutoff="2026-11-13", equity=100000.0, caja_pct=0.3, etf_pct=0.2,
                     posiciones=[_rp("AAA", 0.10, 0.20, -0.40),    # ret/riesgo 0.5
                                 _rp("BBB", 0.10, 0.30, -0.30)],   # ret/riesgo 1.0
                     banca_en_zona=[_rp("CCC", 0.0, 0.15, -0.10, zona="COMPRA")])  # ret/riesgo 1.5
    mesa = mesa_asignacion(pack)
    alpha = [f["ticker"] for f in mesa if f["ticker"] not in ("CANASTA ETF", "CAJA")]
    assert alpha == ["CCC", "BBB", "AAA"]                  # ordenado por ret/riesgo desc
    assert mesa[0]["ret_riesgo"] == 1.5
    assert [f["ticker"] for f in mesa[-2:]] == ["CANASTA ETF", "CAJA"]   # baseline al final
    assert mesa[-2]["peso"] == 0.2 and mesa[-1]["peso"] == 0.3
    txt = render_packet(pack)
    assert "MESA DE ASIGNACIÓN" in txt and "EN LUGAR DE QUÉ" in txt
    assert "CANASTA ETF" in txt and "CAJA" in txt


def test_mesa_ret_riesgo_none_si_falta_bear():
    pack = PaquetePM(as_of="2026-11-13", data_cutoff="2026-11-13", equity=100000.0, caja_pct=0.5, etf_pct=0.0,
                     posiciones=[_rp("AAA", 0.10, 0.20, None)])
    fila = mesa_asignacion(pack)[0]
    assert fila["ret_riesgo"] is None                      # sin bear numérico, no inventa el ratio


def test_render_memoria_formato_legacy_sigue_andando():
    """Backward-compat: si llega el formato viejo (accion+tesis plano), el render no rompe."""
    pack = construir_packet(fichas={}, posiciones={}, caja_pct=1.0, equity=100000.0,
                            decisiones_previas=[{"ticker": "MP", "accion": "mantener", "tesis": "x"}])
    txt = render_packet(pack)
    assert "MP: mantener" in txt


def test_shortlist_muestra_datos_economicos_crudos():
    # P1 visibilidad (triangulación): el PM debe ver los datos que producen el score, no solo el score.
    fs = FilaScore("NUEVA", "nuclear", 0.8, 0.9, 0.7, 0.6, 1.0,
                   brecha_raw=0.12, runway_meses=18, market_cap=5e9, ev_ventas=3.4, crecimiento_yoy=0.40)
    pack = construir_packet(fichas={}, posiciones={}, caja_pct=1.0, equity=100000.0, scores=[fs])
    o = pack.oportunidades_top[0]
    assert o["ev_ventas"] == 3.4 and o["brecha_raw"] == 0.12 and o["market_cap"] == 5e9
    txt = render_packet(pack)
    assert "EV/ventas 3.4x" in txt and "brecha 12%" in txt and "mkt_cap $5.0B" in txt


def test_radar_muestra_vigentes_fuera_de_zona_compra():
    # auditoría: una ficha VIGENTE que NO es tenencia y NO está en COMPRA aparece en el RADAR (antes desaparecía).
    radar_f = _ficha("CRDO", 50.0)                   # caro → zona MANTENER/RECORTE (no COMPRA)
    assert radar_f.latido.zona in ("MANTENER", "RECORTE")
    pack = construir_packet(fichas={"CRDO": radar_f}, posiciones={}, caja_pct=0.9, equity=100000.0)
    assert [r.ticker for r in pack.radar] == ["CRDO"]
    assert [r.ticker for r in pack.banca_en_zona] == []        # no está en COMPRA → no es banca
    assert "RADAR" in render_packet(pack)


def test_packet_marca_tesis_no_vigente():
    held = _ficha("MP", 50.0)
    held.estado = "VENCIDA"
    pack = construir_packet(fichas={"MP": held}, posiciones={"MP": 0.06}, caja_pct=0.5, equity=100000.0)
    assert any(a["tipo"] == "tesis" and "VENCIDA" in a["detalle"] for a in pack.alertas)


def test_recorte_sobre_tesis_vieja_exige_refresh():
    # #2 (doc 80 §F): zona RECORTE (precio, reloj rápido) + tesis NO vigente (reloj lento) → la señal de venta
    # por valuación se apoya en un V_i viejo; el packet marca requiere_refresh y NO corta al ganador por stale.
    held = _ficha("MP", 50.0)        # caro → zona RECORTE
    assert held.latido.zona in ("RECORTE", "SALIDA")
    held.estado = "VENCIDA"
    pack = construir_packet(fichas={"MP": held}, posiciones={"MP": 0.06}, caja_pct=0.5, equity=100000.0)
    rec = [a for a in pack.alertas if a["tipo"] == "recorte" and a["ticker"] == "MP"]
    assert rec and rec[0]["requiere_refresh"] is True and "SIN REFRESCAR" in rec[0]["detalle"]
    # con tesis VIGENTE la misma zona NO exige refresh (el número es fresco)
    held.estado = "VIGENTE"
    pack2 = construir_packet(fichas={"MP": held}, posiciones={"MP": 0.06}, caja_pct=0.5, equity=100000.0)
    rec2 = [a for a in pack2.alertas if a["tipo"] == "recorte" and a["ticker"] == "MP"]
    assert rec2 and rec2[0]["requiere_refresh"] is False


def test_packet_excluye_etf_de_posiciones():
    held = _ficha("MP", 50.0)
    pack = construir_packet(fichas={"MP": held}, posiciones={"MP": 0.06, "URA": 0.10}, caja_pct=0.3,
                            equity=100000.0, tickers_etf={"URA"})
    assert [r.ticker for r in pack.posiciones] == ["MP"]       # URA (ETF estacionamiento) no es tenencia
    assert pack.etf_pct == 0.10


def test_render_packet_texto():
    held = _ficha("MP", 50.0)
    pack = construir_packet(fichas={"MP": held}, posiciones={"MP": 0.06}, caja_pct=0.5, equity=100000.0)
    txt = render_packet(pack)
    assert "PAQUETE DE DECISIÓN" in txt and "MP" in txt and "TENENCIAS" in txt
