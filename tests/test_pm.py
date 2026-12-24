"""Tests del agente PM (v2 Fase 4, doc 55). Sin API — ScriptedLLM + IPS inyectado."""
import json

from backend.agentes.base import Agente, FakeUsage, ScriptedLLM, resp_sin_emitir, resp_tool
from backend.agentes.ips import IPS, ContextoTicker
from backend.agentes.pm import PM
from backend.agentes.schemas import (
    AgentMeta,
    Dossier,
    Escenario,
    EscenarioValuacion,
    Falsador,
    VerificationReport,
)

_U = FakeUsage(input_tokens=1000, output_tokens=200)


def _ips(**over):
    cfg = {"max_posiciones": 12, "peso_max_nombre": 0.20, "max_por_sector": 0.30, "max_por_cuello": 0.35,
           "caja_min": 0.0, "caja_max": 1.0, "max_ops_semana": 2, "market_cap_min_usd": 150e6,
           "market_cap_max_usd": 60e9, "adv_min_usd": 3e6, "cap_flag_supervivencia": 0.04}
    cfg.update(over)
    return IPS(cfg)


def _esc(t="t"):
    return Escenario(tesis=t, supuestos=["a"], contraste_con_calculadoras="c")


def _dossier(ticker="OKLO", conv=0.7):
    meta = AgentMeta(agent="analista", prompt_version="v1", model="claude-opus-5-5")
    return Dossier(meta=meta, ticker=ticker, negocio_y_posicion_cuello="SMR",
                   valuacion_que_exige_el_precio="exige 40% CAGR", bull=_esc("bull"), bear=_esc("bear"),
                   falsador=Falsador(afirmacion="pierde offtake", fecha_limite="2027-01-01", que_lo_mataria="x"),
                   conviccion_0_1=conv)


def _verif(ticker="OKLO", veredicto="pass", flags=None):
    return VerificationReport(meta=AgentMeta(agent="verificador", prompt_version="v1", model="claude-sonnet-5-5"),
                              ticker=ticker, veredicto=veredicto, flags_supervivencia=flags or [])


def _accion_payload(ticker="OKLO", peso=0.1, conv=0.7):
    return {"ticker": ticker, "accion": "comprar", "peso_objetivo": peso, "conviccion_0_1": conv,
            "por_que_ese_tamano": "convicción media", "tesis": "SMRs con offtake",
            "falsador": {"afirmacion": "pierde contrato", "fecha_limite": "2027-01-01", "que_lo_mataria": "x"},
            "que_me_haria_vender": "dilución"}


def _decision_payload(acciones):
    return {"acciones": acciones, "respuestas_flags": [], "operar_ahora": True, "razon_timing": "evento"}


def _pm(respuestas, ips=None):
    ag = Agente("pm", "pm_v1", "claude-opus-5-5", cliente=ScriptedLLM(respuestas))
    return PM(ag, ips or _ips())


def _ctx():
    return {"OKLO": ContextoTicker(sector="energia", cuello="smr", market_cap=5e9, adv_usd=10e6)}


def test_pm_solicita_deep():
    # F2 (doc 85): el PM pide un deep de un nombre sin ficha vigente → solicitudes_deep (no compra a ciegas).
    payload = _decision_payload([])
    payload["solicitudes_deep"] = [{"ticker": "RXRX", "motivo": "posible sustituto de una posición deteriorada"}]
    dec = _pm([resp_tool("emitir_decision", payload, _U)]).decidir(
        dossiers=[(_dossier(), _verif())], cartera_actual={}, caja_actual=1.0, contexto=_ctx())
    assert len(dec.solicitudes_deep) == 1 and dec.solicitudes_deep[0].ticker == "RXRX"
    # backward-compat: un payload SIN el campo parsea con default []
    dec2 = _pm([resp_tool("emitir_decision", _decision_payload([]), _U)]).decidir(
        dossiers=[(_dossier(), _verif())], cartera_actual={}, caja_actual=1.0, contexto=_ctx())
    assert dec2.solicitudes_deep == []


