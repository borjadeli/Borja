"""Capa de override manual de datos con procedencia (2026-12-14).

Cuando una fuente automática no puede traer un dato correcto (p.ej. companyfacts corta la deuda de CRWV
en Q1), el operador/analista lo corrige en data/overrides_datos.json citando el filing. El override pisa al
automático ANTES de derivar (EV/ev_revenue), con dos salvaguardas: anti look-ahead y auto-retiro.
"""
from datetime import date

from backend.agentes import data_pack as dp
from backend.agentes.provenance import DataKind, DataPoint, Source

_OVR = {"ACME": {"long_term_debt": {
    "value": 46900000000, "known_at": "2026-11-12", "source_name": "SEC 10-Q", "document_type": "10-Q",
    "note": "companyfacts no lo trae"}}}


def _pt(metric, value, known_at):
    return DataPoint(entity="ACME", metric=metric, value=value, unit="USD", kind=DataKind.ORIGINAL,
                     source=Source(name="XBRL"), known_at=known_at)


def test_override_pisa_al_automatico(monkeypatch):
    monkeypatch.setattr(dp, "_cargar_overrides", lambda: _OVR)
    pts = [_pt("long_term_debt", 17_312_000_000, date(2026, 5, 8)), _pt("cash", 4_000_000_000, date(2026, 11, 12))]
    out = {p.metric: p for p in dp.aplicar_overrides("ACME", date(2026, 12, 14), pts)}
    assert out["long_term_debt"].value == 46_900_000_000          # pisó al automático stale
    assert out["long_term_debt"].source.name == "SEC 10-Q"
    assert "OVERRIDE MANUAL" in (out["long_term_debt"].note or "")
    assert out["cash"].value == 4_000_000_000                     # lo no-override no se toca


def test_override_anti_look_ahead(monkeypatch):
    monkeypatch.setattr(dp, "_cargar_overrides", lambda: _OVR)
    pts = [_pt("long_term_debt", 17_312_000_000, date(2026, 5, 8))]
    out = {p.metric: p for p in dp.aplicar_overrides("ACME", date(2026, 9, 1), pts)}  # as_of < known_at
    assert out["long_term_debt"].value == 17_312_000_000          # el override aún no es visible


def test_override_auto_retiro_si_automatico_mas_fresco(monkeypatch):
    monkeypatch.setattr(dp, "_cargar_overrides", lambda: _OVR)
    pts = [_pt("long_term_debt", 50_000_000_000, date(2027, 2, 1))]  # el extractor ya alcanzó un valor más fresco
    out = {p.metric: p for p in dp.aplicar_overrides("ACME", date(2027, 3, 1), pts)}
    assert out["long_term_debt"].value == 50_000_000_000          # el override se retira solo


def test_override_se_mantiene_si_fresco_difiere_materialmente(monkeypatch):
    # doc 100 P0.2: un automático más fresco PERO de otra definición (no-corriente $2.38B vs override de deuda
    # TOTAL $46.9B) NO debe retirar el override en silencio (subestimaría el EV) → se MANTIENE + flag CONFLICTED.
    monkeypatch.setattr(dp, "_cargar_overrides", lambda: _OVR)
    pts = [_pt("long_term_debt", 2_380_000_000, date(2027, 2, 1))]   # fresco pero ~95% menor → NO equivalente
    out = dp.aplicar_overrides("ACME", date(2027, 3, 1), pts)
    idx = {p.metric: p for p in out}
    assert idx["long_term_debt"].value == 46_900_000_000             # override MANTENIDO (no se retiró)
    assert "OVERRIDE MANUAL" in (idx["long_term_debt"].note or "")
    assert any(p.metric == "flag_override_vs_auto_long_term_debt" and p.estado == "CONFLICTED" for p in out)


def test_override_retiro_solo_si_equivalente(monkeypatch):
    # el auto-retiro sigue pasando cuando el automático fresco es EQUIVALENTE (±10%): $48B ≈ $46.9B (2,3%).
    monkeypatch.setattr(dp, "_cargar_overrides", lambda: _OVR)
    pts = [_pt("long_term_debt", 48_000_000_000, date(2027, 2, 1))]
    out = {p.metric: p for p in dp.aplicar_overrides("ACME", date(2027, 3, 1), pts)}
    assert out["long_term_debt"].value == 48_000_000_000             # equivalente → override retirado
    assert not any(m.startswith("flag_override_vs_auto") for m in out)


def test_sin_override_passthrough(monkeypatch):
    monkeypatch.setattr(dp, "_cargar_overrides", lambda: _OVR)
    pts = [_pt("long_term_debt", 123, date(2026, 5, 8))]
    out = dp.aplicar_overrides("OTRO", date(2026, 12, 14), pts)   # ticker sin override
    assert out == pts
