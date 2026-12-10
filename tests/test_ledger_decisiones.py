"""Tests del ledger de decisiones del PM (v2 Fase 4, doc 55). Append-only, sin API."""
from datetime import date

from backend.agentes.ledger_decisiones import LedgerDecisiones
from backend.agentes.schemas import (
    AgentMeta,
    AuditObjecion,
    AuditReport,
    Falsador,
    PMAccion,
)


def _accion(ticker="OKLO", peso=0.1, conv_fecha="2026-12-01", conviccion=0.6) -> PMAccion:
    return PMAccion(
        ticker=ticker, accion="comprar", peso_objetivo=peso, conviccion_0_1=conviccion,
        por_que_ese_tamano="convicción media, burden tolerable",
        tesis="despliegue de SMRs con offtake contratado",
        falsador=Falsador(afirmacion="pierde el contrato con el DoE", fecha_limite=conv_fecha,
                          que_lo_mataria="cancelación anunciada"),
        que_me_haria_vender="dilución > 20% sin hito", dossier_hash="abc123")


def _ledger(tmp_path) -> LedgerDecisiones:
    return LedgerDecisiones(path=tmp_path / "ld.jsonl")


def test_registrar_devuelve_id_y_es_append(tmp_path):
    ld = _ledger(tmp_path)
    id1 = ld.registrar_decision(_accion("OKLO", conviccion=0.7), ciclo="2026-10-27")
    id2 = ld.registrar_decision(_accion("MP", conviccion=0.5), ciclo="2026-10-27")
    assert id1 != id2
    ds = ld.decisiones()
    assert [d.ticker for d in ds] == ["OKLO", "MP"]
    assert ds[0].conviccion_0_1 == 0.7 and ds[0].clip == "none"


def test_b5_registra_y_recupera_decision_de_cartera(tmp_path):
    # B5 (triangulación 2026-12-09): la decisión a nivel CARTERA (razon_timing + plan + deeps) se persiste y se
    # recupera — antes solo vivía en el stdout y se perdía. El caso caja (operar_ahora=False) también se guarda.
    ld = _ledger(tmp_path)
    assert ld.ultima_cartera() is None
    ld.registrar_cartera(ciclo="2026-12-09", operar_ahora=False,
                         razon_timing="83% caja deliberada: nada en zona; amplío con deeps",
                         cartera_previa={"ICHR": 0.05, "SANM": 0.07}, cartera_deseada={"ICHR": 0.07, "SANM": 0.07},
                         cartera_autorizada={"ICHR": 0.05, "SANM": 0.07}, caja_final=0.88,
                         deeps_pedidos=["crwv", "hims"], clip="none", restricciones=["max_ops_semana"])
    c = ld.ultima_cartera()
    assert c is not None and c.operar_ahora is False and "83% caja" in c.razon_timing
    assert c.deeps_pedidos == ["CRWV", "HIMS"] and c.restricciones == ["max_ops_semana"]
    assert c.caja_final == 0.88 and c.cartera_deseada["ICHR"] == 0.07
    # no contamina las decisiones por ticker
    assert ld.decisiones() == []


def test_clip_marca_pm_clip(tmp_path):
    ld = _ledger(tmp_path)
    ld.registrar_decision(_accion("OKLO", peso=0.25), ciclo="c",
                          peso_resultante=0.20, clip="local_simple")
    d = ld.decisiones()[0]
    assert d.peso_objetivo == 0.25 and d.peso_resultante == 0.20 and d.clip == "local_simple"


