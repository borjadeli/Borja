"""Poller de filings (doc 85 F1) — el job de vigilancia. Corre el núcleo puro sobre los nombres vigilados
(posiciones + banca), persiste las fichas que pasan a EN_REVISION, y MARCA su corrida (dead-man's-switch).

    .venv/bin/python -m ops.poller [--dias 7]

$0 LLM. Pega a EDGAR (cacheado). Pensado para correr cada hora / diario desde el scheduler.
"""
from __future__ import annotations

import argparse
from datetime import date

from backend.agentes.ficha_store import StoreFichas
from backend.agentes.pipeline_estado import PipelineEstado
from backend.agentes.poller import pollear, puede_marcar_fresco
from backend.agentes.reglas_salida import evaluar_reglas_salida


def _posiciones() -> set[str]:
    """Tickers en cartera del paper (best-effort; vacío si no se puede abrir)."""
    try:
        from datetime import date as _d

        from backend.agentes.datos_reales import abrir_paper
        from backend.ledger import core
        paper = abrir_paper(capital_inicial=100_000.0, fecha=_d.today())
        try:
            return set(core.proyectar(paper, {})["posiciones"].keys())
        finally:
            paper.close()
    except Exception:  # noqa: BLE001
        return set()


def correr(dias: int = 7) -> None:
    from backend.services.edgar import filings_poller
    store = StoreFichas()
    fichas = store.todos()
    if not fichas:
        # NO marca fresco (antes sí: "el pipeline corrió"). Sin fichas no se vigiló nada → el dead-man's-switch
        # vence a las 26h y el candado se cierra en vez de quedar abierto sobre un store vacío (hueco 16→21-12).
        _, motivo = puede_marcar_fresco(0)
        print(f"⚠️  poller: {motivo} — NO marco fresco")
        return
    # F5 (review IA1 #5.2): el poller HORARIO también debe medir COBERTURA — si no, marca 'fresco' con EDGAR caído y
    # neutraliza el gate (el candado quedaría abierto sobre datos viejos). Mismo wrapper que el ciclo diario.
    from backend.services.edgar import get_cik

    def filings_fn(tk):
        if not get_cik(tk):
            raise RuntimeError(f"no se pudo resolver CIK de {tk} (EDGAR caído / nombre no-SEC)")
        return filings_poller(tk, dias=dias)   # US + extranjeras (6-K/20-F/40-F/F-1/F-3); 6-K clasificado
    res = pollear(fichas, filings_fn=filings_fn, hoy=date.today())
    for tk in res.en_revision:              # persistir las que pasaron a EN_REVISION
        store.set(fichas[tk]) if tk in fichas else None
    store.guardar()
    ok, motivo = puede_marcar_fresco(len(fichas), res)
    if ok:
        PipelineEstado().marcar("poller")   # dead-man's-switch: solo 'fresco' si VIO ≥95% de los tickers
    else:
        print(f"poller: {motivo} — NO marco fresco")

    # F2: reglas de salida — DURO en una POSICIÓN (tier A) + falsador DURO CONFIRMED (tier B) + CEO/deslistado (C).
    posiciones = _posiciones()
    from backend.agentes.datos_reales import valor_fn_falsadores
    from backend.agentes.falsadores import confirmados_para_salida
    # P0-2a: con valor_fn, un DURO numérico que está OK (ej. liquidez 3e9 > umbral 1e9) NO despierta al PM.
    conf = confirmados_para_salida(fichas, valor_fn=valor_fn_falsadores(), hoy=date.today())
    salidas = evaluar_reglas_salida(res.eventos, posiciones=posiciones, falsadores_confirmados=conf)

    # Persistir los eventos materiales + reglas de salida al log v2 (aditivo, dedup, $0) → vista /eventos.
    from datetime import datetime, timezone

    from backend.agentes.eventos_log import registrar as _registrar_eventos
    _ahora = datetime.now(timezone.utc).isoformat()
    _regs = [
        {"ts": _ahora, "ticker": e.ticker, "tipo": e.tipo, "tier": e.tier,
         "items": list(e.items or []), "fecha": e.fecha, "nota": e.nota or "", "es_salida": False}
        for e in res.eventos
    ] + [
        {"ts": _ahora, "ticker": a.ticker, "tipo": "REGLA_SALIDA", "tier": a.tier,
         "items": [], "fecha": None, "nota": f"{a.accion}: {a.motivo}", "es_salida": True}
        for a in salidas
    ]
    _registrar_eventos(_regs)

    # NOTICIAS (prensa) — el hueco que EDGAR no cubre (lag del 8-K + noticias de contraparte sin filing propio).
    # RSS $0, sin LLM: un titular material nuevo sobre una vigilada → EN_REVISION (igual que un 8-K). El deep (LLM)
    # recién lo dispara el drenaje. Envuelto: un fallo de RSS NO debe tumbar el poller de EDGAR.
    try:
        from backend.agentes.noticias_monitor import cargar_nombres, cargar_revisadas, noticias_materiales
        from backend.services.news import get_material_news
        # un titular cuenta solo si NOMBRA a la empresa (ticker o nombre): el feed de Yahoo mezcla notas de otras
        # empresas y Google trae parecidas (~20 de 73 alertas hasta el 22-12 eran de otra empresa).
        nombres = cargar_nombres(list(fichas))
        sin_nombre = sorted(set(fichas) - set(nombres))
        if sin_nombre:
            print(f"aviso: sin nombre de empresa (el filtro de noticias acepta solo el ticker): {sin_nombre}")
        descartados: list = []
        nr, nev = noticias_materiales(fichas, news_fn=get_material_news, hoy=date.today(),
                                      revisadas=cargar_revisadas(), nombres=nombres, descartados=descartados)
        if descartados:
            print(f"📰 {len(descartados)} titular(es) material(es) descartado(s) por no nombrar a la empresa:")
            for tk, tit in descartados:
                print(f"  {tk:6} ✗ {tit[:100]}")
        for tk in nr:
            if tk in fichas:
                store.set(fichas[tk])
        if nr:
            store.guardar()
        _registrar_eventos([
            {"ts": _ahora, "ticker": e.ticker, "tipo": f"NOTICIA:{e.categoria}", "tier": "REVISION",
             "items": e.keywords, "fecha": e.fecha, "nota": e.titulo[:160], "es_salida": False, "url": e.url}
            for e in nev
        ])
        if nev:
            print(f"📰 noticias materiales: {len(nev)} · EN_REVISION por noticia: {sorted(nr)}")
            for e in nev:
                print(f"  {e.ticker:6} [{e.categoria}] {e.titulo[:80]} ({e.fecha})")
    except Exception as e:  # noqa: BLE001
        print(f"aviso: monitor de noticias falló: {e}")

    print(f"vigilados: {len(fichas)} · posiciones: {sorted(posiciones)} · eventos materiales: {len(res.eventos)} · "
          f"EN_REVISION: {res.en_revision}")
    if salidas:
        print("🔴🔴 REGLAS DE SALIDA DISPARADAS (sobre posiciones):")
        for a in salidas:
            print(f"  {a.ticker} → {a.accion} (tier {a.tier}) — {a.motivo}")
    elif res.duros:
        print("DUROS detectados pero NO en posiciones (solo alerta):")
        for e in res.duros:
            print(f"  {e.ticker} {e.items} — {e.nota}")
    for e in res.eventos:
        if e.tier != "DURO":
            print(f"  {e.ticker:6} [{e.tier}] {e.tipo} {e.items} ({e.fecha})")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--dias", type=int, default=7)
    ap.parse_args()
    correr(ap.parse_args().dias)
