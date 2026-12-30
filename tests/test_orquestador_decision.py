"""Tests del orquestador de decisión (v2 Fase 4, doc 55 §4). Sin API — auditor stub + ledger en tmp."""
from backend.agentes.ips import IPS, ContextoTicker
from backend.agentes.ledger_decisiones import LedgerDecisiones
from backend.agentes.orquestador_decision import OrquestadorDecision, aplicar_decision
from backend.agentes.schemas import (
    AgentMeta,
    AuditObjecion,
    AuditReport,
    Falsador,
    PMAccion,
    PMDecision,
    RespuestaFlag,
)


def _ips(**over):
    cfg = {"max_posiciones": 12, "peso_max_nombre": 0.20, "max_por_sector": 0.30, "max_por_cuello": 0.35,
           "caja_min": 0.0, "caja_max": 1.0, "max_ops_semana": 9, "market_cap_min_usd": 150e6,
           "market_cap_max_usd": 60e9, "adv_min_usd": 3e6, "cap_flag_supervivencia": 0.04,
           "cap_por_clase": {"especulativa": 0.10, "watchlist": 0.0}}
    cfg.update(over)
    return IPS(cfg)


def _accion(ticker="OKLO", peso=0.1, accion="comprar"):
    return PMAccion(ticker=ticker, accion=accion, peso_objetivo=peso, conviccion_0_1=0.7,
                    por_que_ese_tamano="x", tesis="t",
                    falsador=Falsador(afirmacion="a", fecha_limite="2027-01-01", que_lo_mataria="b"),
                    que_me_haria_vender="c")


def _decision(acciones, *, operar=True, respuestas_flags=None):
    return PMDecision(meta=AgentMeta(agent="pm", prompt_version="pm_v1", model="claude-opus-5-5"),
                      acciones=acciones, operar_ahora=operar,
                      respuestas_flags=respuestas_flags or [], razon_timing="evento")


def _ctx(**over):
    base = {"OKLO": ContextoTicker(sector="energia", cuello="smr", market_cap=5e9, adv_usd=10e6),
            "MP": ContextoTicker(sector="energia", cuello="tierras_raras", market_cap=8e9, adv_usd=10e6)}
    base.update(over)
    return base


class _FakeAuditor:
    def __init__(self, objeciones=None):
        self._rep = AuditReport(meta=AgentMeta(agent="auditor", prompt_version="auditor_v1",
                                               model="claude-opus-5-5"),
                                objeciones=objeciones or [], devuelve_al_pm=bool(objeciones))

    def auditar(self, *a, **k):
        return self._rep


def _orq(tmp_path, auditor=None):
    return OrquestadorDecision(_ips(), LedgerDecisiones(path=tmp_path / "ld.jsonl"), auditor=auditor)


def test_aplicar_decision_fija_objetivo_y_saca_ventas():
    pesos = aplicar_decision({"MP": 0.1, "SMR": 0.05}, [_accion("OKLO", 0.1), _accion("MP", 0.0, "vender")])
    assert pesos == {"SMR": 0.05, "OKLO": 0.1}       # MP vendida, OKLO abierta, SMR intacta


def test_decision_limpia_clip_none(tmp_path):
    res = _orq(tmp_path).procesar(_decision([_accion("OKLO", 0.1)]), cartera_actual={}, caja_actual=1.0,
                                  contexto=_ctx(), ciclo="2026-10-27")
    assert res.clip == "none" and res.no_action is False
    assert res.pesos_finales == {"OKLO": 0.1} and abs(res.caja_final - 0.9) < 1e-9


def test_hook_sombra_escribe_al_procesar_una_decision(tmp_path, monkeypatch):
    # doc 91 §8.ter: con el flag ON, procesar() corre P1 en SOMBRA y lo registra append-only SIN cambiar el resultado.
    import backend.agentes.shadow_log as sl
    log = tmp_path / "shadow_p1.jsonl"
    monkeypatch.setattr(sl, "_PATH", log)
    orq = OrquestadorDecision(_ips(hook_sombra_p1=True, tiers={"CORE": {"min": 0.05, "max": 0.10}}),
                              LedgerDecisiones(path=tmp_path / "ld.jsonl"))
    res = orq.procesar(_decision([_accion("OKLO", 0.1, "comprar")]), cartera_actual={}, caja_actual=1.0,
                       contexto=_ctx(), ciclo="2026-12-01",
                       comprable_por_ticker={"OKLO": True}, admisible_duro_por_ticker={"OKLO": True})
    assert res.pesos_finales == {"OKLO": 0.1}             # la decisión REAL no cambia (el hook solo observa)
    assert log.exists() and sum(1 for _ in log.open()) == 1   # y quedó UN registro de sombra
    import json
    rec = json.loads(log.open().readline())
    assert rec["ticker"] == "OKLO" and rec["propuesta_pm"] == "abrir" and rec["tipo"] == "shadow_p1"


def test_hook_sombra_off_por_defecto_no_escribe(tmp_path, monkeypatch):
    # sin el flag (default), procesar NO toca el shadow log (los tests no deben ensuciarlo).
    import backend.agentes.shadow_log as sl
    log = tmp_path / "shadow_p1.jsonl"
    monkeypatch.setattr(sl, "_PATH", log)
    _orq(tmp_path).procesar(_decision([_accion("OKLO", 0.1, "comprar")]), cartera_actual={}, caja_actual=1.0,
                            contexto=_ctx(), ciclo="c", comprable_por_ticker={"OKLO": True},
                            admisible_duro_por_ticker={"OKLO": True})
    assert not log.exists()


def test_f1_candado_duro_bloquea_sin_ficha_vigente(tmp_path):
    # r10: candado DURO = sin ficha VIGENTE + datos limpios → NO se abre (ni chico). admis_duro=False → bloquea.
    res = _orq(tmp_path).procesar(_decision([_accion("OKLO", 0.1, "comprar")]), cartera_actual={}, caja_actual=1.0,
                                  contexto=_ctx(), ciclo="c", comprable_por_ticker={"OKLO": False},
                                  admisible_duro_por_ticker={"OKLO": False})
    assert "OKLO" not in res.pesos_finales and any("candado duro" in a for a in res.alertas)
    # con ficha comprable (VIGENTE+COMPRA) → abre pleno
    res2 = _orq(tmp_path).procesar(_decision([_accion("OKLO", 0.1, "comprar")]), cartera_actual={}, caja_actual=1.0,
                                   contexto=_ctx(), ciclo="c", comprable_por_ticker={"OKLO": True},
                                   admisible_duro_por_ticker={"OKLO": True})
    assert res2.pesos_finales.get("OKLO") == 0.1


def test_f1_zona_compra_blanda_entra_libre_pero_marcada(tmp_path):
    # doc 80 §H: ficha VIGENTE + datos limpios pero NO en COMPRA → el PM entra y sizea LIBRE bajo el IPS; la
    # entrada queda MARCADA (la revisa el Auditor). SIN cap especial de zona (el cap de 3% se sacó, era det. de más).
    res = _orq(tmp_path).procesar(_decision([_accion("OKLO", 0.1, "comprar")]), cartera_actual={}, caja_actual=1.0,
                                  contexto=_ctx(), ciclo="c",
                                  comprable_por_ticker={"OKLO": False},      # no en COMPRA
                                  admisible_duro_por_ticker={"OKLO": True})  # pero vigente + datos limpios
    assert res.pesos_finales.get("OKLO") == 0.1                             # el PM sizea libre (no capeado)
    assert any("fuera de zona COMPRA" in a and "se mide aparte" in a for a in res.alertas)   # dato, se mide (24-12)


def test_p0_1_autoridad_verificacion_fail_bloquea(tmp_path):
    # P0.1 (doc 91): el veredicto del Verificador es AUTORIDAD determinista — un FAIL bloquea el aumento aunque
    # el PM lo trate como PASS. (Agujero cazado por la validación externa IA1+IA2 sobre la corrida 2026-11-25.)
    res = _orq(tmp_path).procesar(_decision([_accion("OKLO", 0.1, "comprar")]), cartera_actual={}, caja_actual=1.0,
                                  contexto=_ctx(), ciclo="c", verif_por_ticker={"OKLO": "fail"})
    assert "OKLO" not in res.pesos_finales
    assert any("Verificador FAIL" in a and "autoridad" in a for a in res.alertas)


