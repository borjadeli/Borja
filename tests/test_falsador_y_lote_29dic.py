"""29-12 (corrida del PM del 28-12): falsadores que perdían el umbral + pesos que no se podían ejecutar (CSU.TO).

1. El ledger guarda `que_lo_mataria` y `que_me_haria_vender` (se tiraban).
2. La memoria muestra el último falsador CON umbral del episodio; una reescritura en prosa va al lado, no lo pisa.
3. El gate marca los falsadores sin métrica ni umbral (suficiencia; no bloquea). En validar_ips no aplica.
4. El gate redondea los aumentos a acciones enteras con la misma función del paper: el ledger registra lo
   ejecutable y validar_ips lo muestra. Sin precio o sin NAV no cambia nada.
5. La cartera del PM dice cuánto pesa una acción cuando es ≥0,5% del NAV.
"""
from datetime import date

from backend.agentes.ips import IPS, ContextoTicker
from backend.agentes.ledger_decisiones import LedgerDecisiones, tiene_umbral
from backend.agentes.orquestador_decision import OrquestadorDecision
from backend.agentes.packet_pm import construir_packet, render_packet
from backend.agentes.schemas import AgentMeta, Falsador, PMAccion, PMDecision

# Caso real del 28-12: CSU.TO a US$1.963,48 sobre un NAV de US$103.383 → 1 acción = 1,9%; 5 acciones = 9,5%.
PX_CSU, NAV = 1963.48, 103383.0
W_5 = 5 * PX_CSU / NAV          # 9,50%
W_6 = 6 * PX_CSU / NAV          # 11,40%


def _ips():
    return IPS({"max_posiciones": 12, "peso_max_nombre": 0.20, "max_por_sector": 0.30, "max_por_cuello": 0.35,
                "caja_min": 0.0, "caja_max": 1.0, "max_ops_semana": 9, "market_cap_min_usd": 150e6,
                "market_cap_max_usd": 60e9, "adv_min_usd": 3e6, "cap_flag_supervivencia": 0.04})


def _acc(tk, accion, peso, fals="ROE < 14% dos trimestres seguidos", mataria="ROE 4T27 < 14%", vender="P/B > 2x"):
    return PMAccion(ticker=tk, accion=accion, peso_objetivo=peso, conviccion_0_1=0.5, por_que_ese_tamano="x",
                    tesis="t", falsador=Falsador(afirmacion=fals, fecha_limite="2028-02-28", que_lo_mataria=mataria),
                    que_me_haria_vender=vender)


def _dec(acciones, prompt_version="pm_v1"):
    return PMDecision(meta=AgentMeta(agent="pm", prompt_version=prompt_version, model="claude-opus-5-5"),
                      acciones=acciones, operar_ahora=True, respuestas_flags=[], razon_timing="r")


def _ctx():
    return {"CSU.TO": ContextoTicker(sector="software", cuello="vms", market_cap=40e9, adv_usd=200e6),
            "DLO": ContextoTicker(sector="pagos", cuello="em", market_cap=4e9, adv_usd=50e6)}


def _orq(tmp_path):
    return OrquestadorDecision(_ips(), LedgerDecisiones(path=tmp_path / "ld.jsonl"))


# ---------------------------------------------------------------- 1-2. ledger + memoria

def test_tiene_umbral_es_formato_no_contenido():
    assert tiene_umbral("ROE < 14% dos trimestres seguidos")
    assert tiene_umbral("El banco deja de ganar su costo de capital", "ROE 4T27 < 14%")   # el umbral en que_lo_mataria
    assert not tiene_umbral("El margen vuelve al valle", "")
    assert not tiene_umbral("Esperar fue un error.", None)


def test_ledger_guarda_que_lo_mataria_y_que_me_haria_vender(tmp_path):
    ld = LedgerDecisiones(path=tmp_path / "ld.jsonl")
    ld.registrar_decision(_acc("INTR", "comprar", 0.045), ciclo="2026-12-23")
    d = LedgerDecisiones(path=tmp_path / "ld.jsonl").decisiones()[0]
    assert d.falsador_que_lo_mataria == "ROE 4T27 < 14%" and d.que_me_haria_vender == "P/B > 2x"


def test_memoria_no_pierde_el_umbral_si_el_pm_lo_reescribe_en_prosa(tmp_path):
    ld = LedgerDecisiones(path=tmp_path / "ld.jsonl")
    ld.registrar_decision(_acc("INTR", "comprar", 0.045), ciclo="2026-12-23")
    ld.registrar_decision(_acc("INTR", "mantener", 0.045, fals="El banco deja de ganar su costo de capital",
                               mataria="", vender="si la tesis se rompe"), ciclo="2026-12-28")
    f = ld.memoria_por_ticker()["INTR"]["falsador"]
    assert f["afirmacion"] == "ROE < 14% dos trimestres seguidos" and f["ciclo"] == "2026-12-23"
    assert f["reescrito"] == {"ciclo": "2026-12-28", "afirmacion": "El banco deja de ganar su costo de capital"}
    assert ld.memoria_por_ticker()["INTR"]["vender"]["texto"] == "si la tesis se rompe"   # la última condición


