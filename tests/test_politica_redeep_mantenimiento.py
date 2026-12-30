"""Operador 2026-12-23: "que haya reglas que te hagan hacer cosas para que no me tengas que preguntar… los redeeps ya
habíamos dicho que no". Tres piezas: (1) política de re-deeps de la cola, (2) mantenimiento de fichas EN_REVISION sin
deep (herramientas + guardas), (3) H8: la memoria del PM no pierde sus rechazos (caso ICHR 22/23-12). Sin red."""
import json
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace as NS

import pytest

import backend.agentes.goteo as gt
from backend.agentes import mantenimiento_fichas as mf
from backend.agentes.drenaje import drenar
from backend.agentes.ficha import backfill_desde_dossier
from backend.agentes.ficha_store import StoreFichas
from backend.agentes.ledger_decisiones import LedgerDecisiones, _extracto_ticker
from backend.agentes.packet_pm import construir_packet, render_packet
from backend.agentes.politica_redeep import (DIAS_TESIS_VIEJA, depurar, es_motivo_de_evento, motivo_de_deep,
                                             pedidos_recientes)
from backend.agentes.poller import pollear
from backend.agentes.research_queue import ResearchQueue
from backend.agentes.schemas import Falsador, PMAccion

HOY = date(2026, 12, 23)
MOTIVO_POLLER = "filing 8-K 5.02 del 2026-12-22 (REVISION) posterior a la tesis → revalidar"
MOTIVO_DATO = "conteo de acciones no reconciliado: market_cap/precio implica 360.2M vs 300.6M del conteo (17%)"


def _req(tk="ICHR", origen=("PM",), ciego=False):
    return NS(ticker=tk, origen=list(origen), ciego_a_ficha_previa=ciego)


def _f(estado="VIGENTE", fecha_deep="2026-12-18", motivos=(), legacy=False):
    return NS(estado=estado, fecha_deep=fecha_deep, motivos_revision=list(motivos), contexto_sectorial_legacy=legacy)


# ------------------------------------------------------------------ (1) política de re-deeps


@pytest.mark.parametrize("req,ficha,pasa", [
    (_req(origen=("OPERADOR",)), _f(), True),                                 # el operador siempre puede
    (_req(ciego=True), _f(), True),                                           # deep en frío
    (_req(), None, True),                                                     # nombre nuevo
    (_req(), _f(fecha_deep=None), True),                                      # ficha sin deep registrado
    (_req(), _f(legacy=True), True),                                          # plantilla vieja
    (_req(), _f(fecha_deep=(HOY - timedelta(days=DIAS_TESIS_VIEJA)).isoformat()), True),   # tesis vieja
    (_req(origen=("TTL",)), _f(), True),                                      # extranjera por tiempo
    (_req(), _f(estado="ROTA"), True),
    (_req(), _f(estado="EN_REVISION", motivos=[MOTIVO_POLLER]), True),        # EVENTO posterior a la tesis
    (_req(), _f(), False),                        # CASO ICHR 23-12: VIGENTE, deep del 18-12, sin dato nuevo
    (_req(origen=("REVALIDACION",)), _f(), False),                            # ya liberada por el mantenimiento
    (_req(origen=("COMITE",)), _f(), False),
    (_req(origen=("REVALIDACION",)), _f(estado="EN_REVISION", motivos=[MOTIVO_DATO]), False),   # DATO → el dato
])
def test_motivo_de_deep(req, ficha, pasa):
    ok, motivo = motivo_de_deep(req, ficha, hoy=HOY)
    assert ok is pasa, motivo
    assert motivo


