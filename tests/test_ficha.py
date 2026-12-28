"""Ficha viva (r9, doc 80 §F): puente, zonas/gatillos y el caso del operador (cara → cae → COMPRA sin re-deep)."""
from dataclasses import dataclass

from backend.agentes.ficha import (EscenarioF, Instrumento, backfill_desde_dossier, bajo_caja_neta,
                                    calcular_puente, cash_bridge_ok, cash_terminal, recalcular,
                                    resolver_instrumentos, valor_accion)


def test_recompra_achica_acciones_y_sube_valor():
    # NNDM (bache del cruce): una recompra baja la caja (en distributions) Y retira acciones (buyback_shares).
    # Comprar barato achica el denominador → sube V/acción. Sin buyback_shares sería pura destrucción.
    base = EscenarioF("base", 100e6, 1.0, 4, 1.0)                 # EV $100M
    sin = valor_accion(base, deuda_neta=-300e6, acciones=200e6, dilucion_total=0.0)   # caja neta $300M
    con = EscenarioF("base", 100e6, 1.0, 4, 1.0, distributions=60e6, buyback_shares=43e6)
    v = valor_accion(con, deuda_neta=-300e6, acciones=200e6, dilucion_total=0.0)
    # sin: (100M+300M)/200M = $2.00 ; con: (100M+300M−60M)/(200M−43M) = 340M/157M = $2.17 → MÁS por la recompra
    assert abs(sin - 2.0) < 1e-6 and v > sin and abs(v - (340e6 / 157e6)) < 1e-4


def test_warrant_sin_strike_se_ejerce_no_se_tira():
    # ACHR (bache del cruce): un warrant listado sin strike (penny/vested, ITM) debe DILUIR, no caer al vacío.
    base = EscenarioF("base", 500e6, 2.0, 4, 1.0)                 # EV $1B, V alto
    warr = Instrumento("penny", "warrant", potential_shares=20e6, strike=None)
    v, det = resolver_instrumentos(base, deuda_neta=0.0, acciones=100e6, dilucion_total=0.0, instrumentos=[warr])
    assert det["convertidos"] == ["penny"] and det["acciones_nuevas"] == 20e6   # se ejerció (diluyó), no se ignoró


def test_bajo_caja_neta():
    # E[V] $1.04 con caja neta $1.59/acción → bajo_caja True (el caso NNDM)
    assert bajo_caja_neta(1.04, deuda_neta=-315e6, acciones=198e6) is True    # net cash/sh = 315/198 = $1.59
    assert bajo_caja_neta(5.0, deuda_neta=-315e6, acciones=198e6) is False    # E[V] arriba de la caja → ok
    assert bajo_caja_neta(1.0, deuda_neta=500e6, acciones=100e6) is False     # con deuda (no caja neta) → no aplica

# escenarios de una empresa con equity bridge limpio (sin deuda neta, 100M acciones, sin dilución)
_ESC = [
    EscenarioF("bear", metrica_terminal=200e6, multiplo_salida=5, anios=4, prob=0.25),   # EV 1.0B → $10/acc
    EscenarioF("base", metrica_terminal=500e6, multiplo_salida=8, anios=4, prob=0.50),   # EV 4.0B → $40/acc
    EscenarioF("bull", metrica_terminal=900e6, multiplo_salida=12, anios=4, prob=0.25),  # EV 10.8B → $108/acc
]
_POL = dict(deuda_neta=0.0, acciones=100e6, dilucion_total=0.0)


def test_valor_accion_equity_bridge():
    # bear: (200M×5 − 0) / (100M×1) = $10/acc
    assert valor_accion(_ESC[0], **_POL) == 10.0
    # con deuda neta 500M: (1.0B − 500M)/100M = $5
    assert valor_accion(_ESC[0], deuda_neta=500e6, acciones=100e6, dilucion_total=0.0) == 5.0
    # con 50% de dilución: 1.0B / (100M×1.5) = $6.67
    assert abs(valor_accion(_ESC[0], deuda_neta=0, acciones=100e6, dilucion_total=0.5) - 6.6667) < 1e-3


# ----------------------------------------------------------------- Fase 1 (doc 83): tests de aceptación del cash bridge

def test_aceptacion_A_caja_de_obra_no_se_cuenta_dos_veces():
    # OKLO-like: caja hoy $3B, EV terminal $700M (las plantas YA están en el EBITDA operativo). La caja es el
    # presupuesto de obra → se consume. El bridge NO debe sumar los $3B intactos + las plantas.
    oklo = EscenarioF("bear", metrica_terminal=700e6, multiplo_salida=1.0, anios=6, prob=0.5,
                      fcf_cumulative=-2.5e9)                    # quema $2.5B construyendo
    v_bridge = valor_accion(oklo, deuda_neta=-3e9, acciones=100e6, dilucion_total=0.0)  # deuda_neta −3B = caja neta 3B
    # frozen (viejo): sumaría la caja intacta → 700M + 3B = 3.7B / 100M = $37
    congelado = EscenarioF("bear", metrica_terminal=700e6, multiplo_salida=1.0, anios=6, prob=0.5)  # fcf=0
    v_congelado = valor_accion(congelado, deuda_neta=-3e9, acciones=100e6, dilucion_total=0.0)
    assert v_congelado == 37.0 and abs(v_bridge - 12.0) < 1e-6   # 700M+3B−2.5B = 1.2B/100M = $12 < $37
    # assert de caja: C_T = 3B − 2.5B = 0.5B ≥ 0 → ok; si quemara $3.5B, funding unresolved
    assert cash_bridge_ok(oklo, caja_hoy=3e9)[0] is True
    quema_de_mas = EscenarioF("bear", 700e6, 1.0, 6, 0.5, fcf_cumulative=-3.5e9)
    assert cash_bridge_ok(quema_de_mas, caja_hoy=3e9, caja_minima=0.0)[0] is False   # gastó caja que no tiene


def test_aceptacion_B_emision_sube_caja_Y_acciones():
    base = EscenarioF("base", 200e6, 10.0, 4, 0.5)              # EV $2B, sin raise → $20
    assert valor_accion(base, deuda_neta=0, acciones=100e6, dilucion_total=0.0) == 20.0
    # emitir $1B por 10M de acciones: la caja entra (+$1B al equity) Y las acciones entran (+10M al denominador)
    con_raise = EscenarioF("base", 200e6, 10.0, 4, 0.5, new_equity_proceeds=1e9, new_equity_shares=10e6)
    v = valor_accion(con_raise, deuda_neta=0, acciones=100e6, dilucion_total=0.0)
    assert abs(v - (3e9 / 110e6)) < 1e-6                        # 3B/110M = $27.27, los dos efectos reconciliados
    # error de doble conteo que EVITAMOS: diluir sin reconocer los fondos daría menos ($2B/110M = $18.18)
    solo_dilucion = EscenarioF("base", 200e6, 10.0, 4, 0.5, new_equity_shares=10e6)
    assert valor_accion(solo_dilucion, deuda_neta=0, acciones=100e6, dilucion_total=0.0) < 20.0


