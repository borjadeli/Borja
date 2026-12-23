"""Dead man's switch + event monitor (doc 85 F1)."""
from datetime import datetime, timedelta, timezone

from backend.agentes.event_monitor import clasificar_filing, clasificar_filings
from backend.agentes.pipeline_estado import PipelineEstado


def test_dead_man_switch(tmp_path):
    pe = PipelineEstado(tmp_path / "pe.json")
    assert pe.fresco("poller") is False                      # nunca corrió → fail-closed
    pe.marcar("poller")
    assert pe.fresco("poller") is True                       # recién corrido → vivo
    # corrió hace 30h → muerto
    pe.marcar("poller", cuando=datetime.now(timezone.utc) - timedelta(hours=30))
    assert pe.fresco("poller", max_horas=26) is False
    # persiste entre instancias
    assert PipelineEstado(tmp_path / "pe.json").fresco("poller", max_horas=26) is False


def test_clasificar_filing():
    assert clasificar_filing("10-Q")[0] == "REVISION"        # periódico → invalida vigencia
    assert clasificar_filing("8-K", "1.03")[0] == "DURO"     # quiebra → regla de salida
    assert clasificar_filing("8-K", "4.02,9.01")[0] == "DURO"  # non-reliance
    assert clasificar_filing("8-K", "2.02")[0] == "REVISION"   # earnings → cola
    assert clasificar_filing("8-K", "3.02")[0] == "DILUCION"   # venta de equity → recalcular zona
    assert clasificar_filing("8-K", "8.01")[0] == "TRIAGE"     # otros eventos → triage
    assert clasificar_filing("8-K", "9.01")[0] == "IGNORAR"    # solo exhibits → nada
    assert clasificar_filing("S-3")[0] == "DILUCION"
    assert clasificar_filing("20-F")[0] == "REVISION"          # emisor extranjero


class _F:
    def __init__(self, tipo, items, accn="a1"):
        self.tipo, self.items, self.fecha, self.accession_number = tipo, items, "2026-11-10", accn


def test_clasificar_filings_ordena_por_severidad():
    filings = [_F("8-K", "2.02"), _F("8-K", "1.03"), _F("8-K", "9.01"), _F("10-Q", "")]
    ev = clasificar_filings("MP", filings)
    assert [e.tier for e in ev] == ["DURO", "REVISION", "REVISION"]   # 9.01 (IGNORAR) se filtra, DURO primero
    assert ev[0].items == ["1.03"]


def test_poller_invalida_vigencia_y_junta_duros():
    from dataclasses import dataclass as _dc

    from backend.agentes.poller import pollear

    @_dc
    class _Ficha:
        ticker: str
        estado: str
        conocido_hasta: str
        latido: object = None

    class _FF:
        def __init__(self, tipo, items, fecha):
            self.tipo, self.items, self.fecha, self.accession_number = tipo, items, fecha, "a"

    fichas = {"MP": _Ficha("MP", "VIGENTE", "2026-07-31"),      # 10-Q nuevo (oct) > julio → EN_REVISION
              "OK": _Ficha("OK", "VIGENTE", "2026-10-01"),      # nada material → sigue VIGENTE
              "WOLF": _Ficha("WOLF", "VIGENTE", "2026-07-31")}  # 8-K 1.03 (quiebra) → DURO
    filings = {"MP": [_FF("10-Q", "", "2026-10-15")], "OK": [_FF("8-K", "9.01", "2026-11-01")],
               "WOLF": [_FF("8-K", "1.03", "2026-11-01")]}
    res = pollear(fichas, filings_fn=lambda tk: filings.get(tk, []))
    assert "MP" in res.en_revision and fichas["MP"].estado == "EN_REVISION"
    assert fichas["OK"].estado == "VIGENTE"                     # 9.01 se ignora
    assert len(res.duros) == 1 and res.duros[0].ticker == "WOLF" and res.duros[0].items == ["1.03"]


def test_cobertura_ok_distingue_edgar_caido_de_sin_filings():
    # F5 (2ª IA): si el filings_fn LANZA (EDGAR caído), baja la cobertura → el dead-man's switch NO marca fresco.
    from dataclasses import dataclass as _dc

    from backend.agentes.poller import pollear

    @_dc
    class _F:
        ticker: str
        estado: str
        conocido_hasta: str = "2026-01-01"
        fecha_deep: str = "2026-01-01"
        latido: object = None

    fichas = {f"T{i}": _F(f"T{i}", "VIGENTE") for i in range(10)}

    def _ok(tk):            # todos resuelven vacío (sin filings legítimo) → cobertura 100%
        return []
    assert pollear(fichas, filings_fn=_ok).cobertura_ok() is True

    def _caido(tk):         # 3 de 10 fallan → cobertura 70% < 95% → NO fresco
        if tk in ("T0", "T1", "T2"):
            raise RuntimeError("EDGAR 503")
        return []
    rp = pollear(fichas, filings_fn=_caido)
    assert rp.errores == 3 and rp.consultados == 10 and rp.cobertura_ok() is False
    # sin fichas → no hay nada que vigilar → no bloquea
    from backend.agentes.poller import ResultadoPoll
    assert ResultadoPoll().cobertura_ok() is True


