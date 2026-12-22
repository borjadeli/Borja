"""Rehace fichas desde el dossier CACHEADO con el pack y las reglas de HOY — sin deep, $0 de LLM (operador 2026-12-22).

Para las fichas EN_REVISION por un motivo CONCRETO (dato del pack, regla de reconciliación) que se arregla sin
investigar de nuevo. Mismo camino que la ingesta: pack de hoy → Verificador determinista → ficha. Diferencias:
- NO toca el cache de dossiers ni la cola (no es un deep nuevo; el dossier y su fecha de deep quedan iguales).
- Verificación: si el deep vino por goteo y están sus citas nativas (data/goteo/**/<TICKER>*/citas.json), se re-verifica
  con ellas (paridad con la ingesta). Sin citas (deep pago viejo) se REUSA el veredicto cacheado: re-verificar sin las
  citas nativas aflojaría el chequeo literal (P1.2), y eso no se hace en silencio.
- Conserva el historial de la ficha previa y agrega el evento "rehecha_sin_deep".

    .venv/bin/python -m ops.rehacer_fichas                    # EN SECO: todas las EN_REVISION, muestra antes/después
    .venv/bin/python -m ops.rehacer_fichas MTZ SYM            # en seco, solo esas
    .venv/bin/python -m ops.rehacer_fichas --escribir         # escribe (backup previo de data/fichas_v2.json)
"""
from __future__ import annotations

import argparse
import json
import shutil
import sys
import tempfile
from datetime import date, datetime, timezone
from pathlib import Path

_DATA = Path(__file__).resolve().parent.parent / "data"


def citas_goteo(ticker: str, goteo_dir: Path) -> list[dict] | None:
    """Citas nativas del deep por goteo más reciente del ticker (carpetas `cola/<T>-<hash>/` o `<fecha>/<T>/`)."""
    tk = ticker.upper()
    cands = [p for p in goteo_dir.glob("**/citas.json")
             if p.parent.name.upper() == tk or p.parent.name.upper().startswith(tk + "-")]
    if not cands:
        return None
    try:
        return json.loads(max(cands, key=lambda p: p.stat().st_mtime).read_text(encoding="utf-8")) or None
    except (OSError, json.JSONDecodeError):
        return None


def rehacer(ticker: str, *, cache, store, goteo_dir: Path, hoy: date) -> dict:
    """Rehace UNA ficha en `store` (persiste ahí). Devuelve el resumen antes/después."""
    from backend.agentes import data_pack as dp
    from backend.agentes.ficha_store import escribir_ficha_desde_dossier
    from ops.backfill_fichas import _datos_de_pack
    from ops.ingestar_dossier import _fuentes_de, _verificar_contra_pack

    tk = ticker.upper()
    entrada = cache.ultimo(tk)
    if entrada is None:
        return {"ticker": tk, "error": "sin dossier en el cache"}
    previa = store.get(tk)
    antes = _resumen(previa)
    citas = citas_goteo(tk, goteo_dir)
    if citas:
        pack = dp.ensamblar(tk, as_of=hoy)
        verif = _verificar_contra_pack(entrada.dossier, _fuentes_de(entrada.dossier, None), pack, hoy, citas)
        via = f"re-verificado con {len(citas)} citas nativas del goteo"
    else:
        verif = entrada.verif
        via = "veredicto cacheado (sin citas nativas guardadas: no se re-verifica)"
    datos = _datos_de_pack(tk, as_of=hoy) or {}
    f = escribir_ficha_desde_dossier(
        tk, entrada.dossier, verif.veredicto, datos=datos, notas=list(getattr(verif, "notas", []) or []),
        central_sin_verificar=bool(getattr(verif, "central_numerico_sin_verificar", False)),
        ajustes_rechazados=list(getattr(verif, "ajustes_rechazados", None) or []), store=store)
    if f is not None and previa is not None:
        f.nivel = previa.nivel
        # tanda 3 (2026-12-22): un bloqueo MANUAL del operador (motivo "operador …", p.ej. AG1.DE "NO comprar hasta
        # re-deep") sobrevive al rehacer sin deep — si no, la ficha volvía a VIGENTE y quedaba habilitada para entrar.
        manuales = bloqueos_del_operador(previa)
        if manuales:
            f.estado = "EN_REVISION"
            f.datos_conflicted = True
            f.motivos_revision = list(dict.fromkeys(list(f.motivos_revision or []) + manuales))
        f.historial = list(previa.historial or []) + [
            {"fecha": hoy.isoformat(), "evento": "rehecha_sin_deep", "motivo_codigo": "REGLAS_2026-12-22",
             "estado_antes": previa.estado}]
        store.set(f)
        store.guardar()
    return {"ticker": tk, "via": via, "veredicto": verif.veredicto, "antes": antes, "despues": _resumen(f)}


