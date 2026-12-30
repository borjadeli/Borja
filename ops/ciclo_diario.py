"""run_cycle diario (doc 85 §9) — el pipeline autónomo encadenado. Lo corre el scheduler post-cierre.

poller → latido → drenaje → decide DESPERTAR al PM (cambio de zona / deep en COMPRA / regla de salida). Con LOCK
(un solo ciclo a la vez; un reinicio NO duplica) e idempotencia por día. El $0 (poller/latido) + el drenaje
(LLM) corren siempre; el PM se despierta solo si hay motivo (se persiste el motivo para la corrida del PM).
"""
from __future__ import annotations

import argparse
import json
import os
import time
from datetime import date, timedelta
from pathlib import Path

from backend.agentes.ciclo import correr_ciclo
from backend.agentes.pipeline_estado import PipelineEstado

_LOCK = Path("data/ciclo.lock")
_DESPERTAR = Path("data/despertar_pm.json")
_LOCK_TTL = 3600         # un lock más viejo que esto se considera huérfano (proceso muerto)


def _tomar_lock() -> bool:
    _LOCK.parent.mkdir(parents=True, exist_ok=True)
    if _LOCK.exists() and (time.time() - _LOCK.stat().st_mtime) < _LOCK_TTL:
        return False                       # otro ciclo corriendo (lock vivo)
    _LOCK.write_text(str(os.getpid()))
    return True


def _soltar_lock() -> None:
    try:
        _LOCK.unlink()
    except FileNotFoundError:
        pass


_EJECUTADAS = Path("data/salidas_ejecutadas.json")
_MOTIVOS_NOTIF = Path("data/motivos_notificados.json")


def _dedup_motivos(motivos: list, hoy: date, ventana_dias: int = 7) -> list:
    """P0-2b (review r11): un mismo motivo no despierta dos veces dentro de `ventana_dias` (el mismo 8-K en el
    lookback de 7 días, o un falsador SUSPECTED persistente). Re-despierta si reaparece tras la ventana (recordatorio
    semanal). PURO salvo la persistencia en `_MOTIVOS_NOTIF`."""
    try:
        notif = json.loads(_MOTIVOS_NOTIF.read_text())
    except Exception:  # noqa: BLE001
        notif = {}
    nuevos = []
    for m in motivos:
        last = notif.get(m)
        if last is None or (hoy - date.fromisoformat(last)).days >= ventana_dias:
            nuevos.append(m)
            notif[m] = hoy.isoformat()          # el timestamp se actualiza SOLO cuando despierta
    notif = {k: v for k, v in notif.items() if (hoy - date.fromisoformat(v)).days <= 30}   # prune >30d
    _MOTIVOS_NOTIF.parent.mkdir(parents=True, exist_ok=True)
    _MOTIVOS_NOTIF.write_text(json.dumps(notif, ensure_ascii=False, indent=2), encoding="utf-8")
    return nuevos


def _ya_ejecutadas() -> set:
    try:
        return set(json.loads(_EJECUTADAS.read_text()))
    except Exception:  # noqa: BLE001
        return set()


def _marcar_ejecutadas(claves: set) -> None:
    _EJECUTADAS.parent.mkdir(parents=True, exist_ok=True)
    _EJECUTADAS.write_text(json.dumps(sorted(_ya_ejecutadas() | claves), ensure_ascii=False, indent=2))


def _clave(s) -> str:
    return f"{s.ticker}:{s.fuente}"


def _planear_salidas(duras, ya: set, pesos_actuales: dict) -> tuple:
    """PURO (testeable): dadas las salidas DURAS, las claves YA ejecutadas (ticker:fuente) y los pesos actuales
    de la cartera, devuelve (pesos_finales, claves_nuevas). SOLO SALIDA_TOTAL cuenta (tier B/C despiertan al PM,
    no se auto-ejecutan); IDEMPOTENTE (una salida ya disparada no se repite); toca SOLO el ticker de la salida (el
    resto de la cartera queda igual). Sin salidas nuevas → (None, set())."""
    from backend.agentes.reglas_salida import pesos_tras_salidas
    nuevas = [s for s in duras if s.accion == "SALIDA_TOTAL" and _clave(s) not in ya]
    if not nuevas:
        return None, set()
    return pesos_tras_salidas(pesos_actuales, nuevas), {_clave(s) for s in nuevas}


