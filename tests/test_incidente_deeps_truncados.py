"""Incidente 2026-12-21: deeps PAGOS que no dejaban resultado + PM que no veía todas las fichas.

Causa raíz (reproducida en el delta de NVMI): con Opus 5.5 a effort high, thinking + web_search cuentan contra
max_tokens=16384 → la emisión del dossier se truncaba → se descartaba → $ pagado sin resultado y sin rastro. Más los
agujeros que lo escondían (llm_calls sin ticker/stop_reason, la cola tiraba los motivos, el comité no persistía el
resultado por nombre) y los efectos colaterales (cola que re-pagaba deeps ya hechos por goteo, revalidación diaria
de fichas recién deepeadas, packet del PM que omitía toda ficha no VIGENTE)."""
from dataclasses import dataclass, field
from datetime import date
from types import SimpleNamespace

import backend.agentes.base as base
from backend.agentes.base import (MAX_TOKENS_PISO, Agente, FakeUsage, ScriptedLLM, con_ticker, resp_tool)
from backend.agentes.drenaje import drenar
from backend.agentes.ficha import backfill_desde_dossier
from backend.agentes.packet_pm import construir_packet, render_packet
from backend.agentes.poller import revalidaciones_a_encolar
from backend.agentes.research_queue import ResearchQueue
from ops.drenar_cola import cubierto_por_deep_posterior

TOOLS = [{"name": "emitir_dossier", "description": "x", "input_schema": {"type": "object"}}]


# --------------------------------------------------------------------------- transporte: streaming + piso


class _StreamCtx:
    def __init__(self, resp):
        self._resp = resp

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False

    def get_final_message(self):
        return self._resp


class _MessagesConStream:
    """Imita `client.messages` del SDK real: tiene `.stream` (y `.create`, que NO debe usarse)."""

    def __init__(self, respuestas):
        self._q = list(respuestas)
        self.stream_kwargs: list[dict] = []
        self.create_llamado = False

    def stream(self, **kw):
        self.stream_kwargs.append(kw)
        return _StreamCtx(self._q.pop(0))

    def create(self, **kw):  # pragma: no cover — si se llama, el test falla abajo
        self.create_llamado = True
        raise AssertionError("con cliente real debe usar streaming")


class _ClienteConStream:
    def __init__(self, respuestas):
        self.messages = _MessagesConStream(respuestas)


def test_cliente_real_usa_streaming_y_piso_de_max_tokens():
    cli = _ClienteConStream([resp_tool("emitir_dossier", {"ok": 1}, FakeUsage(100, 20000))])
    ag = Agente("analista", "v", "claude-opus-5-5", cliente=cli)
    out, _f, meta = ag.agentico(system="s", user="u", tools=TOOLS, emisor="emitir_dossier", max_tokens=16384)
    assert out == {"ok": 1}
    assert not cli.messages.create_llamado
    assert cli.messages.stream_kwargs[0]["max_tokens"] == MAX_TOKENS_PISO == 64000   # 16384 pedido → piso 64k
    assert meta.stop_reason == "tool_use" and meta.sin_resultado is False


def test_scripted_sigue_por_create_y_tambien_recibe_el_piso():
    sc = ScriptedLLM([resp_tool("emitir_dossier", {"ok": 1}, FakeUsage(1, 1))])
    Agente("pm", "v", "claude-opus-5-5", cliente=sc).agentico(system="s", user="u", tools=TOOLS,
                                                              emisor="emitir_dossier", max_tokens=4096)
    assert sc.llamadas[0]["max_tokens"] == 64000


def test_emision_truncada_queda_marcada_sin_resultado_con_stop_reason():
    sc = ScriptedLLM([resp_tool("emitir_dossier", {"parcial": 1}, FakeUsage(7000, 64000), stop_reason="max_tokens")])
    out, _f, meta = Agente("analista", "v", "claude-opus-5-5", cliente=sc).agentico(
        system="s", user="u", tools=TOOLS, emisor="emitir_dossier")
    assert out is None
    assert meta.stop_reason == "max_tokens" and meta.sin_resultado is True


