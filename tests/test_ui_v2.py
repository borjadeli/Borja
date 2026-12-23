"""Datos de las vistas del dashboard v2 (`backend/ui_v2.py`) — revisión de pantallas 2026-12-22.

Cada test fija un desfasaje real que tenían las pantallas contra el sistema:
- Cartera/Inicio valuaban una extranjera con el precio NATIVO contra un costo en USD (CSU.TO: +43% inventado).
- Decisiones mostraba como operación una intención que el gate bloqueó / el Auditor demoró.
- Discovery no mostraba la Research Queue; Eventos decía siempre EDGAR / 'pendiente'.
"""
from datetime import date, datetime, timedelta, timezone
from types import SimpleNamespace as NS

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from backend import ui_v2
from backend.agentes.evento_ledger import EventoRegistrado
from backend.agentes.ledger_decisiones import LedgerDecisiones, RegistroCartera, RegistroDecision
from backend.agentes.research_queue import DeepRequest
from backend.ledger import core
from backend.ledger.models import crear_tablas


@pytest.fixture
def paper():
    engine = create_engine("sqlite:///:memory:", future=True)
    crear_tablas(engine)
    with Session(engine, future=True) as s:
        core.depositar(s, 100_000.0, date(2026, 12, 1))
        # el paper compra en USD (precio nativo CAD 2752,75 × FX 0,6973 ≈ USD 1919,49)
        core.registrar_fill(s, ticker="CSU.TO", lado="buy", shares=3, precio=1919.49, fecha_fill=date(2026, 12, 22),
                            nota="paper_pm", moneda="CAD", precio_nativo=2752.75)
        s.commit()
        yield s


def _snap(precio, cur):
    return NS(precio_actual=precio, currency=cur)


def test_valuar_paper_convierte_la_extranjera_a_usd(paper):
    v = ui_v2.valuar_paper(paper, snapshot_fn=lambda tk: _snap(2752.75, "CAD"), fx_fn=lambda cur: 0.6973)
    (p,) = v["posiciones"]
    assert p["precio"] == pytest.approx(2752.75 * 0.6973)
    assert p["upnl_pct"] == pytest.approx(0.0, abs=1e-3)          # antes: +43% por mezclar CAD con costo USD
    assert p["moneda"] == "CAD" and p["precio_nativo"] == 2752.75
    assert v["equity"] == pytest.approx(100_000.0, abs=1.0)


def test_valuar_paper_sin_fx_no_inventa_precio(paper):
    v = ui_v2.valuar_paper(paper, snapshot_fn=lambda tk: _snap(2752.75, "CAD"), fx_fn=lambda cur: None)
    assert v["sin_precio"] == ["CSU.TO"]
    assert v["posiciones"][0]["precio"] is None and v["posiciones"][0]["upnl"] is None


def test_valuar_paper_feed_que_falla_no_tumba(paper):
    def _boom(tk):
        raise RuntimeError("feed caído")
    v = ui_v2.valuar_paper(paper, snapshot_fn=_boom)
    assert v["sin_precio"] == ["CSU.TO"]


def _dec(ticker, accion, peso, ejecutada, ts, ciclo="2026-12-22"):
    return RegistroDecision(ciclo=ciclo, ticker=ticker, accion=accion, peso_objetivo=peso, peso_resultante=peso,
                            tesis="t", falsador_afirmacion="f", falsador_fecha_limite="2027-01-01",
                            conviccion_0_1=0.5, ejecutada=ejecutada, ts=ts)


