"""Auditoría tanda 3 (IA1+IA2, 2026-12-22) — reglas económicas GENERALES, no parches por caso.

- un dividendo cobrado es retorno del accionista (P0.2);
- una reclasificación / un activo no operativo no es caja disponible (P0.1);
- un escenario incompleto no da número; horizontes distintos no se mezclan;
- una cita "sec.gov" pelada no es un filing;
- puente vs memo: comparabilidad en TODOS los escenarios; tope del memo por ACUERDO DE ZONA (NRG);
- la objeción ALTA del Auditor demora SOLO la orden a la que apunta (B7) y la 1ª auditoría se persiste (B5);
- pack: un tag de deuda rancio no manda (P1); capex ausente ≠ capex cero (P2).
"""
from dataclasses import dataclass, field
from datetime import date

from backend.agentes import data_pack as dp
from backend.agentes.ficha import (EscenarioF, Ficha, _cita_es_filing, _no_comparables, aplicar_ajustes_balance,
                                   backfill_desde_dossier, calcular_puente, validar_escenarios)
from backend.agentes.ips import IPS, ContextoTicker
from backend.agentes.ledger_decisiones import LedgerDecisiones
from backend.agentes.orquestador_decision import OrquestadorDecision, tickers_demorados
from backend.agentes.schemas import AgentMeta, AuditObjecion, AuditReport, Falsador, PMAccion, PMDecision


# --------------------------------------------------------------------------- helpers

def _esc(nombre, metrica, mult, prob, anios=4, **kw):
    return EscenarioF(nombre=nombre, metrica_terminal=metrica, multiplo_salida=mult, anios=anios, prob=prob, **kw)


def _tres(**kw):
    return [_esc("bear", 200e6, 5, 0.25, **kw), _esc("base", 500e6, 8, 0.50, **kw), _esc("bull", 900e6, 12, 0.25, **kw)]


def _puente(escs, precio=30.0, acciones=100e6, deuda_neta=0.0, clase="core", **kw):
    return calcular_puente(escs, precio=precio, deuda_neta=deuda_neta, acciones=acciones, dilucion_total=0.0,
                           clase=clase, **kw)


# --------------------------------------------------------------------------- P0.2 dividendos

def test_dividendo_explicito_se_acredita_al_accionista():
    """$400M de dividendos en 4 años sobre 100M acciones = $4/acción cobrados: suben el valor total y el retorno
    (antes se restaban del equity y nunca se acreditaban)."""
    sin = _puente(_tres(distributions=400e6))                          # legacy sin recompra → dividendo puro
    con = _puente(_tres(distributions=400e6, dividends=400e6))
    nada = _puente(_tres())
    p_sin, p_con, p_nada = sin[0], con[0], nada[0]
    assert p_con.dividendos_accion == {"bear": 4.0, "base": 4.0, "bull": 4.0}
    assert abs(p_con.valor_accion["base"] - p_nada.valor_accion["base"]) < 1e-6   # el efectivo pasó a manos del accionista
    assert p_sin.valor_accion == p_con.valor_accion                    # legacy sin recompra = dividendo puro
    assert p_con.retorno_esperado == p_nada.retorno_esperado


def test_dividendo_topeado_a_lo_que_salio_de_la_caja():
    """Solo se acredita lo que está en `distributions` (si no, sería valor gratis que nunca salió del equity)."""
    p = _puente(_tres(distributions=100e6, dividends=400e6))[0]
    assert p.dividendos_accion["base"] == 1.0


def test_legacy_con_recompra_no_inventa_el_dividendo():
    """Legacy (dividends=None) con recompra modelada: la parte de dividendo no se sabe → 0 (conservador)."""
    p = _puente(_tres(distributions=400e6, buyback_shares=5e6))[0]
    assert p.dividendos_accion == {}


