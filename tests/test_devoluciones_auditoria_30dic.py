"""30-12 (devoluciones IA1 + IA2 de la auditoría del PM; doc 102). Lo que ve el PM y el Auditor:

B1  el ledger guarda `por_que_ese_tamano`.
B2  el PM ve su plan de la corrida anterior (qué quería, qué pasó, por qué no) y la memoria no corta en 12.
B6  una ficha VIGENTE en zona SALIDA no figura como "no comprable" (la zona no es candado).
B7  "tus pedidos de deep" muestra el estado de la ficha de HOY.
C1  el Auditor recibe las líneas ⚖ y lo que mataría la tesis.
C3  en inacción, una objeción MEDIA también vuelve al PM (test en test_orquestador_decision).
C6  el ledger guarda por qué el gate no autorizó un nombre; la verificación ciega corre en validar_ips y sobre los
    nombres nuevos de la re-decisión.
"""
from datetime import date, datetime, timedelta, timezone
from types import SimpleNamespace as NS

from backend.agentes.auditor import _render_decision
from backend.agentes.ips import IPS, ContextoTicker
from backend.agentes.ledger_decisiones import LedgerDecisiones
from backend.agentes.orquestador_decision import OrquestadorDecision
from backend.agentes.packet_pm import PaquetePM, _memoria_a_mostrar, _render_plan_anterior, render_packet
from backend.agentes.politica_redeep import pedidos_recientes
from backend.agentes.runner_semanal import _gate_en_seco
from backend.agentes.schemas import AgentMeta, AuditObjecion, AuditReport, Falsador, PMAccion, PMDecision


def _ips():
    return IPS({"max_posiciones": 20, "peso_max_nombre": 0.20, "max_por_sector": 0.60, "max_por_cuello": 0.60,
                "caja_min": 0.0, "caja_max": 1.0, "max_ops_semana": 9, "market_cap_min_usd": 150e6,
                "market_cap_max_usd": 60e9, "adv_min_usd": 3e6, "cap_flag_supervivencia": 0.04})


def _acc(tk, accion, peso, tam="porque sí", mataria="GM < 40% dos trimestres"):
    return PMAccion(ticker=tk, accion=accion, peso_objetivo=peso, conviccion_0_1=0.5, por_que_ese_tamano=tam,
                    tesis="t", falsador=Falsador(afirmacion="ventas FY27 < $7.500M", fecha_limite="2028-02-28",
                                                 que_lo_mataria=mataria),
                    que_me_haria_vender="precio ≥ $95")


def _dec(acciones, operar=True):
    return PMDecision(meta=AgentMeta(agent="pm", prompt_version="pm_v1", model="m"), acciones=acciones,
                      operar_ahora=operar, respuestas_flags=[], razon_timing="Opero ON y VLX.L; espero ELIX al 8-ene.")


def _ctx(*tks):
    return {t: ContextoTicker(sector=f"s{i}", cuello=f"c{i}", market_cap=5e9, adv_usd=80e6) for i, t in enumerate(tks)}


def _orq(tmp_path, auditor=None):
    return OrquestadorDecision(_ips(), LedgerDecisiones(path=tmp_path / "ld.jsonl"), auditor=auditor)


# ---------------------------------------------------------------- B1 + C6: ledger

def test_ledger_guarda_el_tamano_y_por_que_el_gate_no_autorizo(tmp_path):
    """Caso real del 29-12: el PM pidió ON 2% y VLX.L 2%; la ciega dio FAIL en ON. El ledger decía restricciones=[] y
    clip=none (sin causa). Ahora la causa queda en la decisión y en la cartera."""
    orq = _orq(tmp_path)
    res = orq.procesar(_dec([_acc("ON", "comprar", 0.02, tam="2% de opción"), _acc("VLX.L", "comprar", 0.02)]),
                       cartera_actual={}, caja_actual=1.0, contexto=_ctx("ON", "VLX.L"), ciclo="2026-12-29",
                       ciego_por_ticker={"ON": "FAIL"})
    assert "ON" not in res.pesos_finales and "VLX.L" in res.pesos_finales
    ld = LedgerDecisiones(path=tmp_path / "ld.jsonl")
    on = [d for d in ld.decisiones() if d.ticker == "ON"][-1]
    assert on.por_que_ese_tamano == "2% de opción"
    assert "verificación ciega FAIL" in (on.motivo_gate or "")
    assert [d for d in ld.decisiones() if d.ticker == "VLX.L"][-1].motivo_gate is None
    car = ld.ultima_cartera()
    assert set(car.motivos_gate) == {"ON"} and "ciega" in car.motivos_gate["ON"]