def test_aceptacion_C_conversion_borra_deuda_y_agrega_acciones():
    # EV $3B, deuda_neta $1B (incluye $500M de convertible). Sin conversión → $20.
    sin = EscenarioF("base", 300e6, 10.0, 4, 0.5)
    assert valor_accion(sin, deuda_neta=1e9, acciones=100e6, dilucion_total=0.0) == 20.0
    # conversión: la obligación de $500M desaparece (vuelve al equity) Y aparecen 20M de acciones — no se cuenta dos veces
    conv = EscenarioF("base", 300e6, 10.0, 4, 0.5, debt_converted=500e6, shares_converted=20e6)
    v = valor_accion(conv, deuda_neta=1e9, acciones=100e6, dilucion_total=0.0)
    assert abs(v - (2.5e9 / 120e6)) < 1e-6                      # (3B−1B+0.5B)/120M = $20.83


def test_aceptacion_D_bear_con_preferida_senior_puede_valer_cero():
    # EV $1B, deuda_neta $0.5B, preferida senior $2B (K). El común queda detrás → vale CERO (responsabilidad limitada).
    bear = EscenarioF("bear", 100e6, 10.0, 4, 0.4, senior_claims=2e9)
    assert valor_accion(bear, deuda_neta=0.5e9, acciones=100e6, dilucion_total=0.0) == 0.0
    # sin la preferida, el mismo escenario vale (1B−0.5B)/100M = $5 → la preferencia se respeta
    sin_pref = EscenarioF("bear", 100e6, 10.0, 4, 0.4)
    assert valor_accion(sin_pref, deuda_neta=0.5e9, acciones=100e6, dilucion_total=0.0) == 5.0


def test_dilucion_scenario_dependent():
    # la dilución SBC del escenario pisa a la de la ficha; bull diluye poco, bear más
    bull = EscenarioF("bull", 100e6, 10.0, 4, 0.3, dilucion_sbc=0.05)
    bear = EscenarioF("bear", 100e6, 10.0, 4, 0.3, dilucion_sbc=0.40)
    assert abs(valor_accion(bull, deuda_neta=0, acciones=100e6, dilucion_total=0.20) - (1e9 / 105e6)) < 1e-6
    assert abs(valor_accion(bear, deuda_neta=0, acciones=100e6, dilucion_total=0.20) - (1e9 / 140e6)) < 1e-6


def test_puente_ordena_zonas():
    # satélite r9a: hurdle 15%, piso 50% como pérdida ESPERADA. E[V] = .25×10 + .5×40 + .25×108 = 49.5
    p = calcular_puente(_ESC, precio=40.0, clase="satelite", **_POL)
    assert p is not None
    puente, gat, lat = p
    assert puente.e_v == 49.5 and puente.horizonte == 4
    # compra = E[V]/(1.15)^4 = 49.5/1.749 = 28.30 (el piso esperado no ata: prob_bear 0.25 × pérdida < 0.50)
    assert abs(gat.compra - 28.30) < 0.1
    # recorte = 49.5/(1.08)^4 = 36.39 ; salida = 108/(1.08)^4 = 79.4
    assert abs(gat.recorte - 36.39) < 0.1 and abs(gat.salida - 79.4) < 0.2
    assert gat.compra < gat.recorte < gat.salida          # ordenamiento del espectro de precios


def test_zonas_segun_precio():
    def zona(precio):
        return calcular_puente(_ESC, precio=precio, clase="satelite", **_POL)[2].zona
    assert zona(25) == "COMPRA"      # ≤ 28.3
    assert zona(32) == "MANTENER"    # entre compra (28.3) y recorte (36.4)
    assert zona(50) == "RECORTE"     # entre recorte (36.4) y salida (79.4)
    assert zona(90) == "SALIDA"      # > 79.4 (ni el bull paga el mínimo)


def test_piso_perdida_esperada():
    # el piso ahora es pérdida ESPERADA (prob_bear × pérdida_bear ≤ piso). Con un piso muy chico, ata y baja la
    # compra; con uno holgado, no ata. prob_bear=0.25, V_bear=10.
    h = {"x": 0.15}
    # piso 0.05: P ≤ V_bear/(1 − 0.05/0.25) = 10/(1−0.2) = 12.5 → la compra baja a 12.5 (piso manda)
    con_piso = calcular_puente(_ESC, precio=40, clase="x", hurdles=h, pisos={"x": 0.05}, **_POL)[1].compra
    assert abs(con_piso - 12.5) < 1e-2
    # sin piso: compra = E[V]/1.15^4 = 28.30 (solo el hurdle)
    sin_piso = calcular_puente(_ESC, precio=40, clase="x", hurdles=h, pisos={"x": None}, **_POL)[1].compra
    assert abs(sin_piso - 28.30) < 0.1 and con_piso < sin_piso


def test_especulativa_ya_no_exige_bull_5x():
    # R2 SALE (operador 23-12, auditoría tanda 4): compra = E[V]/1.2^4 = 49.5/2.0736 = 23.87 (antes min con V_bull/5=21.6)
    g = calcular_puente(_ESC, precio=40, clase="especulativa", **_POL)[1]
    assert abs(g.compra - 23.87) < 0.1
    # el parámetro sigue existiendo (opt-in explícito) para medir qué cambiaría
    g5 = calcular_puente(_ESC, precio=40, clase="especulativa", bull_min_especulativa=5.0, **_POL)[1]
    assert abs(g5.compra - 21.6) < 0.1


@dataclass
class _Inv:
    analyst_classification: str


@dataclass
class _Esc:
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
    falsador: _Fals
    dilucion_esperada_pct: float
    negocio_y_posicion_cuello: str = "Proveedor líder del cuello X."
    memo_incompleto: bool = False


# ----------------------------------------------------------------- Fase 2 (doc 83): resolver de instrumentos (MP)

# Inventario estilo MP: convertible 2030 YA en la deuda XBRL + preferida del DoD + warrant del DoD + capped call.
_MP_INSTR = [
    Instrumento("conv2030", "convertible", principal=862.8e6, conversion_price=21.74, potential_shares=39.68e6,
                en_deuda_xbrl=True, hedge_cap=31.06),                      # capped call hasta $31.06
    Instrumento("pref_dod", "convertible_preferred", principal=400e6, conversion_price=30.03,
                potential_shares=13.32e6, liq_preference=435.6e6),         # preferida: senior si no convierte
    Instrumento("warr_dod", "warrant", potential_shares=11.2e6, strike=30.03),
]


