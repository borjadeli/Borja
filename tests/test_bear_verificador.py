"""Tests de Bear (ScriptedLLM) y Verificador (determinista, sin API) — v2 Fase 3."""
from datetime import date

from backend.agentes import schemas as sc
from backend.agentes.base import Agente, FakeUsage, ScriptedLLM, resp_tool
from backend.agentes.bear import Bear
from backend.agentes.verificador import flags_supervivencia, verificar

_META = sc.AgentMeta(agent="analista", prompt_version="v1", model="claude-opus-5-5")
_ESC = sc.Escenario(tesis="t", supuestos=["a"], contraste_con_calculadoras="vs T*")
_VARA = sc.VaraExterna(tipo="competitivo", metrica="fidelidad 2Q", umbral="≥99.8%",
                       comparador="mejor superconductor comparable", fuente_medicion="calibración pública Braket",
                       accion_si_dispara="baja un escalón de clasificación")
_FALS = sc.Falsador(afirmacion="no firma", fecha_limite="2027-06-30", que_lo_mataria="sin contrato",
                    vara_externa=_VARA)


def _claim(cid, url, *, tipo="hecho", verif="confirmed_by_filing", mat="central"):
    return sc.Claim(claim_id=cid, contenido="x", tipo=tipo, source_url=url, cited_text="c",
                    source_date="2026-01-01", known_at="2026-01-01", materiality=mat, verification=verif)


def _dossier(claims, soporte, red_flags=None):
    return sc.Dossier(meta=_META, ticker="OKLO", negocio_y_posicion_cuello="SMR",
                      claims=claims, tesis_claims_soporte=soporte,
                      valuacion_que_exige_el_precio="T*", bull=_ESC, bear=_ESC,
                      red_flags=red_flags or [], falsador=_FALS, conviccion_0_1=0.5)


FUENTES = ["https://sec.gov/a", "https://nrc.gov/b"]


# ---- Verificador ----

def test_pass_cuando_todo_trazable():
    d = _dossier([_claim("c1", "https://sec.gov/a"), _claim("c2", "https://nrc.gov/b", mat="soporte")],
                 soporte=["c1"])
    r = verificar(d, FUENTES)
    assert r.veredicto == "pass"
    assert r.meta.cost_usd == 0.0        # determinista: no gasta LLM


_QUOTE = "the company reported revenue of $676 million in the third quarter"


def _claim_quote(cid, url, texto, *, mat="central"):
    return sc.Claim(claim_id=cid, contenido="x", tipo="hecho", source_url=url, cited_text=texto,
                    source_date="2026-01-01", known_at="2026-01-01", materiality=mat,
                    verification="confirmed_by_filing")


def test_cita_literal_pasa_si_coincide_con_nativa():
    # P1.2: el cited_text del claim central ES un fragmento que trajo web_search → no degrada.
    d = _dossier([_claim_quote("c1", "https://sec.gov/a", _QUOTE)], soporte=["c1"])
    nativas = [{"url": "https://sec.gov/a", "cited_text": f"...{_QUOTE}, up from the prior year..."}]
    r = verificar(d, FUENTES, citas_nativas=nativas)
    assert r.veredicto == "pass"


def test_cita_no_literal_central_baja_a_review():
    # P1.2: el cited_text no coincide con NINGUNA cita nativa (posible cita inventada/parafraseada) → REVIEW.
    d = _dossier([_claim_quote("c1", "https://sec.gov/a", _QUOTE)], soporte=["c1"])
    nativas = [{"url": "https://sec.gov/a", "cited_text": "an entirely unrelated sentence about the weather today"}]
    r = verificar(d, FUENTES, citas_nativas=nativas)
    assert r.veredicto == "review"
    assert any("cita nativa" in m for m in r.motivos)


def test_cita_corta_no_se_chequea():
    # fail-open: un cited_text demasiado corto (< umbral) no es verificable → no degrada aunque no haya nativa.
    d = _dossier([_claim_quote("c1", "https://sec.gov/a", "$676M")], soporte=["c1"])
    r = verificar(d, FUENTES, citas_nativas=[{"cited_text": "algo distinto"}])
    assert r.veredicto == "pass"


def test_cita_literal_tolera_reformateo_numerico():
    # re-audit doc 101 (BUG-3): el Turno 2 (Sonnet) reescribe "$676 million" como "$676M"; la cita nativa trae
    # "million". Antes el match literal fallaba → REVIEW espurio de un claim central válido. Ahora _norm_cita unifica
    # el formato numérico y el claim pasa.
    reformateado = "the company reported revenue of $676M in the third quarter"
    d = _dossier([_claim_quote("c1", "https://sec.gov/a", reformateado)], soporte=["c1"])
    nativas = [{"url": "https://sec.gov/a", "cited_text": f"...{_QUOTE}, up from the prior year..."}]
    r = verificar(d, FUENTES, citas_nativas=nativas)
    assert r.veredicto == "pass"