def test_pm_usa_dryrun_y_emite():
    cli_resps = [
        resp_tool("validar_ips", {"pesos": {"OKLO": 0.1}, "ops_semana": 1}, _U),
        resp_tool("emitir_decision", _decision_payload([_accion_payload()]), _U),
    ]
    pm = _pm(cli_resps)
    dec = pm.decidir(dossiers=[(_dossier(), _verif())], cartera_actual={}, caja_actual=1.0, contexto=_ctx())
    assert dec.operar_ahora is True and len(dec.acciones) == 1
    assert dec.acciones[0].ticker == "OKLO" and dec.acciones[0].peso_objetivo == 0.1
    # el dry-run corrió: hubo 2 llamadas y la 2a lleva un tool_result en los mensajes
    cli = pm.ag._cliente
    assert len(cli.llamadas) == 2
    bloques = [b for m in cli.llamadas[1]["messages"] if isinstance(m["content"], list) for b in m["content"]]
    assert any(isinstance(b, dict) and b.get("type") == "tool_result" for b in bloques)


def test_pm_clampa_peso_fuera_de_rango():
    resps = [resp_tool("emitir_decision", _decision_payload([_accion_payload(peso=1.5, conv=2.0)]), _U)]
    dec = _pm(resps).decidir(dossiers=[(_dossier(), _verif())], cartera_actual={}, caja_actual=1.0, contexto=_ctx())
    # IA2 6.2b (23-12): el peso fuera de [0,1] en una compra ya NO se reinterpreta como 1,0 (tope) → no se opera.
    # La convicción (no mueve capital) se sigue acotando.
    assert dec.operar_ahora is False and dec.acciones[0].conviccion_0_1 == 1.0


def test_pm_no_emite_devuelve_noaction():
    # no emite ni tras el empujón (2 respuestas sin tool) → NO_ACTION explícito
    resps = [resp_sin_emitir(_U), resp_sin_emitir(_U)]
    dec = _pm(resps).decidir(dossiers=[(_dossier(), _verif())], cartera_actual={}, caja_actual=1.0, contexto=_ctx())
    assert dec.operar_ahora is False and dec.acciones == []


def test_dryrun_handler_detecta_violacion_de_cap():
    pm = _pm([])                      # no se llama al LLM; se testea el handler directo
    handler = pm._handler_validar(_ctx(), 0)
    out = json.loads(handler({"pesos": {"OKLO": 0.25}, "ops_semana": 0}))
    assert out["admisible"] is False
    assert any(v["regla"] == "peso_max_nombre" and v["tipo"] == "local_simple" for v in out["violaciones"])
    assert abs(out["caja_resultante"] - 0.75) < 1e-9


def test_dryrun_handler_cartera_limpia():
    pm = _pm([])
    out = json.loads(pm._handler_validar(_ctx(), 0)({"pesos": {"OKLO": 0.1}}))
    assert out["admisible"] is True and out["violaciones"] == []


def test_flags_supervivencia_van_al_prompt():
    resps = [resp_tool("emitir_decision", _decision_payload([_accion_payload()]), _U)]
    pm = _pm(resps)
    pm.decidir(dossiers=[(_dossier(), _verif(flags=["material_weakness"]))],
               cartera_actual={}, caja_actual=1.0, contexto=_ctx())
    user_msg = _txt(pm.ag._cliente.llamadas[0]["messages"][0]["content"])
    assert "OKLO:material_weakness" in user_msg


def test_r2_feedback_y_alertas_previas_en_el_prompt():
    resps = [resp_tool("emitir_decision", _decision_payload([_accion_payload()]), _U)]
    pm = _pm(resps)
    pm.decidir(dossiers=[(_dossier(), _verif())], cartera_actual={}, caja_actual=1.0, contexto=_ctx(),
               alertas_previas=["OKLO: inadmisible"], feedback="max_por_sector: energia 40% > 30%")
    msg = _txt(pm.ag._cliente.llamadas[0]["messages"][0]["content"])
    assert "OKLO: inadmisible" in msg and "RECHAZÓ TU PROPUESTA" in msg and "max_por_sector" in msg


