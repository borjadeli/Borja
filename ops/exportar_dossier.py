"""Exporta un Dossier CACHEADO (deep ya pagado) a un JSON autocontenido — la contraparte de `ingestar_dossier`.

Para qué sirve (doc 101, gate):
  - mandar el dossier + su memo + su veredicto a una IA externa para la corrida turnkey / re-auditoría;
  - re-ingestarlo con `ingestar_dossier` tras tocar el schema (reproceso $0, sin re-pagar el deep);
  - versionar un snapshot del análisis fuera del caché volátil.

    .venv/bin/python -m ops.exportar_dossier <TICKER> [--salida archivo.json] [--memo-aparte archivo.md]

Sin --salida escribe a stdout. --memo-aparte vuelca el memo en prosa a un .md (el JSON igual lo incluye).
El JSON exportado valida contra schemas.Dossier → `ingestar_dossier` lo vuelve a tomar tal cual.
"""
from __future__ import annotations

import argparse
import json
import sys

from backend.agentes.orquestador import CacheDossiers, _CACHE_PATH


def exportar(ticker: str) -> dict | None:
    """Arma el payload exportable del ticker desde el caché. None si no hay dossier cacheado."""
    e = CacheDossiers(_CACHE_PATH).ultimo(ticker)
    if e is None:
        return None
    return {
        "ticker": ticker.upper(),
        "hash": e.hash,
        "fecha": e.fecha.isoformat(),
        "veredicto": e.verif.veredicto if e.verif else None,
        "motivos": list(e.verif.motivos) if e.verif else [],
        "flags_supervivencia": list(e.verif.flags_supervivencia) if e.verif else [],
        # el Dossier completo (incluye `memo` y `memo_incompleto`): valida contra schemas.Dossier → re-ingestable.
        "dossier": e.dossier.model_dump(mode="json"),
    }


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("ticker")
    ap.add_argument("--salida", default=None, help="archivo JSON de salida (default: stdout)")
    ap.add_argument("--memo-aparte", default=None, help="vuelca el memo en prosa a este .md (además del JSON)")
    a = ap.parse_args(argv)

    payload = exportar(a.ticker)
    if payload is None:
        print(f"⚠️  no hay dossier cacheado para {a.ticker.upper()}", file=sys.stderr)
        return 1

    texto = json.dumps(payload, ensure_ascii=False, indent=2)
    if a.salida:
        with open(a.salida, "w", encoding="utf-8") as fh:
            fh.write(texto)
        memo = payload["dossier"].get("memo")
        print(f"→ {a.ticker.upper()} exportado a {a.salida} · veredicto={payload['veredicto']} · "
              f"memo={'sí ('+str(len(memo))+' chars)' if memo else 'no'}")
    else:
        print(texto)

    if a.memo_aparte:
        memo = payload["dossier"].get("memo")
        if memo:
            with open(a.memo_aparte, "w", encoding="utf-8") as fh:
                fh.write(memo)
            print(f"→ memo en prosa a {a.memo_aparte}", file=sys.stderr)
        else:
            print("⚠️  el dossier no tiene memo (deep de un solo turno / legacy)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
