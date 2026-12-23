"""r12 #5: UN solo camino de creación de ficha (comité + cola). PASS→ficha vigente; FAIL→ROTA."""
from backend.agentes.ficha_store import StoreFichas, escribir_ficha_desde_dossier
from tests.test_packet_pm import _ficha  # reusa el stub de dossier (backfill_desde_dossier)


def test_pass_crea_ficha_vigente(tmp_path):
    from backend.agentes.ficha import backfill_desde_dossier  # noqa: F401  (asegura import del módulo)
    store = StoreFichas(tmp_path / "f.json")
    # dossier stub: usamos el mismo _Dossier del test de packet vía un pequeño armado
    from tests.test_packet_pm import _Dossier, _Inv, _E, _Fals, _ESC
    dossier = _Dossier(_Inv("satelite"), [_E(**e) for e in _ESC], _Fals("x", "2027-06-30"))
    f = escribir_ficha_desde_dossier("MP", dossier, "pass",
                                     datos={"acciones": 100e6, "deuda_neta": 0.0, "precio": 18.0}, store=store)
    assert f is not None and f.estado == "VIGENTE"
    assert StoreFichas(tmp_path / "f.json").get("MP") is not None    # persistió


def test_notas_verificador_viajan_ficha_y_packet(tmp_path):
    # operador 2026-12-17: una observación del Verificador (p.ej. fuente no primaria) NO bloquea pero DEBE llegar al
    # PM como contexto → se persiste en la ficha y se renderiza en el packet (tenencia).
    from tests.test_packet_pm import _Dossier, _Inv, _E, _Fals, _ESC
    from backend.agentes.packet_pm import construir_packet, render_packet
    dossier = _Dossier(_Inv("satelite"), [_E(**e) for e in _ESC], _Fals("x", "2027-06-30"))
    nota = "central C9: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing"
    f = escribir_ficha_desde_dossier("MP", dossier, "pass", notas=[nota],
                                     datos={"acciones": 100e6, "deuda_neta": 0.0, "precio": 18.0},
                                     store=StoreFichas(tmp_path / "f.json"))
    assert f.notas_verificador == [nota]
    # sobrevive el round-trip de persistencia
    assert StoreFichas(tmp_path / "f.json").get("MP").notas_verificador == [nota]
    # y aparece en el render del packet para una TENENCIA
    pack = construir_packet(fichas={"MP": f}, posiciones={"MP": 0.1}, caja_pct=0.9, equity=1e6)
    assert "obs. Verificador" in render_packet(pack) and "no primaria" in render_packet(pack).lower()


def test_pass_preserva_conocido_hasta(tmp_path):
    # 4b (auditoría): sin conocido_hasta el poller marca EN_REVISION espuriamente ante el mismo 10-Q que el dossier leyó.
    from tests.test_packet_pm import _Dossier, _Inv, _E, _Fals, _ESC
    store = StoreFichas(tmp_path / "f.json")
    dossier = _Dossier(_Inv("satelite"), [_E(**e) for e in _ESC], _Fals("x", "2027-06-30"))
    f = escribir_ficha_desde_dossier("MP", dossier, "pass", store=store,
                                     datos={"acciones": 100e6, "deuda_neta": 0.0, "precio": 18.0,
                                            "conocido_hasta": "2026-11-20"})
    assert f is not None and f.conocido_hasta == "2026-11-20"


def test_p0_sin_acciones_la_ficha_no_es_comprable(tmp_path):
    # P0-candado-1 (triangulación): sin acciones válidas la ficha EXISTE pero datos_conflicted → NO comprable
    # (antes `acciones or 1.0` fabricaba 1.0 y la ficha parecía limpia).
    from backend.agentes.ficha_store import admisible_duro_por_ticker, comprable_por_ticker
    from tests.test_packet_pm import _Dossier, _Inv, _E, _Fals, _ESC
    store = StoreFichas(tmp_path / "f.json")
    dossier = _Dossier(_Inv("satelite"), [_E(**e) for e in _ESC], _Fals("x", "2027-06-30"))
    f = escribir_ficha_desde_dossier("MP", dossier, "pass", store=store,
                                     datos={"deuda_neta": 0.0, "precio": 18.0})   # SIN acciones
    assert f is not None and f.datos_conflicted is True                           # existe, marcada conflicted
    assert comprable_por_ticker({"MP": f})["MP"] is False                         # NO comprable
    assert admisible_duro_por_ticker({"MP": f})["MP"] is False                    # ni admisible dura


def test_fail_marca_rota_la_ficha_previa(tmp_path):
    store = StoreFichas(tmp_path / "f.json")
    held = _ficha("MP", 18.0)                       # ficha previa VIGENTE
    store.set(held); store.guardar()
    f = escribir_ficha_desde_dossier("MP", None, "fail", store=store)
    assert f is not None and f.estado == "ROTA"
    assert StoreFichas(tmp_path / "f.json").get("MP").estado == "ROTA"   # persistió la ROTA