def test_r2_dryrun_usa_ops_del_ledger_no_del_input():
    # ops_previas=2 + 1 propuesta = 3 > max_ops 2 → viola; ignora el ops_semana=0 del input del PM
    pm = _pm([], ips=_ips(max_ops_semana=2))
    out = json.loads(pm._handler_validar(_ctx(), 2)({"pesos": {"OKLO": 0.1}, "ops_semana": 0}))
    assert any(v["regla"] == "max_ops_semana" for v in out["violaciones"])


def test_b1_dryrun_mantener_no_consume_sesion():
    # B1 (triangulación 2026-12-09): un "mantener" (propuesta == cartera actual) NO consume sesión de ops. Antes
    # el dry-run sumaba +1 SIEMPRE → con 2 sesiones usadas y max_ops=2 le reportaba al PM una violación en un hold
    # ("3 > 2 incluso con la cartera sin cambios"). Un cambio real SÍ consume sesión.
    pm = _pm([], ips=_ips(max_ops_semana=2))
    handler = pm._handler_validar(_ctx(), 2, {"OKLO": 0.1})
    hold = json.loads(handler({"pesos": {"OKLO": 0.1}}))
    assert hold["cartera_cambia"] is False
    assert not any(v["regla"] == "max_ops_semana" for v in hold["violaciones"])   # el hold NO viola
    assert "reducciones" in hold["nota"].lower()                                  # aclara que las ventas pasan
    cambio = json.loads(handler({"pesos": {"OKLO": 0.15}}))                       # +5 pp = cambio real
    assert cambio["cartera_cambia"] is True
    assert any(v["regla"] == "max_ops_semana" for v in cambio["violaciones"])     # el cambio SÍ consume → viola


def test_pm_ve_la_ficha_de_invertibilidad():
    import backend.agentes.schemas as sc
    inv = sc.Invertibilidad(riesgo_remanente="comercial", next_value_inflection="PPA firme", months_to_inflection=12,
                            fundamental_impact_if_successful="x", independent_evidence="y", traccion_0_4=3,
                            milestone_funding_coverage="caja 18m", stress_funding_gap="gap 0",
                            subsequent_capital_need="", dilution_exposure="", price_implied_requirements="2GW/2032",
                            critical_unverified_assumption="", test_de_atraso="EV -30% si arranca 2 años tarde",
                            analyst_classification="satelite")
    d = _dossier(); d.invertibilidad = inv
    resps = [resp_tool("emitir_decision", _decision_payload([_accion_payload()]), _U)]
    pm = _pm(resps)
    pm.decidir(dossiers=[(d, _verif())], cartera_actual={}, caja_actual=1.0, contexto=_ctx())
    msg = _txt(pm.ag._cliente.llamadas[0]["messages"][0]["content"])
    assert "INVERTIBILIDAD [satelite]" in msg and "test de atraso" in msg and "EV -30%" in msg


# --------------------------------------------------------------------------- D1 puente económico en el render

def _dossier_con_escenarios(ticker="RGTI"):
    d = _dossier(ticker=ticker)
    d.escenarios = [
        EscenarioValuacion(nombre="bull", metrica_terminal=900e6, tipo_metrica="revenue", multiplo_salida=8, anios=8, prob=0.25),
        EscenarioValuacion(nombre="base", metrica_terminal=400e6, tipo_metrica="revenue", multiplo_salida=8, anios=8, prob=0.45),
        EscenarioValuacion(nombre="bear", metrica_terminal=40e6, tipo_metrica="revenue", multiplo_salida=5, anios=8, prob=0.30),
    ]
    return d


def test_render_pm_no_imprime_un_segundo_puente():
    # IA2 (consulta forward-looking 23-12): el render del dossier corría un 2º motor (hurdle 15% fijo, caja neta del
    # base en los tres escenarios) que contradecía a la ficha. La valuación por acción es la de la ficha (paquete).
    from backend.agentes.pm import _render_dossiers
    ctx = {"RGTI": ContextoTicker(sector="quantum", cuello="qc", market_cap=3.2e9, adv_usd=10e6)}
    txt = _render_dossiers([(_dossier_con_escenarios(), _verif("RGTI"))], ctx)
    assert "RGTI" in txt and "PUENTE ECONÓMICO" not in txt and "MOIC" not in txt
    assert "se paga de más" not in txt


