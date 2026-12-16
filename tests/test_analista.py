"""Tests del Analista (v2 Fase 3). Sin API — ScriptedLLM con respuestas tool_use guionadas."""
from datetime import date

from backend.agentes.analista import Analista, PROMPT_VERSION, es_marco_sectorial
from backend.agentes.base import Agente, FakeUsage, ScriptedLLM, resp_sin_emitir, resp_texto, resp_tool
from backend.agentes.provenance import DataPack

PACK = DataPack(ticker="OKLO", as_of=date(2026, 10, 26), puntos=[])

PAYLOAD = {
    "negocio_y_posicion_cuello": "SMR / reactores avanzados",
    "claims": [{"claim_id": "c1", "contenido": "$1.41B en caja per 10-K", "tipo": "hecho",
                "source_url": "https://sec.gov/oklo-10k", "cited_text": "cash of $1.41 billion",
                "source_date": "2026-02-01", "known_at": "2026-02-01",
                "materiality": "central", "verification": "confirmed_by_filing"}],
    "tesis_claims_soporte": ["c1"],
    "valuacion_que_exige_el_precio": "el precio exige T*~12 años de crecimiento",
    "bull": {"tesis": "demanda IA empuja SMRs", "supuestos": ["NRC aprueba"],
             "contraste_con_calculadoras": "vs T*=12a"},
    "bear": {"tesis": "pre-revenue dilutivo, timeline largo", "supuestos": ["NRC se demora"],
             "contraste_con_calculadoras": "vs burden alto"},
    "catalizadores": [{"descripcion": "permiso NRC Idaho", "fecha_esperada": "2027-01-01",
                       "tipo": "regulatorio"}],
    "red_flags": [{"tipo": "dilucion", "severidad": "media",
                   "cita": {"claim": "ventas de acciones ATM", "source_url": "", "source_date": "",
                            "verification": "hypothesis"}}],
    "falsador": {"afirmacion": "no firma contrato comercial firme", "fecha_limite": "2027-06-30",
                 "que_lo_mataria": "sin orden firme la tesis de demanda cae"},
    "conviccion_0_1": 1.5,       # fuera de rango a propósito → debe clampear a 1.0
}


def _analista(scripted):
    return Analista(Agente("analista", "analista_v1", "claude-opus-5-5", cliente=scripted))


def test_emite_dossier_en_una_llamada_y_junta_fuentes():
    scripted = ScriptedLLM([resp_tool("emitir_dossier", PAYLOAD,
                                      FakeUsage(input_tokens=20000, output_tokens=600),
                                      urls=["https://sec.gov/oklo-10k", "https://sec.gov/oklo-10k",
                                            "https://nrc.gov/idaho"])])
    r = _analista(scripted).analizar("oklo", data_pack=PACK)
    assert r.dossier is not None and r.dossier.ticker == "OKLO"
    assert r.dossier.tesis_claims_soporte == ["c1"]
    assert r.dossier.conviccion_0_1 == 1.0                       # clampeado
    assert r.fuentes == ["https://sec.gov/oklo-10k", "https://nrc.gov/idaho"]   # deduplicado
    assert r.meta.cost_usd > 0 and len(scripted.llamadas) == 1


def test_nudge_si_no_emite_al_terminar():
    scripted = ScriptedLLM([
        resp_sin_emitir(FakeUsage(input_tokens=15000, output_tokens=300)),      # termina sin emitir
        resp_tool("emitir_dossier", PAYLOAD, FakeUsage(input_tokens=500, output_tokens=600)),  # tras el empujón
    ])
    r = _analista(scripted).analizar("OKLO", data_pack=PACK)
    assert r.dossier is not None
    assert len(scripted.llamadas) == 2
    # el 2º request lleva el empujón como mensaje de usuario
    assert any(m["role"] == "user" and "emitir_dossier" in str(m["content"])
               for m in scripted.llamadas[1]["messages"])


def test_pause_turn_reenvia_sin_gastar_nudge():
    scripted = ScriptedLLM([
        resp_sin_emitir(FakeUsage(input_tokens=15000, output_tokens=200), stop_reason="pause_turn"),
        resp_tool("emitir_dossier", PAYLOAD, FakeUsage(input_tokens=500, output_tokens=600)),
    ])
    r = _analista(scripted).analizar("OKLO", data_pack=PACK)
    assert r.dossier is not None and len(scripted.llamadas) == 2


