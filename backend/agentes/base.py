"""Agent base — transporte + costo + salida estructurada + ScriptedLLM (v2 Fase 3, doc 54 §4.8).

Reusa `services.llm._get_client()` como transporte. Los agentes SIN web (Triage/Bear/Verificador) usan
`output_config.format` (structured outputs). El cliente es INYECTABLE → `ScriptedLLM` para tests sin API.

Tabla de precios propia (la de llm.py es vieja, sin 5.5). Cache-read por modelo según doc 54: 5% en
Opus/Sonnet 5.5, 10% en Haiku 5.5 (si se hardcodea 5% se subestima Haiku).
"""
from __future__ import annotations

import contextlib
import contextvars
import json
import logging
from dataclasses import dataclass, field
from typing import Any

from pydantic import BaseModel

from backend.agentes.schemas import AgentMeta

_log = logging.getLogger("agentes.base")

# Ticker en curso (lo fijan el orquestador / el drenaje alrededor del análisis de UN nombre) → cada llamada LLM queda
# registrada en `llm_calls` CON su ticker. Antes no se guardaba: un deep pago que no dejaba resultado era imposible
# de atribuir (incidente 2026-12-21: ~$8 de deeps truncados sin saber de qué nombre eran).
_TICKER_ACTUAL: contextvars.ContextVar[str | None] = contextvars.ContextVar("ticker_llm", default=None)


@contextlib.contextmanager
def con_ticker(ticker: str | None):
    """`with con_ticker("NVMI"): ...` → las llamadas LLM de adentro se registran con ese ticker."""
    tok = _TICKER_ACTUAL.set((ticker or "").upper() or None)
    try:
        yield
    finally:
        _TICKER_ACTUAL.reset(tok)


def _persistir_costo(meta: AgentMeta) -> None:
    """Registra una invocación de agente en `llm_calls` (para /costos + presupuesto mensual). Fail-silent.
    Solo se llama con el cliente REAL (no en tests con ScriptedLLM) — ver Agente._log_costo. Guarda también el
    ticker en curso y el `stop_reason` de la última respuesta (un `max_tokens` = salida cortada → $ sin resultado)."""
    try:
        from backend.database import session_scope
        from backend.models import LLMCall
        with session_scope() as s:
            s.add(LLMCall(agent=meta.agent, model=meta.model, tokens_input=meta.input_tokens,
                          tokens_output=meta.output_tokens, web_searches=meta.web_searches,
                          tokens_cache_read=meta.cache_read_tokens, tokens_cache_write=meta.cache_write_tokens,
                          cost_usd=meta.cost_usd, ticker_o_sector=_TICKER_ACTUAL.get(),
                          stop_reason=(meta.stop_reason or None),
                          metadata_json={"prompt_version": meta.prompt_version,
                                         **({"sin_resultado": True} if meta.sin_resultado else {})}))
    except Exception as e:  # noqa: BLE001 — el tracking no debe tumbar al agente
        _log.warning("no pude registrar costo del agente %s: %s", meta.agent, e)
        # P0 presupuesto (triangulación): un registro fallido NO debe hacer subestimar el gasto → cuenta en memoria.
        try:
            from backend.agentes.presupuesto import registrar_gasto_no_persistido
            registrar_gasto_no_persistido(meta.cost_usd)
        except Exception:  # noqa: BLE001
            pass


# El backstop del presupuesto vive en presupuesto.py (chokepoint único usado por el Agente Y services/llm.py).
from backend.agentes.presupuesto import PresupuestoAgotado, verificar_tope_o_abortar  # noqa: E402,F401


def _gate_presupuesto(agente: str) -> None:
    verificar_tope_o_abortar(agente)

# Precios base por 1M tokens + % de cache_read por modelo (doc 54 §4).
PRECIOS: dict[str, dict[str, float]] = {
    "claude-opus-5-5":   {"input": 4.0,  "output": 20.0, "cache_read_pct": 0.05},
    "claude-sonnet-5-5": {"input": 2.0,  "output": 10.0, "cache_read_pct": 0.05},
    "claude-haiku-5-5":  {"input": 0.10, "output": 0.50, "cache_read_pct": 0.10},
    "claude-fable-5-1":  {"input": 10.0, "output": 50.0, "cache_read_pct": 0.025},
}
WEB_SEARCH_USD = 0.01