def _ejecutar_salidas(duras) -> list:
    """Ejecuta SOLO las salidas tier A (SALIDA_TOTAL → vende la posición) en el paper. r10: el determinismo se
    limita a lo catastrófico; tier B/C despiertan al PM. IDEMPOTENTE: una salida ya disparada (por accession/id)
    no se repite. Pesos = valor de mercado / equity; toca SOLO el ticker de la salida (no rebalancea el resto).
    La lógica pura (filtro + idempotencia + pesos) está en `_planear_salidas`; acá va solo el IO."""
    from backend.agentes.datos_reales import abrir_paper, precios_de, recolectar_snapshots
    from backend.agentes.orquestador_decision import ResultadoDecision
    from backend.agentes.paper_pm import ejecutar as ejecutar_paper
    from backend.ledger import core
    ya = _ya_ejecutadas()
    if not any(s.accion == "SALIDA_TOTAL" and _clave(s) not in ya for s in duras):   # nada nuevo → no abrir el paper
        return []
    paper = abrir_paper(capital_inicial=100_000.0, fecha=date.today())
    try:
        tks_pos = list(core.proyectar(paper, {})["posiciones"].keys())
        tks = sorted(set(tks_pos) | {s.ticker.upper() for s in duras if s.accion == "SALIDA_TOTAL"})
        precios = precios_de(recolectar_snapshots(tks))
        proy = core.proyectar(paper, precios)
        equity = proy["equity"] or 1.0
        pesos = {t.upper(): round((pp.shares * precios.get(t.upper(), 0.0)) / equity, 6)
                 for t, pp in proy["posiciones"].items()}        # peso = valor de mercado / equity (.upper: patrón del runner)
        finales, claves = _planear_salidas(duras, ya, pesos)
        if finales is None:
            return []
        res = ResultadoDecision(pesos_objetivo=finales, pesos_finales=finales,
                                caja_final=round(1.0 - sum(finales.values()), 6), clip="none", no_action=False)
        # 30-12 (IA2 H1): la venta sale a la apertura de la próxima sesión (orden), no al último precio. Cancela solo
        # las órdenes pendientes de ese ticker (las del PM sobre otros nombres siguen).
        rp = ejecutar_paper(paper, res, precios=precios, fecha_fill=date.today(), diferido=True,
                            ciclo=f"salida_tierA_{date.today().isoformat()}", reemplaza="mismos")
        paper.commit()                                         # P0-1: sin commit, close() hace ROLLBACK → la salida
        _marcar_ejecutadas(claves)                             # se perdía. Marcar idempotencia SOLO tras commitear OK.
        return getattr(rp, "ordenes", [])
    finally:
        paper.close()


