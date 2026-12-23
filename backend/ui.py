"""Routes de UI — renderizado server-side con Jinja2.

Separado de main.py (que expone la API JSON) para mantener responsabilidades claras.
"""
from __future__ import annotations

from datetime import timedelta
from pathlib import Path

from fastapi import APIRouter, BackgroundTasks, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

from backend import auth
from backend.database import session_scope
from backend.models import (
    DispatchLog,
    EstadoAprobacion,
    EstadoFicha,
    Ficha,
    Macro,
    PortfolioSnapshot,
    Recomendacion,
    Sector,
    SectorMapa,
)
from backend.utils import utcnow

TEMPLATES_DIR = Path(__file__).resolve().parent.parent / "frontend" / "templates"
templates = Jinja2Templates(directory=str(TEMPLATES_DIR))

router = APIRouter()


VERSION = "0.5.0"


def _common_context(request: Request, active: str = "") -> dict:
    """Contexto compartido por todas las páginas (sidebar info, macro, etc)."""
    from backend import panic
    # v2 (revisión de pantallas 2026-12-22): la barra lateral mostraba la Macro v1 (tabla congelada, que v2 no usa)
    # y el contador de eventos contaba la tabla `Evento` v1 (siempre 0). Ahora: estado del pipeline (el
    # dead-man's-switch que gobierna el candado) + eventos del ledger v2 pendientes de evaluar.
    eventos_pend = 0
    try:
        from backend.agentes.evento_ledger import EventoLedger
        eventos_pend = len(EventoLedger().pendientes())
    except Exception:  # noqa: BLE001 — la barra lateral nunca tumba una página
        pass
    pipeline = []
    try:
        from backend.agentes.pipeline_estado import DEAD_MAN_HORAS, PipelineEstado
        pe = PipelineEstado()
        ahora = utcnow().replace(tzinfo=None)
        for etapa, label in (("poller", "Poller"), ("ciclo_diario", "Ciclo diario")):
            u = pe.ultimo(etapa)
            horas = ((ahora - u.replace(tzinfo=None)).total_seconds() / 3600) if u else None
            pipeline.append({"label": label, "cuando": u.strftime("%d-%m %H:%M") if u else "nunca",
                             "horas": horas, "fresco": horas is not None and horas <= DEAD_MAN_HORAS})
    except Exception:  # noqa: BLE001
        pass

    panic_estado = panic.estado()

    return {
        "request": request,
        "version": VERSION,
        "active": active,
        "pipeline": pipeline,
        "eventos_pendientes": eventos_pend,
        "estado_sistema": "pausado" if panic_estado["sistema_pausado"] else "ok",
        "panic": panic_estado,
    }


# ---------- Dashboard ----------

@router.get("/", response_class=HTMLResponse)
def home_nucleo(request: Request):
    """Inicio — overview del sistema ACTUAL: cartera (en USD) + último ciclo del PM + fichas/candado + cola de deeps +
    presupuesto. Cada bloque es best-effort (nunca tumba el home). Revisión 2026-12-22: el bloque Discovery leía la
    cola del agente del 4-nov (congelada) → ahora la Research Queue; la cartera valúa en USD (antes CSU.TO en CAD)."""
    from backend import ui_v2
    ctx = _common_context(request, active="home")
    equity = caja = realized = 0.0
    n_pos, n_fills = 0, 0
    pos_top: list[dict] = []
    try:
        from backend.agentes.datos_reales import abrir_paper
        from backend.ledger.models import NxFill
        s = abrir_paper()
        try:
            v = ui_v2.valuar_paper(s)
            equity, caja, realized = v["equity"], v["caja"], v["realized_pnl"]
            n_pos, pos_top = len(v["posiciones"]), v["posiciones"][:5]
            n_fills = s.query(NxFill).count()
        finally:
            s.close()
    except Exception:  # noqa: BLE001
        pass

    ciclo = None
    try:
        from backend.agentes.ledger_decisiones import LedgerDecisiones
        ciclo = ui_v2.ultimo_ciclo(LedgerDecisiones())
    except Exception:  # noqa: BLE001
        pass

    fichas = {"n": 0, "vigentes": 0, "en_revision": [], "comprables": []}
    try:
        from backend.agentes.ficha_store import StoreFichas
        fs = StoreFichas().todos()
        fichas = {
            "n": len(fs), "vigentes": sum(1 for f in fs.values() if f.estado == "VIGENTE"),
            "en_revision": sorted(tk for tk, f in fs.items() if f.estado == "EN_REVISION"),
            "comprables": sorted(tk for tk, f in fs.items()
                                 if f.estado == "VIGENTE" and getattr(getattr(f, "latido", None), "zona", None) == "COMPRA"
                                 and not getattr(f, "datos_conflicted", False)),
        }
    except Exception:  # noqa: BLE001
        pass

    cola = {"n_pendientes": 0, "n_hechos_7d": 0, "por_prioridad": {}}
    try:
        from backend.agentes.research_queue import ResearchQueue
        cola = ui_v2.cola_deeps(ResearchQueue()._reqs)
    except Exception:  # noqa: BLE001
        pass

    mes_actual, tope, n_universo, deeps_via = 0.0, 0.0, 0, None
    try:
        from sqlalchemy import func
        from backend.agentes.ips import IPS
        from backend.agentes.universo import tickers_universo
        from backend.models import LLMCall
        now = utcnow()
        inicio_mes = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        with session_scope() as s3:
            mes_actual = s3.query(func.coalesce(func.sum(LLMCall.cost_usd), 0.0)).filter(
                LLMCall.timestamp >= inicio_mes).scalar() or 0.0
            n_universo = len(tickers_universo(s3))
        cfg = IPS.cargar().cfg
        tope = float(cfg.get("presupuesto_usd_mes", 0.0))
        deeps_via = cfg.get("deeps_via")
    except Exception:  # noqa: BLE001
        pass

    ctx.update({
        "equity": equity, "caja": caja, "realized": realized, "n_pos": n_pos, "n_fills": n_fills, "pos_top": pos_top,
        "ciclo": ciclo, "fichas": fichas, "cola": cola, "deeps_via": deeps_via,
        "mes_actual": round(mes_actual, 2), "tope": tope,
        "pct_presupuesto": round(100 * mes_actual / tope, 0) if tope else 0, "n_universo": n_universo,
    })
    return templates.TemplateResponse("inicio.html", ctx)


