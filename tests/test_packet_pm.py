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
    variant: object = None


def _ficha(ticker, precio, clase="satelite", cargas=True):
    d = _Dossier(_Inv(clase), [_E(**e) for e in _ESC], _Fals("no logra el contrato", "2027-06-30"))
    f = backfill_desde_dossier(ticker, d, deuda_neta=0.0, acciones=100e6, precio=precio)
    if cargas:     # las fichas de la plantilla vigente traen cargas de factor (sin ellas el gate no deja abrir)
        f.factores_carga = {"idiosincratico": 1.0}
    return f


def test_packet_ficha_en_compra_sin_cargas_de_factor_no_va_a_banca():
    """Tanda 3 (P0.3): una ficha VIGENTE en COMPRA SIN cargas de factor no la puede abrir el gate (fail-closed) → el
    packet NO la ofrece como candidata (antes el PM eligió ICHR y la orden murió en el gate, arrastrando a AG1.DE).
    Va a FICHAS NO COMPRABLES con el motivo, y hay alerta de datos."""
    sin = _ficha("ICHR", 18.0, cargas=False)
    con = _ficha("OKLO", 18.0)
    pack = construir_packet(fichas={"ICHR": sin, "OKLO": con}, posiciones={}, caja_pct=1.0, equity=100000.0,
                            as_of=date(2026, 12, 22))
    assert [r.ticker for r in pack.banca_en_zona] == ["OKLO"]
    nc = {r.ticker: r for r in pack.fichas_no_comprables}
    assert "ICHR" in nc and any("SIN cargas de factor" in m for m in nc["ICHR"].motivos_revision)
    assert any(a["ticker"] == "ICHR" and a["tipo"] == "datos" for a in pack.alertas)
    assert not any(a["ticker"] == "ICHR" and a["tipo"] == "entrada" for a in pack.alertas)
    assert "SIN cargas de factor" in render_packet(pack)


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
    assert not any(a["tipo"] == "entrada" for a in pack.alertas)   # 24-12: la zona es un dato, no una alerta (IA1 H2)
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


def _rp(tk, peso, ret, bear, zona="MANTENER", estado="VIGENTE"):
    return ResumenPosicion(ticker=tk, peso=peso, nivel="CORE", estado_tesis=estado, zona=zona,
                           retorno_esperado=ret, perdida_bear=bear, exige_el_precio=None, precio=10.0,
                           gatillo_compra=8.0, gatillo_recorte=15.0)


def test_mesa_asignacion_ordena_por_retorno_ficha_vieja_al_fondo():
    """r13 B6/B7: ordena por retorno esperado (unidad limpia, NO un cociente anual/total), downside separado,
    ficha no VIGENTE al fondo, canasta y caja como baseline al final."""
    pack = PaquetePM(as_of="2026-11-13", data_cutoff="2026-11-13", equity=100000.0, caja_pct=0.3, etf_pct=0.2,
                     posiciones=[_rp("AAA", 0.10, 0.20, -0.40),
                                 _rp("BBB", 0.10, 0.30, -0.30),
                                 _rp("OLD", 0.05, 0.99, -0.10, estado="EN_REVISION")],  # ret alto pero VIEJA
                     banca_en_zona=[_rp("CCC", 0.0, 0.15, -0.10, zona="COMPRA")])
    mesa = mesa_asignacion(pack)
    alpha = [f["ticker"] for f in mesa if f["ticker"] not in ("CANASTA ETF", "CAJA")]
    assert alpha == ["BBB", "AAA", "CCC", "OLD"]           # vigentes por ret desc; la vieja al fondo (B7)
    assert mesa[0]["downside"] == 0.30                     # downside = max(0,−bear), no un cociente (B6)
    assert "ret_riesgo" not in mesa[0]                     # el cociente mal calculado se SACÓ
    assert [f["ticker"] for f in mesa[-2:]] == ["CANASTA ETF", "CAJA"]
    txt = render_packet(pack)
    assert "downside" in txt and "ret/riesgo" not in txt
    assert "valuación vieja" in txt                        # la ficha no vigente queda marcada


def test_mesa_downside_none_y_nan_no_rompen():
    pack = PaquetePM(as_of="2026-11-13", data_cutoff="2026-11-13", equity=100000.0, caja_pct=0.5, etf_pct=0.0,
                     posiciones=[_rp("AAA", 0.10, 0.20, None),             # sin bear → downside None
                                 _rp("NAN", 0.10, float("nan"), -0.2)])     # ret NaN → tratado como sin dato
    mesa = mesa_asignacion(pack)
    porticker = {f["ticker"]: f for f in mesa}
    assert porticker["AAA"]["downside"] is None and porticker["AAA"]["ret_esp"] == 0.20
    assert porticker["NAN"]["ret_esp"] is None             # isfinite filtra el NaN, no rompe el orden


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
    assert "FICHAS VIGENTES QUE NO TENÉS" in render_packet(pack)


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