def test_memoria_por_ticker_conserva_original_y_ultima(tmp_path):
    """Capa 1 (Parte C §2): la tesis ORIGINAL (primera decisión, inmutable) se conserva aunque la ÚLTIMA
    cambie — anti-deriva. Devuelve también el falsador vigente."""
    ld = _ledger(tmp_path)
    a1 = PMAccion(ticker="OKLO", accion="comprar", peso_objetivo=0.05, conviccion_0_1=0.6,
                  por_que_ese_tamano="entrada", tesis="TESIS ORIGINAL: SMR con offtake",
                  falsador=Falsador(afirmacion="pierde DoE", fecha_limite="2027-01-01", que_lo_mataria="x"),
                  que_me_haria_vender="y", dossier_hash="h1")
    a2 = PMAccion(ticker="OKLO", accion="aumentar", peso_objetivo=0.10, conviccion_0_1=0.8,
                  por_que_ese_tamano="más convicción", tesis="TESIS NUEVA: aceleró el backlog",
                  falsador=Falsador(afirmacion="se frena el backlog", fecha_limite="2027-06-01", que_lo_mataria="z"),
                  que_me_haria_vender="w", dossier_hash="h2")
    ld.registrar_decision(a1, ciclo="2026-10-01")
    ld.registrar_decision(a2, ciclo="2026-11-01")
    m = ld.memoria_por_ticker()["OKLO"]
    assert m["original"]["tesis"].startswith("TESIS ORIGINAL") and m["original"]["ciclo"] == "2026-10-01"
    assert m["ultima"]["accion"] == "aumentar" and m["ultima"]["conviccion"] == 0.8
    assert m["ultima"]["tesis"].startswith("TESIS NUEVA") and m["ultima"]["ciclo"] == "2026-11-01"
    assert m["falsador"]["afirmacion"] == "se frena el backlog" and m["falsador"]["fecha"] == "2027-06-01"


def test_memoria_resetea_original_tras_salida(tmp_path):
    """r13 B3: la tesis ORIGINAL es la del EPISODIO vigente — tras una salida total, una re-entrada arranca un
    original nuevo (no queda pegada la del episodio anterior)."""
    def _a(accion, peso, tesis, h):
        return PMAccion(ticker="OKLO", accion=accion, peso_objetivo=peso, conviccion_0_1=0.7,
                        por_que_ese_tamano="e", tesis=tesis,
                        falsador=Falsador(afirmacion="a", fecha_limite="2027-01-01", que_lo_mataria="b"),
                        que_me_haria_vender="c", dossier_hash=h)
    ld = _ledger(tmp_path)
    ld.registrar_decision(_a("comprar", 0.08, "EPISODIO 1", "h1"), ciclo="2026-09-01")
    ld.registrar_decision(_a("vender", 0.0, "salida", "h1"), ciclo="2026-10-01", peso_resultante=0.0)
    ld.registrar_decision(_a("comprar", 0.06, "EPISODIO 2", "h2"), ciclo="2026-11-01")
    m = ld.memoria_por_ticker()["OKLO"]
    assert m["original"]["tesis"] == "EPISODIO 2"       # reseteó tras la salida, no quedó en EPISODIO 1
    assert m["ultima"]["accion"] == "comprar" and m["ultima"]["ejecutada"] is True


def test_memoria_venta_no_ejecutada_no_cierra_episodio(tmp_path):
    # r13 #4: una venta NO ejecutada (bloqueada / operar_ahora=False) NO cierra el episodio — la tenencia sigue
    # viva y la tesis original se conserva (antes la borraba y el próximo aumento figuraba como original nuevo).
    def _a(accion, peso, tesis):
        return PMAccion(ticker="OKLO", accion=accion, peso_objetivo=peso, conviccion_0_1=0.7,
                        por_que_ese_tamano="e", tesis=tesis,
                        falsador=Falsador(afirmacion="a", fecha_limite="2027-01-01", que_lo_mataria="b"),
                        que_me_haria_vender="c", dossier_hash="h1")
    ld = _ledger(tmp_path)
    ld.registrar_decision(_a("comprar", 0.08, "ORIGINAL"), ciclo="c1")
    ld.registrar_decision(_a("vender", 0.0, "intento de salida"), ciclo="c2", ejecutada=False)  # NO ejecutada
    ld.registrar_decision(_a("aumentar", 0.10, "aumento"), ciclo="c3")
    m = ld.memoria_por_ticker()["OKLO"]
    assert m["original"]["tesis"] == "ORIGINAL"         # el episodio NO se cerró (la venta no se ejecutó)