@router.get("/cartera", response_class=HTMLResponse)
def cartera_view(request: Request):
    """Cartera del paper v2 — el ledger FIEL (SQLite nx_*), valuado a mercado EN USD (mismo borde FX que paper_pm).
    Muestra además la decisión de cartera del último ciclo: la caja se justifica igual que una compra (B5)."""
    from backend import ui_v2
    from backend.agentes.datos_reales import abrir_paper
    from backend.ledger.models import NxFill
    ctx = _common_context(request, active="cartera")
    s = abrir_paper()                                             # el ledger fiel del paper v2 (data/paper_v2.db)
    try:
        v = ui_v2.valuar_paper(s)
        n_fills = s.query(NxFill).count()
        fills = [{"fecha": f.fecha_fill, "ticker": f.ticker, "lado": f.lado, "shares": f.shares,
                  "precio": f.precio, "nota": f.nota, "moneda": getattr(f, "moneda", None),
                  "precio_nativo": getattr(f, "precio_nativo", None)}
                 for f in s.query(NxFill).order_by(NxFill.id.desc()).limit(15).all()]
    finally:
        s.close()
    ciclo = None
    try:
        from backend.agentes.ledger_decisiones import LedgerDecisiones
        ciclo = ui_v2.ultimo_ciclo(LedgerDecisiones())
    except Exception:  # noqa: BLE001
        pass
    ctx.update({
        "equity": v["equity"], "caja": v["caja"], "valor_pos": v["valor_posiciones"],
        "realized": v["realized_pnl"], "posiciones": v["posiciones"], "fills": fills, "n_fills": n_fills,
        "n_pos": len(v["posiciones"]), "sin_precio": v["sin_precio"], "ciclo": ciclo,
    })
    return templates.TemplateResponse("cartera.html", ctx)


@router.get("/descubrimiento", response_class=HTMLResponse)
def descubrimiento_view(request: Request):
    """Discovery (doc 76) — el motor de alpha: el embudo propuesta→universo→analizada, las empresas que el
    agente surfaceó (con convicción/clasificación del comité) y los cuellos nuevos que el curador validó al
    mapa. Todo determinista (join de las colas + nx_empresa + cache de dossiers); no gasta API."""
    from backend.agentes.descubrimiento import ColaNodos, ColaPropuestas
    from backend.agentes.discovery_hitrate import embudo_discovery, embudo_nodos
    from backend.agentes.orquestador import CacheDossiers, _CACHE_PATH
    from backend.ledger.models import NxEmpresa
    from backend.mapa.brujula import BRUJULA_WATCHLIST, territorios_activos
    ctx = _common_context(request, active="descubrimiento")
    with session_scope() as s:
        uni = {e.ticker.upper(): e.estado
               for e in s.query(NxEmpresa).filter(NxEmpresa.fuente_ingreso == "discovery").all()}
    cache = CacheDossiers(path=_CACHE_PATH)

    def _dossier(tk):
        e = cache.ultimo(tk)
        return e.dossier if e else None

    emp = embudo_discovery(propuestas=ColaPropuestas()._estado_actual(), universo_estado=uni, dossier_fn=_dossier)
    nod = embudo_nodos(ColaNodos()._estado_actual())
    # Fecha de la última corrida del agente de propuestas (hoy congelado: la vista lo presenta como histórico).
    agente_fecha = None
    try:
        from datetime import datetime as _dt
        pp = Path(ColaPropuestas().path)
        agente_fecha = _dt.utcfromtimestamp(pp.stat().st_mtime).strftime("%Y-%m-%d") if pp.exists() else None
    except Exception:  # noqa: BLE001
        pass

    # Revisión 2026-12-22: las fuentes VIVAS del discovery (antes la vista solo mostraba el agente del 4-nov).
    from backend import ui_v2
    from backend.agentes.ficha_store import StoreFichas
    from backend.agentes.research_queue import ResearchQueue
    cola = ui_v2.cola_deeps(ResearchQueue()._reqs)
    pend = {r["ticker"].upper() for r in cola["pendientes"]} | {r["ticker"].upper() for r in cola["corriendo"]}
    radar, radar_asof, radar_n = [], None, 0
    try:
        from backend.agentes.radar_store import cargar_radar
        filas_radar, radar_asof = cargar_radar()
        radar_n = len(filas_radar)
        _mn = _mx = None
        try:
            from backend.agentes.ips import IPS
            _c = IPS.cargar().cfg
            _mn, _mx = _c.get("market_cap_min_usd"), _c.get("market_cap_max_usd")
        except Exception:  # noqa: BLE001
            pass
        radar = ui_v2.radar_top(filas_radar, fichas=StoreFichas().todos(), pendientes=pend,
                                mcap_min=_mn, mcap_max=_mx)
    except Exception:  # noqa: BLE001
        pass
    inbox = None
    try:
        from backend.agentes.inbox_discovery import leads_pendientes, leer_menciones
        inbox = ui_v2.inbox_resumen(leer_menciones(), leads_pendientes())
    except Exception:  # noqa: BLE001
        pass
    deeps_via = None
    try:
        from backend.agentes.ips import IPS
        deeps_via = IPS.cargar().cfg.get("deeps_via")
    except Exception:  # noqa: BLE001
        pass
    ctx.update({"funnel": emp["funnel"], "filas": emp["filas"], "nodos": nod, "agente_fecha": agente_fecha,
                "n_cuellos": len(list(territorios_activos())) + len(BRUJULA_WATCHLIST),
                "cola": cola, "radar": radar, "radar_asof": radar_asof, "radar_n": radar_n, "inbox": inbox,
                "deeps_via": deeps_via})
    return templates.TemplateResponse("descubrimiento_v2.html", ctx)