def test_resolver_bear_converts_no_convierten_preferida_senior():
    # bear barato: V bien abajo de $21,74 → nada convierte. La convertible ya está en la deuda (no se re-resta);
    # la preferida queda como claim SENIOR ($435,6M) delante del común; el warrant out-of-money no hace nada.
    bear = EscenarioF("bear", 300e6, 6.0, 4, 0.3)                          # EV $1.8B
    v, det = resolver_instrumentos(bear, deuda_neta=1.0e9, acciones=178e6, dilucion_total=0.0, instrumentos=_MP_INSTR)
    assert det["convertidos"] == []                                        # nada convierte en el bear
    assert abs(det["claims_senior"] - 435.6e6) < 1                         # la preferida pesa senior al común
    # equity = 1.8B − 1.0B(deuda, incluye el conv) − 435.6M(pref) = 364.4M / 178M = $2.05
    assert abs(v - (364.4e6 / 178e6)) < 1e-2


def test_resolver_bull_todo_convierte_sube_acciones_baja_deuda():
    # bull caro: V bien arriba de $31 → todo convierte. El conv (en deuda) suma acciones Y resta deuda; la
    # preferida convierte (deja de ser senior) y suma acciones; el warrant se ejerce (acciones + caja de strike).
    bull = EscenarioF("bull", 2.0e9, 10.0, 4, 0.3)                         # EV $20B → V alto
    v, det = resolver_instrumentos(bull, deuda_neta=1.0e9, acciones=178e6, dilucion_total=0.0, instrumentos=_MP_INSTR)
    assert set(det["convertidos"]) == {"conv2030", "pref_dod", "warr_dod"}
    assert abs(det["deuda_convertida"] - 862.8e6) < 1 and det["claims_senior"] == 0.0
    # acciones nuevas (auditoría IA1 2026-12-21): el conv liquida el principal en ACCIONES → recibe sus 39.68M y el
    # capped call DEVUELVE 39.68M×(31.06−21.74)/V (su payoff K→C) ≈ 4.35M → neto ≈ 35.33M (+ pref 13.32M + warr
    # 11.2M ≈ 59.85M). El fix del 18-12 daba solo el residual sobre el cap (27.86M) → olvidaba las acciones del principal.
    assert abs(det["acciones_nuevas"] - 59.85e6) < 1e5
    # equity = 20B − 1.0B + 0.8628B(conv vuelve) + warr_cash(30.03×11.2M=336.3M) = 20.199B / (178+59.85)M = $84.93
    assert abs(v - (20.1991e9 / 237.85e6)) < 0.5


def test_resolver_mandatory_convierte_aunque_OTM():
    # ALB (bache del bug-hunt): preferida MANDATORY convertible a $109.41. En el bear (V < $109) una opcional
    # quedaría como claim senior ($2.3B); una MANDATORY convierte igual → diluye, NO resta senior → bear MÁS ALTO.
    bear = EscenarioF("bear", 900e6, 7.0, 5, 0.3)              # EV $6.3B
    pref_mand = Instrumento("alb_pref", "convertible_preferred", principal=2.3e9, conversion_price=109.41,
                            potential_shares=21.0e6, en_deuda_xbrl=False, liq_preference=2.3e9, mandatory=True)
    v_mand, det_m = resolver_instrumentos(bear, deuda_neta=-100e6, acciones=118e6, dilucion_total=0.0,
                                          instrumentos=[pref_mand])
    assert det_m["convertidos"] == ["alb_pref"] and det_m["claims_senior"] == 0.0   # convirtió, no es senior
    # la MISMA preferida como OPCIONAL (mandatory=False) en el bear quedaría senior → vale MENOS
    pref_opt = Instrumento("alb_pref", "convertible_preferred", principal=2.3e9, conversion_price=109.41,
                           potential_shares=21.0e6, en_deuda_xbrl=False, liq_preference=2.3e9, mandatory=False)
    v_opt, det_o = resolver_instrumentos(bear, deuda_neta=-100e6, acciones=118e6, dilucion_total=0.0,
                                         instrumentos=[pref_opt])
    assert det_o["claims_senior"] == 2.3e9 and v_mand > v_opt   # la mandatory NO castiga el bear como la opcional


def test_resolver_capped_call_neutraliza_dilucion_bajo_el_cap():
    # V entre conv_price ($21.74) y cap ($31.06): el convertible convierte pero el capped call tapa su dilución.
    medio = EscenarioF("base", 600e6, 8.0, 4, 0.4)                         # EV $4.8B
    v, det = resolver_instrumentos(medio, deuda_neta=1.0e9, acciones=178e6, dilucion_total=0.0,
                                   instrumentos=[_MP_INSTR[0]])             # solo el convertible con capped call
    # si V cae en la ventana [21.74, 31.06] el capped call tapa la APRECIACIÓN, pero el principal liquidado en
    # acciones igual se emite: neto = N·K/V (auditoría IA1 2026-12-21), nunca 0.
    if 21.74 <= v <= 31.06:
        assert abs(det["acciones_nuevas"] - 39.68e6 * 21.74 / v) < 1e3


def test_capped_call_dilucion_progresiva_arriba_del_cap():
    # Auditoría IA1 (2026-12-18): arriba del cap la dilución del capped call es PROGRESIVA, no de golpe. Caso MKSI:
    # a $300, residual ≈ 9.07M×(300−237.42)/300 ≈ 1.89M acciones, NO 9.07M. (Antes el motor devolvía la totalidad.)
    from backend.agentes.ficha import Instrumento, _shares_efectivas
    conv = Instrumento("conv", "convertible", principal=1.4e9, conversion_price=154.27,
                       potential_shares=9.07e6, en_deuda_xbrl=True, hedge_cap=237.42,
                       liquidacion_efectivo=True)                        # MKSI: principal en efectivo (net-share)
    assert _shares_efectivas(conv, 200.0) == 0.0                         # bajo el cap → cubierto
    r300 = _shares_efectivas(conv, 300.0)
    assert abs(r300 - 9.07e6 * (300 - 237.42) / 300) < 1                 # fórmula progresiva
    assert abs(r300 - 1.89e6) < 5e4 and r300 < conv.potential_shares     # ~1.89M, nunca la totalidad


def test_convertible_cash_settled_no_suma_principal_al_equity():
    # Auditoría IA1+IA2 (2026-12-18): un convertible con principal CASH-SETTLED (MKSI) paga el principal en EFECTIVO
    # → NO vuelve al equity al convertir (queda en deuda_neta) → equity más bajo que un share-settled.
    from backend.agentes.ficha import EscenarioF, Instrumento, resolver_instrumentos
    esc = EscenarioF("base", 2.1e9, 11.0, 3, 0.5)                        # EV $23.1B → V arriba de la conversión
    com = dict(tipo="convertible", principal=1.4e9, conversion_price=154.32, potential_shares=9.07e6,
               en_deuda_xbrl=True, hedge_cap=237.42)
    v_share, ds = resolver_instrumentos(esc, deuda_neta=3.17e9, acciones=67.6e6, dilucion_total=0.0,
                                        instrumentos=[Instrumento("c", **com)])
    v_cash, dc = resolver_instrumentos(esc, deuda_neta=3.17e9, acciones=67.6e6, dilucion_total=0.0,
                                       instrumentos=[Instrumento("c", liquidacion_efectivo=True, **com)])
    assert ds["deuda_convertida"] == 1.4e9 and dc["deuda_convertida"] == 0.0   # share-settled vuelve; cash no
    assert v_cash < v_share                                               # cash-settled → equity más bajo


