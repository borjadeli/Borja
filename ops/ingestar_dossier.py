"""Ingesta un Dossier producido FUERA de la API medida (operador o Claude Code en plan flat) → lo pasa por
EL MISMO pipeline que el deep pago: pack ($0) → Verificador (DETERMINISTA: contrasta claims vs XBRL + clase_por_url, $0, SIN LLM) →
caché → backfill de datos → ficha. AHORRA la llamada cara al Analista (Opus+web); todo lo demás es idéntico,
así que la calidad se mide con el MISMO gate (no me auto-certifico). Base empírica del modelo: doc 49 (el valor
es Opus+web agéntico; da igual si corre por la API o por un plan flat, mientras sea agéntico con web real).

    .venv/bin/python -m ops.ingestar_dossier <TICKER> <dossier.json> [--fuentes urls.txt] [--comparar]

<dossier.json>  JSON que valida contra schemas.Dossier (lo emite el Analista corrido en plan flat).
--fuentes       archivo con una URL por línea (procedencia extra para el Verificador); se UNE a las citas
                del propio dossier (claims.source_url). Sin archivo, usa solo las citas del dossier.
--comparar      A/B de calidad: NO persiste nada. Corre el Verificador sobre MI dossier e imprime el veredicto
                + un diff contra el dossier CACHEADO del mismo ticker (para probar que lo hago bien antes de escalar).
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import date

from backend.agentes import data_pack as dp
from backend.agentes.orquestador import CacheDossiers, _CACHE_PATH, hash_pack
from backend.agentes.schemas import Dossier
from backend.agentes.verificador import verificar


def _fuentes_de(dossier: Dossier, archivo: str | None) -> list[str]:
    """Procedencia para el Verificador: las URLs citadas en los claims del dossier + las del archivo (si hay)."""
    urls = {c.source_url for c in dossier.claims if c.source_url}
    if archivo:
        with open(archivo, encoding="utf-8") as fh:
            urls |= {ln.strip() for ln in fh if ln.strip() and not ln.startswith("#")}
    return sorted(urls)


def _verificar_contra_pack(dossier: Dossier, fuentes: list[str], pack, hoy: date,
                           citas: list[dict] | None = None):
    from backend.agentes.data_pack import ultimo_filing_periodico
    # Fix B (auditoría IA1+IA2 2026-12-17): PARIDAD goteo↔BORJA. El pipeline real pasa `citas_nativas` (de
    # web_search) al Verificador para el chequeo literal P1.2; el goteo debe pasar las SUYAS (los fragmentos reales
    # que trajo la investigación) para verificar IGUAL. Sin citas → el chequeo literal queda permisivo (se marca).
    from backend.services.edgar import texto_documento_sec
    # 2026-12-22 (caso POET): lector de documentos de sec.gov → el Verificador contrasta TEXTUAL un número central
    # contra el reporte que la empresa presentó (MD&A/estados de un 6-K) cuando no hay XBRL con qué contrastarlo.
    return verificar(dossier, fuentes, pack={p.metric: p for p in pack.puntos},
                     ultimo_filing_periodico=ultimo_filing_periodico(pack.puntos), hoy=hoy,
                     citas_nativas=citas, leer_doc=texto_documento_sec)


def _cerrar_en_cola(ticker: str, res: dict, queue=None) -> list[str]:
    """Goteo (operador 2026-12-21): una ingesta REAL cumple los pedidos de la cola para ese ticker → HECHO a $0 de API
    con el resultado (veredicto/ficha/zona/motivos), y queda en el registro por nombre. Best-effort."""
    try:
        from backend.agentes.goteo import cerrar_pedidos
        from backend.agentes.orquestador import REGISTRO_NOMBRES_PATH, registrar_resultado_nombre
        from backend.agentes.research_queue import ResearchQueue
        resultado = {k: res.get(k) for k in ("veredicto", "estado_ficha", "zona") if res.get(k) is not None}
        if res.get("motivos"):
            resultado["motivos"] = list(res["motivos"])[:12]
        ids = cerrar_pedidos(queue or ResearchQueue(), ticker, resultado)
        registrar_resultado_nombre(REGISTRO_NOMBRES_PATH, {"ticker": ticker.upper(), "origen": "goteo",
                                                           "resultado": res.get("veredicto"), "pedidos": ids,
                                                           **resultado})
        return ids
    except Exception as e:  # noqa: BLE001 — la ficha ya quedó escrita; cerrar el pedido es contabilidad
        print(f"⚠️  no pude cerrar el pedido de la cola de {ticker}: {e}")
        return []


def _normalizar_version_goteo(dossier: Dossier) -> None:
    """Un dossier del GOTEO (meta.model='flat') se arma con el input del Turno 1 que captura el código de producción
    (`goteo.capturar_input_t1`) y el prompt vigente del Analista → ES del marco sectorial. Bug 2026-12-21: la plantilla
    del goteo estampaba `metodo_2026-12`, que `es_marco_sectorial` no reconoce → los 10 deeps frescos de las tandas 1 y
    2 le llegaban al PM como "metodología ANTERIOR, tratá su contexto de sector con cautela". Se estampa la versión
    real (`analista_v1_flat-<hash del prompt vigente>`), la convención de doc 99."""
    from backend.agentes.analista import PROMPT_VERSION, es_marco_sectorial
    meta = getattr(dossier, "meta", None)
    if meta is None or (getattr(meta, "model", "") or "") != "flat" or es_marco_sectorial(meta.prompt_version):
        return
    meta.prompt_version = "analista_v1_flat-" + PROMPT_VERSION.rsplit("-", 1)[-1]


def ingestar(ticker: str, dossier: Dossier, fuentes: list[str], *, citas: list[dict] | None = None,
             persistir: bool = True) -> dict:
    """Mismo camino que `_deep_real` salvo que el dossier viene dado (no se llama al Analista pago). `citas` = las
    citas NATIVAS [{url, cited_text}] de la investigación real → PARIDAD con BORJA en el chequeo literal (Fix B)."""
    from backend.agentes.ficha_store import escribir_ficha_desde_dossier
    from ops.backfill_fichas import _datos_de_pack

    # re-audit IA1 §3: RECHAZAR si el dossier es de otra empresa (no solo en el CLI). El pack se arma para `ticker`
    # pero los escenarios/claims son del dossier → mezclar tickers le asignaría a una empresa la tesis de otra.
    if (getattr(dossier, "ticker", "") or "").upper() != ticker.upper():
        raise ValueError(f"ticker mismatch: dossier={dossier.ticker!r} ≠ ingesta={ticker!r} "
                         f"(se abortó para no asignar los escenarios de una empresa a otra)")
    _normalizar_version_goteo(dossier)
    hoy = date.today()
    pack = dp.ensamblar(ticker, as_of=hoy)
    verif = _verificar_contra_pack(dossier, fuentes, pack, hoy, citas)
    out = {"ticker": ticker.upper(), "veredicto": verif.veredicto,
           "motivos": list(verif.motivos), "flags": list(verif.flags_supervivencia)}
    if not persistir:
        return {**out, "verif": verif}
    if verif.veredicto == "fail":     # FAIL → ROTA (mismo contrato que el deep pago)
        escribir_ficha_desde_dossier(ticker, dossier, "fail")
        res = {**out, "estado_ficha": "ROTA", "zona": None}
        res["pedidos_cerrados"] = _cerrar_en_cola(ticker, res)
        return res
    CacheDossiers(_CACHE_PATH).guardar(ticker, hash_pack(pack), dossier, verif, hoy)
    datos = _datos_de_pack(ticker, as_of=hoy) or {}
    # Fix B: sin citas nativas el goteo verifica MENOS que BORJA (el chequeo literal P1.2 no corre) → se marca
    # HONESTAMENTE la cobertura parcial en la ficha, en vez de fingir la misma garantía de autenticidad.
    notas = list(getattr(verif, "notas", []) or [])
    if not citas:
        notas.append("cobertura de verificación PARCIAL (goteo sin citas nativas): el chequeo literal de citas "
                     "(P1.2) no corrió → una cita fabricada no se habría cazado. Para paridad con BORJA, ingerir con --citas.")
    f = escribir_ficha_desde_dossier(ticker, dossier, verif.veredicto, datos=datos,
                                     notas=notas,
                                     central_sin_verificar=bool(getattr(verif, "central_numerico_sin_verificar", False)),
                                     ajustes_rechazados=list(getattr(verif, "ajustes_rechazados", None) or []))
    res = {**out, "estado_ficha": (f.estado if f else None),
           "zona": (f.latido.zona if (f and f.latido) else None),
           "datos_conflicted": (f.datos_conflicted if f else None)}
    res["pedidos_cerrados"] = _cerrar_en_cola(ticker, res)
    _asegurar_universo(ticker)
    return res


_SCOPE_UNIVERSO = None      # inyectable (tests): context manager de sesión; None = backend.database.session_scope


def _asegurar_universo(ticker: str) -> None:
    """24-12 (caso SHMD): un deep metido a mano en una tanda del goteo (sin pasar por ops.solicitar) dejaba la ficha
    VIGENTE fuera del roster `nx_empresa` → no aparecía en /universo. Toda ficha ingerida queda en el universo."""
    try:
        from backend.agentes.universo import asegurar_candidata
        if _SCOPE_UNIVERSO is None:
            from backend.database import session_scope
        else:
            session_scope = _SCOPE_UNIVERSO
        with session_scope() as s:
            if asegurar_candidata(s, ticker, fuente="goteo"):
                print(f"  {ticker.upper()}: no estaba en el universo → alta como Candidata")
    except Exception as e:  # noqa: BLE001 — la ficha ya quedó escrita; el roster es contabilidad
        print(f"⚠️  no pude asegurar {ticker} en el universo: {e}")


def _comparar(ticker: str, mio: dict) -> None:
    """A/B: imprime MI veredicto vs el del dossier CACHEADO (deep pago previo), si existe."""
    prev = CacheDossiers(_CACHE_PATH).ultimo(ticker)
    print(f"\n=== A/B {ticker.upper()} — MÍO (flat) vs CACHEADO (API pago) ===")
    print(f"  veredicto     MÍO={mio['veredicto']:7}   CACHE={prev.verif.veredicto if prev else '—'}")
    if not prev:
        print("  (no hay dossier cacheado para comparar)")
        return
    md, pd = mio["verif"], prev.verif
    print(f"  checks        MÍO={len(md.checks)}        CACHE={len(pd.checks)}")
    print(f"  flags_superv  MÍO={md.flags_supervivencia}   CACHE={pd.flags_supervivencia}")


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("ticker")
    ap.add_argument("dossier_json", help="ruta a un JSON que valida contra schemas.Dossier")
    ap.add_argument("--fuentes", default=None, help="archivo con URLs (una por línea), procedencia extra")
    ap.add_argument("--memo", default=None, help="archivo con el MEMO en prosa (doc 101): el análisis profundo que "
                    "el PM lee con leer_memo. Si el JSON no trae `memo`, se toma de acá (flujo goteo).")
    ap.add_argument("--citas", default=None, help="archivo JSON con las citas NATIVAS [{url, cited_text}] que trajo "
                    "la investigación real (Fix B): habilita el chequeo literal del Verificador (P1.2) = PARIDAD con "
                    "BORJA. Sin esto, la ficha se marca con cobertura de verificación parcial.")
    ap.add_argument("--comparar", action="store_true", help="A/B vs el cacheado, SIN persistir")
    a = ap.parse_args(argv)

    with open(a.dossier_json, encoding="utf-8") as fh:
        crudo = json.load(fh)
    # acepta tanto un Dossier "pelado" como el wrapper que emite `exportar_dossier` ({ticker, veredicto, dossier})
    # → re-ingestable de verdad (re-audit doc 101: el export anidaba el dossier y la ingesta fallaba la validación).
    if isinstance(crudo, dict) and "dossier" in crudo and "claims" not in crudo:
        crudo = crudo["dossier"]
    dossier = Dossier.model_validate(crudo)
    # Flujo goteo (doc 101): el memo en prosa es la PROFUNDIDAD que lee el PM; el dossier es el índice. Permitir
    # adjuntarlo como archivo aparte (no hace falta incrustarlo en el JSON). El del JSON tiene prioridad si ya vino.
    if a.memo and not dossier.memo:
        with open(a.memo, encoding="utf-8") as fh:
            dossier.memo = fh.read().strip() or None
    if dossier.ticker.upper() != a.ticker.upper():
        print(f"⚠️  el ticker del dossier ({dossier.ticker}) ≠ argumento ({a.ticker})")
        return 1
    fuentes = _fuentes_de(dossier, a.fuentes)
    citas = None
    if a.citas:
        with open(a.citas, encoding="utf-8") as fh:
            citas = json.load(fh)
    print(f"ingesta {a.ticker.upper()}: {len(dossier.claims)} claims · {len(fuentes)} fuentes · "
          f"citas_nativas={len(citas) if citas else 0} · "
          f"underwriting={dossier.underwriting.status if dossier.underwriting else 'legacy'} · "
          f"memo={'sí ('+str(len(dossier.memo))+' chars)' if dossier.memo else 'no'}")

    # niveles de verificación (auditoría tanda 2): sin claims NUMÉRICOS estructurados (ref_metrica + valor_num) el
    # Verificador no puede contrastar nada contra el XBRL → el PASS queda "solo documental". Pasó en la tanda 1 del
    # goteo (ICHR/MKSI/LMND/BELFB: la plantilla no los traía). Aviso para que la corrida lo corrija antes de cerrar.
    _num = sum(1 for c in dossier.claims if getattr(c, "ref_metrica", None) and getattr(c, "valor_num", None) is not None)
    if _num == 0:
        print("⚠️  0 claims numéricos estructurados (ref_metrica + valor_num + periodo + escala): el Verificador no "
              "puede contrastar ningún número contra el XBRL → verificación SOLO DOCUMENTAL. Completalos para los "
              "números centrales (revenue, caja, deuda, acciones, resultado operativo) que tengan métrica en el pack.")
    res = ingestar(a.ticker, dossier, fuentes, citas=citas, persistir=not a.comparar)
    if a.comparar:
        _comparar(a.ticker, res)
        print("\n(--comparar: NO se persistió nada)")
    else:
        print(f"→ veredicto={res['veredicto']} · ficha={res.get('estado_ficha')}/{res.get('zona')} "
              f"· conflicted={res.get('datos_conflicted')}")
        if res["motivos"]:
            print("  motivos:", "; ".join(res["motivos"][:4]))
        if res.get("pedidos_cerrados"):
            print(f"  cola: {len(res['pedidos_cerrados'])} pedido(s) cerrado(s) (HECHO, goteo)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