@router.get("/hoja", response_class=HTMLResponse)
def hoja_evidencia_view(request: Request):
    """Hoja de evidencia rankeada del universo (precomputada por ops.generar_hoja)."""
    import json
    from pathlib import Path
    ctx = _common_context(request, active="hoja")
    path = Path(__file__).resolve().parent.parent / "data" / "hoja_evidencia.json"
    if path.exists():
        ctx.update(json.loads(path.read_text()))
    else:
        ctx.update({"rankeado": [], "descriptivo": {}, "generado": None, "universo_n": 0})
    return templates.TemplateResponse("hoja.html", ctx)


@router.get("/sizing", response_class=HTMLResponse)
def sizing_view(request: Request):
    """Ledger de sizing determinista (doc 47, Fase 1) — el TECHO que el motor pone a cada nombre del bucket
    growth/BURDEN, con el desglose de factores. Precomputado por ops.generar_sizing. NO es el tamaño final:
    el PM elige dentro del cap (doc 39)."""
    import json
    from pathlib import Path
    ctx = _common_context(request, active="sizing")
    path = Path(__file__).resolve().parent.parent / "data" / "sizing_book.json"
    if path.exists():
        ctx.update(json.loads(path.read_text()))
    else:
        ctx.update({"rows": [], "generado": None, "politica": None,
                    "cap_floor": 0.04, "cap_max": 0.08, "cluster_cap": 0.16})
    return templates.TemplateResponse("sizing.html", ctx)