# Esfuerzo (`output_config.effort`) por agente. Defaults de la API: Opus 5.5 y Haiku 5.5 = `medium`, Sonnet 5.5 = `high`.
# Política (2026-12-18): lo que INVESTIGA y DECIDE en Opus (Analista, PM, opus_solo = el control "Opus+web solo",
# que debe correr igual que el PM para que la comparación sea justa) → `high`: es el trabajo sensible a inteligencia
# (doc 49: el valor es Opus razonando) y el default de Opus 5.5 es un escalón más bajo. El resto queda EXPLÍCITO en
# su nivel actual, para que un cambio de default de la API no lo mueva en silencio. Subir a `xhigh`/`max` solo con
# medición (más thinking = más costo y más riesgo de truncar contra max_tokens; el thinking cuenta en max_tokens).
EFFORT_POR_AGENTE: dict[str, str] = {
    "analista": "high",           # Opus T1 (memo) + T2 extracción en Sonnet (= su default)
    "pm": "high",
    "opus_solo": "high",
    "auditor": "high",            # Sonnet (= default)
    "bear": "high",               # Sonnet (= default)
    "discovery": "high",          # Sonnet + web (= default)
    "curador": "high",            # Sonnet + web (= default)
    "verificador-ciego": "high",  # Sonnet (= default)
    "triage": "medium",           # Haiku (= default)
    "parser-contratos": "medium",
    "gate-contexto": "medium",
    "evaluador-eventos": "medium",
}


def effort_para(nombre: str, model: str) -> str | None:
    """Esfuerzo de un agente: el de la tabla; un agente Opus 5.x fuera de la tabla → `high` (misma política);
    cualquier otro → None (no se manda: default del modelo; Haiku 4.5 y Sonnet 4.5 RECHAZAN `effort`)."""
    if nombre in EFFORT_POR_AGENTE:
        return EFFORT_POR_AGENTE[nombre]
    if model.startswith("claude-opus-5"):
        return "high"
    return None


def _u(usage, attr: str) -> int:
    return int(getattr(usage, attr, 0) or 0)


def costo_usd(model: str, usage: Any) -> float:
    """Costo en USD de una respuesta a partir del `usage` real (no estimado) — alimenta el ledger."""
    p = PRECIOS.get(model) or PRECIOS["claude-opus-5-5"]
    stu = getattr(usage, "server_tool_use", None)
    searches = int(getattr(stu, "web_search_requests", 0) or 0) if stu else 0
    c = _u(usage, "input_tokens") / 1e6 * p["input"]
    c += _u(usage, "output_tokens") / 1e6 * p["output"]
    c += _u(usage, "cache_read_input_tokens") / 1e6 * (p["input"] * p["cache_read_pct"])
    c += _u(usage, "cache_creation_input_tokens") / 1e6 * (p["input"] * 1.25)   # cache-write 5m ≈ 1.25x
    c += searches * WEB_SEARCH_USD
    return round(c, 6)


def _primer_texto(resp: Any) -> str:
    for b in resp.content:
        if getattr(b, "type", None) == "text":
            return b.text
    return ""


def construir_meta(agente: str, prompt_version: str, resp: Any) -> AgentMeta:
    u = resp.usage
    stu = getattr(u, "server_tool_use", None)
    return AgentMeta(
        agent=agente, prompt_version=prompt_version, model=getattr(resp, "model", "?"),
        cost_usd=costo_usd(getattr(resp, "model", ""), u),
        input_tokens=_u(u, "input_tokens"), output_tokens=_u(u, "output_tokens"),
        web_searches=(int(getattr(stu, "web_search_requests", 0) or 0) if stu else 0),
    )


def _buscar_tool_use(resp: Any, nombre: str) -> Any | None:
    for b in resp.content:
        if getattr(b, "type", None) == "tool_use" and getattr(b, "name", None) == nombre:
            return b
    return None


def _urls_de(resp: Any) -> list[str]:
    """URLs que trajo web_search en esta respuesta (procedencia para el Verificador)."""
    urls: list[str] = []
    for b in resp.content:
        if getattr(b, "type", None) == "web_search_tool_result":
            for item in (getattr(b, "content", None) or []):
                u = getattr(item, "url", None)
                if u:
                    urls.append(u)
    return urls


