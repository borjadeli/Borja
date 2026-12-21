"""Deeps por GOTEO (decisión del operador 2026-12-21: "todos los deeps por goteo, no por BORJA").

El deep caro (Analista Opus+web) ya NO corre por la API medida de BORJA: lo hace Claude Code en el plan flat
(`ops.claude_programado`, sin pantalla, en la jaula de la consola) siguiendo el MISMO método (system =
`prompts/analista_metodo.md`, user = el input EXACTO del Turno 1 que arma el código de producción) y lo entrega por
`ops.ingestar_dossier` → MISMO Verificador determinista + backfill + caché + ficha que el deep pago. Base: doc 49 (el
valor es Opus investigando agénticamente; da igual API o flat) + el A/B ICHR (el goteo igualó/superó al pago) + el
incidente 2026-12-21 (el deep pago truncaba y perdía resultados; el goteo lee filings completos sin tope de búsquedas).

Qué cambia en el circuito (todo lo demás queda igual — la cola sigue siendo la entrada única de deeps):
- `ciclo_diario`: en vez de DRENAR la cola con deeps pagos, AGENDA una corrida de goteo (`agendar_goteo`).
- comité semanal: los nombres que el triage manda a research se ENCOLAN (no se analizan con la API).
- `ops.ingestar_dossier` (real): cierra los pedidos de ese ticker en la cola (HECHO, modo goteo).
- El PM se despierta tras el goteo con el MISMO criterio del ciclo (deep → COMPRA) + si el nombre es tenencia.

Interruptor: `deeps_via` en config/ips.yaml (`goteo` | `api`). Default `goteo`."""
from __future__ import annotations

import json
import logging
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

_log = logging.getLogger("agentes.goteo")

REPO = Path(__file__).resolve().parent.parent.parent
GOTEO_COLA_DIR = REPO / "data" / "goteo" / "cola"
PROMPT_GOTEO = "ops/prompts_programados/goteo_cola.md"
MAX_POR_CORRIDA = 3      # ~19 min por deep en effort high; la ventana de 5h del plan da ~1h de trabajo útil


def deeps_via(cfg: dict | None = None) -> str:
    """`goteo` (default) o `api`. Lee config/ips.yaml si no se pasa cfg. Ilegible → `goteo` (no gastar API)."""
    if cfg is None:
        try:
            from backend.agentes.ips import IPS
            cfg = IPS.cargar().cfg
        except Exception:  # noqa: BLE001
            cfg = {}
    v = str((cfg or {}).get("deeps_via", "goteo") or "goteo").strip().lower()
    return v if v in ("goteo", "api") else "goteo"


# --------------------------------------------------------------------------- selección (determinista)


def seleccionar(queue, fichas: dict, *, max_n: int = MAX_POR_CORRIDA) -> list:
    """Cierra a $0 los pedidos ya cubiertos por un deep POSTERIOR (misma regla que el drenaje) y devuelve los
    próximos `max_n` PENDIENTE por prioridad (P0 primero, FIFO). Un ticker aparece una sola vez (la cola ya
    deduplica pedidos activos por ticker)."""
    from ops.drenar_cola import cubierto_por_deep_posterior
    elegidos = []
    for req in queue.pendientes():
        motivo = cubierto_por_deep_posterior(req, fichas)
        if motivo:
            queue.marcar(req.id, "HECHO", costo_usd=0.0, resultado={"cubierto_por": motivo})
            continue
        if len(elegidos) < max_n:
            elegidos.append(req)
    return elegidos


def carpeta_de(req) -> Path:
    """Una carpeta por PEDIDO (ticker + id) → una corrida cortada por el límite de uso RETOMA en el mismo lugar."""
    return GOTEO_COLA_DIR / f"{str(req.ticker).upper()}-{req.id}"


def capturar_input_t1(ticker: str, *, hoy: date | None = None) -> tuple[str, str]:
    """(system, user) EXACTOS del Turno 1 del Analista para `ticker`, armados por el código de producción
    (`Analista.analizar_profundo`) SIN llamar al LLM: un agente falso intercepta `investigar` y corta."""
    from backend.agentes import data_pack as dp
    from backend.agentes.analista import Analista

    class _Capturado(Exception):
        pass

    class _AgenteCaptura:
        nombre, prompt_version, model = "analista", "captura-goteo", "claude-opus-5-5"
        capturado: dict = {}

        def investigar(self, *, system, user, tools, max_tokens):  # noqa: ARG002 — firma del Agente real
            self.capturado = {"system": system, "user": user}
            raise _Capturado()

    try:
        from ops.correr_semana_v2 import _contexto_mapa_fn
        ctx = _contexto_mapa_fn(ticker)
    except Exception:  # noqa: BLE001 — sin mapa igual se arma (el deep pago usa el mismo fallback)
        ctx = ""
    ag = _AgenteCaptura()
    pack = dp.ensamblar(ticker, as_of=hoy or date.today())
    try:
        Analista(ag).analizar_profundo(ticker, data_pack=pack, contexto_cuello=ctx, memo_macro="")
    except _Capturado:
        pass
    if not ag.capturado:
        raise RuntimeError(f"no pude capturar el input del Turno 1 de {ticker}")
    return ag.capturado["system"], ag.capturado["user"]


