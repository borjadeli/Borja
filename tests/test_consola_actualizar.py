"""Botón "Actualizar Claude": auth, Origin y resultado, con un `claude` de mentira."""
import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

from backend import auth, consola

URL = "/consola/actualizar-claude"


@pytest.fixture
def cliente(tmp_path, monkeypatch):
    fake = tmp_path / "claude"
    ver = tmp_path / "ver"
    ver.write_text("1.0")
    fake.write_text(f'#!/bin/sh\nif [ "$1" = update ]; then [ -e {tmp_path}/falla ] && '
                    f'{{ echo sin permiso; exit 1; }}; echo 2.0 > {ver}; else cat {ver}; fi\n')
    fake.chmod(0o755)
    monkeypatch.setenv("CLAUDE_BIN", str(fake))
    monkeypatch.setattr(auth, "auth_enabled", lambda: True)
    app = FastAPI()
    app.include_router(consola.router)
    c = TestClient(app)
    c.dir = tmp_path
    return c


def _login(c):
    c.cookies.set(auth.COOKIE_NAME, auth.sign_cookie("admin"))


def test_sin_login_o_de_otro_origen_no_corre(cliente):
    assert cliente.post(URL).status_code == 403
    _login(cliente)
    assert cliente.post(URL, headers={"origin": "https://otro.com"}).status_code == 403
    assert (cliente.dir / "ver").read_text() == "1.0"


def test_actualiza_y_reinicia_la_sesion(cliente, monkeypatch):
    class Sesion:
        cerrada = False
        def _teardown(self): self.cerrada = True
    s = Sesion()
    monkeypatch.setitem(consola._SESSIONS, "user:admin", s)
    _login(cliente)
    r = cliente.post(URL).json()
    assert r["ok"] and "1.0 → 2.0" in r["mensaje"] and s.cerrada
    assert "ya estaba al día" in cliente.post(URL).json()["mensaje"]


def test_si_falla_muestra_la_salida(cliente):
    (cliente.dir / "falla").touch()
    _login(cliente)
    r = cliente.post(URL)
    assert r.status_code == 500 and "sin permiso" in r.json()["salida"]
    assert consola._updating is False