def test_render_pm_sin_escenarios_no_rompe_ni_inventa():
    from backend.agentes.pm import _render_dossiers
    txt = _render_dossiers([(_dossier("OKLO"), _verif("OKLO"))], _ctx())    # dossier legacy sin escenarios
    assert "OKLO" in txt and "PUENTE ECONÓMICO" not in txt


def test_render_pm_sin_market_cap_no_puentea():
    from backend.agentes.pm import _render_dossiers
    ctx = {"RGTI": ContextoTicker(sector="quantum", cuello="qc", market_cap=None, adv_usd=10e6)}
    txt = _render_dossiers([(_dossier_con_escenarios(), _verif("RGTI"))], ctx)
    assert "PUENTE ECONÓMICO" not in txt                           # sin valor_hoy no se fabrica


def test_render_pm_surfacea_underwriting_falsadores2_checkpoint_y_notas():
    # doc 101 / adaptación del PM (2026-12-17): el método nuevo del Analista emite underwriting (mid-cycle +
    # pérdida permanente), falsadores secundarios (compuesto) y checkpoint 12m. El PM DEBE verlos. Y las
    # observaciones del Verificador (fuente no ideal) llegan como contexto, no bloquean.
    from backend.agentes.pm import _render_dossiers
    from backend.agentes.schemas import Underwriting, Checkpoint12m
    d = _dossier("ICHR")
    d.underwriting = Underwriting(arquetipo_confirmado="ciclica", metrica_obligatoria_nombre="EV/EBITDA mid-cycle",
                                  metrica_obligatoria_bajo=8.1, metrica_obligatoria_alto=17.0,
                                  permanent_loss_mechanism="digestión WFE prolongada", mid_cycle_metrica_usd=96e6,
                                  mid_cycle_tipo="ebitda", status="INCOMPLETE")
    d.falsadores_secundarios = [Falsador(afirmacion="margen bruto < 13% 2T seguidos", fecha_limite="2027-12-31",
                                         que_lo_mataria="compresión estructural")]
    d.checkpoint_12m = Checkpoint12m(tipo_metrica="ebitda", valor=120e6, period_end="2027-09-30")
    v = _verif("ICHR")
    v.notas = ["central C9: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing"]
    txt = _render_dossiers([(d, v)], {"ICHR": ContextoTicker(sector="semis", cuello="wfe", market_cap=1e9, adv_usd=5e6)})
    assert "Underwriting" in txt and "mid-cycle" in txt and "INCOMPLETE" in txt
    assert "Falsadores secundarios" in txt and "margen bruto < 13%" in txt
    assert "Checkpoint 12m" in txt
    # IA1 H10 (24-12): las observaciones ya van en el packet; el dossier trae los catalizadores con fecha
    assert "Observaciones del Verificador" not in txt


def test_prompt_version_se_deriva_del_prompt():
    # r13 §3: la versión del método se deriva del contenido del prompt (hash) → no queda vieja a mano.
    from backend.agentes.pm import PROMPT_VERSION
    assert PROMPT_VERSION.startswith("pm_v2-") and len(PROMPT_VERSION) == 14   # pm_v2- + 8 hex


def test_pm_lee_el_memo_cuando_el_dossier_lo_trae():
    # doc 101 (IA2): el dossier es índice; el memo es la profundidad. El PM lo lee con leer_memo(ticker).
    d = _dossier("OKLO")
    d.memo = "MEMO COMPLETO de OKLO: funding por flujo, escenarios, falsador..."
    scripted = ScriptedLLM([
        resp_tool("leer_memo", {"ticker": "OKLO"}, _U),                               # el PM lee el memo
        resp_tool("emitir_decision", {"acciones": [], "respuestas_flags": [],
                                      "solicitudes_deep": [], "operar_ahora": False, "razon_timing": "x"}, _U),
    ])
    PM(Agente("pm", "v1", "claude-opus-5-5", cliente=scripted), _ips()).decidir(
        dossiers=[(d, _verif("OKLO"))], cartera_actual={}, caja_actual=1.0, contexto={})
    # el tool_result que el PM recibió de vuelta contiene el memo (lo leyó)
    assert any("MEMO COMPLETO de OKLO" in str(ll.get("messages")) for ll in scripted.llamadas)


