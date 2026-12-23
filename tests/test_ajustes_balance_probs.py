"""Auditoría tanda 2 (IA1+IA2), puntos 1 y 4:
1. los ajustes del balance de HOY salen del FCF a un campo explícito (`ajustes_balance`) que el código aplica UNA vez;
4. cada probabilidad declara su fundamento (`justificacion_prob`) y el PM ve si la zona depende de pocos puntos de P(bear).
"""
from dataclasses import dataclass, field

from backend.agentes import schemas as sc
from backend.agentes.ficha import (aplicar_ajustes_balance, backfill_desde_dossier, sensibilidad_prob_bear,
                                   texto_ajustes_balance)
from backend.agentes.verificador import notas_probabilidades, revisar_ajustes_balance, verificar

SEC = "https://www.sec.gov/Archives/edgar/data/1/000001/10q.htm"
PR = "https://ir.empresa.com/news/press-release-atm"
BLOG = "https://seekingalpha.com/article/x"


@dataclass
class _Inv:
    analyst_classification: str = "satelite"


@dataclass
class _E:
    nombre: str
    metrica_terminal: float
    multiplo_salida: float
    anios: int
    prob: float
    fcf_cumulative: float = 0.0


@dataclass
class _Fals:
    afirmacion: str = "no llega"
    fecha_limite: str = "2027-06-30"


@dataclass
class _D:
    escenarios: list
    ajustes_balance: list = field(default_factory=list)
    invertibilidad: _Inv = field(default_factory=_Inv)
    falsador: object = field(default_factory=_Fals)
    dilucion_esperada_pct: float = 0.0
    negocio_y_posicion_cuello: str = "x"
    variant: object = None


def _esc(fcf=0.0, probs=(0.25, 0.50, 0.25)):
    return [_E("bear", 200e6, 5, 4, probs[0], fcf), _E("base", 500e6, 8, 4, probs[1], fcf),
            _E("bull", 900e6, 12, 4, probs[2], fcf)]


def _aj(tipo, monto, *, acciones=0.0, url=SEC, ancla=None, concepto="c"):
    return sc.AjusteBalance(concepto=concepto, tipo=tipo, monto_usd=monto, acciones=acciones, source_url=url,
                            ancla_memo=ancla)


# ---- punto 1: el código aplica cada tipo UNA vez, con el signo que da el tipo ----

def test_cada_tipo_mueve_deuda_caja_y_acciones():
    d = _D(_esc(), [_aj("caja_no_disponible", 300e6), _aj("pasivo_tipo_deuda", 100e6),
                    _aj("caja_adicional", 50e6, acciones=2e6)])
    dn, acc, caja, reg, mot = aplicar_ajustes_balance(d, deuda_neta=-400e6, acciones=100e6, caja=500e6)
    assert dn == -400e6 + 300e6 + 100e6 - 50e6
    assert caja == 500e6 - 300e6 + 50e6
    assert acc == 102e6
    assert all(r["aplicado"] for r in reg) and mot == []


def test_sacar_el_ajuste_del_fcf_da_el_mismo_valor():
    # el caso OSCR/HIMS: el mismo ajuste dentro del FCF (cómo venía) o declarado aparte da el MISMO E[V] (medido en
    # real 2026-12-21: OSCR $26,95 y HIMS $14,62 idénticos). Cambia lo que se VE, no el número.
    viejo = _D(_esc(fcf=-300e6))
    nuevo = _D(_esc(fcf=0.0), [_aj("caja_no_disponible", 300e6)])
    kw = dict(deuda_neta=-400e6, acciones=100e6, precio=30.0, caja=500e6)
    f0, f1 = backfill_desde_dossier("X", viejo, **kw), backfill_desde_dossier("X", nuevo, **kw)
    assert abs(f0.puente.e_v - f1.puente.e_v) < 1e-6 and f0.latido.zona == f1.latido.zona
    assert f1.deuda_neta == -100e6 and f1.ajustes_balance[0]["aplicado"] is True
    assert f1.estado == "VIGENTE"                       # un ajuste válido NO bloquea la ficha


