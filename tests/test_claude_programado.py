"""Lanzador de corridas programadas de Claude Code sin pantalla (ops/claude_programado.py)."""
import json

from ops import claude_programado as cp


def test_argv_usa_la_jaula_de_la_consola_y_flags_sin_pantalla(monkeypatch):
    from backend import consola
    monkeypatch.setattr(consola, "_build_argv", lambda bin_, cwd: ["/usr/bin/bwrap", "--unshare-all", bin_])
    monkeypatch.setattr(consola, "_claude_bin", lambda: "/x/claude")
    argv = cp.construir_argv("hacé X", effort="xhigh")
    assert argv[:3] == ["/usr/bin/bwrap", "--unshare-all", "/x/claude"]       # la jaula envuelve a claude
    assert argv[argv.index("-p") + 1] == "hacé X"
    assert argv[argv.index("--permission-mode") + 1] == "acceptEdits"
    assert argv[argv.index("--effort") + 1] == "xhigh"
    assert argv[argv.index("--model") + 1] == "claude-opus-5-5"              # no el alias "opus" (→ 4.8 en la jaula)
    assert "Bash" in argv and "WebFetch" in argv


def test_resultado_final_toma_el_ultimo_evento_result():
    lineas = ["ruido no json",
              json.dumps({"type": "assistant", "message": {}}),
              json.dumps({"type": "result", "result": "listo", "num_turns": 7, "is_error": False}),
              ""]
    assert cp.resultado_final(lineas)["result"] == "listo"
    assert cp.resultado_final(["nada"]) is None


def test_no_corre_si_la_jaula_falla(monkeypatch, capsys):
    from backend import consola
    monkeypatch.setattr(consola, "_jail_preflight", lambda: "no hay bwrap")
    assert cp.main(["--prompt-texto", "hola", "--dry-run"]) == 2
    assert "NO corro" in capsys.readouterr().err


def test_dry_run_no_lanza_nada(monkeypatch, capsys):
    from backend import consola
    monkeypatch.setattr(consola, "_jail_preflight", lambda: None)
    monkeypatch.setattr(consola, "_build_argv", lambda bin_, cwd: ["bwrap", bin_])
    monkeypatch.setattr(cp.subprocess, "run", lambda *a, **k: (_ for _ in ()).throw(AssertionError("no debía correr")))
    assert cp.main(["--prompt-texto", "hola", "--dry-run"]) == 0
    out = json.loads(capsys.readouterr().out)
    assert "<prompt>" in out["argv"] and "hola" not in out["argv"]


# ── Agenda disparada por el scheduler de BORJA ────────────────────────────────────────────────────────────────
from datetime import datetime, timedelta, timezone

import pytest


@pytest.fixture
def agenda_tmp(tmp_path, monkeypatch):
    prompts = tmp_path / "ops" / "prompts_programados"
    prompts.mkdir(parents=True)
    (prompts / "tarea.md").write_text("hacé X")
    monkeypatch.setattr(cp, "REPO", tmp_path)
    monkeypatch.setattr(cp, "PROMPTS_DIR", prompts)
    monkeypatch.setattr(cp, "AGENDA_DIR", tmp_path / "data" / "claude_programado")
    monkeypatch.setattr(cp, "LOG_DIR", tmp_path / "data" / "logs" / "claude_programado")
    return tmp_path


T0 = datetime(2026, 12, 21, 0, 25, tzinfo=timezone.utc)


def test_agendar_solo_acepta_prompts_versionados(agenda_tmp):
    e = cp.agendar("ops/prompts_programados/tarea.md", T0)
    assert e["estado"] == "pendiente" and e["id"] == "tarea" and e["cuando"].startswith("2026-12-21T00:25")
    with pytest.raises(ValueError):                          # mismo id activo → no duplica
        cp.agendar("ops/prompts_programados/tarea.md", T0)
    (agenda_tmp / "otro.md").write_text("x")
    with pytest.raises(ValueError):                          # fuera de ops/prompts_programados/ → no
        cp.agendar("otro.md", T0, id_="otro")


