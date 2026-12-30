"""Corre un ciclo semanal del PM-IA v2 end-to-end con DATOS REALES (el harness del SMOKE REAL).

Cablea research (Triage→Analista→Bear→Verificador, bajo presupuesto; marco macro = ips.nota_macro) → PM (sizea bajo IPS) →
orquestador de decisión (gate IPS + Auditor + ledger) → paper nuevo (fills contra el ledger fiel
`data/paper_v2.db`). Usa precios/market-cap/ADV de market_data y sector/cuello del ledger `nx_*`.

⚠️ GASTA DINERO REAL (llamadas a Opus/Sonnet + web search). Pensado para el smoke sobre pocos nombres.

Uso:
  .venv/bin/python -m ops.correr_semana_v2 OKLO MP RKLB            # 3 nombres
  .venv/bin/python -m ops.correr_semana_v2 --capital 100000 OKLO   # capital inicial del paper (1a vez)
"""
from __future__ import annotations

import argparse
import sys
from datetime import date

from backend.agentes import analista as m_analista
from backend.agentes import auditor as m_auditor
from backend.agentes import bear as m_bear
from backend.agentes import pm as m_pm
from backend.agentes import triage as m_triage
from backend.agentes.auditor import Auditor
from backend.agentes.analista import Analista
from backend.agentes.base import Agente
from backend.agentes.bear import Bear
from backend.agentes.data_pack import ensamblar
from backend.agentes.datos_reales import abrir_paper, contexto_de, precios_de, recolectar_snapshots
from backend.agentes.ips import IPS
from backend.agentes.ledger_decisiones import LedgerDecisiones
from backend.agentes.orquestador import REGISTRO_NOMBRES_PATH, CacheDossiers, Orquestador, _CACHE_PATH
from backend.agentes.orquestador_decision import OrquestadorDecision
from backend.agentes.pm import PM
from backend.agentes.presupuesto import gastado_mes_usd, ledger_bootstrap, ledger_mensual
from backend.agentes.runner_semanal import RunnerSemanal
from backend.agentes.triage import SenalesTriage, Triage

# Modelos por rol (doc 53): Opus 5.5 Analista/PM/Auditor/Macro · Sonnet 5.5 Bear · Haiku 5.5 Triage.
M_OPUS, M_SONNET, M_HAIKU = "claude-opus-5-5", "claude-sonnet-5-5", "claude-haiku-5-5"


def _candidatos(tickers: list[str]) -> list[tuple[str, SenalesTriage, str]]:
    """Fuerza research profundo en los nombres del smoke (tiene_evento_fuerte) con 0 hechos nuevos → el
    Triage no gasta LLM; el gasto es el comité por nombre (Analista+Bear+Verificador)."""
    señales = SenalesTriage(dias_desde_dossier=None, hechos_nuevos=0, dias_a_evento=None,
                            precio_vs_tesis_pct=None, tiene_evento_fuerte=True)
    return [(t.upper(), señales, "") for t in tickers]


def _fechas_dossier(cache) -> dict:
    """ticker → fecha del dossier cacheado (para el cursor de eventos del embudo)."""
    return {tk: e.fecha for tk, e in getattr(cache, "_d", {}).items()}


def _posiciones_paper(paper) -> set[str]:
    from backend.ledger import core
    return set(core.proyectar(paper, {})["posiciones"].keys())


def _ultimo_precio_ledger(paper, tk: str) -> float | None:
    """Último precio de fill del ticker en el ledger (ya en USD). Fallback si el feed no responde."""
    from backend.ledger.models import NxFill
    f = paper.query(NxFill).filter(NxFill.ticker == tk).order_by(NxFill.id.desc()).first()
    return float(f.precio) if f else None


def _asegurar_precios_tenencias(paper, precios: dict) -> None:
    """r6 #2: una TENENCIA sin precio vale 0 → subestima el equity y descoloca los tamaños. Asegura que toda
    tenencia tenga precio (en USD): feed primero; si no responde, último precio del ledger (marcado viejo).
    Nunca la deja sin precio (así no se cae de pesos_actual ni se vende a 0)."""
    from backend.ledger import core
    pos = core.proyectar(paper, {})["posiciones"]
    faltan = [tk for tk, p in pos.items() if p.shares > 0 and tk not in precios]
    if not faltan:
        return
    extra = precios_de(recolectar_snapshots(faltan))          # feed → USD
    for tk in faltan:
        if tk in extra:
            precios[tk] = extra[tk]
        else:
            ult = _ultimo_precio_ledger(paper, tk)
            if ult is not None:
                precios[tk] = ult
                print(f"⚠️  {tk}: tenencia sin precio de feed → último del ledger ${ult:.2f} (viejo)")


def _prioridad_cuello_fn(session):
    """prioridad del cuello (0-2) desde nx_*: confirmado=2 · vigilancia=1 · promesa/otro=0. Determinista."""
    from sqlalchemy import select
    from backend.ledger.models import NxEmpresaNodo, NxNodo
    _MAP = {"confirmado": 2, "vigilancia": 1}
    def _fn(ticker: str) -> int:
        fila = session.execute(
            select(NxNodo.estado_confirmacion).join(NxEmpresaNodo, NxEmpresaNodo.nodo_id == NxNodo.id)
            .where(NxEmpresaNodo.ticker == ticker.upper())
            .order_by(NxEmpresaNodo.es_primario.desc(), NxNodo.id)).first()
        return _MAP.get((fila[0] if fila else "").lower(), 0)
    return _fn