def test_llm_calls_registra_ticker_y_stop_reason(monkeypatch):
    agregados = []

    class _S:
        def add(self, obj):
            agregados.append(obj)

    class _Scope:
        def __enter__(self):
            return _S()

        def __exit__(self, *a):
            return False

    import backend.database as db
    monkeypatch.setattr(db, "session_scope", lambda: _Scope())
    from backend.agentes.schemas import AgentMeta
    with con_ticker("nvmi"):
        base._persistir_costo(AgentMeta(agent="analista", prompt_version="v", model="m", cost_usd=0.6,
                                        stop_reason="max_tokens", sin_resultado=True))
    base._persistir_costo(AgentMeta(agent="pm", prompt_version="v", model="m"))   # fuera del contexto
    assert agregados[0].ticker_o_sector == "NVMI" and agregados[0].stop_reason == "max_tokens"
    assert agregados[0].metadata_json.get("sin_resultado") is True
    assert agregados[1].ticker_o_sector is None


# --------------------------------------------------------------------------- cola: motivos + cubiertos


def test_drenar_persiste_veredicto_motivos_y_modo(tmp_path):
    q = ResearchQueue(tmp_path / "q.json")
    q.encolar("BWXT", origen="PM")
    q.encolar("NVMI", origen="PM")

    def _deep(tk, *, ciego):
        if tk == "BWXT":
            return {"estado_ficha": "ROTA", "zona": None, "costo": 0.8, "veredicto": "fail", "modo": "delta",
                    "motivos": ["claim central contradice XBRL"]}
        return {"estado_ficha": None, "zona": None, "costo": 0.6, "veredicto": "sin_dossier", "modo": "delta",
                "stop_reason": "max_tokens"}

    drenar(q, deep_fn=_deep, presupuesto_disponible=10.0, costo_estimado=1.0)
    res = {r.ticker: r.resultado for r in ResearchQueue(tmp_path / "q.json")._reqs}
    assert res["BWXT"] == {"estado_ficha": "ROTA", "veredicto": "fail", "modo": "delta",
                           "motivos": ["claim central contradice XBRL"]}
    assert res["NVMI"]["veredicto"] == "sin_dossier" and res["NVMI"]["stop_reason"] == "max_tokens"


def test_drenar_cierra_a_cero_lo_cubierto_por_un_deep_posterior(tmp_path):
    q = ResearchQueue(tmp_path / "q.json")
    q.encolar("IREN", origen="PM")
    q.encolar("KLIC", origen="PM")
    corridos = []

    def _deep(tk, *, ciego):
        corridos.append(tk)
        return {"estado_ficha": "VIGENTE", "zona": "MANTENER", "costo": 1.0, "veredicto": "pass"}

    res = drenar(q, deep_fn=_deep, presupuesto_disponible=10.0, costo_estimado=1.0,
                 cubierto_fn=lambda req: "deep por goteo" if req.ticker == "IREN" else None)
    assert corridos == ["KLIC"]                                    # IREN NO se re-paga
    iren = next(r for r in ResearchQueue(tmp_path / "q.json")._reqs if r.ticker == "IREN")
    assert iren.estado == "HECHO" and iren.costo_usd == 0.0 and iren.resultado == {"cubierto_por": "deep por goteo"}
    assert any(s["ticker"] == "IREN" for s in res.saltados)


def test_cubierto_por_deep_posterior_regla_estricta():
    f = SimpleNamespace(fecha_deep="2026-12-21", estado="EN_REVISION")
    req = lambda creado, ciego=False: SimpleNamespace(ticker="iren", creado=creado,  # noqa: E731
                                                      ciego_a_ficha_previa=ciego)
    assert cubierto_por_deep_posterior(req("2026-12-14T20:42:27+00:00"), {"IREN": f})          # deep posterior
    lejos = date(2027, 1, 15)                         # fuera de la ventana de deep fresco (regla aparte, test propio)
    assert cubierto_por_deep_posterior(req("2026-12-21T13:49:07+00:00"), {"IREN": f}, hoy=lejos) is None  # mismo día
    assert cubierto_por_deep_posterior(req("2026-12-14T20:42:27+00:00", ciego=True), {"IREN": f}) is None
    assert cubierto_por_deep_posterior(req("2026-12-14T00:00:00+00:00"), {}) is None           # sin ficha


# --------------------------------------------------------------------------- revalidación: no re-encolar lo fresco


def test_revalidacion_no_reencola_fichas_con_deep_reciente():
    fresca = SimpleNamespace(estado="EN_REVISION", fecha_deep="2026-12-21", clase_d4="satelite", latido=None)
    vieja = SimpleNamespace(estado="EN_REVISION", fecha_deep="2026-12-01", clase_d4="satelite", latido=None)
    sin_fecha = SimpleNamespace(estado="EN_REVISION", fecha_deep=None, clase_d4="satelite", latido=None)
    out = revalidaciones_a_encolar({"OSCR": fresca, "VST": vieja, "MTZ": sin_fecha}, posiciones=set(), cap=5,
                                   hoy=date(2026, 12, 22))
    assert "OSCR" not in out and set(out) == {"VST", "MTZ"}