def test_falla_si_no_emite_tras_el_nudge():
    scripted = ScriptedLLM([
        resp_sin_emitir(FakeUsage(input_tokens=15000, output_tokens=300)),
        resp_sin_emitir(FakeUsage(input_tokens=400, output_tokens=200)),
    ])
    r = _analista(scripted).analizar("OKLO", data_pack=PACK)
    assert r.dossier is None            # no emitió ni tras el empujón
    assert r.meta.cost_usd > 0          # pero el costo gastado queda registrado
    assert len(scripted.llamadas) == 2


def test_prompt_version_por_hash_y_marco_sectorial():
    # doc 100 P0.4: la versión del prompt del Analista se deriva por HASH (como el PM) → cada cambio la bumpea.
    assert PROMPT_VERSION.startswith("analista_v1_sector-")
    assert len(PROMPT_VERSION) == len("analista_v1_sector-") + 8     # prefijo + 8 hex
    # el helper detecta la era del marco sectorial por PREFIJO (robusto al hash) — reemplaza al chequeo exacto.
    assert es_marco_sectorial(PROMPT_VERSION)
    assert es_marco_sectorial("analista_v1_sector")                 # versión vieja sin hash (compat)
    assert es_marco_sectorial("analista_v1_flat")
    assert not es_marco_sectorial("analista_v1")                    # legacy (pre marco sectorial)
    assert not es_marco_sectorial("")
    assert not es_marco_sectorial(None)


def _inv(traccion):
    return {"riesgo_remanente": "comercial", "next_value_inflection": "x",
            "fundamental_impact_if_successful": "x", "independent_evidence": "x", "traccion_0_4": traccion,
            "milestone_funding_coverage": "x", "stress_funding_gap": "x", "subsequent_capital_need": "x",
            "dilution_exposure": "x", "price_implied_requirements": "x", "critical_unverified_assumption": "x",
            "test_de_atraso": "x", "analyst_classification": "satelite"}


def test_prob_fuera_de_dominio_rechaza_el_dossier():
    # IA2 (doc 101): prob=30 (error de escala) NO se clampea a 1.0 en silencio → se rechaza (sin_dossier).
    payload = {**PAYLOAD, "escenarios": [
        {"nombre": "bull", "metrica_terminal": 1e9, "tipo_metrica": "ebitda", "multiplo_salida": 12,
         "anios": 3, "prob": 30}]}
    scripted = ScriptedLLM([resp_tool("emitir_dossier", payload, FakeUsage(input_tokens=2000, output_tokens=400))])
    r = _analista(scripted).analizar("OKLO", data_pack=PACK)
    assert r.dossier is None                                        # error de escala → no se construye
    assert r.meta.cost_usd > 0                                      # pero el costo queda registrado


def test_traccion_fuera_de_dominio_rechaza_el_dossier():
    payload = {**PAYLOAD, "invertibilidad": _inv(7)}                # traccion 7 ∉ [0,4] → error de escala
    scripted = ScriptedLLM([resp_tool("emitir_dossier", payload, FakeUsage(input_tokens=2000, output_tokens=400))])
    r = _analista(scripted).analizar("OKLO", data_pack=PACK)
    assert r.dossier is None


def test_prob_valida_no_rechaza():
    payload = {**PAYLOAD, "invertibilidad": _inv(3), "escenarios": [
        {"nombre": "bull", "metrica_terminal": 1e9, "tipo_metrica": "ebitda", "multiplo_salida": 12,
         "anios": 3, "prob": 0.3}]}
    scripted = ScriptedLLM([resp_tool("emitir_dossier", payload, FakeUsage(input_tokens=2000, output_tokens=400))])
    r = _analista(scripted).analizar("OKLO", data_pack=PACK)
    assert r.dossier is not None and r.dossier.escenarios[0].prob == 0.3


# ---- doc 101: PENSAR→EXTRAER (camino v2, dos turnos) ----

def test_analizar_profundo_dos_turnos_persiste_memo():
    # Turno 1 devuelve el MEMO en prosa; Turno 2 extrae el dossier; el memo queda en dossier.memo.
    memo = "## Negocio\nIchor fabrica subsistemas WFE...\n## COMPROMISOS\nbull: EBITDA 216M x10 @3a p=0.25"
    scripted = ScriptedLLM([
        resp_texto(memo, FakeUsage(input_tokens=18000, output_tokens=1200)),                 # Turno 1: memo
        resp_tool("emitir_dossier", PAYLOAD, FakeUsage(input_tokens=6000, output_tokens=800)),  # Turno 2: extrae
    ])
    r = _analista(scripted).analizar_profundo("ICHR", data_pack=PACK)
    assert r.dossier is not None
    assert r.dossier.memo == memo                      # el análisis en prosa queda persistido
    assert r.meta.cost_usd > 0 and len(scripted.llamadas) == 2   # costo = Turno 1 + Turno 2
    # doc 101 (fino): Turno 1 (PENSAR) en el modelo del agente (Opus); Turno 2 (EXTRAER) en Sonnet (más barato).
    import backend.agentes.analista as an
    assert scripted.llamadas[0]["model"] == "claude-opus-5-5"
    assert scripted.llamadas[1]["model"] == an.EXTRACCION_MODEL == "claude-sonnet-5-5"