def test_dilucion_424b_marca_en_revision():
    # F4 (2ª IA): un 424B (oferta/dilución) entre dos 10-Q debe marcar EN_REVISION (acciones viejas → candado cerrado).
    from dataclasses import dataclass as _dc

    from backend.agentes.poller import pollear

    @_dc
    class _F:
        ticker: str
        estado: str
        conocido_hasta: str
        fecha_deep: str = ""
        latido: object = None

    class _FF:
        def __init__(self, tipo, items, fecha):
            self.tipo, self.items, self.fecha, self.accession_number = tipo, items, fecha, "a"

    f = {"OKLO": _F("OKLO", "VIGENTE", "2026-07-31")}
    res = pollear(f, filings_fn=lambda tk: [_FF("424B5", "", "2026-10-15")] if tk == "OKLO" else [])
    assert "OKLO" in res.en_revision and f["OKLO"].estado == "EN_REVISION"


def test_fecha_deep_frena_el_loop():
    # F1 (2ª IA): conocido_hasta viejo (julio) pero re-deepeada (fecha_deep nov) → un filing de octubre NO la re-marca.
    from dataclasses import dataclass as _dc

    from backend.agentes.poller import pollear

    @_dc
    class _F:
        ticker: str
        estado: str
        conocido_hasta: str
        fecha_deep: str
        latido: object = None

    class _FF:
        def __init__(self, tipo, items, fecha):
            self.tipo, self.items, self.fecha, self.accession_number = tipo, items, fecha, "a"

    f = {"MP": _F("MP", "VIGENTE", "2026-07-31", "2026-11-20")}        # re-deepeada el 20-nov
    filings = {"MP": [_FF("10-Q", "", "2026-10-15")]}                  # evento ANTERIOR al re-deep
    res = pollear(f, filings_fn=lambda tk: filings.get(tk, []))
    assert "MP" not in res.en_revision and f["MP"].estado == "VIGENTE"   # no re-marca (ref = fecha_deep)


def test_revalidaciones_encola_por_estado_no_por_transicion():
    # F1 (2ª IA): se encola por ESTADO (toda EN_REVISION, no solo las de esta llamada), más viejas primero, cap.
    from types import SimpleNamespace as _NS

    from backend.agentes.poller import revalidaciones_a_encolar

    def _f(estado, fd):
        return _NS(estado=estado, fecha_deep=fd, conocido_hasta=None)
    fichas = {
        "MP": _f("EN_REVISION", "2026-10-01"),    # tenencia → la cubre la salida
        "AXTI": _f("EN_REVISION", "2026-09-01"),  # la MÁS vieja → primera
        "CRDO": _f("EN_REVISION", "2026-11-01"),
        "WOLF": _f("VIGENTE", "2026-01-01"),      # VIGENTE → no
    }
    out = revalidaciones_a_encolar(fichas, posiciones={"MP"}, cap=1)
    assert out == ["AXTI"]                          # la más vieja, cap 1, sin la tenencia
    assert revalidaciones_a_encolar({}, posiciones=set()) == []


def test_reval_prioriza_clase_y_cercania_sobre_antiguedad():
    # P1 priorización (triangulación): la revalidación limitada va PRIMERO a lo que podría comprarse — un core cerca
    # de su zona gana a un watchlist más viejo pero lejos. (La obligación del que no entra persiste.)
    from types import SimpleNamespace as _NS

    from backend.agentes.poller import revalidaciones_a_encolar

    def _f(clase, dist, fd):
        return _NS(estado="EN_REVISION", clase_d4=clase, fecha_deep=fd,
                   latido=_NS(dist_a_compra=dist), conocido_hasta=None)
    fichas = {
        "CORE_CERCA": _f("core", 0.02, "2026-11-01"),       # core, casi en zona → máxima prioridad
        "WATCH_VIEJO": _f("watchlist", 0.50, "2026-01-01"), # más viejo pero watchlist lejos → baja
        "SAT_MEDIO": _f("satelite", 0.10, "2026-10-01"),
    }
    out = revalidaciones_a_encolar(fichas, posiciones=set(), cap=2)
    assert out == ["CORE_CERCA", "SAT_MEDIO"]               # NO el más viejo (WATCH_VIEJO queda para después)