def _sys_cache(system: str) -> list[dict]:
    """System prompt como bloque con cache_control ephemeral (prompt caching, GA). El prefijo estable del loop
    agéntico (el prompt de ~300 líneas + reglas) se lee al ~5-10% en las vueltas siguientes en vez de a precio
    lleno — el mayor lever de costo del gasto recurrente (Analista/PM/Auditor re-mandan el system en cada vuelta)."""
    return [{"type": "text", "text": system, "cache_control": {"type": "ephemeral"}}]


def _tools_cache(tools: list) -> list:
    """cache_control en el ÚLTIMO tool → cachea TODA la definición de tools (el schema de emitir_dossier es grande
    y estable; sin esto se re-factura entero en cada vuelta del loop)."""
    if not tools:
        return tools
    out = [dict(t) for t in tools]
    out[-1] = {**out[-1], "cache_control": {"type": "ephemeral"}}
    return out


# PISO de max_tokens (incidente 2026-12-21). En Opus/Sonnet 5.5 el thinking (adaptive, siempre on) y los bloques de
# web_search/code_execution CUENTAN contra max_tokens. Con 16384 el Analista (effort high) se quedaba sin tope ANTES
# de terminar de emitir el dossier → stop_reason=max_tokens → la emisión truncada se descarta → la llamada se paga
# entera y no deja NADA (reproducido en el delta de NVMI: 17.164 tokens de salida contra un tope de 16.384). El tope
# NO es el costo (se factura lo generado, no el tope): subirlo solo evita tirar lo que ya se pagó. 64k = ~3,5x el
# máximo observado; el techo de los modelos 5.5 es 128k. Requiere STREAMING: el SDK rechaza requests no-streaming
# con max_tokens grande (pueden pasar los 10 min de timeout HTTP).
MAX_TOKENS_PISO = 64000


def _llamar(cli: Any, **kw) -> Any:
    """Una llamada a la Messages API. Con el cliente real usa STREAMING + `get_final_message()` (mismo Message que
    `create`, sin el límite de tiempo del request no-streaming → permite el piso de max_tokens). Los fakes de test
    (ScriptedLLM) no tienen `.stream` → `create`."""
    msgs = cli.messages
    if hasattr(type(msgs), "stream") or "stream" in getattr(msgs, "__dict__", {}):
        with msgs.stream(**kw) as st:
            return st.get_final_message()
    return msgs.create(**kw)


def _tope(max_tokens: int) -> int:
    return max(int(max_tokens or 0), MAX_TOKENS_PISO)