def test_memoria_dice_por_que_no_se_ejecuto(tmp_path):
    orq = _orq(tmp_path)
    orq.procesar(_dec([_acc("ON", "comprar", 0.02)]), cartera_actual={}, caja_actual=1.0, contexto=_ctx("ON"),
                 ciclo="2026-12-29", ciego_por_ticker={"ON": "FAIL"})
    mem = LedgerDecisiones(path=tmp_path / "ld.jsonl").memoria_por_ticker()
    pack = PaquetePM(as_of="2026-12-30", data_cutoff="2026-12-30", equity=1e5, caja_pct=1.0, etf_pct=0.0,
                     decisiones_previas=list(mem.values()))
    txt = render_packet(pack)
    assert "NO ejecutada — el gate la frenó: verificación ciega FAIL" in txt


# ---------------------------------------------------------------- B2: plan anterior + memoria sin tope de 12

def test_plan_anterior_muestra_lo_pedido_lo_autorizado_y_el_motivo(tmp_path):
    orq = _orq(tmp_path)
    orq.procesar(_dec([_acc("ON", "comprar", 0.02), _acc("VLX.L", "comprar", 0.02)]),
                 cartera_actual={"CSU.TO": 0.095}, caja_actual=0.905, contexto=_ctx("ON", "VLX.L", "CSU.TO"),
                 ciclo="2026-12-29", ciego_por_ticker={"ON": "FAIL"})
    plan = LedgerDecisiones(path=tmp_path / "ld.jsonl").ultima_cartera().model_dump(mode="json")
    txt = "\n".join(_render_plan_anterior(plan))
    assert "TU PLAN DE LA CORRIDA ANTERIOR (2026-12-29" in txt
    assert "querías: ON 0.0%→2.0%, VLX.L 0.0%→2.0%" in txt
    assert "el gate autorizó: VLX.L 2.0%" in txt
    assert "NO pasó: ON 2.0% → quedó 0.0% (" in txt and "ciega FAIL" in txt
    assert "espero ELIX al 8-ene" in txt          # lo que escribió de timing/caja
    assert "CSU.TO" not in txt.split("lo que escribiste")[0]   # sin cambio de peso → no figura como pedido


def test_plan_anterior_sin_operar_y_vacio():
    assert _render_plan_anterior({}) == []
    txt = "\n".join(_render_plan_anterior({"ciclo": "2026-12-27", "ts": "2026-12-27T23:19:00Z", "operar_ahora": False,
                                           "razon_timing": "Quería SAVE.PA 4%, cupo agotado."}))
    assert "decidiste NO operar" in txt and "SAVE.PA 4%" in txt


def test_render_pone_el_plan_arriba_de_la_mesa():
    pack = PaquetePM(as_of="2026-12-30", data_cutoff="2026-12-30", equity=1e5, caja_pct=0.6, etf_pct=0.0,
                     plan_anterior={"ciclo": "2026-12-29", "ts": "2026-12-29T22:01:00Z", "operar_ahora": True,
                                    "cartera_previa": {}, "cartera_deseada": {"VLX.L": 0.02},
                                    "cartera_autorizada": {"VLX.L": 0.02}, "razon_timing": "x"})
    txt = render_packet(pack)
    assert txt.index("TU PLAN DE LA CORRIDA ANTERIOR") < txt.index("MESA DE ASIGNACIÓN")


def test_memoria_muestra_todas_las_tenencias_y_las_esperas_recientes():
    """El 28-12, con 9 tenencias, el tope de 12 dejó afuera las esperas de SAVE.PA y WATR.L (su plan del 27-12)."""
    hoy = date(2026, 12, 30)
    tenencias = [f"T{i}" for i in range(13)]
    mem = [{"ticker": t, "original": {"ciclo": "2026-12-01", "tesis": "x"},
            "ultima": {"ciclo": "2026-12-01", "accion": "mantener"}} for t in tenencias]
    mem += [{"ticker": "SAVE.PA", "original": None, "ultima": {"ciclo": "2026-12-28", "accion": "caja"}},
            {"ticker": "WATR.L", "original": None, "ultima": {"ciclo": "2026-12-27", "accion": "caja"}},
            {"ticker": "VIEJO", "original": None, "ultima": {"ciclo": "2026-11-20", "accion": "caja"}}]
    pos = [NS(ticker=t) for t in tenencias]
    pack = PaquetePM(as_of=hoy.isoformat(), data_cutoff=hoy.isoformat(), equity=1e5, caja_pct=0.3, etf_pct=0.0,
                     posiciones=pos, decisiones_previas=mem)
    vistos = [d["ticker"] for d in _memoria_a_mostrar(pack)]
    assert set(tenencias) <= set(vistos)                       # 13 tenencias: ninguna se cae
    assert "SAVE.PA" in vistos and "WATR.L" in vistos           # las esperas de la semana se ven
    assert "VIEJO" not in vistos                                # una decisión de hace 40 días no