def test_ultimo_ciclo_separa_las_dos_sesiones_del_mismo_dia(tmp_path):
    led = LedgerDecisiones(path=tmp_path / "l.jsonl")
    t1 = datetime(2026, 12, 22, 14, 25, tzinfo=timezone.utc)
    t2 = datetime(2026, 12, 22, 21, 56, tzinfo=timezone.utc)
    led._append(_dec("AG1.DE", "comprar", 0.03, False, t1 - timedelta(minutes=1)))
    led._append(RegistroCartera(ciclo="2026-12-22", operar_ahora=False, ts=t1, cartera_deseada={"AG1.DE": 0.03},
                                demoradas=["AG1.DE"], caja_final=1.0))
    led._append(_dec("CSU.TO", "comprar", 0.06, True, t2 - timedelta(minutes=1)))
    led._append(RegistroCartera(ciclo="2026-12-22", operar_ahora=True, ts=t2, caja_previa=1.0, caja_final=0.94,
                                cartera_deseada={"CSU.TO": 0.06, "ICHR": 0.03}, cartera_autorizada={"CSU.TO": 0.06},
                                razon_timing="la caja rinde 4,33%"))
    c = ui_v2.ultimo_ciclo(led)
    assert [d["ticker"] for d in c["decisiones"]] == ["CSU.TO"]    # la de la mañana NO es de esta sesión
    assert c["decisiones"][0]["ejecutada"] is True
    assert c["bloqueadas"] == ["ICHR"]                              # deseada − autorizada
    assert c["caja_final"] == 0.94 and "4,33" in c["razon_timing"]


def test_ultimo_ciclo_sin_registros(tmp_path):
    assert ui_v2.ultimo_ciclo(LedgerDecisiones(path=tmp_path / "vacio.jsonl")) is None


def test_cola_deeps_ordena_por_prioridad_y_cuenta_7_dias():
    ahora = datetime(2026, 12, 22, 22, 0, tzinfo=timezone.utc)
    reqs = [
        DeepRequest(ticker="AAA", origen=["OPERADOR"], prioridad="P2", creado="2026-12-20T00:00:00+00:00"),
        DeepRequest(ticker="BBB", origen=["PM"], prioridad="P1", creado="2026-12-21T00:00:00+00:00"),
        DeepRequest(ticker="CCC", origen=["PM"], estado="HECHO", terminado="2026-12-22T18:00:00+00:00",
                    resultado={"zona": "COMPRA", "estado_ficha": "VIGENTE", "modo": "goteo", "veredicto": "pass"}),
        DeepRequest(ticker="DDD", origen=["PM"], estado="HECHO", terminado="2026-12-01T00:00:00+00:00",
                    costo_usd=1.2),
        DeepRequest(ticker="EEE", origen=["PM"], estado="DESCARTADO"),
    ]
    c = ui_v2.cola_deeps(reqs, ahora=ahora)
    assert [r["ticker"] for r in c["pendientes"]] == ["BBB", "AAA"]    # P1 antes que P2
    assert c["n_hechos_7d"] == 1 and c["n_hechos"] == 2 and c["n_descartados"] == 1
    assert c["hechos"][0]["ticker"] == "CCC" and c["hechos"][0]["zona"] == "COMPRA"
    assert c["hechos"][1]["modo"] == "api"                            # costo > 0 sin modo ⇒ deep pago
    assert c["por_prioridad"] == {"P0": 0, "P1": 1, "P2": 1}


def _ficha(estado, zona):
    return NS(estado=estado, latido=NS(zona=zona))


