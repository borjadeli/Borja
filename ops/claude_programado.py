"""Corre Claude Code SIN pantalla (`claude -p`) dentro de la MISMA jaula bwrap de la consola embebida, con un prompt
de archivo. Para tareas programadas desde el host (systemd-run / cron) cuando la consola no está abierta: la consola
cierra la sesión a las 4h de inactividad (`CONSOLA_IDLE_SECONDS`) y muere con cada reinicio de borja.service, así
que un "acordate de seguir el lunes" no puede vivir ahí.

    .venv/bin/python -m ops.claude_programado <prompt.md> [--timeout-h 8] [--effort xhigh] [--sin-mail] [--dry-run]
    .venv/bin/python -m ops.claude_programado --prompt-texto "Respondé solo: OK" --timeout-h 0.1    # smoke test

- Jaula: reusa `backend.consola._build_argv` + `_jail_preflight` (fail-closed: jaula pedida y sin bwrap → NO corre).
  La jaula es la barrera real (como en la consola); la allowlist de tools es la segunda capa.
- Auth: la sesión OAuth del usuario (~/.claude.json, cupo del plan). `_build_child_env` scrubbea ANTHROPIC_API_KEY
  → NO gasta la API de BORJA.
- Un solo run a la vez (flock). Log completo (stream-json) en data/logs/claude_programado/; al terminar manda un mail
  con el resultado final si hay SMTP configurado (mailer en dry-run si no).
"""
from __future__ import annotations

import argparse
import fcntl
import json
import os
import pwd
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
LOG_DIR = REPO / "data" / "logs" / "claude_programado"

# Tools que la corrida desatendida puede usar sin preguntar (no hay humano que conteste). La jaula limita el
# filesystem a /opt/BORJA (+ login de claude); el prompt limita QUÉ se hace (sin push, sin tocar código, etc.).
TOOLS_PERMITIDAS = ["Bash", "Read", "Edit", "Write", "WebSearch", "WebFetch", "Agent", "ToolSearch", "SendMessage"]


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
    ap.add_argument("--effort", default="xhigh", choices=["low", "medium", "high", "xhigh", "max"])
    ap.add_argument("--sin-mail", action="store_true")
    ap.add_argument("--dry-run", action="store_true", help="arma el comando y chequea la jaula, NO corre claude")
    a = ap.parse_args(argv)
    if bool(a.prompt_file) == bool(a.prompt_texto):
        ap.error("pasá un prompt_file O --prompt-texto (uno solo)")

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
        return 3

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
    res = resultado_final(log.read_text(encoding="utf-8", errors="replace").splitlines())
    print(f"terminó rc={rc} · {'resultado: ' + str((res or {}).get('result', ''))[:500] if res else 'sin resultado'}")
    if not a.sin_mail:
        _mail(nombre, rc, res, log)
    return rc


if __name__ == "__main__":
    sys.exit(main())
