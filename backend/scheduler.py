"""APScheduler — jobs automáticos del núcleo nuevo en paper (+ backup de infra).

Requisitos:
- **1 thread worker** para evitar lock contention en SQLite.
- Timezone: America/New_York (para respetar horario de mercado).

Schedule vigente (tras DESTETE v2 Fase 1, 2026-10-26 — el paper v3 quedó CONGELADO):
- Backup SQLite:       cron 4:00 UTC
- paper_snapshot:      cron L-V 16:45 ET (MtM + equity del libro congelado, $0)
- paper_mtm_intraday:  cron L-V 9-16h :00/:30 (MtM en vivo del libro congelado, $0)
- claude_agenda:       cada 10' UTC — lanza desacoplado las corridas de Claude Code sin pantalla agendadas en
                       data/claude_programado/agenda.json (ops.claude_programado; usa el plan, $0 API de BORJA)

DESACTIVADOS en Fase 1 (reaparecen con el comité PM-IA en Fase 4): paper_ciclo (operaba el
libro v3), paper_reextraccion y paper_pm (gasto LLM recurrente del v3). Ver init_docs/52 §7.
"""
from __future__ import annotations

from apscheduler.executors.pool import ThreadPoolExecutor
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger

from backend.utils import get_logger

log = get_logger(__name__)

_scheduler: BackgroundScheduler | None = None
_jobs_registered = False


def get_scheduler() -> BackgroundScheduler:
    global _scheduler
    if _scheduler is None:
        _scheduler = BackgroundScheduler(
            executors={"default": ThreadPoolExecutor(max_workers=1)},
            job_defaults={"coalesce": True, "max_instances": 1, "misfire_grace_time": 300},
            timezone="America/New_York",
        )
    return _scheduler