def test_filas_eventos_fuente_evaluacion_y_noticia_revisada():
    regs = [
        {"ts": "2026-12-22T20:05:00+00:00", "ticker": "HIMS", "tipo": "NOTICIA:negativo", "tier": "REVISION",
         "items": ["delisting"], "fecha": "2026-12-22", "nota": "Hepsiburada (HEPS) Stock ... - Yahoo Finance",
         "url": "https://x/1"},
        {"ts": "2026-12-22T19:05:00+00:00", "ticker": "MP", "tipo": "8-K", "tier": "REVISION",
         "items": ["9.01", "5.02"], "fecha": "2026-12-17", "nota": "8-K material"},
        {"ts": "2026-12-22T18:05:00+00:00", "ticker": "EXE", "tipo": "8-K", "tier": "REVISION",
         "items": ["5.02"], "fecha": "2026-12-16", "nota": "8-K material"},
    ]
    evaluados = [
        EventoRegistrado(clave="MP|acc", ticker="MP", tipo="8-K", tier="REVISION", items=["5.02", "9.01"],
                         fecha="2026-12-17", estado="EVALUADO", consecuencia="alerta"),
        EventoRegistrado(clave="EXE|acc", ticker="EXE", tipo="8-K", tier="REVISION", items=["5.02"],
                         fecha="2026-12-16", estado="PENDIENTE"),
    ]
    fichas = {"HIMS": _ficha("VIGENTE", "RECORTE"), "MP": _ficha("VIGENTE", "RECORTE")}
    revisadas = {"HIMS": [{"titulo": "Hepsiburada (HEPS) Stock ...", "revisado": "2026-12-22", "motivo": "falso positivo"}]}
    f = ui_v2.filas_eventos(regs, evaluados, fichas, revisadas=revisadas)
    hims, mp, exe = f
    assert hims["fuente"] == "Prensa (RSS)" and hims["keywords"] == "delisting" and hims["items_txt"] == ""
    assert hims["revisada"]["fecha"] == "2026-12-22"
    assert mp["fuente"] == "EDGAR" and mp["evaluacion"] == "evaluado" and mp["consecuencia"] == "alerta"
    assert mp["items_txt"] == "9.01, 5.02" and mp["ficha_hoy"] == "VIGENTE · RECORTE"
    assert exe["evaluacion"] == "pendiente" and exe["ficha_hoy"] is None
    assert "items" not in mp                                          # `items` choca con dict.items en Jinja
    # los filtros filtran de verdad (antes 'estado' se ignoraba)
    assert [r["ticker"] for r in ui_v2.filas_eventos(regs, evaluados, fichas, evaluacion="pendiente")] == ["EXE"]
    assert [r["ticker"] for r in ui_v2.filas_eventos(regs, evaluados, fichas, tipo="8-K", ticker="mp")] == ["MP"]


def test_radar_top_marca_ficha_cola_y_rango_ips():
    def fila(tk, score, mcap):
        return NS(ticker=tk, cluster=None, score=score, v=0.5, m=0.5, brecha_raw=0.1, crecimiento_yoy=0.2,
                  ev_ventas=2.0, market_cap=mcap, runway_meses=None)
    filas = [fila("GIG", 0.5, 643e9), fila("SIN", None, 1e9), fila("EXE", 0.49, 19e9), fila("NEW", 0.4, 2e9)]
    r = ui_v2.radar_top(filas, fichas={"EXE": _ficha("VIGENTE", "RECORTE")}, pendientes={"NEW"},
                        mcap_min=150e6, mcap_max=60e9)
    assert [x["ticker"] for x in r] == ["GIG", "EXE", "NEW"]          # sin score afuera, score desc
    assert r[0]["fuera_rango"] and not r[1]["fuera_rango"]
    assert r[1]["ficha"] == "VIGENTE · RECORTE" and r[2]["en_cola"]


# ---------- render de los templates con datos sintéticos (caza errores de template sin red ni archivos reales) ----

def _base_ctx():
    return {"request": None, "version": "t", "active": "", "eventos_pendientes": 2, "estado_sistema": "ok",
            "pipeline": [{"label": "Poller", "cuando": "22-12 22:05", "horas": 0.1, "fresco": True}],
            "panic": {"sistema_pausado": False, "modo_paper_trading": True}}


_CICLO = {"ciclo": "2026-12-22", "ts": "2026-12-22 21:56 UTC", "operar_ahora": True, "caja_previa": 1.0,
          "caja_final": 0.94, "cartera_previa": {}, "cartera_deseada": {"CSU.TO": 0.06, "ICHR": 0.03},
          "cartera_autorizada": {"CSU.TO": 0.06}, "bloqueadas": ["ICHR"], "demoradas": ["AG1.DE"],
          "deeps_pedidos": ["DLO"], "restricciones": [], "razon_timing": "LA CAJA EN NÚMEROS: 94% al 4,33%",
          "auditoria_inicial": [{"tipo": "coherencia", "severidad": "media", "ticker": "ICHR", "detalle": "objeción X"}],
          "auditoria_final": [],
          "decisiones": [{"ticker": "CSU.TO", "accion": "comprar", "peso": 0.06, "ejecutada": True, "fuera_de_zona": False},
                         {"ticker": "ICHR", "accion": "comprar", "peso": 0.0, "ejecutada": False, "fuera_de_zona": False}]}
