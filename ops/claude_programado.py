"""Corre Claude Code SIN pantalla (`claude -p`) dentro de la MISMA jaula bwrap de la consola embebida, con un prompt
de archivo. Para tareas programadas desde el host (systemd-run / cron) cuando la consola no está abierta: la consola
cierra la sesión a las 4h de inactividad (`CONSOLA_IDLE_SECONDS`) y muere con cada reinicio de borja.service, así
que un "acordate de seguir el lunes" no puede vivir ahí.

    .venv/bin/python -m ops.claude_programado <prompt.md> [--timeout-h 8] [--effort high] [--sin-mail] [--dry-run]
    .venv/bin/python -m ops.claude_programado --prompt-texto "Respondé solo: OK" --timeout-h 0.1    # smoke test

- Jaula: reusa `backend.consola._build_argv` + `_jail_preflight` (fail-closed: jaula pedida y sin bwrap → NO corre).
  La jaula es la barrera real (como en la consola); la allowlist de tools es la segunda capa.
- Auth: la sesión OAuth del usuario (~/.claude.json, cupo del plan). `_build_child_env` scrubbea ANTHROPIC_API_KEY
  → NO gasta la API de BORJA.
- Un solo run a la vez (flock). Log completo (stream-json) en data/logs/claude_programado/; al terminar manda un mail
  con el resultado final si hay SMTP configurado (mailer en dry-run si no).

AGENDA (para cuando el operador NO tiene shell en el host, solo la consola): el scheduler de BORJA (que corre en el
host, fuera de la jaula) llama a `revisar_agenda()` cada 10' → lanza DESACOPLADO (no bloquea el único worker del
scheduler) las entradas vencidas de data/claude_programado/agenda.json, de a una (respeta el flock). Cada tick deja
un latido en data/claude_programado/latido.json (así la consola puede verificar que el job está vivo).

    .venv/bin/python -m ops.claude_programado ops/prompts_programados/x.md --agendar 2026-12-21T00:25Z [--id x]
    .venv/bin/python -m ops.claude_programado --agenda            # ver agenda + latido
    .venv/bin/python -m ops.claude_programado --cancelar <id>

Solo se agendan prompts de ops/prompts_programados/ (versionados). Una entrada vencida hace más de 72h no se lanza
(queda "vencido"). Reiniciar borja.service DURANTE una corrida la mata (systemd mata el cgroup del servicio).
"""
from __future__ import annotations

import argparse
import contextlib
import fcntl
import json
import os
import pwd
import subprocess
import sys
import threading
from datetime import datetime, timedelta, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
LOG_DIR = REPO / "data" / "logs" / "claude_programado"
AGENDA_DIR = REPO / "data" / "claude_programado"
PROMPTS_DIR = REPO / "ops" / "prompts_programados"
GRACIA = timedelta(hours=72)
# Una entrada 'lanzado' sin ninguna corrida en curso (el flock libre) pasada esta gracia de arranque = su proceso murió
# (caso real 2026-12-21: reiniciar borja.service mata todo el cgroup, incluido el goteo lanzado por el scheduler).
GRACIA_ARRANQUE = timedelta(minutes=5)

# Tools que la corrida desatendida puede usar sin preguntar (no hay humano que conteste). La jaula limita el
# filesystem a /opt/BORJA (+ login de claude); el prompt limita QUÉ se hace (sin push, sin tocar código, etc.).
TOOLS_PERMITIDAS = ["Bash", "Read", "Edit", "Write", "WebSearch", "WebFetch", "Agent", "ToolSearch", "SendMessage"]
# Tercera capa (además de jaula + prompt): ni una página web con prompt-injection logra un push desatendido.
TOOLS_PROHIBIDAS = ["Bash(git push:*)"]
# Modelo explícito: el alias "opus" de ~/.claude/settings.json resuelve a claude-opus-4-8 en la jaula (visto en los
# smokes del 2026-12-18) → sin esto los deeps desatendidos correrían en 4.8, contra "todo Opus en 5.5".
MODELO = "claude-opus-5-5"
# Effort por defecto = high, la política del Analista/PM (A/B 2026-12-18: xhigh duplicó tokens sin cambiar decisiones).
# En el plan flat xhigh además quema la ventana de 5h el doble de rápido (tanda 2: ~1h de trabajo por ventana).
EFFORT_DEFAULT = "high"