def preparar(req, *, hoy: date | None = None, capturar=capturar_input_t1) -> dict:
    """Deja lista la carpeta del pedido: `input_t1.md` (user exacto del Turno 1) + `schema_dossier.json` (schema del
    tool emitir_dossier) + `_pedido.json` (contabilidad: id/origen/prioridad; SIN el motivo — el pedido es CIEGO,
    igual que el deep pago: el Analista no recibe la hipótesis del PM). RETOMABLE: no pisa nada que ya exista."""
    from backend.agentes.analista import EMITIR_DOSSIER_TOOL
    d = carpeta_de(req)
    d.mkdir(parents=True, exist_ok=True)
    if not (d / "input_t1.md").exists():
        _system, user = capturar(req.ticker, hoy=hoy)
        (d / "input_t1.md").write_text(user, encoding="utf-8")
    if not (d / "schema_dossier.json").exists():
        (d / "schema_dossier.json").write_text(json.dumps(EMITIR_DOSSIER_TOOL["input_schema"], ensure_ascii=False,
                                                          indent=2), encoding="utf-8")
    if not (d / "_pedido.json").exists():
        (d / "_pedido.json").write_text(json.dumps({"req_id": req.id, "ticker": str(req.ticker).upper(),
                                                    "origen": list(req.origen), "prioridad": req.prioridad,
                                                    "creado": req.creado}, ensure_ascii=False, indent=2),
                                        encoding="utf-8")
    hechos = {n: (d / n).exists() for n in ("memo.md", "citas.json", "dossier.json", "_comparar.txt", "_ingesta.txt")}
    try:
        dir_txt = str(d.relative_to(REPO))
    except ValueError:                    # carpeta fuera del repo (tests / override) → ruta absoluta
        dir_txt = str(d)
    return {"ticker": str(req.ticker).upper(), "req_id": req.id, "dir": dir_txt,
            "extranjera": ("." in str(req.ticker)) or str(req.ticker)[:1].isdigit(), "progreso": hechos}


# --------------------------------------------------------------------------- cierre (lo llama la ingesta real)


def cerrar_pedidos(queue, ticker: str, resultado: dict) -> list[str]:
    """Marca HECHO (costo API $0, modo goteo) todo pedido PENDIENTE/CORRIENDO del ticker. Devuelve los ids."""
    tk = ticker.upper()
    ids = [r.id for r in queue._reqs if r.ticker == tk and r.estado in ("PENDIENTE", "CORRIENDO")]
    for rid in ids:
        queue.marcar(rid, "HECHO", costo_usd=0.0, resultado={**resultado, "modo": "goteo"})
    return ids


# --------------------------------------------------------------------------- despertar del PM tras el goteo


def razones_despertar_goteo(tickers: list[str], fichas: dict, tenencias: set[str]) -> list[str]:
    """Mismo criterio que el ciclo diario (`ciclo.razones_despertar`: deep terminado en COMPRA) + el deep de una
    TENENCIA (su tesis se refrescó: el PM debe re-decidir con la ficha nueva)."""
    r: list[str] = []
    for tk in dict.fromkeys(t.upper() for t in tickers):
        f = fichas.get(tk)
        if f is None:
            continue
        zona = f.latido.zona if getattr(f, "latido", None) else None
        if tk in tenencias:
            r.append(f"deep goteo de la tenencia {tk} → {f.estado}/{zona}")
        elif f.estado == "VIGENTE" and zona == "COMPRA":
            r.append(f"deep goteo de {tk} → COMPRA")
    return r


# --------------------------------------------------------------------------- agenda (lo llaman ciclo y comité)


def agendar_goteo(queue=None, *, ahora: datetime | None = None, agendar_fn=None) -> str | None:
    """Si hay pedidos PENDIENTE en la cola, agenda UNA corrida de goteo para ya (el tick de `claude_agenda`, cada
    10', la lanza). Una por día (id `goteo_cola_<fecha>`); si ya hay una activa, no duplica. Devuelve el id o None."""
    from backend.agentes.research_queue import ResearchQueue
    q = queue or ResearchQueue()
    if not q.pendientes():
        return None
    ahora = ahora or datetime.now(timezone.utc)
    if agendar_fn is None:
        from ops.claude_programado import agendar as agendar_fn
    id_ = f"goteo_cola_{ahora.date().isoformat()}"
    try:
        agendar_fn(PROMPT_GOTEO, ahora + timedelta(minutes=1), id_=id_)
    except ValueError as e:                     # ya hay una activa con ese id → no duplicar
        _log.info("goteo ya agendado (%s): %s", id_, e)
        return None
    return id_