def test_las_marcas_de_evento_salen_de_los_escritores_reales():
    """Si cambia el texto de un detector de eventos, la política dejaría de reconocerlo → este test lo caza."""
    @dataclass
    class _Ficha:
        ticker: str
        estado: str
        conocido_hasta: str
        fecha_deep: str = ""
        motivos_revision: list = field(default_factory=list)
        latido: object = None

    class _FF:
        def __init__(self, tipo, items, fecha):
            self.tipo, self.items, self.fecha, self.accession_number = tipo, items, fecha, "a"

    fichas = {"MTZ": _Ficha("MTZ", "VIGENTE", "2026-10-29", "2026-12-21")}
    pollear(fichas, filings_fn=lambda tk: [_FF("8-K", "5.02", "2026-12-22")])
    assert fichas["MTZ"].estado == "EN_REVISION"
    assert es_motivo_de_evento(fichas["MTZ"].motivos_revision[-1])
    src = Path("ops/ciclo_diario.py").read_text(encoding="utf-8")
    for texto in ("evaluador de eventos: lead material → revalidar", "caída de precio — ",
                  "caída fuerte sin verificar"):
        assert texto in src, texto                      # el escritor sigue produciendo la marca
        assert es_motivo_de_evento(texto)
    # 28-12: el monitor de noticias escribe "noticia material (<categoría>, <fecha>): <titular>"
    assert 'f"noticia material (' in Path("backend/agentes/noticias_monitor.py").read_text(encoding="utf-8")
    assert es_motivo_de_evento("noticia material (negativo, 2026-12-25): SBS Law joins Carrier investigation")
    assert not es_motivo_de_evento(MOTIVO_DATO)


def test_seleccionar_descarta_el_redeep_del_pm_y_corre_lo_demas(tmp_path):
    q = ResearchQueue(tmp_path / "q.json")
    q.encolar("ICHR", origen="PM", prioridad="P2", motivo="re-deep tras el 4T26")
    q.encolar("MP", origen="OPERADOR", prioridad="P2")
    q.encolar("DLO", origen="PM", prioridad="P2")
    hace10 = (date.today() - timedelta(days=10)).isoformat()      # fuera del "deep fresco" de 7 días de la cola
    fichas = {"ICHR": _f(fecha_deep=hace10), "MP": _f(fecha_deep=hace10)}
    elegidos = gt.seleccionar(q, fichas, max_n=3)
    assert [r.ticker for r in elegidos] == ["MP", "DLO"]
    ichr = next(r for r in q._reqs if r.ticker == "ICHR")
    assert ichr.estado == "DESCARTADO" and ichr.costo_usd == 0.0
    assert "sin dato nuevo" in ichr.resultado["sin_motivo_de_deep"]


def test_drenaje_api_aplica_la_misma_politica(tmp_path):
    q = ResearchQueue(tmp_path / "q.json")
    q.encolar("ICHR", origen="PM", prioridad="P2")
    corridos = []
    res = drenar(q, deep_fn=lambda tk, ciego: corridos.append(tk) or {"costo": 0.0}, presupuesto_disponible=10,
                 fichas_politica={"ICHR": _f(fecha_deep=date.today().isoformat())})
    assert corridos == [] and q._reqs[0].estado == "DESCARTADO"
    assert any("sin motivo de deep" in s["motivo"] for s in res.saltados)


def test_el_pm_ve_que_paso_con_sus_pedidos(tmp_path):
    q = ResearchQueue(tmp_path / "q.json")
    q.encolar("ICHR", origen="PM", prioridad="P2")
    depurar(q, {"ICHR": _f(fecha_deep=date.today().isoformat())})
    ped = pedidos_recientes(q)
    assert ped[0]["ticker"] == "ICHR" and ped[0]["estado"] == "DESCARTADO" and "sin dato nuevo" in ped[0]["detalle"]
    txt = render_packet(construir_packet(fichas={}, posiciones={}, caja_pct=1.0, equity=1e5, pedidos_deep=ped))
    assert "TUS PEDIDOS DE DEEP" in txt and "ICHR" in txt and "DESCARTADO" in txt


def test_agendar_goteo_forzado_por_mantenimiento_con_cola_vacia(tmp_path):
    q = ResearchQueue(tmp_path / "q.json")
    agendados = []
    kw = dict(agendar_fn=lambda p, c, id_: agendados.append(id_), agenda_fn=lambda: [])
    assert gt.agendar_goteo(q, **kw) is None                        # sin pedidos ni mantenimiento: nada
    assert gt.agendar_goteo(q, forzar=True, **kw) is not None and len(agendados) == 1


# ------------------------------------------------------------------ (2) mantenimiento de fichas


@dataclass
class _Inv:
    clase: str | None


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