def test_memoria_falsador_resuelto_no_marca_vencido(tmp_path):
    # r13 #5: un falsador RESUELTO no queda "VENCIDO" para siempre; y una fecha no-ISO no "vence" por comparar texto.
    from datetime import date
    ld = _ledger(tmp_path)
    did = ld.registrar_decision(_accion("OKLO", conv_fecha="2020-01-01"), ciclo="c")   # falsador con fecha pasada
    m = ld.memoria_por_ticker(hoy=date(2026, 12, 9))["OKLO"]
    assert m["falsador"]["vencido"] is True and m["falsador"]["resuelto"] is False   # vencido, sin resolver
    ld.resolver_falsador(did, "no_disparado")           # la tesis se sostuvo
    m2 = ld.memoria_por_ticker(hoy=date(2026, 12, 9))["OKLO"]
    assert m2["falsador"]["resuelto"] is True and m2["falsador"]["vencido"] is False  # ya no "VENCIDO"


def test_objeciones_auditor_se_registran(tmp_path):
    ld = _ledger(tmp_path)
    audit = AuditReport(
        meta=AgentMeta(agent="auditor", prompt_version="v1", model="claude-opus-5-5"),
        objeciones=[AuditObjecion(tipo="concentracion", detalle="3 nombres = 1 apuesta nuclear",
                                  severidad="alta")],
        devuelve_al_pm=True)
    ld.registrar_decision(_accion(), ciclo="c", auditoria=audit)
    d = ld.decisiones()[0]
    assert len(d.objeciones_auditor) == 1 and d.objeciones_auditor[0].tipo == "concentracion"


def test_pendientes_solo_vencidos_sin_resolver(tmp_path):
    ld = _ledger(tmp_path)
    vencido = ld.registrar_decision(_accion("OKLO", conv_fecha="2026-01-01"), ciclo="c")
    futuro = ld.registrar_decision(_accion("MP", conv_fecha="2027-01-01"), ciclo="c")
    pend = ld.pendientes(hoy=date(2026, 10, 27))
    assert [d.decision_id for d in pend] == [vencido]
    assert futuro not in [d.decision_id for d in pend]
    # al resolver, deja de estar pendiente
    ld.resolver_falsador(vencido, "no_disparado")
    assert ld.pendientes(hoy=date(2026, 10, 27)) == []


def test_metricas_brier_y_hit_rate_por_bucket(tmp_path):
    ld = _ledger(tmp_path)
    # alta convicción (0.8) que se sostiene → buena calibración
    a = ld.registrar_decision(_accion("OKLO", conviccion=0.8), ciclo="c")
    # alta convicción (0.9) que se FALSA → mala calibración
    b = ld.registrar_decision(_accion("MP", conviccion=0.9), ciclo="c")
    ld.resolver_falsador(a, "no_disparado")   # outcome=1, pred=0.8 → (0.2)^2=0.04
    ld.resolver_falsador(b, "disparado")       # outcome=0, pred=0.9 → (0.9)^2=0.81
    m = ld.metricas()
    assert m.n_resueltos == 2
    assert m.brier == round((0.04 + 0.81) / 2, 4)
    assert m.hit_rate_falsadores == 0.5        # 1 de 2 falsadores se disparó
    alta = next(b for b in m.por_bucket if b.bucket == "alta")
    assert alta.n == 2 and alta.sostenidos == 1 and alta.falsados == 1


def test_metricas_vacias_sin_resueltos(tmp_path):
    ld = _ledger(tmp_path)
    ld.registrar_decision(_accion(), ciclo="c")
    m = ld.metricas()
    assert m.n_resueltos == 0 and m.brier is None and m.hit_rate_falsadores is None