def test_recompra_explicita_y_dividendo_separados():
    """$300M recompra (retira 10M acciones) + $100M dividendos: el dividendo se acredita sobre el MAYOR conteo
    (hoy, 100M) → $1/acción; la recompra ya rinde vía el denominador."""
    p = _puente(_tres(distributions=400e6, dividends=100e6, buyback_shares=10e6))[0]
    assert p.dividendos_accion["base"] == 1.0


def test_tope_del_memo_compara_sin_dividendos():
    """El memo da el valor SIN dividendos cobrados → el chequeo puente↔memo no debe ver una diferencia falsa
    por el dividendo acreditado (si no, todas las pagadoras quedarían topeadas)."""
    @dataclass
    class _E:
        nombre: str
        metrica_terminal: float
        multiplo_salida: float
        anios: int
        prob: float
        distributions: float = 0.0
        dividends: float | None = None
        valor_accion_memo: float | None = None

    @dataclass
    class _Inv:
        analyst_classification: str = "core"

    @dataclass
    class _D:
        invertibilidad: _Inv
        escenarios: list
        dilucion_esperada_pct: float = 0.0
        falsador: object = None

    # valor de la acción a T: bear 10, base 40, bull 108 (deuda 0, 100M acciones), menos $4 de dividendos pagados
    escs = [_E("bear", 280e6, 5, 4, 0.25, 400e6, 400e6, 10.0), _E("base", 550e6, 8, 4, 0.5, 400e6, 400e6, 40.0),
            _E("bull", 933.33e6, 12, 4, 0.25, 400e6, 400e6, 108.0)]
    f = backfill_desde_dossier("PAGA", _D(_Inv(), escs), deuda_neta=0.0, acciones=100e6, precio=30.0)
    assert all(e.valor_memo is None for e in f.escenarios)            # sin tope: puente sin dividendos = memo
    assert f.puente.dividendos_accion["base"] == 4.0
    assert abs(f.puente.valor_accion["base"] - 44.0) < 0.01


# --------------------------------------------------------------------------- escenarios inválidos

def test_escenario_incompleto_no_da_numero():
    escs = _tres()
    escs[0] = _esc("bear", None, 5, 0.25)
    assert validar_escenarios(escs) is not None
    assert _puente(escs) is None                                       # antes: descartaba el bear y renormalizaba


def test_horizontes_distintos_no_se_mezclan():
    escs = [_esc("bear", 200e6, 5, 0.25, anios=3), _esc("base", 500e6, 8, 0.5), _esc("bull", 900e6, 12, 0.25)]
    assert "horizontes" in validar_escenarios(escs)
    assert _puente(escs) is None


def test_probabilidades_que_no_suman_uno():
    escs = [_esc("bear", 200e6, 5, 0.25), _esc("base", 500e6, 8, 0.25), _esc("bull", 900e6, 12, 0.25)]
    assert "suman" in validar_escenarios(escs)
    assert _puente(escs) is None
    assert validar_escenarios(_tres()) is None


# --------------------------------------------------------------------------- P0.1 caja disponible

@dataclass
class _Aj:
    concepto: str
    tipo: str
    monto_usd: float
    acciones: float = 0.0
    source_url: str | None = None


@dataclass
class _DAj:
    ajustes_balance: list = field(default_factory=list)


def test_reclasificacion_no_es_caja_disponible():
    """AG1.DE: la reclasificación ABS (+$1.739M) baja la deuda neta (valor) pero NO entra a la caja disponible."""
    d = _DAj([_Aj("RECLASIFICACIÓN deuda ABS sin recurso", "caja_adicional", 1739e6)])
    dn, acc, caja, reg, mot = aplicar_ajustes_balance(d, deuda_neta=3000e6, acciones=221e6, caja=757e6)
    assert dn == 3000e6 - 1739e6 and caja == 757e6 and acc == 221e6 and not mot