@router.get("/pm", response_class=HTMLResponse)
def pm_view(request: Request):
    """Decisiones del comité (v2) — los dossiers verificados que produjo el comité (Analista→Bear→Verificador),
    con convicción, clasificación, veredicto del Verificador, tesis bull/bear y falsador. Lee el cache de
    dossiers v2 (data/cache_dossiers_v2.json). Reemplaza el canal de juicio v3 (libro_pm.json)."""
    from backend.agentes.orquestador import CacheDossiers, _CACHE_PATH
    from backend.agentes.ledger_decisiones import LedgerDecisiones
    ctx = _common_context(request, active="pm")
    # última decisión REAL del PM por ticker (acción + peso), del ledger de decisiones — para que la vista
    # muestre qué DECIDIÓ el comité, no sólo el dossier que analizó.
    ultima_dec: dict[str, object] = {}
    for reg in LedgerDecisiones().decisiones():          # orden de append (viejo→nuevo): el último pisa
        ultima_dec[reg.ticker.upper()] = reg
    decisiones = []
    for tk, e in CacheDossiers(path=_CACHE_PATH).todos().items():
        d, v = e.dossier, e.verif
        inv = d.invertibilidad
        dec = ultima_dec.get(tk.upper())
        decisiones.append({
            "ticker": tk, "fecha": e.fecha, "conviccion": d.conviccion_0_1,
            "clasificacion": inv.analyst_classification if inv else None,
            "veredicto": getattr(v, "veredicto", None),
            "negocio": d.negocio_y_posicion,
            "valuacion": d.valuacion_que_exige_el_precio,
            "bull": d.bull.tesis if d.bull else None,
            "bear": d.bear.tesis if d.bear else None,
            "falsador": d.falsador.afirmacion if d.falsador else None,
            "falsador_fecha": d.falsador.fecha_limite if d.falsador else None,
            "n_red_flags": len(d.red_flags or []),
            "motivos": list(getattr(v, "motivos", []) or []),
            # decisión real del PM (si ya hubo un ciclo que la emitió)
            "pm_accion": getattr(dec, "accion", None),
            "pm_peso": getattr(dec, "peso_resultante", None),
            "pm_ciclo": (dec.ciclo if dec else None),
            "pm_ts": (dec.ts.strftime("%H:%M UTC") if dec else None),
            "pm_tesis": getattr(dec, "tesis", None),
            # revisión 2026-12-22: una intención bloqueada/demorada NO es una operación (antes se veía igual)
            "pm_ejecutada": (bool(getattr(dec, "ejecutada", True)) if dec else None),
        })
    decisiones.sort(key=lambda r: (r["conviccion"] is None, -(r["conviccion"] or 0.0)))
    # Digest semanal advisory (el resumen que se mailea los lunes): el más reciente de data/digests/.
    digest_texto, digest_fecha = None, None
    try:
        from pathlib import Path as _P
        archivos = sorted(_P("data/digests").glob("digest_*.txt"))
        if archivos:
            ultimo = archivos[-1]
            digest_texto = ultimo.read_text(encoding="utf-8")
            digest_fecha = ultimo.stem.replace("digest_", "")
    except Exception:  # noqa: BLE001 — el digest es informativo, no debe tumbar la vista
        digest_texto = None
    ciclo = None
    try:
        from backend import ui_v2
        ciclo = ui_v2.ultimo_ciclo(LedgerDecisiones())
    except Exception:  # noqa: BLE001
        pass
    # el digest es una FOTO del ciclo semanal (se escribe los lunes): se muestra plegado y con su ciclo a la vista
    digest_ciclo = None
    if digest_texto:
        import re as _re
        m = _re.search(r"ciclo (\d{4}-\d{2}-\d{2})", digest_texto)
        digest_ciclo = m.group(1) if m else None
    ctx.update({"decisiones": decisiones, "n": len(decisiones), "ciclo": ciclo,
                "digest_texto": digest_texto, "digest_fecha": digest_fecha, "digest_ciclo": digest_ciclo})
    return templates.TemplateResponse("pm.html", ctx)


@router.get("/universo", response_class=HTMLResponse)
def universo(
    request: Request,
    estado: str = "",
    sector: str = "",
    score_min: float = 0,
    nivel_r: str = "",
    q: str = "",
):
    # v2: el universo REAL es el roster `NxEmpresa` (192) del ledger, enriquecido con las fichas v2 que existan
    # (ficha_store, ~pocas con nivel/tesis/cuello). Reemplaza la tabla `Ficha` v1 (congelada en oct-2026).
    from backend.agentes.ficha_store import StoreFichas
    from backend.agentes.orquestador import CacheDossiers, _CACHE_PATH
    from backend.ledger.models import NxEmpresa

    fichas_v2 = StoreFichas().todos()
    # Dossiers del comité (análisis crudo): una empresa puede estar ANALIZADA (tiene dossier) sin ser ficha viva.
    # Distinguimos los tres estados en la vista: ficha viva · solo dossier · sin análisis.
    dossiers = CacheDossiers(path=_CACHE_PATH).todos()
    dossier_por_tk = {tk.upper(): e for tk, e in dossiers.items()}
    fichas_data = []
    with session_scope() as s:                      # leer los atributos ORM DENTRO de la sesión (evita DetachedInstance)
        for e in s.query(NxEmpresa).all():
            fv = fichas_v2.get(e.ticker.upper())     # Ficha (dataclass v2) o None → getattr maneja ambos
            est = getattr(fv, "nivel", None) or e.estado   # con ficha v2 → su nivel (BANCA/…); si no, el del roster
            tope = getattr(fv, "tope_duro", None)
            # v2: reloj rápido (zona/precio/gatillo/valor esperado) + candado — lo que sirve para decidir de un vistazo
            lat = getattr(fv, "latido", None)
            pte = getattr(fv, "puente", None)
            gat = getattr(fv, "gatillos", None)
            zona = getattr(lat, "zona", None) if lat else None
            precio = getattr(pte, "precio", None) if pte else None
            compra = getattr(gat, "compra", None) if gat else None
            ev = getattr(pte, "e_v", None) if pte else None
            conflicted = bool(getattr(fv, "datos_conflicted", False)) if fv is not None else False
            comprable = (zona == "COMPRA" and getattr(fv, "estado", None) == "VIGENTE" and not conflicted)
            # dossier del comité (analizada aunque no sea ficha viva): fecha + veredicto del Verificador
            de = dossier_por_tk.get(e.ticker.upper())
            fecha_dossier = getattr(de, "fecha", None) if de is not None else None
            if fecha_dossier:
                fecha_dossier = str(fecha_dossier)[:10]
            veredicto_dossier = getattr(getattr(de, "verif", None), "veredicto", None) if de is not None else None
            fichas_data.append({
                "ticker": e.ticker,
                "nombre": e.nombre or "",
                "sector": e.sector or getattr(fv, "clase_d4", None) or "—",
                "clase": getattr(fv, "clase_d4", None) or "—",
                "estado_ficha": getattr(fv, "estado", None),   # VIGENTE / EN_REVISION / ROTA
                "estado": est,
                "zona": zona,                        # COMPRA / RECORTE / MANTENER / SALIDA (reloj rápido)
                "precio": round(precio, 2) if isinstance(precio, (int, float)) else None,
                "compra": round(compra, 2) if isinstance(compra, (int, float)) else None,
                "upside": round((ev / precio - 1) * 100, 0) if (ev and precio) else None,   # valor esperado vs precio
                "comprable": comprable,
                "conflicted": conflicted,
                "sizing": round(tope * 100, 1) if isinstance(tope, (int, float)) else None,
                "driver_macro": getattr(fv, "cuello", None) or "",
                "fecha_deep": getattr(fv, "fecha_deep", None),
                "tiene_ficha": fv is not None,
                "sector_legacy": bool(getattr(fv, "contexto_sectorial_legacy", False)) if fv is not None else False,
                "tiene_dossier": de is not None,
                "fecha_dossier": fecha_dossier,
                "veredicto_dossier": veredicto_dossier,
            })

    # filtros en Python (el roster es chico)
    if estado:
        fichas_data = [f for f in fichas_data if f["estado"] == estado]
    if sector:
        fichas_data = [f for f in fichas_data if f["sector"] == sector]
    if q:
        qu = q.upper()
        fichas_data = [f for f in fichas_data if qu in f["ticker"].upper() or qu in (f["nombre"] or "").upper()]
    # orden: ficha viva primero, después analizadas (solo dossier), después sin análisis; alfabético dentro
    fichas_data.sort(key=lambda f: (not f["tiene_ficha"], not f["tiene_dossier"], f["ticker"]))

    estados_posibles = sorted({f["estado"] for f in fichas_data if f["estado"]})
    sectores_lista = sorted({f["sector"] for f in fichas_data if f["sector"] and f["sector"] != "—"})

    ctx = _common_context(request, active="universo")
    ctx.update({
        "fichas": fichas_data,
        "sectores_lista": sectores_lista,
        "filtros": {"estado": estado, "sector": sector, "score_min": score_min, "nivel_r": nivel_r, "q": q},
        "estados_posibles": estados_posibles,
    })
    return templates.TemplateResponse("universo.html", ctx)