_POS = [{"ticker": "CSU.TO", "shares": 3, "avg": 1919.5, "precio": 1918.96, "mv": 5757.0, "peso": 0.056,
         "upnl": -2.0, "upnl_pct": -0.0003, "moneda": "CAD", "precio_nativo": 2752.75}]


def _render(nombre, **ctx):
    from backend.ui import templates
    return templates.get_template(nombre).render({**_base_ctx(), **ctx})


def test_render_inicio_y_cartera():
    html = _render("inicio.html", equity=103043.0, caja=97286.0, realized=3044.0, n_pos=1, n_fills=20, pos_top=_POS,
                   ciclo=_CICLO, fichas={"n": 35, "vigentes": 35, "en_revision": [], "comprables": ["CSU.TO", "ICHR"]},
                   cola={"n_pendientes": 39, "n_hechos_7d": 34, "por_prioridad": {"P0": 0, "P1": 0, "P2": 39}},
                   deeps_via="goteo", mes_actual=157.0, tope=200.0, pct_presupuesto=79, n_universo=197)
    assert "Último ciclo del PM" in html and "CSU.TO" in html and "zona COMPRA" in html
    assert "Bear →" not in html and "todavía no abrió nada" not in html
    html = _render("cartera.html", equity=103043.0, caja=97286.0, valor_pos=5757.0, realized=3044.0, posiciones=_POS,
                   fills=[], n_fills=20, n_pos=1, sin_precio=[], ciclo=_CICLO)
    assert "CAD 2,752.75" in html and "LA CAJA EN NÚMEROS" in html and "NO ejecutada" in html
    vacia = _render("cartera.html", equity=1.0, caja=1.0, valor_pos=0.0, realized=3044.0, posiciones=[], fills=[],
                    n_fills=20, n_pos=0, sin_precio=[], ciclo=None)
    assert "100% en caja" in vacia and "todavía no" not in vacia
    assert "AUTO-APROBACIÓN" not in vacia and "Poller" in vacia


def test_render_eventos_y_decisiones():
    fila = ui_v2.filas_eventos([{"ts": "2026-12-22T19:05", "ticker": "MP", "tipo": "8-K", "tier": "REVISION",
                                 "items": ["5.02"], "fecha": "2026-12-17", "nota": "8-K material"}], [], {})
    html = _render("eventos_v2.html", eventos=fila, n_total=1, filtros={"evaluacion": "", "tipo": "", "ticker": ""},
                   tipos_evento=["8-K"], n_pendientes_eval=0)
    assert "items 5.02" in html and "built-in method" not in html
    assert "/research/run-manual" not in html and "/eventos/0/descartar" not in html
    html = _render("pm.html", decisiones=[{"ticker": "AG1.DE", "fecha": "2026-12-22", "conviccion": 0.5,
                                            "clasificacion": "satelite", "veredicto": "pass", "negocio": "n",
                                            "valuacion": None, "bull": "b", "bear": "b", "falsador": None,
                                            "falsador_fecha": None, "n_red_flags": 0, "motivos": [],
                                            "pm_accion": "comprar", "pm_peso": 0.03, "pm_ciclo": "2026-12-22",
                                            "pm_ts": "14:25 UTC", "pm_tesis": "t", "pm_ejecutada": False}],
                   n=1, ciclo=_CICLO, digest_texto="digest · ciclo 2026-12-18", digest_fecha="2026-12-21",
                   digest_ciclo="2026-12-18")
    assert "no ejecutada" in html and "foto del ciclo 2026-12-18" in html and "Último ciclo del PM" in html
    assert "Analista · Bear" not in html