def test_tick_lanza_lo_vencido_de_a_una_y_deja_latido(agenda_tmp):
    cp.agendar("ops/prompts_programados/tarea.md", T0, id_="a")
    cp.agendar("ops/prompts_programados/tarea.md", T0 + timedelta(hours=6), id_="b")
    lanzadas = []
    lanzar = lambda e: lanzadas.append(e["id"]) or 4242

    r = cp.revisar_agenda(T0 - timedelta(minutes=10), lanzar)       # antes de hora: nada
    assert r["lanzado"] is None and lanzadas == [] and r["pendientes"] == 2
    r = cp.revisar_agenda(T0 + timedelta(minutes=5), lanzar)        # vence "a": se lanza, "b" espera
    assert r["lanzado"] == "a" and lanzadas == ["a"]
    a = next(e for e in cp.cargar_agenda() if e["id"] == "a")
    assert a["estado"] == "lanzado" and a["pid"] == 4242
    r = cp.revisar_agenda(T0 + timedelta(minutes=15), lanzar)       # "a" ya lanzada: no se relanza
    assert lanzadas == ["a"]
    lat = json.loads((cp.AGENDA_DIR / "latido.json").read_text())
    assert lat["ts"].startswith("2026-12-21T00:40") and lat["pendientes"] == 1


def test_tick_no_lanza_si_hay_corrida_en_curso(agenda_tmp, monkeypatch):
    cp.agendar("ops/prompts_programados/tarea.md", T0)
    monkeypatch.setattr(cp, "_corrida_en_curso", lambda: True)
    r = cp.revisar_agenda(T0 + timedelta(minutes=5), lambda e: pytest.fail("no debía lanzar"))
    assert r["ocupado"] and cp.cargar_agenda()[0]["estado"] == "pendiente"      # reintenta en el próximo tick


def test_tick_no_lanza_lo_vencido_hace_mas_de_72h(agenda_tmp):
    cp.agendar("ops/prompts_programados/tarea.md", T0)
    r = cp.revisar_agenda(T0 + timedelta(hours=73), lambda e: pytest.fail("no debía lanzar"))
    assert r["vencidos"] == ["tarea"] and cp.cargar_agenda()[0]["estado"] == "vencido"


def test_cancelar_y_cierre_de_la_entrada(agenda_tmp):
    cp.agendar("ops/prompts_programados/tarea.md", T0)
    assert cp.main(["--cancelar", "tarea"]) == 0
    assert cp.cargar_agenda()[0]["estado"] == "cancelado"
    cp.revisar_agenda(T0 + timedelta(minutes=5), lambda e: pytest.fail("cancelada: no se lanza"))
    cp._actualizar("tarea", estado="ok", rc=0)
    assert cp.cargar_agenda()[0]["rc"] == 0


def test_argv_prohibe_git_push(monkeypatch):
    from backend import consola
    monkeypatch.setattr(consola, "_build_argv", lambda bin_, cwd: ["bwrap", bin_])
    argv = cp.construir_argv("x", effort="high")
    assert argv[argv.index("--disallowedTools") + 1] == "Bash(git push:*)"


def test_scheduler_registra_el_tick_de_la_agenda(monkeypatch):
    from apscheduler.schedulers.background import BackgroundScheduler
    from backend import scheduler
    monkeypatch.setattr(scheduler, "_jobs_registered", False)        # register_jobs lo pisa: que no quede sucio
    s = BackgroundScheduler()
    scheduler.register_jobs(s)
    job = s.get_job("claude_agenda")
    assert job is not None and "*/10" in str(job.trigger)


def test_lanzamiento_desacoplado_no_bloquea_al_scheduler(agenda_tmp, monkeypatch):
    capt = {}

    class FakeProc:
        pid = 777
        def wait(self):
            return 0

    def fake_popen(cmd, **kw):
        capt.update(cmd=cmd, **kw)
        return FakeProc()
    monkeypatch.setattr(cp.subprocess, "Popen", fake_popen)
    e = cp.agendar("ops/prompts_programados/tarea.md", T0, timeout_h=10, effort="xhigh")
    assert cp._lanzar_desacoplado(e) == 777
    assert capt["start_new_session"] is True                       # sobrevive al tick, no al reinicio del servicio
    cmd = capt["cmd"]
    assert cmd[1:4] == ["-m", "ops.claude_programado", "ops/prompts_programados/tarea.md"]
    assert cmd[cmd.index("--agenda-id") + 1] == "tarea" and cmd[cmd.index("--timeout-h") + 1] == "10"


def test_effort_por_defecto_es_high(agenda_tmp):
    """Política del Analista/PM (A/B 2026-12-18): high. xhigh duplica tokens sin cambiar decisiones y en el plan
    flat quema la ventana de 5h el doble de rápido → solo a pedido explícito."""
    assert cp.EFFORT_DEFAULT == "high"                                  # default del CLI (--effort) y del tick
    assert cp.agendar("ops/prompts_programados/tarea.md", T0)["effort"] == "high"