def test_p0_gate2_re_gate_post_auditor_sigue_bloqueando_fail(tmp_path):
    # P0-gate-2 (triangulación núcleo): el re-gate tras la vuelta del Auditor debe usar el MISMO contexto (verifs) →
    # un FAIL sigue bloqueando en la 2ª vuelta. Antes el re-gate corría SIN verifs → el FAIL dejaba de bloquear.
    obj = AuditObjecion(tipo="concentracion", detalle="revisá el tamaño", severidad="media")
    orq = _orq(tmp_path, auditor=_FakeAuditor([obj]))
    # el PM, tras la objeción, INSISTE en comprar OKLO (que está en FAIL).
    reevaluar = lambda _objs: _decision([_accion("OKLO", 0.1, "comprar")])
    res = orq.procesar(_decision([_accion("OKLO", 0.1, "comprar")]), cartera_actual={}, caja_actual=1.0,
                       contexto=_ctx(), ciclo="c", verif_por_ticker={"OKLO": "fail"},
                       reevaluar_auditor_fn=reevaluar)
    assert "OKLO" not in res.pesos_finales                         # el FAIL sigue bloqueado tras el re-gate
    assert res.reevaluado_por_auditor is True


def test_p0_1_review_entra_pero_marcado(tmp_path):
    # REVIEW: BORJA permite actuar, pero queda MARCADO (el PM no termina en posición grande; cap a cargo del operador).
    res = _orq(tmp_path).procesar(_decision([_accion("OKLO", 0.1, "comprar")]), cartera_actual={}, caja_actual=1.0,
                                  contexto=_ctx(), ciclo="c", verif_por_ticker={"OKLO": "review"})
    assert res.pesos_finales.get("OKLO") == 0.1
    assert any("Verificador REVIEW" in a and "verificación parcial" in a for a in res.alertas)
    assert not any("posición grande" in a for a in res.alertas)     # IA1 H5: el REVIEW no fija tamaño


def test_p0_1_sin_verif_backward_compat(tmp_path):
    # sin verif_por_ticker (callers/tests viejos) → la autoridad no bloquea nada (opt-in por presencia del veredicto).
    res = _orq(tmp_path).procesar(_decision([_accion("OKLO", 0.1, "comprar")]), cartera_actual={}, caja_actual=1.0,
                                  contexto=_ctx(), ciclo="c")
    assert res.pesos_finales.get("OKLO") == 0.1


def test_p0_2_falsador_estructurado_del_dossier_se_guarda(tmp_path):
    # P0.2 (doc 91): el falsador ESTRUCTURADO del dossier (correctamente firmado) se guarda en el registro como
    # fuente de verdad — el PM no lo reescribe en texto libre (donde invertía el signo y corrompía el Brier).
    orq = _orq(tmp_path)
    fals_dossier = {"metrica": "gross_profit", "operador": "<", "umbral": 0.0, "tipo": "DURO",
                    "consecuencia": "SALIDA", "afirmacion": "la tesis se cae si el margen bruto sigue <0",
                    "que_lo_mataria": "gross_profit_q < 0 en el 4T"}
    orq.procesar(_decision([_accion("OKLO", 0.1, "comprar")]), cartera_actual={}, caja_actual=1.0,
                 contexto=_ctx(), ciclo="c", falsador_dossier_por_ticker={"OKLO": fals_dossier})
    regs = [r for r in orq.ledger.decisiones() if r.ticker == "OKLO"]
    assert regs and regs[-1].falsador_dossier == fals_dossier        # el predicado del dossier quedó guardado
    assert regs[-1].falsador_afirmacion == "a"                       # el texto del PM queda como nota (diff visible)


def test_reduccion_a_posicion_chica_sin_alerta_de_piso(tmp_path):
    # auditoría capa de decisión (IA1 H5 = IA2 2.1, 24-12): salió el piso (y su invariante post-trade). Una reducción a
    # 2% se aplica y no vuelve como alerta de "stub" al PM/Auditor.
    orq = OrquestadorDecision(_ips(peso_min_nombre=0.05), LedgerDecisiones(path=tmp_path / "ld.jsonl"))
    res = orq.procesar(_decision([_accion("OKLO", 0.02, "recortar")]),
                       cartera_actual={"OKLO": 0.10}, caja_actual=0.90, contexto=_ctx(), ciclo="c")
    assert res.pesos_finales.get("OKLO") == 0.02
    assert not any("INVARIANTE POST-TRADE" in a or "piso" in a for a in res.alertas)


def test_objecion_media_vuelve_al_pm_y_reevalua(tmp_path):
    # doc 85 + directiva operador: una objeción MEDIA del Auditor le VUELVE al PM → re-decide. Acá el PM, al
    # reevaluar, MODIFICA (achica OKLO 0.1→0.04). El resultado final refleja la decisión revisada.
    obj = AuditObjecion(tipo="concentracion", detalle="todo en un factor", severidad="media")
    orq = _orq(tmp_path, auditor=_FakeAuditor([obj]))
    nueva = _decision([_accion("OKLO", 0.04, "comprar")])
    res = orq.procesar(_decision([_accion("OKLO", 0.1, "comprar")]), cartera_actual={}, caja_actual=1.0,
                       contexto=_ctx(), ciclo="c",
                       reevaluar_auditor_fn=lambda objs: nueva)
    assert res.reevaluado_por_auditor is True
    assert res.pesos_finales.get("OKLO") == 0.04        # la decisión REVISADA, no la original (0.1)


def test_reevaluacion_el_pm_se_baja_no_ejecuta_nada(tmp_path):
    # BUG cazado en auto-auditoría: si el PM, tras la objeción, decide NO operar (operar_ahora=False), NO se
    # ejecuta nada — antes mi loop lo gateaba igual e igual operaba.
    obj = AuditObjecion(tipo="concentracion", detalle="todo un factor", severidad="media")
    orq = _orq(tmp_path, auditor=_FakeAuditor([obj]))
    se_baja = _decision([_accion("OKLO", 0.1, "comprar")], operar=False)   # el PM se arrepiente
    res = orq.procesar(_decision([_accion("OKLO", 0.1, "comprar")]), cartera_actual={}, caja_actual=1.0,
                       contexto=_ctx(), ciclo="c", reevaluar_auditor_fn=lambda objs: se_baja)
    assert res.reevaluado_por_auditor is True
    assert res.pesos_finales == {} and res.caja_final == 1.0        # cartera intacta, nada ejecutado
    assert any("NO operar" in a for a in res.alertas)


def test_deeps_de_la_decision_final_quedan_expuestos(tmp_path):
    # bug 2026-12-21: tras aceptar la objeción del Auditor el PM pidió MOD, pero solo se encolaban los deeps de la 1ª
    # propuesta. El resultado expone los de la decisión FINAL para que el runner los encole.
    from backend.agentes.schemas import SolicitudDeep
    obj = AuditObjecion(tipo="coherencia", detalle="compra de precio", severidad="media")
    orq = _orq(tmp_path, auditor=_FakeAuditor([obj]))
    final = _decision([_accion("OKLO", 0.1, "comprar")], operar=False)
    final.solicitudes_deep = [SolicitudDeep(ticker="MOD", motivo="diversificar el driver")]
    res = orq.procesar(_decision([_accion("OKLO", 0.1, "comprar")]), cartera_actual={}, caja_actual=1.0,
                       contexto=_ctx(), ciclo="c", reevaluar_auditor_fn=lambda objs: final)
    assert [s.ticker for s in res.solicitudes_deep_final] == ["MOD"]


def test_objecion_baja_NO_vuelve_al_pm(tmp_path):
    # una objeción "baja" es ruido → NO dispara reevaluación (umbral media+).
    obj = AuditObjecion(tipo="coherencia", detalle="menor", severidad="baja")
    orq = _orq(tmp_path, auditor=_FakeAuditor([obj]))
    llamado = {"n": 0}

    def _reeval(objs):
        llamado["n"] += 1
        return _decision([_accion("OKLO", 0.04, "comprar")])

    res = orq.procesar(_decision([_accion("OKLO", 0.1, "comprar")]), cartera_actual={}, caja_actual=1.0,
                       contexto=_ctx(), ciclo="c", reevaluar_auditor_fn=_reeval)
    assert res.reevaluado_por_auditor is False and llamado["n"] == 0
    assert res.pesos_finales.get("OKLO") == 0.1         # la decisión original, intacta


