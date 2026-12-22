"""Request y parseo según modelo, con el SDK real y sin red."""
import json

import anthropic
import httpx
import pytest

from backend.services import llm


@pytest.mark.parametrize("fn", [llm.call_llm_json, llm.call_llm_json_with_web_search])
@pytest.mark.parametrize("model,con_temp,tope", [
    ("claude-opus-5-6", False, 16000),
    ("claude-opus-4-7", False, 2048),
    ("claude-haiku-4-5-20251001", True, 2048),
])
def test_request_y_parseo(monkeypatch, fn, model, con_temp, tope):
    enviado = {}

    def api(req):
        enviado.update(json.loads(req.content))
        return httpx.Response(200, json={
            "id": "m", "type": "message", "role": "assistant", "model": model,
            "stop_reason": "end_turn", "stop_sequence": None,
            "content": [{"type": "thinking", "thinking": "", "signature": "x"},
                        {"type": "text", "text": '{"a": 1}'}],
            "usage": {"input_tokens": 1_000_000, "output_tokens": 0}})

    cliente = anthropic.Anthropic(
        api_key="x", http_client=httpx.Client(transport=httpx.MockTransport(api)))
    monkeypatch.setattr(llm, "_get_client", lambda: cliente)
    monkeypatch.setattr(llm, "_persistir_llm_call", lambda *a, **k: None)

    r = fn("s", "u", model=model, max_tokens=2048)
    assert r.parsed_json == {"a": 1}
    assert ("temperature" in enviado) is con_temp
    assert enviado["max_tokens"] == tope
    assert r.cost_usd == llm.PRICING_PER_M[model]["input"]