# ---------------------------------------------------------------- B6 + B7: rótulos

def test_pedidos_de_deep_muestran_el_estado_de_hoy():
    req = NS(ticker="DLO", origen=["PM"], creado="2026-12-22T10:00:00", estado="HECHO",
             resultado={"estado_ficha": "EN_REVISION"})
    q = NS(_reqs=[req])
    sin = pedidos_recientes(q, hoy=date(2026, 12, 28))
    con = pedidos_recientes(q, hoy=date(2026, 12, 28), estado_actual={"DLO": "VIGENTE"})
    assert "EN_REVISION" in sin[0]["detalle"]
    assert con[0]["detalle"] == "ficha VIGENTE (hoy)"


# ---------------------------------------------------------------- C1: Auditor

def test_auditor_ve_las_lineas_del_puente_y_lo_que_mataria_la_tesis():
    dec = _dec([_acc("SMCI", "mantener", 0.019, mataria="emisión > 715M acciones")])
    traza = {"SMCI": {"lineas_puente": ["acciones e instrumentos YA incluidos en el valor por escenario: 659,2M + "
                                        "preferida conv. +156,8M"]}}
    txt = _render_decision(dec, traza)
    assert "⚖ acciones e instrumentos YA incluidos" in txt
    assert "lo que mataría la tesis: emisión > 715M acciones" in txt


# ---------------------------------------------------------------- C6: verificación ciega

def test_validar_ips_ve_el_fail_de_la_ciega(tmp_path):
    """El 29-12 validar_ips corría sin la ciega → le dijo al PM que ON pasaba, y el gate real la bloqueó."""
    orq = _orq(tmp_path)
    r = _gate_en_seco(orq, {"ON": 0.02}, {}, contexto=_ctx("ON"), flags={}, hoy=date(2026, 12, 29), cargas=None,
                      comprable=None, pipeline_fresco=True, admis=None, clase={}, verifs={}, nav=None,
                      ciego={"ON": "FAIL"})
    assert "ON" not in r["pesos_autorizados"]
    assert any("ciega FAIL" in x for x in r["recortes_y_bloqueos"])


def test_nombre_nuevo_de_la_re_decision_pasa_por_la_ciega(tmp_path):
    """IA2 H9: si el PM agrega un nombre al re-decidir tras el Auditor, el 2º gate usaba el veredicto de la 1ª
    propuesta y el nombre nuevo entraba sin verificación ciega."""
    class _Aud:
        def auditar(self, *a, **k):
            return AuditReport(meta=AgentMeta(agent="auditor", prompt_version="a", model="m"),
                               objeciones=[AuditObjecion(tipo="coherencia", detalle="falta ON", severidad="media")],
                               devuelve_al_pm=True)
    orq = _orq(tmp_path, auditor=_Aud())
    verificados = []

    def _ciego(tks):
        verificados.extend(t.upper() for t in tks)
        return {t.upper(): "FAIL" for t in tks}

    res = orq.procesar(_dec([_acc("VLX.L", "comprar", 0.02)]), cartera_actual={}, caja_actual=1.0,
                       contexto=_ctx("VLX.L", "ON"), ciclo="2026-12-29", ciego_por_ticker={"VLX.L": "PASS"},
                       reevaluar_auditor_fn=lambda objs: _dec([_acc("VLX.L", "comprar", 0.02),
                                                               _acc("ON", "comprar", 0.02)]),
                       verif_ciego_fn=_ciego)
    assert verificados == ["ON"]                    # VLX.L ya estaba verificada; ON se verifica al aparecer
    assert "ON" not in res.pesos_finales and "VLX.L" in res.pesos_finales


# ---------------------------------------------------------------- E12: la ciega compara contra la foto reportada