# ---------- Ficha Detalle ----------

@router.get("/fichas/{ticker}/view", response_class=HTMLResponse)
def ficha_detalle(request: Request, ticker: str):
    ticker_u = ticker.upper()
    with session_scope() as s:
        f = s.query(Ficha).filter_by(ticker=ticker_u).first()
        if f is None:
            return HTMLResponse(f"<h1>Ficha {ticker_u} no existe</h1>", status_code=404)

        criterios_data = []
        for i in range(1, 11):
            score = getattr(f, f"score_criterio_{i}")
            if score is not None:
                criterios_data.append({
                    "num": i,
                    "score": score,
                    "core": i in (1, 2, 3),
                    "evidencia_favor": (f.evidencia_favor_json or {}).get(str(i), ""),
                    "evidencia_contra": (f.evidencia_contra_json or {}).get(str(i), ""),
                    "justificacion": (f.justificacion_json or {}).get(str(i), ""),
                })

        # Recomendación pendiente (si existe)
        rec = (
            s.query(Recomendacion)
            .filter(Recomendacion.ticker == ticker_u)
            .filter(Recomendacion.estado_aprobacion == EstadoAprobacion.PENDIENTE.value)
            .order_by(Recomendacion.timestamp_juez.desc())
            .first()
        )
        rec_data = None
        if rec:
            rec_data = {
                "id": rec.id,
                "accion": rec.accion,
                "estado_rec": rec.estado_rec,
                "motivo_cuestionada": rec.motivo_cuestionada,
                "sizing_sugerido": rec.sizing_sugerido,
                "capacidad_maxima": rec.capacidad_maxima_teorica,
                "asimetria": rec.asimetria_vigente,
                "momentum": rec.momentum_sectorial_leido,
                "reglas": rec.reglas_verificadas or {},
                "checklist": rec.checklist_json or {},
                "contexto_macro": rec.contexto_macro,
                "justificacion": rec.justificacion,
                "prioridad_capital": rec.prioridad_capital,
                "exposicion_pct_al_evaluar": rec.exposicion_pct_al_evaluar,
            }

        f_data = {
            "ticker": f.ticker, "nombre": f.nombre, "sector": f.sector,
            "driver_macro": f.driver_macro, "estado": f.estado,
            "score": f.score_vigente, "nivel_r": f.nivel_r,
            "tesis": f.tesis_vigente,
            "posicion_ciclo": f.posicion_ciclo, "duracion_edge": f.duracion_edge,
            "duracion_edge_justif": f.duracion_edge_justificacion,
            "bull": f.bull_case_precio, "bear": f.bear_case_precio,
            "precio_actual": f.precio_ultima_actualizacion_ficha,
            "crec_implicito": f.crecimiento_implicito_precio,
            "crec_estimado": f.estimacion_crecimiento,
            "triggers": f.invalidation_triggers or [],
            "tipo_cat": f.tipo_catalizador, "cat_desc": f.catalizador_descripcion,
            "cat_fecha": f.catalizador_fecha, "cat_impacto": f.catalizador_impacto,
            "plan_salida": f.plan_salida,
            "mgmt_track": f.management_track_record,
            "mgmt_alignment": f.management_alignment,
            "mgmt_evidencia": f.management_alignment_evidencia,
            "liquidez": f.liquidez_suficiente,
            "tam_excepcion": f.tam_excepcion,
            "red_flags": f.red_flags_count,
            "red_flags_detalle": f.red_flags_detalle,
            "estado_gov": f.estado_governance,
            "sizing_actual": f.sizing_actual,
            "precio_entrada": f.precio_entrada,
            "umbral_rotacion": f.umbral_rotacion,
            "piramidacion_disp": f.piramidacion_disponible,
            "mapa_usado": f.mapa_sectorial_usado,
            "mapa_version": f.mapa_sectorial_version,
            "mapa_citado": f.contexto_sectorial_citado,
            "ultimo_dr": f.fecha_ultimo_deep_research.strftime("%Y-%m-%d") if f.fecha_ultimo_deep_research else None,
            "proximo_dr": f.fecha_proximo_deep_research.strftime("%Y-%m-%d") if f.fecha_proximo_deep_research else None,
            "prompt_version": f.prompt_version,
            "cambios_score": f.cambios_score or [],
            "cambios_estado": f.cambios_estado or [],
        }

    ctx = _common_context(request, active="universo")
    ctx.update({"f": f_data, "criterios": criterios_data, "rec": rec_data})
    return templates.TemplateResponse("ficha.html", ctx)