def _asegurar_home() -> None:
    """Bajo systemd-run/cron puede no haber HOME → claude no encuentra su login ni su binario en ~/.local/bin."""
    if not os.environ.get("HOME"):
        os.environ["HOME"] = pwd.getpwuid(os.getuid()).pw_dir


def construir_argv(prompt: str, *, effort: str) -> list[str]:
    """[bwrap ... claude] de la consola + los flags del modo sin pantalla."""
    from backend import consola
    base = consola._build_argv(consola._claude_bin(), str(REPO))
    return base + ["-p", prompt,
                   "--permission-mode", "acceptEdits",
                   "--allowedTools", *TOOLS_PERMITIDAS,
                   "--disallowedTools", *TOOLS_PROHIBIDAS,
                   "--model", MODELO,
                   "--effort", effort,
                   "--output-format", "stream-json", "--verbose"]


def resultado_final(lineas: list[str]) -> dict | None:
    """El último evento `{"type": "result", ...}` del stream-json (texto final, costo, turnos, error)."""
    for ln in reversed(lineas):
        ln = ln.strip()
        if not ln.startswith("{"):
            continue
        try:
            ev = json.loads(ln)
        except json.JSONDecodeError:
            continue
        if ev.get("type") == "result":
            return ev
    return None


# ── Agenda (disparada por el scheduler de BORJA) ─────────────────────────────────────────────────────────────

def _ahora() -> datetime:
    return datetime.now(timezone.utc)


def corte_por_cupo(lineas: list[str]) -> tuple[bool, datetime | None]:
    """¿La corrida se cortó por el límite de uso del plan? + cuándo se renueva. Marcas REALES del stream-json (logs de
    la tanda 2, 2026-12-21): el result trae `api_error: "usage_limit_reached"` (429) y el texto "You've hit your 5-hour
    limit · resets 5:30am (UTC)"; los `rate_limit_event` con status "rejected" traen `resetsAt` (epoch). Un sub-agente
    cortado deja el mismo texto en su notificación. (No se busca "usage limit" suelto: el prompt del goteo lo menciona.)"""
    import re
    cortado, rechazos = False, []                     # (tipo de ventana, resetsAt) de cada evento "rejected"
    for ln in lineas:
        ln = ln.strip()
        if "usage_limit_reached" in ln or "hit your" in ln:
            cortado = True
        if '"rate_limit_event"' in ln and '"rejected"' in ln:
            try:
                info = json.loads(ln).get("rate_limit_info") or {}
            except json.JSONDecodeError:
                continue
            if info.get("status") == "rejected" and info.get("resetsAt"):
                rechazos.append((info.get("rateLimitType") or "", int(info["resetsAt"])))
    reset = None
    if cortado and rechazos:
        cola = "\n".join(lineas[-50:]).lower()
        tipo = "five_hour" if "5-hour" in cola else ("seven_day" if ("weekly" in cola or "7-day" in cola) else None)
        del_tipo = [r for t, r in rechazos if t == tipo]
        # la ventana nombrada en el corte; si no se nombra, la que se renueva ANTES (peor caso: un reintento corto
        # que vuelve a cortarse y trae la hora correcta)
        reset = datetime.fromtimestamp(del_tipo[-1] if del_tipo else min(r for _, r in rechazos), tz=timezone.utc)
    if cortado and reset is None:                     # respaldo: la hora del texto ("resets 5:30am (UTC)")
        texto = "\n".join(lineas[-50:])
        m = re.search(r"resets (\d{1,2})(?::(\d{2}))?\s*(am|pm)\s*\(UTC\)", texto, re.I)
        if m:
            h = int(m.group(1)) % 12 + (12 if m.group(3).lower() == "pm" else 0)
            ahora = _ahora()
            cand = ahora.replace(hour=h, minute=int(m.group(2) or 0), second=0, microsecond=0)
            reset = cand if cand > ahora else cand + timedelta(days=1)
    return cortado, (reset if cortado else None)


def _parse_utc(txt: str) -> datetime:
    """ISO-8601; sin zona → UTC ('2026-12-21T00:25Z', '2026-12-21 00:25', '2026-12-21T00:25:00+00:00')."""
    dt = datetime.fromisoformat(txt.strip().replace("Z", "+00:00"))
    return dt.replace(tzinfo=timezone.utc) if dt.tzinfo is None else dt.astimezone(timezone.utc)


@contextlib.contextmanager
def _lock_agenda():
    AGENDA_DIR.mkdir(parents=True, exist_ok=True)
    with open(AGENDA_DIR / "agenda.lock", "w") as fh:
        fcntl.flock(fh, fcntl.LOCK_EX)
        yield