# --------------------------------------------------------------------------- packet: el PM ve TODA ficha


@dataclass
class _Inv:
    analyst_classification: str | None


@dataclass
class _E:
    nombre: str
    metrica_terminal: float
    multiplo_salida: float
    anios: float
    prob: float


@dataclass
class _Fals:
    afirmacion: str
    fecha_limite: str
    tipo: str = "BLANDO"


@dataclass
class _Dossier:
    invertibilidad: _Inv
    escenarios: list
    falsador_principal: _Fals
    falsadores_secundarios: list = field(default_factory=list)


_ESC = [dict(nombre="bear", metrica_terminal=100e6, multiplo_salida=8, anios=4, prob=0.25),
        dict(nombre="base", metrica_terminal=300e6, multiplo_salida=12, anios=4, prob=0.5),
        dict(nombre="bull", metrica_terminal=600e6, multiplo_salida=15, anios=4, prob=0.25)]


def _ficha(tk, precio, *, clase="satelite", **kw):
    d = _Dossier(_Inv(clase), [_E(**e) for e in _ESC], _Fals("no logra el contrato", "2027-06-30"))
    return backfill_desde_dossier(tk, d, deuda_neta=0.0, acciones=100e6, precio=precio, **kw)


def test_packet_muestra_toda_ficha_con_su_motivo():
    vigente = _ficha("POWL", 60.0)                                                     # VIGENTE fuera de zona → radar
    conflicted = _ficha("IREN", 14.0, datos_conflicted=True,
                        motivos_datos=["conteo de acciones no reconciliado (¿dual-class?)"])  # EN_REVISION
    sin_clase = _ficha("SHMD", 5.0, clase=None)                                         # clase ausente → EN_REVISION
    rota = _ficha("BWXT", 60.0)
    rota.estado = "ROTA"
    legacy = _ficha("NRG", 60.0)
    legacy.estado, legacy.datos_conflicted, legacy.motivos_revision = "EN_REVISION", True, []   # ficha vieja
    fichas = {f.ticker: f for f in (vigente, conflicted, sin_clase, rota, legacy)}
    pack = construir_packet(fichas=fichas, posiciones={}, caja_pct=1.0, equity=100000.0, as_of=date(2026, 12, 21))
    txt = render_packet(pack)
    for tk in fichas:                                                                   # NINGUNA se cae
        assert tk in txt, tk
    nc = {r.ticker: r for r in pack.fichas_no_comprables}
    assert set(nc) == {"IREN", "SHMD", "BWXT", "NRG"}
    assert any("dual-class" in m for m in nc["IREN"].motivos_revision)
    assert any("clase de invertibilidad AUSENTE" in m for m in nc["SHMD"].motivos_revision)
    assert any("ROTA" in m for m in nc["BWXT"].motivos_revision)
    assert any("motivo no registrado" in m for m in nc["NRG"].motivos_revision)      # lo dice, no calla
    assert "FICHAS NO COMPRABLES HOY" in txt and "⛔ motivo:" in txt
    assert not any(d["ticker"] in fichas for d in pack.dossiers_sin_ficha)


def test_registro_por_nombre_del_comite_es_append_only(tmp_path):
    from backend.agentes.orquestador import registrar_resultado_nombre
    p = tmp_path / "corridas" / "comite_por_nombre.jsonl"
    registrar_resultado_nombre(p, {"ticker": "NVMI", "resultado": "sin_dossier", "stop_reason": "max_tokens"})
    registrar_resultado_nombre(p, {"ticker": "SYM", "resultado": "actualizado", "veredicto": "pass"})
    registrar_resultado_nombre(None, {"ticker": "X"})                                  # None → no-op
    import json
    filas = [json.loads(x) for x in p.read_text().splitlines()]
    assert [f["ticker"] for f in filas] == ["NVMI", "SYM"] and filas[0]["stop_reason"] == "max_tokens"
    assert all("ts" in f for f in filas)


# =========================================================================== deeps por GOTEO (operador 2026-12-21)

import json as _json  # noqa: E402

import backend.agentes.goteo as gt  # noqa: E402