def register_jobs(scheduler: BackgroundScheduler) -> None:
    """Registra los jobs. Idempotente — si ya están, reemplaza."""
    global _jobs_registered

    # NOTA (destete 2026-09-14): los jobs del SISTEMA VIEJO (research precios/earnings/form4/noticias,
    # dispatcher, script nocturno, evaluador horario, mtm intradía, portfolio_snapshot, revalidación 30d,
    # discovery, reporte semanal — todos backend.agents) se retiraron. El sistema autónomo es ahora el
    # núcleo nuevo en paper (sección de abajo). Queda solo el backup de infra + los jobs del paper.

    # Backup SQLite diario — 4:00 AM UTC (antes del horario mercado)
    from backend.ops.backup import correr_backup
    scheduler.add_job(
        func=_safe_run(correr_backup, "backup_sqlite"),
        trigger=CronTrigger(hour=4, minute=0, timezone="UTC"),
        id="backup_sqlite",
        replace_existing=True,
    )

    # ---- Núcleo nuevo en PAPER ----
    # DESTETE v2 — Fase 1 (2026-10-26): el paper v3 se CONGELA. Quedan solo los jobs $0 que marcan
    # a mercado el libro congelado (snapshot + mtm intradía). Los jobs que GASTAN LLM o cambian el
    # libro quedan DESACTIVADOS hasta el comité PM-IA nuevo (Fase 4):
    #   - paper_ciclo        (operaba el libro v3 por mérito Quality×Asimetría)
    #   - paper_reextraccion (re-extraía hechos con LLM, ~$3.5/corrida)
    #   - paper_pm           (canal de juicio v3: Opus+web sobre TODO el universo, dom 19:30 — el gasto recurrente)
    # Ver init_docs/52 §7. ⚠️ Requiere reiniciar borja.service en el HOST para que tome efecto.
    from backend.seleccion.jobs import job_paper_snapshot, job_paper_v2_snapshot

    # Marca a mercado + snapshot de equity — diario L-V tras operar.
    scheduler.add_job(
        func=_safe_run(job_paper_snapshot, "paper_snapshot"),
        trigger=CronTrigger(day_of_week="mon-fri", hour=16, minute=45, timezone="America/New_York"),
        id="paper_snapshot",
        replace_existing=True,
    )
    # NAV FIEL del libro v2 (nx_snapshot) — mismo horario; crea la curva de performance real (Bloque 1).
    scheduler.add_job(
        func=_safe_run(job_paper_v2_snapshot, "paper_v2_snapshot"),
        trigger=CronTrigger(day_of_week="mon-fri", hour=16, minute=45, timezone="America/New_York"),
        id="paper_v2_snapshot",
        replace_existing=True,
    )
    # Mark-to-market INTRADÍA — cada 30 min en horario de mercado, para P&L en vivo.
    scheduler.add_job(
        func=_safe_run(job_paper_snapshot, "paper_mtm_intraday"),
        trigger=CronTrigger(day_of_week="mon-fri", hour="9-16", minute="0,30", timezone="America/New_York"),
        id="paper_mtm_intraday",
        replace_existing=True,
    )
    # paper_reextraccion y paper_pm DESACTIVADOS en DESTETE v2 Fase 1 (ver nota arriba). El gasto LLM
    # recurrente del sistema v3 queda cortado. El comité PM-IA nuevo (Fase 4) reintroduce la extracción
    # (en modo batch) y el juicio (triageado a ~pocos nombres, no todo el universo).

    # ---- PM AUTÓNOMO (doc 85 F1) — el "sistema nervioso", todo $0 LLM ----
    # POLLER de filings: cada hora L-V 9-20h ET (muchos 8-K salen post-cierre). Vigila posiciones+banca,
    # invalida vigencia (EN_REVISION) y MARCA su corrida → el dead-man's-switch del candado (26h → fail-closed).
    from ops.poller import correr as _poller_correr
    scheduler.add_job(
        func=_safe_run(lambda: _poller_correr(dias=7), "poller_filings"),
        trigger=CronTrigger(day_of_week="mon-fri", hour="9-20", minute=5, timezone="America/New_York"),
        id="poller_filings", replace_existing=True,
    )
    # CICLO DIARIO (doc 85 §9): post-cierre, encadena poller → latido → drenaje de la cola → decide despertar al PM
    # (cambio de zona / deep en COMPRA / regla de salida). Con lock anti-duplicados. Incluye el latido.
    # El ciclo diario dispara el comité SOLO si hay motivo (despertar_pm=True por default; el ledger de
    # presupuesto fail-closed es la guarda de costo). Si no hay motivo, no gasta LLM.
    from ops.ciclo_diario import correr as _ciclo_diario
    scheduler.add_job(
        func=_safe_run(lambda: _ciclo_diario(drenar_presupuesto=6.0), "ciclo_diario"),
        trigger=CronTrigger(day_of_week="mon-fri", hour=16, minute=50, timezone="America/New_York"),
        id="ciclo_diario", replace_existing=True,
    )
    # COMITÉ SEMANAL (doc 85 §3): la revisión completa del PM aunque no haya alertas. Domingo 18:00 ET (antes de
    # la semana). Es la corrida que re-evalúa la cartera como un todo. GASTA LLM (acotado por el presupuesto).
    from backend.agentes.disparar_comite import disparar_comite
    scheduler.add_job(
        func=_safe_run(lambda: disparar_comite(universo=True, contratos=True), "comite_semanal"),
        trigger=CronTrigger(day_of_week="sun", hour=18, minute=0, timezone="America/New_York"),
        id="comite_semanal", replace_existing=True,
    )
    # DIGEST SEMANAL (r11 P1-3/P2-6): lunes 8:00 ET — arma el estado + decisiones + carteras sombra, lo persiste
    # en data/digests/ y lo mail-ea (dry-run si no hay SMTP). $0 LLM. Para EVALUAR el sistema cada semana.
    from ops.estado_v2 import enviar_digest_semanal
    scheduler.add_job(
        func=_safe_run(enviar_digest_semanal, "digest_semanal"),
        trigger=CronTrigger(day_of_week="mon", hour=8, minute=0, timezone="America/New_York"),
        id="digest_semanal", replace_existing=True,
    )
    # INGESTA RSS DE DISCOVERY (doc 90): baja los Substack del roster, extrae tickers y encola los NUEVOS a research.
    # Diaria 7:00 ET (antes del ciclo y del comité del domingo → los leads llegan frescos). $0 LLM; cursor por fuente.
    scheduler.add_job(
        func=_safe_run(_ingerir_rss_discovery, "ingesta_rss"),
        trigger=CronTrigger(hour=7, minute=0, timezone="America/New_York"),
        id="ingesta_rss", replace_existing=True,
    )

    # AGENDA DE CLAUDE PROGRAMADO: el operador solo tiene la consola (sin shell en el host) y la consola muere a las 4h
    # idle / con cada reinicio → las tareas diferidas de Claude Code ("seguí los deeps el 21/12") las dispara este tick.
    # Lanza DESACOPLADO (Popen) y vuelve en ms: NO ocupa el único worker 8h. Agenda vacía = no hace nada (+ latido).
    from ops.claude_programado import revisar_agenda
    scheduler.add_job(
        func=_safe_run(revisar_agenda, "claude_agenda"),
        trigger=CronTrigger(minute="*/10", timezone="UTC"),
        id="claude_agenda", replace_existing=True,
    )

    # DISCOVERY SEMANAL (operador 24-12: "que corra solo, 1 vez por semana"). Sábado 9:00 ET: busca empresas nuevas
    # en los cuellos del mapa; las que entran al universo van a la cola de deeps (el goteo las analiza en la semana).
    # Subproceso (código fresco, log propio). ~$0,3 por corrida, dentro del presupuesto mensual (fail-closed).
    scheduler.add_job(
        func=_safe_run(_discovery_semanal, "discovery_semanal"),
        trigger=CronTrigger(day_of_week="sat", hour=9, minute=0, timezone="America/New_York"),
        id="discovery_semanal", replace_existing=True,
    )

    _jobs_registered = True
    log.info("scheduler — %d jobs registrados", len(scheduler.get_jobs()))