def _ficha(tk, motivos, *, conflicted=False):
    d = _Dossier(_Inv("satelite"), [_E(**e) for e in _ESC], _Fals("no logra el contrato", "2027-06-30"))
    f = backfill_desde_dossier(tk, d, deuda_neta=0.0, acciones=100e6, precio=20.0)
    f.estado, f.motivos_revision, f.datos_conflicted, f.fecha_deep = "EN_REVISION", list(motivos), conflicted, "2026-12-20"
    return f


@pytest.fixture
def store(tmp_path):
    s = StoreFichas(tmp_path / "fichas.json")
    s.set(_ficha("MTZ", [MOTIVO_POLLER]))
    s.set(_ficha("TE", [MOTIVO_DATO], conflicted=True))
    s.guardar()
    return s


URL = "https://www.sec.gov/Archives/edgar/data/1/000000000026000001/doc.htm"


def test_listar_clasifica_y_dejar_la_saca_de_la_lista(store, tmp_path):
    log = tmp_path / "mant.jsonl"
    pend = {p["ticker"]: p for p in mf.pendientes(store.todos(), log_path=log)}
    assert pend["MTZ"]["motivos"][0]["tipo"] == "EVENTO" and pend["MTZ"]["filings"][0]["items"] == ["5.02"]
    assert pend["TE"]["motivos"][0]["tipo"] == "DATO"
    mf.dejar("MTZ", decision="DEEP_POR_EVENTO", nota="8-K de resultados preliminares con guía nueva", actor="test",
             fichas=store.todos(), log_path=log)
    assert [p["ticker"] for p in mf.pendientes(store.todos(), log_path=log)] == ["TE"]
    store.get("MTZ").motivos_revision.append("evaluador de eventos: lead material → revalidar")   # motivo NUEVO
    assert "MTZ" in [p["ticker"] for p in mf.pendientes(store.todos(), log_path=log)]           # vuelve


@pytest.mark.parametrize("tk,kw,error", [
    ("MTZ", dict(codigos=["DATO_VERIFICADO"]), "EVENTO"),               # motivo de evento sin leer/declarar
    ("TE", dict(codigos=["EVENTO_INMATERIAL"]), "DATO"),                # motivo de dato sin verificar
    ("MTZ", dict(codigos=["EVENTO_INMATERIAL"], nota="ok"), "nota"),
    ("MTZ", dict(codigos=["EVENTO_INMATERIAL"], fuente="leí el 8-K"), "URL"),
    ("TE", dict(codigos=["DATO_CORREGIDO"]), "sin dato"),
    ("TE", dict(codigos=["DATO_CORREGIDO"], acciones=300e6), "2x"),      # 3x → lo decide el operador
    ("TE", dict(codigos=["DATO_CORREGIDO"], deuda_neta=5e9), "capitalización"),
    ("MTZ", dict(codigos=["INVENTADO"]), "inválidos"),
])
def test_liberar_guardas(store, tmp_path, tk, kw, error):
    base = dict(codigos=["EVENTO_INMATERIAL"], nota="retiro de un director independiente; no toca la tesis",
                fuente=URL, actor="test")
    with pytest.raises(ValueError, match=error):
        mf.liberar(tk, store=store, log_path=tmp_path / "mant.jsonl", backup=False, **{**base, **kw})
    assert store.get(tk).estado == "EN_REVISION"


def test_liberar_evento_inmaterial(store, tmp_path):
    log = tmp_path / "mant.jsonl"
    r = mf.liberar("MTZ", codigos=["EVENTO_INMATERIAL"], nota="8-K 5.02: se retira un director independiente el "
                   "31-12; no toca números ni supuestos", fuente=URL, actor="goteo", store=store, log_path=log)
    f = StoreFichas(store.path).get("MTZ")                              # persistido
    assert f.estado == "VIGENTE" and f.motivos_revision == [] and r["antes"]["estado"] == "EN_REVISION"
    assert f.historial[-1]["evento"] == "mantenimiento_libera" and f.historial[-1]["actor"] == "goteo"
    assert "fuente" in f.notas_verificador[-1]
    assert list(Path(store.path).parent.glob("fichas.json.bak_mant_*_MTZ"))      # backup antes de escribir
    assert json.loads(log.read_text().splitlines()[-1])["tipo"] == "libera"
    with pytest.raises(ValueError, match="EN_REVISION"):                # ya VIGENTE: no se re-libera
        mf.liberar("MTZ", codigos=["EVENTO_INMATERIAL"], nota="x" * 40, fuente=URL, actor="t", store=store,
                   log_path=log, backup=False)