def test_deeps_via_default_goteo_y_api_explicito():
    assert gt.deeps_via({}) == "goteo"
    assert gt.deeps_via({"deeps_via": "API"}) == "api"
    assert gt.deeps_via({"deeps_via": "cualquiera"}) == "goteo"      # valor raro → no gastar API


def test_goteo_selecciona_por_prioridad_y_cierra_cubiertos(tmp_path):
    q = ResearchQueue(tmp_path / "q.json")
    q.encolar("IREN", origen="PM", prioridad="P2")
    q.encolar("KLIC", origen="PM", prioridad="P2")
    q.encolar("MP", origen="OPERADOR", prioridad="P0")
    q.encolar("TMDX", origen="PM", prioridad="P2")
    for r in q._reqs:                                   # IREN pedido antes de su deep por goteo
        if r.ticker == "IREN":
            r.creado = "2026-12-14T00:00:00+00:00"
    fichas = {"IREN": SimpleNamespace(fecha_deep="2026-12-21", estado="EN_REVISION")}
    elegidos = gt.seleccionar(q, fichas, max_n=2)
    assert [r.ticker for r in elegidos] == ["MP", "KLIC"]            # P0 primero, después FIFO; IREN cerrado
    iren = next(r for r in q._reqs if r.ticker == "IREN")
    assert iren.estado == "HECHO" and "cubierto_por" in iren.resultado


def test_goteo_prepara_carpeta_retomable_y_ciega(tmp_path):
    q = ResearchQueue(tmp_path / "q.json")
    req = q.encolar("KLIC", origen="PM", motivo="HIPÓTESIS SECRETA DEL PM")
    llamadas = []
    cap = lambda tk, hoy=None: (llamadas.append(tk) or ("sys", f"Empresa a analizar: {tk}"))  # noqa: E731
    out = gt.preparar(req, capturar=cap)
    d = gt.carpeta_de(req)
    assert (d / "input_t1.md").read_text() == "Empresa a analizar: KLIC"
    assert "properties" in _json.loads((d / "schema_dossier.json").read_text())
    pedido = (d / "_pedido.json").read_text()
    assert "HIPÓTESIS SECRETA" not in pedido and "KLIC" in pedido            # pedido CIEGO
    assert out["progreso"]["memo.md"] is False
    (d / "memo.md").write_text("memo a medias")
    out2 = gt.preparar(req, capturar=cap)                                    # retoma: no pisa ni re-captura
    assert llamadas == ["KLIC"] and out2["progreso"]["memo.md"] is True
    assert (d / "memo.md").read_text() == "memo a medias"


def test_goteo_cerrar_pedidos_del_ticker(tmp_path):
    q = ResearchQueue(tmp_path / "q.json")
    q.encolar("KLIC", origen="PM")
    q.encolar("MP", origen="PM")
    ids = gt.cerrar_pedidos(q, "klic", {"veredicto": "pass", "zona": "COMPRA"})
    assert len(ids) == 1 and [r.ticker for r in q.pendientes()] == ["MP"]
    klic = next(r for r in q._reqs if r.ticker == "KLIC")
    assert klic.estado == "HECHO" and klic.costo_usd == 0.0 and klic.resultado["modo"] == "goteo"


def test_goteo_despierta_al_pm_por_compra_o_tenencia():
    lat = lambda z: SimpleNamespace(zona=z)  # noqa: E731
    fichas = {"KLIC": SimpleNamespace(estado="VIGENTE", latido=lat("COMPRA")),
              "MP": SimpleNamespace(estado="VIGENTE", latido=lat("MANTENER")),
              "ERO": SimpleNamespace(estado="EN_REVISION", latido=lat("RECORTE"))}
    r = gt.razones_despertar_goteo(["KLIC", "MP", "ERO", "NOEXISTE"], fichas, tenencias={"ERO"})
    assert any("KLIC" in x and "COMPRA" in x for x in r) and any("tenencia ERO" in x for x in r)
    assert len(r) == 2                                               # MP (MANTENER, no tenencia) no despierta
    assert gt.razones_despertar_goteo(["MP"], fichas, tenencias=set()) == []