def bloqueos_del_operador(ficha) -> list[str]:
    """Motivos de revisión que puso el OPERADOR a mano (empiezan con "operador"): no los arregla un rehacer."""
    return [m for m in (getattr(ficha, "motivos_revision", None) or [])
            if str(m).strip().lower().startswith("operador")]


def _resumen(f) -> dict | None:
    if f is None:
        return None
    p, lat = getattr(f, "puente", None), getattr(f, "latido", None)
    return {"estado": f.estado, "zona": lat.zona if lat else None,
            "ret": (round(p.retorno_esperado * 100, 1) if p and p.retorno_esperado is not None else None),
            "motivos": list(f.motivos_revision or []), "notas": list(f.notas_verificador or [])}


def main(argv: list[str]) -> int:
    from backend.agentes.ficha_store import StoreFichas
    from backend.agentes.orquestador import CacheDossiers

    ap = argparse.ArgumentParser()
    ap.add_argument("tickers", nargs="*")
    ap.add_argument("--escribir", action="store_true", help="escribe el store real (con backup); sin esto, EN SECO")
    ap.add_argument("--fichas", default=str(_DATA / "fichas_v2.json"))
    ap.add_argument("--cache", default=str(_DATA / "cache_dossiers_v2.json"))
    ap.add_argument("--goteo", default=str(_DATA / "goteo"))
    a = ap.parse_args(argv)

    real = Path(a.fichas)
    hoy = date.today()
    cache = CacheDossiers(Path(a.cache))
    if a.escribir:
        bak = real.with_name(real.name + f".bak_{datetime.now(timezone.utc):%Y%m%d_%H%M%S}_rehacer")
        shutil.copy2(real, bak)
        print(f"backup: {bak}")
        store = StoreFichas(real)
    else:
        tmp = Path(tempfile.mkdtemp()) / "fichas_seco.json"
        shutil.copy2(real, tmp)
        store = StoreFichas(tmp)
        print(f"EN SECO (copia en {tmp}; el store real NO se toca)")
    tickers = [t.upper() for t in a.tickers] or sorted(tk for tk, f in store.todos().items()
                                                       if f.estado == "EN_REVISION")
    for tk in tickers:
        try:
            r = rehacer(tk, cache=cache, store=store, goteo_dir=Path(a.goteo), hoy=hoy)
        except Exception as e:  # noqa: BLE001 — un nombre que falla no frena al resto
            print(f"\n== {tk}: ERROR {type(e).__name__}: {e}")
            continue
        if r.get("error"):
            print(f"\n== {tk}: {r['error']}")
            continue
        an, de = r["antes"] or {}, r["despues"] or {}
        print(f"\n== {tk}  {an.get('estado')}/{an.get('zona')} ({an.get('ret')}%)  →  "
              f"{de.get('estado')}/{de.get('zona')} ({de.get('ret')}%)   [{r['via']}; veredicto {r['veredicto']}]")
        for m in de.get("motivos") or []:
            print(f"   QUEDA: {m}")
        nuevas = [n for n in (de.get("notas") or []) if n not in (an.get("notas") or [])]
        for n in nuevas:
            print(f"   nota: {n[:330]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