def _filtros_embudo(candidatos, ips):
    """Construye los filtros del embudo (doc 76) que usan TANTO el dry-run COMO la corrida real → garantiza
    'dry-run = real'. Devuelve (invertible_fn, gigante_barato_fn, cupo_forzados, cupo_gigantes). Sin LLM:
    market cap/ADV de los snapshots + el z de precio de cada SenalesTriage."""
    from backend.agentes.embudo import gate_invertibilidad
    from backend.agentes.ips import ContextoTicker
    from backend.agentes.datos_reales import fx_memo
    from backend.services.market_data import montos_usd
    snaps = recolectar_snapshots([t for t, _s, _r in candidatos])
    fx = fx_memo()
    # market cap/ADV EN USD (bug 2026-12-23: se comparaba el valor en moneda local contra la banda en USD)
    usd = {tk: montos_usd(s, fx_fn=fx) for tk, s in snaps.items()}
    cap_max = float(ips.cfg.get("market_cap_max_usd", 60e9))
    z_por_tk = {tk.upper(): s.precio_vs_tesis_pct for tk, s, _r in candidatos}

    def _invertible(tk: str) -> bool:
        mc, adv = usd.get(tk.upper(), (None, None))
        return gate_invertibilidad(ContextoTicker(market_cap=mc, adv_usd=adv), ips.cfg)

    def _gigante_barato(tk: str) -> bool:
        mc = usd.get(tk.upper(), (None, None))[0]
        z = z_por_tk.get(tk.upper())
        return mc is not None and mc > cap_max and z is not None and z <= -1.5   # gigante que cayó fuerte

    return _invertible, _gigante_barato, int(ips.cfg.get("cupo_forzados", 8)), int(ips.cfg.get("cupo_gigantes", 2))


def _seleccion_oportunidad(*, met: dict, cuellos: dict, posiciones: set, ips, contratos: dict | None = None,
                           insiders: dict | None = None, activismo: dict | None = None, persistir_cursor: bool = True):
    """r9 P1 (doc 80 §D): rankea las ficha-less por score de oportunidad + asigna carriles (banca/oportunidad),
    leyendo el store de fichas + el estado del cuello (nx). Determinista, $0 (salvo `contratos`, ya precomputado).
    La USAN el dry-run Y el run real ('dry-run = real'). `contratos` (r9a #3): ticker→ContratoFresco → suma el
    bonus al score y mete el nombre en el carril contrato_nuevo. Devuelve (sel, scores, n_fichas)."""
    from backend.agentes.ficha_store import StoreFichas
    from backend.agentes.oportunidad import asignar_carriles, candidato_desde_metricas, rankear_oportunidades
    fichas = StoreFichas().todos()
    fichas_zona = {tk: f.latido.zona for tk, f in fichas.items() if f.latido}
    fichas_estado = {tk: f.estado for tk, f in fichas.items()}
    con_ficha = {tk.upper() for tk in fichas}
    hurdle = float(ips.cfg.get("ficha_hurdles", {}).get("satelite", 0.20))
    estados = {}
    try:
        from sqlalchemy import select
        from backend.database import session_scope
        from backend.ledger.models import NxEmpresaNodo, NxNodo
        with session_scope() as s:
            for tk in met:
                fila = s.execute(select(NxNodo.estado_confirmacion)
                                 .join(NxEmpresaNodo, NxEmpresaNodo.nodo_id == NxNodo.id)
                                 .where(NxEmpresaNodo.ticker == tk.upper())
                                 .order_by(NxEmpresaNodo.es_primario.desc(), NxNodo.id)).first()
                if fila:
                    estados[tk.upper()] = fila[0]
    except Exception:  # noqa: BLE001 — sin mapa igual rankea (estado default)
        pass
    contratos = contratos or {}
    # #5 (auditoría): el múltiplo de salida EV/ventas por cuello = mediana del cuello (no 4x fijo para todo sector).
    from backend.agentes.oportunidad import medianas_mult_ref
    medianas = medianas_mult_ref(met, cuellos)
    cand = []
    for tk, m in met.items():
        if tk.upper() in con_ficha or tk.upper() in posiciones:
            continue
        c = candidato_desde_metricas(tk, cluster=cuellos.get(tk), metricas=m, cuello_estado=estados.get(tk.upper()),
                                     runway_meses=m.get("cash_runway_months"), mult_ref=medianas.get(cuellos.get(tk), 4.0),
                                     dilucion_overhang=bool(m.get("dilucion_overhang")), hurdle=hurdle)
        # bonus aditivos al score (NUNCA multiplican el size): contrato fresco (r9a #3a) + smart money (doc 90:
        # compra de insiders + activismo SC 13D). Capeado → ninguna señal externa domina el score económico.
        cf = contratos.get(tk.upper())
        ins = (insiders or {}).get(tk.upper())
        act = (activismo or {}).get(tk.upper())
        bonus = (cf.bonus if cf else 0.0) + (ins.bonus if ins else 0.0) + (act.bonus if act else 0.0)
        c.bonus = min(0.20, bonus)
        cand.append(c)
    scores = rankear_oportunidades(cand)
    sel = asignar_carriles(posiciones=posiciones, fichas_zona=fichas_zona, fichas_estado=fichas_estado,
                           scores=scores, cupo_oportunidad=int(ips.cfg.get("cupo_oportunidad", 4)),
                           cupo_exploracion=int(ips.cfg.get("cupo_exploracion", 1)),   # carril de la cola power-law
                           persistir_cursor=persistir_cursor,   # #15: el dry-run NO muta el cursor de exploración
                           contratos_nuevos=set(contratos))     # r9a #3c: carril contrato_nuevo
    return sel, scores, len(fichas)


