"""Tests del agente Auditor (v2 Fase 4 + D5 doc 74). Sin API — ScriptedLLM agéntico (web + emisor tool)."""
from backend.agentes.auditor import Auditor
from backend.agentes.base import Agente, FakeUsage, ScriptedLLM, resp_sin_emitir, resp_tool
from backend.agentes.ips import Violacion
from backend.agentes.schemas import AgentMeta, Falsador, PMAccion, PMDecision

from types import SimpleNamespace

# el Auditor real busca en la web (tanda 3: una auditoría de compras SIN búsquedas no se da por completa)
_U = FakeUsage(input_tokens=800, output_tokens=150, server_tool_use=SimpleNamespace(web_search_requests=2))
_U_SIN_WEB = FakeUsage(input_tokens=800, output_tokens=150)


def _decision(acciones=None, operar=True):
    return PMDecision(meta=AgentMeta(agent="pm", prompt_version="pm_v1", model="claude-opus-5-5"),
                      acciones=acciones or [], operar_ahora=operar, razon_timing="evento")


def _accion(ticker="OKLO", peso=0.1, conv=0.7):
    return PMAccion(ticker=ticker, accion="comprar", peso_objetivo=peso, conviccion_0_1=conv,
                    por_que_ese_tamano="x", tesis="SMRs con offtake",
                    falsador=Falsador(afirmacion="a", fecha_limite="2027-01-01", que_lo_mataria="b"),
                    que_me_haria_vender="dilución")


def _auditor(payload):
    cli = ScriptedLLM([resp_tool("emitir_auditoria", payload, _U)])
    return Auditor(Agente("auditor", "auditor_v1", "claude-sonnet-5-5", cliente=cli))


def test_auditor_emite_objecion_y_devuelve():
    aud = _auditor({"objeciones": [{"tipo": "concentracion", "detalle": "3 nombres = 1 apuesta nuclear",
                                    "severidad": "alta"}], "devuelve_al_pm": True})
    rep = aud.auditar(_decision([_accion()]), cartera_actual={}, caja_actual=1.0)
    assert rep.devuelve_al_pm is True and len(rep.objeciones) == 1
    assert rep.objeciones[0].tipo == "concentracion" and rep.objeciones[0].severidad == "alta"


def test_p1_4_auditor_recibe_controles_deterministas_y_reviews():
    # P1.4 (doc 91): el auditor dejaba de ser ciego — recibe los CONTROLES DETERMINISTAS (capa 1, lo que el gate
    # ya detectó) y los REVIEW (que el PM no debe tratar como PASS). Así puede objetar que el PM los pasó por alto.
    cli = ScriptedLLM([resp_tool("emitir_auditoria", {"objeciones": [], "devuelve_al_pm": False}, _U)])
    aud = Auditor(Agente("auditor", "auditor_v1", "claude-sonnet-5-5", cliente=cli))
    aud.auditar(_decision([_accion("VST")]), cartera_actual={}, caja_actual=1.0,
                verif_por_ticker={"VST": "review"},
                controles_deterministas=["VST: Verificador REVIEW — entrada/aumento MARCADO"])
    prompt = cli.llamadas[0]["messages"][0]["content"]
    assert "CONTROLES DETERMINISTAS" in prompt and "MARCADO" in prompt
    assert "REVIEW" in prompt and "VST" in prompt


def test_auditor_sin_objeciones_no_devuelve():
    aud = _auditor({"objeciones": [], "devuelve_al_pm": False})
    rep = aud.auditar(_decision([_accion()]), cartera_actual={"MP": 0.1}, caja_actual=0.9)
    assert rep.devuelve_al_pm is False and rep.objeciones == []


def test_auditor_recibe_fail_y_ips_en_el_prompt():
    aud = _auditor({"objeciones": [], "devuelve_al_pm": False})
    aud.auditar(_decision([_accion("OKLO")]), cartera_actual={}, caja_actual=1.0,
                verif_por_ticker={"OKLO": "fail", "MP": "pass"},
                ips_violaciones=[Violacion("peso_max_nombre", "OKLO: 25% > 20%", -0.05, "local_simple")])
    user_msg = aud.ag._cliente.llamadas[0]["messages"][0]["content"]
    assert "OKLO" in user_msg.split("VERIFICACIÓN FALLIDA")[1].split("VIOLACIONES")[0]  # OKLO listado como FAIL
    assert "peso_max_nombre" in user_msg