def test_puente_usa_instrumentos_si_los_hay():
    escen = [EscenarioF("bear", 300e6, 6.0, 4, 0.3), EscenarioF("base", 600e6, 10.0, 4, 0.4),
             EscenarioF("bull", 2.0e9, 10.0, 4, 0.3)]
    con = calcular_puente(escen, precio=25.0, deuda_neta=1.0e9, acciones=178e6, dilucion_total=0.0,
                          clase="satelite", instrumentos=_MP_INSTR)
    sin = calcular_puente(escen, precio=25.0, deuda_neta=1.0e9, acciones=178e6, dilucion_total=0.0, clase="satelite")
    # el bear con la preferida senior vale MENOS que ignorando los instrumentos (que no restaría los $435.6M)
    assert con[0].valor_accion["bear"] < sin[0].valor_accion["bear"]


def test_backfill_mapea_flujos_del_cash_bridge():
    # F1 (doc 83): un dossier cuyos escenarios traen flujos de cash bridge → la ficha los mapea y el puente los usa.
    from backend.agentes.schemas import EscenarioValuacion
    escen = [
        EscenarioValuacion(nombre="bear", metrica_terminal=700e6, tipo_metrica="ebitda", multiplo_salida=1.0,
                           anios=6, prob=0.5, fcf_cumulative=-2.5e9),       # OKLO-like: quema la caja de obra
        EscenarioValuacion(nombre="base", metrica_terminal=900e6, tipo_metrica="ebitda", multiplo_salida=2.0,
                           anios=6, prob=0.3, fcf_cumulative=-1.5e9),
        EscenarioValuacion(nombre="bull", metrica_terminal=1.2e9, tipo_metrica="ebitda", multiplo_salida=4.0,
                           anios=6, prob=0.2, fcf_cumulative=-1.0e9),
    ]
    dossier = _Dossier(_Inv("especulativa"), escen, _Fals("no construye", "2028-06-30"), dilucion_esperada_pct=0.0)
    ficha = backfill_desde_dossier("OKLO", dossier, deuda_neta=-3e9, acciones=100e6, precio=20.0, caja=3e9)
    assert ficha.escenarios[0].fcf_cumulative == -2.5e9         # el flujo llegó a la ficha
    assert ficha.caja == 3e9
    # el bear ya NO suma los $3B de caja intactos: (700M + 3B − 2.5B)/100M = $12 (no $37 del puente viejo)
    assert abs(ficha.puente.valor_accion["bear"] - 12.0) < 1e-6


def test_reconciliacion_deuda_inventario_vs_pack():
    # VST (doc 83): el pack trae deuda_neta con $13.4B pero el Analista inventarió $21B de term_debt → el puente
    # debe usar la verificada ($21B) + marcar conflicted (el pack no manda sobre el filing).
    class _I:
        tipo = "term_debt"; en_deuda_xbrl = True; principal = 21.146e9
        id = "td"; conversion_price = None; potential_shares = 0.0; liq_preference = 0.0
        strike = None; hedge_cap = None; cita = "10-Q"
    dossier = _Dossier(_Inv("satelite"),
                       [_Esc("bear", 6e9, 7, 4, 0.3), _Esc("base", 8e9, 8, 4, 0.5), _Esc("bull", 10e9, 10, 4, 0.2)],
                       _Fals("x", "2027-01-01"), dilucion_esperada_pct=0.0)
    dossier.instrumentos = [_I()]
    # pack: deuda_neta $13.4B, caja $1B → gross $14.4B; inventario $21.146B > 14.4×1.2 → corrige
    f = backfill_desde_dossier("VST", dossier, deuda_neta=13.4e9, acciones=339e6, precio=128.0, caja=1e9)
    assert f.datos_conflicted is True
    assert abs(f.deuda_neta - (21.146e9 - 1e9)) < 1e6     # usa la verificada − caja
    # datos_conflicted ⇒ nace EN_REVISION (no VIGENTE) → la revalidación automática la re-deepea (operador 2026-12-02)
    assert f.estado == "EN_REVISION"


def _conv():
    class _I:
        tipo = "convertible"; en_deuda_xbrl = True; principal = 5e8
        id = "conv"; conversion_price = 30.0; potential_shares = 5e6; liq_preference = 0.0
        strike = None; hedge_cap = None; mandatory = False; cita = "10-Q"
    return _I()


def test_dilucion_desconocida_con_instrumentos_marca_conflicted():
    # IA1 6.3 (re-audit doc 101): dilución NO cuantificada (None) + dilución material (convertible) → conflicted,
    # no una valuación por acción optimista con 0% de dilución silenciosa (caso MKSI: +4,1M del convertible perdidos).
    dossier = _Dossier(_Inv("satelite"),
                       [_Esc("bear", 6e9, 7, 4, 0.3), _Esc("base", 8e9, 8, 4, 0.5), _Esc("bull", 10e9, 10, 4, 0.2)],
                       _Fals("x", "2027-01-01"), dilucion_esperada_pct=None)
    dossier.instrumentos = [_conv()]
    f = backfill_desde_dossier("AAA", dossier, deuda_neta=1e9, acciones=100e6, precio=50.0, caja=5e8)
    assert f.datos_conflicted is True and f.estado == "EN_REVISION"


def test_falsador_no_confirma_sobre_periodo_anterior():
    # IA2 ronda 3: valor_fn devuelve (valor, period_end). Un falsador FY2027 NO confirma sobre un dato FY2026 aunque
    # la fecha límite haya vencido (filing tardío / fecha mal puesta). Solo confirma cuando llega el dato FY2027.
    from datetime import date
    from backend.agentes.falsadores import confirmados_para_salida
    fdict = {"id": "F", "metrica": "revenue", "operador": "<", "umbral": 1e9, "tipo": "DURO",
             "periodo_objetivo": "2027", "fecha_limite": "2027-12-31", "fuente": "xbrl:revenue",
             "consecuencia": "REVISION"}
    class _Fi:
        falsadores = [fdict]
    out = confirmados_para_salida({"AAA": _Fi()}, valor_fn=lambda tk, m: (900e6, date(2026, 12, 31)),
                                  hoy=date(2028, 1, 15))
    assert out.get("AAA", []) == []                    # dato FY2026 < objetivo FY2027 → NO confirma (aunque venció)
    out2 = confirmados_para_salida({"AAA": _Fi()}, valor_fn=lambda tk, m: (900e6, date(2027, 12, 31)),
                                   hoy=date(2028, 1, 15))
    assert any(x["id"] == "F" and x["estado"] == "CONFIRMED" for x in out2.get("AAA", []))  # llegó FY2027 e incumple