def test_cita_literal_exige_misma_url():
    # re-audit doc 101 (IA1 5.3): el chequeo compara el PAR url+fragmento. Una cita nativa de OTRA URL con el mismo
    # fragmento ya NO valida el claim (antes bastaba el fragmento suelto → una cita inventada se auto-validaba).
    from backend.agentes.verificador import cita_es_literal
    frag = "the company reported revenue of $676 million in the third quarter"
    assert cita_es_literal(frag, "https://sec.gov/a",
                           [{"url": "https://sec.gov/a", "cited_text": f"...{frag}, up..."}]) is True
    assert cita_es_literal(frag, "https://sec.gov/a",
                           [{"url": "https://otra.com/x", "cited_text": f"...{frag}, up..."}]) is None


def test_cita_nativa_corta_no_ancla_literal():
    # re-audit doc 101 (BUG-3, laxitud): una cita nativa corta (nombre propio, < umbral) NO debe anclar como literal
    # un cited_text fabricado y largo que la contenga. Antes `n in q` la daba por válida.
    fabricado = "mks instruments will grow revenue 400 percent next year, guaranteed by management"
    d = _dossier([_claim_quote("c1", "https://sec.gov/a", fabricado)], soporte=["c1"])
    r = verificar(d, FUENTES, citas_nativas=[{"url": "https://sec.gov/a", "cited_text": "MKS Instruments"}])
    assert r.veredicto == "review"
    assert any("cita nativa" in m for m in r.motivos)


def _fals(tipo="BLANDO", metrica=None, operador=None, umbral=None):
    return sc.Falsador(afirmacion="no firma", fecha_limite="2027-06-30", que_lo_mataria="sin contrato",
                       vara_externa=_VARA, tipo=tipo, metrica=metrica, operador=operador, umbral=umbral)


def _dossier_fals(falsador):
    return sc.Dossier(meta=_META, ticker="OKLO", negocio_y_posicion_cuello="SMR",
                      claims=[_claim("c1", "https://sec.gov/a")], tesis_claims_soporte=["c1"],
                      valuacion_que_exige_el_precio="T*", bull=_ESC, bear=_ESC, falsador=falsador, conviccion_0_1=0.5)


def test_falsador_duro_sin_triple_baja_a_review():
    # doc 101 §3.3 / "2-falsador": un falsador CUALITATIVO (going_concern, sin operador/umbral) marcado DURO por el
    # extractor NO es una regla de salida por máquina → REVIEW + se degrada (no auto-ejecuta).
    r = verificar(_dossier_fals(_fals(tipo="DURO", metrica="going_concern")), FUENTES)
    assert r.veredicto == "review"
    assert any("DURO sin triple" in m for m in r.motivos)


def test_falsador_duro_sin_triple_muta_tipo_a_blando():
    # re-audit doc 101 (BUG-2): la degradación debe ser REAL — antes solo se escribía el motivo y el falsador seguía
    # DURO en el dossier → viajaba a la ficha y despertaba al PM como regla de salida tier-B. Ahora muta a BLANDO.
    d = _dossier_fals(_fals(tipo="DURO", metrica="going_concern"))
    verificar(d, FUENTES)
    assert d.falsador.tipo == "BLANDO"


def test_falsador_duro_con_triple_completo_no_se_degrada():
    # contraparte: un DURO reducible a métrica+operador+umbral único es una regla de salida legítima → no lo degrada.
    d = _dossier_fals(_fals(tipo="DURO", metrica="revenue_2027", operador="<", umbral=50e6))
    r = verificar(d, FUENTES)
    assert r.veredicto == "pass"
    assert d.falsador.tipo == "DURO"   # NO se muta un DURO legítimo


def test_falsador_blando_compuesto_no_se_toca():
    # un falsador compuesto marcado BLANDO (como pide el prompt) es correcto → no dispara el chequeo de DURO.
    r = verificar(_dossier_fals(_fals(tipo="BLANDO", metrica="going_concern AND revenue<50M")), FUENTES)
    assert r.veredicto == "pass"


def test_fail_si_claim_central_sin_procedencia():
    d = _dossier([_claim("c1", "https://inventada.com/x")], soporte=["c1"])   # url no está en fuentes
    r = verificar(d, FUENTES)
    assert r.veredicto == "fail"
    assert any("c1" in m for m in r.motivos)


