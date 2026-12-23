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
# RETOMA SOLA (operador 2026-12-21: "se acaban los créditos; a las horas que se renueva, que corran de vuelta sin que
# yo escriba"). El plan corta por ventana de 5h y el corte trae la hora exacta de renovación (`resetsAt`).
CUPO_VENTANA_H = 5       # respaldo si el corte no trae la hora: la ventana del plan
MARGEN_RESET_MIN = 10    # arrancar un poco después de la renovación (no en el borde)
CONTINUAR_MIN = 10       # terminó bien y quedan pedidos → la siguiente tanda arranca a los 10'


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


def no_comprable_fn(*, cfg: dict | None = None, posiciones: set[str] | None = None, mcap_fn=None):
    """ticker → motivo (str) si NO se puede comprar bajo la banda de market cap del IPS, o None. Operador 2026-12-23:
    "si no se puede comprar ni la analicemos" → no se gasta un deep en algo que el IPS después no deja abrir. Las
    POSICIONES quedan exentas (hay que poder revisarlas aunque caigan bajo el piso). Sin dato de market cap → None
    (no se inventa: lo decide el deep / el gate de compra)."""
    from backend.agentes.ips import IPS, fuera_de_banda
    if cfg is None:
        cfg = IPS.cargar().cfg
    if mcap_fn is None:
        from backend.services.market_data import market_cap_usd as mcap_fn
    pos = {t.upper() for t in (posiciones or set())}

    def _motivo(ticker: str) -> str | None:
        tk = ticker.upper()
        if tk in pos:
            return None
        try:
            mc = mcap_fn(tk)
        except Exception:  # noqa: BLE001 — sin feed no se descarta nada
            return None
        if fuera_de_banda(mc, cfg):
            return (f"market cap ${mc/1e6:,.0f}M fuera de la banda del IPS "
                    f"(${float(cfg.get('market_cap_min_usd', 0))/1e6:,.0f}M–${float(cfg.get('market_cap_max_usd', 0))/1e9:,.0f}B) "
                    f"— no comprable, no se analiza")
        return None
    return _motivo


def seleccionar(queue, fichas: dict, *, max_n: int = MAX_POR_CORRIDA, no_comprable=None) -> list:
    """Cierra a $0 los pedidos ya cubiertos por un deep POSTERIOR (misma regla que el drenaje) y devuelve los
    próximos `max_n` PENDIENTE por prioridad (P0 primero, FIFO). Un ticker aparece una sola vez (la cola ya
    deduplica pedidos activos por ticker). `no_comprable` (ticker → motivo|None): un pedido fuera de la banda del
    IPS se DESCARTA sin deep (operador 2026-12-23); None = no se chequea. Antes de elegir, `politica_redeep.depurar`
    DESCARTA los re-deeps sin motivo de cadencia (operador 2026-12-23: "los redeeps ya habíamos dicho que no")."""
    from backend.agentes.politica_redeep import depurar
    from ops.drenar_cola import cubierto_por_deep_posterior
    elegidos = []
    for req in queue.pendientes():          # 1º lo cubierto por un deep posterior (HECHO, no "sin motivo")
        motivo = cubierto_por_deep_posterior(req, fichas)
        if motivo:
            queue.marcar(req.id, "HECHO", costo_usd=0.0, resultado={"cubierto_por": motivo})
    for d in depurar(queue, fichas):
        _log.info("re-deep descartado: %s (%s) — %s", d["ticker"], ",".join(d["origen"]), d["motivo"])
    for req in queue.pendientes():
        if len(elegidos) >= max_n:
            continue
        fuera = no_comprable(req.ticker) if no_comprable is not None else None
        if fuera:
            queue.marcar(req.id, "DESCARTADO", costo_usd=0.0, resultado={"no_comprable": fuera})
            continue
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


_LEDGER = REPO / "data" / "ledger_decisiones_v2.jsonl"


def ultimo_pm(path: Path | None = None) -> datetime | None:
    """Momento de la última corrida del PM (último evento `cartera` del ledger). Lo que se cerró ANTES ya lo vio."""
    p = path or _LEDGER
    if not p.exists():
        return None
    ult = None
    with p.open(encoding="utf-8") as fh:
        for ln in fh:
            if '"cartera"' not in ln:
                continue
            try:
                ev = json.loads(ln)
            except json.JSONDecodeError:
                continue
            if ev.get("tipo") == "cartera" and ev.get("ts"):
                ult = ev["ts"]
    if not ult:
        return None
    t = datetime.fromisoformat(str(ult).replace("Z", "+00:00"))
    return t if t.tzinfo else t.replace(tzinfo=timezone.utc)


def motivos_deeps_recientes(*, fichas: dict, tenencias: set[str], queue=None, ahora: datetime | None = None,
                            horas: int = 72, desde: datetime | None = None) -> list[str]:
    """Motivos de DESPERTAR del PM por los deeps del goteo cerrados en las últimas `horas` — lo usa el CICLO DIARIO.
    Operador (2026-12-21): "no vayamos al PM al final de cada tanda, no tiene sentido" → con la cola encadenando tandas
    (hasta 3 deeps por ventana de 5h) serían ~8 PMs por la API sobre una foto a medio cambiar. El goteo ya NO despierta
    al PM: el ciclo diario (L-V) lo hace UNA vez con todos los deeps nuevos, con el MISMO criterio (ficha VIGENTE en
    COMPRA, o deep de una tenencia) y el estado ACTUAL de la ficha. 72h cubren el fin de semana (el comité del domingo
    corre el PM igual); el anti-repetición de 7 días del ciclo evita re-despertar por el mismo deep."""
    from backend.agentes.research_queue import ResearchQueue
    q = queue or ResearchQueue()
    ahora = ahora or datetime.now(timezone.utc)
    limite = ahora - timedelta(hours=horas)
    if desde is not None:                 # solo lo cerrado DESPUÉS de la última corrida del PM (lo anterior ya lo vio)
        limite = max(limite, desde)
    tks = set()
    for r in q._reqs:
        if r.estado != "HECHO" or not r.terminado or (r.resultado or {}).get("modo") != "goteo":
            continue
        try:
            t = datetime.fromisoformat(str(r.terminado).replace("Z", "+00:00"))
        except ValueError:
            continue
        if (t if t.tzinfo else t.replace(tzinfo=timezone.utc)) >= limite:
            tks.add(r.ticker.upper())
    return razones_despertar_goteo(sorted(tks), fichas, tenencias) if tks else []