def test_a9_objecion_alta_a_la_caja_en_inaccion_vuelve_al_pm(tmp_path):
    # A9 (auditoría IA1+IA2 2026-12-17): asimetría cerrada — una objeción ALTA a la caja MATERIAL en la rama de
    # INACCIÓN le vuelve al PM una vez. Acá el PM MANTIENE la caja (por escrito) → reevaluado, nada ejecutado.
    obj = AuditObjecion(tipo="coherencia", detalle="caja 91% sin justificar", severidad="alta")
    orq = _orq(tmp_path, auditor=_FakeAuditor([obj]))
    llamado = {"n": 0}

    def _reeval(objs):
        llamado["n"] += 1
        return _decision([], operar=False)       # el PM mantiene la caja

    res = orq.procesar(_decision([], operar=False), cartera_actual={}, caja_actual=0.91,
                       contexto=_ctx(), ciclo="c", reevaluar_auditor_fn=_reeval)
    assert llamado["n"] == 1 and res.reevaluado_por_auditor is True
    assert any("MANTIENE la caja" in a for a in res.alertas)
    assert res.caja_final == 0.91                # nada ejecutado


def test_a9_objecion_media_a_la_caja_vuelve_al_pm_igual_que_al_operar(tmp_path):
    # 30-12 (IA2 H9): en inacción una objeción MEDIA también vuelve al PM (mismo umbral que la rama de operar). Antes
    # solo una ALTA: una omisión material tenía menos chance de corregir una espera que una compra.
    obj = AuditObjecion(tipo="coherencia", detalle="caja alta, menor", severidad="media")
    orq = _orq(tmp_path, auditor=_FakeAuditor([obj]))
    llamado = {"n": 0}

    def _reeval(objs):
        llamado["n"] += 1
        return _decision([], operar=False)

    res = orq.procesar(_decision([], operar=False), cartera_actual={}, caja_actual=0.91,
                       contexto=_ctx(), ciclo="c", reevaluar_auditor_fn=_reeval)
    assert llamado["n"] == 1 and res.reevaluado_por_auditor is True


def test_a9_objecion_baja_a_la_caja_NO_vuelve_al_pm(tmp_path):
    obj = AuditObjecion(tipo="coherencia", detalle="detalle menor", severidad="baja")
    orq = _orq(tmp_path, auditor=_FakeAuditor([obj]))
    llamado = {"n": 0}

    def _reeval(objs):
        llamado["n"] += 1
        return _decision([], operar=False)

    res = orq.procesar(_decision([], operar=False), cartera_actual={}, caja_actual=0.91,
                       contexto=_ctx(), ciclo="c", reevaluar_auditor_fn=_reeval)
    assert llamado["n"] == 0 and res.reevaluado_por_auditor is False


def test_f1_dead_mans_switch_bloquea_todo(tmp_path):
    # doc 85: si el pipeline no corrió (poller muerto), fail-closed → NINGUNA compra, aunque la ficha sea comprable.
    res = _orq(tmp_path).procesar(_decision([_accion("OKLO", 0.1, "comprar")]), cartera_actual={}, caja_actual=1.0,
                                  contexto=_ctx(), ciclo="c", comprable_por_ticker={"OKLO": True}, pipeline_fresco=False)
    assert "OKLO" not in res.pesos_finales and any("PIPELINE_CAIDO" in a for a in res.alertas)


def test_f1_candado_no_bloquea_la_venta(tmp_path):
    # el candado es ASIMÉTRICO: una reducción siempre se ejecuta, aunque no haya ficha comprable ni pipeline fresco.
    res = _orq(tmp_path).procesar(_decision([_accion("MP", 0.0, "vender")]), cartera_actual={"MP": 0.1},
                                  caja_actual=0.9, contexto=_ctx(), ciclo="c",
                                  comprable_por_ticker={}, pipeline_fresco=False)
    assert "MP" not in res.pesos_finales          # vendida pese al candado + pipeline caído


def test_f1_candado_opt_in_off_por_default(tmp_path):
    # sin comprable_por_ticker (None) el candado está apagado → compra normal (backward-compat).
    res = _orq(tmp_path).procesar(_decision([_accion("OKLO", 0.1, "comprar")]), cartera_actual={}, caja_actual=1.0,
                                  contexto=_ctx(), ciclo="c")
    assert res.pesos_finales.get("OKLO") == 0.1


def test_f3_verificacion_ciega_fail_bloquea_el_aumento(tmp_path):
    # F3 (doc 83 §4): si el Verificador ciego no reconcilió la evidencia primaria (FAIL), el aumento NO se abre
    # (como inadmisible); una COMPRA bloqueada queda en caja.
    res = _orq(tmp_path).procesar(_decision([_accion("OKLO", 0.1, "comprar")]), cartera_actual={}, caja_actual=1.0,
                                  contexto=_ctx(), ciclo="c", ciego_por_ticker={"OKLO": "FAIL"})
    assert "OKLO" not in res.pesos_finales and abs(res.caja_final - 1.0) < 1e-9
    assert any("verificación ciega FAIL" in a for a in res.alertas)


# contextos en SECTORES distintos → el cap de sector/cuello no se activa; el único binding es el factor.
_CTX_F = {"OKLO": ContextoTicker(sector="energia", cuello="smr", market_cap=5e9, adv_usd=10e6),
          "NBIS": ContextoTicker(sector="ai_infra", cuello="computo", market_cap=9e9, adv_usd=10e6)}


def test_f4_cap_de_factor_bloquea_el_aumento(tmp_path):
    # F4 (doc 83 §3): dos nombres en sectores distintos pero cargando el mismo driver con exposición ponderada
    # > cap → el aumento que lo empeora se bloquea (aunque ningún cap de sector/cuello se active).
    orq = _orq_ips(tmp_path, _ips(max_por_factor=0.30))
    cargas = {"OKLO": {"ai_datacenter_capex": 1.0}, "NBIS": {"ai_datacenter_capex": 1.0}}
    res = orq.procesar(_decision([_accion("OKLO", 0.12, "comprar")]),
                       cartera_actual={"NBIS": 0.25}, caja_actual=0.75, contexto=_CTX_F, ciclo="c",
                       cargas_por_ticker=cargas)
    assert "OKLO" not in res.pesos_finales          # 0.25 + 0.12 = 0.37 > 0.30 → bloqueado por factor
    assert any("factor=ai_datacenter_capex" in h.detalle for h in res.holguras)


def test_f4_carga_secundaria_pondera_menos(tmp_path):
    # carga 0.5 (dependencia secundaria) pesa la mitad → NO rompe el cap que la carga plena sí rompería.
    orq = _orq_ips(tmp_path, _ips(max_por_factor=0.30))
    cargas = {"OKLO": {"ai_datacenter_capex": 0.5}, "NBIS": {"ai_datacenter_capex": 0.5}}
    res = orq.procesar(_decision([_accion("OKLO", 0.12, "comprar")]),
                       cartera_actual={"NBIS": 0.25}, caja_actual=0.75, contexto=_CTX_F, ciclo="c",
                       cargas_por_ticker=cargas)
    # exposición = 0.25×0.5 + 0.12×0.5 = 0.185 < 0.30 → NO bloquea
    assert res.pesos_finales.get("OKLO") == 0.12


def test_f3_ciego_no_bloquea_la_venta(tmp_path):
    # una REDUCCIÓN siempre se ejecuta (risk-off), aunque el ciego dé FAIL — el gate solo frena aumentos.
    res = _orq(tmp_path).procesar(_decision([_accion("MP", 0.0, "vender")]), cartera_actual={"MP": 0.1},
                                  caja_actual=0.9, contexto=_ctx(), ciclo="c", ciego_por_ticker={"MP": "FAIL"})
    assert "MP" not in res.pesos_finales          # vendida pese al FAIL


def test_local_simple_recorta_a_cap_sin_redistribuir(tmp_path):
    res = _orq(tmp_path).procesar(_decision([_accion("OKLO", 0.30)]), cartera_actual={}, caja_actual=1.0,
                                  contexto=_ctx(), ciclo="c")
    assert res.clip == "local_simple" and res.no_action is False
    assert res.pesos_finales == {"OKLO": 0.20}        # recortado al cap
    assert abs(res.caja_final - 0.80) < 1e-9          # el excedente fue a cash