def test_liberar_dato_corregido_recalcula_el_puente(store, tmp_path):
    antes = store.get("TE").puente.e_v
    mf.liberar("TE", codigos=["DATO_CORREGIDO"], acciones=125e6, nota="prospecto 424B5: 125.000.000 acciones "
               "después de la oferta", fuente=URL, actor="goteo", store=store, log_path=tmp_path / "m.jsonl",
               backup=False)
    f = store.get("TE")
    assert f.acciones == 125e6 and f.estado == "VIGENTE" and f.datos_conflicted is False
    assert f.puente.e_v < antes                               # más acciones → menos valor por acción


# ------------------------------------------------------------------ (3) H8: la memoria no pierde los rechazos


def _accion(tk, accion="comprar"):
    return PMAccion(ticker=tk, accion=accion, peso_objetivo=0.03, conviccion_0_1=0.5, por_que_ese_tamano="chico",
                    tesis="recuperación del ciclo de semis", que_me_haria_vender="GM < 14%",
                    falsador=Falsador(afirmacion="revenue 4T26 < $345M", fecha_limite="2027-02-28",
                                      que_lo_mataria="guía baja"))


def _fijar_ts(path: Path, tss: list[str]) -> None:
    lineas = [json.loads(ln) for ln in path.read_text().splitlines()]
    for e, ts in zip(lineas, tss):
        e["ts"] = ts
    path.write_text("\n".join(json.dumps(e) for e in lineas) + "\n")


RAZON_NOCHE = ("RESPUESTA AL AUDITOR: (1) ICHR — ACEPTO la objeción y no la compro. Rehíce el puente con EBITDA "
               "normalizado: rinde ~11,5%/año, bajo el hurdle de 15%. Entro si el 4T26 confirma. (2) CSU — ACEPTO.")


def test_memoria_muestra_el_rechazo_posterior_a_una_compra_frenada(tmp_path):
    """Caso ICHR: 22-12 14:25 'comprar' frenada por el gate → 21:56 el PM la rechaza en el texto de la cartera →
    23-12 la memoria tiene que mostrar ese rechazo, no una 'compra pendiente'."""
    ld = LedgerDecisiones(path=tmp_path / "ld.jsonl")
    ld.registrar_decision(_accion("ICHR"), ciclo="2026-12-22", ejecutada=False, peso_resultante=0.0)
    ld.registrar_cartera(ciclo="2026-12-22", operar_ahora=False, razon_timing="propongo ICHR 3%",
                         cartera_previa={}, cartera_deseada={"ICHR": 0.03}, cartera_autorizada={}, caja_final=1.0,
                         deeps_pedidos=[], clip="none")
    ld.registrar_decision(_accion("CSU.TO"), ciclo="2026-12-22", peso_resultante=0.06)
    ld.registrar_cartera(ciclo="2026-12-22", operar_ahora=True, razon_timing=RAZON_NOCHE, cartera_previa={},
                         cartera_deseada={"CSU.TO": 0.06}, cartera_autorizada={"CSU.TO": 0.06}, caja_final=0.94,
                         deeps_pedidos=[], clip="none")
    _fijar_ts(ld.path, ["2026-12-22T14:25:56+00:00", "2026-12-22T14:25:56+00:00",
                        "2026-12-22T21:56:13+00:00", "2026-12-22T21:56:13+00:00"])
    mem = LedgerDecisiones(path=ld.path).memoria_por_ticker()
    d = mem["ICHR"]["despues"]
    assert d["corridas"] == 1 and "no la compro" in d["extracto"] and "11,5%" in d["extracto"]
    assert "despues" not in mem["CSU.TO"]                            # ejecutada: la última SÍ es la última palabra
    txt = render_packet(construir_packet(fichas={}, posiciones={}, caja_pct=1.0, equity=1e5,
                                         decisiones_previas=list(mem.values())))
    assert "NO es una orden pendiente" in txt and "lo que escribiste de ICHR" in txt and "no la compro" in txt