def test_ciega_compara_contra_el_balance_reportado_sin_los_ajustes_del_analista():
    """Caso ON (29-12): la ficha suma la compra comprometida de Synaptics ($5.700M) y un descuento ($41,7M) a la deuda,
    y resta de la caja lo pagado después del cierre. El 10-Q no tiene nada de eso → FAIL falso. Se deshacen."""
    from backend.agentes.verificador_ciego import referencia_de_ficha
    aj = [{"tipo": "caja_no_disponible", "monto_usd": 600e6, "acciones": 0.0, "aplicado": True},
          {"tipo": "caja_no_disponible", "monto_usd": 52.2e6, "acciones": 0.0, "aplicado": True},
          {"tipo": "pasivo_tipo_deuda", "monto_usd": 5700e6, "acciones": 0.0, "aplicado": True},
          {"tipo": "pasivo_tipo_deuda", "monto_usd": 41.7e6, "acciones": 0.0, "aplicado": True},
          {"tipo": "pasivo_tipo_deuda", "monto_usd": 999e6, "acciones": 0.0, "aplicado": False}]   # no aplicado: no se toca
    f = NS(caja=3715.5e6, deuda_neta=6489.2e6, acciones=389e6, instrumentos=[], tesis_resumen="x", ajustes_balance=aj)
    ref = referencia_de_ficha(f)
    assert abs(ref["deuda_total"] - 4463.0e6) < 1e3          # = deuda contable del 10-Q
    assert abs(ref["caja"] - 4367.7e6) < 1e3
    sin_aj = referencia_de_ficha(NS(caja=100.0, deuda_neta=50.0, acciones=1, instrumentos=[], tesis_resumen="",
                                    ajustes_balance=[]))
    assert sin_aj["deuda_total"] == 150.0 and sin_aj["caja"] == 100.0


# ---------------------------------------------------------------- E1 + E5: cola e historial llegan al PM

def test_dossier_lleva_desenlace_e_historial_y_el_pm_los_ve():
    from backend.agentes.analista import EMITIR_DOSSIER_TOOL
    from backend.agentes.pm import _render_dossiers
    from backend.agentes.schemas import Dossier
    props = EMITIR_DOSSIER_TOOL["input_schema"]["properties"]
    assert "desenlace_excepcional" in props and "historial_capital" in props     # también llega al goteo (schema_dossier.json)
    base = {"meta": {"agent": "analista", "prompt_version": "analista_v1_sector-x", "model": "m"}, "ticker": "IREN",
            "negocio_y_posicion": "n", "valuacion_que_exige_el_precio": "v",
            "bull": {"tesis": "b", "supuestos": ["a"], "contraste_con_calculadoras": "c"},
            "bear": {"tesis": "r", "supuestos": ["a"], "contraste_con_calculadoras": "c"},
            "falsador": {"afirmacion": "f", "fecha_limite": "2027-06-30", "que_lo_mataria": "x"},
            "conviccion_0_1": 0.4}
    viejo = Dossier.model_validate(base)
    assert viejo.desenlace_excepcional is None and viejo.historial_capital is None   # dossiers anteriores validan
    d = Dossier.model_validate({**base, "desenlace_excepcional": "1.600 MW a US$19M/MW → ~US$81/acc con 520M acciones",
                                "historial_capital": "Horizon 1 entregado 3 meses tarde; FCF/acción negativo"})
    v = NS(veredicto="pass")
    txt = _render_dossiers([(d, v)])
    assert "Desenlace excepcional (ya contado en el bull lo que diga; no suma al E[V]): 1.600 MW" in txt
    assert "Historial de quien asigna el capital: Horizon 1" in txt
    assert "Desenlace excepcional" not in _render_dossiers([(viejo, v)])


def test_prompts_sin_neutralidad_tematica_y_con_mandato():
    from pathlib import Path
    raiz = Path(__file__).resolve().parent.parent / "prompts"
    for nombre in ("pm_v1.md", "analista_metodo.md", "analista_v1.md"):
        txt = (raiz / nombre).read_text(encoding="utf-8")
        assert "power-law" in txt, nombre
        assert "no es ventaja ni desventaja" not in txt and "no es por sí misma ventaja" not in txt, nombre


# ---------------------------------------------------------------- B5: riesgo conjunto