def test_puente_memo_divergente_valua_con_el_puente_y_muestra_el_memo():
    # 2026-12-22 (operador: "lo concreto se arregla sin deep"). Antes (IA2 §2 + C3) una diferencia >5% entre el puente
    # y el valor por acción del memo dejaba la ficha EN_REVISION, aunque no cambiara ninguna decisión (6 de 10 fichas
    # trabadas el 22-12). Ahora: el valor del memo es un TOPE por escenario → la ficha valúa con el MENOR de los dos
    # (nunca más optimista que el memo) y NO se bloquea; el PM ve las dos cifras y la zona según cada lectura.
    escen = [_Esc("bear", 6e9, 7, 4, 0.3), _Esc("base", 8e9, 8, 4, 0.5), _Esc("bull", 10e9, 10, 4, 0.2)]
    d = _Dossier(_Inv("satelite"), escen, _Fals("x", "2027-01-01"), dilucion_esperada_pct=0.0)
    kw = dict(deuda_neta=1e9, acciones=100e6, precio=50.0, caja=5e8)
    f0 = backfill_desde_dossier("AAA", d, **kw)
    vb = f0.puente.valor_accion["base"]

    escen[1].valor_accion_memo = vb * 0.7           # memo MÁS BAJO → R4 SALE (23-12): la ficha valúa con el PUENTE
    f1 = backfill_desde_dossier("AAA", d, **kw)
    assert f1.datos_conflicted is False and f1.estado == "VIGENTE"
    assert abs(f1.puente.valor_accion["base"] - vb) < 1e-3                # el puente, no el menor
    assert abs(f1.puente.e_v - f0.puente.e_v) < 1e-6
    assert any("NO CONCILIADO" in n and "base +43%" in n for n in f1.notas_verificador)  # (vb − 0,7·vb)/(0,7·vb)
    assert any("con los valores del memo" in n for n in f1.notas_verificador)   # la zona según cada lectura
    # el valor del memo NO se persiste en el escenario (un host con el código anterior lo usaría como tope): las dos
    # cifras viven en la nota. El recálculo diario sigue con el puente.
    from backend.agentes.ficha import recalcular
    assert all(e.valor_memo is None for e in f1.escenarios)
    recalcular(f1, precio=45.0)
    assert abs(f1.puente.valor_accion["base"] - vb) < 1e-3

    escen[1].valor_accion_memo = vb * 1.3           # memo MÁS ALTO (puente pesimista) → el menor es el puente
    fc = backfill_desde_dossier("AAA", d, **kw)
    assert fc.datos_conflicted is False and fc.estado == "VIGENTE"
    assert abs(fc.puente.valor_accion["base"] - vb) < 1e-3
    assert any("puente↔memo" in n for n in fc.notas_verificador)          # con las dos cifras al PM

    escen[1].valor_accion_memo = vb                 # coincide → sin notas de puente↔memo
    f2 = backfill_desde_dossier("AAA", d, **kw)
    assert f2.datos_conflicted is False and not any("puente↔memo" in n for n in f2.notas_verificador)

    escen[1].valor_accion_memo = vb * 5.0           # otra ESCALA/MONEDA (×5) → no comparables → sí bloquea
    fx = backfill_desde_dossier("AAA", d, **kw)
    assert fx.datos_conflicted is True and fx.estado == "EN_REVISION"
    assert any("NO comparables" in m for m in fx.motivos_revision)


def test_ficha_vieja_sin_valor_memo_carga_igual():
    # las fichas persistidas antes del cambio no traen `valor_memo` → cargan con None (sin tope, como antes).
    from backend.agentes.ficha import Ficha
    escen = [_Esc("bear", 6e9, 7, 4, 0.3), _Esc("base", 8e9, 8, 4, 0.5), _Esc("bull", 10e9, 10, 4, 0.2)]
    d = _Dossier(_Inv("satelite"), escen, _Fals("x", "2027-01-01"), dilucion_esperada_pct=0.0)
    f = backfill_desde_dossier("AAA", d, deuda_neta=1e9, acciones=100e6, precio=50.0, caja=5e8)
    dd = f.to_dict()
    for e in dd["escenarios"]:
        e.pop("valor_memo", None)
    g = Ficha.from_dict(dd)
    assert all(e.valor_memo is None for e in g.escenarios)
    assert g.puente.valor_accion == f.puente.valor_accion


def test_deuda_del_inventario_citada_al_filing_no_bloquea():
    # 2026-12-22 (caso S: convertible 2031 de $1.437M en el 10-Q de oct-26; el pack decía deuda $0). Si el instrumento
    # cita el filing (accession / sec.gov), se usa la deuda mayor (como antes) pero queda como NOTA, no bloqueo.
    class _I:
        tipo = "convertible"; en_deuda_xbrl = True; principal = 1.4375e9
        id = "conv_2031"; conversion_price = 90.0; potential_shares = 16e6; liq_preference = 0.0
        strike = None; hedge_cap = None; mandatory = False
        cita = "10-Q 3T FY27 accn 0001583708-26-000064, nota 7"
    dossier = _Dossier(_Inv("satelite"),
                       [_Esc("bear", 6e9, 7, 4, 0.3), _Esc("base", 8e9, 8, 4, 0.5), _Esc("bull", 10e9, 10, 4, 0.2)],
                       _Fals("x", "2027-01-01"), dilucion_esperada_pct=0.0)
    dossier.instrumentos = [_I()]
    f = backfill_desde_dossier("S", dossier, deuda_neta=-1.95e9, acciones=347e6, precio=34.0, caja=1.95e9)
    assert abs(f.deuda_neta - (1.4375e9 - 1.95e9)) < 1e6      # usa la del filing (la mayor) − caja
    assert f.datos_conflicted is False and f.estado == "VIGENTE"
    assert any("citan el filing" in n for n in f.notas_verificador)


def test_persiste_todos_los_falsadores():
    # IA1 (re-audit doc 101): el memo escribe 2-3 falsadores → la ficha los conserva todos, marcando mecánico
    # (DURO+triple → regla de salida) vs revisión (compuesto/cualitativo → despierta al PM).
    class _F:
        def __init__(self, afirmacion, tipo, metrica=None, operador=None, umbral=None, periodo_objetivo=None):
            self.afirmacion = afirmacion; self.tipo = tipo; self.metrica = metrica
            self.operador = operador; self.umbral = umbral; self.periodo_objetivo = periodo_objetivo
            self.consecuencia = "REVISION"; self.fecha_limite = "2028-02-29"
    principal = _F("ventas FY27 < 1050M", "DURO", "revenue", "<", 1.05e9, "2027")  # flujo CON período → mecánico
    sec = _F("margen bruto FY27 < 13%", "BLANDO")                           # cualitativo → revisión
    dossier = _Dossier(_Inv("satelite"),
                       [_Esc("bear", 6e9, 7, 4, 0.3), _Esc("base", 8e9, 8, 4, 0.5), _Esc("bull", 10e9, 10, 4, 0.2)],
                       principal, dilucion_esperada_pct=0.0)
    dossier.falsadores_secundarios = [sec]
    f = backfill_desde_dossier("AAA", dossier, deuda_neta=1e9, acciones=100e6, precio=50.0, caja=5e8)
    assert len(f.falsadores) == 2
    assert f.falsadores[0]["principal"] is True and f.falsadores[0]["clase"] == "mecanico"
    assert f.falsadores[1]["principal"] is False and f.falsadores[1]["clase"] == "revision"