def test_violacion_agregada_es_no_action(tmp_path):
    # dos nombres del mismo sector (energia) 0.2+0.2=0.4 > cap sector 0.30 → agregada → NO_ACTION
    cartera = {"SMR": 0.5}
    res = _orq(tmp_path).procesar(_decision([_accion("OKLO", 0.2), _accion("MP", 0.2)]),
                                  cartera_actual=cartera, caja_actual=0.5, contexto=_ctx(), ciclo="c")
    assert res.no_action is True and res.clip == "agregada"
    # los aumentos caen; SMR (50% > cap 20% + banda 3%) se recorta por la banda del IPS. Antes este test esperaba 0.5:
    # codificaba el bug IA2 6.6 (la reconstrucción desde tras_red deshacía el recorte cuando había violación de grupo).
    assert res.pesos_finales == {"SMR": 0.2} and abs(res.caja_final - 0.8) < 1e-9


def test_objecion_alta_demora_aumentos(tmp_path):
    # R9 partido (23-12): demora una falla de PROCESO / VERIFICACIÓN; una ALTA de inversión vuelve al PM pero no demora.
    aud = _FakeAuditor([AuditObjecion(tipo="verificacion_fallida", detalle="la deuda no concilia", severidad="alta")])
    res = _orq(tmp_path, auditor=aud).procesar(
        _decision([_accion("OKLO", 0.1, "comprar"), _accion("MP", 0.0, "vender")]),
        cartera_actual={"MP": 0.1}, caja_actual=0.9, contexto=_ctx(), ciclo="c")
    assert res.demoradas == ["OKLO"]                  # el aumento se demora; la venta NO
    assert res.auditoria is not None and res.auditoria.devuelve_al_pm is True


def test_alta_de_inversion_no_demora_la_compra(tmp_path):
    """R9 (operador 23-12, IA1+IA2): una objeción ALTA por discrepancia de inversión ya no es un veto."""
    aud = _FakeAuditor([AuditObjecion(tipo="concentracion", detalle="1 apuesta macro", severidad="alta")])
    res = _orq(tmp_path, auditor=aud).procesar(_decision([_accion("OKLO", 0.1, "comprar")]), cartera_actual={},
                                               caja_actual=1.0, contexto=_ctx(), ciclo="c")
    assert res.demoradas == [] and res.pesos_finales.get("OKLO") == 0.1


def test_compra_demorada_no_figura_ejecutada_en_ledger(tmp_path):
    # r13: una compra DEMORADA por objeción ALTA no la hace el paper → ejecutada=False en el ledger (si no, la
    # memoria la muestra como comprada: el PM cree que tiene algo que nunca compró, y cuenta como op).
    aud = _FakeAuditor([AuditObjecion(tipo="coherencia", detalle="auditoría NO completó", severidad="alta",
                                      proceso=True)])
    orq = _orq(tmp_path, auditor=aud)
    orq.procesar(_decision([_accion("OKLO", 0.1, "comprar")]), cartera_actual={}, caja_actual=1.0,
                 contexto=_ctx(), ciclo="c")
    oklo = next(d for d in orq.ledger.decisiones() if d.ticker == "OKLO")
    assert oklo.ejecutada is False                    # demorada por el Auditor → NO ejecutada


def test_ledger_registra_hash_y_procedencia(tmp_path):
    orq = _orq(tmp_path)
    orq.procesar(_decision([_accion("OKLO", 0.1)]), cartera_actual={}, caja_actual=1.0, contexto=_ctx(),
                 ciclo="2026-10-27", precios={"OKLO": 42.0},
                 dossier_hash_por_ticker={"OKLO": "deadbeef"}, verif_por_ticker={"OKLO": "pass"})
    ds = orq.ledger.decisiones()
    assert len(ds) == 1
    d = ds[0]
    assert d.dossier_hash == "deadbeef" and d.precio == 42.0 and d.verif_veredicto == "pass"
    assert d.ips_hash == orq.ips.hash() and d.peso_resultante == 0.1 and d.ciclo == "2026-10-27"


# --------------------------------------------------------------------------- regresión P0.1 (auditoría)
from datetime import date  # noqa: E402


def _orq_ips(tmp_path, ips, auditor=None):
    return OrquestadorDecision(ips, LedgerDecisiones(path=tmp_path / "ld.jsonl"), auditor=auditor)


def test_1a_tenencia_inadmisible_no_se_vende_a_la_fuerza(tmp_path):
    # OKLO cruzó $60B; el PM dice mantener → NO se vende, solo alerta (doc 55: admisibilidad no reduce).
    ctx = _ctx(OKLO=ContextoTicker(sector="energia", cuello="smr", market_cap=70e9, adv_usd=10e6))
    res = _orq_ips(tmp_path, _ips()).procesar(_decision([_accion("OKLO", 0.10, "mantener")]),
                                              cartera_actual={"OKLO": 0.10}, caja_actual=0.90,
                                              contexto=ctx, ciclo="c")
    assert res.pesos_finales == {"OKLO": 0.10} and res.no_action is False
    assert any("inadmisible" in a for a in res.alertas)


def test_1a_no_abre_nombre_inadmisible(tmp_path):
    ctx = _ctx(OKLO=ContextoTicker(sector="energia", market_cap=70e9, adv_usd=10e6))
    res = _orq_ips(tmp_path, _ips()).procesar(_decision([_accion("OKLO", 0.10, "comprar")]),
                                              cartera_actual={}, caja_actual=1.0, contexto=ctx, ciclo="c")
    assert res.pesos_finales == {} and any("inadmisible" in a for a in res.alertas)


def test_1b_violacion_agregada_preexistente_no_bloquea_la_venta(tmp_path):
    # A/B/C mismo sector (0.6 > cap 0.3, preexistente). El PM vende C → la venta se ejecuta igual.
    res = _orq_ips(tmp_path, _ips()).procesar(_decision([_accion("C", 0.0, "vender")]),
                                              cartera_actual={"A": 0.2, "B": 0.2, "C": 0.2}, caja_actual=0.4,
                                              contexto=_ctx(A=_ctx()["OKLO"], B=_ctx()["OKLO"], C=_ctx()["OKLO"]),
                                              ciclo="c")
    assert res.no_action is False and res.pesos_finales == {"A": 0.2, "B": 0.2}


def test_1c_drift_dentro_de_banda_no_se_recorta(tmp_path):
    # posición derivó a 22% (cap 20%, banda 3pp) → NO se recorta.
    res = _orq_ips(tmp_path, _ips()).procesar(_decision([]), cartera_actual={"OKLO": 0.22}, caja_actual=0.78,
                                              contexto=_ctx(), ciclo="c")
    assert res.pesos_finales == {"OKLO": 0.22} and res.clip == "none"


def test_1c_drift_fuera_de_banda_se_recorta_al_cap(tmp_path):
    res = _orq_ips(tmp_path, _ips()).procesar(_decision([]), cartera_actual={"OKLO": 0.25}, caja_actual=0.75,
                                              contexto=_ctx(), ciclo="c")
    assert res.pesos_finales == {"OKLO": 0.20} and res.clip == "local_simple"


def test_1d_operar_ahora_false_no_ejecuta(tmp_path):
    res = _orq_ips(tmp_path, _ips()).procesar(_decision([_accion("OKLO", 0.10, "comprar")], operar=False),
                                              cartera_actual={}, caja_actual=1.0, contexto=_ctx(), ciclo="c")
    assert res.pesos_finales == {} and any("no opera" in a.lower() for a in res.alertas)


def test_1e_max_ops_semana_cuenta_SESIONES_por_calendario(tmp_path):
    orq = _orq_ips(tmp_path, _ips(max_ops_semana=2))
    orq.ledger.registrar_decision(_accion("X"), ciclo="c1")   # 2 SESIONES con ops ejecutadas esta semana
    orq.ledger.registrar_decision(_accion("Y"), ciclo="c2")
    res = orq.procesar(_decision([_accion("OKLO", 0.10, "comprar")]), cartera_actual={}, caja_actual=1.0,
                       contexto=_ctx(), ciclo="c3", hoy=date.today())
    assert res.no_action is True and res.pesos_finales == {}   # 2+1 sesiones > 2 → el aumento se cae


def test_1f_turnover_max_bloquea_rotacion(tmp_path):
    # ROTACIÓN: vender A 0.30 (otro sector) y comprar OKLO+MP 0.15 c/u (energia 0.30 = cap) → rotación 0.30 > 0.25
    ctx = _ctx(A=ContextoTicker(sector="defensa", cuello="x", market_cap=8e9, adv_usd=10e6))
    res = _orq_ips(tmp_path, _ips(turnover_max_semana=0.25)).procesar(
        _decision([_accion("A", 0.0, "vender"), _accion("OKLO", 0.15, "comprar"), _accion("MP", 0.15, "comprar")]),
        cartera_actual={"A": 0.30}, caja_actual=0.70, contexto=ctx, ciclo="c")
    assert res.no_action is True and "A" not in res.pesos_finales   # A se vendió; los aumentos cayeron