def test_dossier_legacy_sin_ajustes_no_cambia_nada():
    f = backfill_desde_dossier("X", _D(_esc()), deuda_neta=-400e6, acciones=100e6, precio=30.0, caja=500e6)
    assert f.deuda_neta == -400e6 and f.acciones == 100e6 and f.ajustes_balance == []
    # y un Dossier pydantic legacy (JSON sin los campos nuevos) valida con defaults vacíos
    assert sc.Dossier.model_fields["ajustes_balance"].default_factory() == []
    assert sc.EscenarioValuacion(nombre="bear", metrica_terminal=1.0, tipo_metrica="ebitda", multiplo_salida=1.0,
                                 anios=3, prob=0.3).justificacion_prob is None


def test_monto_negativo_no_se_aplica_y_la_ficha_no_es_comprable():
    # doc 101 §3.2: un error de signo se RECHAZA, no se corrige en silencio.
    d = _D(_esc(), [_aj("caja_no_disponible", -300e6)])
    f = backfill_desde_dossier("X", d, deuda_neta=-400e6, acciones=100e6, precio=30.0, caja=500e6)
    assert f.deuda_neta == -400e6 and f.ajustes_balance[0]["aplicado"] is False
    assert f.estado == "EN_REVISION" and any("signo inválido" in m for m in f.motivos_revision)


def test_caja_no_disponible_mayor_que_la_caja_no_se_aplica():
    # no puede haber más caja retenida que caja: error de escala → no se ajusta, se marca para reconciliar.
    d = _D(_esc(), [_aj("caja_no_disponible", 6_578.69e9)])    # escrito en miles de millones por error
    f = backfill_desde_dossier("X", d, deuda_neta=-7_056e6, acciones=310e6, precio=25.0, caja=7_488e6)
    assert f.deuda_neta == -7_056e6 and f.estado == "EN_REVISION"
    assert any("probable error de escala" in (r["motivo"] or "") for r in f.ajustes_balance)


def test_ajuste_rechazado_por_el_verificador_no_se_aplica():
    # R6 simétrico (23-12): se rechaza por FIDELIDAD (el ancla no está en el memo), no por la dirección del ajuste
    memo = "Después del cierre la compañía levantó $620 million vía ATM en octubre."
    d = _D(_esc(), [_aj("caja_adicional", 620e6, acciones=40e6, url=BLOG, ancla="levantó 900 millones")])
    rech, notas = revisar_ajustes_balance(d.ajustes_balance, memo=memo)
    assert rech == [0] and "NO aplicado" in notas[0]
    f = backfill_desde_dossier("X", d, deuda_neta=100e6, acciones=100e6, precio=30.0, caja=500e6,
                               ajustes_rechazados=rech)
    assert f.deuda_neta == 100e6 and f.acciones == 100e6 and f.ajustes_balance[0]["aplicado"] is False


# ---- punto 1: el Verificador chequea cada componente ----

def test_caja_adicional_necesita_fuente_y_ancla_en_el_memo():
    memo = "Después del cierre la compañía levantó $620 million vía ATM en octubre."
    ok = _aj("caja_adicional", 620e6, url=PR, ancla="levantó $620 million vía ATM")
    sin_ancla = _aj("caja_adicional", 620e6, url=PR, ancla="levantó 700 millones")
    assert revisar_ajustes_balance([ok], memo=memo) == ([], [])
    assert revisar_ajustes_balance([sin_ancla], memo=memo)[0] == [0]
    assert revisar_ajustes_balance([_aj("caja_adicional", 620e6, url=PR, ancla=None)], memo=memo)[0] == [0]


def test_ajuste_conservador_sin_respaldo_se_aplica_con_nota():
    rech, notas = revisar_ajustes_balance([_aj("pasivo_tipo_deuda", 733.9e6, url=BLOG)], memo=None)
    assert rech == [] and "aplicado, con respaldo a ponderar" in notas[0]