def test_emision_posterior_si_es_caja():
    d = _DAj([_Aj("ATM posterior al cierre", "caja_adicional", 100e6, acciones=5e6)])
    dn, acc, caja, _r, _m = aplicar_ajustes_balance(d, deuda_neta=0.0, acciones=100e6, caja=50e6)
    assert dn == -100e6 and caja == 150e6 and acc == 105e6


def test_activo_no_operativo_baja_deuda_neta_sin_tocar_caja():
    d = _DAj([_Aj("participación 18,99% en asociada cotizada", "activo_no_operativo", 275e6)])
    dn, acc, caja, reg, _m = aplicar_ajustes_balance(d, deuda_neta=500e6, acciones=10e6, caja=80e6)
    assert dn == 225e6 and caja == 80e6 and reg[0]["aplicado"]


def test_verificador_exige_respaldo_al_activo_no_operativo():
    from backend.agentes.verificador import revisar_ajustes_balance
    # R6 simétrico (23-12): sin memo que lo contradiga, una fuente no primaria se APLICA con nota (igual que un adverso)
    rech, notas = revisar_ajustes_balance([_Aj("stake", "activo_no_operativo", 100e6, source_url="https://blog.x")],
                                          memo=None)
    assert rech == [] and "respaldo a ponderar" in notas[0]


# --------------------------------------------------------------------------- cita a filing

def test_cita_sec_gov_pelada_no_es_filing():
    assert not _cita_es_filing("https://www.sec.gov/")
    assert not _cita_es_filing("sec.gov (10-Q)")
    assert _cita_es_filing("https://www.sec.gov/Archives/edgar/data/1583708/000158370826000064/s-20261031.htm")
    assert _cita_es_filing("https://www.sec.gov/ix?doc=/Archives/edgar/data/1583708/000158370826000064/x.htm")
    assert _cita_es_filing("10-Q accn 0001583708-26-000064")


# --------------------------------------------------------------------------- puente ↔ memo

def test_no_comparables_mira_todos_los_escenarios():
    assert _no_comparables({"base": 0.0, "bull": 50.0}, {"base": 100.0, "bull": 50.0}, 40.0)[0] == "base"
    assert _no_comparables({"base": 40.0, "bull": 200.0}, {"base": 41.0, "bull": 57.0}, 40.0)[0] == "bull"
    assert _no_comparables({"bear": 0.0, "base": 40.0}, {"bear": 3.0, "base": 41.0}, 40.0) is None   # bear pisado en 0
    assert _no_comparables({"base": 40.0, "bull": 80.0}, {"base": 36.0, "bull": 90.0}, 40.0) is None


def _dossier_memo(memo_vals, clase="core"):
    @dataclass
    class _E:
        nombre: str
        metrica_terminal: float
        multiplo_salida: float
        anios: int
        prob: float
        valor_accion_memo: float | None = None

    @dataclass
    class _Inv:
        analyst_classification: str

    @dataclass
    class _D:
        invertibilidad: _Inv
        escenarios: list
        dilucion_esperada_pct: float = 0.0
        falsador: object = None
    base = [("bear", 200e6, 5, 0.25), ("base", 500e6, 8, 0.5), ("bull", 900e6, 12, 0.25)]
    return _D(_Inv(clase), [_E(n, m, x, 4, p, memo_vals.get(n)) for n, m, x, p in base])


def test_tope_que_no_cambia_la_zona_queda_vigente():
    # puente: bear 10, base 40, bull 108 → E[V] 49,5. Memo base 38 (−5%): tope, misma zona a precio 60 (RECORTE)
    f = backfill_desde_dossier("X", _dossier_memo({"base": 37.0}), deuda_neta=0.0, acciones=100e6, precio=60.0)
    assert f.estado == "VIGENTE" and any("no cambia la zona" in n for n in f.notas_verificador)