# ---------- Sectores ----------

@router.get("/sectores", response_class=HTMLResponse)
def sectores_view(request: Request):
    with session_scope() as s:
        sectores = s.query(Sector).order_by(Sector.nombre).all()
        data = []
        for sc in sectores:
            m = (
                s.query(SectorMapa)
                .filter_by(sector=sc.nombre, estado="activo")
                .order_by(SectorMapa.fecha_generacion.desc())
                .first()
            )
            mapa_info = None
            if m:
                vencimiento = m.fecha_generacion + timedelta(days=m.dias_vencimiento)
                now = utcnow()
                mapa_info = {
                    "fecha_gen": m.fecha_generacion.strftime("%Y-%m-%d"),
                    "dias_restantes": (vencimiento - now).days,
                    "vencido": vencimiento < now,
                    "aprobado": m.aprobado_por_humano,
                    "dias_venc": m.dias_vencimiento,
                }
            n_empresas = s.query(Ficha).filter_by(sector=sc.nombre).count()
            data.append({
                "nombre": sc.nombre,
                "momentum": sc.momentum,
                "prioridad": sc.prioridad,
                "horizonte": sc.horizonte,
                "ultima_actualizacion": sc.ultima_actualizacion.strftime("%Y-%m-%d") if sc.ultima_actualizacion else "",
                "mapa": mapa_info,
                "n_empresas": n_empresas,
            })

    ctx = _common_context(request, active="sectores")
    ctx.update({"sectores": data, "momentums_posibles": ["pre_rally", "rally_temprano", "rally_maduro", "agotamiento", ""]})
    return templates.TemplateResponse("sectores.html", ctx)


@router.get("/eventos", response_class=HTMLResponse)
def eventos_view(request: Request, evaluacion: str = "", tipo: str = "", ticker: str = "", estado: str = ""):
    """Eventos v2: el log del poller (EDGAR + prensa, `data/eventos_v2.jsonl`) cruzado con la evaluación del ledger de
    eventos (`data/eventos_universo.jsonl`) y con el estado HOY de la ficha. Revisión 2026-12-22: la fuente decía
    siempre EDGAR, el estado siempre 'pendiente' (los filtros no filtraban) y los botones apuntaban a rutas v1 que ya
    no existen (o a la tabla `Evento` v1 por número de fila). `estado` queda como alias viejo de `evaluacion`."""
    from backend import ui_v2
    from backend.agentes.evento_ledger import EventoLedger
    from backend.agentes.eventos_log import leer as leer_eventos
    from backend.agentes.ficha_store import StoreFichas

    evaluacion = evaluacion or ("" if estado in ("", "pendiente") else estado)
    regs = leer_eventos(limit=None)
    led = EventoLedger()
    from backend.agentes.noticias_monitor import cargar_revisadas
    filas = ui_v2.filas_eventos(regs, list(led._por_clave.values()), StoreFichas().todos(),
                                tipo=tipo, ticker=ticker, evaluacion=evaluacion, revisadas=cargar_revisadas())
    tipos_evento = sorted({r.get("tipo") for r in regs if r.get("tipo")})
    ctx = _common_context(request, active="eventos")
    ctx.update({
        "eventos": filas, "n_total": len(regs),
        "filtros": {"evaluacion": evaluacion, "tipo": tipo, "ticker": ticker},
        "tipos_evento": tipos_evento,
        "n_pendientes_eval": len(led.pendientes()),
    })
    return templates.TemplateResponse("eventos_v2.html", ctx)


