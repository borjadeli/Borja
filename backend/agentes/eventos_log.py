"""Log persistente de eventos del poller v2 (doc 85) — alimenta la vista /eventos del dashboard.

El poller v2 detecta eventos materiales (DURO/REVISION/DILUCION/TRIAGE) + dispara reglas de salida en cada
corrida, pero antes SOLO los imprimía (la vista /eventos leía la tabla `Evento` v1, congelada). Esto los
PERSISTE en un JSONL append-only con dedup por clave — es aditivo, NO toca ninguna decisión ni gasto.
"""
from __future__ import annotations

import json
from pathlib import Path

_PATH = Path(__file__).resolve().parent.parent.parent / "data" / "eventos_v2.jsonl"


def _clave(r: dict) -> str:
    # Un 8-K viejo reaparece en la ventana de 7d en cada corrida horaria → se escribe UNA sola vez (primera detección).
    return f"{r.get('ticker')}|{r.get('tipo')}|{r.get('items')}|{r.get('fecha')}|{r.get('nota','')}"


def leer(*, path: Path | str | None = None, limit: int | None = 200) -> list[dict]:
    """Eventos más recientes primero. `limit=None` devuelve todo (para el dedup del append)."""
    p = Path(path or _PATH)
    if not p.exists():
        return []
    out: list[dict] = []
    for line in p.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            out.append(json.loads(line))
        except json.JSONDecodeError:
            continue
    out.sort(key=lambda r: r.get("ts", ""), reverse=True)
    return out if limit is None else out[:limit]


def registrar(eventos: list[dict], *, path: Path | str | None = None) -> int:
    """Append-only con dedup por (ticker,tipo,items,fecha,nota). Devuelve cuántos NUEVOS escribió."""
    if not eventos:
        return 0
    p = Path(path or _PATH)
    p.parent.mkdir(parents=True, exist_ok=True)
    vistos = {_clave(r) for r in leer(path=p, limit=None)}
    nuevos = 0
    with p.open("a", encoding="utf-8") as f:
        for r in eventos:
            k = _clave(r)
            if k in vistos:
                continue
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
            vistos.add(k)
            nuevos += 1
    return nuevos