def test_r6_mismo_estandar_en_las_dos_direcciones():
    """Auditoría tanda 4 (IA1+IA2, H4 CSU.TO): +$769M rechazados y $811M de pasivos aceptados con la MISMA objeción de
    fuente. Ahora: fuente no primaria → se aplica con nota EN LAS DOS direcciones; sin ancla → se rechaza en las dos."""
    memo = "Asseco a valor de mercado $663M. Holdbacks por $590M."
    fav = _aj("caja_adicional", 663e6, url=BLOG, ancla="Asseco a valor de mercado $663M")
    adv = _aj("pasivo_tipo_deuda", 590e6, url=BLOG, ancla="Holdbacks por $590M")
    assert revisar_ajustes_balance([fav, adv], memo=memo)[0] == []
    fav_x = _aj("activo_no_operativo", 663e6, url=PR, ancla="no está")
    adv_x = _aj("pasivo_tipo_deuda", 590e6, url=PR, ancla="tampoco está")
    assert revisar_ajustes_balance([fav_x, adv_x], memo=memo)[0] == [0, 1]
    from backend.agentes.verificador import clase_por_url
    assert clase_por_url("https://dart.fss.or.kr/report/viewer.do?rcpNo=1") == "primaria_regulatoria"


# ---- punto 4: de dónde sale cada probabilidad ----

def _ev(nombre, prob, ancla=None, just=None):
    return sc.EscenarioValuacion(nombre=nombre, metrica_terminal=1e8, tipo_metrica="ebitda", multiplo_salida=8,
                                 anios=3, prob=prob, ancla_tasa_base=ancla, justificacion_prob=just)


def test_respaldo_de_probabilidades_distingue_tasa_base_juicio_y_nada():
    notas = notas_probabilidades([_ev("bull", 0.15, ancla="gr_sales_20_3y", just="22% de la cohorte; menos por deuda"),
                                  _ev("base", 0.50, just="juicio: guía cumplida 6 de 8 trimestres"),
                                  _ev("bear", 0.35)])
    assert "bull 15% = tasa base gr_sales_20_3y (22%" in notas[0] and "traslado explicado" in notas[0]
    assert "base 50% = juicio fundamentado" in notas[0] and "bear 35% = SIN fundamento" in notas[0]
    assert any(n.startswith("P(bear) SIN fundamento") for n in notas)
    # bear fundamentado → sin la nota aparte
    assert not any(n.startswith("P(bear)") for n in notas_probabilidades([_ev("bear", 0.3, just="valle 2 de 5 ciclos")]))


def test_verificar_devuelve_ajustes_rechazados_y_notas():
    meta = sc.AgentMeta(agent="analista", prompt_version="v1", model="claude-opus-5-5")
    esc = sc.Escenario(tesis="t", supuestos=["a"], contraste_con_calculadoras="vs T*")
    claim = sc.Claim(claim_id="c1", contenido="x", tipo="hecho", source_url="https://sec.gov/a", cited_text="c",
                     source_date="2026-01-01", known_at="2026-01-01", materiality="central",
                     verification="confirmed_by_filing")
    vara = sc.VaraExterna(tipo="competitivo", metrica="m", umbral="u", comparador="c", fuente_medicion="f",
                          accion_si_dispara="a")
    d = sc.Dossier(meta=meta, ticker="IREN", negocio_y_posicion_cuello="x", claims=[claim],
                   tesis_claims_soporte=["c1"], valuacion_que_exige_el_precio="T*", bull=esc, bear=esc,
                   falsador=sc.Falsador(afirmacion="a", fecha_limite="2099-01-01", que_lo_mataria="q",
                                        vara_externa=vara),
                   conviccion_0_1=0.5, escenarios=[_ev("bear", 0.35)],
                   ajustes_balance=[_aj("caja_adicional", 2_256e6, url=BLOG, concepto="caja restringida")])
    r = verificar(d, ["https://sec.gov/a"])
    assert r.ajustes_rechazados == []                 # R6 simétrico: fuente no primaria → se aplica con nota
    assert any("caja restringida" in n and "respaldo a ponderar" in n for n in r.notas)
    assert any(n.startswith("P(bear) SIN fundamento") for n in r.notas)


# ---- punto 4: ¿la zona depende de pocos puntos de P(bear)? ----

def test_sensibilidad_marca_solo_cuando_cambia_la_zona():
    base = _D(_esc())
    kw = dict(deuda_neta=0.0, acciones=100e6, caja=None)
    f = backfill_desde_dossier("X", base, precio=40.0, **kw)
    # buscar un precio en la frontera: el gatillo de compra de hoy; un poco abajo es COMPRA y +10pp de bear lo saca
    p = f.gatillos.compra * 0.98
    g = backfill_desde_dossier("X", base, precio=p, **kw)
    assert g.latido.zona == "COMPRA"
    txt = sensibilidad_prob_bear(g)
    assert txt and "con P(bear) 35% sería MANTENER" in txt
    # lejos de la frontera (muy barata) → robusta → None
    assert sensibilidad_prob_bear(backfill_desde_dossier("X", base, precio=p * 0.3, **kw)) is None