class Agente:
    """Transporte de un agente: una llamada LLM con salida estructurada → (payload dict, AgentMeta).

    El cliente es inyectable (ScriptedLLM en tests). El schema del payload lo provee cada agente
    (strict-compliant: additionalProperties False + todo required con centinelas; sin campo 'razonamiento'
    — riesgo reasoning_extraction). La `meta` NO la produce el LLM; se computa del `usage` real.
    """

    def __init__(self, nombre: str, prompt_version: str, model: str, *, cliente: Any | None = None,
                 effort: str | None = None):
        self.nombre = nombre
        self.prompt_version = prompt_version
        self.model = model
        self._cliente = cliente
        self.effort = effort or effort_para(nombre, model)   # ver EFFORT_POR_AGENTE

    def _kw_effort(self) -> dict:
        """`output_config={"effort": ...}` si el agente tiene esfuerzo; {} si no (default del modelo)."""
        return {"output_config": {"effort": self.effort}} if self.effort else {}

    def _cli(self) -> Any:
        if self._cliente is not None:
            return self._cliente
        from backend.services.llm import _get_client
        return _get_client()

    def estructurado(self, *, system: str, user: str, payload_schema: dict,
                     max_tokens: int = 1024) -> tuple[dict, AgentMeta]:
        if self._cliente is None:            # solo con cliente real: el backstop del tope global del mes
            _gate_presupuesto(self.nombre)
        resp = _llamar(
            self._cli(), model=self.model, max_tokens=_tope(max_tokens), system=_sys_cache(system),
            messages=[{"role": "user", "content": user}],
            output_config={"format": {"type": "json_schema", "schema": payload_schema},
                           **({"effort": self.effort} if self.effort else {})},
        )
        meta = construir_meta(self.nombre, self.prompt_version, resp)
        meta.stop_reason = getattr(resp, "stop_reason", None)
        try:
            payload = json.loads(_primer_texto(resp))
        except json.JSONDecodeError as e:   # salida truncada (p.ej. max_tokens) → no tumbar el ciclo
            _log.warning("%s [%s]: salida JSON inválida/truncada (stop=%s, %s) → payload vacío",
                         self.nombre, _TICKER_ACTUAL.get(), meta.stop_reason, e)
            payload = {}
            meta.sin_resultado = True
        self._log_costo(meta)
        return payload, meta

    def agentico(self, *, system: str, user: str, tools: list, emisor: str,
                 max_tokens: int = 8192, max_nudges: int = 1,
                 model: str | None = None) -> tuple[dict | None, list[str], AgentMeta]:
        """Loop agéntico (Analista/Bear): corre el LLM con web_search + un tool cliente `emisor` (strict).
        Maneja `pause_turn` (reenvía el turno pausado sin cambios), reintenta UNA vez si termina sin emitir
        (no se puede forzar tool_choice con thinking always-on), y junta las URLs de web_search (procedencia).
        `model` overridea el modelo del agente para ESTA llamada (doc 101: extracción Turno 2 en Sonnet, más
        barata — es un transform mecánico del memo). Devuelve (input del tool emisor | None, fuentes_urls, meta)."""
        cli = self._cli()
        mdl = model or self.model
        messages: list[dict] = [{"role": "user", "content": user}]
        acc = {"in": 0, "out": 0, "searches": 0, "cost": 0.0, "model": mdl}
        fuentes: list[str] = []
        nudges = 0
        while True:
            if self._cliente is None:        # backstop en CADA vuelta del loop agéntico (varias llamadas)
                _gate_presupuesto(self.nombre)
            resp = _llamar(cli, model=mdl, max_tokens=_tope(max_tokens), system=_sys_cache(system),
                           messages=messages, tools=_tools_cache(tools), **self._kw_effort())
            u = resp.usage
            stu = getattr(u, "server_tool_use", None)
            acc["in"] += _u(u, "input_tokens"); acc["out"] += _u(u, "output_tokens")
            acc["cr"] = acc.get("cr", 0) + _u(u, "cache_read_input_tokens")      # tanda 3 (B3): sin esto
            acc["cw"] = acc.get("cw", 0) + _u(u, "cache_creation_input_tokens")  # parecía que no entraba nada
            acc["searches"] += int(getattr(stu, "web_search_requests", 0) or 0) if stu else 0
            acc["cost"] += costo_usd(getattr(resp, "model", mdl), u)
            acc["model"] = getattr(resp, "model", mdl)
            acc["stop"] = getattr(resp, "stop_reason", None)
            fuentes.extend(_urls_de(resp))

            tu = _buscar_tool_use(resp, emisor)
            if tu is not None:
                if acc["stop"] == "max_tokens":   # tool_use truncado → input parcial
                    _log.error("%s [%s]: tool '%s' TRUNCADO por max_tokens=%s (salida %s) → descarto (sin emisión)",
                               self.nombre, _TICKER_ACTUAL.get(), emisor, _tope(max_tokens), acc["out"])
                    return None, list(dict.fromkeys(fuentes)), self._meta_acc(acc, sin_resultado=True)
                return tu.input, list(dict.fromkeys(fuentes)), self._meta_acc(acc)
            if acc["stop"] == "pause_turn":
                messages.append({"role": "assistant", "content": resp.content})
                continue
            if nudges < max_nudges:                       # terminó sin emitir → empujón (cache-hit, barato)
                messages.append({"role": "assistant", "content": resp.content})
                messages.append({"role": "user",
                                 "content": f"Emití el dossier ahora llamando a la tool {emisor}."})
                nudges += 1
                continue
            _log.error("%s [%s]: terminó SIN emitir '%s' (stop=%s) tras %s empujón(es)",
                       self.nombre, _TICKER_ACTUAL.get(), emisor, acc["stop"], nudges)
            return None, list(dict.fromkeys(fuentes)), self._meta_acc(acc, sin_resultado=True)

    def investigar(self, *, system: str, user: str, tools: list, max_tokens: int = 16384,
                   max_pausas: int = 8) -> tuple[str, list[str], list[dict], bool, AgentMeta]:
        """Turno 1 del Analista (doc 101 PENSAR→EXTRAER): investiga con web_search y devuelve el MEMO en PROSA,
        SIN tool emisor. Maneja `pause_turn`. Devuelve (memo, fuentes_urls, CITAS, meta). `citas` = las citas
        NATIVAS de web_search (url + cited_text por bloque de texto) — las usa el Turno 2 para que cada claim
        cite una URL REAL con su texto citado (nivel B, doc 101): sin esto el extractor fabrica la procedencia.
        Separar los turnos evita además que una truncación de la EXTRACCIÓN pierda el deep (bug de MKSI, §1)."""
        cli = self._cli()
        messages: list[dict] = [{"role": "user", "content": user}]
        acc = {"in": 0, "out": 0, "searches": 0, "cost": 0.0, "model": self.model}
        fuentes: list[str] = []
        textos: list[str] = []
        citas: list[dict] = []
        pausas = 0
        while True:
            if self._cliente is None:        # backstop en cada vuelta del loop (varias llamadas)
                _gate_presupuesto(self.nombre)
            resp = _llamar(cli, model=self.model, max_tokens=_tope(max_tokens), system=_sys_cache(system),
                           messages=messages, tools=_tools_cache(tools), **self._kw_effort())
            u = resp.usage
            stu = getattr(u, "server_tool_use", None)
            acc["in"] += _u(u, "input_tokens"); acc["out"] += _u(u, "output_tokens")
            acc["cr"] = acc.get("cr", 0) + _u(u, "cache_read_input_tokens")      # tanda 3 (B3): sin esto
            acc["cw"] = acc.get("cw", 0) + _u(u, "cache_creation_input_tokens")  # parecía que no entraba nada
            acc["searches"] += int(getattr(stu, "web_search_requests", 0) or 0) if stu else 0
            acc["cost"] += costo_usd(getattr(resp, "model", self.model), u)
            acc["model"] = getattr(resp, "model", self.model)
            acc["stop"] = getattr(resp, "stop_reason", None)
            fuentes.extend(_urls_de(resp))
            for b in resp.content:
                if getattr(b, "type", None) != "text":
                    continue
                if getattr(b, "text", ""):
                    textos.append(b.text)
                for c in (getattr(b, "citations", None) or []):   # citas nativas (web_search_result_location)
                    url = getattr(c, "url", None)
                    if url:
                        citas.append({"url": url, "cited_text": (getattr(c, "cited_text", "") or "")[:300]})
            ultimo_stop = getattr(resp, "stop_reason", None)
            if ultimo_stop == "pause_turn" and pausas < max_pausas:
                messages.append({"role": "assistant", "content": resp.content})
                pausas += 1
                continue
            break
        # INCOMPLETO si el Turno 1 se cortó por tokens o por agotar las pausas (sigue en pause_turn) — NO es una
        # investigación que terminó honestamente; el memo puede estar cortado antes de COMPROMISOS (IA1/IA2 P0.2).
        incompleto = ultimo_stop in ("max_tokens", "pause_turn")
        memo_txt = "".join(textos).strip()
        if incompleto or not memo_txt:
            _log.error("%s [%s]: Turno 1 %s (stop=%s, salida %s tokens, memo %s chars)", self.nombre,
                       _TICKER_ACTUAL.get(), "SIN MEMO" if not memo_txt else "INCOMPLETO", ultimo_stop, acc["out"],
                       len(memo_txt))
        vistas: set = set()
        citas_u = [c for c in citas if (c["url"], c["cited_text"]) not in vistas    # dedup preservando orden
                   and not vistas.add((c["url"], c["cited_text"]))]
        # SIN separador: la API parte una misma oración en bloques de texto separados (los tramos citados) — unir
        # con "\n\n" cortaba oraciones al medio (los saltos raros del memo). "" reconstruye el texto original (IA2).
        return memo_txt, list(dict.fromkeys(fuentes)), citas_u, incompleto, self._meta_acc(acc,
                                                                                        sin_resultado=not memo_txt)

    def conversacion_tools(self, *, system: str, user: str | list, tools: list, emisor: str,
                           manejadores: dict, max_tokens: int = 4096,
                           max_nudges: int = 1) -> tuple[dict | None, AgentMeta]:
        """Loop con tools CLIENTE (sin web): cuando el LLM llama a una tool de `manejadores` (nombre→fn(dict)->str)
        se ejecuta y se le devuelve el resultado como `tool_result`; cuando llama a `emisor` se devuelve su input.
        Responde a TODOS los tool_use del turno (lo exige la API). Maneja pause_turn y empuja si no emite.
        Devuelve (input del emisor | None, meta acumulada). Usado por el PM (IPS como dry-run).
        `user` puede ser texto o una lista de bloques (el PM marca su bloque estable con cache_control). Además va
        caché AUTOMÁTICO top-level: el breakpoint se mueve al último bloque en cada vuelta → los tool_result que se
        acumulan (memos leídos) también se leen del caché en la vuelta siguiente. Slots: system + tools + bloque
        estable + automático = 4 (el máximo de la API)."""
        cli = self._cli()
        messages: list[dict] = [{"role": "user", "content": user}]
        acc = {"in": 0, "out": 0, "searches": 0, "cost": 0.0, "model": self.model}
        nudges = 0
        while True:
            if self._cliente is None:        # backstop en cada vuelta
                _gate_presupuesto(self.nombre)
            resp = _llamar(cli, model=self.model, max_tokens=_tope(max_tokens), system=_sys_cache(system),
                           messages=messages, tools=_tools_cache(tools), cache_control={"type": "ephemeral"},
                           **self._kw_effort())
            u = resp.usage
            acc["in"] += _u(u, "input_tokens"); acc["out"] += _u(u, "output_tokens")
            acc["cr"] = acc.get("cr", 0) + _u(u, "cache_read_input_tokens")      # tanda 3 (B3): sin esto
            acc["cw"] = acc.get("cw", 0) + _u(u, "cache_creation_input_tokens")  # parecía que no entraba nada
            acc["cost"] += costo_usd(getattr(resp, "model", self.model), u)
            acc["model"] = getattr(resp, "model", self.model)
            acc["stop"] = getattr(resp, "stop_reason", None)

            usos = [b for b in resp.content
                    if getattr(b, "type", None) == "tool_use"]
            emit = next((b for b in usos if getattr(b, "name", None) == emisor), None)
            if emit is not None:
                if acc["stop"] == "max_tokens":   # tool_use truncado → input parcial
                    _log.error("%s [%s]: tool '%s' TRUNCADO por max_tokens=%s (salida %s) → descarto (sin emisión)",
                               self.nombre, _TICKER_ACTUAL.get(), emisor, _tope(max_tokens), acc["out"])
                    return None, self._meta_acc(acc, sin_resultado=True)
                return emit.input, self._meta_acc(acc)
            if getattr(resp, "stop_reason", None) == "pause_turn":
                messages.append({"role": "assistant", "content": resp.content})
                continue
            if usos:                                   # tools cliente → ejecutar y devolver resultados
                messages.append({"role": "assistant", "content": resp.content})
                resultados = []
                for b in usos:
                    fn = manejadores.get(getattr(b, "name", ""))
                    salida = fn(b.input) if fn else f"tool desconocida: {getattr(b, 'name', '?')}"
                    resultados.append({"type": "tool_result", "tool_use_id": b.id, "content": salida})
                messages.append({"role": "user", "content": resultados})
                continue
            if nudges < max_nudges:                     # terminó sin emitir → empujón
                messages.append({"role": "assistant", "content": resp.content})
                messages.append({"role": "user",
                                 "content": f"Emití la decisión ahora llamando a la tool {emisor}."})
                nudges += 1
                continue
            _log.error("%s [%s]: terminó SIN emitir '%s' (stop=%s)", self.nombre, _TICKER_ACTUAL.get(), emisor,
                       acc["stop"])
            return None, self._meta_acc(acc, sin_resultado=True)

    def _meta_acc(self, acc: dict, *, sin_resultado: bool = False) -> AgentMeta:
        meta = AgentMeta(agent=self.nombre, prompt_version=self.prompt_version, model=acc["model"],
                         cost_usd=round(acc["cost"], 6), input_tokens=acc["in"],
                         output_tokens=acc["out"], web_searches=acc["searches"],
                         cache_read_tokens=acc.get("cr", 0), cache_write_tokens=acc.get("cw", 0),
                         stop_reason=acc.get("stop"), sin_resultado=sin_resultado)
        self._log_costo(meta)
        return meta

    def _log_costo(self, meta: AgentMeta) -> None:
        """Registra el costo en llm_calls SOLO con el cliente real (self._cliente is None → usa _get_client).
        Con ScriptedLLM inyectado (tests) no toca la DB."""
        if self._cliente is None:
            _persistir_costo(meta)