def _dry_run_oportunidad(*, met: dict, cuellos: dict, posiciones: set, ips) -> None:
    sel, scores, n_fichas = _seleccion_oportunidad(met=met, cuellos=cuellos, posiciones=posiciones, ips=ips)
    print("\n=== PRIORIZACIÓN POR OPORTUNIDAD (r9 P1, doc 80 §D) ===")
    print(f"fichas vivas: {n_fichas} · BANCA en zona de compra: {sel.banca}")
    print(f"CARRIL OPORTUNIDAD (cupo {int(ips.cfg.get('cupo_oportunidad', 4))}): {sel.oportunidad}")
    print("top score (ficha-less, V=brecha de expectativas · M=momentum · C=cuello · A=supervivencia):")
    for f in [x for x in scores if x.score is not None][:10]:
        print(f"  {f.ticker:8} score={f.score:.3f}  V={f.v if f.v is not None else '—'} "
              f"M={f.m if f.m is not None else '—'} C={f.c:.2f} A={f.a}  [{f.cluster}]")


def _dry_run_universo(candidatos, *, ips, cupo: int, valor=None, posiciones: set | None = None) -> None:
    """Imprime qué se analizaría usando la MISMA función de selección + MISMOS filtros que la corrida real
    (seleccionar_para_deep), SIN llamar a Analista/Bear/PM (r4 #1c). `valor` = (ratios, metricas, cuellos) de
    la señal de valor (r7 §3/§8) → imprime el top-15 más barato por cuello."""
    from backend.agentes.embudo import seleccionar_para_deep
    invertible_fn, gigante_barato_fn, cupo_forzados, cupo_gigantes = _filtros_embudo(candidatos, ips)
    cupo_op = int(ips.cfg.get("cupo_oportunidad", 4))
    sel = seleccionar_para_deep(candidatos, cupo=cupo,
                                dias_earnings=int(ips.cfg.get("dias_earnings_proximo", 10)),
                                invertible_fn=invertible_fn, cupo_forzados=cupo_forzados,
                                gigante_barato_fn=gigante_barato_fn, cupo_gigantes=cupo_gigantes,
                                eventos_solo_posiciones=True, cupo_oportunidad=cupo_op)   # r9 §D
    n_deep = len(sel["deep"])
    _pos = [t for t, _m in sel['forzados']]
    _op = [t for t, _m in sel.get('oportunidad', [])]
    print("\n=== DRY-RUN --universo (doc 80 §D: eventos solo tenencias + oportunidad; sin gasto LLM) ===")
    print(f"candidatos: {len(candidatos)}")
    print(f"TENENCIAS → deep/refresh ({len(_pos)}): {_pos}")
    print(f"OPORTUNIDAD → deep completo (cupo {cupo_op}, {len(_op)}): {_op}")
    print(f"GIGANTES caídos → ALERTA ({len(sel['gigantes_watch'])}): {[t for t, _ in sel['gigantes_watch']]}")
    print(f"NO INVERTIBLES (fuera del IPS por market cap) ({len(sel['no_invertible'])})")
    print(f"en espera (no-tenencia sin oportunidad — el evento solo movió su score): {len(sel['espera'])}")
    costo = len(_pos) * 0.25 + (len(_op) + len(sel['gigantes_watch'])) * 0.68   # tenencias=refresh, oportunidad=completo
    print(f"→ deeps: {len(_op)} completos + {len(_pos)} refresh de tenencias  ·  costo estimado: ~${costo:.2f}")
    if valor:
        from backend.agentes.embudo import top_por_valor
        ratios, met, cuellos = valor
        top = top_por_valor(ratios, cuellos, met, n=15)
        print("\n=== SEÑAL DE VALOR — top 15 más baratos por cuello (r7 §3; EV/(contratado+revenue)) ===")
        for f in top:
            ev = f["ev"]; rev = f["revenue"]; vc = f["valor_contratado"]
            print(f"  {f['ticker']:8} pct={f['percentil_valor']:.2f}  ratio={f['ratio_valor']}  "
                  f"EV={ev/1e6:,.0f}M  rev={rev/1e6 if rev else 0:,.0f}M  "
                  f"contratado={vc/1e6 if vc else 0:,.0f}M  [{f['cuello']}]")
        _dry_run_oportunidad(met=met, cuellos=cuellos, posiciones=posiciones or set(), ips=ips)


def _contexto_mapa_fn(ticker: str) -> str:
    """Contexto del cuello desde nx_* para el Analista (abre su propia sesión; fail-silent)."""
    try:
        from backend.agentes.universo import contexto_mapa
        from backend.database import session_scope
        with session_scope() as s:
            return contexto_mapa(s, ticker)
    except Exception:  # noqa: BLE001
        return ""