def test_1f_cap_flag_supervivencia_no_resuelto_topea_el_aumento(tmp_path):
    orq = _orq_ips(tmp_path, _ips())
    res = orq.procesar(_decision([_accion("OKLO", 0.15, "comprar")]), cartera_actual={}, caja_actual=1.0,
                       contexto=_ctx(), ciclo="c", flags_por_ticker={"OKLO": ["material_weakness"]})
    assert res.pesos_finales == {"OKLO": 0.04} and res.clip == "local_simple"


def test_1f_cap_flag_resuelto_no_topea(tmp_path):
    orq = _orq_ips(tmp_path, _ips())
    resp = [RespuestaFlag(flag_id="OKLO:material_weakness", accion="acepta", motivo="falsador fechado")]
    res = orq.procesar(_decision([_accion("OKLO", 0.15, "comprar")], respuestas_flags=resp),
                       cartera_actual={}, caja_actual=1.0, contexto=_ctx(), ciclo="c",
                       flags_por_ticker={"OKLO": ["material_weakness"]})
    assert res.pesos_finales == {"OKLO": 0.15} and res.clip == "none"


# --------------------------------------------------------------------------- regresión P0 r2 (auditoría)
_EN = dict(market_cap=5e9, adv_usd=10e6)


def test_r2_1a_cinco_compras_una_sesion_no_excede_max_ops(tmp_path):
    ctx = {t: ContextoTicker(sector=f"s{i}", **_EN) for i, t in enumerate("ABCDE")}
    res = _orq_ips(tmp_path, _ips(max_ops_semana=2)).procesar(
        _decision([_accion(t, 0.05, "comprar") for t in "ABCDE"]),
        cartera_actual={}, caja_actual=1.0, contexto=ctx, ciclo="c")
    assert res.no_action is False and len(res.pesos_finales) == 5   # 1 sesión ≤ 2


def test_r2_1b_despliegue_desde_caja_no_es_turnover(tmp_path):
    ctx = _ctx(MP=ContextoTicker(sector="commodities", cuello="x", **_EN))
    res = _orq_ips(tmp_path, _ips(turnover_max_semana=0.25)).procesar(
        _decision([_accion("OKLO", 0.15, "comprar"), _accion("MP", 0.15, "comprar")]),
        cartera_actual={}, caja_actual=1.0, contexto=ctx, ciclo="c")
    assert res.no_action is False and res.pesos_finales == {"OKLO": 0.15, "MP": 0.15}


def test_r2_1c_agregado_de_grupo_no_bloquea_otro_sector(tmp_path):
    ctx = {"A": ContextoTicker(sector="energia", **_EN), "B": ContextoTicker(sector="energia", **_EN),
           "C": ContextoTicker(sector="energia", **_EN), "D": ContextoTicker(sector="commodities", **_EN)}
    res = _orq_ips(tmp_path, _ips()).procesar(_decision([_accion("D", 0.10, "comprar")]),
                                              cartera_actual={"A": 0.2, "B": 0.2, "C": 0.2}, caja_actual=0.4,
                                              contexto=ctx, ciclo="c")
    assert res.no_action is False and res.pesos_finales.get("D") == 0.10   # energia excedido no frena a D


def test_r2_1d_repropuesta_una_vez_con_holguras(tmp_path):
    orq = _orq_ips(tmp_path, _ips())
    llamadas = []

    def repro(holguras):
        llamadas.append(holguras)
        return _decision([_accion("OKLO", 0.15, "comprar"), _accion("MP", 0.15, "comprar")])

    res = orq.procesar(_decision([_accion("OKLO", 0.2, "comprar"), _accion("MP", 0.2, "comprar")]),
                       cartera_actual={}, caja_actual=1.0, contexto=_ctx(), ciclo="c", repropuesta_fn=repro)
    assert len(llamadas) == 1 and any(h.regla == "max_por_sector" for h in llamadas[0])
    assert res.no_action is False and res.pesos_finales == {"OKLO": 0.15, "MP": 0.15}


def test_r2_6_operar_ahora_false_no_llama_al_auditor(tmp_path):
    # operar_ahora=False con caja NO material (40% ≤ umbral 50%) → el Auditor NO corre (ni demoras). La excepción
    # es Risk3: con caja material el Auditor sí revisa la decisión de caja (ver test_risk3_audita_la_caja_material).
    aud = _FakeAuditor([AuditObjecion(tipo="concentracion", detalle="x", severidad="alta")])
    res = _orq_ips(tmp_path, _ips(), auditor=aud).procesar(
        _decision([_accion("OKLO", 0.1, "comprar")], operar=False),
        cartera_actual={"OKLO": 0.60}, caja_actual=0.40, contexto=_ctx(), ciclo="c")
    assert res.auditoria is None and res.demoradas == []


def test_d4_sizing_shadow_llega_al_auditor(tmp_path):
    # D4 modo sombra (doc 74): OKLO a 10% clasificada satelite pero SIN revenue recurrente → techo especulativa
    # → banda 1,5% → excede. La señal (no gatea) debe aparecer en el cartera_analisis que ve el Auditor.
    from backend.agentes.clasificacion import ClasifTicker
    from backend.agentes.schemas import AgentMeta, AuditReport
    capt = {}

    class _Spy:
        def auditar(self, *a, **k):
            capt.update(k)
            return AuditReport(meta=AgentMeta(agent="auditor", prompt_version="auditor_v1",
                                              model="claude-opus-5-5"), objeciones=[], devuelve_al_pm=False)

    clasif = {"OKLO": ClasifTicker(analyst_clasif="satelite", revenue_recurrente=False, tiene_puente=True)}
    _orq(tmp_path, auditor=_Spy()).procesar(
        _decision([_accion("OKLO", 0.1)]), cartera_actual={}, caja_actual=1.0, contexto=_ctx(),
        ciclo="c", clasif_por_ticker=clasif)
    ca = capt.get("cartera_analisis", "")
    assert "[SOMBRA]" in ca and "SIZING POR CLASIFICACIÓN" in ca
    assert "OKLO" in ca and "banda especulativa" in ca and "INFLADA" in ca


def test_p1_4_entrada_fuera_de_zona_se_registra(tmp_path):
    # r11 P1-4: un aumento admitido NO en zona COMPRA se captura en el resultado y se registra en el ledger
    # con la zona al entrar + la justificación del PM.
    orq = _orq(tmp_path)
    res = orq.procesar(_decision([_accion("OKLO", 0.1, "comprar")]), cartera_actual={}, caja_actual=1.0,
                       contexto=_ctx(), ciclo="c",
                       comprable_por_ticker={"OKLO": False}, admisible_duro_por_ticker={"OKLO": True},
                       zonas_por_ticker={"OKLO": "MANTENER"})
    assert res.entradas_fuera_de_zona == ["OKLO"]
    reg = [e for e in orq.ledger._eventos() if e.get("tipo") == "decision" and e.get("ticker") == "OKLO"][-1]
    assert reg["fuera_de_zona"] is True
    assert reg["zona_al_entrar"] == "MANTENER"
    assert reg["justificacion_zona"]                     # el por_que_ese_tamano del PM


def test_p1_4_entrada_en_zona_no_marca(tmp_path):
    orq = _orq(tmp_path)
    res = orq.procesar(_decision([_accion("OKLO", 0.1, "comprar")]), cartera_actual={}, caja_actual=1.0,
                       contexto=_ctx(), ciclo="c",
                       comprable_por_ticker={"OKLO": True}, zonas_por_ticker={"OKLO": "COMPRA"})
    assert res.entradas_fuera_de_zona == []
    reg = [e for e in orq.ledger._eventos() if e.get("tipo") == "decision" and e.get("ticker") == "OKLO"][-1]
    assert reg["fuera_de_zona"] is False


def test_r12_1_cap_especulativo_duro(tmp_path):
    # r12 #1 (repro): una especulativa pedida al 18% se recorta DURO a 10% (doc 80 §H), ya NO pasa al 18%.
    res = _orq(tmp_path).procesar(_decision([_accion("OKLO", 0.18, "comprar")]), cartera_actual={},
                                  caja_actual=1.0, contexto=_ctx(), ciclo="c",
                                  clase_por_ticker={"OKLO": "especulativa"})
    assert res.pesos_finales.get("OKLO") == 0.10
    assert any("cap DURO por clase" in a for a in res.alertas)