def test_gap_no_central_aislado_es_pass_con_nota():
    # doc 64 B1: un gap no-central aislado NO baja a REVIEW — queda como NOTA (antes daba review).
    d = _dossier([_claim("c1", "https://sec.gov/a"),
                  _claim("c2", "https://inventada.com/x", mat="secundaria")], soporte=["c1"])
    r = verificar(d, FUENTES)
    assert r.veredicto == "pass" and any("c2" in n for n in r.notas)


def test_tasa_alta_de_gaps_no_centrales_baja_a_review():
    # muchos no-centrales sin procedencia (>3 y >1/3) → el Analista citó de memoria → REVIEW
    claims = [_claim("c1", "https://sec.gov/a")]   # central ok
    claims += [_claim(f"n{i}", "https://inventada.com/x", mat="secundaria") for i in range(5)]  # 5 gaps
    r = verificar(_dossier(claims, soporte=["c1"]), FUENTES)
    assert r.veredicto == "review" and any("tasa alta" in m for m in r.motivos)


def test_central_de_fuente_no_primaria_pasa_con_observacion():
    # Directiva operador (2026-12-17): un central citado de una fuente NO IDEAL pero TRAZABLE (press release /
    # globenewswire) ya NO bloquea — la cifra es real, solo que no es el cuerpo del filing. Pasa con OBSERVACIÓN
    # (nota, no motivo de REVIEW): el PM la analiza con ese contexto y decide. Las guardas de cita INVENTADA y de
    # CONTRADICCIÓN con XBRL siguen duras.
    url = "https://www.globenewswire.com/news/x"
    d = _dossier([_claim("c1", url, tipo="hecho", verif="confirmed_by_filing")], soporte=["c1"])
    r = verificar(d, [url])
    assert r.veredicto == "pass"
    assert any("no primaria" in n.lower() for n in r.notas)
    assert not any("no primaria" in m.lower() for m in r.motivos)


def test_central_numerico_no_primario_sin_xbrl_marca_no_verificable():
    # Refinamiento IA2 (2026-12-17): un HECHO CENTRAL NUMÉRICO (ingresos/caja/…) de fuente NO primaria y SIN
    # contraste XBRL no es verificable → marca central_numerico_sin_verificar (la ficha no sale VIGENTE). Caso SHMD.
    url = "https://www.globenewswire.com/news/x"
    c = sc.Claim(claim_id="c1", contenido="Ingresos FY2025 €110M", tipo="hecho", source_url=url,
                 cited_text="revenue 110 million euros", source_date="2026-01-01", known_at="2026-01-01",
                 materiality="central", verification="confirmed_by_filing",
                 ref_metrica="revenue", valor_num=110.0, escala="M", periodo="FY")
    r = verificar(_dossier([c], soporte=["c1"]), [url])        # sin pack → sin contraste XBRL
    assert r.central_numerico_sin_verificar is True


def test_central_numerico_no_primario_pero_matchea_xbrl_ok():
    # Si el MISMO central no-primario SÍ cuadra con nuestro XBRL (±2%) → verificado por XBRL → NO marca el flag
    # (la URL es irrelevante cuando el número cuadra con nuestro filing). No sobre-bloquea.
    url = "https://www.globenewswire.com/news/x"
    c = sc.Claim(claim_id="c1", contenido="Caja $369,2M", tipo="hecho", source_url=url,
                 cited_text="cash 369.2", source_date="2026-11-05", known_at="2026-11-05",
                 materiality="central", verification="confirmed_by_filing",
                 ref_metrica="cash", valor_num=369.2, escala="M", periodo="instant")
    class _DP:
        def __init__(self, v):
            self.value = v; self.known_at = "2026-11-05"; self.note = ""; self.source = None
            self.period_type = "instant"; self.scale = 1.0; self.unit = "USD"
    r = verificar(_dossier([c], soporte=["c1"]), [url], pack={"cash": _DP(369_200_000.0)})
    assert r.central_numerico_sin_verificar is False


def test_metrica_equity_con_escenarios_ev_marca_nota():
    # #9 (auditoría IA1+IA2): underwriting con métrica de EQUITY (FCFE por acción) pero escenarios por EV/EBITDA
    # (caso LMND: aseguradora valuada por EV/EBITDA) → nota de base inconsistente (no gatea).
    url = "https://www.sec.gov/Archives/edgar/data/1/000/x-10q.htm"
    d = _dossier([_claim("c1", url, tipo="hecho")], soporte=["c1"])
    d.underwriting = sc.Underwriting(metrica_obligatoria_nombre="stabilized_fcfe_per_share", status="INCOMPLETE")
    d.escenarios = [sc.EscenarioValuacion(nombre="base", metrica_terminal=1e9, tipo_metrica="ebitda",
                                          multiplo_salida=12.0, anios=3, prob=1.0)]
    r = verificar(d, [url])
    assert any("métrica obligatoria de EQUITY" in n for n in r.notas)