def test_pm_sin_memo_no_agrega_el_tool():
    d = _dossier("OKLO")   # sin .memo
    scripted = ScriptedLLM([resp_tool("emitir_decision", {"acciones": [], "respuestas_flags": [],
                            "solicitudes_deep": [], "operar_ahora": False, "razon_timing": "x"}, _U)])
    PM(Agente("pm", "v1", "claude-opus-5-5", cliente=scripted), _ips()).decidir(
        dossiers=[(d, _verif("OKLO"))], cartera_actual={}, caja_actual=1.0, contexto={})
    nombres = [t.get("name") for t in scripted.llamadas[0]["tools"]]
    assert "leer_memo" not in nombres                                                 # sin memo → no se ofrece


# --------------------------------------------------------------------------- prompt caching (B4 tanda 3, 2026-12-22)

def _txt(content):
    """El user del PM es una lista de bloques (estable cacheado + variable): texto concatenado para los asserts."""
    if isinstance(content, str):
        return content
    return "".join(b.get("text", "") for b in content)


def test_pm_bloque_estable_cacheado_y_feedback_fuera_del_breakpoint():
    """La re-decisión (feedback del Auditor/gate) comparte BYTE A BYTE el bloque estable con la 1ª decisión → la API
    lo lee del caché; el feedback va en el bloque variable, después del breakpoint. El loop manda caché automático."""
    llamadas = []
    for fb in ("", "AUDITOR: objeción ALTA sobre OKLO"):
        pm = _pm([resp_tool("emitir_decision", _decision_payload([_accion_payload()]), _U)])
        pm.decidir(dossiers=[(_dossier(), _verif())], cartera_actual={}, caja_actual=1.0, contexto=_ctx(),
                   packet_txt="PAQUETE " * 50, feedback=fb)
        llamadas.append(pm.ag._cliente.llamadas[0])
    b1, b2 = llamadas[0]["messages"][0]["content"], llamadas[1]["messages"][0]["content"]
    assert b1[0]["cache_control"] == {"type": "ephemeral"} and "cache_control" not in b1[1]
    assert b1[0]["text"] == b2[0]["text"] and "PAQUETE" in b1[0]["text"]       # prefijo idéntico → cache hit
    assert "AUDITOR" not in b1[0]["text"] + b2[0]["text"] and "AUDITOR" in b2[1]["text"]
    assert "emitir_decision" in b1[1]["text"]                                   # la instrucción final sigue
    assert all(ll["cache_control"] == {"type": "ephemeral"} for ll in llamadas)  # automático para la cola del loop
    # breakpoints explícitos + automático ≤ 4 (system + último tool + bloque estable + automático)
    n = (sum(1 for b in llamadas[0]["system"] if "cache_control" in b)
         + sum(1 for t in llamadas[0]["tools"] if "cache_control" in t)
         + sum(1 for b in b1 if "cache_control" in b) + 1)
    assert n <= 4


