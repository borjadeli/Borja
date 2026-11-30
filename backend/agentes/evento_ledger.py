"""Ledger de EVENTOS del universo (Fase 2, triangulación núcleo — monitoreo de eventos).

HOY los eventos se detectan en cada poll y se DESCARTAN (se recalculan la próxima vez). Las 3 IAs + el operador: el
sistema debe tener una COLA PERSISTENTE de eventos — detectar un evento y atenderlo son dos cosas distintas, y un
evento detectado debe generar una obligación persistente hasta que se atienda. Además 7.01/8.01 (guidance/novedad, a
menudo POSITIVA) hoy quedan en TRIAGE y nadie los procesa → se pierden. Acá se registran como LEADS pendientes.

Diseño (determinista, $0 — la capa que EVALÚA materialidad con web/LLM se enchufa después, drenando `pendientes()`):
- Append-only a `data/eventos_universo.jsonl`, con DEDUP por (ticker, accession) o (ticker, tipo, fecha, items).
- Cada evento: ticker, tipo, tier, items, fecha, fuente (accession), estado (PENDIENTE|EVALUADO|DESCARTADO),
  materialidad (None hasta evaluar), consecuencia, y la fecha de registro.
- **Principio del operador:** un lead sin fuente oficial NO se descarta — queda PENDIENTE (la evaluación gradúa la
  confianza, no lo tira). El evento NUNCA ordena una compra: abre una obligación de revisión.
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path

_PATH = Path(__file__).resolve().parent.parent.parent / "data" / "eventos_universo.jsonl"


def _ahora() -> str:
    return datetime.now(timezone.utc).isoformat()


def _clave(ticker: str, accession: str | None, tipo: str, fecha: str | None, items) -> str:
    tk = (ticker or "").upper()
    if accession:
        return f"{tk}|{accession}"
    its = ",".join(sorted(items)) if items else ""
    return f"{tk}|{tipo}|{fecha or ''}|{its}"


@dataclass
class EventoRegistrado:
    clave: str
    ticker: str
    tipo: str
    tier: str
    items: list[str] = field(default_factory=list)
    fecha: str | None = None
    accession: str | None = None
    nota: str = ""
    estado: str = "PENDIENTE"               # PENDIENTE | EVALUADO | DESCARTADO
    material: bool | None = None            # None hasta evaluar (la capa web/LLM); True/False tras evaluar
    consecuencia: str | None = None         # qué abre (revalidar / alerta al PM / nada); NUNCA 'comprar'
    registrado: str = field(default_factory=_ahora)
    evaluado: str | None = None


class EventoLedger:
    def __init__(self, path: Path | str | None = None):
        self.path = Path(path) if path else _PATH
        self._por_clave: dict[str, EventoRegistrado] = {}
        if self.path.exists():
            for ln in self.path.read_text(encoding="utf-8").splitlines():
                ln = ln.strip()
                if not ln:
                    continue
                try:
                    d = json.loads(ln)
                    reg = EventoRegistrado(**d)
                except Exception:  # noqa: BLE001 — una línea corrupta no tumba el ledger
                    continue
                self._por_clave[reg.clave] = reg

    def registrar(self, eventos) -> list[EventoRegistrado]:
        """Agrega los eventos NUEVOS (dedup por clave). Devuelve solo los que se agregaron. Ignora tier IGNORAR."""
        nuevos: list[EventoRegistrado] = []
        for ev in (eventos or []):
            tier = getattr(ev, "tier", None)
            if tier in (None, "IGNORAR"):
                continue
            items = list(getattr(ev, "items", None) or [])
            cl = _clave(ev.ticker, getattr(ev, "accession", None), ev.tipo, getattr(ev, "fecha", None), items)
            if cl in self._por_clave:
                continue
            reg = EventoRegistrado(clave=cl, ticker=ev.ticker.upper(), tipo=ev.tipo, tier=tier, items=items,
                                   fecha=getattr(ev, "fecha", None), accession=getattr(ev, "accession", None),
                                   nota=getattr(ev, "nota", ""))
            self._por_clave[cl] = reg
            nuevos.append(reg)
        if nuevos:
            self._append(nuevos)
        return nuevos

    def pendientes(self, *, ticker: str | None = None) -> list[EventoRegistrado]:
        """Eventos sin evaluar (la cola que drena la capa web/LLM). Opcionalmente filtrado por ticker."""
        tk = ticker.upper() if ticker else None
        return [e for e in self._por_clave.values()
                if e.estado == "PENDIENTE" and (tk is None or e.ticker == tk)]

    def marcar_evaluado(self, clave: str, *, material: bool, consecuencia: str | None = None) -> None:
        e = self._por_clave.get(clave)
        if e is None:
            return
        e.estado = "EVALUADO"
        e.material = bool(material)
        e.consecuencia = consecuencia
        e.evaluado = _ahora()
        self._reescribir()

    def _append(self, regs) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.path.open("a", encoding="utf-8") as fh:
            for r in regs:
                fh.write(json.dumps(r.__dict__, ensure_ascii=False) + "\n")

    def _reescribir(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        tmp = self.path.with_suffix(".tmp")
        with tmp.open("w", encoding="utf-8") as fh:
            for r in self._por_clave.values():
                fh.write(json.dumps(r.__dict__, ensure_ascii=False) + "\n")
        tmp.replace(self.path)
