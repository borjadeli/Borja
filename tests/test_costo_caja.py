"""Rendimiento y costo de oportunidad de la caja (auditoría tanda 2, IA2 #8)."""
from datetime import date

from backend.agentes.costo_caja import (costo_oportunidad_caja, inicio_caja_material, rendimiento_caja,
                                        render_caja, retorno_canasta, serie_caja)

_CFG = {"caja_revision_umbral": 0.5, "caja_falsador_pp": 0.05, "caja_rendimiento_supuesto": 0.04,
        "estacionamiento": {"canasta_default": {"SMH": 0.5, "SPY": 0.5}}}


def _ev(ciclo, caja, tipo="cartera", ts=None):
    ts = ts or f"{ciclo}T12:00:00Z"
    if tipo == "cartera":
        return {"tipo": "cartera", "ts": ts, "ciclo": ciclo, "caja": caja}
    return {"tipo": "decision", "ts": ts, "ciclo": ciclo, "ticker": "CAJA", "accion": "caja", "peso_objetivo": caja}


def test_tasa_de_mercado_y_fallback_marcado():
    assert rendimiento_caja(_CFG, fetch_fn=lambda s: 4.303) == {"tasa": 0.04303, "fuente": "^IRX, T-bill 13 semanas"}
    sin = rendimiento_caja(_CFG, fetch_fn=lambda s: None)
    assert sin["tasa"] == 0.04 and "supuesto del IPS" in sin["fuente"]
    assert rendimiento_caja(_CFG, fetch_fn=lambda s: (_ for _ in ()).throw(RuntimeError()))["tasa"] == 0.04
    assert rendimiento_caja(_CFG, fetch_fn=lambda s: 430.0)["tasa"] == 0.04          # implausible → supuesto


def test_racha_material_usa_la_foto_de_cartera_y_la_decision_caja_antes():
    ev = [_ev("2026-10-01", 0.2, "decision"), _ev("2026-11-04", 1.0, "decision"), _ev("2026-11-18", 0.9, "decision"),
          _ev("2026-12-10", 0.83), _ev("2026-12-10", 0.83, "decision"), _ev("2026-12-21", 1.0)]
    serie = serie_caja(ev)
    assert [c for _t, c, _v in serie] == ["2026-10-01", "2026-11-04", "2026-11-18", "2026-12-10", "2026-12-21"]
    assert inicio_caja_material(serie, 0.5) == "2026-11-04"
    assert inicio_caja_material(serie + [("2026-12-22T", "2026-12-22", 0.3)], 0.5) is None   # hoy no es material


def test_retorno_canasta_renormaliza_si_falta_un_etf():
    curvas = {"SMH": [("2026-11-04", 1.0), ("2026-12-21", 1.10)], "SPY": []}
    rc = retorno_canasta(curvas, {"SMH": 0.5, "SPY": 0.5}, "2026-11-04", "2026-12-21")
    assert rc == {"ret": 0.1, "desde": "2026-11-04", "hasta": "2026-12-21", "faltan": ["SPY"]}


def test_falsador_de_caja_una_sola_condicion():
    """El falsador del PM del 21-12 pedía canasta >10% Y nombres >20%. El del código: costo de oportunidad solo."""
    ev = [_ev("2026-11-04", 1.0, "decision"), _ev("2026-12-21", 1.0)]
    sube = {"SMH": [("2026-11-04", 1.0), ("2026-12-21", 1.12)], "SPY": [("2026-11-04", 1.0), ("2026-12-21", 1.06)]}
    info = costo_oportunidad_caja(ev, sube, _CFG, tasa={"tasa": 0.043, "fuente": "x"}, hoy=date(2026, 12, 21))
    assert info["dias"] == 47 and info["ret_canasta"] == 0.09 and info["ret_caja"] == round(0.043 * 47 / 365, 5)
    assert info["dispara"] is True
    txt = "\n".join(render_caja(info))
    assert "rinde 4.30% anual" in txt and "FALSADOR DE CAJA" in txt and "No te obliga a comprar" in txt
    baja = {"SMH": [("2026-11-04", 1.0), ("2026-12-21", 0.92)], "SPY": [("2026-11-04", 1.0), ("2026-12-21", 0.95)]}
    info2 = costo_oportunidad_caja(ev, baja, _CFG, tasa={"tasa": 0.043, "fuente": "x"}, hoy=date(2026, 12, 21))
    assert info2["dispara"] is False and info2["diferencia"] < 0 and "FALSADOR" not in "\n".join(render_caja(info2))


def test_caja_no_material_solo_muestra_la_tasa():
    info = costo_oportunidad_caja([_ev("2026-12-21", 0.2)], {}, _CFG, tasa={"tasa": 0.043, "fuente": "x"},
                                  hoy=date(2026, 12, 21))
    assert info["desde"] is None and info["dispara"] is False and len(render_caja(info)) == 1


def test_mesa_muestra_el_rendimiento_de_la_caja_y_el_auditor_lo_ve():
    from backend.agentes.auditor import _render_decision
    from backend.agentes.packet_pm import construir_packet, mesa_asignacion, render_packet
    from tests.test_orquestador_decision import _accion, _decision
    info = {"tasa": 0.043, "fuente_tasa": "^IRX", "umbral_material": 0.5, "falsador_pp": 0.05, "desde": None,
            "dispara": False}
    pack = construir_packet(fichas={}, posiciones={}, caja_pct=1.0, equity=1e5, as_of=date(2026, 12, 21),
                            caja_info=info)
    caja = [f for f in mesa_asignacion(pack) if f["ticker"] == "CAJA"][0]
    assert caja["ret_esp"] == 0.043 and caja["downside"] == 0.0
    assert "CAJA: rinde 4.30% anual" in render_packet(pack)
    sin = [f for f in mesa_asignacion(construir_packet(fichas={}, posiciones={}, caja_pct=1.0, equity=1e5,
                                                       as_of=date(2026, 12, 21))) if f["ticker"] == "CAJA"][0]
    assert sin["ret_esp"] is None                                              # sin dato: como antes, no inventa
    txt = _render_decision(_decision([_accion("CAJA", 1.0, "caja")]), {"CAJA": {"caja": "CAJA: rinde 4.30% anual"}})
    assert "rinde 4.30%" in txt
