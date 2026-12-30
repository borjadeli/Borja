"""Registro de cada llamada del PM y del Auditor (30-12, devoluciones IA1+IA2: "un hash permite constatar igualdad,
pero no reconstruir un mensaje que nunca se conservó"). Por llamada: hora, modelo, versión y hash del prompt, el
mensaje de usuario COMPLETO, cada llamada a una herramienta con su respuesta (validar_ips, leer_memo), la salida y el
costo. Gzip en `data/corridas/<agente>/<fecha>/`. Best-effort: nunca tumba la decisión.

Lo leen la auditoría y la reconstrucción de corridas (A2); no lo lee ningún agente.
"""
from __future__ import annotations

import gzip
import hashlib
import json
import logging
from datetime import datetime, timezone
from pathlib import Path

_log = logging.getLogger(__name__)
RAIZ = Path(__file__).resolve().parent.parent.parent / "data" / "corridas"


def envolver_manejadores(manejadores: dict, registro: list) -> dict:
    """Mismos handlers, pero cada llamada queda en `registro` (entrada + respuesta)."""
    def _w(nombre, fn):
        def _h(entrada):
            out = fn(entrada)
            registro.append({"tool": nombre, "entrada": entrada, "respuesta": out,
                             "ts": datetime.now(timezone.utc).isoformat(timespec="seconds")})
            return out
        return _h
    return {n: _w(n, f) for n, f in (manejadores or {}).items()}


def guardar(agente: str, *, system: str, user, salida, meta=None, herramientas: list | None = None,
            raiz: Path | None = None) -> Path | None:
    try:
        ahora = datetime.now(timezone.utc)
        texto_user = user if isinstance(user, str) else "\n".join(
            b.get("text", "") for b in (user or []) if isinstance(b, dict))
        reg = {
            "agente": agente, "ts": ahora.isoformat(timespec="seconds"),
            "modelo": getattr(meta, "model", None), "prompt_version": getattr(meta, "prompt_version", None),
            "system_sha256": hashlib.sha256((system or "").encode("utf-8")).hexdigest(),
            "costo_usd": getattr(meta, "cost_usd", None),
            "meta": meta.model_dump(mode="json") if hasattr(meta, "model_dump") else None,
            "user": texto_user, "herramientas": herramientas or [], "salida": salida,
        }
        d = (raiz or RAIZ) / agente / ahora.date().isoformat()
        d.mkdir(parents=True, exist_ok=True)
        h = hashlib.sha256(texto_user.encode("utf-8")).hexdigest()[:8]
        p = d / f"{ahora.strftime('%H%M%S')}_{h}.json.gz"
        with gzip.open(p, "wt", encoding="utf-8") as fh:
            json.dump(reg, fh, ensure_ascii=False, default=str)
        return p
    except Exception:  # noqa: BLE001 — el registro es para auditar; no debe tumbar la decisión
        _log.warning("no pude guardar el registro de la corrida de %s", agente, exc_info=True)
        return None
