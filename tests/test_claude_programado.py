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