def test_falsador_mecanico_dispara_por_dato():
    # IA2 §1 (re-audit): el falsador mecánico debe persistir `fuente` (tag) y su métrica estar en el pack → cuando el
    # dato cruza el umbral, confirmados_para_salida lo da CONFIRMED (antes nunca disparaba: fuente='evento' por default
    # → _es_numerico False → solo SUSPECTED al vencer). Un falsador sobre una métrica NO-pack se degrada a revisión.
    from datetime import date
    from backend.agentes.falsadores import confirmados_para_salida
    class _F:
        def __init__(self, afirmacion, metrica, umbral, tipo="DURO", id=None, periodo_objetivo=None,
                     fecha_limite="2028-02-29"):
            self.afirmacion = afirmacion; self.metrica = metrica; self.operador = "<"; self.umbral = umbral
            self.tipo = tipo; self.consecuencia = "REVISION"; self.fecha_limite = fecha_limite; self.id = id
            self.periodo_objetivo = periodo_objetivo
    mec = _F("Caja < $100M", "cash", 100e6, id="F-CASH")                     # SALDO (continuo) → mecánico, se evalúa ya
    nopack = _F("Margen bruto no-GAAP < 13%", "gross_margin_nongaap", 0.13)  # NO en el pack → revisión
    fwd = _F("Ventas FY2027 < $1.050M", "revenue", 1.05e9, id="F-REV", periodo_objetivo="2027")  # flujo CON período
    flow_np = _F("Ventas < $1.000M", "revenue", 1e9, id="F-NOPER")           # flujo SIN período → revisión (IA2 r3)
    dossier = _Dossier(_Inv("satelite"),
                       [_Esc("bear", 6e9, 7, 4, 0.3), _Esc("base", 8e9, 8, 4, 0.5), _Esc("bull", 10e9, 10, 4, 0.2)],
                       mec, dilucion_esperada_pct=0.0)
    dossier.falsadores_secundarios = [nopack, fwd, flow_np]
    f = backfill_desde_dossier("AAA", dossier, deuda_neta=1e9, acciones=100e6, precio=50.0, caja=5e8)
    cl = {x["id"] or x["afirmacion"][:10]: x["clase"] for x in f.falsadores}
    assert f.falsadores[0]["fuente"] == "xbrl:cash" and f.falsadores[0]["clase"] == "mecanico"
    assert cl["F-REV"] == "mecanico"                   # flujo CON período → mecánico (se pospondrá)
    assert cl["F-NOPER"] == "revision"                 # IA2 r3: flujo SIN período → NO mecánico (no falso CONFIRMED)
    assert f.falsadores[1]["clase"] == "revision"      # no-pack degradado
    # el SALDO dispara (caja $90M < $100M) → CONFIRMED; el flujo FY2027 (hoy < fecha_limite) NO; el flujo sin período
    # (ventas FY2025 $900M < $1.000M) tampoco entra a la regla de salida (es revisión).
    out = confirmados_para_salida({"AAA": f}, valor_fn=lambda tk, m: 90e6 if m == "cash" else 900e6,
                                  hoy=date(2026, 12, 17))
    ids = {x["id"]: x["estado"] for x in out.get("AAA", [])}
    assert ids.get("F-CASH") == "CONFIRMED" and "F-REV" not in ids and "F-NOPER" not in ids
    # contraparte: dilución cuantificada (incluso 0.0 = "no hay dilución") se respeta → NO conflicted por dilución.
    dossier = _Dossier(_Inv("satelite"),
                       [_Esc("bear", 6e9, 7, 4, 0.3), _Esc("base", 8e9, 8, 4, 0.5), _Esc("bull", 10e9, 10, 4, 0.2)],
                       _Fals("x", "2027-01-01"), dilucion_esperada_pct=0.0)
    dossier.instrumentos = [_conv()]
    f = backfill_desde_dossier("AAA", dossier, deuda_neta=1e9, acciones=100e6, precio=50.0, caja=5e8)
    assert f.datos_conflicted is False and f.estado == "VIGENTE"


def test_ficha_limpia_nace_vigente():
    # contraparte: sin conflicto de datos, la ficha nace VIGENTE (no se encola a revalidación por nada).
    dossier = _Dossier(_Inv("satelite"),
                       [_Esc("bear", 6e9, 7, 4, 0.3), _Esc("base", 8e9, 8, 4, 0.5), _Esc("bull", 10e9, 10, 4, 0.2)],
                       _Fals("x", "2027-01-01"), dilucion_esperada_pct=0.0)
    f = backfill_desde_dossier("AAA", dossier, deuda_neta=1e9, acciones=100e6, precio=50.0, caja=5e8)
    assert f.datos_conflicted is False
    assert f.estado == "VIGENTE"


def test_clase_ausente_no_fuerza_especulativa_silenciosa():
    # C1 (auditoría IA1+IA2 2026-12-17): sin analyst_classification, la ficha NO se asume "especulativa" en silencio
    # (que forzaba el gatillo V_bull/5 — caso BELFB: compra $73 < bear $126). Cae a `sin_clasificar`: EN_REVISION, no
    # comprable, con nota al PM, y el gatillo NUNCA baja por la regla 5x.
    escen = [_Esc("bear", 6e9, 7, 4, 0.3), _Esc("base", 8e9, 8, 4, 0.5), _Esc("bull", 14e9, 12, 4, 0.2)]
    d_sin = _Dossier(_Inv(None), escen, _Fals("x", "2027-01-01"), dilucion_esperada_pct=0.0)
    f = backfill_desde_dossier("AAA", d_sin, deuda_neta=1e9, acciones=100e6, precio=50.0, caja=5e8)
    assert f.clase_d4 == "sin_clasificar"
    assert f.datos_conflicted is True
    assert f.estado == "EN_REVISION"
    assert any("AUSENTE" in n for n in (f.notas_verificador or []))
    # contraste: una especulativa EXPLÍCITA sí es VIGENTE y su 5x puede ATAR el gatillo más abajo; sin_clasificar
    # nunca aplica el 5x → su gatillo de compra es ≥ el de la especulativa (nunca el artefacto inalcanzable).
    d_esp = _Dossier(_Inv("especulativa"), escen, _Fals("x", "2027-01-01"), dilucion_esperada_pct=0.0)
    f_esp = backfill_desde_dossier("AAA", d_esp, deuda_neta=1e9, acciones=100e6, precio=50.0, caja=5e8)
    assert f_esp.estado == "VIGENTE"
    assert f.gatillos.compra >= f_esp.gatillos.compra