# --------------------------------------------------------------------------- ScriptedLLM (tests)

@dataclass
class FakeUsage:
    input_tokens: int = 0
    output_tokens: int = 0
    cache_read_input_tokens: int = 0
    cache_creation_input_tokens: int = 0
    server_tool_use: Any = None


@dataclass
class _Cita:
    url: str
    cited_text: str = ""
    type: str = "web_search_result_location"


@dataclass
class _TextBlock:
    text: str
    type: str = "text"
    citations: list = field(default_factory=list)


@dataclass
class _ToolUseBlock:
    name: str
    input: dict
    id: str = "tu_1"
    type: str = "tool_use"


@dataclass
class _WSItem:
    url: str
    title: str = ""
    type: str = "web_search_result"


@dataclass
class _WSResultBlock:
    content: list
    type: str = "web_search_tool_result"


@dataclass
class _FakeResp:
    content: list
    model: str
    usage: FakeUsage
    stop_reason: str = "end_turn"


def resp_texto(texto: str, usage: FakeUsage, model: str = "fake", *, citas: list[dict] | None = None) -> _FakeResp:
    cites = [_Cita(url=c["url"], cited_text=c.get("cited_text", "")) for c in (citas or [])]
    return _FakeResp(content=[_TextBlock(texto, citations=cites)], model=model, usage=usage, stop_reason="end_turn")