def _goteo_activo(agenda: list[dict]) -> dict | None:
    """Una corrida de goteo ya agendada o corriendo (cualquier id) → no se agenda otra."""
    return next((e for e in agenda if e.get("prompt") == PROMPT_GOTEO and e.get("estado") in ("pendiente", "lanzado")),
                None)


def agendar_goteo(queue=None, *, ahora: datetime | None = None, agendar_fn=None, agenda_fn=None,
                  cuando: datetime | None = None, forzar: bool = False) -> str | None:
    """Si hay pedidos PENDIENTE en la cola (o `forzar`: hay fichas EN_REVISION para el mantenimiento del Paso 0),
    agenda UNA corrida de goteo (para ya, o para `cuando`; el tick de `claude_agenda`, cada 10', la lanza). Si ya hay
    una corrida de goteo activa (agendada o corriendo), no duplica. Devuelve el id o None."""
    from backend.agentes.research_queue import ResearchQueue
    q = queue or ResearchQueue()
    if not q.pendientes() and not forzar:
        return None
    ahora = ahora or datetime.now(timezone.utc)
    if agendar_fn is None:
        from ops.claude_programado import agendar as agendar_fn
    if agenda_fn is None:
        from ops.claude_programado import cargar_agenda as agenda_fn
    try:
        activo = _goteo_activo(agenda_fn() or [])
    except Exception:  # noqa: BLE001 — sin agenda legible, el id único + el ValueError de agendar evitan duplicar
        activo = None
    if activo is not None:
        _log.info("goteo ya agendado/corriendo (%s) → no duplico", activo.get("id"))
        return None
    cuando = cuando or (ahora + timedelta(minutes=1))
    id_ = f"goteo_cola_{cuando.astimezone(timezone.utc):%Y-%m-%dT%H%MZ}"
    try:
        agendar_fn(PROMPT_GOTEO, cuando, id_=id_)
    except ValueError as e:                     # ya hay una activa con ese id → no duplicar
        _log.info("goteo ya agendado (%s): %s", id_, e)
        return None
    return id_


def pendientes_ids(queue=None) -> set[str]:
    from backend.agentes.research_queue import ResearchQueue
    return {r.id for r in (queue or ResearchQueue()).pendientes()}


def tras_corrida(*, ok: bool, corte_cupo: bool, reset_at: datetime | None, antes: set[str] | None,
                 queue=None, ahora: datetime | None = None, agendar_fn=None, agenda_fn=None) -> tuple[str | None, str]:
    """Después de cada corrida de goteo: ¿hay que seguir solo? Devuelve (id agendado | None, motivo).
    - Cola vacía → nada.
    - CORTE DE CUPO → re-agenda para cuando se renueva (`reset_at` + margen; sin hora → ventana de 5h). Lo que quedó a
      medias está en su carpeta y el pedido sigue PENDIENTE: la corrida nueva lo completa.
    - Terminó bien y quedan pedidos (la corrida hace hasta 3) → la siguiente tanda en 10', SOLO si hubo avance (algún
      pedido se cerró): si nada avanzó, seguir sería un loop (un ticker que siempre falla) → espera al ciclo diario.
    - Falló por otra cosa (timeout, error) → no se reintenta solo (espera al ciclo diario): no loopear sobre un bug."""
    from backend.agentes.research_queue import ResearchQueue
    q = queue or ResearchQueue()
    ahora = ahora or datetime.now(timezone.utc)
    quedan = pendientes_ids(q)
    if not quedan:
        return None, "cola vacía"
    kw = {"queue": q, "ahora": ahora, "agendar_fn": agendar_fn, "agenda_fn": agenda_fn}
    if corte_cupo:
        cuando = (reset_at or (ahora + timedelta(hours=CUPO_VENTANA_H))) + timedelta(minutes=MARGEN_RESET_MIN)
        cuando = max(cuando, ahora + timedelta(minutes=1))
        gid = agendar_goteo(cuando=cuando, **kw)
        return gid, (f"corte de cupo → retoma {cuando:%Y-%m-%d %H:%M} UTC "
                     f"({'renovación informada' if reset_at else 'sin hora: ventana de 5h'}); {len(quedan)} pendiente(s)")
    if not ok:
        return None, "la corrida falló (no por cupo) → no se reintenta sola; la retoma el ciclo diario"
    if antes is not None and not (antes - quedan):
        return None, "terminó sin cerrar ningún pedido → no sigo (evita loop); la retoma el ciclo diario"
    gid = agendar_goteo(cuando=ahora + timedelta(minutes=CONTINUAR_MIN), **kw)
    return gid, f"quedan {len(quedan)} pedido(s) → siguiente tanda en {CONTINUAR_MIN}'"