def test_memoria_misma_corrida_no_cuenta_como_posterior(tmp_path):
    ld = LedgerDecisiones(path=tmp_path / "ld.jsonl")
    ld.registrar_decision(_accion("AG1.DE"), ciclo="c", ejecutada=False, peso_resultante=0.0)
    ld.registrar_cartera(ciclo="c", operar_ahora=False, razon_timing="AG1.DE frenada", cartera_previa={},
                         cartera_deseada={}, cartera_autorizada={}, caja_final=1.0, deeps_pedidos=[], clip="none")
    assert "despues" not in ld.memoria_por_ticker()["AG1.DE"]


def test_extracto_es_literal_y_reconoce_el_ticker_base():
    t = "Nada. CSU sigue siendo core. Próximo tramo tras el 4T26. Otra cosa. ICHRX no es ICHR."
    assert _extracto_ticker(t, "CSU.TO").startswith("CSU sigue siendo core.")
    assert _extracto_ticker("ICHRX subió.", "ICHR") == ""             # palabra entera
    assert _extracto_ticker("", "ICHR") == ""


def test_datetime_tz_naive_en_ledger_viejo_no_rompe(tmp_path):
    ld = LedgerDecisiones(path=tmp_path / "ld.jsonl")
    ld.registrar_decision(_accion("ICHR"), ciclo="c", ejecutada=False, peso_resultante=0.0)
    ld.registrar_cartera(ciclo="c2", operar_ahora=False, razon_timing="ICHR no.", cartera_previa={},
                         cartera_deseada={}, cartera_autorizada={}, caja_final=1.0, deeps_pedidos=[], clip="none")
    _fijar_ts(ld.path, ["2026-12-22T14:25:56", "2026-12-22T21:56:13"])     # sin zona horaria
    assert LedgerDecisiones(path=ld.path).memoria_por_ticker()["ICHR"]["despues"]["corridas"] == 1
    assert datetime.now(timezone.utc)                                     # (sanity: el test corre sin red)


def test_caja_o_mantener_no_se_marcan_como_orden_frenada(tmp_path):
    """Una decisión `caja`/`mantener` nunca opera: no es una 'orden frenada' ni lleva el bloque de corridas posteriores
    (salida real del 23-12: IREN 'caja' del 14-12 aparecía como '[NO ejecutada — el gate la frenó]')."""
    ld = LedgerDecisiones(path=tmp_path / "ld.jsonl")
    ld.registrar_decision(_accion("IREN", accion="caja"), ciclo="c", ejecutada=False, peso_resultante=0.0)
    ld.registrar_cartera(ciclo="c2", operar_ahora=False, razon_timing="IREN a 1% del gatillo.", cartera_previa={},
                         cartera_deseada={}, cartera_autorizada={}, caja_final=1.0, deeps_pedidos=[], clip="none")
    _fijar_ts(ld.path, ["2026-12-14T10:00:00+00:00", "2026-12-23T14:57:00+00:00"])
    mem = LedgerDecisiones(path=ld.path).memoria_por_ticker()
    assert "despues" not in mem["IREN"]
    txt = render_packet(construir_packet(fichas={}, posiciones={}, caja_pct=1.0, equity=1e5,
                                         decisiones_previas=list(mem.values())))
    assert "IREN" in txt and "NO ejecutada" not in txt


# ------------------------------------------------------------------ (4) caja (auditoría tanda 4, IA2 §7)