def test_variant_perception_llega_del_dossier_al_packet():
    """D5 (doc 95 §5): la variant perception del dossier viaja ficha→packet→render; sin ella no se renderiza."""
    v = {"consenso_mercado": "el mercado precia solo demanda de defensa",
         "vista_propia": "subestiman el price floor de DoD para NdPr", "evidencia_que_resuelve": "10-K FY27",
         "cuando": "2027-03"}
    d_con = _Dossier(_Inv("satelite"), [_E(**e) for e in _ESC], _Fals("x", "2027-06-30"), variant=v)
    con = backfill_desde_dossier("MP", d_con, deuda_neta=0.0, acciones=100e6, precio=50.0)
    assert con.variant and con.variant["vista_propia"].startswith("subestiman")

    sin = _ficha("OKLO", 50.0)              # dossier sin variant → None, no ensucia la ficha
    assert sin.variant is None

    pack = construir_packet(fichas={"MP": con, "OKLO": sin}, posiciones={"MP": 0.06, "OKLO": 0.06},
                            caja_pct=0.4, equity=100000.0)
    txt = render_packet(pack)
    assert "variant: nuestra vista: subestiman" in txt        # el PM VE la diferencia con el consenso
    assert "se resuelve 2027-03" in txt
    # OKLO no tiene variant → no aparece una línea variant para OKLO (solo 1 en todo el texto)
    assert txt.count("    variant:") == 1


def test_variant_vacia_no_se_propaga():
    """Una variant con todos los campos vacíos (Analista que no diferenció) se descarta → None."""
    d = _Dossier(_Inv("satelite"), [_E(**e) for e in _ESC], _Fals("x", "2027-06-30"),
                 variant={"consenso_mercado": "", "vista_propia": "   ", "evidencia_que_resuelve": ""})
    f = backfill_desde_dossier("MP", d, deuda_neta=0.0, acciones=100e6, precio=50.0)
    assert f.variant is None


def test_radar_ordenado_por_retorno_esperado_y_recorte_rotulado_para_no_tenencias():
    """Auditoría tanda 4 (IA1: ordenar por cercanía al gatillo ancla la atención; IA2: RECORTE en un nombre que no se
    tiene confunde). Operador 23-12."""
    a, b = _ficha("AAA", 50.0), _ficha("BBB", 40.0)        # BBB más barato → mayor retorno esperado
    pack = construir_packet(fichas={"AAA": a, "BBB": b}, posiciones={}, caja_pct=0.9, equity=100000.0)
    rets = [r.retorno_esperado for r in pack.radar]
    assert rets == sorted(rets, reverse=True)
    txt = render_packet(pack)
    assert "ordenadas por retorno esperado" in txt
    assert "[bajo 8%]" not in txt and "RADAR" not in txt and "BANCA" not in txt   # una sola mesa (IA1 H2, 24-12)


def test_packet_muestra_cada_escenario_con_el_puente_de_la_ficha():
    # IA2 (consulta forward-looking 23-12): la mesa mostraba retorno y downside sin upside, y el único "por escenario"
    # que veía el PM venía de un 2º motor. Ahora cada ficha trae su línea con el puente de la ficha (el de la zona).
    f = _ficha("OKLO", 18.0)
    pack = construir_packet(fichas={"OKLO": f}, posiciones={}, caja_pct=1.0, equity=100000.0)
    txt = render_packet(pack)
    va = f.puente.valor_accion
    assert "puente de la ficha" in txt
    assert f"bull ${va['bull']:,.2f} ({va['bull'] / 18.0:.2f}x, p25)" in txt and f"E[V] ${f.puente.e_v:,.2f}" in txt


def test_una_sola_mesa_con_el_mismo_formato_para_compra_y_fuera_de_zona():
    # auditoría capa de decisión (IA1 H2 = IA2 1.2, 24-12): la de zona COMPRA y la de fuera de zona salen en la MISMA
    # sección, con el mismo formato (tesis/falsador), ordenadas por retorno; precios en US$.
    pack = construir_packet(fichas={"OKLO": _ficha("OKLO", 18.0), "CRDO": _ficha("CRDO", 50.0)}, posiciones={},
                            caja_pct=0.9, equity=100000.0)
    txt = render_packet(pack)
    sec = txt.split("FICHAS VIGENTES QUE NO TENÉS", 1)[1].split("\n\n", 1)[0]
    assert "OKLO" in sec and "CRDO" in sec and "US$" in sec
    assert "ENTRAR (en zona)" not in txt and "CANDIDATA (no la tenés)" in txt