# ---- caso real 2026-12-21: reiniciar borja.service mata el goteo lanzado (systemd corta todo el cgroup) ----

def _cola_con_pendientes(monkeypatch, n=3):
    import backend.agentes.research_queue as rq

    class _Q:
        def pendientes(self):
            return list(range(n))
    monkeypatch.setattr(rq, "ResearchQueue", _Q)


def test_goteo_muerto_por_reinicio_se_marca_interrumpido_y_se_reagenda(agenda_tmp, monkeypatch):
    from backend.agentes.goteo import PROMPT_GOTEO
    (agenda_tmp / PROMPT_GOTEO).write_text("goteo")
    _cola_con_pendientes(monkeypatch)
    cp.agendar(PROMPT_GOTEO, T0, id_="goteo_cola_viejo")
    assert cp.revisar_agenda(T0 + timedelta(minutes=1), lambda e: 999)["lanzado"] == "goteo_cola_viejo"
    # dentro de la gracia de arranque no se toca (el proceso puede no haber tomado el lock todavía)
    cp.revisar_agenda(T0 + timedelta(minutes=4), lambda e: pytest.fail("no relanza"))
    assert cp.cargar_agenda()[0]["estado"] == "lanzado"
    # el host se reinició: nadie tiene el lock → interrumpido + goteo nuevo agendado (antes: 'lanzado' para siempre
    # y agendar_goteo no volvía a agendar nunca)
    r = cp.revisar_agenda(T0 + timedelta(minutes=20), lambda e: pytest.fail("se lanza en el tick siguiente"))
    ag = {e["id"]: e for e in cp.cargar_agenda()}
    assert ag["goteo_cola_viejo"]["estado"] == "interrumpido" and r["interrumpidos"] == ["goteo_cola_viejo"]
    nuevo = r["goteo_reagendado"]
    assert nuevo and ag[nuevo]["estado"] == "pendiente"
    # y el tick siguiente lo lanza
    assert cp.revisar_agenda(T0 + timedelta(minutes=30), lambda e: 1001)["lanzado"] == nuevo


def test_corrida_viva_con_el_lock_no_se_toca(agenda_tmp, monkeypatch):
    import fcntl
    from backend.agentes.goteo import PROMPT_GOTEO
    (agenda_tmp / PROMPT_GOTEO).write_text("goteo")
    _cola_con_pendientes(monkeypatch)
    cp.agendar(PROMPT_GOTEO, T0, id_="goteo_cola_vivo")
    cp.revisar_agenda(T0 + timedelta(minutes=1), lambda e: 999)
    cp.LOG_DIR.mkdir(parents=True, exist_ok=True)
    with open(cp.LOG_DIR / ".lock", "w") as fh:            # la corrida real tiene el flock (lo toma main al arrancar)
        fcntl.flock(fh, fcntl.LOCK_EX | fcntl.LOCK_NB)
        r = cp.revisar_agenda(T0 + timedelta(hours=3), lambda e: pytest.fail("no relanza"))
    assert cp.cargar_agenda()[0]["estado"] == "lanzado" and "interrumpidos" not in r and len(cp.cargar_agenda()) == 1


def test_otra_corrida_muerta_no_agenda_goteo(agenda_tmp, monkeypatch):
    _cola_con_pendientes(monkeypatch)
    cp.agendar("ops/prompts_programados/tarea.md", T0, id_="tarea")
    cp.revisar_agenda(T0 + timedelta(minutes=1), lambda e: 999)
    r = cp.revisar_agenda(T0 + timedelta(minutes=20), lambda e: pytest.fail("no relanza"))
    assert r["interrumpidos"] == ["tarea"] and "goteo_reagendado" not in r and len(cp.cargar_agenda()) == 1


def test_scheduler_registra_el_discovery_semanal(monkeypatch):
    # operador 24-12: el discovery corre solo, una vez por semana (sábado 9:00 ET)
    from apscheduler.schedulers.background import BackgroundScheduler
    from backend import scheduler
    monkeypatch.setattr(scheduler, "_jobs_registered", False)
    s = BackgroundScheduler()
    scheduler.register_jobs(s)
    job = s.get_job("discovery_semanal")
    assert job is not None and "sat" in str(job.trigger) and "hour='9'" in str(job.trigger)