def test_flags_supervivencia_detectadas():
    rf = sc.RedFlag(tipo="material weakness en controles internos", severidad="alta",
                    cita=sc.Evidence(claim="10-K", source_url="https://sec.gov/a",
                                     source_date="2026-01-01", verification="confirmed_by_filing"))
    d = _dossier([_claim("c1", "https://sec.gov/a")], soporte=["c1"], red_flags=[rf])
    r = verificar(d, FUENTES)
    assert "material_weakness" in r.flags_supervivencia


def test_consistencia_llm_degrada_pero_no_mejora():
    d = _dossier([_claim("c1", "https://sec.gov/a")], soporte=["c1"])
    def degrada(_d):
        return "fail", ["narrativa contradice los números"], None
    r = verificar(d, FUENTES, consistencia_fn=degrada)
    assert r.veredicto == "fail" and "narrativa contradice los números" in r.motivos


# ---- Bear ----

def test_bear_emite_objeciones():
    payload = {"objeciones": [{"afirmacion_atacada": "demanda asegurada",
                               "contraevidencia": "pipeline no vinculante",
                               "citas": [{"claim": "LOIs no firmes", "source_url": "https://x.com/y",
                                          "source_date": "2026-01-01", "verification": "media_report"}],
                               "severidad": "alta"}]}
    scripted = ScriptedLLM([resp_tool("emitir_ataque", payload,
                                      FakeUsage(input_tokens=8000, output_tokens=300))])
    d = _dossier([_claim("c1", "https://sec.gov/a")], soporte=["c1"])
    bear = Bear(Agente("bear", "bear_v1", "claude-sonnet-5-5", cliente=scripted))
    atk = bear.atacar(d)
    assert len(atk.objeciones) == 1 and atk.objeciones[0].severidad == "alta"
    assert atk.replica_analista is None and atk.meta.cost_usd > 0


def test_fail_si_central_vacio():
    # tesis_claims_soporte vacío → no hay respaldo verificable → FAIL (antes daba PASS; auditoría P1)
    d = _dossier([_claim("c1", "https://sec.gov/a")], soporte=[])
    r = verificar(d, FUENTES)
    assert r.veredicto == "fail" and any("vacío" in m or "sin claims centrales" in m for m in r.motivos)


def test_fail_si_central_colgante():
    # un id central que no existe como claim → FAIL (antes daba PASS)
    d = _dossier([_claim("c1", "https://sec.gov/a")], soporte=["c1", "NO_EXISTE"])
    r = verificar(d, FUENTES)
    assert r.veredicto == "fail" and any("NO_EXISTE" in m for m in r.motivos)


def _dp_ref(metric, value, period="instant"):
    from backend.agentes.provenance import DataKind, DataPoint, Source
    return DataPoint(entity="OKLO", metric=metric, value=value, unit="USD", kind=DataKind.ORIGINAL,
                     source=Source(name="SEC XBRL"), period_type=period)


def test_numerico_matchea_xbrl_pasa_aunque_url_no_primaria():
    # caja ~1.4B citando alpha-sense (no primaria) PERO coincide con el XBRL del pack → PASS (la primaria la
    # tenemos nosotros). Es el unlock de OKLO.
    c = sc.Claim(claim_id="c1", contenido="caja ~1.4B", tipo="hecho", source_url="https://www.alpha-sense.com/x",
                 cited_text="x", source_date="2026-03-17", known_at="2026-03-17", materiality="central",
                 verification="media_report", ref_metrica="cash", valor_num=1.4, escala="B", periodo="instant")
    r = verificar(_dossier([c], soporte=["c1"]), ["https://www.alpha-sense.com/x"],
                  pack={"cash": _dp_ref("cash", 1_430_000_000)})
    assert r.veredicto == "pass"


def test_b6p2_delta_sin_web_capa_pass_a_review():
    # B6 parte 2 (triangulación 2026-12-09): un delta que no hizo NINGUNA búsqueda web no pudo re-verificar
    # frescura → no puede salir PASS (arrastraría el deep anterior sin confirmar lo nuevo). Degrada a REVIEW.
    d = _dossier([_claim("c1", "https://sec.gov/a")], soporte=["c1"])
    assert verificar(d, FUENTES).veredicto == "pass"                       # full/con web: PASS normal
    r = verificar(d, FUENTES, delta_sin_web=True)
    assert r.veredicto == "review" and any("sin búsqueda web" in m for m in r.motivos)