def test_riesgo_idiosincratico_no_se_suma_y_se_marca_el_solapamiento():
    """IA2 H8 (28-12): cinco nombres 'idiosincráticos' sumados como un shock de −5,6%; AI capex y semis solapados
    sumados como pérdidas independientes."""
    from backend.agentes.auditoria_cartera import mapa_exposicion, perdida_por_factor, perdidas_por_nombre
    pesos = {"CSU.TO": 0.095, "DLO": 0.05, "ICHR": 0.02, "MKSI": 0.015, "SMCI": 0.019}
    cargas = {"CSU.TO": {"idiosincratico": 1.0}, "DLO": {"idiosincratico": 1.0, "emergentes_latam": 0.5},
              "ICHR": {"cadena_semis": 1.0, "ai_datacenter_capex": 0.5}, "MKSI": {"cadena_semis": 1.0,
              "ai_datacenter_capex": 0.5}, "SMCI": {"ai_datacenter_capex": 1.0}}
    bears = {"CSU.TO": -0.10, "DLO": -0.47, "ICHR": -0.60, "MKSI": -0.55, "SMCI": -0.62}
    exp = mapa_exposicion(pesos, cargas)
    perd, pn = perdida_por_factor(pesos, cargas, bears), perdidas_por_nombre(pesos, cargas, bears)
    for e in exp:
        e.perdida, e.perdidas_nombre = perd.get(e.factor), pn.get(e.factor, {})
    txt = render_packet(PaquetePM(as_of="2026-12-30", data_cutoff="2026-12-30", equity=1e5, caja_pct=0.6,
                                  etf_pct=0.0, exposicion_supuestos=exp))
    linea = [x for x in txt.splitlines() if "· idiosincratico:" in x][0]
    assert "no es un supuesto común" in linea and "peor caso individual −2.4% del NAV (DLO)" in linea
    assert "si falla" not in linea
    assert "Solapamiento" in txt and "ai_datacenter_capex + cadena_semis: ICHR, MKSI" in txt


# ---------------------------------------------------------------- B4: validar_ips por nombre

def test_validar_ips_devuelve_peso_retorno_bear_y_costo_por_nombre():
    from backend.agentes.runner_semanal import tabla_por_nombre
    t = tabla_por_nombre({"CSU.TO": 0.095, "VLX.L": 0.02, "NUEVO": 0.01},
                         {"CSU.TO": (0.142, -0.10), "VLX.L": (0.131, -0.45)})
    assert [f["ticker"] for f in t["por_nombre"]] == ["CSU.TO", "VLX.L", "NUEVO"]
    assert t["por_nombre"][0]["costo_bear_nav"] == 0.0095 and t["por_nombre"][1]["costo_bear_nav"] == 0.009
    r = t["resumen_por_nombre"]
    assert r["invertido"] == 0.125 and r["costo_bear_total_nav"] == 0.0185 and r["sin_ficha"] == ["NUEVO"]
    assert abs(r["ret_esp_aporte_nav"] - (0.095 * 0.142 + 0.02 * 0.131)) < 1e-4


# ---------------------------------------------------------------- B10: distribución en la mesa

def test_mesa_muestra_promedio_de_cagr_y_parte_del_bull():
    """IA2 H10: IREN 15,3% de CAGR del E[V] pero 0,9% de promedio de CAGR; el bull aporta 51,7% del E[V]."""
    from backend.agentes.packet_pm import _distribucion
    f = NS(puente=NS(precio=13.74, horizonte=3, e_v=21.06, valor_accion={"bull": 72.57, "base": 18.70, "bear": 2.34}),
           escenarios=[NS(nombre="bull", prob=0.15), NS(nombre="base", prob=0.50), NS(nombre="bear", prob=0.35)])
    d = _distribucion(f)
    assert abs(d["bull_share"] - 0.517) < 0.002 and abs(d["cagr_promedio"] - 0.0093) < 0.002
    sin_probs = NS(puente=f.puente, escenarios=[])
    assert _distribucion(sin_probs) == {}


# ---------------------------------------------------------------- B8: precio con su origen

def test_precio_de_la_ficha_y_de_mercado_al_corte():
    from backend.agentes.packet_pm import _precio_con_corte
    pack = PaquetePM(as_of="2026-12-28", data_cutoff="2026-12-28", equity=1e5, caja_pct=0.6, etf_pct=0.0,
                     precios_corte={"0522.HK": 9.86, "DLO": 12.95})
    assert _precio_con_corte(pack, NS(ticker="0522.HK", precio=10.12)) == \
        "US$10.12 (ficha, último latido; mercado al corte US$9.86, -2.6%)"
    assert _precio_con_corte(pack, NS(ticker="DLO", precio=12.94)) == "US$12.94"     # <1%: uno solo
    assert _precio_con_corte(pack, NS(ticker="ON", precio=50.0)) == "US$50.00"        # sin precio de mercado


# ---------------------------------------------------------------- A6: registro de cada llamada