def test_salidas_mayores_que_un_tag_viejo_no_afirman_deuda_nueva_y_la_reclasificacion_no_es_caja():
    from backend.agentes.ficha import aplicar_ajustes_balance
    aj = lambda c, t, m: NS(concepto=c, tipo=t, monto_usd=m, acciones=0.0)   # noqa: E731
    # IESC: caja que el pack no ve ($119M, tag de 2023) + recompras posteriores ($87M) → la nota NO afirma deuda nueva.
    d = NS(ajustes_balance=[aj("Caja pro forma post-cierre que el pack no ve", "caja_adicional", 119.1e6),
                            aj("Recompras posteriores al balance", "caja_no_disponible", 86.8e6)])
    dn, _, caja, reg, _ = aplicar_ajustes_balance(d, deuda_neta=72.2e6, acciones=40e6, caja=75.8e6)
    notas = " ".join(r.get("nota") or "" for r in reg)
    assert "se financió con deuda" not in notas and "puede no haber deuda nueva" in notas
    assert round(dn / 1e6, 1) == 39.9                                  # el valor refleja ambos ajustes
    # VST (sin caja no vista): el excedente entra como deuda neta, sin afirmar deuda nueva (IA1 §7.1).
    d1 = NS(ajustes_balance=[aj("Adquisición pagada post-balance", "caja_no_disponible", 4200e6)])
    reg1 = aplicar_ajustes_balance(d1, deuda_neta=0.0, acciones=1e8, caja=2743e6)[3]
    n1 = reg1[0].get("nota") or ""
    assert "entra como deuda neta" in n1 and "no está documentado" in n1 and "se financió con deuda" not in n1
    # AG1.DE / INTR / CENX / MOD: sin emisión, una caja_adicional NO es caja disponible (IA2 tanda 3 P0.1).
    d2 = NS(ajustes_balance=[aj("RECLASIFICACIÓN (no es caja): financiación ABS sin recurso", "caja_adicional", 1739e6)])
    dn2, _, caja2, _, _ = aplicar_ajustes_balance(d2, deuda_neta=1053e6, acciones=221e6, caja=757e6)
    assert caja2 == 757e6 and round(dn2 / 1e6) == -686


# ------------------------------------------------------------------ (5) overrides + evento revisado (23-12 noche)


def test_liberar_evento_avanza_conocido_hasta_y_el_poller_no_lo_vuelve_a_marcar(store, tmp_path):
    """Bug 23-12 (MTZ): liberada dos veces, el poller horario la volvía a poner EN_REVISION por el MISMO 8-K."""
    from backend.agentes.poller import pollear
    mf.liberar("MTZ", codigos=["EVENTO_INMATERIAL"], nota="8-K 5.02: se retira un director independiente el "
               "31-12; no toca números ni supuestos", fuente=URL, actor="goteo", store=store,
               log_path=tmp_path / "m.jsonl", backup=False)
    f = store.get("MTZ")
    assert f.conocido_hasta == "2026-12-22" and f.estado == "VIGENTE"
    ocho_k = [NS(tipo="8-K", items="5.02", fecha="2026-12-22", accession_number="x")]
    pollear({"MTZ": f}, filings_fn=lambda tk: ocho_k, hoy=date(2026, 12, 23))
    assert f.estado == "VIGENTE"                                       # el mismo 8-K ya no la marca
    otro = [NS(tipo="8-K", items="5.02", fecha="2026-12-23", accession_number="y")]
    pollear({"MTZ": f}, filings_fn=lambda tk: otro, hoy=date(2026, 12, 23))
    assert f.estado == "EN_REVISION"                                   # uno NUEVO sí (control)


def test_override_de_datos_sobrevive_al_rehacer_del_mismo_deep_y_no_a_un_deep_nuevo(tmp_path):
    from backend.agentes import overrides_fichas as ov
    from tests.test_ciclo_integracion import _ficha as _fc
    f = _fc("EXE", 50.0, fecha_deep="2026-12-22")
    e0 = f.puente.e_v
    ov.registrar("EXE", "2026-12-22", campos={"deuda_neta": -500e6},
                 escenarios={"base": {"dividends": 0.0}}, nota="10-Q: el bono de 2029 ya se rescató",
                 fuente="https://www.sec.gov/x", actor="consola")
    hecho = ov.aplicar(f)
    assert f.deuda_neta == -500e6 and f.puente.e_v > e0 and any("deuda_neta" in h for h in hecho)
    assert "override de datos re-aplicado" in f.notas_verificador[-1]
    g = _fc("EXE", 50.0, fecha_deep="2027-03-01")                       # deep NUEVO: no se arrastra
    assert ov.aplicar(g) == [] and g.deuda_neta == 0.0
    with pytest.raises(ValueError):
        ov.registrar("EXE", "2026-12-22", campos={}, nota="x" * 30, fuente="u", actor="c")


