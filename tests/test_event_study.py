"""Event study de smart money (doc 90 §7): retorno forward en EXCESO sobre control, point-in-time. Puro, $0."""
from datetime import date, timedelta

from backend.agentes.event_study import (EventoSenal, estudiar_eventos, exceso_sobre_control, forward_return)


def _serie(inicio: date, precios: list[float]) -> dict[date, float]:
    """Serie diaria desde `inicio` (un precio por día corrido, para no pelear con fines de semana en el test)."""
    return {inicio + timedelta(days=i): p for i, p in enumerate(precios)}


def test_forward_return_basico():
    s = _serie(date(2026, 1, 1), [10, 11, 12, 13, 14])     # +10%/día acumulado lineal
    assert abs(forward_return(s, date(2026, 1, 1), 2) - 0.2) < 1e-9   # 10→12 = +20%


def test_forward_return_entra_dia_siguiente_si_no_hay_precio():
    # el evento cae un día SIN precio → entra al primer día con precio ≥ la fecha (no inventa).
    s = {date(2026, 1, 3): 10.0, date(2026, 1, 10): 12.0}
    assert abs(forward_return(s, date(2026, 1, 1), 7) - 0.2) < 1e-9   # entra 3/1 @10, sale ≥8/1 @ 10/1=12


def test_forward_return_serie_corta_es_none():
    s = _serie(date(2026, 1, 1), [10, 11])
    assert forward_return(s, date(2026, 1, 1), 30) is None            # no hay precio a +30d


def test_exceso_resta_el_control():
    nombre = _serie(date(2026, 1, 1), [10, 10, 10, 20])               # +100% a 3d
    control = _serie(date(2026, 1, 1), [10, 10, 10, 15])              # +50% a 3d
    assert abs(exceso_sobre_control(nombre, control, date(2026, 1, 1), 3) - 0.5) < 1e-9   # 100% − 50% = 50%


def test_exceso_sin_control_es_none():
    nombre = _serie(date(2026, 1, 1), [10, 20])
    assert exceso_sobre_control(nombre, {}, date(2026, 1, 1), 1) is None


def test_estudiar_eventos_agrega_por_horizonte():
    # 2 eventos del mismo tipo; uno le gana al control, otro empata → exc_medio positivo, hit 50%.
    control = _serie(date(2026, 1, 1), [10] * 40 + [11] * 400)        # control sube ~10% después del día 40
    ganador = _serie(date(2026, 1, 1), [10] * 40 + [15] * 400)        # +50% → exceso +~40%
    empata = _serie(date(2026, 1, 1), [10] * 40 + [11] * 400)         # igual al control → exceso ~0 (no >0)
    evs = [EventoSenal("GAN", date(2026, 1, 1), "insider_oportunista"),
           EventoSenal("EMP", date(2026, 1, 1), "insider_oportunista")]
    r = estudiar_eventos(evs, {"GAN": ganador, "EMP": empata}, control, horizontes=(90,))
    h = r.por_horizonte[90]
    assert r.tipo == "insider_oportunista" and r.n_eventos == 2 and h.n == 2
    assert h.exceso_medio > 0 and h.hit_rate == 0.5                   # uno gana (>0), el otro empata (no cuenta)


def test_estudiar_descarta_eventos_sin_forward():
    # un evento cuyo nombre no tiene precio forward NO se imputa 0 → se descarta del n.
    control = _serie(date(2026, 1, 1), [10] * 400)
    corto = _serie(date(2026, 1, 1), [10, 11])                        # serie corta → sin forward a 90d
    evs = [EventoSenal("X", date(2026, 1, 1), "sc_13d")]
    r = estudiar_eventos(evs, {"X": corto}, control, horizontes=(90,))
    assert r.n_eventos == 0 and r.por_horizonte[90].n == 0


# --- harness ops/backtest_smart_money (detección de eventos, sin red) ---
def test_eventos_insider_filtra_oportunista(monkeypatch):
    from datetime import datetime
    from ops import backtest_smart_money as bt
    from backend.services.edgar import RecentFiling
    monkeypatch.setattr(bt.edgar, "get_recent_filings",
                        lambda t, **k: [RecentFiling("4", datetime(2026, 6, 1), "a1", "d.xml", "u/o.xml")])
    # un Form 4 con compra oportunista (no planificada) ≥ min → cuenta; si fuera 10b5-1 no contaría.
    monkeypatch.setattr(bt.edgar, "_fetch_text", lambda u: "<xml/>")
    monkeypatch.setattr(bt.edgar, "_parse_form4",
                        lambda x: [{"code": "P", "usd": 200_000.0, "planificada": False},
                                   {"code": "P", "usd": 900_000.0, "planificada": True}])  # el grande es rutina
    evs = bt._eventos_insider("X", dias=365, min_usd=100_000)
    assert len(evs) == 1 and evs[0].tipo == "insider_oportunista" and evs[0].monto_usd == 200_000.0


def test_eventos_activismo_separa_13d_de_13g(monkeypatch):
    from datetime import datetime
    from ops import backtest_smart_money as bt
    from backend.services.edgar import RecentFiling
    monkeypatch.setattr(bt.edgar, "get_recent_filings",
                        lambda t, **k: [RecentFiling("SC 13D", datetime(2026, 5, 1), "a1", "d", "u"),
                                        RecentFiling("SC 13G", datetime(2026, 5, 2), "a2", "d", "u")])
    evs = bt._eventos_activismo("X", dias=365)
    assert {e.tipo for e in evs} == {"sc_13d", "sc_13g"}