def test_auditor_meta_se_computa_no_la_da_el_llm():
    aud = _auditor({"objeciones": [], "devuelve_al_pm": False})
    rep = aud.auditar(_decision(), cartera_actual={}, caja_actual=1.0)
    assert rep.meta.agent == "auditor" and rep.meta.prompt_version == "auditor_v1"


def test_auditor_recibe_analisis_de_cartera():
    aud = _auditor({"objeciones": [], "devuelve_al_pm": False})
    aud.auditar(_decision([_accion()]), cartera_actual={"OKLO": 0.1}, caja_actual=0.9,
                cartera_analisis="CONCENTRACIÓN POR FACTOR: cuello:SMR 40% (OKLO, SMR, NNE)")
    msg = aud.ag._cliente.llamadas[0]["messages"][0]["content"]
    assert "cuello:SMR 40%" in msg and "ANÁLISIS DE CARTERA" in msg


# --------------------------------------------------------------------------- D5: web + checklist + materialidad

def test_auditor_capa_a_tres_objeciones():
    objs = [{"tipo": "omision_material", "detalle": f"hallazgo {i} (url, consecuencia)", "severidad": "media"}
            for i in range(6)]
    aud = _auditor({"objeciones": objs, "devuelve_al_pm": True})
    rep = aud.auditar(_decision([_accion()]), cartera_actual={}, caja_actual=1.0)
    assert len(rep.objeciones) == 3                      # materialidad: cap duro


def test_auditor_acepta_tipos_de_hallazgo_web():
    aud = _auditor({"objeciones": [
        {"tipo": "evento_proximo", "detalle": "vencimiento chino 10/11 a 8 días (url)", "severidad": "alta"},
        {"tipo": "clausula_filing", "detalle": "clawback 30% sobre $110/kg en el 10-K (url)", "severidad": "alta"}],
        "devuelve_al_pm": True})
    rep = aud.auditar(_decision([_accion()]), cartera_actual={}, caja_actual=1.0)
    assert {o.tipo for o in rep.objeciones} == {"evento_proximo", "clausula_filing"}


def test_auditor_user_trae_el_checklist_web():
    aud = _auditor({"objeciones": [], "devuelve_al_pm": False})
    aud.auditar(_decision([_accion()]), cartera_actual={}, caja_actual=1.0)
    user_msg = aud.ag._cliente.llamadas[0]["messages"][0]["content"]
    # auditoría capa de decisión (IA1 H9, 23-12): la búsqueda va en las dos direcciones (también lo que encarece esperar)
    assert "dos direcciones" in user_msg and "checklist" in user_msg.lower() and "no comprado" in user_msg


def test_auditor_truncado_no_aprueba_en_silencio():
    # IA2 (doc 101): si la respuesta trunca (thinking + salida > max_tokens) y no emite el tool, agentico
    # devuelve None. El Auditor NO debe leerlo como "sin objeciones" (vía libre) → objeción ALTA fail-safe.
    cli = ScriptedLLM([resp_sin_emitir(_U), resp_sin_emitir(_U)])   # no emite ni tras el empujón
    aud = Auditor(Agente("auditor", "auditor_v1", "claude-sonnet-5-5", cliente=cli))
    rep = aud.auditar(_decision([_accion()]), cartera_actual={}, caja_actual=1.0)
    assert rep.devuelve_al_pm is True
    assert len(rep.objeciones) == 1 and rep.objeciones[0].severidad == "alta"
    assert "truncación" in rep.objeciones[0].detalle
    assert rep.objeciones[0].proceso is True          # R9 (23-12): es falla de PROCESO → sí demora