def test_agendar_goteo_una_por_dia_y_solo_con_pendientes(tmp_path):
    from datetime import datetime, timezone
    q = ResearchQueue(tmp_path / "q.json")
    llamadas = []
    fn = lambda prompt, cuando, id_=None: llamadas.append((prompt, id_))  # noqa: E731
    ahora = datetime(2026, 12, 21, 21, 50, tzinfo=timezone.utc)
    vacia = lambda: []  # noqa: E731
    assert gt.agendar_goteo(q, ahora=ahora, agendar_fn=fn, agenda_fn=vacia) is None and not llamadas    # cola vacía
    q.encolar("KLIC", origen="PM")
    assert gt.agendar_goteo(q, ahora=ahora, agendar_fn=fn, agenda_fn=vacia) == "goteo_cola_2026-12-21T2151Z"
    assert llamadas == [("ops/prompts_programados/goteo_cola.md", "goteo_cola_2026-12-21T2151Z")]

    def _ya(prompt, cuando, id_=None):
        raise ValueError("ya hay una entrada activa")
    assert gt.agendar_goteo(q, ahora=ahora, agendar_fn=_ya, agenda_fn=vacia) is None                    # no duplica


def test_prompt_de_goteo_es_agendable():
    from pathlib import Path
    import ops.claude_programado as cp
    p = Path(gt.REPO) / gt.PROMPT_GOTEO
    assert p.is_file() and p.parent.resolve() == cp.PROMPTS_DIR.resolve()


def test_comite_en_modo_goteo_encola_y_no_analiza(tmp_path):
    from tests.test_orquestador import HOY, _Analista, _sen, _orq
    from backend.agentes.orquestador import LedgerPresupuesto
    an = _Analista(cost=0.6)
    orq = _orq(LedgerPresupuesto(sobre_semanal=0.0, reserva_eventos_pct=0.0), analista=an)   # sobre 0 = modo corte
    encolados = []
    orq.encolar_fn = lambda tk, motivo: encolados.append(tk)
    r = orq.correr_semana([("OKLO", _sen(), "h"), ("NNE", _sen(), "h")], hoy=HOY)
    assert an.llamadas == 0                                          # NADA por la API
    assert sorted(encolados) == ["NNE", "OKLO"]                      # el corte de presupuesto no aplica al goteo
    assert {d.accion for d in r.decisiones} == {"encolado_goteo"}


def test_ingesta_real_cierra_el_pedido_de_la_cola(monkeypatch, tmp_path):
    import ops.ingestar_dossier as ing
    q = ResearchQueue()                                              # default aislado a tmp por el conftest
    q.encolar("OKLO", origen="PM")
    import backend.agentes.ficha_store as fs
    monkeypatch.setattr(fs, "escribir_ficha_desde_dossier", lambda *a, **k: None)
    res = {"ticker": "OKLO", "veredicto": "fail", "motivos": ["x"], "estado_ficha": "ROTA", "zona": None}
    ids = ing._cerrar_en_cola("OKLO", res)
    q2 = ResearchQueue()
    assert ids and not q2.pendientes()
    assert q2._reqs[0].resultado == {"veredicto": "fail", "estado_ficha": "ROTA", "motivos": ["x"], "modo": "goteo"}


def test_repedido_despues_del_deep_no_queda_cubierto(tmp_path):
    # bug 2026-12-21: el PM re-pide IREN HOY tras leer la ficha del deep de hoy; el pedido consolidado era del 12-14.
    q = ResearchQueue(tmp_path / "q.json")
    q.encolar("IREN", origen="PM")
    req = q._reqs[0]
    req.creado = "2026-12-14T00:00:00+00:00"
    f = SimpleNamespace(fecha_deep="2026-12-18", estado="EN_REVISION")
    assert cubierto_por_deep_posterior(req, {"IREN": f})                 # sin re-pedido: el deep lo cubre
    q.encolar("IREN", origen="PM")                                       # re-pedido (consolida, actualiza la fecha)
    req = ResearchQueue(tmp_path / "q.json")._reqs[0]
    assert req.ultimo_pedido and cubierto_por_deep_posterior(req, {"IREN": f}, hoy=date(2027, 1, 15)) is None