def test_registro_guarda_input_herramientas_y_salida(tmp_path):
    import gzip
    import json
    from backend.agentes import registro_corridas as rc
    llamadas = []
    hs = rc.envolver_manejadores({"validar_ips": lambda e: '{"admisible": true}'}, llamadas)
    assert hs["validar_ips"]({"pesos": {"ON": 0.02}}) == '{"admisible": true}'
    meta = AgentMeta(agent="pm", prompt_version="pm_v1", model="claude-opus-5-5", cost_usd=1.23)
    p = rc.guardar("pm", system="SYS", user=[{"type": "text", "text": "PAQUETE"}, {"type": "text", "text": "instr"}],
                   salida={"operar_ahora": True}, meta=meta, herramientas=llamadas, raiz=tmp_path)
    reg = json.loads(gzip.open(p, "rt", encoding="utf-8").read())
    assert reg["user"] == "PAQUETE\ninstr" and reg["modelo"] == "claude-opus-5-5" and reg["costo_usd"] == 1.23
    assert reg["herramientas"][0]["tool"] == "validar_ips" and reg["herramientas"][0]["entrada"] == {"pesos": {"ON": 0.02}}
    assert reg["salida"] == {"operar_ahora": True} and len(reg["system_sha256"]) == 64
    assert rc.guardar("pm", system="x", user=object(), salida=None, raiz=tmp_path) is None   # nunca tumba la decisión


# ---------------------------------------------------------------- A5: rotación semanal

def test_rotacion_se_acumula_en_la_semana(tmp_path):
    """El IPS dice turnover_max_semana (25%) y el gate lo medía por corrida. Ahora suma lo ya autorizado en la semana."""
    ips = IPS({**_ips().cfg, "turnover_max_semana": 0.25})
    ld = LedgerDecisiones(path=tmp_path / "ld.jsonl")
    ld.registrar_cartera(ciclo="2026-12-28", operar_ahora=True, razon_timing="r", cartera_previa={"A": 0.20},
                         cartera_deseada={"B": 0.20}, cartera_autorizada={"B": 0.20}, caja_final=0.8,
                         deeps_pedidos=[], clip="none")
    assert ld.rotacion_en_semana(date.today()) == 0.20
    orq = OrquestadorDecision(ips, ld)
    # otra rotación de 10% en la misma semana: 20% + 10% = 30% > 25% → el aumento no pasa
    res = orq.procesar(_dec([_acc("B", "recortar", 0.10), _acc("C", "comprar", 0.10)]),
                       cartera_actual={"B": 0.20}, caja_actual=0.80, contexto=_ctx("B", "C"), ciclo="2026-12-30")
    assert "C" not in res.pesos_finales and res.pesos_finales.get("B") == 0.10
    assert any("rotación de la semana" in (h.detalle or "") for h in res.holguras)


# ---------------------------------------------------------------- B11: noticias

def test_novedades_filtran_emisor_duplicados_y_titulares_de_precio():
    """IA2 H12: HBM con noticias de memoria HBM, ENS de otra empresa, titulares repetidos de IREN y titulares que
    solo describen la cotización (HIMS)."""
    from datetime import datetime
    from backend.agentes.novedades_post_deep import novedades_post_deep
    pub = datetime(2026, 12, 27, 12, 0)
    it = lambda t, fuente="Yahoo": NS(titulo=t, publicado=pub, fuente=fuente, categoria=None)   # noqa: E731
    news = {"HBM": [it("Samsung ramps HBM4 output for Nvidia"), it("Hudbay Minerals closes Copper World financing")],
            "ENS": [it("ENS Ltd bags order from Indian Railways"), it("EnerSys completes Bren-Tronics acquisition")],
            "IREN": [it("IREN signs Microsoft Horizon 2 contract", "Google News"),
                     it("IREN signs Microsoft Horizon 2 contract - Reuters", "Google News")],
            "HIMS": [it("Hims & Hers shares plunge 12% on Tuesday"), it("Why Hims & Hers stock is soaring today"),
                     it("Hims & Hers launches weight-loss program in Canada")]}
    fichas = {tk: NS(fecha_deep="2026-12-20", conocido_hasta=None, nombre=None) for tk in news}
    nombres = {"HBM": ["Hudbay Minerals Inc."], "ENS": ["EnerSys"], "IREN": ["IREN Limited"],
               "HIMS": ["Hims & Hers Health, Inc."]}
    out = novedades_post_deep(fichas, news_fn=lambda t, n: news[t], filings_fn=lambda t: [], nombres=nombres,
                              max_titulares=5)
    assert [x.split(" ", 1)[1] for x in out["HBM"]] == ["Hudbay Minerals closes Copper World financing"]
    assert [x.split(" ", 1)[1] for x in out["ENS"]] == ["EnerSys completes Bren-Tronics acquisition"]
    assert len(out["IREN"]) == 1
    assert [x.split(" ", 1)[1] for x in out["HIMS"]] == ["Hims & Hers launches weight-loss program in Canada"]
    # sin nombres para un ticker: no se filtra por emisor (criterio anterior)
    sin = novedades_post_deep({"HBM": fichas["HBM"]}, news_fn=lambda t, n: news[t], filings_fn=lambda t: [])
    assert len(sin["HBM"]) == 2