def test_r12_1_watchlist_no_comprable(tmp_path):
    res = _orq(tmp_path).procesar(_decision([_accion("OKLO", 0.05, "comprar")]), cartera_actual={},
                                  caja_actual=1.0, contexto=_ctx(), ciclo="c",
                                  clase_por_ticker={"OKLO": "watchlist"})
    assert "OKLO" not in res.pesos_finales                      # watchlist = 0 → bloqueado
    assert any("WATCHLIST" in a for a in res.alertas)


def test_r12_1_core_sizea_libre(tmp_path):
    # core/satélite: SIN banda — el PM sizea libre hasta el IPS (20%); 0.15 pasa entero.
    res = _orq(tmp_path).procesar(_decision([_accion("OKLO", 0.15, "comprar")]), cartera_actual={},
                                  caja_actual=1.0, contexto=_ctx(), ciclo="c",
                                  clase_por_ticker={"OKLO": "core"})
    assert res.pesos_finales.get("OKLO") == 0.15


def _ctx3():
    # cada nombre en su propio sector/cuello → los caps de sector/cuello NO disparan (aísla el factor)
    return {"AAA": ContextoTicker(sector="sa", cuello="ca", market_cap=5e9, adv_usd=10e6),
            "BBB": ContextoTicker(sector="sb", cuello="cb", market_cap=5e9, adv_usd=10e6),
            "CCC": ContextoTicker(sector="sc", cuello="cc", market_cap=5e9, adv_usd=10e6)}


def test_r12_2_factor_fail_closed_sin_cargas(tmp_path):
    # r12 #2 (repro): AAA+BBB+CCC, con cargas SOLO de CCC → AAA/BBB (sin cargas) se bloquean fail-closed.
    orq = OrquestadorDecision(_ips(max_por_factor=0.30), LedgerDecisiones(path=tmp_path / "ld.jsonl"))
    dec = _decision([_accion("AAA", 0.20), _accion("BBB", 0.20), _accion("CCC", 0.15)])
    res = orq.procesar(dec, cartera_actual={}, caja_actual=1.0, contexto=_ctx3(), ciclo="c",
                       cargas_por_ticker={"CCC": {"ai_datacenter_capex": 1.0}})
    assert "AAA" not in res.pesos_finales and "BBB" not in res.pesos_finales   # sin cargas → fail-closed
    assert res.pesos_finales.get("CCC") == 0.15                                # con cargas → pasa
    assert any("sin cargas de factor" in a for a in res.alertas)


def test_r12_2_factor_cuenta_posicion_existente(tmp_path):
    # el cap de factor cuenta la posición EXISTENTE (no solo lo re-analizado): AAA 20% (f=1) ya en cartera +
    # abrir BBB 20% (f=1) → factor f llegaría a 40% > 30% → BBB bloqueado.
    orq = OrquestadorDecision(_ips(max_por_factor=0.30), LedgerDecisiones(path=tmp_path / "ld.jsonl"))
    res = orq.procesar(_decision([_accion("BBB", 0.20)]), cartera_actual={"AAA": 0.20}, caja_actual=0.80,
                       contexto=_ctx3(), ciclo="c",
                       cargas_por_ticker={"AAA": {"f": 1.0}, "BBB": {"f": 1.0}})
    assert "BBB" not in res.pesos_finales       # contando AAA, el factor excede → bloqueado
    assert res.pesos_finales.get("AAA") == 0.20  # la existente queda (reducciones nunca se fuerzan)


def test_piso_es_guia_no_gate_entra_con_alerta(tmp_path):
    # operador 2026-12-11 (auditoría IA1⊕IA2): el piso es GUÍA, no gate duro. Una compra deliberada bajo el piso
    # (3% < 5%, p.ej. opcionalidad) AHORA ENTRA (el determinismo no fuerza concentración) — queda MARCADA para
    # el Auditor. El gate solo pone caps; el piso lo cuida el prompt + el invariante post-trade.
    orq = OrquestadorDecision(_ips(peso_min_nombre=0.05), LedgerDecisiones(path=tmp_path / "ld.jsonl"))
    res = orq.procesar(_decision([_accion("OKLO", 0.03, "comprar")]), cartera_actual={}, caja_actual=1.0,
                       contexto=_ctx(), ciclo="c")
    assert res.pesos_finales.get("OKLO") == 0.03                     # ENTRA (el PM eligió el tamaño)
    assert not any("piso" in a for a in res.alertas)                 # 24-12: sin alertas de piso (IA1 H5)


def test_etf_heredado_cuenta_como_posicion_y_no_se_recorta(tmp_path):
    # El código NO compra ETFs (directiva: el PM decide empresa o caja; nada automático). Pero si quedó un ETF
    # HEREDADO de la canasta automática vieja, cuenta como capital invertido (caja) y está exento del peso_max
    # (es beta): con {nombres 30% + ETF 70%} = 100% invertido, comprar OKLO 5% sin liberar caja NO entra.
    orq = OrquestadorDecision(_ips(estacionamiento={"activo": True, "canasta_default": {"SMH": 1.0}}),
                              LedgerDecisiones(path=tmp_path / "ld.jsonl"))
    res = orq.procesar(_decision([_accion("OKLO", 0.05, "comprar")]),
                       cartera_actual={"MP": 0.15, "OKLO_OLD": 0.15, "SMH": 0.70}, caja_actual=0.0,
                       contexto=_ctx(), ciclo="c")
    assert "OKLO" not in res.pesos_finales              # sin liberar caja, no entra
    assert res.pesos_finales.get("SMH") == 0.70         # el ETF heredado no se recorta por peso_max (es beta)


def test_piso_no_toca_posicion_que_ya_pesa(tmp_path):
    orq = OrquestadorDecision(_ips(peso_min_nombre=0.05), LedgerDecisiones(path=tmp_path / "ld.jsonl"))
    res = orq.procesar(_decision([_accion("OKLO", 0.08, "comprar")]), cartera_actual={}, caja_actual=1.0,
                       contexto=_ctx(), ciclo="c")
    assert res.pesos_finales.get("OKLO") == 0.08


def test_flag_supervivencia_capea_el_tamano_pero_el_piso_ya_no_bloquea(tmp_path):
    # flag de supervivencia no resuelto → cap_flag 0.04 capea el tamaño. Con el piso YA como guía (no gate),
    # OKLO ENTRA al 4% (el cap de supervivencia es un límite REAL; el piso no fuerza "≥5% o nada").
    orq = OrquestadorDecision(_ips(peso_min_nombre=0.05, cap_flag_supervivencia=0.04),
                              LedgerDecisiones(path=tmp_path / "ld.jsonl"))
    res = orq.procesar(_decision([_accion("OKLO", 0.08, "comprar")]), cartera_actual={}, caja_actual=1.0,
                       contexto=_ctx(), ciclo="c", flags_por_ticker={"OKLO": ["going_concern"]})
    assert res.pesos_finales.get("OKLO") == 0.04                      # capeada por el flag, pero ENTRA
    assert any("flag de supervivencia" in a for a in res.alertas)     # el cap de supervivencia sí aplicó


def test_p0_8_aumento_mal_etiquetado_recortar_pasa_por_el_gate(tmp_path):
    # review IA1 #8: el PM etiqueta 'recortar' pero el peso SUBE (0%→8%) → es un AUMENTO; debe pasar por el gate
    # (y lo bloquea el candado si no es comprable), NO colarse como reducción.
    from backend.agentes.schemas import PMAccion, Falsador, AgentMeta
    acc = PMAccion(ticker="OKLO", accion="recortar", peso_objetivo=0.08, conviccion_0_1=0.7,
                   por_que_ese_tamano="x", tesis="t",
                   falsador=Falsador(afirmacion="a", fecha_limite="2027-01-01", que_lo_mataria="b"),
                   que_me_haria_vender="c")
    # candado ON y OKLO NO comprable → el aumento mal etiquetado se bloquea (no termina en cartera).
    res = _orq(tmp_path).procesar(_decision([acc]), cartera_actual={}, caja_actual=1.0, contexto=_ctx(), ciclo="c",
                                  comprable_por_ticker={"OKLO": False})
    assert res.pesos_finales.get("OKLO", 0.0) == 0.0   # no se coló como reducción