def cargar_agenda() -> list[dict]:
    f = AGENDA_DIR / "agenda.json"
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else []


def _guardar_agenda(entradas: list[dict]) -> None:
    f = AGENDA_DIR / "agenda.json"
    tmp = f.with_suffix(".tmp")
    tmp.write_text(json.dumps(entradas, ensure_ascii=False, indent=1), encoding="utf-8")
    os.replace(tmp, f)


def _actualizar(id_: str, **campos) -> None:
    with _lock_agenda():
        ag = cargar_agenda()
        for e in ag:
            if e["id"] == id_:
                e.update(campos)
        _guardar_agenda(ag)


def agendar(prompt: str, cuando: datetime, *, id_: str | None = None, timeout_h: float = 8.0,
            effort: str = EFFORT_DEFAULT) -> dict:
    ruta = (REPO / prompt).resolve() if not Path(prompt).is_absolute() else Path(prompt).resolve()
    if ruta.parent != PROMPTS_DIR.resolve() or not ruta.is_file():
        raise ValueError(f"solo se agendan prompts existentes de {PROMPTS_DIR.relative_to(REPO)}/ (no {prompt})")
    entrada = {"id": id_ or ruta.stem, "prompt": str(ruta.relative_to(REPO)),
               "cuando": cuando.astimezone(timezone.utc).isoformat(), "timeout_h": timeout_h, "effort": effort,
               "estado": "pendiente", "creado": _ahora().isoformat()}
    with _lock_agenda():
        ag = cargar_agenda()
        if any(e["id"] == entrada["id"] and e["estado"] in ("pendiente", "lanzado") for e in ag):
            raise ValueError(f"ya hay una entrada activa con id {entrada['id']!r}")
        ag.append(entrada)
        _guardar_agenda(ag)
    return entrada


def _prompt_goteo() -> str:
    from backend.agentes.goteo import PROMPT_GOTEO
    return PROMPT_GOTEO


