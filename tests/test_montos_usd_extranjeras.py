"""Bug 2026-12-23: el IPS / embudo / puente económico recibían market cap y ADV de las extranjeras EN MONEDA LOCAL
como si fueran USD (ITECH.ST SEK 888M leído $888M, real $84M → pasaba el piso de $150M; el ADV de VLX.L en peniques
leído $648M, real $8M → pct_adv_max dejaba posiciones ~78× más grandes). Sin red: snapshots + FX fake."""
from datetime import date
from types import SimpleNamespace

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

import backend.services.market_data as md
from backend.agentes.datos_reales import contexto_de, fx_memo
from backend.agentes.ips import IPS
from backend.ledger.models import crear_tablas

_FX = {"SEK": 0.0946, "GBP": 1.27, "EUR": 1.07, "KRW": 1 / 1390}


def _fx(cur):
    return _FX.get(cur)


def _snap(*, mc=None, adv=None, currency="USD", precio=None, shares=None):
    return SimpleNamespace(precio_actual=precio, market_cap=mc, volumen_diario_promedio_30d=adv,
                           shares_outstanding=shares, currency=currency)


@pytest.fixture
def nx():
    engine = create_engine("sqlite:///:memory:", future=True)
    crear_tablas(engine)
    yield Session(engine, future=True)


# --------------------------------------------------------------------------- montos_usd

def test_usd_no_toca_nada():
    assert md.montos_usd(_snap(mc=5e9, adv=10e6), fx_fn=_fx) == (5e9, 10e6)


def test_sek_convierte_cap_y_adv():
    # caso real ITECH.ST: SEK 888M de cap y SEK 2,1M de ADV
    mc, adv = md.montos_usd(_snap(mc=888e6, adv=2.1e6, currency="SEK"), fx_fn=_fx)
    assert 80e6 < mc < 90e6                     # ~$84M, NO $888M
    assert 0.18e6 < adv < 0.22e6                # ~$0.2M, NO $2,1M


def test_gbp_peniques_adv_div_100_y_cap_en_libras():
    # caso real VLX.L: 540p × 181M acciones; Yahoo da el cap en GBP (978M) y el ADV en peniques (648M)
    snap = _snap(mc=978e6, adv=648e6, currency="GBp", precio=540.0, shares=181e6)
    mc, adv = md.montos_usd(snap, fx_fn=_fx)
    assert abs(mc - 978e6 * 1.27) < 1e6         # ~$1,24B: el cap ya venía en libras → NO se divide
    assert abs(adv - 6.48e6 * 1.27) < 1e4       # ~$8,2M: peniques → libras → USD, NO $823M


def test_gbp_cap_en_peniques_se_detecta_por_precio_por_acciones():
    # si el feed algún día diera el cap en peniques (≈ precio×shares), se pasa a libras igual
    snap = _snap(mc=540.0 * 181e6, adv=None, currency="GBp", precio=540.0, shares=181e6)
    mc, _ = md.montos_usd(snap, fx_fn=_fx)
    assert abs(mc - 5.40 * 181e6 * 1.27) < 1e6


def test_sin_fx_da_none_no_un_numero_falso():
    assert md.montos_usd(_snap(mc=1e12, adv=1e9, currency="XYZ"), fx_fn=_fx) == (None, None)


def test_snapshot_none():
    assert md.montos_usd(None, fx_fn=_fx) == (None, None)


def test_fx_memo_consulta_una_vez_por_moneda():
    llamadas = []
    fx = fx_memo(lambda c: llamadas.append(c) or _FX.get(c))
    for _ in range(5):
        fx("SEK")
    fx("GBP")
    assert llamadas == ["SEK", "GBP"]


# --------------------------------------------------------------------------- contexto del IPS

def test_contexto_de_pasa_usd_al_ips(nx):
    snaps = {"ITECH.ST": _snap(mc=888e6, adv=2.1e6, currency="SEK"),
             "VLX.L": _snap(mc=978e6, adv=648e6, currency="GBp", precio=540.0, shares=181e6),
             "OKLO": _snap(mc=5e9, adv=10e6)}
    ctx = contexto_de(list(snaps), snaps, session=nx, fx_fn=_fx)
    assert 80e6 < ctx["ITECH.ST"].market_cap < 90e6
    assert 7e6 < ctx["VLX.L"].adv_usd < 9e6
    assert ctx["OKLO"].market_cap == 5e9 and ctx["OKLO"].adv_usd == 10e6


def test_ips_ahora_frena_la_extranjera_bajo_el_piso(nx):
    # antes: SEK 888M leído como $888M → SIN violación. Ahora $84M < $150M → market_cap_rango.
    snaps = {"ITECH.ST": _snap(mc=888e6, adv=2.1e6, currency="SEK")}
    ctx = contexto_de(["ITECH.ST"], snaps, session=nx, fx_fn=_fx)
    ips = IPS(cfg={"market_cap_min_usd": 150e6, "market_cap_max_usd": 60e9, "peso_max_nombre": 0.20})
    viol = ips.validar({"ITECH.ST": 0.05}, ctx, caja=0.95)
    assert any(v.regla == "market_cap_rango" for v in viol)


def test_contexto_sin_fx_queda_desconocido(nx):
    snaps = {"X.KS": _snap(mc=17_652e9, adv=1e9, currency="KRW")}
    ctx = contexto_de(["X.KS"], snaps, session=nx, fx_fn=lambda c: None)
    assert ctx["X.KS"].market_cap is None and ctx["X.KS"].adv_usd is None


# --------------------------------------------------------------------------- embudo semanal

def test_embudo_gatea_invertibilidad_en_usd(monkeypatch):
    import ops.correr_semana_v2 as csv2
    snaps = {"ITECH.ST": _snap(mc=888e6, adv=2.1e6, currency="SEK"),
             "XFAB.PA": _snap(mc=630e6, adv=1.2e6, currency="EUR")}
    monkeypatch.setattr(csv2, "recolectar_snapshots", lambda tks: {t: snaps[t] for t in tks if t in snaps})
    monkeypatch.setattr(md, "fx_a_usd", _fx)
    cand = [(t, SimpleNamespace(precio_vs_tesis_pct=None), None) for t in snaps]
    ips = IPS(cfg={"market_cap_min_usd": 150e6, "market_cap_max_usd": 60e9})
    invertible, _gig, _c, _cg = csv2._filtros_embudo(cand, ips)
    assert not invertible("ITECH.ST")           # $84M real < piso (antes pasaba como $888M)
    assert invertible("XFAB.PA")


# --------------------------------------------------------------------------- data pack (lo que lee el Analista)

def test_data_pack_adv_de_londres_no_sale_100x():
    from backend.agentes.data_pack import fuente_mercado
    snap = _snap(mc=978e6, adv=648e6, currency="GBp", precio=540.0, shares=181e6)
    snap.max_52s = snap.min_52s = None
    pts = fuente_mercado("VLX.L", date(2026, 12, 23), snapshot_fn=lambda tk: snap, fx_fn=_fx)
    by = {p.metric: p for p in pts}
    assert 7e6 < by["adv_30d_usd"].value < 9e6                     # ~$8,2M, NO $823M
    assert abs(by["market_cap"].value - 978e6 * 1.27) < 1e6
    assert by["precio"].currency == "GBp" and by["precio"].value == 540.0   # per-share queda nativo
    assert "1/100" in (by["adv_30d_usd"].note or "")               # rastro de la unidad menor