# ---------- Discovery ----------



@router.get("/costos", response_class=HTMLResponse)
def costos_view(request: Request):
    from datetime import timedelta
    from sqlalchemy import func
    from backend.models import LLMCall

    now = utcnow()
    cutoff_30 = now - timedelta(days=30)
    inicio_mes = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)

    with session_scope() as s:
        total_30 = s.query(func.coalesce(func.sum(LLMCall.cost_usd), 0.0)).filter(
            LLMCall.timestamp >= cutoff_30
        ).scalar() or 0.0
        mes_actual = s.query(func.coalesce(func.sum(LLMCall.cost_usd), 0.0)).filter(
            LLMCall.timestamp >= inicio_mes
        ).scalar() or 0.0
        total_lifetime = s.query(func.coalesce(func.sum(LLMCall.cost_usd), 0.0)).scalar() or 0.0
        n_calls = s.query(LLMCall).count()

        por_agente = s.query(
            LLMCall.agent,
            func.count(LLMCall.id),
            func.coalesce(func.sum(LLMCall.cost_usd), 0.0),
            func.coalesce(func.sum(LLMCall.tokens_input), 0),
            func.coalesce(func.sum(LLMCall.tokens_output), 0),
            func.coalesce(func.sum(LLMCall.web_searches), 0),
        ).filter(LLMCall.timestamp >= cutoff_30).group_by(LLMCall.agent).all()

        recientes = (
            s.query(LLMCall)
            .order_by(LLMCall.timestamp.desc())
            .limit(50)
            .all()
        )
        recientes_data = [
            {
                "timestamp": l.timestamp.strftime("%Y-%m-%d %H:%M"),
                "agent": l.agent,
                "ticker": l.ticker_o_sector,
                "model": l.model,
                "in": l.tokens_input, "out": l.tokens_output, "cache": l.tokens_cache_read,
                "searches": l.web_searches,
                "cost": l.cost_usd,
                "latency": l.latency_s,
            }
            for l in recientes
        ]

    deeps_via = None
    try:
        from backend.agentes.ips import IPS
        _cfg = IPS.cargar().cfg
        presupuesto_mes = float(_cfg.get("presupuesto_usd_mes", 40.0))
        deeps_via = _cfg.get("deeps_via")
    except Exception:  # noqa: BLE001
        presupuesto_mes = 40.0

    # Revisión 2026-12-22: desde el 21-12 los deeps van por GOTEO (plan flat, $0 medido) → no aparecen en llm_calls.
    # Sin esto la vista sugería que el Analista dejó de trabajar. Se cuentan desde la Research Queue.
    goteo = {"mes": 0, "d30": 0, "api_mes": 0, "api_mes_usd": 0.0}
    try:
        from backend.agentes.research_queue import ResearchQueue
        _ini_mes, _c30 = inicio_mes.isoformat(), cutoff_30.isoformat()
        for r in ResearchQueue()._reqs:
            if r.estado != "HECHO" or not r.terminado:
                continue
            es_goteo = (r.resultado or {}).get("modo") == "goteo" or (r.costo_usd or 0) == 0
            if es_goteo:
                goteo["mes"] += r.terminado >= _ini_mes
                goteo["d30"] += r.terminado >= _c30
            elif r.terminado >= _ini_mes:
                goteo["api_mes"] += 1
                goteo["api_mes_usd"] += r.costo_usd or 0.0
    except Exception:  # noqa: BLE001
        pass

    ctx = _common_context(request, active="costos")
    ctx.update({
        "total_30": round(total_30, 2),
        "mes_actual": round(mes_actual, 2),
        "presupuesto_mes": presupuesto_mes,
        "pct_presupuesto": round(100 * mes_actual / presupuesto_mes, 0) if presupuesto_mes else 0,
        "total_lifetime": round(total_lifetime, 2),
        "n_calls": n_calls,
        "por_agente": [
            {"agent": r[0], "calls": r[1], "cost": round(r[2], 2),
             "in": r[3], "out": r[4], "searches": r[5]}
            for r in por_agente
        ],
        "recientes": recientes_data,
        "goteo": goteo, "deeps_via": deeps_via,
    })
    return templates.TemplateResponse("costos_v2.html", ctx)


