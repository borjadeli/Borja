"""Datos de las vistas del dashboard v2 — lógica separada de `ui.py` (que solo arma el contexto y renderiza).

Revisión de pantallas 2026-12-22 (operador: "¿mis pantallas están actualizadas a la realidad?"). Cada helper lee la
fuente VIVA del sistema v2 y es testeable con datos inyectados (sin red ni archivos reales):

- `valuar_paper`: el paper v2 valuado EN USD con el MISMO borde que `paper_pm` (`precios_de`, FX). Antes la vista
  valuaba con el precio nativo → CSU.TO (CAD 2.752) contra un costo en USD (1.919) = +43% de P&L inventado.
- `ultimo_ciclo`: la decisión de CARTERA del último ciclo del PM (B5): plan, caja justificada, auditorías, demoradas.
- `cola_deeps`: la Research Queue (la entrada única de deeps; hoy la drena el goteo).
- `radar_top` / `inbox_resumen`: las fuentes vivas del discovery (radar semanal + cuentas X/Substack, doc 90).
- `filas_eventos`: el log del poller (EDGAR + prensa) cruzado con la evaluación del ledger de eventos.
Todo best-effort en el caller: un bloque que falla no tumba la vista.
"""
from __future__ import annotations

from datetime import datetime, timedelta, timezone


# ---------- Cartera ----------

def valuar_paper(session, *, snapshot_fn=None, fx_fn=None) -> dict:
    """Proyecta el ledger fiel del paper v2 valuado a mercado EN USD. Un ticker sin precio (o sin FX) queda en
    `sin_precio` y se valúa a 0 (igual que antes); nunca se mezcla una moneda local con el costo en USD."""
    from backend.agentes.datos_reales import precios_de, precios_meta_de
    from backend.ledger import core

    if snapshot_fn is None:
        from backend.services.market_data import get_price_snapshot
        snapshot_fn = get_price_snapshot
    base = core.proyectar(session)
    tks = [tk for tk, p in base["posiciones"].items() if p.shares > 0]
    snaps = {}
    for tk in tks:
        try:
            s = snapshot_fn(tk)
        except Exception:  # noqa: BLE001 — un ticker sin feed no tumba la vista
            s = None
        if s is not None and getattr(s, "precio_actual", None):
            snaps[tk.upper()] = s
    precios = precios_de(snaps, fx_fn=fx_fn)
    meta = precios_meta_de(snaps, fx_fn=fx_fn)
    est = core.proyectar(session, precios)
    equity = est["equity"]
    posiciones = []
    for tk, p in est["posiciones"].items():
        if p.shares <= 0:
            continue
        precio = precios.get(tk.upper())
        avg = p.costo_promedio
        mv = p.shares * precio if precio else 0.0
        m = meta.get(tk.upper()) or {}
        posiciones.append({
            "ticker": tk, "shares": p.shares, "avg": avg, "precio": precio, "mv": mv,
            "peso": (mv / equity) if equity else 0.0,
            "upnl": (precio - avg) * p.shares if precio else None,
            "upnl_pct": (precio / avg - 1) if (precio and avg) else None,
            "moneda": m.get("moneda") if m.get("moneda") not in (None, "USD") else None,
            "precio_nativo": m.get("precio_nativo") if m.get("moneda") not in (None, "USD") else None,
        })
    posiciones.sort(key=lambda r: -r["mv"])
    return {"equity": equity, "caja": est["caja"], "valor_posiciones": est["valor_posiciones"],
            "realized_pnl": est["realized_pnl"], "posiciones": posiciones,
            "sin_precio": [r["ticker"] for r in posiciones if r["precio"] is None]}


# ---------- Último ciclo del PM ----------

def _objs(lista) -> list[dict]:
    return [{"tipo": o.tipo, "severidad": o.severidad, "ticker": o.ticker, "detalle": o.detalle}
            for o in (lista or [])]