def test_tope_que_cambia_la_zona_avisa_sin_bloquear():
    """R4 sale (23-12): la ficha valúa con el PUENTE; si la zona cambia con los valores del memo, AVISA (no bloquea ni
    toma el menor). Bloquear frenaba fichas en el borde según el precio del día (revisión 2026-12-22)."""
    # puente E[V] = 0,25·10 + 0,5·40 + 0,25·108 = 49,5 → COMPRA core si precio ≤ 49,5/1,12⁴ ≈ 31,46. Justo adentro con
    # el puente; con el memo (base 30 → E[V] 44,5) queda afuera → la zona depende de la lectura.
    precio = 49.5 / (1.12 ** 4) - 0.2
    f = backfill_desde_dossier("X", _dossier_memo({"base": 30.0}), deuda_neta=0.0, acciones=100e6, precio=precio)
    assert f.estado == "VIGENTE" and f.latido.zona == "COMPRA"          # valúa con el puente
    assert any("la zona CAMBIA según la lectura" in n for n in f.notas_verificador)


# --------------------------------------------------------------------------- B7 demora por orden

def _acc(tk, peso=0.03, accion="comprar"):
    return PMAccion(ticker=tk, accion=accion, peso_objetivo=peso, conviccion_0_1=0.6, por_que_ese_tamano="x",
                    tesis="t", falsador=Falsador(afirmacion="a", fecha_limite="2027-06-30", que_lo_mataria="b"),
                    que_me_haria_vender="c")


def _dec(acciones):
    return PMDecision(meta=AgentMeta(agent="pm", prompt_version="pm_v1", model="claude-opus-5-5"),
                      acciones=acciones, operar_ahora=True, respuestas_flags=[], razon_timing="evento")


def _aud(*objs):
    return AuditReport(meta=AgentMeta(agent="auditor", prompt_version="auditor_v1", model="claude-sonnet-5-5"),
                       objeciones=list(objs), devuelve_al_pm=bool(objs))


def _obj(sev="alta", ticker=None, tipo="verificacion_fallida", proceso=False):
    # R9 (23-12): demoran solo las fallas de VERIFICACIÓN o de PROCESO → los tests de alcance usan esas
    return AuditObjecion(tipo=tipo, detalle="d", severidad=sev, ticker=ticker, proceso=proceso)


def test_alta_de_inversion_no_demora_nada():
    """R9 (operador 23-12, IA1+IA2): una ALTA por discrepancia de inversión vuelve al PM, no demora."""
    dec = _dec([_acc("AG1.DE"), _acc("ICHR")])
    assert tickers_demorados(_aud(_obj(ticker="ICHR", tipo="coherencia")), dec, {}, {}) == []
    assert tickers_demorados(_aud(_obj(tipo="omision_material")), dec, {}, {}) == []


def test_alta_sobre_un_nombre_no_demora_a_los_otros():
    """22-12: ALTA sobre ICHR (bloqueada por el gate) demoró también AG1.DE → 100% caja. Ahora solo ICHR."""
    dec = _dec([_acc("AG1.DE"), _acc("ICHR")])
    finales = {"AG1.DE": 0.03}                                         # ICHR no pasó el gate
    assert tickers_demorados(_aud(_obj(ticker="ICHR")), dec, {}, finales) == ["ICHR"]
    assert tickers_demorados(_aud(_obj(ticker="ichr ")), dec, {}, finales) == ["ICHR"]   # normaliza


def test_alta_sin_ticker_o_irreconocible_demora_todo():
    dec = _dec([_acc("AG1.DE"), _acc("CSU.TO")])
    assert tickers_demorados(_aud(_obj()), dec, {}, {}) == ["AG1.DE", "CSU.TO"]
    assert tickers_demorados(_aud(_obj(ticker="AG1")), dec, {}, {}) == ["AG1.DE", "CSU.TO"]   # fail-safe


def test_alta_sobre_tenencia_no_tocada_no_demora_compras():
    dec = _dec([_acc("CSU.TO")])
    assert tickers_demorados(_aud(_obj(ticker="OKLO")), dec, {"OKLO": 0.05}, {"CSU.TO": 0.03, "OKLO": 0.05}) == []