def test_packet_muestra_ajustes_y_sensibilidad():
    from backend.agentes.packet_pm import construir_packet, render_packet
    d = _D(_esc(), [_aj("caja_no_disponible", 300e6, concepto="float regulado")])
    f = backfill_desde_dossier("OSCR", d, deuda_neta=-400e6, acciones=100e6, precio=30.0, caja=500e6)
    assert "−$300M float regulado" in texto_ajustes_balance(f)
    txt = render_packet(construir_packet(fichas={"OSCR": f}, posiciones={"OSCR": 0.05}, caja_pct=0.9, equity=1e6))
    assert "⚖ ajustes del balance inicial" in txt and "float regulado" in txt


# ---- circuito: el rechazo del Verificador llega a la ficha por el camino real ----

def test_escribir_ficha_respeta_los_rechazos_y_persiste_los_ajustes(tmp_path):
    from backend.agentes.ficha_store import StoreFichas, escribir_ficha_desde_dossier
    d = _D(_esc(), [_aj("caja_adicional", 620e6, acciones=40e6, url=BLOG), _aj("pasivo_tipo_deuda", 100e6)])
    store = StoreFichas(tmp_path / "f.json")
    f = escribir_ficha_desde_dossier("IREN", d, "pass", store=store, ajustes_rechazados=[0],
                                     datos={"acciones": 100e6, "deuda_neta": 0.0, "precio": 30.0, "caja": 500e6})
    assert f.deuda_neta == 100e6 and f.acciones == 100e6
    g = StoreFichas(tmp_path / "f.json").get("IREN")                 # sobrevive el round-trip
    assert [a["aplicado"] for a in g.ajustes_balance] == [False, True]


def test_ingesta_del_goteo_pasa_los_rechazos_del_verificador_real(monkeypatch):
    import backend.agentes.ficha_store as fs
    import ops.backfill_fichas as bf
    from ops import ingestar_dossier as ing
    from tests.test_ingestar_dossier import _Pack, _dossier
    monkeypatch.setattr(ing.dp, "ensamblar", lambda tk, as_of=None: _Pack())
    # el Verificador REAL (sin pack: los ajustes no dependen de él)
    monkeypatch.setattr(ing, "_verificar_contra_pack", lambda dossier, fuentes, *a, **k: verificar(dossier, fuentes))
    monkeypatch.setattr(ing, "hash_pack", lambda p: "h")

    class _Cache:
        def __init__(self, *a): pass
        def guardar(self, *a, **k): pass
    monkeypatch.setattr(ing, "CacheDossiers", _Cache)
    monkeypatch.setattr(bf, "_datos_de_pack", lambda tk, as_of=None: {})
    cap = {}
    monkeypatch.setattr(fs, "escribir_ficha_desde_dossier", lambda tk, dossier, vered, **k: cap.update(k) or None)
    d = _dossier("IREN")
    d.ajustes_balance = [_aj("pasivo_tipo_deuda", 311e6), _aj("caja_adicional", 2_256e6, url=BLOG)]
    ing.ingestar("IREN", d, ["https://sec.gov/a"], persistir=True)
    assert cap["ajustes_rechazados"] == []            # R6 simétrico: sin memo que contradiga, se aplica con nota


def test_deuda_ya_cancelada_baja_la_deuda_neta_sin_tocar_la_caja():
    """R10 (operador 23-12, IA2; EXE $875M): deuda que el pack cuenta y ya no existe → tipo propio, no 'caja'."""
    d = _D(_esc(), [_aj("deuda_ya_cancelada", 875e6)])
    dn, acc, caja, reg, mot = aplicar_ajustes_balance(d, deuda_neta=5_475e6, acciones=230e6, caja=118e6)
    assert round(dn / 1e6) == 4_600 and caja == 118e6 and reg[0]["aplicado"] is True