def test_deep_fresco_no_se_repite_salvo_pedido_del_operador(tmp_path):
    # operador 2026-12-21 ("si a IREN ya le hicimos deep, ¿por qué iría a la cola?"): un deep de < 7 días no se repite
    # aunque el PM lo re-pida; solo un pedido explícito del OPERADOR lo fuerza.
    from datetime import date as _date
    q = ResearchQueue(tmp_path / "q.json")
    q.encolar("IREN", origen="PM")
    q.encolar("IREN", origen="PM")                       # re-pedido hoy
    req = q._reqs[0]
    f = SimpleNamespace(fecha_deep="2026-12-21", estado="EN_REVISION")
    m = cubierto_por_deep_posterior(req, {"IREN": f}, hoy=_date(2026, 12, 21))
    assert m and "deep fresco" in m
    assert cubierto_por_deep_posterior(req, {"IREN": f}, hoy=_date(2026, 12, 29)) is None   # ≥7 días → corre
    q.encolar("IREN", origen="OPERADOR")
    assert cubierto_por_deep_posterior(q._reqs[0], {"IREN": f}, hoy=_date(2026, 12, 21)) is None


# ── RETOMA SOLA por cupo (operador 2026-12-21: "a las horas que se renueva, que corran de vuelta sin que yo escriba")

def _q_con(tmp_path, *tickers):
    q = ResearchQueue(tmp_path / "q.json")
    for tk in tickers:
        q.encolar(tk, origen="PM")
    return q


def test_corte_por_cupo_lee_el_stream_real():
    import json as _j
    from datetime import datetime, timezone

    from ops.claude_programado import corte_por_cupo
    rl = {"type": "rate_limit_event", "rate_limit_info": {"status": "rejected", "resetsAt": 1797831000,
                                                          "rateLimitType": "five_hour"}}
    res = {"type": "result", "is_error": True, "api_error_status": 429, "api_error": "usage_limit_reached",
           "result": "You've hit your 5-hour limit · resets 5:30am (UTC) · out of usage credits"}
    cortado, reset = corte_por_cupo([_j.dumps(rl), _j.dumps(res)])
    assert cortado and reset == datetime(2026, 12, 21, 5, 30, tzinfo=timezone.utc)
    # una advertencia "rejected" de la ventana semanal con overage permitido NO es un corte (la corrida siguió bien)
    ok = {"type": "result", "is_error": False, "result": "OK"}
    sem = {"type": "rate_limit_event", "rate_limit_info": {"status": "rejected", "resetsAt": 1797811200,
                                                           "rateLimitType": "seven_day", "overageStatus": "allowed"}}
    assert corte_por_cupo([_j.dumps(sem), _j.dumps(ok)]) == (False, None)
    # el prompt del goteo menciona "usage limit": no cuenta como corte
    assert corte_por_cupo(['{"type":"user","text":"si aparece (429/\\"usage limit\\") no reintentes"}', _j.dumps(ok)])[0] is False


def test_tras_corrida_retoma_al_renovarse_el_cupo(tmp_path):
    from datetime import datetime, timezone
    q = _q_con(tmp_path, "KLIC", "AAOI")
    llam = []
    fn = lambda prompt, cuando, id_=None: llam.append((cuando, id_))  # noqa: E731
    ahora = datetime(2026, 12, 21, 1, 40, tzinfo=timezone.utc)
    reset = datetime(2026, 12, 21, 5, 30, tzinfo=timezone.utc)
    gid, motivo = gt.tras_corrida(ok=False, corte_cupo=True, reset_at=reset, antes=gt.pendientes_ids(q), queue=q,
                                  ahora=ahora, agendar_fn=fn, agenda_fn=lambda: [])
    assert llam[0][0] == datetime(2026, 12, 21, 5, 40, tzinfo=timezone.utc) and gid == "goteo_cola_2026-12-21T0540Z"
    assert "corte de cupo" in motivo
    llam.clear()                                             # sin hora informada → la ventana de 5h del plan
    gt.tras_corrida(ok=False, corte_cupo=True, reset_at=None, antes=None, queue=q, ahora=ahora, agendar_fn=fn,
                    agenda_fn=lambda: [])
    assert llam[0][0] == datetime(2026, 12, 21, 6, 50, tzinfo=timezone.utc)


def test_tras_corrida_sigue_si_avanzo_y_no_loopea_si_no(tmp_path):
    from datetime import datetime, timezone
    q = _q_con(tmp_path, "KLIC", "AAOI", "LITE", "COHR")
    antes = gt.pendientes_ids(q)
    llam = []
    fn = lambda prompt, cuando, id_=None: llam.append(cuando)  # noqa: E731
    ahora = datetime(2026, 12, 21, 12, 0, tzinfo=timezone.utc)
    kw = dict(queue=q, ahora=ahora, agendar_fn=fn, agenda_fn=lambda: [])
    assert gt.tras_corrida(ok=True, corte_cupo=False, reset_at=None, antes=antes, **kw)[0] is None   # nada se cerró
    q.marcar(sorted(antes)[0], "HECHO")
    gid, _ = gt.tras_corrida(ok=True, corte_cupo=False, reset_at=None, antes=antes, **kw)
    assert gid and llam == [datetime(2026, 12, 21, 12, 10, tzinfo=timezone.utc)]                    # siguiente tanda
    assert gt.tras_corrida(ok=False, corte_cupo=False, reset_at=None, antes=antes, **kw)[0] is None  # fallo ≠ cupo
    for r in list(q.pendientes()):
        q.marcar(r.id, "HECHO")
    assert gt.tras_corrida(ok=True, corte_cupo=True, reset_at=None, antes=antes, **kw) == (None, "cola vacía")