def _inv(traccion):
    return sc.Invertibilidad(
        riesgo_remanente="comercial", next_value_inflection="x", fundamental_impact_if_successful="x",
        independent_evidence="x", traccion_0_4=traccion, milestone_funding_coverage="x",
        stress_funding_gap="x", subsequent_capital_need="x", dilution_exposure="x",
        price_implied_requirements="x", critical_unverified_assumption="x", test_de_atraso="x",
        analyst_classification="satelite")


def test_risk4_traccion4_revenue_recurrente_no_es_mou_inflado():
    # Risk4 (triangulación 2026-12-09): el check de "MOU inflado" aplicaba a traccion>=3 → incluía el nivel 4
    # (revenue recurrente), cuyo respaldo es el income statement (contraste numérico XBRL, URL no primaria). Un
    # contratista con revenue real (EME, RPO $18,6B) caía mal en REVIEW. Ahora el check es solo nivel 3 (vinculante).
    c = sc.Claim(claim_id="c1", contenido="caja ~1.4B", tipo="hecho", source_url="https://www.alpha-sense.com/x",
                 cited_text="x", source_date="2026-03-17", known_at="2026-03-17", materiality="central",
                 verification="media_report", ref_metrica="cash", valor_num=1.4, escala="B", periodo="instant")
    base = _dossier([c], soporte=["c1"])
    pack = {"cash": _dp_ref("cash", 1_430_000_000)}
    r4 = verificar(base.model_copy(update={"invertibilidad": _inv(4)}), ["https://www.alpha-sense.com/x"], pack=pack)
    assert r4.veredicto == "pass" and not any("MOU" in m for m in r4.motivos)      # nivel 4: NO es MOU inflado
    r3 = verificar(base.model_copy(update={"invertibilidad": _inv(3)}), ["https://www.alpha-sense.com/x"], pack=pack)
    assert r3.veredicto == "review" and any("MOU" in m for m in r3.motivos)        # nivel 3: el check sigue cazando


def test_numerico_contradice_xbrl_es_fail():
    c = sc.Claim(claim_id="c1", contenido="caja 5B", tipo="hecho", source_url="https://sec.gov/a",
                 cited_text="x", source_date="2026-03-17", known_at="2026-03-17", materiality="central",
                 verification="confirmed_by_filing", ref_metrica="cash", valor_num=5.0, escala="B",
                 periodo="instant")
    r = verificar(_dossier([c], soporte=["c1"]), ["https://sec.gov/a"],
                  pack={"cash": _dp_ref("cash", 1_430_000_000)})
    assert r.veredicto == "fail" and any("CONTRADICE" in m for m in r.motivos)


# ---- ① (doc 100) — reglas deterministas nuevas: confirmed_by_filing + banda de escenarios ----

def _escv(nombre, metrica_terminal, multiplo, *, tipo="ebitda", anios=3, prob=0.33):
    return sc.EscenarioValuacion(nombre=nombre, metrica_terminal=metrica_terminal, tipo_metrica=tipo,
                                 multiplo_salida=multiplo, anios=anios, prob=prob)


def test_r1_confirmed_by_filing_sin_respaldo_marca_el_motivo():
    # ① un número declarado 'confirmed_by_filing' que NO matchea el XBRL (pack sin la métrica) ni cita primaria
    # → confirmación no verificable. El motivo lo registra el Verificador (caso MKSI: caja declarada ≠ filing).
    c = sc.Claim(claim_id="c1", contenido="caja 511M", tipo="hecho", source_url="https://www.alpha-sense.com/x",
                 cited_text="x", source_date="2026-03-17", known_at="2026-03-17", materiality="central",
                 verification="confirmed_by_filing", ref_metrica="cash", valor_num=511.0, escala="M",
                 periodo="instant")
    r = verificar(_dossier([c], soporte=["c1"]), ["https://www.alpha-sense.com/x"])   # pack None → no contrastable
    assert r.veredicto == "review"
    assert any("confirmed_by_filing" in m for m in r.motivos)