def test_resolver_objecion_se_proyecta(tmp_path):
    ld = _ledger(tmp_path)
    did = ld.registrar_decision(_accion(), ciclo="c")
    ld.resolver_objecion(did, 0, "acertada")
    ld.resolver_objecion(did, 0, "errada")     # otra objeción puntuada (idx distinto en la práctica)
    m = ld.metricas()
    assert m.objeciones_resueltas == 2 and m.objeciones_acertadas == 1


def test_persistencia_releyendo_desde_disco(tmp_path):
    ruta = tmp_path / "ld.jsonl"
    LedgerDecisiones(path=ruta).registrar_decision(_accion(conviccion=0.7), ciclo="c")
    # un ledger nuevo sobre el mismo archivo ve la decisión (la verdad vive en el log)
    assert len(LedgerDecisiones(path=ruta).decisiones()) == 1


# --------------------------------------------------------------------------- D1: persistencia + Brier de bull

_BULL = {"prob": 0.3, "prob_implicita": 0.63, "horizonte_fecha": "2027-01-01",
         "escenarios": [{"nombre": "bull", "metrica_terminal": 9e8, "multiplo_salida": 8, "anios": 1, "prob": 0.3}]}


def test_persiste_snapshot_del_puente():
    from backend.agentes.ledger_decisiones import LedgerDecisiones
    import tempfile
    from pathlib import Path
    with tempfile.TemporaryDirectory() as tmp:
        ld = LedgerDecisiones(path=Path(tmp) / "ld.jsonl")
        did = ld.registrar_decision(_accion("RGTI"), ciclo="c", bull=_BULL)
        d = {x.decision_id: x for x in ld.decisiones()}[did]
        assert d.prob_bull == 0.3 and d.prob_bull_implicita == 0.63
        assert d.horizonte_bull_fecha == "2027-01-01" and len(d.escenarios) == 1


def test_pendientes_bull_solo_vencidos_sin_resolver(tmp_path):
    from backend.agentes.ledger_decisiones import LedgerDecisiones
    from datetime import date
    ld = LedgerDecisiones(path=tmp_path / "ld.jsonl")
    vencido = ld.registrar_decision(_accion("A"), ciclo="c", bull={**_BULL, "horizonte_fecha": "2026-01-01"})
    ld.registrar_decision(_accion("B"), ciclo="c", bull={**_BULL, "horizonte_fecha": "2027-06-01"})
    pend = ld.pendientes_bull(date(2026, 10, 30))
    assert [p.decision_id for p in pend] == [vencido]          # solo el vencido
    ld.resolver_bull(vencido, "materializado")
    assert ld.pendientes_bull(date(2026, 10, 30)) == []        # ya resuelto


def test_brier_bull_se_calcula(tmp_path):
    from backend.agentes.ledger_decisiones import LedgerDecisiones
    ld = LedgerDecisiones(path=tmp_path / "ld.jsonl")
    a = ld.registrar_decision(_accion("A"), ciclo="c", bull={**_BULL, "prob": 0.3})
    b = ld.registrar_decision(_accion("B"), ciclo="c", bull={**_BULL, "prob": 0.8})
    ld.resolver_bull(a, "no_materializado")    # outcome=0, pred=0.3 → 0.09
    ld.resolver_bull(b, "materializado")       # outcome=1, pred=0.8 → 0.04
    m = ld.metricas()
    assert m.n_bull_resueltos == 2 and abs(m.brier_bull - (0.09 + 0.04) / 2) < 1e-9
    # el Brier de FALSADORES es independiente (no se mezcla)
    assert m.n_resueltos == 0 and m.brier is None


def test_sin_bull_no_rompe_metricas(tmp_path):
    from backend.agentes.ledger_decisiones import LedgerDecisiones
    ld = LedgerDecisiones(path=tmp_path / "ld.jsonl")
    ld.registrar_decision(_accion("A"), ciclo="c")             # decisión legacy sin bull
    m = ld.metricas()
    assert m.brier_bull is None and m.n_bull_resueltos == 0