def test_redecision_por_auditor_no_dice_que_el_gate_rechazo_y_trae_la_propuesta_previa():
    """Auditoría tanda 4 (IA2, verificado en código): con objeciones del Auditor el PM recibía el título "EL GATE DEL
    IPS RECHAZÓ TU PROPUESTA ANTERIOR" (falso: el Auditor no veta) y no veía qué había propuesto."""
    from types import SimpleNamespace as NS

    from backend.agentes.runner_semanal import TITULO_AUDITOR, _fmt_objeciones
    previa = NS(operar_ahora=True, razon_timing="compro INTR 4% e ICHR 2%",
                acciones=[NS(ticker="INTR", accion="comprar", peso_objetivo=0.04, conviccion_0_1=0.42)])
    fb = _fmt_objeciones([NS(severidad="media", tipo="coherencia", detalle="FX BRL vs hurdle USD", ticker="INTR")],
                         previa=previa)
    assert "TU PROPUESTA ANTERIOR" in fb and "INTR: comprar → 4.0%" in fb and "(INTR)" in fb
    pm = _pm([resp_tool("emitir_decision", _decision_payload([_accion_payload()]), _U)])
    pm.decidir(dossiers=[(_dossier(), _verif())], cartera_actual={}, caja_actual=1.0, contexto=_ctx(),
               packet_txt="P", feedback=fb, feedback_titulo=TITULO_AUDITOR)
    txt = _txt(pm.ag._cliente.llamadas[0]["messages"][0]["content"])
    assert "GATE DEL IPS RECHAZÓ" not in txt and "EL AUDITOR CUESTIONÓ TU PROPUESTA" in txt
    pm2 = _pm([resp_tool("emitir_decision", _decision_payload([_accion_payload()]), _U)])
    pm2.decidir(dossiers=[(_dossier(), _verif())], cartera_actual={}, caja_actual=1.0, contexto=_ctx(),
                packet_txt="P", feedback="- max_por_sector: energia 40% > 30%")       # el gate SÍ conserva su título
    assert "GATE DEL IPS RECHAZÓ" in _txt(pm2.ag._cliente.llamadas[0]["messages"][0]["content"])


def test_peso_invalido_en_una_compra_deja_la_decision_incompleta():
    # IA2 6.2b: peso 3 (quiso 3%) → antes 1,0 = tope del IPS; peso ausente → 0 = liquidar. Ahora: no se opera.
    a = _accion_payload("OKLO", peso=3)
    dec = _pm([resp_tool("emitir_decision", _decision_payload([a]), _U)]).decidir(
        dossiers=[(_dossier(), _verif())], cartera_actual={}, caja_actual=1.0, contexto=_ctx())
    assert dec.operar_ahora is False and "peso inválido" in dec.razon_timing
    sin = _accion_payload("OKLO"); sin.pop("peso_objetivo"); sin["accion"] = "mantener"
    dec2 = _pm([resp_tool("emitir_decision", _decision_payload([sin]), _U)]).decidir(
        dossiers=[(_dossier(), _verif())], cartera_actual={"OKLO": 0.05}, caja_actual=0.95, contexto=_ctx())
    assert dec2.operar_ahora is True       # mantener sin peso no es inválido (el gate conserva la posición)


def test_render_dossier_trae_catalizadores_con_fecha():
    from backend.agentes.pm import _render_dossiers
    from backend.agentes.schemas import Catalizador
    d = _dossier("IREN")
    d.catalizadores = [Catalizador(descripcion="vence el cupo GPU Financing 2.0", fecha_esperada="2026-12-31",
                                   tipo="financiamiento")]
    txt = _render_dossiers([(d, _verif("IREN"))])
    assert "Catalizadores: 2026-12-31 vence el cupo GPU Financing 2.0" in txt


def test_validar_ips_devuelve_lo_que_autorizaria_el_gate():
    # IA1 H11 (24-12): validar_ips corre el gate real en seco → el PM ve recortes que el IPS solo no ve
    pm = _pm([])
    h = pm._handler_validar(_ctx(), 0, {}, gate_fn=lambda pesos: {"pesos_autorizados": {"OKLO": 0.10},
                                                                    "recortes_y_bloqueos": ["OKLO: cap DURO por clase"]})
    out = json.loads(h({"pesos": {"OKLO": 0.15}}))
    assert out["gate"]["pesos_autorizados"] == {"OKLO": 0.10} and "clase" in out["gate"]["recortes_y_bloqueos"][0]
    sin = json.loads(pm._handler_validar(_ctx(), 0, {})({"pesos": {"OKLO": 0.15}}))
    assert "gate" not in sin