def test_r1_confirmed_by_filing_no_central_genera_nota_sin_cambiar_veredicto():
    # no-central: la confirmación no comprobable NO baja el veredicto (queda PASS) pero sí deja NOTA de integridad
    # (antes era silenciosa: una url trazable no-primaria no-central no generaba nada).
    c1 = _claim("c1", "https://sec.gov/a")                                             # central primaria OK
    c2 = sc.Claim(claim_id="c2", contenido="guía 300M", tipo="hecho", materiality="soporte",
                  source_url="https://www.alpha-sense.com/x", cited_text="x", source_date="2026-03-17",
                  known_at="2026-03-17", verification="confirmed_by_filing", ref_metrica="revenue",
                  valor_num=300.0, escala="M", periodo="FY")
    r = verificar(_dossier([c1, c2], soporte=["c1"]), FUENTES + ["https://www.alpha-sense.com/x"])
    assert r.veredicto == "pass"
    assert any("confirmed_by_filing" in n for n in r.notas)


def test_r1_confirmed_by_filing_que_matchea_xbrl_no_marca():
    # si el número SÍ matchea nuestro XBRL, la confirmación está respaldada → ningún motivo/nota de ①.
    c = sc.Claim(claim_id="c1", contenido="caja ~1.4B", tipo="hecho", source_url="https://www.alpha-sense.com/x",
                 cited_text="x", source_date="2026-03-17", known_at="2026-03-17", materiality="central",
                 verification="confirmed_by_filing", ref_metrica="cash", valor_num=1.4, escala="B",
                 periodo="instant")
    r = verificar(_dossier([c], soporte=["c1"]), ["https://www.alpha-sense.com/x"],
                  pack={"cash": _dp_ref("cash", 1_430_000_000)})
    assert r.veredicto == "pass"
    assert not any("confirmed_by_filing" in m for m in r.motivos + r.notas)


def test_r3_banda_incoherente_bear_sobre_base_es_review():
    # ① bear con EV implícito (métrica×múltiplo) MAYOR que base → banda incoherente (no es una vista) → REVIEW.
    escs = [_escv("bull", 100, 10), _escv("base", 50, 10), _escv("bear", 80, 10)]      # EV bear 800 > base 500
    d = _dossier([_claim("c1", "https://sec.gov/a")], soporte=["c1"]).model_copy(update={"escenarios": escs})
    r = verificar(d, FUENTES)
    assert r.veredicto == "review" and any("banda incoherente" in m for m in r.motivos)


def test_r3_banda_monotona_pasa():
    escs = [_escv("bull", 100, 12), _escv("base", 70, 10), _escv("bear", 30, 8)]       # 1200 > 700 > 240 ✓
    d = _dossier([_claim("c1", "https://sec.gov/a")], soporte=["c1"]).model_copy(update={"escenarios": escs})
    assert verificar(d, FUENTES).veredicto == "pass"


def test_r3_escenario_duplicado_es_review():
    escs = [_escv("bull", 100, 10), _escv("base", 70, 10), _escv("bear", 30, 8), _escv("bear", 25, 8)]
    d = _dossier([_claim("c1", "https://sec.gov/a")], soporte=["c1"]).model_copy(update={"escenarios": escs})
    r = verificar(d, FUENTES)
    assert r.veredicto == "review" and any("uno solo" in m for m in r.motivos)


def test_gap_no_central_queda_explicito_en_notas():
    # un gap no-central aislado deja NOTA explícita (no silencioso) — y el veredicto es PASS (doc 64 B1)
    d = _dossier([_claim("c1", "https://sec.gov/a"),
                  _claim("c2", "https://inventada.com/x", mat="secundaria")], soporte=["c1"])
    r = verificar(d, FUENTES)
    assert r.veredicto == "pass" and any("c2" in n for n in r.notas)


# --- r3 #1 frescura + #2 clase epistémica ---
from datetime import date as _date  # noqa: E402
from backend.agentes.verificador import clase_por_url  # noqa: E402


def test_r3_clase_ex99_en_sec_es_company_statement():
    # un EX-99 (press release adjunto) en sec.gov NO es primaria; mismo comunicado en IR → misma clase
    assert clase_por_url("https://www.sec.gov/Archives/edgar/data/1/000/ex99-1.htm") == "company_statement"
    assert clase_por_url("https://investors.archer.com/news/x") == "company_statement"
    # el cuerpo del 10-Q sí es primaria
    assert clase_por_url("https://www.sec.gov/Archives/edgar/data/1/000/oklo-20260630.htm") == "primaria_regulatoria"


def test_b4_browse_edgar_no_es_primaria():
    # doc 72 B4: una página de BÚSQUEDA/índice de EDGAR (no un documento) NO verifica un hecho central
    assert clase_por_url("https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=MP") == "media_o_busqueda"
    assert clase_por_url("https://efts.sec.gov/LATEST/search-index?q=MP") == "media_o_busqueda"
    # pero el filing real en /Archives/ sigue siendo primaria (no demotemos de más)
    assert clase_por_url("https://www.sec.gov/Archives/edgar/data/1/000/mp-20260630.htm") == "primaria_regulatoria"