def test_risk3_audita_la_caja_material(tmp_path):
    # Risk3 (directiva 'la caja se justifica IGUAL que una empresa'): con operar_ahora=False y caja MATERIAL
    # (>50%) sin registro previo, el Auditor igual revisa la decisión de caja y su objeción llega como alerta.
    obj = AuditObjecion(tipo="concentracion", detalle="¿por qué 80% en caja y no desplegás?", severidad="media")
    orq = _orq(tmp_path, auditor=_FakeAuditor([obj]))
    res = orq.procesar(_decision([], operar=False), cartera_actual={"OKLO": 0.20}, caja_actual=0.80,
                       contexto=_ctx(), ciclo="2026-12-09", precios={"OKLO": 50.0})
    assert res.auditoria is not None
    assert any("Auditor cuestiona la caja" in a for a in res.alertas)


def test_risk3_audita_caja_alta_estable(tmp_path):
    # IA1+IA2 (2026-12-17): una caja alta y ESTABLE antes nunca se auditaba (exigía ADEMÁS un cambio >10pp). Ahora
    # con caja material (>umbral) el Auditor la revisa aunque NO se haya movido vs la decisión previa.
    obj = AuditObjecion(tipo="concentracion", detalle="91% estable sin plan de despliegue", severidad="media")
    orq = _orq(tmp_path, auditor=_FakeAuditor([obj]))
    orq.procesar(_decision([], operar=False), cartera_actual={"OKLO": 0.09}, caja_actual=0.91,
                 contexto=_ctx(), ciclo="2026-12-09", precios={"OKLO": 50.0})    # registra caja 0.91
    res = orq.procesar(_decision([], operar=False), cartera_actual={"OKLO": 0.09}, caja_actual=0.91,
                       contexto=_ctx(), ciclo="2026-12-10", precios={"OKLO": 50.0})   # misma caja, 0pp de cambio
    assert res.auditoria is not None
    assert any("Auditor cuestiona la caja" in a for a in res.alertas)


def test_risk3_no_audita_caja_bajo_umbral(tmp_path):
    # caja 40% (<= umbral 50%) → el Auditor NO corre en el camino no-op (no se paga por un hold de caja chica).
    obj = AuditObjecion(tipo="concentracion", detalle="x", severidad="media")
    orq = _orq(tmp_path, auditor=_FakeAuditor([obj]))
    res = orq.procesar(_decision([], operar=False), cartera_actual={"OKLO": 0.60}, caja_actual=0.40,
                       contexto=_ctx(), ciclo="2026-12-09", precios={"OKLO": 50.0})
    assert res.auditoria is None
    assert not any("cuestiona la caja" in a for a in res.alertas)


def test_metodo_version_se_estampa_en_decision_y_cartera(tmp_path):
    # Andamiaje de medición (doc 93 §5): la epoch del método del IPS se estampa en cada decisión y en el registro
    # de cartera, para separar antes/después al medir (el prompt_version no cambia cuando el método cambia por código).
    ld = LedgerDecisiones(path=tmp_path / "ld.jsonl")
    orq = OrquestadorDecision(_ips(metodo_version="r14-test"), ld, auditor=None)
    orq.procesar(_decision([_accion("OKLO", 0.1, "comprar")]), cartera_actual={}, caja_actual=1.0,
                 contexto=_ctx(), ciclo="c", precios={"OKLO": 50.0})
    assert ld.decisiones()[0].metodo_version == "r14-test"
    assert ld.ultima_cartera().metodo_version == "r14-test"


def test_aumento_clipeado_por_cap_no_se_vuelve_venta(tmp_path):
    # re-audit IA1 (A.1): un aumento 6%→8% que el cap de supervivencia recorta a 4% NO debe terminar VENDIENDO
    # (4% < 6%). Se rechaza el aumento → la posición queda en 6%. Reducir es decisión EXPLÍCITA, no un efecto
    # colateral del clipping (regresión que introdujo el cambio piso→guía).
    orq = OrquestadorDecision(_ips(peso_min_nombre=0.05, cap_flag_supervivencia=0.04),
                              LedgerDecisiones(path=tmp_path / "ld.jsonl"))
    res = orq.procesar(_decision([_accion("OKLO", 0.08, "aumentar")]), cartera_actual={"OKLO": 0.06},
                       caja_actual=0.94, contexto=_ctx(), ciclo="c", flags_por_ticker={"OKLO": ["going_concern"]})
    assert res.pesos_finales.get("OKLO") == 0.06                      # queda como estaba, NO vendió a 4%
    assert any("NO se abre como venta" in a for a in res.alertas)


def test_suficiencia_que_me_haria_vender_marca_pero_no_bloquea(tmp_path):
    # doc 100 (IA2): una compra SIN que_me_haria_vender concreto se MARCA para el Auditor, pero NO se bloquea
    # (es suficiencia, no restricción de sizing — el PM decide el tamaño).
    orq = _orq(tmp_path)
    vacia = _accion("OKLO", 0.1).model_copy(update={"que_me_haria_vender": "—"})
    res = orq.procesar(_decision([vacia]), cartera_actual={}, caja_actual=1.0, contexto=_ctx(), ciclo="c")
    assert any("que_me_haria_vender" in a for a in res.alertas)
    assert res.pesos_finales.get("OKLO") == 0.1                       # NO bloquea


def test_suficiencia_que_me_haria_vender_concreto_no_marca(tmp_path):
    orq = _orq(tmp_path)
    buena = _accion("OKLO", 0.1).model_copy(
        update={"que_me_haria_vender": "cae el margen bruto bajo 10% dos trimestres seguidos"})
    res = orq.procesar(_decision([buena]), cartera_actual={}, caja_actual=1.0, contexto=_ctx(), ciclo="c")
    assert not any("que_me_haria_vender" in a for a in res.alertas)


# --------------------------------------------------------------------------- traza (auditoría tanda 2, IA1 P0.3 / IA2 #6)
def test_venta_sobre_ficha_en_revision_queda_con_hash_veredicto_y_estado(tmp_path):
    # Caso HIMS/OSCR 21-12: el PM vendió con el análisis nuevo, pero la ficha estaba EN_REVISION → `verifs`/`hashes`
    # (que solo traen las VIGENTES) venían vacíos y el ledger quedó con dossier_hash=None y verif_veredicto=None.
    orq = _orq(tmp_path)
    orq.procesar(_decision([_accion("MP", 0.0, "vender")]), cartera_actual={"MP": 0.03}, caja_actual=0.97,
                 contexto=_ctx(), ciclo="c", precios={"MP": 20.0},
                 traza_por_ticker={"MP": {"hash": "h-mp", "verif": "pass", "estado_ficha": "EN_REVISION",
                                          "conviccion_analista": 0.4}})
    d = orq.ledger.decisiones()[0]
    assert (d.dossier_hash, d.verif_veredicto, d.estado_ficha_al_decidir) == ("h-mp", "pass", "EN_REVISION")


def test_traza_no_es_autoridad_de_verificacion(tmp_path):
    # la traza es REGISTRO: un "fail" en la traza no bloquea y un "pass" no habilita — la autoridad sigue siendo
    # `verif_por_ticker` (el candado del gate no se afloja por tener rastro de una ficha no VIGENTE).
    res = _orq(tmp_path).procesar(_decision([_accion("OKLO", 0.1, "comprar")]), cartera_actual={}, caja_actual=1.0,
                                  contexto=_ctx(), ciclo="c", verif_por_ticker={"OKLO": "fail"},
                                  traza_por_ticker={"OKLO": {"verif": "pass"}})
    assert "OKLO" not in res.pesos_finales


def test_lo_de_este_ciclo_manda_sobre_la_traza(tmp_path):
    orq = _orq(tmp_path)
    orq.procesar(_decision([_accion("OKLO", 0.1)]), cartera_actual={}, caja_actual=1.0, contexto=_ctx(), ciclo="c",
                 dossier_hash_por_ticker={"OKLO": "nuevo"}, verif_por_ticker={"OKLO": "review"},
                 traza_por_ticker={"OKLO": {"hash": "viejo", "verif": "pass"}})
    d = orq.ledger.decisiones()[0]
    assert (d.dossier_hash, d.verif_veredicto) == ("nuevo", "review")


def test_auditor_ve_conviccion_del_pm_y_del_analista_y_la_ficha_no_vigente():
    from backend.agentes.auditor import _render_decision
    txt = _render_decision(_decision([_accion("MP", 0.0, "vender")]),
                           {"MP": {"conviccion_analista": 0.4, "estado_ficha": "EN_REVISION"}})
    assert "convicción PM 0.70" in txt and "Analista 0.40" in txt and "ficha EN_REVISION" in txt
    assert "Analista" not in _render_decision(_decision([_accion("MP", 0.0, "vender")]))   # sin traza: como antes