def test_extraccion_incompleta_no_produce_ficha_comprable():
    # P0.3 (doc 101): un memo del Turno 1 truncado/sin COMPROMISOS no debe producir una valuación "limpia". La ficha
    # cae en datos_conflicted (nace EN_REVISION, NO comprable), aunque numéricamente no haya conflicto de deuda.
    dossier = _Dossier(_Inv("satelite"),
                       [_Esc("bear", 6e9, 7, 4, 0.3), _Esc("base", 8e9, 8, 4, 0.5), _Esc("bull", 10e9, 10, 4, 0.2)],
                       _Fals("x", "2027-01-01"), dilucion_esperada_pct=0.0, memo_incompleto=True)
    f = backfill_desde_dossier("ZZZ", dossier, deuda_neta=1e9, acciones=100e6, precio=50.0, caja=5e8)
    assert f.extraccion_incompleta is True
    assert f.datos_conflicted is True       # cae en el carril de datos no confiables
    assert f.estado == "EN_REVISION"         # NO VIGENTE → el candado la excluye de comprable


def test_reconciliacion_deuda_incluye_convertibles_en_deuda():
    # WOLF (bache del bug-hunt): el pack da caja neta pero el Analista inventarió converts + term_debt en deuda.
    # La reconciliación debe sumar TODOS los en_deuda_xbrl (no solo term_debt) para cazar la deuda real.
    class _C:
        tipo = "convertible"; en_deuda_xbrl = True; principal = 840e6
        id = "c"; conversion_price = 15.0; potential_shares = 50e6; liq_preference = 0.0
        strike = None; hedge_cap = None; mandatory = False; cita = "10-Q"
    class _T:
        tipo = "term_debt"; en_deuda_xbrl = True; principal = 1.3e9
        id = "t"; conversion_price = None; potential_shares = 0.0; liq_preference = 0.0
        strike = None; hedge_cap = None; mandatory = False; cita = "10-Q"
    dossier = _Dossier(_Inv("satelite"),
                       [_Esc("bear", 100e6, 8, 4, 0.4), _Esc("base", 250e6, 10, 4, 0.4), _Esc("bull", 540e6, 13, 4, 0.2)],
                       _Fals("x", "2027-01-01"), dilucion_esperada_pct=0.0)
    dossier.instrumentos = [_C(), _T()]
    # pack: deuda_neta −$1.04B (caja neta), caja $0.995B → gross ~−$45M; inventario $840M+$1.3B=$2.14B → corrige
    f = backfill_desde_dossier("WOLF", dossier, deuda_neta=-1.04e9, acciones=53e6, precio=22.65, caja=0.995e9)
    assert f.datos_conflicted is True
    assert abs(f.deuda_neta - (2.14e9 - 0.995e9)) < 1e6     # suma convert + term_debt, no solo term_debt


def test_caso_del_operador_cara_cae_compra_sin_redeep():
    """El corazón del doc 80: deep sobre una buenísima pero CARA → ficha en BANCA (MANTENER). Dos meses después
    cae a zona → el código la marca COMPRA recalculando SOLO el reloj rápido, sin re-correr el comité."""
    dossier = _Dossier(
        invertibilidad=_Inv("satelite"),
        escenarios=[_Esc("bear", 200e6, 5, 4, 0.25), _Esc("base", 500e6, 8, 4, 0.50),
                    _Esc("bull", 900e6, 12, 4, 0.25)],
        falsador=_Fals("no logra el contrato", "2027-06-30"), dilucion_esperada_pct=0.0)
    # analizada CARA a $52 → ficha viva, zona MANTENER/RECORTE, sin señal de compra
    ficha = backfill_desde_dossier("XYZ", dossier, deuda_neta=0.0, acciones=100e6, precio=52.0)
    assert ficha.estado == "VIGENTE" and ficha.clase_d4 == "satelite"
    assert ficha.latido.zona in ("MANTENER", "RECORTE")
    escen_antes = [e.metrica_terminal for e in ficha.escenarios]

    # dos meses después cae a $18 — SOLO se recalcula el reloj rápido (cero LLM, cero comité)
    recalcular(ficha, precio=18.0)
    assert ficha.latido.zona == "COMPRA"                   # ahora SÍ es compra
    assert ficha.puente.precio == 18.0
    # la TESIS no se tocó (reloj lento intacto): mismos escenarios, mismo dossier
    assert [e.metrica_terminal for e in ficha.escenarios] == escen_antes
    assert ficha.estado == "VIGENTE"


def test_tope_duro_extranjeras_expira_por_tiempo_us_no():
    # IA2: las extranjeras no reportan a la SEC → sin tope_duro quedaban VIGENTE/comprables para siempre. Expiran por
    # TIEMPO: fecha_deep + 100d (tanda 4: un trimestre + publicación; 30d vencía antes de los resultados). US: evento.
    from datetime import date, timedelta
    from backend.agentes.ficha import evaluar_vigencia
    esc = [_Esc("bear", 200e6, 5, 4, 0.25), _Esc("base", 500e6, 8, 4, 0.5), _Esc("bull", 900e6, 12, 4, 0.25)]
    hoy = date(2026, 12, 11)
    d = _Dossier(_Inv("satelite"), esc, _Fals("x", "2027-06-30"), dilucion_esperada_pct=0.0)
    fx = backfill_desde_dossier("6315.T", d, deuda_neta=0.0, acciones=100e6, precio=50.0, hoy=hoy)
    us = backfill_desde_dossier("OKLO", d, deuda_neta=0.0, acciones=100e6, precio=50.0, hoy=hoy)
    assert fx.tope_duro == (hoy + timedelta(days=100)).isoformat()     # extranjera: expira
    assert us.tope_duro is None                                        # US: vigencia por evento
    assert evaluar_vigencia(fx, hoy=hoy + timedelta(days=31)) == fx.estado   # a los 31 días sigue vigente
    assert evaluar_vigencia(fx, hoy=hoy + timedelta(days=101)) == "VENCIDA"  # el candado bloquea la compra
    assert evaluar_vigencia(us, hoy=hoy + timedelta(days=101)) == us.estado  # US no vence por tiempo