def _discovery_semanal() -> int:
    import subprocess
    import sys
    from datetime import datetime, timezone
    from pathlib import Path
    raiz = Path(__file__).resolve().parent.parent
    log_path = raiz / "data" / "logs" / f"discovery_{datetime.now(timezone.utc):%Y-%m-%dT%H%MZ}.log"
    log_path.parent.mkdir(parents=True, exist_ok=True)
    with open(log_path, "w") as f:
        r = subprocess.run([sys.executable, "-m", "ops.cola_propuestas", "--explorar"], cwd=raiz,
                           stdout=f, stderr=subprocess.STDOUT, timeout=1800)
    log.info("discovery semanal rc=%s → %s", r.returncode, log_path)
    return r.returncode


def _ingerir_rss_discovery():
    """Ingesta RSS del roster de discovery (doc 90): universo actual + ResearchQueue, encola los leads nuevos. $0."""
    from backend.agentes.ingesta_rss import ingerir_roster
    from backend.agentes.research_queue import ResearchQueue
    from backend.agentes.universo import tickers_universo
    from backend.database import session_scope
    with session_scope() as s:
        universo = {t.upper() for t in tickers_universo(s)}
    resumen = ingerir_roster(universo=universo, encolar_fn=ResearchQueue().encolar)
    log.info("ingesta_rss — %s", {k: v for k, v in resumen.items() if v})
    return resumen


def _safe_run(fn, name: str):
    """Wrapper que loguea excepciones sin matar el scheduler."""
    def wrapper(*args, **kwargs):
        try:
            log.info("scheduler — ejecutando %s", name)
            result = fn(*args, **kwargs)
            log.info("scheduler — %s completado", name)
            return result
        except Exception as e:  # noqa: BLE001
            log.exception("scheduler — %s falló: %s", name, e)
    wrapper.__name__ = f"wrapped_{name}"
    return wrapper


def start() -> dict:
    s = get_scheduler()
    if not _jobs_registered:
        register_jobs(s)
    if not s.running:
        s.start()
        log.info("scheduler — started")
    return status()


def stop() -> dict:
    global _scheduler, _jobs_registered
    if _scheduler and _scheduler.running:
        _scheduler.shutdown(wait=False)
        log.info("scheduler — stopped")
    _scheduler = None
    _jobs_registered = False
    return {"running": False, "jobs": []}


def status() -> dict:
    s = _scheduler
    if s is None:
        return {"running": False, "jobs": []}
    return {
        "running": s.running,
        "jobs": [
            {
                "id": j.id,
                "next_run_time": j.next_run_time.isoformat() if j.next_run_time else None,
                "trigger": str(j.trigger),
            }
            for j in s.get_jobs()
        ],
    }