def resp_tool(nombre: str, entrada: dict, usage: FakeUsage, *, urls: list[str] | None = None,
              model: str = "fake", stop_reason: str = "tool_use") -> _FakeResp:
    """Respuesta que EMITE el tool `nombre` (stop_reason tool_use), opcionalmente con URLs de búsqueda.
    `stop_reason="max_tokens"` simula un tool_use truncado (input parcial)."""
    content: list = []
    if urls:
        content.append(_WSResultBlock(content=[_WSItem(url=u) for u in urls]))
    content.append(_ToolUseBlock(name=nombre, input=entrada))
    return _FakeResp(content=content, model=model, usage=usage, stop_reason=stop_reason)


def resp_sin_emitir(usage: FakeUsage, *, urls: list[str] | None = None, model: str = "fake",
                    stop_reason: str = "end_turn") -> _FakeResp:
    """Respuesta que NO emite el tool (para probar el nudge / pause_turn)."""
    content: list = []
    if urls:
        content.append(_WSResultBlock(content=[_WSItem(url=u) for u in urls]))
    content.append(_TextBlock("..."))
    return _FakeResp(content=content, model=model, usage=usage, stop_reason=stop_reason)


class ScriptedLLM:
    """Fake de `anthropic.Anthropic` para tests sin API. Se le pasa una cola de respuestas; cada una es
    un `_FakeResp` (usar `resp_tool`/`resp_texto`/`resp_sin_emitir`) o un `(texto, FakeUsage)` (atajo texto).
    Cada `messages.create(...)` devuelve la siguiente y registra los kwargs en `.llamadas`."""

    def __init__(self, respuestas: list):
        self._q = list(respuestas)
        self.llamadas: list[dict] = []

    @property
    def messages(self):  # noqa: D401 — imita client.messages
        return self

    def create(self, **kwargs) -> _FakeResp:
        self.llamadas.append(kwargs)
        if not self._q:
            raise AssertionError("ScriptedLLM sin respuestas en cola")
        item = self._q.pop(0)
        if isinstance(item, _FakeResp):
            return item
        texto, usage = item                      # atajo (texto, usage)
        return _FakeResp(content=[_TextBlock(texto)], model=kwargs.get("model", "fake"), usage=usage)