def ultimo_ciclo(ledger) -> dict | None:
    """La última decisión de CARTERA del PM + las decisiones por nombre de ESA sesión. `ledger` = LedgerDecisiones.
    Las decisiones de la sesión = mismo ciclo y posteriores a la sesión anterior del mismo ciclo (un día puede tener
    dos sesiones: el --solo-pm de la mañana y el ciclo diario de la noche)."""
    carteras = ledger.carteras()
    if not carteras:
        return None
    reg = carteras[-1]
    previa = carteras[-2] if len(carteras) > 1 else None
    desde = previa.ts if (previa is not None and previa.ciclo == reg.ciclo) else None
    decs = [d for d in ledger.decisiones()
            if d.ciclo == reg.ciclo and d.ts <= reg.ts + timedelta(minutes=5) and (desde is None or d.ts > desde)]
    return {
        "ciclo": reg.ciclo, "ts": reg.ts.strftime("%Y-%m-%d %H:%M UTC"),
        "operar_ahora": reg.operar_ahora,
        "caja_previa": reg.caja_previa, "caja_final": reg.caja_final,
        "cartera_previa": reg.cartera_previa, "cartera_deseada": reg.cartera_deseada,
        "cartera_autorizada": reg.cartera_autorizada,
        "bloqueadas": sorted(set(reg.cartera_deseada) - set(reg.cartera_autorizada)),
        "demoradas": reg.demoradas, "deeps_pedidos": reg.deeps_pedidos, "restricciones": reg.restricciones,
        "razon_timing": reg.razon_timing,
        "auditoria_inicial": _objs(reg.auditoria_inicial), "auditoria_final": _objs(reg.auditoria_final),
        "decisiones": [{"ticker": d.ticker, "accion": d.accion, "peso": d.peso_resultante, "ejecutada": d.ejecutada,
                        "fuera_de_zona": d.fuera_de_zona} for d in decs],
    }


# ---------- Research Queue (deeps) ----------

_ORDEN_PRIO = {"P0": 0, "P1": 1, "P2": 2}


def cola_deeps(reqs, *, ahora: datetime | None = None, n_hechos: int = 12) -> dict:
    """Resumen de la Research Queue: pendientes (por prioridad y antigüedad), corriendo, últimos hechos, conteos."""
    ahora = ahora or datetime.now(timezone.utc)
    hace7 = (ahora - timedelta(days=7)).isoformat()

    def _fila(r):
        res = r.resultado or {}
        return {"ticker": r.ticker, "prioridad": r.prioridad, "origen": ", ".join(r.origen or []),
                "motivo": r.motivo or "", "creado": (r.creado or "")[:10],
                "pedido": (r.ultimo_pedido or r.creado or "")[:10], "terminado": (r.terminado or "")[:16].replace("T", " "),
                "costo": r.costo_usd or 0.0, "zona": res.get("zona"), "estado_ficha": res.get("estado_ficha"),
                "veredicto": res.get("veredicto"), "modo": res.get("modo") or ("api" if (r.costo_usd or 0) > 0 else None)}

    pend = [r for r in reqs if r.estado == "PENDIENTE"]
    pend.sort(key=lambda r: (_ORDEN_PRIO.get(r.prioridad, 9), r.ultimo_pedido or r.creado or ""))
    corriendo = [r for r in reqs if r.estado == "CORRIENDO"]
    hechos = sorted([r for r in reqs if r.estado == "HECHO" and r.terminado], key=lambda r: r.terminado, reverse=True)
    return {
        "pendientes": [_fila(r) for r in pend], "corriendo": [_fila(r) for r in corriendo],
        "hechos": [_fila(r) for r in hechos[:n_hechos]],
        "n_pendientes": len(pend), "n_corriendo": len(corriendo),
        "n_hechos_7d": sum(1 for r in hechos if r.terminado >= hace7),
        "n_hechos": len(hechos), "n_descartados": sum(1 for r in reqs if r.estado == "DESCARTADO"),
        "por_prioridad": {p: sum(1 for r in pend if r.prioridad == p) for p in ("P0", "P1", "P2")},
    }


# ---------- Discovery: radar + inbox ----------

def radar_top(filas, *, fichas: dict, pendientes: set[str], n: int = 25,
              mcap_min: float | None = None, mcap_max: float | None = None) -> list[dict]:
    """Top-N del radar del universo (score desc; sin score afuera), marcando si ya tiene ficha, si está en la cola y
    si el market cap cae fuera del rango del IPS (dato para leer el radar: un gigante solo entra por el carril chico)."""
    con = [f for f in filas if getattr(f, "score", None) is not None]
    con.sort(key=lambda f: -f.score)
    out = []
    for f in con[:n]:
        tk = f.ticker.upper()
        fv = fichas.get(tk)
        out.append({"ticker": f.ticker, "cluster": f.cluster, "score": f.score, "v": f.v, "m": f.m,
                    "brecha": f.brecha_raw, "crec": f.crecimiento_yoy, "ev_ventas": f.ev_ventas,
                    "mcap": f.market_cap, "runway": f.runway_meses,
                    "ficha": (f"{fv.estado} · {getattr(getattr(fv, 'latido', None), 'zona', None) or '—'}" if fv else None),
                    "en_cola": tk in pendientes,
                    "fuera_rango": bool(f.market_cap is not None and (
                        (mcap_min is not None and f.market_cap < mcap_min) or
                        (mcap_max is not None and f.market_cap > mcap_max)))})
    return out