def test_no_duplica_si_ya_hay_un_goteo_activo(tmp_path):
    from datetime import datetime, timezone
    q = _q_con(tmp_path, "KLIC")
    llam = []
    fn = lambda prompt, cuando, id_=None: llam.append(id_)  # noqa: E731
    activo = [{"id": "goteo_cola_2026-12-21T0540Z", "prompt": gt.PROMPT_GOTEO, "estado": "pendiente"}]
    ahora = datetime(2026, 12, 21, 21, 50, tzinfo=timezone.utc)
    assert gt.agendar_goteo(q, ahora=ahora, agendar_fn=fn, agenda_fn=lambda: activo) is None and not llam
    terminado = [dict(activo[0], estado="ok")]
    assert gt.agendar_goteo(q, ahora=ahora, agendar_fn=fn, agenda_fn=lambda: terminado) == "goteo_cola_2026-12-21T2151Z"


def test_circuito_completo_corte_de_cupo_reagenda_solo(tmp_path, monkeypatch):
    """De punta a punta con `main` REAL: el tick lanza el goteo (entrada 'lanzado') → claude se corta por cupo → la
    entrada queda 'fallo' y aparece UNA entrada nueva pendiente a la renovación + 10'. (Revisión 2026-12-21: con la
    continuación ANTES del cierre de la entrada propia, el anti-duplicado veía la corrida en curso y no agendaba.)"""
    import json as _j
    from datetime import datetime, timezone
    from types import SimpleNamespace

    from backend import consola
    from backend.agentes import research_queue as rq
    from ops import claude_programado as cp

    repo = tmp_path
    (repo / "ops" / "prompts_programados").mkdir(parents=True)
    (repo / "ops" / "prompts_programados" / "goteo_cola.md").write_text("prompt de goteo")
    monkeypatch.setattr(cp, "REPO", repo)
    monkeypatch.setattr(cp, "LOG_DIR", repo / "data" / "logs")
    monkeypatch.setattr(cp, "AGENDA_DIR", repo / "data" / "agenda")
    monkeypatch.setattr(cp, "PROMPTS_DIR", repo / "ops" / "prompts_programados")
    (repo / "data" / "agenda").mkdir(parents=True)
    monkeypatch.chdir(repo)
    monkeypatch.setattr(cp, "_asegurar_home", lambda: None)
    monkeypatch.setattr(cp, "construir_argv", lambda prompt, effort: ["claude-falso"])
    monkeypatch.setattr(consola, "_jail_preflight", lambda: None)
    monkeypatch.setattr(consola, "_build_child_env", lambda: {})
    q = ResearchQueue(tmp_path / "q.json")
    for tk in ("KLIC", "AAOI", "LITE", "COHR"):
        q.encolar(tk, origen="PM")
    monkeypatch.setattr(rq, "ResearchQueue", lambda *a, **k: q)
    ahora = datetime(2026, 12, 21, 1, 40, tzinfo=timezone.utc)
    monkeypatch.setattr(cp, "_ahora", lambda: ahora)
    import backend.agentes.goteo as _gt
    _dt = _gt.datetime

    class _Fijo(_dt):
        @classmethod
        def now(cls, tz=None):
            return ahora
    monkeypatch.setattr(_gt, "datetime", _Fijo)
    cp._guardar_agenda([{"id": "goteo_cola_2026-12-21T0025Z", "prompt": "ops/prompts_programados/goteo_cola.md",
                         "cuando": "2026-12-21T00:25:00+00:00", "estado": "lanzado"}])
    corte = [_j.dumps({"type": "rate_limit_event", "rate_limit_info": {"status": "rejected", "resetsAt": 1797811200,
                                                                       "rateLimitType": "seven_day"}}),
             _j.dumps({"type": "rate_limit_event", "rate_limit_info": {"status": "rejected", "resetsAt": 1797831000,
                                                                       "rateLimitType": "five_hour"}}),
             _j.dumps({"type": "result", "is_error": True, "api_error": "usage_limit_reached",
                       "result": "You've hit your 5-hour limit · resets 5:30am (UTC) · out of usage credits"})]

    def _run(cmd, cwd, env, stdout, stderr, timeout):  # noqa: ARG001 — firma de subprocess.run
        stdout.write("\n".join(corte) + "\n")
        return SimpleNamespace(returncode=1)
    monkeypatch.setattr(cp.subprocess, "run", _run)
    rc = cp.main([str(repo / "ops" / "prompts_programados" / "goteo_cola.md"), "--sin-mail",
                  "--agenda-id", "goteo_cola_2026-12-21T0025Z"])
    ag = cp.cargar_agenda()
    assert rc == 1
    assert [e["estado"] for e in ag] == ["fallo", "pendiente"]
    assert ag[1]["cuando"] == "2026-12-21T05:40:00+00:00"            # la ventana de 5h que cortó (no la semanal) + 10'
    assert ag[1]["prompt"] == "ops/prompts_programados/goteo_cola.md"