def test_ticker_corto_suelto_no_alcanza_y_onsemi_cuenta():
    from backend.agentes.noticias_monitor import alias_empresa
    from backend.agentes.novedades_post_deep import _nombra
    al_on = alias_empresa(["ON Semiconductor Corp"])
    assert "onsemi" in al_on
    assert _nombra("onsemi wins SiC supply deal with Vitesco", "ON", al_on, "Yahoo")
    assert not _nombra("Turn ON the lights: grid stocks to watch", "ON", al_on, "Yahoo")
    assert _nombra("EnerSys (ENS) beats estimates", "ENS", alias_empresa(["EnerSys"]), "Yahoo")
    assert _nombra("NYSE: HBM files technical report", "HBM", alias_empresa(["Hudbay Minerals Inc."]), "Yahoo")


# ---------------------------------------------------------------- A1: órdenes → apertura de la próxima sesión

def _paper_mem():
    from sqlalchemy import create_engine
    from sqlalchemy.orm import Session
    from backend.ledger import core
    from backend.ledger.models import crear_tablas
    eng = create_engine("sqlite:///:memory:", future=True)
    crear_tablas(eng)
    s = Session(eng, future=True)
    core.depositar(s, 100_000.0, date(2026, 12, 1))
    core.registrar_fill(s, ticker="WATR.L", lado="buy", shares=1000, precio=3.0, fecha_fill=date(2026, 12, 2))
    return s


def test_orden_se_llena_a_la_apertura_siguiente_con_costo():
    """IA2 H1: WATR.L se llenó el 28-12 al cierre del 24-12 (Londres cerrado) y DLO al cierre del mismo día de la
    decisión. Ahora: la decisión deja órdenes; se llenan a la apertura de la primera sesión POSTERIOR, con costo."""
    from datetime import datetime
    from backend.agentes.orquestador_decision import ResultadoDecision
    from backend.agentes.paper_pm import ejecutar, llenar_pendientes, ordenes_pendientes
    from backend.ledger import core
    s = _paper_mem()
    res = ResultadoDecision(pesos_objetivo={}, pesos_finales={"DLO": 0.05}, caja_final=0.95, clip="none",
                            no_action=False)
    r = ejecutar(s, res, precios={"WATR.L": 3.0, "DLO": 12.82}, diferido=True, ciclo="2026-12-28",
                 fecha_decision=datetime(2026, 12, 28, 21, 55))
    assert not r.fills and {(o["ticker"], o["lado"]) for o in r.ordenes} == {("WATR.L", "sell"), ("DLO", "buy")}
    assert "WATR.L" in core.proyectar(s, {})["posiciones"]            # nada se movió todavía

    def _ap(tk, despues_de):
        assert despues_de == date(2026, 12, 28)
        return {"DLO": {"fecha": date(2026, 12, 29), "apertura_usd": 13.00, "apertura_nativa": 13.00,
                        "moneda": "USD", "fx": 1.0},
                "WATR.L": None}[tk]                                   # Londres: la sesión todavía no está
    out = llenar_pendientes(s, apertura_fn=_ap, hoy=date(2026, 12, 29))
    assert [f["ticker"] for f in out["fills"]] == ["DLO"] and out["pendientes"][0]["ticker"] == "WATR.L"
    fill = s.query(__import__("backend.ledger.models", fromlist=["NxFill"]).NxFill).filter_by(ticker="DLO").one()
    assert fill.fecha_fill == date(2026, 12, 29) and abs(fill.precio - 13.00 * 1.001) < 1e-9 and fill.slippage_bps == 10
    assert fill.fecha_decision == datetime(2026, 12, 28, 21, 55)
    assert [o.ticker for o in ordenes_pendientes(s)] == ["WATR.L"]
    # idempotente: correr de nuevo no vuelve a llenar DLO
    assert llenar_pendientes(s, apertura_fn=_ap, hoy=date(2026, 12, 29))["fills"] == []
    # extranjera: 25 bps; venta por debajo de la apertura
    out2 = llenar_pendientes(s, apertura_fn=lambda tk, d: {"fecha": date(2026, 12, 29), "apertura_usd": 3.1,
                                                           "apertura_nativa": 2.47, "moneda": "GBp", "fx": 1.255},
                             hoy=date(2026, 12, 30))
    assert out2["fills"][0]["precio"] == round(3.1 * (1 - 0.0025), 4)


