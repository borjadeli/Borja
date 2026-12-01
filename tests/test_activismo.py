"""Señal de activismo (SC 13D, smart money institucional temprano, doc 90). $0."""
from datetime import date
from types import SimpleNamespace as _NS

from backend.agentes.activismo import clasificar_activismo, detectar_activismo_universo

HOY = date(2026, 12, 1)


def _f(tipo, fecha, titular=None):
    return _NS(tipo=tipo, fecha=fecha, titular=titular)


def test_13d_fresco_es_activista():
    s = clasificar_activismo([_f("SC 13D", "2026-11-20")], hoy=HOY)
    assert s.clase == "ACTIVISTA" and s.bonus > 0 and "11d" in s.nota or s.dias_desde == 11


def test_activista_gana_a_pasivo():
    # si hay 13D (activista) y 13G (pasivo), toma el activista (mayor bonus).
    s = clasificar_activismo([_f("SC 13G", "2026-11-25"), _f("SC 13D", "2026-11-20")], hoy=HOY)
    assert s.clase == "ACTIVISTA"


def test_13g_pasivo_es_senal_debil():
    s = clasificar_activismo([_f("SC 13G", "2026-11-20")], hoy=HOY)
    assert s.clase == "PASIVO" and s.bonus > 0


def test_13d_viejo_no_cuenta():
    assert clasificar_activismo([_f("SC 13D", "2026-01-01")], hoy=HOY) is None   # >90 días


def test_sin_13d_es_none():
    assert clasificar_activismo([_f("10-Q", "2026-11-20"), _f("8-K", "2026-11-25")], hoy=HOY) is None


def test_enmienda_13d_a():
    s = clasificar_activismo([_f("SC 13D/A", "2026-11-20")], hoy=HOY)
    assert s.clase == "ENMIENDA"


def test_variante_schedule_13_se_clasifica_igual():
    # EDGAR etiqueta los filings recientes como "SCHEDULE 13D/A"/"SCHEDULE 13G"; deben clasificar como SC 13.. (bug real).
    assert clasificar_activismo([_f("SCHEDULE 13D", "2026-11-20")], hoy=HOY).clase == "ACTIVISTA"
    assert clasificar_activismo([_f("SCHEDULE 13D/A", "2026-11-20")], hoy=HOY).clase == "ENMIENDA"
    assert clasificar_activismo([_f("SCHEDULE 13G", "2026-11-20")], hoy=HOY).clase == "PASIVO"
    assert clasificar_activismo([_f("SCHEDULE 13G/A", "2026-11-20")], hoy=HOY).clase == "PASIVO_ENMIENDA"


def test_13g_a_es_senal_mas_debil_que_13g():
    # una enmienda pasiva (13G/A) no es un cruce nuevo del 5% → clase y bonus menores que un 13G inicial.
    s = clasificar_activismo([_f("SC 13G/A", "2026-11-20")], hoy=HOY)
    g = clasificar_activismo([_f("SC 13G", "2026-11-20")], hoy=HOY)
    assert s.clase == "PASIVO_ENMIENDA" and s.bonus < g.bonus


def test_gestor_pasivo_puro_en_13g_se_ignora():
    # un 13G de BlackRock/Vanguard es mecánico (cruzan por tamaño) → se descarta si el filing trae el filer.
    assert clasificar_activismo([_f("SC 13G", "2026-11-20", titular="BlackRock Inc.")], hoy=HOY) is None
    # un 13G de un fondo especializado (nombre no pasivo) SÍ cuenta.
    s = clasificar_activismo([_f("SC 13G", "2026-11-20", titular="Perceptive Advisors LLC")], hoy=HOY)
    assert s is not None and s.clase == "PASIVO"


def test_detectar_universo():
    data = {"MP": [_f("SC 13D", "2026-11-20")], "OKLO": [_f("10-Q", "2026-11-01")],
            "WOLF": [_f("SC 13G", "2026-11-15")]}
    out = detectar_activismo_universo(["MP", "OKLO", "WOLF"], filings_fn=lambda tk: data[tk], hoy=HOY)
    assert set(out) == {"MP", "WOLF"} and out["MP"].clase == "ACTIVISTA"