def correr(drenar_presupuesto: float = 6.0, con_drenaje: bool = True, despertar_pm: bool = True) -> None:
    if not _tomar_lock():
        print("⚠️  ya hay un ciclo corriendo (lock vivo) — se saltea para no duplicar")
        return
    try:
        from ops.job_fichas import main as _latido_main
        from ops.poller import correr as _poller_correr
        # 30-12 (IA2 H1): las órdenes del paper se llenan todos los días hábiles, haya PM o no.
        try:
            from ops.correr_semana_v2 import _llenar_ordenes_pendientes
            _llenar_ordenes_pendientes()
        except Exception as e:  # noqa: BLE001 — no tumba el ciclo
            print(f"⚠️  no pude llenar las órdenes pendientes: {e}")

        def _poller():
            # el poller ya persiste EN_REVISION + marca el dead-man's-switch; devolvemos lo que importa al ciclo
            from backend.agentes.ficha_store import StoreFichas
            from backend.agentes.poller import pollear
            from backend.agentes.reglas_salida import evaluar_reglas_salida
            from backend.agentes.falsadores import confirmados_para_salida
            from backend.agentes.datos_reales import valor_fn_falsadores
            from backend.services.edgar import filings_poller
            store = StoreFichas(); fichas = store.todos()
            # F5 (2ª IA): distinguir 'sin filings' de 'EDGAR caído'. get_recent_filings devuelve [] en ambos; el wrapper
            # chequea que el CIK resuelva — si no, LANZA → pollear lo cuenta como error (baja la cobertura).
            from backend.services.edgar import get_cik

            def _filings(tk):
                if not get_cik(tk):
                    raise RuntimeError(f"no se pudo resolver CIK de {tk} (EDGAR caído / nombre no-SEC)")
                return filings_poller(tk, dias=7)   # US + extranjeras (6-K/20-F/40-F/F-1/F-3); 6-K clasificado
            rp = pollear(fichas, filings_fn=_filings, hoy=date.today())
            for tk in rp.en_revision:
                store.set(fichas[tk])
            store.guardar()
            # Fase 2 (triangulación): persistir TODO evento detectado en el ledger (nada se olvida; 7.01/8.01 = leads
            # pendientes de evaluar). Best-effort. La capa que EVALÚA materialidad (web/LLM) drena pendientes() aparte.
            try:
                from backend.agentes.evento_ledger import EventoLedger
                nuevos = EventoLedger().registrar(rp.eventos)
                if nuevos:
                    print(f"  eventos nuevos al ledger: {len(nuevos)} ({sorted({e.ticker for e in nuevos})})")
            except Exception as e:  # noqa: BLE001 — el ledger de eventos no debe tumbar el ciclo
                print(f"  aviso: no pude registrar eventos en el ledger: {e}")
            # DEAD-MAN'S SWITCH: solo 'fresco' si el poller VIO ≥95% de los tickers (si EDGAR estuvo caído, NO marca →
            # el candado se cierra en el gate por falta de pipeline fresco, en vez de comprar sobre datos viejos).
            # + 0 fichas ⇒ NO fresco (hueco 16→21-12: con el store vacío 'cobertura 0/0' daba True y marcaba fresco).
            from backend.agentes.poller import puede_marcar_fresco
            _ok_fresco, _motivo_fresco = puede_marcar_fresco(len(fichas), rp)
            if _ok_fresco:
                PipelineEstado().marcar("poller")
            else:
                print(f"  poller: {_motivo_fresco} — NO marco fresco (dead-man's switch: candado se cierra)")
            from ops.poller import _posiciones
            # REVALIDACIÓN (auditoría 2026-11-27): una ficha NO-tenencia que pasa a EN_REVISION se encola para re-análisis
            # barato → la mejora de fundamentals vuelve a la mesa del PM (hoy desaparecía). Best-effort + tope de costo.
            try:
                from backend.agentes.poller import revalidaciones_a_encolar, revalidaciones_por_tiempo
                from backend.agentes.research_queue import ResearchQueue
                q = ResearchQueue()
                # review IA1 #16: los 3 bloques (revalidaciones · eventos · gate contexto) son INDEPENDIENTES — un
                # fallo en uno NO debe impedir los otros. Cada uno con su propio try.
                try:
                    # por ESTADO (todas las EN_REVISION, no solo las de esta llamada) → cacha las que quedaron trabadas.
                    for tk in revalidaciones_a_encolar(fichas, posiciones=_posiciones()):
                        q.encolar(tk, origen="REVALIDACION", prioridad="P2",
                                  motivo="ficha EN_REVISION por filing material (revalidar fundamentals)")
                    # EXTRANJEROS: el poller por evento no los ve (sin filings SEC) → revalidación por TIEMPO (TTL).
                    for tk in revalidaciones_por_tiempo(fichas, posiciones=_posiciones(), hoy=date.today()):
                        q.encolar(tk, origen="TTL", prioridad="P2",
                                  motivo="extranjero sin filings SEC — revalidación por tiempo (TTL)")
                except Exception as e:  # noqa: BLE001 — un fallo en revalidaciones no frena eventos/gate contexto
                    print(f"  aviso: no pude encolar revalidaciones: {e}")
                # Fase 2: EVALUAR los leads del ledger (web liviano) → los materiales encolan revalidación / dejan
                # alerta al PM. Acotado por el tope global del mes (base._gate_presupuesto) + un cupo por corrida.
                try:
                    from backend.agentes.evaluador_eventos import aplicar_consecuencias, drenar_eventos
                    from backend.agentes.evento_ledger import EventoLedger
                    led = EventoLedger()
                    tesis = {tk.upper(): (getattr(f, "tesis_resumen", "") or "") for tk, f in fichas.items()}
                    # review IA2 #8: no gastar Haiku en eventos de fichas que YA están EN_REVISION (la revalidación por
                    # estado ya las cubre); el evaluador atiende los leads de nombres que no están en revisión.
                    en_rev = {tk.upper() for tk, f in fichas.items() if getattr(f, "estado", None) == "EN_REVISION"}
                    res_ev = drenar_eventos(led, tesis_fn=lambda tk: tesis.get(tk.upper(), ""), cap=5, excluir=en_rev)

                    def _cerrar_candado(tk):   # review IA1 #10.2: revalidar DEBE cerrar el candado (EN_REVISION)
                        f = fichas.get(tk)
                        if f is not None and getattr(f, "estado", None) == "VIGENTE":
                            f.estado = "EN_REVISION"
                            f.motivos_revision = list(getattr(f, "motivos_revision", None) or []) + [
                                "evaluador de eventos: lead material → revalidar"]
                            store.set(f); store.guardar()

                    def _alerta_pm(txt):       # review IA1 #10.1: las alertas DEBEN llegar al PM (persistir, no imprimir)
                        import json as _json
                        from pathlib import Path as _P
                        ap = _P("data/alertas_pm_v2.json")
                        try:
                            prev = _json.loads(ap.read_text()) if ap.exists() else []
                        except Exception:  # noqa: BLE001
                            prev = []
                        if txt not in prev:
                            ap.write_text(_json.dumps(prev + [txt], ensure_ascii=False), encoding="utf-8")

                    acc = aplicar_consecuencias(
                        led, encolar_fn=lambda tk, motivo: q.encolar(tk, origen="REVALIDACION", prioridad="P2", motivo=motivo),
                        cerrar_candado_fn=_cerrar_candado, alerta_fn=_alerta_pm)
                    if res_ev["evaluados"] or acc["revalidar"] or acc["alertas"]:
                        print(f"  eventos evaluados: {res_ev['evaluados']} · revalidar={sorted(acc['revalidar'])} "
                              f"· alertas={len(acc['alertas'])} · ${res_ev['costo']:.2f}")
                except Exception as e:  # noqa: BLE001 — la evaluación de eventos no debe tumbar el ciclo
                    print(f"  aviso: no pude evaluar/aplicar eventos del ledger: {e}")
                # Fase 2 — GATE DE CONTEXTO POR PRECIO ('¿por qué cayó?'): una ficha VIGENTE que cayó fuerte podría
                # leerse como 'más barata = compra' sin saber la razón. Chequeo web: si la tesis puede estar afectada,
                # se cierra el candado (EN_REVISION) hasta re-deepear. Acotado por el tope global + cupo.
                try:
                    import json as _json
                    from pathlib import Path as _P
                    from backend.agentes.base import PresupuestoAgotado
                    from backend.agentes.gate_contexto import contexto_de_precio, nombres_a_chequear
                    from backend.services.market_data import get_price_history as get_price_history_ctx

                    def _var(tk):   # variación ~5 ruedas (caída reciente)
                        h = [d.get("close") for d in (get_price_history_ctx(tk, period="1mo") or []) if d.get("close")]
                        return (h[-1] / h[-6] - 1.0) if len(h) >= 6 and h[-6] else None

                    # #11.3: no re-chequear el MISMO movimiento contra la MISMA versión de tesis (ticker→fecha_deep ya visto).
                    _cp = _P("data/gate_contexto_visto.json")
                    try:
                        visto = _json.loads(_cp.read_text()) if _cp.exists() else {}
                    except Exception:  # noqa: BLE001
                        visto = {}

                    def _cerrar(tk, motivo):
                        if fichas[tk].estado == "VIGENTE":
                            fichas[tk].estado = "EN_REVISION"
                            fichas[tk].motivos_revision = list(getattr(fichas[tk], "motivos_revision", None)
                                                               or []) + [str(motivo)[:200]]
                            store.set(fichas[tk]); store.guardar()
                        q.encolar(tk, origen="REVALIDACION", prioridad="P1", motivo=motivo[:160])

                    # #11.3 + review IA2 #6: no re-chequear si (a) ya se vio esta versión de tesis, o (b) la ficha se
                    # (re)investigó en los últimos ~7 días (ese deep YA vio la caída → re-chequear sería un loop diario).
                    _corte = (date.today() - timedelta(days=7)).isoformat()
                    seleccion = [tk for tk in nombres_a_chequear(fichas, _var, umbral_caida=0.15, cap=3)
                                 if visto.get(tk) != (getattr(fichas[tk], "fecha_deep", None) or "")
                                 and (getattr(fichas[tk], "fecha_deep", None) or "") < _corte]
                    for i, tk in enumerate(seleccion):
                        fd = getattr(fichas[tk], "fecha_deep", None) or ""
                        try:
                            r = contexto_de_precio(tk, variacion_pct=(_var(tk) or 0.0),
                                                   tesis_resumen=(getattr(fichas[tk], "tesis_resumen", "") or ""))
                        except PresupuestoAgotado:
                            # #11.1 fail-closed: sin poder verificar, las caídas fuertes RESTANTES se pausan (no comprables).
                            for tk2 in seleccion[i:]:
                                _cerrar(tk2, "caída fuerte sin verificar (presupuesto agotado) → revisar antes de comprar")
                            print("  gate contexto: presupuesto agotado → caídas sin verificar quedan EN_REVISION (fail-closed)")
                            break
                        visto[tk] = fd                                  # chequeado esta versión (no re-pagar el mismo movimiento)
                        # #11.1 fail-closed: solo se MANTIENE vigente si hubo respuesta CLARA 'la tesis NO está afectada'.
                        if r is None or r.get("tesis_afectada") or r.get("confianza") == "baja":
                            motivo = (f"caída de precio — {('causa que toca la tesis: ' + str(r.get('razon',''))) if r else 'sin verificar (ante duda, revisar)'}")
                            _cerrar(tk, motivo)
                            print(f"  gate contexto: {tk} → EN_REVISION (candado cerrado; {'afectada' if r else 'sin respuesta'})")
                    try:
                        _cp.write_text(_json.dumps(visto, ensure_ascii=False), encoding="utf-8")
                    except Exception:  # noqa: BLE001
                        pass
                except Exception as e:  # noqa: BLE001 — el gate de contexto no debe tumbar el ciclo
                    print(f"  aviso: no pude correr el gate de contexto: {e}")
            except Exception as e:  # noqa: BLE001 — encolar no debe tumbar el ciclo
                print(f"  aviso: no pude encolar revalidaciones: {e}")
            salidas = evaluar_reglas_salida(
                rp.eventos, posiciones=_posiciones(),
                falsadores_confirmados=confirmados_para_salida(
                    fichas, valor_fn=valor_fn_falsadores(), hoy=date.today()))   # P0-2a: no despertar por OK diario
            return {"en_revision": rp.en_revision, "salidas": salidas}

        def _latido():
            _latido_main()                  # recalcula zonas + persiste alertas de cambio de zona
            PipelineEstado().marcar("latido")
            try:
                return list(json.loads((Path("data/alertas_fichas_v2.json")).read_text()).get("alertas", []))
            except Exception:  # noqa: BLE001
                return []

        def _drenar():
            if not con_drenaje:
                return []
            from backend.agentes.drenaje import drenar
            from backend.agentes.research_queue import ResearchQueue
            from ops.drenar_cola import _deep_real, _fichas_politica, cubierto_fn_real
            q = ResearchQueue()
            # DEEPS POR GOTEO (operador 2026-12-21): no se drena con la API — se cierran a $0 los pedidos ya cubiertos
            # por un deep posterior, se DESCARTAN los re-deeps sin motivo (politica_redeep, 23-12) y se AGENDA la corrida
            # de goteo (Claude Code en plan flat, la lanza el tick de claude_agenda). La corrida empieza por el
            # MANTENIMIENTO de fichas EN_REVISION (23-12: "que funcione fluido") → se agenda también si solo hay eso.
            from backend.agentes.goteo import agendar_goteo, deeps_via
            if deeps_via() == "goteo":
                from backend.agentes.ficha_store import StoreFichas
                from backend.agentes.goteo import seleccionar
                fichas_hoy = {tk.upper(): f for tk, f in StoreFichas().todos().items()}
                try:
                    seleccionar(q, fichas_hoy, max_n=0)
                except Exception as e:  # noqa: BLE001 — cerrar cubiertos es higiene; no frena el agendado
                    print(f"  aviso: no pude cerrar pedidos cubiertos: {e}")
                try:
                    from backend.agentes.mantenimiento_fichas import pendientes as _pend_mant
                    mant = [m["ticker"] for m in _pend_mant(fichas_hoy)]
                except Exception as e:  # noqa: BLE001 — sin la lista, el goteo igual corre si hay pedidos
                    print(f"  aviso: no pude listar el mantenimiento de fichas: {e}")
                    mant = []
                if not q.pendientes() and not mant:
                    return []
                gid = agendar_goteo(q, forzar=bool(mant))
                print(f"  cola → goteo: {len(q.pendientes())} pedido(s) pendiente(s)"
                      + (f" + mantenimiento de {', '.join(mant)}" if mant else "") + "; "
                      + (f"agendado {gid}" if gid else "sin agendar (vacía o ya hay una corrida activa hoy)"))
                return []
            if not q.pendientes():
                return []
            # F3 (2ª IA): el drenaje NO puede gastar $6/día ciego (~$126/mes vs tope $100) — mata el sobre del comité
            # semanal, que entra en modo corte y saltea el deep por evento de las TENENCIAS. Capea contra lo que queda
            # del MES (misma fuente que el semanal, llm_calls) reservando un colchón para el comité agendado.
            disponible = drenar_presupuesto
            try:
                from backend.agentes.ips import IPS
                from backend.agentes.presupuesto import disponible_para_cola, gastado_mes_usd
                cfg = IPS.cargar().cfg
                disponible = disponible_para_cola(
                    gastado_mes=gastado_mes_usd(date.today()),
                    tope_mes=float(cfg.get("presupuesto_usd_mes", 100.0)),
                    reserva_comite=float(cfg.get("reserva_comite_semanal_usd", 25.0)),
                    tope_diario=drenar_presupuesto)
            except Exception as e:  # noqa: BLE001 — si no se puede leer el mes, cae al tope diario (fail-safe)
                print(f"  aviso: no pude leer el gasto del mes (uso tope diario): {e}")
            if disponible < 2.0:
                print(f"  drenaje saltado: presupuesto del mes agotado (disponible ${disponible:.2f} para la cola)")
                return []
            # cubierto_fn: un pedido que ya tuvo un deep POSTERIOR (p.ej. por goteo) se cierra a $0, no se re-paga.
            r = drenar(q, deep_fn=_deep_real, presupuesto_disponible=disponible, costo_estimado=2.0,
                       cubierto_fn=cubierto_fn_real(), fichas_politica=_fichas_politica())
            return r.corridos

        def _tenencias():
            from ops.poller import _posiciones as _pos_t
            return _pos_t()

        res = correr_ciclo(poller_fn=_poller, latido_fn=_latido, drenar_fn=_drenar, pm_fn=None,
                           tenencias_fn=_tenencias)   # 30-12: cambios de zona solo de tenencias despiertan al PM
        PipelineEstado().marcar("ciclo_diario")

        # AUTO-EJECUCIÓN: SOLO tier A catastrófico (SALIDA_TOTAL por quiebra/restatement). r10: tier B/C despiertan
        # al PM (él + Auditor deciden); el determinismo se limita a lo inequívoco. Idempotente.
        salidas = res.poller.get("salidas") or []
        duras = [s for s in salidas if s.accion == "SALIDA_TOTAL"]
        if duras:
            try:
                _fills = _ejecutar_salidas(duras)
                print(f"⚙️  órdenes de salida enviadas (se llenan a la apertura de la próxima sesión): {_fills}")
            except Exception as e:  # noqa: BLE001 — una ejecución que falla no tumba el ciclo
                print(f"⚠️  no pude ejecutar salidas: {e}")

        print(f"EN_REVISION: {res.poller.get('en_revision')} · cambios de zona: {len(res.cambios_zona)} · "
              f"deeps: {len(res.deeps_hechos)}")
        # IA1 §11 (auditoría tanda 2): un filing NUEVO de un nombre VENDIDO (periódico / 6-K / 8-K de negocio) despierta
        # al PM para que lo contraste con la condición que dejó al vender. Nunca recompra: el PM decide SOLICITAR_DEEP.
        try:
            from backend.agentes.reconsideracion import motivos_reales as _motivos_vendidas
            from ops.poller import _posiciones as _pos_rc
            res.motivos_despertar += _motivos_vendidas(hoy=date.today(), tenencias=set(_pos_rc()))
        except Exception as e:  # noqa: BLE001 — la reconsideración es contexto; no tumba el ciclo
            print(f"  aviso: no pude revisar los nombres vendidos: {e}")
        # Deeps del GOTEO (operador 2026-12-21: el goteo ya no despierta al PM al final de cada tanda): el ciclo lo hace
        # UNA vez con todos los deeps nuevos (ficha VIGENTE en COMPRA, o deep de una tenencia; estado actual).
        try:
            from backend.agentes.goteo import deeps_via, motivos_deeps_recientes, ultimo_pm
            if deeps_via() == "goteo":
                from backend.agentes.ficha_store import StoreFichas
                from ops.poller import _posiciones as _pos_gt
                res.motivos_despertar += motivos_deeps_recientes(
                    fichas={tk.upper(): f for tk, f in StoreFichas().todos().items()},
                    tenencias={t.upper() for t in _pos_gt()}, desde=ultimo_pm())
        except Exception as e:  # noqa: BLE001 — un motivo de más/menos no tumba el ciclo
            print(f"  aviso: no pude revisar los deeps del goteo: {e}")
        # 28-12: la última corrida decidió con el cupo semanal agotado y la semana cambió → despierta una vez.
        try:
            from backend.agentes.ciclo import motivo_cupo_renovado
            from backend.agentes.ips import IPS
            from backend.agentes.ledger_decisiones import LedgerDecisiones
            _led = LedgerDecisiones()
            _ult = _led.ultima_cartera()
            if _ult is not None:
                _f = _ult.ts.date()
                _m = motivo_cupo_renovado(
                    fecha_ultimo_pm=_f, sesiones_previas=_led.sesiones_ops_en_semana(_f, excluir_ciclo=_ult.ciclo),
                    max_ops=int(IPS.cargar().cfg.get("max_ops_semana", 999)), hoy=date.today())
                if _m:
                    res.motivos_despertar.append(_m)
        except Exception as e:  # noqa: BLE001 — un motivo de más/menos no tumba el ciclo
            print(f"  aviso: no pude revisar el cupo semanal: {e}")
        motivos_nuevos = _dedup_motivos(res.motivos_despertar, date.today())   # P0-2b: no repetir el mismo motivo
        if motivos_nuevos:
            _DESPERTAR.write_text(json.dumps({"fecha": date.today().isoformat(),
                                              "motivos": motivos_nuevos}, ensure_ascii=False, indent=2))
            print("🔔 DESPERTAR AL PM:")
            for m in motivos_nuevos:
                print(f"  - {m}")
            if despertar_pm:          # r10 P0-3: el DESPERTAR corre SOLO el PM (su packet), no el comité completo.
                from backend.agentes.disparar_comite import disparar_comite    # los análisis nuevos van por la cola.
                r = disparar_comite(solo_pm=True)
                print(f"\n=== PM DESPERTADO (solo-PM, ok={r['ok']}) ===\n{r['resumen']}")
        elif res.motivos_despertar:
            print(f"motivos ya notificados en los últimos 7 días ({len(res.motivos_despertar)}): no se re-despierta.")
        else:
            print("sin motivo para despertar al PM (válido: no hacer nada).")
    finally:
        _soltar_lock()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--presupuesto", type=float, default=6.0)
    ap.add_argument("--sin-drenaje", action="store_true")
    ap.add_argument("--sin-despertar", action="store_true", help="computa el despertar pero NO dispara el comité")
    a = ap.parse_args()
    correr(a.presupuesto, con_drenaje=not a.sin_drenaje, despertar_pm=not a.sin_despertar)