def test_el_goteo_no_despierta_al_pm_lo_hace_el_ciclo_diario(tmp_path):
    """Operador 2026-12-21: "no vayamos al PM al final de cada tanda". El prompt del goteo ya no lo despierta; el ciclo
    diario junta los deeps del goteo cerrados en las últimas 72h con el criterio de siempre (COMPRA o tenencia)."""
    from datetime import datetime, timedelta, timezone
    from pathlib import Path
    from types import SimpleNamespace as NS
    txt = Path(gt.REPO / gt.PROMPT_GOTEO).read_text()
    assert "NO despiertes al PM" in txt and "goteo_cola despertar TK1" not in txt
    q = ResearchQueue(tmp_path / "q.json")
    for tk in ("ICHR", "MKSI", "ERO", "LMND"):
        q.encolar(tk, origen="PM")
    for tk in ("ICHR", "MKSI", "ERO"):
        gt.cerrar_pedidos(q, tk, {"estado_ficha": "VIGENTE"})
    viejo = next(r for r in q._reqs if r.ticker == "MKSI")
    viejo.terminado = (datetime.now(timezone.utc) - timedelta(hours=80)).isoformat()      # fuera de la ventana
    fichas = {"ICHR": NS(estado="VIGENTE", latido=NS(zona="COMPRA")),
              "MKSI": NS(estado="VIGENTE", latido=NS(zona="COMPRA")),
              "ERO": NS(estado="VIGENTE", latido=NS(zona="RECORTE")),
              "LMND": NS(estado="VIGENTE", latido=NS(zona="COMPRA"))}                      # pedido sin cerrar
    m = gt.motivos_deeps_recientes(fichas=fichas, tenencias={"ERO"}, queue=q)
    assert any("ICHR" in x and "COMPRA" in x for x in m) and any("tenencia ERO" in x for x in m)
    assert not any("MKSI" in x or "LMND" in x for x in m)


def test_deeps_anteriores_al_ultimo_pm_no_despiertan(tmp_path):
    import json as _j
    from datetime import datetime, timedelta, timezone
    from types import SimpleNamespace as NS
    q = ResearchQueue(tmp_path / "q.json")
    q.encolar("ICHR", origen="PM")
    gt.cerrar_pedidos(q, "ICHR", {"estado_ficha": "VIGENTE"})
    fichas = {"ICHR": NS(estado="VIGENTE", latido=NS(zona="COMPRA"))}
    led = tmp_path / "ledger.jsonl"
    pm_ts = datetime.now(timezone.utc) + timedelta(minutes=5)          # el PM corrió DESPUÉS del deep
    led.write_text(_j.dumps({"tipo": "decision", "ts": "2026-01-01T00:00:00Z"}) + "\n"
                   + _j.dumps({"tipo": "cartera", "ts": pm_ts.isoformat()}) + "\n")
    assert gt.ultimo_pm(led) == pm_ts
    assert gt.motivos_deeps_recientes(fichas=fichas, tenencias=set(), queue=q, desde=gt.ultimo_pm(led)) == []
    assert gt.motivos_deeps_recientes(fichas=fichas, tenencias=set(), queue=q,
                                      desde=pm_ts - timedelta(hours=1)) != []