def inbox_resumen(menciones: list[dict], leads: list[dict], *, n_posts: int = 10, n_leads: int = 15) -> dict:
    posts = sorted([m for m in menciones if m.get("tipo") == "post"], key=lambda m: m.get("fecha", ""), reverse=True)
    ments = [m for m in menciones if m.get("tipo") != "post"]
    return {"leads": leads[:n_leads], "n_leads": len(leads), "posts": posts[:n_posts], "n_posts": len(posts),
            "n_menciones": len(ments), "ultima": max((m.get("fecha", "") for m in menciones), default=None)}


# ---------- Eventos ----------

_EFECTO = {"DURO": "salida (tier A)", "REVISION": "abre revisión", "DILUCION": "abre revisión", "TRIAGE": "informativo"}
_TIER_N = {"DURO": 1, "REVISION": 2, "DILUCION": 2, "TRIAGE": 3}


def _clave_ev(ticker, tipo, fecha, items) -> str:
    return f"{(ticker or '').upper()}|{tipo}|{fecha or ''}|{','.join(sorted(items or []))}"


def filas_eventos(regs: list[dict], evaluados, fichas: dict, *, tipo: str = "", ticker: str = "",
                  evaluacion: str = "", limite: int = 100, revisadas: dict | None = None) -> list[dict]:
    """Cruza el log del poller (`eventos_log.leer`, más nuevo primero) con el ledger de eventos evaluados
    (`EventoLedger`, por ticker+tipo+fecha+items) y con el estado HOY de la ficha. `evaluacion`: '' | 'pendiente' |
    'evaluado' | 'sin_ledger' (prensa y eventos que el ledger no registra). `revisadas` = titulares de prensa ya
    revisados y descartados (`noticias_monitor.cargar_revisadas`): se marcan para que se vea que no reabren la ficha."""
    from backend.agentes.noticias_monitor import ya_revisada
    revisadas = revisadas or {}
    idx = {_clave_ev(e.ticker, e.tipo, e.fecha, e.items): e for e in evaluados}
    out = []
    for r in regs:
        if tipo and r.get("tipo") != tipo:
            continue
        if ticker and (r.get("ticker") or "").upper() != ticker.upper():
            continue
        ev = idx.get(_clave_ev(r.get("ticker"), r.get("tipo"), r.get("fecha"), r.get("items")))
        est_eval = (ev.estado.lower() if ev else "sin_ledger")
        if evaluacion and est_eval != evaluacion:
            continue
        es_noticia = (r.get("tipo") or "").startswith("NOTICIA")
        fv = fichas.get((r.get("ticker") or "").upper())
        items = ", ".join(r.get("items") or [])
        rev = None
        if es_noticia:
            _tk = (r.get("ticker") or "").upper()
            _it = type("_It", (), {"titulo": r.get("nota") or "", "url": r.get("url") or ""})()
            for x in revisadas.get(_tk, []):
                if ya_revisada(_it, [x]):
                    rev = {"fecha": x.get("revisado"), "motivo": x.get("motivo")}
                    break
        out.append({
            "timestamp": (r.get("ts") or "")[:16].replace("T", " "), "ticker": r.get("ticker"), "tipo": r.get("tipo"),
            "tier": _TIER_N.get(r.get("tier"), 3), "efecto": "salida (tier A)" if r.get("es_salida") else
            _EFECTO.get(r.get("tier"), r.get("tier") or "—"),
            "nota": r.get("nota") or "", "items_txt": items if not es_noticia else "",
            "keywords": items if es_noticia else "", "url": r.get("url"), "fecha": r.get("fecha"),
            "fuente": "Prensa (RSS)" if es_noticia else ("Reglas de salida" if r.get("tipo") == "REGLA_SALIDA" else "EDGAR"),
            "evaluacion": est_eval,
            "consecuencia": getattr(ev, "consecuencia", None) if ev else None,
            "que_cambio": getattr(ev, "que_cambio", None) if ev else None,
            "ficha_hoy": (f"{fv.estado} · {getattr(getattr(fv, 'latido', None), 'zona', None) or '—'}" if fv else None),
            "revisada": rev,
        })
        if len(out) >= limite:
            break
    return out