def test_memoria_un_falsador_nuevo_con_umbral_reemplaza_al_anterior(tmp_path):
    ld = LedgerDecisiones(path=tmp_path / "ld.jsonl")
    ld.registrar_decision(_acc("INTR", "comprar", 0.045), ciclo="2026-12-23")
    ld.registrar_decision(_acc("INTR", "mantener", 0.045, fals="ROE < 12% en el 2T27"), ciclo="2026-12-28")
    f = ld.memoria_por_ticker()["INTR"]["falsador"]
    assert f["afirmacion"] == "ROE < 12% en el 2T27" and "reescrito" not in f


def test_memoria_el_umbral_no_cruza_de_episodio(tmp_path):
    ld = LedgerDecisiones(path=tmp_path / "ld.jsonl")
    ld.registrar_decision(_acc("INTR", "comprar", 0.045), ciclo="2026-12-01")
    ld.registrar_decision(_acc("INTR", "vender", 0.0), ciclo="2026-12-10", peso_resultante=0.0)
    ld.registrar_decision(_acc("INTR", "comprar", 0.03, fals="El banco deja de ganar su costo", mataria=""),
                          ciclo="2026-12-20")
    f = ld.memoria_por_ticker()["INTR"]["falsador"]
    assert f["afirmacion"] == "El banco deja de ganar su costo" and "reescrito" not in f


def test_memoria_el_falsador_de_la_espera_no_pasa_a_la_posicion(tmp_path):
    """Caso WATR.L 27→28-12: 'esperar fue un error si sube >15%' (acción caja) NO es el falsador de la compra."""
    ld = LedgerDecisiones(path=tmp_path / "ld.jsonl")
    ld.registrar_decision(_acc("WATR.L", "caja", 0.0, fals="Esperar fue un error si sube >15% antes del update"),
                          ciclo="2026-12-27", ejecutada=False, peso_resultante=0.0)
    ld.registrar_decision(_acc("WATR.L", "comprar", 0.02, fals="El núcleo de EE.UU. se achica", mataria=""),
                          ciclo="2026-12-28")
    f = ld.memoria_por_ticker()["WATR.L"]["falsador"]
    assert f["afirmacion"] == "El núcleo de EE.UU. se achica" and "reescrito" not in f


def test_packet_muestra_el_falsador_vigente_la_reescritura_y_la_condicion_de_venta():
    memoria = [{"ticker": "INTR", "original": {"ciclo": "2026-12-23", "tesis": "banco digital"},
                "ultima": {"ciclo": "2026-12-28", "accion": "mantener", "tesis": "t", "conviccion": 0.4,
                           "ejecutada": False},
                "falsador": {"afirmacion": "ROE < 14% dos trimestres seguidos", "fecha": "2028-02-28",
                             "ciclo": "2026-12-23", "mataria": "ROE 4T27 < 14%",
                             "reescrito": {"ciclo": "2026-12-28", "afirmacion": "El banco deja de ganar su costo"}},
                "vender": {"ciclo": "2026-12-28", "texto": "P/B > 2x o ROE < 12%"}}]
    txt = render_packet(construir_packet(fichas={}, posiciones={}, caja_pct=1.0, equity=100000.0,
                                         decisiones_previas=memoria, as_of=date(2026, 12, 29)))
    assert "tu falsador (2026-12-23): ROE < 14% dos trimestres seguidos" in txt
    assert "lo que lo mataría: ROE 4T27 < 14%" in txt
    assert "el 2026-12-28 lo reescribiste sin métrica ni umbral: «El banco deja de ganar su costo»" in txt
    assert "lo que te haría vender (2026-12-28): P/B > 2x o ROE < 12%" in txt


# ---------------------------------------------------------------- 3. suficiencia del falsador

def test_gate_marca_falsadores_sin_umbral_sin_bloquear(tmp_path):
    orq = _orq(tmp_path)
    dec = _dec([_acc("DLO", "comprar", 0.05, fals="La compresión de la tasa no se modera", mataria="")])
    r = orq._gate(dec, {}, _ctx(), {}, date(2026, 12, 29), None, None, None, True, None, {}, {})
    assert any("falsador SIN métrica ni umbral en DLO" in a for a in r.alertas)
    assert r.pesos_finales.get("DLO") == 0.05                       # no bloquea: el tamaño es del PM


def test_gate_no_marca_falsadores_en_validar_ips(tmp_path):
    orq = _orq(tmp_path)
    dec = _dec([_acc("DLO", "comprar", 0.05, fals="(validar_ips)", mataria="(validar_ips)")],
               prompt_version="validar_ips")
    r = orq._gate(dec, {}, _ctx(), {}, date(2026, 12, 29), None, None, None, True, None, {}, {})
    assert not any("falsador SIN" in a for a in r.alertas)