def test_analizar_profundo_turno1_vacio_no_corre_turno2():
    scripted = ScriptedLLM([resp_texto("", FakeUsage(input_tokens=100, output_tokens=0))])
    r = _analista(scripted).analizar_profundo("ICHR", data_pack=PACK)
    assert r.dossier is None and len(scripted.llamadas) == 1       # sin memo → no se gasta en extracción


def test_analizar_profundo_turno2_truncado_devuelve_el_memo():
    # P0.1 (IA1/IA2): la extracción trunca Y reintenta → sin dossier, PERO el MEMO se devuelve en el resultado
    # (no se pierde el deep; se re-extrae del memo). Antes se devolvía dossier=None y el memo se descartaba.
    scripted = ScriptedLLM([
        resp_texto("memo completo con la sección COMPROMISOS", FakeUsage(input_tokens=18000, output_tokens=1500)),
        resp_tool("emitir_dossier", PAYLOAD, FakeUsage(6000, 16000), stop_reason="max_tokens"),   # Turno 2 trunca
        resp_tool("emitir_dossier", PAYLOAD, FakeUsage(6000, 16000), stop_reason="max_tokens"),   # reintento trunca
    ])
    r = _analista(scripted).analizar_profundo("ICHR", data_pack=PACK)
    assert r.dossier is None and len(scripted.llamadas) == 3     # Turno1 + 2 intentos de extracción
    assert r.memo and "COMPROMISOS" in r.memo                    # ← el memo NO se perdió
    assert r.meta.cost_usd > 0


def test_analizar_profundo_turno1_truncado_marca_incompleto():
    # P0.2: un Turno 1 cortado (stop_reason max_tokens) → memo_incompleto=True (investigación no honesta).
    scripted = ScriptedLLM([
        resp_texto("memo cortado antes de", FakeUsage(18000, 16000), ),   # se arma abajo con stop max_tokens
    ])
    scripted._q[0].stop_reason = "max_tokens"
    scripted._q.append(resp_tool("emitir_dossier", PAYLOAD, FakeUsage(6000, 800)))   # Turno 2 emite igual
    r = _analista(scripted).analizar_profundo("ICHR", data_pack=PACK)
    assert r.memo_incompleto is True                             # marcado (truncado + sin COMPROMISOS)


def test_analizar_profundo_pasa_urls_reales_al_extractor():
    # doc 101 #1 (nivel A): el Turno 2 recibe las URLs reales de la investigación + la prohibición de fabricar
    # una URL de búsqueda (browse-edgar) — el fix del FAIL de procedencia de ICHR.
    scripted = ScriptedLLM([
        resp_sin_emitir(FakeUsage(input_tokens=18000, output_tokens=1200),
                        urls=["https://www.sec.gov/Archives/edgar/data/1/x/filing.htm"]),       # Turno 1: memo + url real
        resp_tool("emitir_dossier", PAYLOAD, FakeUsage(input_tokens=6000, output_tokens=800)),   # Turno 2
    ])
    _analista(scripted).analizar_profundo("ICHR", data_pack=PACK)
    t2 = str(scripted.llamadas[1]["messages"])
    assert "sec.gov/Archives/edgar/data/1/x/filing.htm" in t2        # URL real presente en el Turno 2
    assert "NUNCA fabriques" in t2 and "browse-edgar" in t2          # la prohibición explícita


def test_analizar_profundo_pasa_citas_nativas_al_extractor():
    # nivel B (doc 101): las CITAS nativas del Turno 1 (url + cited_text) llegan al Turno 2 → procedencia real
    # por claim, no fabricada.
    scripted = ScriptedLLM([
        resp_texto("memo con el análisis", FakeUsage(input_tokens=18000, output_tokens=1000),
                   citas=[{"url": "https://www.sec.gov/Archives/edgar/data/1/x/10q.htm",
                           "cited_text": "cash of $676M"}]),
        resp_tool("emitir_dossier", PAYLOAD, FakeUsage(input_tokens=6000, output_tokens=800)),
    ])
    _analista(scripted).analizar_profundo("MKSI", data_pack=PACK)
    t2 = str(scripted.llamadas[1]["messages"])
    assert "10q.htm" in t2 and "cash of $676M" in t2 and "usá una CITA" in t2