def _corrida_en_curso() -> bool:
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    with open(LOG_DIR / ".lock", "w") as fh:
        try:
            fcntl.flock(fh, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return True
        fcntl.flock(fh, fcntl.LOCK_UN)
    return False


def _lanzar_desacoplado(e: dict) -> int:
    """Lanza la corrida como proceso aparte y vuelve YA (el scheduler tiene 1 solo worker: no se bloquea 8h)."""
    py = REPO / ".venv" / "bin" / "python"
    cmd = [str(py if py.exists() else sys.executable), "-m", "ops.claude_programado", e["prompt"],
           "--timeout-h", str(e.get("timeout_h", 8.0)), "--effort", e.get("effort", EFFORT_DEFAULT), "--agenda-id", e["id"]]
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    out = open(LOG_DIR / f"{_ahora():%Y-%m-%dT%H%M%SZ}_{e['id']}.lanzador.log", "w")
    proc = subprocess.Popen(cmd, cwd=REPO, stdin=subprocess.DEVNULL, stdout=out, stderr=subprocess.STDOUT,
                            start_new_session=True)
    threading.Thread(target=proc.wait, daemon=True).start()      # cosecha el proceso al terminar (sin zombies)
    return proc.pid


def revisar_agenda(ahora: datetime | None = None, lanzar=None) -> dict:
    """Tick del scheduler: lanza (de a UNA) la entrada pendiente más vieja ya vencida; marca 'vencido' lo que pasó la
    gracia de 72h; si hay una corrida en curso no lanza nada (reintenta en el próximo tick). Deja un latido."""
    ahora = ahora or _ahora()
    lanzar = lanzar or _lanzar_desacoplado
    res: dict = {"lanzado": None, "vencidos": [], "ocupado": False}
    revivir_goteo = False
    with _lock_agenda():
        ag = cargar_agenda()
        # Corrida MUERTA: figura 'lanzado' pero ningún proceso tiene el flock. Antes quedaba así para siempre y, si era
        # el goteo, bloqueaba todo re-agendado (agendar_goteo no duplica si hay uno 'lanzado') → la cola se frenaba
        # sin aviso. Se marca 'interrumpido'; si era el goteo se re-agenda abajo (retoma: el trabajo hecho queda en
        # las carpetas de cada pedido y los pedidos siguen PENDIENTE hasta ingerirse).
        if not _corrida_en_curso():
            for e in ag:
                t0 = e.get("lanzado_at") or e.get("cuando")
                if e["estado"] == "lanzado" and t0 and ahora - _parse_utc(t0) > GRACIA_ARRANQUE:
                    e["estado"] = "interrumpido"
                    res.setdefault("interrumpidos", []).append(e["id"])
                    revivir_goteo = revivir_goteo or e.get("prompt") == _prompt_goteo()
        vencidas = sorted((e for e in ag if e["estado"] == "pendiente" and _parse_utc(e["cuando"]) <= ahora),
                          key=lambda e: e["cuando"])
        for e in vencidas:
            if ahora - _parse_utc(e["cuando"]) > GRACIA:
                e["estado"] = "vencido"
                res["vencidos"].append(e["id"])
        a_lanzar = [e for e in vencidas if e["estado"] == "pendiente"]
        if a_lanzar:
            if _corrida_en_curso():
                res["ocupado"] = True
            else:
                e = a_lanzar[0]
                e.update(estado="lanzado", lanzado_at=ahora.isoformat(), pid=lanzar(e))
                res["lanzado"] = e["id"]
        _guardar_agenda(ag)
        res["pendientes"] = sum(1 for e in ag if e["estado"] == "pendiente")
    if revivir_goteo:                       # fuera del lock de la agenda: agendar() lo toma de nuevo
        try:
            from backend.agentes.goteo import agendar_goteo
            res["goteo_reagendado"] = agendar_goteo(ahora=ahora)
        except Exception as ex:  # noqa: BLE001 — el tick nunca se cae por esto; el ciclo diario lo re-agenda igual
            print(f"aviso: no pude re-agendar el goteo interrumpido ({ex})", file=sys.stderr)
    (AGENDA_DIR / "latido.json").write_text(json.dumps({"ts": ahora.isoformat(), **res}, ensure_ascii=False))
    return res


def _mail(nombre: str, rc: int, res: dict | None, log: Path) -> None:
    try:
        from backend.services.mailer import send_email
        estado = "OK" if rc == 0 and res and not res.get("is_error") else f"FALLÓ (rc={rc})"
        texto = (res or {}).get("result") or "(sin resultado final: ver el log)"
        cuerpo = (f"Corrida programada de Claude Code: {nombre}\nEstado: {estado}\nLog: {log}\n"
                  f"Turnos: {(res or {}).get('num_turns')}\n\n{texto}")
        send_email(f"Claude programado · {nombre} · {estado}", f"<pre>{cuerpo}</pre>", body_text=cuerpo,
                   tag="claude-programado")
    except Exception as e:  # noqa: BLE001 — el aviso nunca tumba la corrida
        print(f"aviso: no se pudo mandar el mail: {e}", file=sys.stderr)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("prompt_file", nargs="?", help="archivo .md con el prompt de la tarea")
    ap.add_argument("--prompt-texto", default=None, help="prompt inline (smoke test) en vez de archivo")
    ap.add_argument("--timeout-h", type=float, default=8.0, help="corte duro de la corrida, en horas")
    ap.add_argument("--effort", default=EFFORT_DEFAULT, choices=["low", "medium", "high", "xhigh", "max"])
    ap.add_argument("--sin-mail", action="store_true")
    ap.add_argument("--dry-run", action="store_true", help="arma el comando y chequea la jaula, NO corre claude")
    ap.add_argument("--agendar", metavar="CUANDO_UTC", default=None,
                    help="NO corre: agenda el prompt para que lo lance el scheduler de BORJA a esa hora (UTC)")
    ap.add_argument("--id", default=None, help="id de la entrada de agenda (default: nombre del prompt)")
    ap.add_argument("--agenda", action="store_true", help="muestra la agenda y el último latido del scheduler")
    ap.add_argument("--cancelar", metavar="ID", default=None, help="cancela una entrada pendiente")
    ap.add_argument("--agenda-id", default=None, help=argparse.SUPPRESS)      # lo pasa el lanzador del scheduler
    a = ap.parse_args(argv)

    if a.agenda:
        lat = AGENDA_DIR / "latido.json"
        print(json.dumps({"agenda": cargar_agenda(),
                          "latido": json.loads(lat.read_text()) if lat.exists() else None},
                         ensure_ascii=False, indent=1))
        return 0
    if a.cancelar:
        if not any(e["id"] == a.cancelar and e["estado"] == "pendiente" for e in cargar_agenda()):
            print(f"no hay entrada pendiente con id {a.cancelar!r}", file=sys.stderr)
            return 1
        _actualizar(a.cancelar, estado="cancelado")
        print(f"cancelada: {a.cancelar}")
        return 0
    if bool(a.prompt_file) == bool(a.prompt_texto):
        ap.error("pasá un prompt_file O --prompt-texto (uno solo)")
    if a.agendar:
        if not a.prompt_file:
            ap.error("--agendar necesita un prompt_file de ops/prompts_programados/")
        e = agendar(a.prompt_file, _parse_utc(a.agendar), id_=a.id, timeout_h=a.timeout_h, effort=a.effort)
        print(json.dumps(e, ensure_ascii=False, indent=1))
        return 0

    _asegurar_home()
    os.chdir(REPO)
    from backend import consola
    falla = consola._jail_preflight()
    if falla:
        print(f"NO corro: {falla}", file=sys.stderr)
        return 2

    prompt = a.prompt_texto or Path(a.prompt_file).read_text(encoding="utf-8")
    nombre = Path(a.prompt_file).stem if a.prompt_file else "smoke"
    cmd = construir_argv(prompt, effort=a.effort)
    if a.dry_run:
        print(json.dumps({"argv": [("<prompt>" if x is prompt else x) for x in cmd], "cwd": str(REPO),
                          "prompt_chars": len(prompt)}, ensure_ascii=False, indent=1))
        return 0

    LOG_DIR.mkdir(parents=True, exist_ok=True)
    lock = open(LOG_DIR / ".lock", "w")
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        print("ya hay una corrida programada en curso → no arranco otra", file=sys.stderr)
        if a.agenda_id:
            _actualizar(a.agenda_id, estado="pendiente")            # carrera con el tick: que reintente después
        return 3

    es_goteo = a.prompt_file is not None and Path(a.prompt_file).stem == Path("ops/prompts_programados/goteo_cola.md").stem
    antes = None
    if es_goteo:
        try:
            from backend.agentes.goteo import pendientes_ids
            antes = pendientes_ids()
        except Exception as e:  # noqa: BLE001 — sin la foto de la cola, la continuación igual decide por cupo/ok
            print(f"aviso: no pude leer la cola antes de correr ({e})", file=sys.stderr)
    log = LOG_DIR / f"{datetime.now(timezone.utc):%Y-%m-%dT%H%M%SZ}_{nombre}.log"
    print(f"corriendo '{nombre}' (timeout {a.timeout_h}h, effort {a.effort}) → log {log}", flush=True)
    rc = 0
    with log.open("w", encoding="utf-8") as fh:
        try:
            rc = subprocess.run(cmd, cwd=REPO, env=consola._build_child_env(), stdout=fh,
                                stderr=subprocess.STDOUT, timeout=a.timeout_h * 3600).returncode
        except subprocess.TimeoutExpired:
            rc = 124
            fh.write(f"\n[claude_programado] TIMEOUT tras {a.timeout_h}h → corrida cortada\n")
    lineas_log = log.read_text(encoding="utf-8", errors="replace").splitlines()
    res = resultado_final(lineas_log)
    print(f"terminó rc={rc} · {'resultado: ' + str((res or {}).get('result', ''))[:500] if res else 'sin resultado'}")
    if a.agenda_id:
        _actualizar(a.agenda_id, estado="ok" if rc == 0 and res and not res.get("is_error") else "fallo",
                    rc=rc, fin_at=_ahora().isoformat(), log=str(log.relative_to(REPO)))
    # RETOMA SOLA: DESPUÉS de cerrar la entrada propia (si no, la corrida en curso figura "lanzada" y el anti-duplicado
    # de agendar_goteo la toma por un goteo activo → nunca re-agendaba; cazado en la revisión del 2026-12-21).
    if es_goteo:                                      # RETOMA SOLA: re-agenda por cupo o sigue con la próxima tanda
        try:
            from backend.agentes.goteo import tras_corrida
            cortado, reset = corte_por_cupo(lineas_log)
            gid, motivo = tras_corrida(ok=(rc == 0 and bool(res) and not res.get("is_error")), corte_cupo=cortado,
                                       reset_at=reset, antes=antes)
            print(f"goteo: {motivo}" + (f" · agendado {gid}" if gid else ""), flush=True)
        except Exception as e:  # noqa: BLE001 — la continuación es best-effort: no rompe el cierre de la corrida
            print(f"aviso: no pude decidir la continuación del goteo ({e})", file=sys.stderr)
    if not a.sin_mail:
        _mail(nombre, rc, res, log)
    return rc


if __name__ == "__main__":
    sys.exit(main())
