"""Jaula bwrap de la consola (backend/consola._build_argv): qué paths del ejecutable `claude` se montan."""
import os

from backend import consola


def _ro_binds(argv: list[str]) -> list[str]:
    return [argv[i + 1] for i, a in enumerate(argv) if a == "--ro-bind-try"]


def _jail(monkeypatch, tmp_path):
    monkeypatch.delenv("CONSOLA_JAIL", raising=False)
    monkeypatch.delenv("CONSOLA_JAIL_RO", raising=False)
    monkeypatch.delenv("CONSOLA_JAIL_RW", raising=False)
    monkeypatch.setenv("CONSOLA_JAIL_ROOT", str(tmp_path / "repo"))
    monkeypatch.setenv("CONSOLA_HOME", str(tmp_path / "home"))
    monkeypatch.setenv("BWRAP_BIN", "/usr/bin/bwrap")


def test_claude_bajo_usr_no_se_remonta(monkeypatch, tmp_path):
    """bwrap ≥0.12 aborta con "Can't mount on symlink destination" si se monta sobre /usr/bin/claude (symlink
    npm global, ya visible por el --ro-bind de /usr). Lo que cuelga de /usr no se vuelve a montar."""
    _jail(monkeypatch, tmp_path)
    monkeypatch.setattr(os.path, "realpath",
                        lambda p: "/usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe"
                        if p == "/usr/bin/claude" else p)
    argv = consola._build_argv("/usr/bin/claude", str(tmp_path / "repo"))
    binds = _ro_binds(argv)
    assert not any(b.startswith("/usr/") for b in binds)
    assert argv[argv.index("--ro-bind") + 1] == "/usr"                  # sigue visible por el bind de /usr
    assert argv[-1] == "/usr/bin/claude"


def test_claude_en_el_home_si_se_monta(monkeypatch, tmp_path):
    """Install nativo (~/.local/bin/claude → ~/.local/share/claude/versions/X): fuera de los árboles montados →
    se exponen el path invocado, el destino real y su dir de instalación (como antes)."""
    _jail(monkeypatch, tmp_path)
    home = str(tmp_path / "home")
    vers = os.path.join(home, ".local/share/claude/versions")
    os.makedirs(vers)
    os.makedirs(os.path.join(home, ".local/bin"))
    real = os.path.join(vers, "2.1.352")
    open(real, "w").close()
    link = os.path.join(home, ".local/bin/claude")
    os.symlink(real, link)
    binds = _ro_binds(consola._build_argv(link, str(tmp_path / "repo")))
    assert link in binds and real in binds and vers in binds