def test_filings_extranjeros_son_primaria():
    # mercados no-US: el repositorio regulatorio oficial es primaria (sin esto el extranjero no llegaba a PASS)
    assert clase_por_url("https://www.hkexnews.hk/listedco/listconews/sehk/2026/0729/2026072900011.pdf") == "primaria_regulatoria"
    assert clase_por_url("https://sedarplus.ca/csa-party/records/document.html?id=abc") == "primaria_regulatoria"
    assert clase_por_url("https://www.asx.com.au/asxpdf/20260729/pdf/xyz.pdf") == "primaria_regulatoria"


def test_r3_dato_financiero_viejo_sin_contraste_es_review():
    # dato financiero (con ref_metrica) de hace ~12m, sin contraste XBRL, y hay filing más nuevo → REVIEW (1d)
    c = sc.Claim(claim_id="c1", contenido="caja", tipo="hecho", source_url="https://sec.gov/a",
                 cited_text="x", source_date="2025-10-01", known_at="2025-10-01", materiality="central",
                 verification="confirmed_by_filing", ref_metrica="cash", valor_num=1.0, escala="B")
    d = _dossier([c], soporte=["c1"])
    r = verificar(d, ["https://sec.gov/a"], ultimo_filing_periodico=_date(2026, 8, 7), hoy=_date(2026, 10, 28))
    assert r.veredicto == "review" and any("dato viejo" in m for m in r.motivos)


def test_r3_hecho_cualitativo_viejo_NO_se_vence():
    # un hecho CUALITATIVO (sin ref_metrica: licencia/OTA regulatoria de mayo) NO es "dato viejo" aunque haya
    # un 10-Q posterior — no se actualiza cada filing (falso positivo corregido tras el smoke #3).
    c = sc.Claim(claim_id="c1", contenido="firmó OTA con el DOE", tipo="hecho", source_url="https://nrc.gov/b",
                 cited_text="x", source_date="2026-05-18", known_at="2026-05-18", materiality="central",
                 verification="confirmed_by_filing")
    d = _dossier([c], soporte=["c1"])
    r = verificar(d, FUENTES, ultimo_filing_periodico=_date(2026, 8, 7), hoy=_date(2026, 10, 28))
    assert r.veredicto == "pass"


def test_r3_falsador_vencido_es_fail():
    c = _claim("c1", "https://sec.gov/a")
    d = sc.Dossier(meta=_META, ticker="OKLO", negocio_y_posicion_cuello="SMR", claims=[c],
                   tesis_claims_soporte=["c1"], valuacion_que_exige_el_precio="T*", bull=_ESC, bear=_ESC,
                   falsador=sc.Falsador(afirmacion="x", fecha_limite="2026-01-01", que_lo_mataria="y"),
                   conviccion_0_1=0.5)
    r = verificar(d, FUENTES, hoy=_date(2026, 10, 28))
    assert r.veredicto == "fail" and any("falsador vencido" in m for m in r.motivos)


def test_r3_claim_trimestral_contrasta_contra_metrica_q():
    # un claim de revenue TRIMESTRAL (periodo=Q) contrasta contra revenue_q del pack (no contra el FY)
    c = sc.Claim(claim_id="c1", contenido="revenue Q2 234M", tipo="hecho", source_url="https://sec.gov/ex99",
                 cited_text="x", source_date="2026-08-10", known_at="2026-08-10", materiality="central",
                 verification="confirmed_by_filing", ref_metrica="revenue", valor_num=234.0, escala="M",
                 periodo="Q")
    pack = {"revenue": _dp_ref("revenue", 602e6, period="FY"),
            "revenue_q": _dp_ref("revenue_q", 234e6, period="Q")}
    r = verificar(_dossier([c], soporte=["c1"]), ["https://sec.gov/ex99"], pack=pack, hoy=_date(2026, 10, 28))
    assert r.veredicto == "pass"     # contrastó contra revenue_q (234M) aunque la URL sea EX-99