def test_obligacion_de_reval_persiste_sobre_el_cupo():
    # P0-reval (triangulación): el cupo limita cuántas se atienden por ciclo, NO cuáles desaparecen. Una ficha que
    # sigue EN_REVISION sigue siendo candidata el ciclo siguiente (obligación persistente, no "detectada y olvidada").
    from types import SimpleNamespace as _NS

    from backend.agentes.poller import revalidaciones_a_encolar

    def _f(fd):
        return _NS(estado="EN_REVISION", fecha_deep=fd, conocido_hasta=None)
    fichas = {"A": _f("2026-09-01"), "B": _f("2026-09-05"), "C": _f("2026-09-10"), "D": _f("2026-09-15")}
    ciclo1 = revalidaciones_a_encolar(fichas, posiciones=set(), cap=2)
    assert ciclo1 == ["A", "B"]                      # las 2 más viejas este ciclo
    # A y B se resolvieron (VIGENTE); C y D SIGUEN en revisión → el ciclo siguiente las toma (no desaparecieron).
    fichas["A"].estado = fichas["B"].estado = "VIGENTE"
    assert revalidaciones_a_encolar(fichas, posiciones=set(), cap=2) == ["C", "D"]


def test_revalidaciones_por_tiempo_solo_extranjeros_viejos():
    from datetime import date as _d
    from types import SimpleNamespace as _NS

    from backend.agentes.poller import revalidaciones_por_tiempo

    def _f(estado, fd):
        return _NS(estado=estado, fecha_deep=fd, conocido_hasta=None)

    fichas = {
        "BESI.AS": _f("VIGENTE", "2026-09-01"),   # extranjero viejo (>30d) → TTL (pero es tenencia abajo)
        "7826.T": _f("VIGENTE", "2026-08-01"),    # el MÁS viejo → primero
        "KSPI": _f("VIGENTE", "2026-11-20"),      # extranjero FRESCO (<30d) → NO
        "MP": _f("VIGENTE", "2026-01-01"),        # US (lo cubre el poller por evento) → NO
        "DLO": _f("EN_REVISION", "2026-01-01"),   # no VIGENTE → NO
    }
    out = revalidaciones_por_tiempo(fichas, posiciones={"BESI.AS"}, hoy=_d(2026, 11, 27), dias=30, cap=5)
    assert "7826.T" in out and "KSPI" not in out and "MP" not in out and "DLO" not in out
    # auditoría tanda 4 (IA2): una TENENCIA extranjera vieja SÍ se revalida, y primero (antes quedaba afuera y vencía
    # sin que nadie la re-deepeara: CSU.TO)
    assert out[0] == "BESI.AS"
    fichas["BESI.AS"] = _f("VENCIDA", "2026-08-15")                 # ya vencida → también entra
    assert revalidaciones_por_tiempo(fichas, posiciones={"BESI.AS"}, hoy=_d(2026, 11, 27), dias=30, cap=5)[0] == "BESI.AS"
    # sin `dias`: el mismo TTL de la ficha (100d) → 7826.T (118 días) entra, BESI.AS (87 días) todavía no
    out2 = revalidaciones_por_tiempo({"7826.T": _f("VIGENTE", "2026-08-01"), "BESI.AS": _f("VIGENTE", "2026-09-01")},
                                     posiciones=set(), hoy=_d(2026, 11, 27))
    assert out2 == ["7826.T"]


def test_reval_ranking_no_lanza_typeerror_con_fechas_mixtas():
    # review IA1 #13.2: fichas de igual prioridad, una con fecha_deep y otra sin → el desempate NO debe mezclar tipos.
    from types import SimpleNamespace as _NS

    from backend.agentes.poller import revalidaciones_a_encolar
    f = {"A": _NS(estado="EN_REVISION", clase_d4=None, fecha_deep="2026-11-01", conocido_hasta=None, latido=None),
         "B": _NS(estado="EN_REVISION", clase_d4=None, fecha_deep="", conocido_hasta=None, latido=None)}
    out = revalidaciones_a_encolar(f, posiciones=set(), cap=2)   # no debe tirar TypeError
    assert set(out) == {"A", "B"}


def test_cobertura_excluye_extranjeros_no_sec():
    # review IA2 #3: los extranjeros (sin CIK) NO cuentan como error de EDGAR → no tumban la cobertura.
    from dataclasses import dataclass as _dc
    from backend.agentes.poller import pollear
    @_dc
    class _F:
        ticker: str
        estado: str = "VIGENTE"
        conocido_hasta: str = "2026-01-01"
        fecha_deep: str = "2026-01-01"
        latido: object = None
    # 3 US (ok) + 2 extranjeros → la cobertura es 3/3 = 100% (los extranjeros van a no_sec, no al denominador)
    fichas = {"MP": _F("MP"), "OKLO": _F("OKLO"), "WOLF": _F("WOLF"),
              "BESI.AS": _F("BESI.AS"), "7826.T": _F("7826.T")}
    rp = pollear(fichas, filings_fn=lambda tk: [])
    assert rp.consultados == 3 and rp.no_sec == 2 and rp.cobertura_ok() is True