@router.get("/rediseno", response_class=HTMLResponse)
def rediseno_view(request: Request):
    """Núcleo nuevo (rediseño) corriendo EN SOMBRA — ejemplos ilustrativos del flujo
    determinista + concentración de factor_macro de la brújula. No toca el sistema
    vivo; no gasta API."""
    from backend.nucleo import demo as nucleo_demo
    from backend.mapa.brujula import concentracion_factor_macro, territorios_activos

    entradas = nucleo_demo.ejemplos_entrada()
    salidas = nucleo_demo.ejemplos_salida()
    cartera = nucleo_demo.cartera_demo()
    fm = concentracion_factor_macro()

    fases = [
        ("Fase 0", "Going concern → CRR-crítico", True),
        ("Fase 1", "Núcleo determinista (arquetipo · gate · mérito · sizing · 5 vías) + extractor + estado", True),
        ("Fase 2", "Bloque B — mapa de cuellos (nodos · transiciones · brújula · discovery)", True),
        ("Fase 3", "Bloque C — presupuesto · watchlist viva · PM · sparring · monitor", True),
        ("Fase 4", "Integración — resolve_event · pre-flight · factor_macro · puntos humanos", True),
    ]
    pendientes = [
        "Conexión IBKR (fuente de precio del monitor; yfinance interino posible)",
        "Validación PASS_RATE 80% con hechos reales (ops/shadow_nucleo.py)",
        "Wiring al scheduler + persistencia DB de nodos",
        "El corte: apagar el score 0-10 viejo cuando valide",
    ]

    # Resultado de la última corrida real (sombra) sobre la cartera viva, si existe.
    import json as _json
    real_merged, real_meta = None, None
    _shadow_path = Path(__file__).resolve().parent.parent / "data" / "batches" / "shadow_nucleo_latest.json"
    if _shadow_path.exists():
        try:
            raw = _json.loads(_shadow_path.read_text(encoding="utf-8"))
            sal_por_ticker = {c["ticker"]: c for c in (raw.get("salida", {}).get("comparaciones") or [])}
            real_merged = []
            for c in (raw.get("entrada", {}).get("comparaciones") or []):
                s = sal_por_ticker.get(c["ticker"], {})
                real_merged.append({
                    "ticker": c["ticker"],
                    "old": c.get("old_accion"),
                    "entrada_new": c.get("new_decision"),
                    "arquetipo": c.get("new_arquetipo"),
                    "entrada_motivo": (c.get("new_motivo") or "")[:60],
                    "salida_new": s.get("new_accion"),
                    "salida_via": s.get("new_via"),
                })
            real_meta = {"generado": raw.get("generado"), "n": len(real_merged),
                         "acuerdo_entrada": raw.get("entrada", {}).get("resumen", {}).get("tasa_acuerdo"),
                         "acuerdo_salida": raw.get("salida", {}).get("resumen", {}).get("tasa_acuerdo")}
        except Exception:
            real_merged = None

    # Libro paper autónomo del núcleo nuevo (opera sin confirmación humana, simulado).
    paper = None
    _paper_path = Path(__file__).resolve().parent.parent / "data" / "nucleo_paper" / "libro.json"
    if _paper_path.exists():
        try:
            lp = _json.loads(_paper_path.read_text(encoding="utf-8"))
            pos = sorted(
                ({"ticker": t, **v} for t, v in (lp.get("posiciones") or {}).items()),
                key=lambda p: -(p.get("sizing") or 0))
            paper = {
                "posiciones": pos,
                "invertido": sum(p.get("sizing") or 0 for p in pos),
                "n": len(pos),
                "actualizado": lp.get("actualizado"),
                "journal": list(reversed(lp.get("journal") or []))[:15],
            }
        except Exception:
            paper = None

    ctx = _common_context(request, active="rediseno")
    ctx.update({
        "entradas": entradas, "salidas": salidas, "cartera": cartera,
        "factor_macro": fm, "territorios_activos": len(territorios_activos()),
        "fases": fases, "pendientes": pendientes,
        "real": real_merged, "real_meta": real_meta, "paper": paper,
    })
    return templates.TemplateResponse("rediseno.html", ctx)


@router.post("/macro/edit", response_class=HTMLResponse)
def macro_edit(
    request: Request,
    fase_actual: str = Form(...),
    postura_capital: str = Form(...),
    version: str = Form(...),
    notas: str = Form(""),
):
    with session_scope() as s:
        macro = s.query(Macro).filter_by(activa=True).first()
        if macro is None:
            macro = Macro(fase_actual=fase_actual, postura_capital=postura_capital, version=version, notas=notas, activa=True)
            s.add(macro)
        else:
            macro.fase_actual = fase_actual
            macro.postura_capital = postura_capital
            macro.version = version
            macro.notas = notas
            macro.fecha_actualizacion = utcnow()
    return RedirectResponse("/", status_code=303)


# ---------- Ajuste momentum sectorial inline ----------

@router.post("/sectores/{nombre}/momentum", response_class=HTMLResponse)
def set_momentum(nombre: str, momentum: str = Form("")):
    with session_scope() as s:
        sc = s.query(Sector).filter_by(nombre=nombre).first()
        if sc:
            sc.momentum = momentum or None
            sc.ultima_actualizacion = utcnow()
    return RedirectResponse(f"/sectores", status_code=303)


# ---------- Login / Logout ----------

@router.get("/login", response_class=HTMLResponse)
def login_get(next: str = "/"):
    return auth.login_page(next_path=next)


@router.post("/login")
def login_post(password: str = Form(...), next: str = Form("/")):
    ok, resp = auth.do_login(password, next_path=next)
    return resp


@router.get("/logout")
def logout():
    return auth.do_logout()


# ---------- Intake form (modal Universo) ----------