def test_media_no_demora_y_venta_nunca_se_demora():
    dec = _dec([_acc("OKLO", 0.0, "vender"), _acc("CSU.TO")])
    assert tickers_demorados(_aud(_obj("media", "CSU.TO")), dec, {"OKLO": 0.05}, {}) == []
    assert tickers_demorados(_aud(_obj("alta", "OKLO")), dec, {"OKLO": 0.05}, {}) == []


def _ips():
    return IPS({"max_posiciones": 12, "peso_max_nombre": 0.20, "max_por_sector": 0.30, "max_por_cuello": 0.35,
                "caja_min": 0.0, "caja_max": 1.0, "max_ops_semana": 9, "market_cap_min_usd": 150e6,
                "market_cap_max_usd": 60e9, "adv_min_usd": 3e6})


class _AuditorSecuencia:
    """1ª ronda: ALTA sobre OKLO; 2ª ronda (tras la re-decisión): ALTA solo sobre OKLO otra vez."""
    def __init__(self):
        self.n = 0

    def auditar(self, *a, **k):
        self.n += 1
        return _aud(AuditObjecion(tipo="verificacion_fallida", detalle=f"ronda {self.n}", severidad="alta",
                                  ticker="OKLO"))


def test_circuito_demora_por_orden_y_persiste_las_dos_auditorias(tmp_path):
    ledger = LedgerDecisiones(path=tmp_path / "ld.jsonl")
    orq = OrquestadorDecision(_ips(), ledger, auditor=_AuditorSecuencia())
    dec = _dec([_acc("OKLO", 0.05), _acc("MP", 0.05)])
    ctx = {"OKLO": ContextoTicker(sector="energia", cuello="smr", market_cap=5e9, adv_usd=10e6),
           "MP": ContextoTicker(sector="materiales", cuello="tierras_raras", market_cap=8e9, adv_usd=10e6)}
    res = orq.procesar(dec, cartera_actual={}, caja_actual=1.0, contexto=ctx, ciclo="2026-12-22",
                       reevaluar_auditor_fn=lambda objs: dec)          # el PM mantiene su decisión por escrito
    assert res.demoradas == ["OKLO"]                                   # MP NO se demora (antes: ambas)
    assert res.auditoria_inicial is not None and res.auditoria_inicial.objeciones[0].detalle == "ronda 1"
    assert res.auditoria.objeciones[0].detalle == "ronda 2"
    cart = ledger.ultima_cartera()
    assert [o.detalle for o in cart.auditoria_inicial] == ["ronda 1"]
    assert [o.detalle for o in cart.auditoria_final] == ["ronda 2"]
    assert cart.auditoria_inicial[0].ticker == "OKLO" and cart.demoradas == ["OKLO"]
    ejec = {r["ticker"]: r["ejecutada"] for r in ledger._eventos() if r.get("tipo") == "decision"}
    assert ejec == {"OKLO": False, "MP": True}


def test_auditoria_truncada_sigue_bloqueando_todo():
    """El fail-safe del Auditor (payload None → ALTA sin ticker) mantiene el bloqueo total."""
    dec = _dec([_acc("OKLO"), _acc("MP")])
    trunc = _obj("alta", None, tipo="coherencia", proceso=True)
    assert tickers_demorados(_aud(trunc), dec, {}, {"OKLO": 0.03, "MP": 0.03}) == ["OKLO", "MP"]


# --------------------------------------------------------------------------- pack P1/P2

def _pt(metric, value, pe, unit="USD", tag=None):
    from backend.agentes.provenance import DataKind, DataPoint, Source, Verification
    return DataPoint(entity="X", metric=metric, value=value, unit=unit, kind=DataKind.ORIGINAL,
                     verification=Verification.CONFIRMED_FILING, source=Source(name="SEC"), period_end=pe,
                     known_at=pe, xbrl_tag=tag, note=f"accn={metric}")