# ---------------------------------------------------------------- 4. acciones enteras en el gate

def _gate_csu(tmp_path, objetivo, precios=True, nav=NAV):
    orq = _orq(tmp_path)
    orq._nav_usd = nav
    orq._precios_usd = {"CSU.TO": PX_CSU} if precios else {}
    dec = _dec([_acc("CSU.TO", "aumentar", objetivo)])
    return orq._gate(dec, {"CSU.TO": W_5}, _ctx(), {}, date(2026, 12, 29), None, None, None, True, None, {}, {})


def test_gate_csu_11_no_ejecutable_queda_en_el_peso_actual(tmp_path):
    r = _gate_csu(tmp_path, 0.11)
    assert abs(r.pesos_finales["CSU.TO"] - W_5) < 1e-9               # sin aumento fantasma
    assert any("CSU.TO: 11.0% no es ejecutable en acciones enteras (1 acción = 1.9% del NAV) — queda en 9.5%, "
               "sin operar; el siguiente peso posible es 11.4%" in a for a in r.alertas)


def test_gate_csu_13_se_autoriza_lo_ejecutable(tmp_path):
    r = _gate_csu(tmp_path, 0.13)
    assert abs(r.pesos_finales["CSU.TO"] - W_6) < 1e-9               # 6 acciones = 11,4%, lo que compra el paper
    assert any("se autoriza 11.4%" in a for a in r.alertas)


def test_gate_peso_ejecutable_pasa_sin_alerta(tmp_path):
    r = _gate_csu(tmp_path, W_6)
    assert abs(r.pesos_finales["CSU.TO"] - W_6) < 1e-9
    assert not any("acciones enteras" in a for a in r.alertas)


def test_gate_sin_precio_o_sin_nav_no_redondea(tmp_path):
    assert _gate_csu(tmp_path, 0.11, precios=False).pesos_finales["CSU.TO"] == 0.11
    assert _gate_csu(tmp_path, 0.11, nav=None).pesos_finales["CSU.TO"] == 0.11


def test_procesar_el_ledger_registra_lo_ejecutable(tmp_path):
    orq = _orq(tmp_path)
    res = orq.procesar(_dec([_acc("CSU.TO", "aumentar", 0.11)]), cartera_actual={"CSU.TO": W_5},
                       caja_actual=1 - W_5, contexto=_ctx(), ciclo="2026-12-29", precios={"CSU.TO": PX_CSU},
                       nav_usd=NAV)
    d = orq.ledger.decisiones()[-1]
    assert d.ejecutada is False and abs(d.peso_resultante - W_5) < 1e-9
    assert abs(res.caja_final - (1 - W_5)) < 1e-5                    # el orquestador redondea a 6 decimales


def test_validar_ips_muestra_el_redondeo(tmp_path):
    from backend.agentes.runner_semanal import _gate_en_seco
    out = _gate_en_seco(_orq(tmp_path), {"CSU.TO": 0.11}, {"CSU.TO": W_5}, contexto=_ctx(), flags={},
                        hoy=date(2026, 12, 29), cargas=None, comprable=None, pipeline_fresco=True, admis=None,
                        clase={}, verifs={}, nav=NAV, precios={"CSU.TO": PX_CSU})
    assert any("no es ejecutable en acciones enteras" in a for a in out["recortes_y_bloqueos"])
    assert abs(out["pesos_autorizados"]["CSU.TO"] - round(W_5, 4)) < 1e-9


# ---------------------------------------------------------------- 5. la cartera del PM dice el tamaño de una acción

def test_cartera_del_pm_muestra_el_peso_de_una_accion():
    from backend.agentes.base import Agente, FakeUsage, ScriptedLLM, resp_tool
    from backend.agentes.pm import PM
    scripted = ScriptedLLM([resp_tool("emitir_decision", {"acciones": [], "respuestas_flags": [],
                                                          "solicitudes_deep": [], "operar_ahora": False,
                                                          "razon_timing": "x"}, FakeUsage(10, 10))])
    PM(Agente("pm", "v1", "claude-opus-5-5", cliente=scripted), _ips()).decidir(
        dossiers=[], cartera_actual={"CSU.TO": W_5, "DLO": 0.05}, caja_actual=0.855, contexto={},
        lote_pct={"CSU.TO": PX_CSU / NAV, "DLO": 0.002})
    txt = str(scripted.llamadas[0]["messages"])
    assert "- CSU.TO: 9.5% (1 acción = 1.9% del NAV: solo se pueden ejecutar múltiplos de ese peso)" in txt
    assert "- DLO: 5.0%\\n" in txt                                     # lote chico (0,2%): sin nota
