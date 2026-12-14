"""Guard de truncación por max_tokens (2026-12-14).

Cuando el LLM emite el tool emisor pero `stop_reason == "max_tokens"`, el input está TRUNCADO
(parcial) — p.ej. al PM se le caía el último campo del schema (`operar_ahora`) y el ValidationError
tumbaba toda la corrida. `agentico` y `conversacion_tools` deben detectar la truncación y caer al
camino seguro (devolver None), que los callers ya manejan. `estructurado` ya lo captura por su cuenta.
"""
from backend.agentes.base import Agente, FakeUsage, ScriptedLLM, resp_tool

_U = FakeUsage(input_tokens=10, output_tokens=5)
_TOOL = {"name": "emitir", "description": "x", "input_schema": {"type": "object", "properties": {}}}


def _agente(cola):
    return Agente("test", "v1", "claude-haiku-5-5", cliente=ScriptedLLM(cola))


def test_conversacion_tools_truncado_devuelve_none():
    ag = _agente([resp_tool("emitir", {"parcial": 1}, _U, stop_reason="max_tokens")])
    payload, meta = ag.conversacion_tools(system="s", user="u", tools=[_TOOL],
                                          emisor="emitir", manejadores={})
    assert payload is None                       # truncado → sin emisión (no el dict parcial)
    assert meta.agent == "test"


def test_conversacion_tools_completo_devuelve_payload():
    ag = _agente([resp_tool("emitir", {"ok": 1}, _U)])     # stop_reason="tool_use" (default)
    payload, _ = ag.conversacion_tools(system="s", user="u", tools=[_TOOL],
                                       emisor="emitir", manejadores={})
    assert payload == {"ok": 1}


def test_agentico_truncado_devuelve_none():
    ag = _agente([resp_tool("emitir", {"parcial": 1}, _U, stop_reason="max_tokens")])
    payload, fuentes, _ = ag.agentico(system="s", user="u", tools=[_TOOL], emisor="emitir")
    assert payload is None
    assert fuentes == []


def test_agentico_completo_devuelve_payload():
    ag = _agente([resp_tool("emitir", {"ok": 1}, _U)])
    payload, _, _ = ag.agentico(system="s", user="u", tools=[_TOOL], emisor="emitir")
    assert payload == {"ok": 1}