def test_liberar_una_noticia_la_anota_como_revisada_y_no_vuelve_a_cerrar(store, tmp_path):
    """Bug 28-12 (AVAV): liberada por el goteo, el monitor de noticias la volvía a cerrar con el MISMO titular y, con la
    firma ya vista, quedaba trabada fuera de la mesa del PM hasta el próximo deep."""
    from backend.agentes.noticias_monitor import cargar_revisadas, noticias_materiales
    titular = "What AeroVironment (AVAV) Holders Got Wrong Before The Slide"
    store.set(_ficha("AVAV", [f"noticia material (negativo, 2026-12-26): {titular}"]))
    rev = tmp_path / "rev.json"
    mf.liberar("AVAV", codigos=["EVENTO_INMATERIAL"], nota="nota de opinión sobre la caída; no hay hecho nuevo ni "
               "demanda presentada", fuente=URL, actor="goteo", store=store, log_path=tmp_path / "m.jsonl",
               backup=False, revisadas_path=rev)
    f = store.get("AVAV")
    assert f.estado == "VIGENTE" and cargar_revisadas(rev)["AVAV"][0]["titulo"] == titular
    it = NS(titulo=titular, categoria="negativo", url="https://x", keywords_match=[],
            publicado=datetime(2026, 12, 26, 12, 0))
    nr, _ = noticias_materiales({"AVAV": f}, news_fn=lambda tk, nm: [it], hoy=date(2026, 12, 28),
                                revisadas=cargar_revisadas(rev), nombres={"AVAV": ["AeroVironment"]})
    assert nr == [] and f.estado == "VIGENTE"


def test_liberar_reemplaza_un_conteo_de_relleno_sin_el_tope_de_2x(store, tmp_path):
    """28-12 (SNG.DE): el pack traía acciones=1.0; el dato verificado (8,9M) chocaba con el tope de 2x y esperaba al
    operador. Con un conteo de relleno no hay referencia: se reemplaza. Un conteo real sigue con el tope."""
    f = store.get("TE")
    f.acciones = 1.0
    store.set(f)
    mf.liberar("TE", codigos=["DATO_CORREGIDO"], nota="portada del 10-Q: 8.896.527 acciones; el pack traía 1.0",
               fuente=URL, actor="test", acciones=8896527, store=store, log_path=tmp_path / "m.jsonl", backup=False,
               overrides_path=tmp_path / "ov.json")
    assert store.get("TE").acciones == 8896527 and store.get("TE").estado == "VIGENTE"



def test_30dic_nota_de_datos_sin_tocar_numeros_y_sobrevive_al_rehacer(store, tmp_path):
    """Devoluciones IA1+IA2 (30-12): notas de datos verificadas (AG1.DE: "enero sin anuncio del ABS no es falla") sin
    cambiar ningún número ni el estado. Quedan en el registro de overrides y vuelven al rehacer desde el mismo deep."""
    from backend.agentes import overrides_fichas as ov
    ovp = tmp_path / "ov.json"
    antes = StoreFichas(store.path).get("MTZ")
    r = mf.anotar("MTZ", nota="la línea ABS venció en dic-2025 y se extendió recién en feb-2026: enero sin anuncio "
                              "no prueba falla", fuente=URL, actor="t", overrides_path=ovp, store=store,
                  log_path=tmp_path / "mant.jsonl", backup=False)
    f = StoreFichas(store.path).get("MTZ")
    assert f.estado == antes.estado and f.puente.e_v == antes.puente.e_v and f.acciones == antes.acciones
    assert f.notas_verificador[-1] == r["nota"] and "enero sin anuncio" in r["nota"]
    # rehacer desde el mismo deep: la ficha nueva no trae la nota → aplicar la vuelve a poner (una sola vez)
    nueva = _ficha("MTZ", [])
    nueva.notas_verificador = []
    assert ov.aplicar(nueva, path=ovp) == [] and nueva.notas_verificador == [r["nota"]]
    ov.aplicar(nueva, path=ovp)
    assert nueva.notas_verificador == [r["nota"]]
    otro_deep = _ficha("MTZ", [])
    otro_deep.fecha_deep, otro_deep.notas_verificador = "2027-02-10", []
    ov.aplicar(otro_deep, path=ovp)
    assert otro_deep.notas_verificador == []                       # un deep nuevo no arrastra la nota vieja
    with pytest.raises(ValueError):
        mf.anotar("MTZ", nota="corta", fuente=URL, actor="t", overrides_path=ovp, store=store, backup=False,
                  log_path=tmp_path / "mant.jsonl")