def test_fail_sin_ficha_previa_no_crea(tmp_path):
    store = StoreFichas(tmp_path / "f.json")
    assert escribir_ficha_desde_dossier("ZZZ", None, "fail", store=store) is None


def test_fecha_deep_de_dossier_reutilizado_es_la_de_investigacion(tmp_path):
    # review IA1 #14: un dossier reutilizado del cache NO debe aparentar re-investigación de hoy → fecha_deep = meta.created_at.
    from datetime import datetime, timezone
    from tests.test_packet_pm import _Dossier, _Inv, _E, _Fals, _ESC
    store = StoreFichas(tmp_path / "f.json")
    dossier = _Dossier(_Inv("satelite"), [_E(**e) for e in _ESC], _Fals("x", "2027-06-30"))
    # el dossier fue creado hace semanas (meta.created_at), aunque la ficha se escriba hoy
    dossier.meta = type("M", (), {"created_at": datetime(2026, 10, 15, tzinfo=timezone.utc)})()
    f = escribir_ficha_desde_dossier("MP", dossier, "pass", store=store,
                                     datos={"acciones": 100e6, "deuda_neta": 0.0, "precio": 18.0})
    assert f.fecha_deep == "2026-10-15"          # la fecha REAL de investigación, no hoy


def test_override_de_datos_rehace_la_nota_puente_memo(tmp_path):
    # bug 23-12 (SHMD/EXE): el backfill compara puente↔memo con la deuda del PACK y el override de datos se aplica
    # DESPUÉS → la ficha quedaba valuada con el dato corregido pero con la nota "NO CONCILIADO" de los números viejos.
    from backend.agentes import overrides_fichas as ov
    from backend.agentes.ficha import backfill_desde_dossier
    from tests.test_packet_pm import _Dossier, _Inv, _E, _Fals, _ESC
    escen = [_E(**e) for e in _ESC]
    dossier = _Dossier(_Inv("satelite"), escen, _Fals("x", "2027-06-30"))
    verdad = backfill_desde_dossier("SHM", dossier, deuda_neta=-2e9, acciones=100e6, precio=18.0)  # deuda real
    for e in escen:                                   # el memo usó la deuda real → coincide con ese puente
        e.valor_accion_memo = verdad.puente.valor_accion[e.nombre]
    datos = {"acciones": 100e6, "deuda_neta": 0.0, "precio": 18.0}          # el PACK trae la deuda mal
    store = StoreFichas(tmp_path / "f.json")
    f0 = escribir_ficha_desde_dossier("SHM", dossier, "pass", datos=datos, store=store)
    assert any("NO CONCILIADO" in n for n in f0.notas_verificador)          # control: con el dato del pack no concilia
    ov.registrar("SHM", f0.fecha_deep, campos={"deuda_neta": -2e9}, nota="deuda neta verificada en el 6-K del 1S",
                 fuente="https://www.sec.gov/x", actor="consola")
    f1 = escribir_ficha_desde_dossier("SHM", dossier, "pass", datos=datos, store=store)
    assert f1.deuda_neta == -2e9
    assert abs(f1.puente.valor_accion["base"] - verdad.puente.valor_accion["base"]) < 1e-3
    assert not any("NO CONCILIADO" in n or "con los valores del memo" in n for n in f1.notas_verificador)
    assert any("override de datos re-aplicado" in n for n in f1.notas_verificador)


def test_senior_claims_del_dossier_viajan_a_la_ficha(tmp_path):
    # IA1 (consulta forward-looking 23-12, APLD): la parte de un TERCERO (MAM en TopCo 2) vivía solo en un override
    # atado a la fecha del deep → un deep nuevo la perdía y la ficha salía sobrevaluada. Ahora viaja desde el dossier.
    from backend.agentes.ficha import backfill_desde_dossier
    from backend.agentes.schemas import EscenarioValuacion
    from tests.test_packet_pm import _Dossier, _Inv, _E, _Fals, _ESC
    sin = backfill_desde_dossier("APL", _Dossier(_Inv("satelite"), [_E(**e) for e in _ESC], _Fals("x", "2027-06-30")),
                                 deuda_neta=0.0, acciones=100e6, precio=18.0)
    escen = [_E(**e) for e in _ESC]
    for e in escen:
        e.senior_claims = 400e6 if e.nombre == "base" else 0.0       # 15% del común del vehículo, solo en el base
    con = backfill_desde_dossier("APL", _Dossier(_Inv("satelite"), escen, _Fals("x", "2027-06-30")),
                                 deuda_neta=0.0, acciones=100e6, precio=18.0)
    assert next(e for e in con.escenarios if e.nombre == "base").senior_claims == 400e6
    assert con.puente.valor_accion["base"] < sin.puente.valor_accion["base"]
    assert abs(con.puente.valor_accion["bull"] - sin.puente.valor_accion["bull"]) < 1e-6
    assert EscenarioValuacion.model_fields["senior_claims"].default == 0.0     # dossiers viejos: 0, no rompen