def test_auditoria_de_compras_sin_busqueda_web_no_se_da_por_completa():
    """Tanda 3 (IA1, B3): 0 búsquedas ejecutadas en una auditoría con compras → ALTA sin ticker (el orquestador
    demora las compras 1 ciclo). Sin compras (solo ventas/caja) no aplica."""
    cli = ScriptedLLM([resp_tool("emitir_auditoria", {"objeciones": [], "devuelve_al_pm": False}, _U_SIN_WEB)])
    rep = Auditor(Agente("auditor", "auditor_v1", "claude-sonnet-5-5", cliente=cli)).auditar(
        _decision([_accion()]), cartera_actual={}, caja_actual=1.0)
    assert [(o.severidad, o.ticker, o.proceso) for o in rep.objeciones] == [("alta", None, True)]
    assert "SIN búsqueda web" in rep.objeciones[0].detalle
    venta = _accion("OKLO", 0.0).model_copy(update={"accion": "vender"})
    cli2 = ScriptedLLM([resp_tool("emitir_auditoria", {"objeciones": [], "devuelve_al_pm": False}, _U_SIN_WEB)])
    rep2 = Auditor(Agente("auditor", "auditor_v1", "claude-sonnet-5-5", cliente=cli2)).auditar(
        _decision([venta]), cartera_actual={"OKLO": 0.05}, caja_actual=0.95)
    assert rep2.objeciones == []


def test_auditor_emite_ticker_de_la_objecion():
    aud = _auditor({"objeciones": [{"tipo": "coherencia", "detalle": "x", "severidad": "alta", "ticker": "ICHR"}],
                    "devuelve_al_pm": True})
    rep = aud.auditar(_decision([_accion("ICHR")]), cartera_actual={}, caja_actual=1.0)
    assert rep.objeciones[0].ticker == "ICHR"


def test_auditor_ve_las_vigentes_no_compradas_y_puede_objetar_la_espera():
    # IA1+IA2 (consulta forward-looking 23-12): el Auditor no veía qué quedó AFUERA → no podía auditar la espera.
    from backend.agentes.auditor import _render_alternativas
    traza = {"IREN": {"estado_ficha": "VIGENTE", "ret_esp": 0.195, "zona": "MANTENER", "clase": "especulativa"},
             "SMCI": {"estado_ficha": "VIGENTE", "ret_esp": 0.194, "zona": "COMPRA", "clase": "satelite"},
             "OKLO": {"estado_ficha": "VIGENTE", "ret_esp": 0.30, "zona": "COMPRA", "clase": "satelite"},   # comprada
             "NBIS": {"estado_ficha": "EN_REVISION", "ret_esp": 0.40},                                     # no vigente
             "CAJA": {"caja": "rinde 4,3%"}}
    txt = _render_alternativas(_decision([_accion("OKLO", 0.03)]), {}, traza)
    assert txt.index("IREN") < txt.index("SMCI") and "19.5%" in txt
    assert "OKLO" not in txt and "NBIS" not in txt and "rinde 4,3%" in txt
    llm = ScriptedLLM([resp_tool("emitir_auditoria", {"objeciones": [], "devuelve_al_pm": False}, _U)])
    Auditor(Agente("auditor", "auditor_v1", "claude-sonnet-5-5", cliente=llm)).auditar(
        _decision([_accion("OKLO", 0.03)]), cartera_actual={}, caja_actual=0.97, traza_por_ticker=traza)
    user = llm.llamadas[0]["messages"][0]["content"]
    assert "QUE EL PM NO COMPRÓ" in user and "IREN" in user and "ESPERA" in user


def test_auditor_ve_falsador_tamano_red_flags_y_catalizadores_de_cada_orden():
    # IA1 H7 = IA2 5.1 (24-12): objetaba como "omitido" lo que el falsador ya decía (DOJ/SMCI) porque no lo veía.
    traza = {"OKLO": {"estado_ficha": "VIGENTE", "ret_esp": 0.18, "bear": -0.55, "verif": "review",
                      "red_flags": ["dilucion[alta]"], "catalizadores": ["2027-02-04 voto de accionistas"]}}
    llm = ScriptedLLM([resp_tool("emitir_auditoria", {"objeciones": [], "devuelve_al_pm": False}, _U)])
    Auditor(Agente("auditor", "auditor_v1", "claude-sonnet-5-5", cliente=llm)).auditar(
        _decision([_accion("OKLO", 0.03)]), cartera_actual={}, caja_actual=0.97, traza_por_ticker=traza)
    user = llm.llamadas[0]["messages"][0]["content"]
    for frag in ("por qué ese tamaño:", "falsador:", "qué me haría vender:", "bear -55.0%", "dilucion[alta]",
                 "2027-02-04 voto de accionistas", "verif REVIEW"):
        assert frag in user, frag
    assert "NOMBRES EN REVIEW" not in user and "ANTES de concluir" not in user
