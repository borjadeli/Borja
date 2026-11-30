"""Radar del universo persistente (triangulación núcleo, P1): el barrido de oportunidades ficha-less se computa en la
corrida SEMANAL (red + score, caro de recomputar). El PM DIARIO (--solo-pm, DESPERTAR) lo saltea → antes NO veía
ninguna shortlist. Fix de la IA: persistir el último radar y cargarlo en cada despertar, con su ANTIGÜEDAD a la vista
(no se re-bajan los financials de 142 empresas cada vez). Determinista, $0.
"""
from __future__ import annotations

import json
from dataclasses import asdict, is_dataclass
from datetime import date
from pathlib import Path

_RADAR_PATH = Path(__file__).resolve().parent.parent.parent / "data" / "radar_universo.json"


def guardar_radar(scores, *, hoy: date | None = None, path: Path | str | None = None) -> None:
    """Persiste la lista de FilaScore (o dicts) del radar + la fecha. Best-effort (no tumba la corrida)."""
    p = Path(path or _RADAR_PATH)
    filas = [asdict(s) if is_dataclass(s) else dict(s) for s in (scores or [])]
    try:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps({"as_of": (hoy or date.today()).isoformat(), "filas": filas},
                                ensure_ascii=False, indent=2), encoding="utf-8")
    except Exception:  # noqa: BLE001 — persistir el radar no es crítico
        pass


def cargar_radar(*, path: Path | str | None = None) -> tuple[list, str | None]:
    """Devuelve (lista de FilaScore, as_of) del último radar persistido. ([], None) si no hay."""
    from backend.agentes.oportunidad import FilaScore
    p = Path(path or _RADAR_PATH)
    if not p.exists():
        return [], None
    try:
        d = json.loads(p.read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return [], None
    campos = set(FilaScore.__dataclass_fields__)
    filas = [FilaScore(**{k: v for k, v in f.items() if k in campos}) for f in d.get("filas", [])]
    return filas, d.get("as_of")