def test_capex_ausente_no_es_capex_cero():
    pts = [_pt("cash", 700e6, date(2026, 9, 30)), _pt("cash_used_ops", 1300e6, date(2025, 12, 31))]
    fcf = {p.metric: p for p in dp.fuente_calculadoras("X", date(2026, 12, 22), pts)}["fcf"]
    assert fcf.value is None and "NO es igual al flujo operativo" in fcf.note


def test_capex_de_otro_ejercicio_no_se_combina():
    pts = [_pt("cash", 700e6, date(2026, 9, 30)), _pt("cash_used_ops", 1300e6, date(2025, 12, 31)),
           _pt("capex", 50e6, date(2019, 12, 31))]
    fcf = {p.metric: p for p in dp.fuente_calculadoras("X", date(2026, 12, 22), pts)}["fcf"]
    assert fcf.value is None


def test_capex_desconocido_no_afirma_que_no_quema_caja():
    """Revisión de código: sin capex, flujo operativo positivo NO prueba que no quema (capex puede ser mayor)."""
    pts = [_pt("cash", 700e6, date(2026, 9, 30)), _pt("cash_used_ops", 50e6, date(2025, 12, 31))]
    rw = {p.metric: p for p in dp.fuente_calculadoras("X", date(2026, 12, 22), pts)}["cash_runway_months"]
    assert rw.estado == "MISSING" and "capex DESCONOCIDO" in rw.note


def test_capex_de_otro_ejercicio_sirve_de_estimacion_para_la_pista():
    """Para el FCF no se combina (otro ejercicio); para la PISTA se usa como estimación conservadora (antes de la
    tanda 3 se restaba: sacarlo volvía más optimista la pista justo en el caso rancio)."""
    pts = [_pt("cash", 700e6, date(2026, 9, 30)), _pt("cash_used_ops", 50e6, date(2025, 12, 31)),
           _pt("capex", 200e6, date(2023, 12, 31))]
    out = {p.metric: p for p in dp.fuente_calculadoras("X", date(2026, 12, 22), pts)}
    assert out["fcf"].value is None
    rw = out["cash_runway_months"]
    assert rw.value == round(700e6 / (150e6 / 12), 1) and "otro ejercicio" in rw.note


def test_capex_del_mismo_ejercicio_da_fcf():
    pts = [_pt("cash", 700e6, date(2026, 9, 30)), _pt("cash_used_ops", 1300e6, date(2025, 12, 31)),
           _pt("capex", 113e6, date(2025, 12, 31))]
    fcf = {p.metric: p for p in dp.fuente_calculadoras("X", date(2026, 12, 22), pts)}["fcf"]
    assert fcf.value == 1187e6


def _valuacion(pts):
    return {p.metric: p for p in dp.fuente_valuacion("X", date(2026, 12, 22), pts)}


def test_deuda_rancia_no_tapa_al_convertible_fresco():
    """S: LongTermDebtNoncurrent $0 de 2022 tapaba $1.408M de convertible del 10-Q de oct-26 → deuda $0."""
    pts = [_pt("market_cap", 11.8e9, date(2026, 12, 22)), _pt("cash", 1955e6, date(2026, 10, 31)),
           _pt("liquidez", 1955e6, date(2026, 10, 31)),
           _pt("long_term_debt", 0.0, date(2022, 1, 31), tag="LongTermDebtNoncurrent"),
           _pt("convertible_debt", 1408e6, date(2026, 10, 31), tag="ConvertibleLongTermNotesPayable")]
    v = _valuacion(pts)
    assert v["deuda_total"].value == 1408e6 and "REEMPLAZADO" in v["deuda_total"].note


