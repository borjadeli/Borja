"""Esfuerzo por agente (`output_config.effort`) + sin `temperature` en el wrapper legacy (2026-12-18).

El SDK 2.x manda anthropic-version 2026-10-21: `temperature`/`top_p`/`top_k` son un 400 en TODOS los modelos.
Opus 5.5 viene en effort `medium` por default → los agentes Opus que investigan/deciden van en `high` explícito.
"""
import json

from backend.agentes.base import (Agente, EFFORT_POR_AGENTE, FakeUsage, ScriptedLLM, effort_para,
                                  resp_tool)


def _ok():
    return (json.dumps({"a": 1}), FakeUsage(input_tokens=10, output_tokens=5))


# ---- política de esfuerzo ----

def test_opus_que_decide_va_en_high():
    for nombre in ("analista", "pm", "opus_solo"):
        assert effort_para(nombre, "claude-opus-5-5") == "high"


def test_opus_fuera_de_tabla_hereda_high_y_otros_modelos_no_mandan_nada():
    assert effort_para("ab-opus-crudo", "claude-opus-5-5") == "high"
    assert effort_para("verificador-gold", "claude-haiku-4-5-20251001") is None   # Haiku 4.5 rechaza effort


def test_tabla_solo_usa_niveles_validos():
    assert set(EFFORT_POR_AGENTE.values()) <= {"low", "medium", "high", "xhigh", "max"}


# ---- el Agente lo manda en cada vía ----

def test_estructurado_manda_effort_junto_al_format():
    cli = ScriptedLLM([_ok()])
    Agente("triage", "v1", "claude-haiku-5-5", cliente=cli).estructurado(system="s", user="u",
                                                                         payload_schema={"type": "object"})
    oc = cli.llamadas[0]["output_config"]
    assert oc["format"]["type"] == "json_schema" and oc["effort"] == "medium"


def test_agentico_manda_effort_high_para_el_pm():
    cli = ScriptedLLM([resp_tool("emitir", {"x": 1}, FakeUsage(input_tokens=1, output_tokens=1))])
    Agente("pm", "v1", "claude-opus-5-5", cliente=cli).agentico(system="s", user="u", tools=[], emisor="emitir")
    assert cli.llamadas[0]["output_config"] == {"effort": "high"}
    assert "temperature" not in cli.llamadas[0]


def test_override_explicito_y_sin_effort_no_manda_output_config():
    cli = ScriptedLLM([resp_tool("emitir", {"x": 1}, FakeUsage())])
    Agente("pm", "v1", "claude-opus-5-5", cliente=cli, effort="xhigh").agentico(
        system="s", user="u", tools=[], emisor="emitir")
    assert cli.llamadas[0]["output_config"] == {"effort": "xhigh"}

    cli2 = ScriptedLLM([resp_tool("emitir", {"x": 1}, FakeUsage())])
    Agente("x", "v1", "claude-haiku-4-5-20251001", cliente=cli2).agentico(
        system="s", user="u", tools=[], emisor="emitir")
    assert "output_config" not in cli2.llamadas[0]


# ---- wrapper legacy: nunca manda temperature; default Opus 5.5 ----

def test_llm_legacy_no_manda_temperature(monkeypatch):
    from backend.services import llm
    import backend.agentes.presupuesto as pres
    cli = ScriptedLLM([_ok()])
    monkeypatch.setattr(llm, "_get_client", lambda: cli)
    monkeypatch.setattr(pres, "verificar_tope_o_abortar", lambda *_a, **_k: None)
    monkeypatch.setattr(llm, "_persistir_llm_call", lambda *_a, **_k: None)
    r = llm.call_llm_json("sys", "user", model="claude-haiku-4-5-20251001", temperature=0.0)
    assert r.parsed_json == {"a": 1}
    assert "temperature" not in cli.llamadas[0]


def test_precio_legacy_opus_5_5_y_fallback():
    from backend.services.llm import _calculate_cost
    u = {"input_tokens": 1_000_000, "output_tokens": 1_000_000}
    assert _calculate_cost("claude-opus-5-5", u) == 24.0
    assert _calculate_cost("modelo-desconocido", u) == 24.0     # fallback = Opus 5.5


def test_default_del_settings_es_opus_5_5():
    from backend.config import Settings
    assert Settings.model_fields["anthropic_model"].default == "claude-opus-5-5"