def test_nueva_decision_reemplaza_pendientes_y_la_salida_tier_a_solo_las_suyas():
    from datetime import datetime
    from backend.agentes.orquestador_decision import ResultadoDecision
    from backend.agentes.paper_pm import ejecutar, ordenes_pendientes
    s = _paper_mem()
    R = lambda p: ResultadoDecision(pesos_objetivo={}, pesos_finales=p, caja_final=0.0, clip="none", no_action=False)  # noqa: E731
    ejecutar(s, R({"WATR.L": 0.03, "DLO": 0.05}), precios={"WATR.L": 3.0, "DLO": 12.8}, diferido=True, ciclo="c1",
             fecha_decision=datetime(2026, 12, 26, 22, 0))
    assert {o.ticker for o in ordenes_pendientes(s)} == {"DLO"}
    # salida tier A de WATR.L: cancela solo lo de WATR.L (no hay) → la compra de DLO sigue
    ejecutar(s, R({"DLO": 0.0}), precios={"WATR.L": 3.0, "DLO": 12.8}, diferido=True, ciclo="tierA",
             reemplaza="mismos", fecha_decision=datetime(2026, 12, 27, 3, 0))
    assert {(o.ticker, o.lado) for o in ordenes_pendientes(s)} == {("DLO", "buy"), ("WATR.L", "sell")}
    # una decisión nueva del PM que opera reemplaza TODO lo pendiente
    ejecutar(s, R({"WATR.L": 0.03, "VLX.L": 0.02}), precios={"WATR.L": 3.0, "VLX.L": 0.5, "DLO": 12.8},
             diferido=True, ciclo="c2", fecha_decision=datetime(2026, 12, 28, 22, 0))
    assert {o.ticker for o in ordenes_pendientes(s)} == {"VLX.L"}
    # una decisión sin órdenes (no opera) no toca lo pendiente
    ejecutar(s, R({"WATR.L": 0.03}), precios={"WATR.L": 3.0}, diferido=True, ciclo="c3")
    assert {o.ticker for o in ordenes_pendientes(s)} == {"VLX.L"}


def test_orden_sin_sesion_en_7_dias_se_cancela():
    from datetime import datetime
    from backend.agentes.orquestador_decision import ResultadoDecision
    from backend.agentes.paper_pm import ejecutar, llenar_pendientes, ordenes_pendientes
    s = _paper_mem()
    ejecutar(s, ResultadoDecision(pesos_objetivo={}, pesos_finales={"WATR.L": 0.03, "ZZZ": 0.02}, caja_final=0.0,
                                  clip="none", no_action=False),
             precios={"WATR.L": 3.0, "ZZZ": 1.0}, diferido=True, ciclo="c1", fecha_decision=datetime(2026, 12, 1, 22))
    out = llenar_pendientes(s, apertura_fn=lambda tk, d: None, hoy=date(2026, 12, 10))
    assert out["canceladas"][0]["ticker"] == "ZZZ" and not ordenes_pendientes(s)


def test_apertura_real_usa_la_fecha_local_de_la_plaza(monkeypatch):
    """La sesión de Hong Kong del 29-12 abre 01:30 UTC; la de Sídney del 30-12 abre 23:00 UTC del 29-12. La fecha que
    cuenta es la LOCAL (gmtoffset), y solo una sesión POSTERIOR a la fecha de la decisión."""
    from datetime import datetime, timezone
    import backend.services.market_data as md
    from backend.agentes.paper_pm import apertura_real
    ts = lambda y, m, d, h, mi: int(datetime(y, m, d, h, mi, tzinfo=timezone.utc).timestamp())  # noqa: E731
    payload = {"chart": {"result": [{"meta": {"gmtoffset": 39600, "currency": "AUD"},
                                     "timestamp": [ts(2026, 12, 28, 23, 0), ts(2026, 12, 29, 23, 0)],
                                     "indicators": {"quote": [{"open": [1.0, 1.2], "close": [1.1, 1.3]}]}}]}}
    monkeypatch.setattr(md, "_fetch_yahoo_chart", lambda *a, **k: payload)
    monkeypatch.setattr(md, "fx_a_usd", lambda c: 0.65)
    ap = apertura_real("XYZ.AX", date(2026, 12, 29))      # la decisión fue el 29 (UTC) → la sesión del 30 local
    assert ap["fecha"] == date(2026, 12, 30) and ap["apertura_nativa"] == 1.2 and abs(ap["apertura_usd"] - 0.78) < 1e-9
    assert apertura_real("XYZ.AX", date(2026, 12, 30)) is None