def _registrar_sombras(paper, precios, res) -> None:
    """Fase 5: registra el snapshot de carteras sombra del ciclo (pm / ew_pass / ETFs). No gasta API; si
    falla no debe tumbar la corrida."""
    try:
        from backend.agentes.carteras_sombra import ETFS_DEFAULT, LedgerSombras
        from backend.ledger import core
        est = core.proyectar(paper, precios)
        eq = est["equity"]
        pm_pesos = ({t: (p.shares * precios.get(t, 0.0)) / eq for t, p in est["posiciones"].items()}
                    if eq > 0 else {})
        pass_nombres = [d.ticker for d in res.research.decisiones
                        if d.verif and d.verif.veredicto == "pass"]
        etf_precios = precios_de(recolectar_snapshots(list(ETFS_DEFAULT.values())))
        LedgerSombras().registrar_ciclo(date.today().isoformat(), pm_pesos=pm_pesos,
                                        pass_nombres=pass_nombres, precios={**precios, **etf_precios},
                                        fuera_de_zona=set(res.resultado_decision.entradas_fuera_de_zona))
        print("carteras sombra: snapshot del ciclo registrado")
    except Exception as e:  # noqa: BLE001
        print(f"aviso: no se registraron carteras sombra: {e}")


def _encolar_goteo_fn(cfg: dict):
    """`deeps_via: goteo` (config/ips.yaml, operador 2026-12-21) → función que ENCOLA el nombre en la Research Queue
    (lo analiza el goteo en plan flat). `api` → None (el comité hace el deep pago, comportamiento anterior)."""
    from backend.agentes.goteo import deeps_via
    if deeps_via(cfg) != "goteo":
        return None
    from backend.agentes.research_queue import ResearchQueue
    q = ResearchQueue()
    return lambda tk, motivo: q.encolar(tk, origen="COMITE", prioridad="P2", motivo=motivo)



def _llenar_ordenes_pendientes(capital: float | None = None) -> dict:
    """Llena las órdenes pendientes del paper a la apertura de su sesión (30-12, IA2 H1). Best-effort: lo que no tiene
    sesión todavía queda pendiente; un fallo no frena la corrida."""
    from backend.agentes.paper_pm import apertura_real, llenar_pendientes
    paper = abrir_paper(capital_inicial=capital, fecha=date.today())
    try:
        r = llenar_pendientes(paper, apertura_fn=apertura_real, hoy=date.today())
        paper.commit()
        if r["fills"] or r["canceladas"] or r["pendientes"]:
            print(f"órdenes del paper — llenadas: {r['fills']} · canceladas: {r['canceladas']} · "
                  f"pendientes: {r['pendientes']}")
        return r
    except Exception as e:  # noqa: BLE001
        paper.rollback()
        print(f"⚠️  no pude llenar las órdenes pendientes: {e}")
        return {}
    finally:
        paper.close()