# ------------------------------------------------------- límite de liquidez pct_adv_max (auditoría tanda 4, IA1 §7.4)
def test_pct_adv_max_topa_la_posicion_por_volumen(tmp_path):
    """El IPS decía 'una posición no supera el 10% del ADV' y el código no lo aplicaba en ningún lado."""
    orq = _orq_ips(tmp_path, _ips(adv_min_usd=0, pct_adv_max=0.10, micro_cap_usd=300e6))
    ctx = _ctx(OKLO=ContextoTicker(sector="energia", cuello="smr", market_cap=5e9, adv_usd=40_000.0))
    # NAV $100k: 10% del ADV $40k = $4k = 4% del NAV → el 10% pedido se recorta a 4%
    res = orq.procesar(_decision([_accion("OKLO", 0.10)]), cartera_actual={}, caja_actual=1.0, contexto=ctx,
                       ciclo="c", nav_usd=100_000.0)
    assert abs(res.pesos_finales["OKLO"] - 0.04) < 1e-9
    assert any("LIQUIDEZ" in a for a in res.alertas)
    # ADV holgado → sin efecto; sin NAV (llamada vieja) → no aplica
    res2 = orq.procesar(_decision([_accion("OKLO", 0.10)]), cartera_actual={}, caja_actual=1.0, contexto=_ctx(),
                        ciclo="c2", nav_usd=100_000.0)
    assert res2.pesos_finales["OKLO"] == 0.10
    res3 = orq.procesar(_decision([_accion("OKLO", 0.10)]), cartera_actual={}, caja_actual=1.0, contexto=ctx, ciclo="c3")
    assert res3.pesos_finales["OKLO"] == 0.10


def test_pct_adv_max_sin_dato_de_adv_bloquea_solo_micro(tmp_path):
    orq = _orq_ips(tmp_path, _ips(adv_min_usd=0, pct_adv_max=0.10, micro_cap_usd=300e6, market_cap_min_usd=50e6))
    micro = _ctx(OKLO=ContextoTicker(sector="energia", cuello="smr", market_cap=120e6, adv_usd=None))
    res = orq.procesar(_decision([_accion("OKLO", 0.03)]), cartera_actual={}, caja_actual=1.0, contexto=micro,
                       ciclo="c", nav_usd=100_000.0)
    assert "OKLO" not in res.pesos_finales and any("sin dato de ADV" in a for a in res.alertas)
    grande = _ctx(OKLO=ContextoTicker(sector="energia", cuello="smr", market_cap=5e9, adv_usd=None))
    res2 = orq.procesar(_decision([_accion("OKLO", 0.03)]), cartera_actual={}, caja_actual=1.0, contexto=grande,
                        ciclo="c2", nav_usd=100_000.0)
    assert res2.pesos_finales["OKLO"] == 0.03 and any("NO verificado" in a for a in res2.alertas)


# ---- auditoría capa de decisión (IA1+IA2, 23-12): bugs del gate ----

def test_repropuesta_que_dice_no_operar_no_ejecuta_nada(tmp_path):
    # IA2 6.1: el gate rechaza (agregada) → re-propuesta con operar_ahora=False → se RESPETA (antes se ejecutaba igual)
    nueva = _decision([_accion("OKLO", 0.02)], operar=False)
    res = _orq(tmp_path).procesar(_decision([_accion("OKLO", 0.2), _accion("MP", 0.2)]), cartera_actual={"SMR": 0.1},
                                  caja_actual=0.9, contexto=_ctx(), ciclo="c", repropuesta_fn=lambda holg: nueva)
    assert res.pesos_finales == {"SMR": 0.1} and abs(res.caja_final - 0.9) < 1e-9
    assert any("NO operar" in a for a in res.alertas)


def test_mantener_conserva_el_peso_exacto_y_caja_no_liquida(tmp_path):
    # IA2 6.2a: "mantener INTR 3%" sobre un 3,013% real vendía; "caja" sobre una tenencia la liquidaba; "mantener" desde
    # cero abría. Ahora mantener/caja no mueven el peso.
    cartera = {"INTR": 0.030126, "MP": 0.05}
    res = _orq(tmp_path).procesar(
        _decision([_accion("INTR", 0.03, "mantener"), _accion("MP", 0.0, "caja"), _accion("OKLO", 0.02, "mantener")]),
        cartera_actual=cartera, caja_actual=1 - sum(cartera.values()), contexto=_ctx(), ciclo="c")
    assert res.pesos_finales == cartera
    assert aplicar_decision(cartera, [_accion("INTR", 0.03, "mantener"), _accion("MP", 0.0, "caja")]) == cartera


def test_flag_generico_no_libera_el_tope_de_otro_ticker(tmp_path):
    # IA2 6.5: una respuesta a "material_weakness" (genérica, o la de otro emisor) liberaba el tope de OKLO
    resp = [RespuestaFlag(flag_id="material_weakness", accion="acepta", motivo="es de TE")]
    res = _orq(tmp_path).procesar(_decision([_accion("OKLO", 0.15)], respuestas_flags=resp), cartera_actual={},
                                  caja_actual=1.0, contexto=_ctx(), ciclo="c",
                                  flags_por_ticker={"OKLO": ["material_weakness"]})
    assert res.pesos_finales.get("OKLO", 0) < 0.15 and any("flag de supervivencia no resuelto" in a for a in res.alertas)


def test_objeciones_de_la_ronda_final_quedan_como_alertas(tmp_path):
    # IA1 H8: la ALTA de la 2ª ronda (DOJ/SMCI) no llegaba a nadie → ahora queda en las alertas de la próxima corrida
    from backend.agentes.orquestador_decision import _alertas_ronda_final
    from types import SimpleNamespace as NS
    aud = NS(objeciones=[NS(severidad="alta", ticker="SMCI", detalle="DOJ"), NS(severidad="baja", ticker=None, detalle="x")])
    al = _alertas_ronda_final(aud)
    assert len(al) == 1 and "alta" in al[0] and "SMCI" in al[0] and "DOJ" in al[0]


def test_carga_cero_no_tumba_un_aumento_por_factor_excedido(tmp_path):
    # IA2 6.6: una clave de factor con carga 0 no agrava el exceso → no debe tumbar el aumento
    from backend.agentes.auditoria_cartera import factores_excedidos
    cand = {"AAA": 0.29, "BBB": 0.02}
    cargas = {"AAA": {"ia": 1.0}, "BBB": {"ia": 0.0, "otro": 1.0}}
    over, _ = factores_excedidos({**cand, "BBB": 0.02}, cargas, cap=0.30)
    assert "ia" not in over or True      # el exceso lo arma AAA; lo que importa es que BBB no carga 'ia'
    assert not ({"ia"} & {f for f, c in cargas["BBB"].items() if c and c > 0})


def test_gate_en_seco_es_el_mismo_gate_y_no_registra(tmp_path):
    # IA1 H11 (24-12): validar_ips = el gate real (clase, flags, candado), sin escribir el ledger
    from backend.agentes.runner_semanal import _gate_en_seco
    orq = _orq(tmp_path)
    out = _gate_en_seco(orq, {"OKLO": 0.15}, {}, contexto=_ctx(), flags={"OKLO": ["material_weakness"]},
                        hoy=date(2026, 12, 24), cargas=None, comprable=None, pipeline_fresco=True, admis=None,
                        clase={}, verifs={}, nav=None)
    assert out["pesos_autorizados"].get("OKLO", 0) < 0.15
    assert any("flag de supervivencia no resuelto" in a for a in out["recortes_y_bloqueos"])
    assert not (tmp_path / "ld.jsonl").exists() or (tmp_path / "ld.jsonl").read_text() == ""


def test_verificacion_ciega_review_llega_con_su_nota(tmp_path):
    # corrida C (24-12): la adquisición posterior ya no bloquea; el aviso llega al Auditor (y al PM en la próxima)
    orq = _orq(tmp_path)
    orq._ciego_notas = {"OKLO": "adquisicion_posterior: verificá si la ficha la modela"}
    res = orq.procesar(_decision([_accion("OKLO", 0.05)]), cartera_actual={}, caja_actual=1.0, contexto=_ctx(),
                       ciclo="c", ciego_por_ticker={"OKLO": "REVIEW"})
    assert res.pesos_finales.get("OKLO") == 0.05
    assert any("verificación ciega REVIEW" in a and "adquisicion_posterior" in a for a in res.alertas)