def test_r4d3_traccion_alta_sin_primaria_es_review():
    # tracción 3 (contrato vinculante) declarada pero el central viene de un agregador → MOU inflado → REVIEW
    inv = sc.Invertibilidad(riesgo_remanente="comercial", next_value_inflection="PPA", months_to_inflection=12,
                            fundamental_impact_if_successful="x", independent_evidence="y", traccion_0_4=3,
                            milestone_funding_coverage="", stress_funding_gap="", subsequent_capital_need="",
                            dilution_exposure="", price_implied_requirements="", critical_unverified_assumption="",
                            test_de_atraso="z", analyst_classification="core")
    c = _claim("c1", "https://www.fool.com/x", verif="media_report")   # central NO primaria
    d = sc.Dossier(meta=_META, ticker="OKLO", negocio_y_posicion_cuello="n", claims=[c],
                   tesis_claims_soporte=["c1"], valuacion_que_exige_el_precio="v", bull=_ESC, bear=_ESC,
                   falsador=_FALS, invertibilidad=inv, conviccion_0_1=0.5)
    r = verificar(d, ["https://www.fool.com/x"])
    assert r.veredicto == "review" and any("MOU inflado" in m or "tracción" in m for m in r.motivos)


# ---- D2: falsador con vara externa (doc 74) ----

def _doss_fals(falsador):
    return sc.Dossier(meta=_META, ticker="RGTI", negocio_y_posicion_cuello="QC",
                      claims=[_claim("c1", "https://sec.gov/a")], tesis_claims_soporte=["c1"],
                      valuacion_que_exige_el_precio="T*", bull=_ESC, bear=_ESC,
                      falsador=falsador, conviccion_0_1=0.5)


def test_d2_falsador_sin_vara_externa_es_review():
    # autorreferencial (sin vara) → REVIEW, no FAIL
    d = _doss_fals(sc.Falsador(afirmacion="llega a 99.5%", fecha_limite="2027-06-30", que_lo_mataria="x"))
    r = verificar(d, FUENTES)
    assert r.veredicto == "review" and any("vara externa" in m for m in r.motivos)


def test_d2_vara_bien_formada_no_baja():
    r = verificar(_doss_fals(_FALS), FUENTES)
    assert r.veredicto == "pass"


def test_d2_no_aplica_con_razon_se_permite():
    v = sc.VaraExterna(tipo="competitivo", metrica="", umbral="", comparador="", fuente_medicion="",
                       no_aplica=True, razon_no_aplica="no hay competidor con métrica homogénea en esta fase")
    r = verificar(_doss_fals(sc.Falsador(afirmacion="a", fecha_limite="2027-06-30", que_lo_mataria="x",
                                         vara_externa=v)), FUENTES)
    assert r.veredicto == "pass"


def test_d2_no_aplica_sin_razon_es_review():
    v = sc.VaraExterna(tipo="competitivo", metrica="", umbral="", comparador="", fuente_medicion="",
                       no_aplica=True, razon_no_aplica="")
    r = verificar(_doss_fals(sc.Falsador(afirmacion="a", fecha_limite="2027-06-30", que_lo_mataria="x",
                                         vara_externa=v)), FUENTES)
    assert r.veredicto == "review" and any("teatral" in m for m in r.motivos)


def test_d2_vara_incompleta_sin_fuente_es_review():
    v = sc.VaraExterna(tipo="economico", metrica="margen", umbral="≥20%", comparador="peers",
                       fuente_medicion="")      # sin fuente → infalsable
    r = verificar(_doss_fals(sc.Falsador(afirmacion="a", fecha_limite="2027-06-30", que_lo_mataria="x",
                                         vara_externa=v)), FUENTES)
    assert r.veredicto == "review" and any("infalsable" in m for m in r.motivos)


def test_probabilidades_default_sin_ancla_marca_nota():
    # Auditoría IA1+IA2 (2026-12-18): 25/50/25 (o 30/45/25) sin ancla de tasa base → NOTA (no bloquea): son juicio,
    # no frecuencia empírica. Con ancla declarada en algún escenario, NO marca.
    _e = lambda nombre, prob, ancla=None: sc.EscenarioValuacion(nombre=nombre, metrica_terminal=1e8,
        tipo_metrica="ebitda", multiplo_salida=10, anios=3, prob=prob, ancla_tasa_base=ancla)
    base = dict(meta=_META, ticker="X", negocio_y_posicion_cuello="n", claims=[_claim("c1", "https://sec.gov/a")],
                tesis_claims_soporte=["c1"], valuacion_que_exige_el_precio="v", bull=_ESC, bear=_ESC, falsador=_FALS,
                conviccion_0_1=0.4)
    d_def = sc.Dossier(**base, escenarios=[_e("bull", 0.25), _e("base", 0.50), _e("bear", 0.25)])
    assert any("DEFAULT" in n for n in verificar(d_def, FUENTES).notas)
    d_anc = sc.Dossier(**base, escenarios=[_e("bull", 0.25, ancla="hit-rate guias 0.3"), _e("base", 0.50), _e("bear", 0.25)])
    assert not any("DEFAULT" in n for n in verificar(d_anc, FUENTES).notas)