def main() -> int:
    ap = argparse.ArgumentParser(description="Smoke real del ciclo semanal v2")
    ap.add_argument("tickers", nargs="*", default=["OKLO"], help="nombres a correr (default OKLO)")
    ap.add_argument("--capital", type=float, default=100_000.0, help="capital inicial del paper (1a vez)")
    ap.add_argument("--cupo", type=int, default=0, help="cupo de cobertura: nombres nuevos a promover")
    ap.add_argument("--bootstrap", action="store_true", help="primera pasada: promueve todos los nuevos")
    ap.add_argument("--universo", action="store_true",
                    help="armar candidatos desde TODO nx_empresa con señales reales (el embudo decide qué va "
                         "a deep), en vez de forzar los tickers pasados")
    ap.add_argument("--dry-run", action="store_true",
                    help="con --universo: imprime qué se analizaría (forzados/promovidos/saltados + costo) "
                         "SIN gastar en Analista/Bear/PM")
    ap.add_argument("--sin-opus-solo", action="store_true",
                    help="no correr el baseline 'Opus+web solo' de Fase 5 (ahorra ~$0.5-1)")
    ap.add_argument("--sin-valor", action="store_true",
                    help="con --universo: saltear la señal de valor (r7 §3) para una corrida rápida sin "
                         "assemblar la lente de valuación de todo el universo")
    ap.add_argument("--contratos", action="store_true",
                    help="con --universo: detectar 8-K Item 1.01 recientes → parser (Haiku) → bonus al score + "
                         "carril contrato_nuevo (r9a #3). Gasta un poco de LLM (solo en los 1.01 reales).")
    ap.add_argument("--insiders", action="store_true",
                    help="con --universo: detectar compra de INSIDERS (Form 4 a mercado) → bonus al score (doc 90, "
                         "smart money). Determinista, $0 de LLM (solo red a EDGAR). La venta de insiders es ruido (no penaliza).")
    ap.add_argument("--solo-pm", action="store_true",
                    help="DESPERTAR (r10 P0-3 / doc 85): el PM decide sobre su packet (fichas VIGENTES del cache + "
                         "cartera) SIN correr el comité. Barato — los análisis nuevos van por la cola (drenaje).")
    args = ap.parse_args()
    tickers = [t.upper() for t in (args.tickers or ["OKLO"])]

    ips = IPS.cargar()
    presupuesto_mes = float(ips.cfg.get("presupuesto_usd_mes", 40.0))
    # Bootstrap: tope propio del ips.yaml (separado del mensual); si no, ritmo mensual persistente.
    ledger_pres = (ledger_bootstrap(float(ips.cfg.get("presupuesto_bootstrap_usd", 25.0)))
                   if args.bootstrap else ledger_mensual(presupuesto_mes, date.today()))

    # --- agentes reales (cliente Anthropic real vía services.llm; cada llamada se loguea a llm_calls) ---
    triage = Triage(Agente("triage", m_triage.PROMPT_VERSION, M_HAIKU))
    analista = Analista(Agente("analista", m_analista.PROMPT_VERSION, M_OPUS))
    bear = Bear(Agente("bear", m_bear.PROMPT_VERSION, M_SONNET))
    pm = PM(Agente("pm", m_pm.PROMPT_VERSION, M_OPUS), ips)
    nota_macro = str(ips.cfg.get("nota_macro", "") or "")   # marco macro del operador (reemplaza al agente Macro)
    # Auditor en modelo DISTINTO del Analista (Opus) → errores descorrelacionados (D5, IA2: así funcionó la
    # triangulación de 3 IAs). Sonnet alcanza para la búsqueda adversarial dirigida por checklist.
    auditor = Auditor(Agente("auditor", m_auditor.PROMPT_VERSION, M_SONNET))

    research = Orquestador(
        triage=triage, analista=analista, bear=bear, nota_macro=nota_macro,
        ledger=ledger_pres,                              # tope mensual persistente / bootstrap (P0.4)
        cache=CacheDossiers(_CACHE_PATH),                # reutilización PERSISTENTE a disco (P0.2b)
        data_pack_fn=lambda tk: ensamblar(tk),
        contexto_fn=_contexto_mapa_fn,                   # contexto del cuello desde nx_* (r3 #5)
        registro_nombres=REGISTRO_NOMBRES_PATH,          # resultado de CADA nombre a disco (incl. fallas)
        encolar_fn=_encolar_goteo_fn(ips.cfg),           # deeps_via: goteo → el comité ENCOLA, no analiza con la API
    )
    decision = OrquestadorDecision(ips, LedgerDecisiones(), auditor=auditor)
    # F3 (doc 83 §4): verificación ciega de los aumentos (canal de evidencia independiente). Opt-in explícito.
    from backend.agentes.verificador_ciego import verificar_decision
    _verif_ciego = lambda aumentos, fichas, cutoff: verificar_decision(aumentos, fichas, cutoff=cutoff)  # noqa: E731
    # F1/doc 85: candado ON (no se abre sin ficha comprable). Se corre el POLLER primero (marca el dead-man's-switch
    # + invalida vigencia de posiciones/banca) y se lee pipeline_fresco del estado → el candado es REAL.
    from backend.agentes.pipeline_estado import PipelineEstado
    try:
        from ops.poller import correr as _poll
        _poll(dias=14)
    except Exception as e:  # noqa: BLE001 — si el poller falla, pipeline_fresco queda False → fail-closed (correcto)
        print(f"⚠️  poller falló: {e}")
    _fresco = PipelineEstado().fresco("poller")
    print(f"pipeline_fresco (dead-man's-switch): {_fresco}")
    from ops.backfill_fichas import _datos_de_pack
    from backend.agentes.novedades_post_deep import novedades_reales as _novedades
    from backend.agentes.costo_caja import costo_caja_real as _costo_caja
    from backend.agentes.reconsideracion import packet_real as _reconsideracion
    from backend.agentes.politica_redeep import pedidos_pm_real as _pedidos_pm
    runner = RunnerSemanal(research=research, pm=pm, decision=decision, verif_ciego_fn=_verif_ciego,
                           candado_on=True, pipeline_fresco=_fresco, nota_macro=nota_macro,
                           datos_fn=_datos_de_pack,   # P0-B: el runner persiste las fichas ANTES del PM/gate
                           novedades_fn=_novedades,   # IA1 P1.1: filings/titulares posteriores al deep → PM + Auditor
                           costo_caja_fn=_costo_caja,  # IA2 #8: rendimiento de la caja + costo de oportunidad
                           reconsideracion_fn=lambda ev, fi, te, pr: _reconsideracion(ev, fi, te, precios=pr),
                           pedidos_deep_fn=_pedidos_pm,   # operador 23-12: qué pasó con cada SOLICITAR_DEEP del PM
                           fills_diferidos=True)          # 30-12 (IA2 H1): órdenes → apertura de la próxima sesión

    # 30-12 (IA2 H1): antes de mirar la cartera, se llenan las órdenes de la corrida anterior cuya sesión ya abrió.
    _llenar_ordenes_pendientes(args.capital)

    # --- datos reales ---
    snaps = recolectar_snapshots(tickers)
    precios = precios_de(snaps)
    sin_precio = [t for t in tickers if t not in precios]
    if sin_precio:
        print(f"⚠️  sin precio (se saltean en el paper): {sin_precio}")
    # --universo (r3 #7 / r4 #1b): candidatos desde TODO nx con señales reales + fechas del cache +
    # posiciones del paper + prioridad del cuello del mapa. El Triage/embudo filtra qué va a deep.
    from backend.database import session_scope
    scores_op: list = []     # oportunidades ficha-less que NO van a deep automático → el PM las ve y puede pedir deep
    if args.solo_pm:
        # P1 (triangulación): el despertar diario NO recomputa el universo → carga el ÚLTIMO radar semanal persistido
        # (con su antigüedad) para que el PM igual vea la shortlist y pueda SOLICITAR_DEEP (antes la veía vacía).
        from backend.agentes.radar_store import cargar_radar
        scores_op, _radar_as_of = cargar_radar()
        if scores_op:
            print(f"solo-pm: radar del universo cargado ({len(scores_op)} nombres, del {_radar_as_of})")
        # DESPERTAR (r10 P0-3): sin comité. Los tickers que necesitan precio/contexto = posiciones del paper ∪
        # nombres con ficha VIGENTE (lo que el PM puede sizar). El research lo saltea el runner (solo_pm=True).
        from backend.agentes.ficha_store import StoreFichas
        _paper_tmp = abrir_paper(capital_inicial=args.capital, fecha=date.today())
        try:
            _pos = _posiciones_paper(_paper_tmp)
        finally:
            _paper_tmp.close()
        _vig = {f.ticker.upper() for f in StoreFichas().todos().values() if f.estado == "VIGENTE"}
        tickers = sorted(_pos | _vig) or tickers
        print(f"DESPERTAR (solo-PM, sin comité): posiciones={sorted(_pos)} + fichas VIGENTES={sorted(_vig)}")
        snaps = recolectar_snapshots(tickers)
        precios = precios_de(snaps)
        candidatos = _candidatos(tickers)
    elif args.universo:
        from backend.agentes import data_pack as dp
        from backend.agentes.universo import (candidatos_del_universo, cuello_primario,
                                              tickers_universo, valor_del_universo)
        cache = CacheDossiers(_CACHE_PATH)
        _paper_tmp = abrir_paper(capital_inicial=args.capital, fecha=date.today())
        try:
            posiciones = _posiciones_paper(_paper_tmp)
        finally:
            _paper_tmp.close()
        with session_scope() as s_nx:
            # Señal de valor (r7 §3): assembla la lente de valuación por nombre (hits de red) → percentil por
            # cuello, que entra a la prioridad del embudo. Se puede saltear con --sin-valor (corrida rápida).
            valor_pct, valor_met, valor_ratios, valor_cuellos = {}, {}, {}, {}
            if not args.sin_valor:
                tks = tickers_universo(s_nx)
                print(f"calculando señal de valor sobre {len(tks)} nombres (lente de valuación; hits de red)…")
                valor_pct, valor_met, valor_ratios, valor_cuellos = valor_del_universo(
                    tks, pack_fn=lambda tk: dp.ensamblar(tk, as_of=date.today()),
                    cuello_fn=lambda tk: cuello_primario(s_nx, tk))
            candidatos = candidatos_del_universo(
                s_nx, hoy=date.today(), fechas_dossier=_fechas_dossier(cache),
                posiciones=posiciones, prioridad_fn=_prioridad_cuello_fn(s_nx),
                valor_percentiles=valor_pct)
        tickers = [c[0] for c in candidatos]
        print(f"universo: {len(candidatos)} candidatos triageados (posiciones={sorted(posiciones)})")
        # r9 P1 (doc 80 §D): el carril de OPORTUNIDAD manda deep, no solo los eventos. Fuerza los top-N por score
        # ficha-less + la banca en zona de compra a deep (antes del check de dry-run → dry-run = real). El cupo +
        # el ledger de presupuesto (fail-closed) acotan el gasto. Se saltea con --sin-valor (no hay métricas).
        if valor_met:
            contratos = {}
            if args.contratos:                              # r9a #3: feed 8-K 1.01 → parser → bonus + carril
                from backend.agentes.contratos import detectar_contratos_universo
                tks_sin_ficha = [tk for tk in valor_met if tk.upper() not in posiciones]
                print(f"detectando contratos (8-K 1.01) en {len(tks_sin_ficha)} nombres…")
                contratos = detectar_contratos_universo(tks_sin_ficha)
                for tk, cf in sorted(contratos.items()):
                    print(f"  CONTRATO {cf.label.upper()} {tk}: {cf.contraparte or '—'} "
                          f"${cf.monto_usd:,.0f} (hace {cf.dias_desde:.0f}d) bonus +{cf.bonus}")
            insiders, activismo = {}, {}
            if args.insiders:                               # doc 90: SMART MONEY — compra de insiders (Form 4) + activismo (SC 13D)
                from backend.agentes.insiders import detectar_insiders_universo
                from backend.agentes.activismo import detectar_activismo_universo
                tks_sin_ficha = [tk for tk in valor_met if tk.upper() not in posiciones]
                print(f"detectando smart money (insiders Form 4 + activismo SC 13D) en {len(tks_sin_ficha)} nombres…")
                insiders = detectar_insiders_universo(tks_sin_ficha)
                for tk, s in sorted(insiders.items()):
                    print(f"  INSIDERS {s.clase} {tk}: {s.nota} (bonus +{s.bonus})")
                activismo = detectar_activismo_universo(tks_sin_ficha)
                for tk, s in sorted(activismo.items()):
                    print(f"  ACTIVISMO {s.clase} {tk}: {s.nota} (bonus +{s.bonus})")
            sel_op, _sc, _nf = _seleccion_oportunidad(met=valor_met, cuellos=valor_cuellos,
                                                      posiciones=posiciones, ips=ips, contratos=contratos,
                                                      insiders=insiders, activismo=activismo,
                                                      persistir_cursor=not args.dry_run)   # #15: dry-run no muta estado
            # P0-A (triangulación núcleo): UNA sola selección efectiva. `asignar_carriles` (arriba) YA eligió y capeó
            # con carriles explícitos → NO se vuelve a capear en el embudo (si no, el 2º corte tiraba nombres que ya
            # salieron de la shortlist → desaparecían de las dos vías). A DEEP van solo oportunidad + contrato (la BANCA
            # ya tiene ficha vigente → es comprable y visible vía banca_en_zona SIN re-deepear).
            forzar_deep = {t.upper() for t in (sel_op.oportunidad + sel_op.contrato_nuevo + sel_op.exploracion)}
            if sel_op.exploracion:
                print(f"EXPLORACIÓN → deep (cola power-law sin score): {sel_op.exploracion}")
            # De la shortlist ficha-less se sacan los que el PM ya ve por otra vía (deep en curso o banca en zona).
            fuera_shortlist = forzar_deep | {t.upper() for t in sel_op.banca}
            scores_op = [fs for fs in _sc if fs.ticker.upper() not in fuera_shortlist]
            if not args.dry_run:                          # #15: el dry-run tampoco persiste el radar operativo
                from backend.agentes.radar_store import guardar_radar
                guardar_radar(scores_op, hoy=date.today())   # P1: el PM DIARIO (despertar) carga este radar con su antigüedad
            por_tk = {c[0].upper(): c[1] for c in candidatos}
            for tk in forzar_deep:
                s = por_tk.get(tk)
                if s is not None:
                    s.forzado_oportunidad = True           # r9 §D: carril de OPORTUNIDAD (no evento)
            if sel_op.contrato_nuevo:
                print(f"CONTRATO NUEVO → deep garantizado: {sel_op.contrato_nuevo}")
            print(f"OPORTUNIDAD → deep ({len(forzar_deep & set(por_tk))}): {sorted(forzar_deep & set(por_tk))}")
        if args.dry_run:
            _dry_run_universo(candidatos, ips=ips, cupo=args.cupo or 6, posiciones=posiciones,
                              valor=(valor_ratios, valor_met, valor_cuellos) if valor_ratios else None)
            return 0
        snaps = recolectar_snapshots(tickers)
        precios = precios_de(snaps)
    else:
        candidatos = _candidatos(tickers)
    with session_scope() as s_nx:
        contexto = contexto_de(tickers, snaps, session=s_nx)

    # Filtros del embudo (doc 76): los MISMOS que el dry-run → la corrida real no analiza gigantes ni se
    # pasa del tope del carril forzado (si no, el real divergiría del dry-run y gastaría de más).
    inv_fn, gig_fn, cupo_forz, cupo_gig = _filtros_embudo(candidatos, ips)

    # Estacionamiento (r7a #1): sumar precios de los ETFs de parking al feed + meta de conversión (moneda/FX)
    # para el rastro del fill (r7a #4). Sin esto el paper no podría ejecutar los ETFs del residual.
    from backend.agentes.datos_reales import precios_meta_de
    from backend.agentes.estacionamiento import tickers_parking
    _snaps_etf = recolectar_snapshots(sorted(tickers_parking(ips.cfg)))
    precios.update(precios_de(_snaps_etf))
    precios_meta = precios_meta_de({**snaps, **_snaps_etf})

    paper = abrir_paper(capital_inicial=args.capital, fecha=date.today())
    try:
        _asegurar_precios_tenencias(paper, precios)   # r6 #2: tenencias siempre con precio (equity/sizing OK)
        res = runner.correr(candidatos, session=paper, precios=precios, contexto=contexto,
                            hoy=date.today(), cupo_cobertura=args.cupo, bootstrap=args.bootstrap,
                            invertible_fn=inv_fn, cupo_forzados=cupo_forz,
                            gigante_barato_fn=gig_fn, cupo_gigantes=cupo_gig, precios_meta=precios_meta,
                            eventos_solo_posiciones=args.universo,
                            # P0-A: la selección de oportunidad ya se hizo (y capeó) arriba en _seleccion_oportunidad;
                            # el embudo NO vuelve a capear (cupo_oportunidad=None) → no hay 2º corte que haga desaparecer.
                            cupo_oportunidad=None,
                            solo_pm=args.solo_pm, scores_oportunidad=scores_op)
        # P0-B (2026-11-30): las fichas del comité se escriben AHORA DENTRO de runner.correr() (antes del PM/gate),
        # no acá después. Así el candado ve la ficha recién creada y se puede COMPRAR lo recién analizado.
        paper.commit()
        _registrar_sombras(paper, precios, res)      # Fase 5: snapshot pm/ew_pass/ETFs del ciclo
    finally:
        paper.close()

    # DEEPS POR GOTEO: lo que el comité encoló (y lo que ya estaba en la cola) lo analiza el goteo → agendarlo ya.
    if not args.solo_pm:
        try:
            from backend.agentes.goteo import agendar_goteo, deeps_via
            if deeps_via(ips.cfg) == "goteo":
                gid = agendar_goteo()
                print(f"goteo: {'agendado ' + gid if gid else 'sin agendar (cola vacía o ya hay una corrida activa hoy)'}")
        except Exception as e:  # noqa: BLE001 — agendar es best-effort: la cola queda y el ciclo diario reintenta
            print(f"aviso: no pude agendar el goteo: {e}")

    # Fase 5: baseline "Opus+web solo" (la vara que dice si el COMITÉ agrega). Gasta ~$0.5-1.
    # En solo-PM (DESPERTAR) NO corre: no hubo comité contra el cual medir, y un wake debe ser barato (r10 P0-3).
    if not args.sin_opus_solo and not args.solo_pm:
        try:
            from backend.agentes.carteras_sombra import LedgerSombras, SnapshotSombra
            from backend.agentes.opus_solo import OpusSolo
            # PARIDAD de gasto (r3 #3): darle al baseline búsquedas proporcionales a lo que corrió el comité
            # (~9 búsquedas por nombre ANALIZADO: 6 Analista + 3 Bear).
            n_analizados = sum(1 for d in res.research.decisiones if d.accion == "analizado")
            max_web = max(6, n_analizados * 9)
            r_os = OpusSolo(Agente("opus_solo", "opus_solo_v1", M_OPUS)).elegir(
                tickers, peso_max=float(ips.cfg.get("peso_max_nombre", 0.20)), max_web=max_web)
            LedgerSombras().registrar(SnapshotSombra(
                fecha=date.today().isoformat(), cartera="opus_solo", pesos=r_os.pesos,
                precios={t: precios[t] for t in r_os.pesos if t in precios}))
            costo = r_os.meta.cost_usd if r_os.meta else 0.0
            print(f"opus_solo (baseline Fase 5, max_web={max_web}): {r_os.pesos}  "
                  f"(${costo:.4f} vs comité ${res.research.gastado_usd:.4f})")
        except Exception as e:  # noqa: BLE001
            print(f"aviso: baseline opus_solo falló: {e}")

    # --- resumen ---
    print("\n=== SMOKE v2 ===")
    print(f"dossiers considerados (PASS/REVIEW): {res.dossiers_considerados}")
    print(f"gasto research (esta corrida): ${res.research.gastado_usd:.4f}")
    _gm = gastado_mes_usd(date.today())
    print(f"gasto LLM del mes (todos los agentes, llm_calls): "
          f"${(_gm if _gm is not None else 0.0):.4f} / tope ${presupuesto_mes:.0f}"
          + ("  ⚠️ no se pudo leer (fail-closed)" if _gm is None else ""))
    print(f"decisión del PM: operar={res.decision.operar_ahora} · acciones={len(res.decision.acciones)} "
          f"· clip={res.resultado_decision.clip} · no_action={res.resultado_decision.no_action}")
    # --- Observabilidad (2026-11-18): hacer VISIBLE qué vio/propuso/pidió el PM y cómo lo cuestionó el Auditor,
    #     aunque termine en no-op (antes era una caja negra: 'operar=False' y nada más). $0.
    print(f"razón del timing: {getattr(res.decision, 'razon_timing', None) or '—'}")
    if res.decision.acciones:
        print("lo que PROPUSO el PM (aunque no opere):")
        for a in res.decision.acciones:
            print(f"  {a.ticker:6} {a.accion:9} peso {a.peso_objetivo:.1%} conv {a.conviccion_0_1:.2f} "
                  f"— {(a.tesis or '')[:80]}")
    # FICHA-LESS de verdad: el radar de oportunidad puntúa nombres sin mirar si ya tienen ficha, así que
    # hay que excluir los dossiers considerados (si no, listaba nombres YA analizados/comprados como si el
    # PM tuviera que pedirles un deep — engañoso para el operador).
    _con_ficha = set(res.dossiers_considerados or [])
    fichaless = [fs for fs in (scores_op or []) if fs.score is not None and fs.ticker not in _con_ficha][:8]
    if fichaless:
        print("oportunidades FICHA-LESS que vio el PM (abajo del corte de auto-deep; puede SOLICITAR_DEEP):")
        for fs in fichaless:
            print(f"  {fs.ticker:6} score {fs.score} [{fs.cluster}]")
    sd = getattr(res.decision, "solicitudes_deep", None) or []
    print(f"deeps que PIDIÓ el PM: {[s.ticker for s in sd] or '(ninguno)'}")
    aud = res.resultado_decision.auditoria
    if aud is not None and aud.objeciones:
        print(f"AUDITOR — {len(aud.objeciones)} objeciones (el PM reevaluó: {res.resultado_decision.reevaluado_por_auditor}):")
        for o in aud.objeciones:
            print(f"  [{o.severidad}] {o.tipo}: {(o.detalle or '')[:140]}")
    elif aud is not None:
        # corrió sin objeciones: camino normal (operó) o Risk3 (revisó la decisión de caja material).
        extra = "" if res.decision.operar_ahora else " (revisión de caja, Risk3)"
        print(f"AUDITOR: sin objeciones{extra}.")
    else:
        print("AUDITOR: no corrió (no operó y la caja no ameritó revisión de Risk3).")
    if res.resultado_decision.demoradas:
        print(f"demoradas por el auditor: {res.resultado_decision.demoradas}")
    print(f"fills del paper: {res.paper.fills}")
    if getattr(res.paper, "ordenes", None):
        print(f"órdenes enviadas (apertura de la próxima sesión): {res.paper.ordenes}")
    if res.paper.nota:
        print(f"nota paper: {res.paper.nota}")
    print(f"hit-rate inyectado al PM: {res.hit_rate_resumen}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