def test_auditoria_ia1_convertibles_por_modalidad():
    # IA1 2026-12-21: A) principal en acciones + capped call bajo el cap → se emiten las acciones del principal (N·K/V);
    # B) principal en efectivo SIN cap → solo el exceso N·(V−K)/V (no N enteras: el principal ya se paga en cash).
    from backend.agentes.ficha import Instrumento, _shares_efectivas
    fis = Instrumento("f", "convertible", principal=1.0e9, conversion_price=20.0, potential_shares=50e6,
                      en_deuda_xbrl=True, hedge_cap=30.0)
    assert abs(_shares_efectivas(fis, 25.0) - 50e6 * 20 / 25) < 1          # 40M: principal en acciones, cap tapa el resto
    assert abs(_shares_efectivas(fis, 40.0) - (50e6 - 50e6 * 10 / 40)) < 1  # arriba del cap: N − N·(C−K)/V
    cash = Instrumento("c", "convertible", principal=1.0e9, conversion_price=20.0, potential_shares=50e6,
                       en_deuda_xbrl=True, liquidacion_efectivo=True)
    assert abs(_shares_efectivas(cash, 25.0) - 50e6 * 5 / 25) < 1          # 10M: solo el exceso
    assert _shares_efectivas(cash, 18.0) == 0.0                            # bajo la conversión no hay exceso


def test_auditoria_ia1_resolver_converge_en_v_no_solo_en_el_set():
    # C) con net-share/capped call las acciones dependen de V: el resolver debe iterar hasta que V se estabilice
    # (antes cortaba cuando el SET de convertidos no cambiaba, con acciones calculadas sobre el V de la vuelta previa).
    from backend.agentes.ficha import EscenarioF, Instrumento, _equity_y_acciones, _shares_efectivas, resolver_instrumentos
    esc = EscenarioF("base", 1.0e9, 10.0, 3, 0.5)                          # EV $10B
    mand = Instrumento("m", "convertible", principal=1.0e9, conversion_price=20.0, potential_shares=50e6,
                       en_deuda_xbrl=True, liquidacion_efectivo=True, mandatory=True)
    v, det = resolver_instrumentos(esc, deuda_neta=2.0e9, acciones=200e6, dilucion_total=0.0, instrumentos=[mand])
    sc = _shares_efectivas(mand, v)                                        # punto fijo: V consistente con SUS acciones
    eq, acc = _equity_y_acciones(esc, deuda_neta=2.0e9, acciones=200e6, dilucion_total=0.0, dc=0.0, sc=sc,
                                 senior=0.0, wcash=0.0)
    assert abs(v - eq / acc) < 1e-3 and det["acciones_nuevas"] > 0


# ------------------------------------------------------------- auditoría tanda 4 (IA1 §7.2): bordes del puente
def test_solo_el_base_no_da_numero_ni_compra():
    from backend.agentes.ficha import calcular_puente, validar_escenarios
    solo_base = [EscenarioF("base", metrica_terminal=200e6, multiplo_salida=10, anios=3, prob=1.0)]
    assert "faltan escenarios" in validar_escenarios(solo_base)
    assert calcular_puente(solo_base, precio=10.0, deuda_neta=0.0, acciones=100e6, dilucion_total=0.0,
                           clase="especulativa") is None
    assert validar_escenarios(_ESC) is None                      # bull/base/bear completos: sin cambio


def test_recalcular_con_precio_o_acciones_en_cero_no_pisa_la_ficha():
    from dataclasses import replace
    from backend.agentes.ficha import recalcular
    from tests.test_ciclo_integracion import _ficha
    f = _ficha("ASPI", 20.0)
    zona, precio0, acc0 = f.latido.zona, f.puente.precio, f.acciones
    recalcular(f, precio=0.0, acciones=0.0)                     # feed roto: no toca nada
    assert (f.latido.zona, f.puente.precio, f.acciones, f.estado) == (zona, precio0, acc0, f.estado)
    recalcular(f, precio=21.0, acciones=0.0)                    # precio bueno, conteo inválido: no se guarda el 0
    assert f.acciones == acc0 and f.puente.precio == 21.0
    g = replace(f, acciones=None, estado="VIGENTE", motivos_revision=[])
    recalcular(g, precio=21.0)                                   # sin conteo válido → revisión, no zona congelada
    assert g.estado == "EN_REVISION" and any("acciones" in m for m in g.motivos_revision)


def test_convertible_cash_settled_fuera_de_deuda_vale_lo_mismo_que_dentro():
    """Auditoría tanda 4 (IA1 §7.2): el mismo pasivo daba 18,18 declarado en deuda y 19,09 declarado fuera."""
    from backend.agentes.ficha import resolver_instrumentos
    e = EscenarioF("base", metrica_terminal=200e6, multiplo_salida=10, anios=3, prob=1.0)      # EV $2.000M
    mk = lambda en: Instrumento("cv", "convertible", principal=100e6, conversion_price=10.0,   # noqa: E731
                                potential_shares=10e6, en_deuda_xbrl=en, liquidacion_efectivo=True)
    dentro, _ = resolver_instrumentos(e, deuda_neta=100e6, acciones=100e6, dilucion_total=0.0, instrumentos=[mk(True)])
    fuera, _ = resolver_instrumentos(e, deuda_neta=0.0, acciones=100e6, dilucion_total=0.0, instrumentos=[mk(False)])
    assert round(dentro, 2) == round(fuera, 2) == 18.18


def test_conteo_de_acciones_de_relleno_no_da_puente():
    # 28-12 (SNG.DE): acciones=1.0 del pack → el PM veía ret_esp 39% y bull 20x. Un placeholder es un dato faltante.
    from backend.agentes.ficha import ACCIONES_MIN
    pol = {**_POL, "acciones": 1.0}
    assert calcular_puente(_ESC, precio=40.0, clase="satelite", **pol) is None
    assert calcular_puente(_ESC, precio=40.0, clase="satelite", **{**_POL, "acciones": ACCIONES_MIN}) is not None


def test_texto_instrumentos_dice_que_convierte_cada_escenario():
    # 28-12 (SMCI): el PM y el Auditor no veían que el puente ya convertía la preferida → contaron la dilución dos veces.
    from types import SimpleNamespace

    from backend.agentes.ficha import texto_instrumentos
    esc = [EscenarioF("bull", 2.0e9, 10.0, 4, 0.3), EscenarioF("base", 600e6, 8.0, 4, 0.4),
           EscenarioF("bear", 300e6, 6.0, 4, 0.3)]
    r = calcular_puente(esc, precio=10.0, deuda_neta=1.0e9, acciones=178e6, dilucion_total=0.0, clase="satelite",
                        instrumentos=_MP_INSTR)
    f = SimpleNamespace(instrumentos=_MP_INSTR, puente=r[0], escenarios=esc, acciones=178e6, deuda_neta=1.0e9,
                        dilucion_total=0.0)
    t = texto_instrumentos(f)
    assert "YA incluidos en el valor" in t and "178.0M en circulación" in t
    assert "bull: convertible conv2030" in t and "preferida conv. pref_dod +13.3M" in t
    assert "bear: no convierte ninguno; $436M senior al común" in t
    assert texto_instrumentos(SimpleNamespace(**{**f.__dict__, "instrumentos": []})) is None
