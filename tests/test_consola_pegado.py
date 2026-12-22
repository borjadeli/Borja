"""Un pegado largo en la consola tiene que llegar entero y en orden al proceso."""
import asyncio
import hashlib
import os
import pty
import time
import tty

from backend.consola import _ConsolaSession


def _lector_lento(total: int) -> None:
    """Hijo: tarda en empezar a leer (llena el buffer del PTY) y devuelve el hash."""
    tty.setraw(0)
    os.write(1, b"LISTO")
    time.sleep(0.5)
    h, n = hashlib.sha256(), 0
    while n < total:
        d = os.read(0, 4096)
        h.update(d)
        n += len(d)
    os.write(1, h.hexdigest().encode())
    time.sleep(5)


def test_pegado_largo_llega_completo():
    data = "".join(f"línea {i} ñandú\n" for i in range(20000)).encode()
    fin = "FIN-DEL-PEGADO".encode()
    esperado = hashlib.sha256(data + fin).hexdigest().encode()

    async def run() -> bytes:
        pid, fd = pty.fork()
        if pid == 0:
            try:
                _lector_lento(len(data) + len(fin))
            finally:
                os._exit(0)
        os.set_blocking(fd, False)
        s = _ConsolaSession("t", pid, fd, asyncio.get_running_loop(), 60)
        try:
            async def esperar(que: bytes) -> None:
                while que not in s.buffer:
                    await asyncio.sleep(0.02)
            await asyncio.wait_for(esperar(b"LISTO"), 10)
            assert s.write(data)
            assert s.pending               # el caso que antes truncaba
            assert s.write(fin)            # lo tipeado después no se adelanta
            await asyncio.wait_for(esperar(esperado), 15)
            assert not s.pending
            return bytes(s.buffer)
        finally:
            s._teardown()

    assert esperado in asyncio.run(run())