def test_convertible_que_reemplaza_al_lp_rancio_no_pierde_la_deuda_corriente():
    """Revisión de código: al reemplazar el LP no-corriente rancio por el convertible, la deuda corriente fresca (un
    préstamo a plazo) se sigue sumando — antes se sumaba con el LP rancio."""
    pts = [_pt("market_cap", 11.8e9, date(2026, 12, 22)), _pt("cash", 1955e6, date(2026, 10, 31)),
           _pt("liquidez", 1955e6, date(2026, 10, 31)),
           _pt("long_term_debt", 0.0, date(2022, 1, 31), tag="LongTermDebtNoncurrent"),
           _pt("convertible_debt", 1408e6, date(2026, 10, 31), tag="ConvertibleNotesPayable"),
           _pt("debt_current", 300e6, date(2026, 10, 31), tag="LongTermDebtCurrent")]
    assert _valuacion(pts)["deuda_total"].value == 1708e6


def test_deuda_rancia_sin_reemplazo_se_mantiene_y_se_marca():
    """Sin reemplazo fresco, sacar la deuda rancia la BAJARÍA (EXE: $875M de deuda corriente del 1T) → se mantiene
    y se marca para verificar. Nunca se borra deuda en silencio."""
    pts = [_pt("market_cap", 20e9, date(2026, 12, 22)), _pt("cash", 118e6, date(2026, 9, 30)),
           _pt("liquidez", 118e6, date(2026, 9, 30)),
           _pt("long_term_debt", 4632e6, date(2026, 9, 30), tag="LongTermDebtNoncurrent"),
           _pt("debt_current", 875e6, date(2026, 3, 31), tag="LongTermDebtCurrent")]
    v = _valuacion(pts)
    assert v["deuda_total"].value == 5507e6
    assert "RANCIO" in v["deuda_total"].note and "2026-03-31" in v["deuda_total"].note


def test_deuda_fresca_no_cambia():
    pts = [_pt("market_cap", 5e9, date(2026, 12, 22)), _pt("cash", 676e6, date(2026, 9, 30)),
           _pt("liquidez", 676e6, date(2026, 9, 30)),
           _pt("long_term_debt", 3850e6, date(2026, 9, 30), tag="LongTermDebt")]
    v = _valuacion(pts)
    assert v["deuda_total"].value == 3850e6 and "rancios" not in v["deuda_total"].note


# --------------------------------------------------------------------------- rehacer sin deep

def test_rehacer_conserva_el_bloqueo_manual_del_operador():
    """AG1.DE: el operador la puso EN_REVISION a mano ("NO comprar hasta re-deep"); un rehacer sin deep la volvía
    VIGENTE (medido en seco el 22-12). Los motivos "operador …" sobreviven; los de reglas no."""
    from ops.rehacer_fichas import bloqueos_del_operador

    @dataclass
    class _F:
        motivos_revision: list
    f = _F(["operador 2026-12-22 (auditoría tanda 3): NO comprar hasta re-deep", "tope del memo: la zona cambia"])
    assert bloqueos_del_operador(f) == ["operador 2026-12-22 (auditoría tanda 3): NO comprar hasta re-deep"]
    assert bloqueos_del_operador(_F([])) == []


def test_recalcular_con_escenarios_invalidos_no_congela_la_zona():
    """Revisión de código: una ficha VIGENTE del store con probabilidades que no suman 1 (antes se renormalizaba)
    no puede quedar con la zona vieja — el recálculo diario la marca EN_REVISION."""
    from backend.agentes.ficha import recalcular
    f = backfill_desde_dossier("X", _dossier_memo({}), deuda_neta=0.0, acciones=100e6, precio=30.0)
    assert f.estado == "VIGENTE" and f.latido.zona == "COMPRA"
    f.escenarios[0].prob = 0.20                                   # suma 0,95
    recalcular(f, precio=30.0)
    assert f.estado == "EN_REVISION" and any("escenarios inválidos" in m for m in f.motivos_revision)
    recalcular(f, precio=30.0)
    assert sum("escenarios inválidos" in m for m in f.motivos_revision) == 1       # no se duplica
