"""_datos_de_pack: elección de acciones feed vs XBRL. Caso SNDK (feed 8x XBRL = error de feed → usar XBRL)."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import date

from ops import backfill_fichas as bf


@dataclass
class _Src:
    name: str


@dataclass
class _Pt:
    metric: str
    value: float
    source: _Src
    known_at: date | None = None


class _Pack:
    def __init__(self, puntos):
        self.puntos = puntos


def _pack(feed_sh, xbrl_sh, precio=100.0):
    return _Pack([
        _Pt("shares_outstanding", feed_sh, _Src("Yahoo Finance")),
        _Pt("shares_outstanding", xbrl_sh, _Src("SEC XBRL (companyfacts)")),
        _Pt("precio", precio, _Src("Yahoo Finance")),
        _Pt("liquidez", 5e8, _Src("SEC XBRL (companyfacts)")),      # pack completo (producción) → no gatilla el
        _Pt("deuda_neta", 1e9, _Src("ev:v2")),                      # fallback de deuda (IA1 ronda 3)
    ])


def test_divergencia_extrema_usa_xbrl(monkeypatch):
    # SNDK: feed 1.14B vs XBRL 142M (8x) → error de feed → usar XBRL, pero conflicted (no comprable).
    monkeypatch.setattr(bf.dp, "ensamblar", lambda tk, as_of=None: _pack(1_138_314_920, 142_289_365))
    d = bf._datos_de_pack("SNDK", as_of=date.today())
    assert d["acciones"] == 142_289_365          # XBRL, NO el feed basura
    assert d["datos_conflicted"] is True         # sigue bloqueada hasta reconciliar


def test_divergencia_de_split_normal_usa_feed(monkeypatch):
    # IESC: feed 42.4M vs XBRL 19.9M (~2x, split real no reflejado) → usar FEED (actual), conflicted.
    monkeypatch.setattr(bf.dp, "ensamblar", lambda tk, as_of=None: _pack(42_400_000, 19_900_000))
    d = bf._datos_de_pack("IESC", as_of=date.today())
    assert d["acciones"] == 42_400_000           # feed (post-split), como antes
    assert d["datos_conflicted"] is True


def test_dual_class_market_cap_precio_marca_conflicted(monkeypatch):
    # Dual-class (BELFB): feed/XBRL reportan UNA clase (~12,3M) pero market_cap refleja el TOTAL (A+B). El total
    # implícito (market_cap/precio = 14,4M) diverge >3% → se usa, PERO queda conflicted: es una aproximación, no la
    # reconciliación real por clase (auditoría IA1+IA2 2026-12-17: señal de reconciliación, no sustitución silenciosa).
    pack = _Pack([
        _Pt("shares_outstanding", 12_300_000, _Src("Yahoo Finance")),
        _Pt("shares_outstanding", 12_300_000, _Src("SEC XBRL (companyfacts)")),
        _Pt("precio", 210.0, _Src("Yahoo Finance")),
        _Pt("market_cap", 3_024_000_000.0, _Src("Yahoo Finance")),
        _Pt("liquidez", 5e8, _Src("SEC XBRL (companyfacts)")),
        _Pt("deuda_neta", 1e9, _Src("ev:v2")),
    ])
    monkeypatch.setattr(bf.dp, "ensamblar", lambda tk, as_of=None: pack)
    d = bf._datos_de_pack("BELFB", as_of=date.today())
    assert abs(d["acciones"] - 14_400_000) < 1           # total implícito A+B (no solo la Clase B)
    assert d["datos_conflicted"] is True                 # flag de reconciliación, no sustitución silenciosa


def test_sin_divergencia_usa_xbrl_limpio(monkeypatch):
    monkeypatch.setattr(bf.dp, "ensamblar", lambda tk, as_of=None: _pack(100_000_000, 100_000_000))
    d = bf._datos_de_pack("AAA", as_of=date.today())
    assert d["acciones"] == 100_000_000 and d["datos_conflicted"] is False


def _pack_iren(xbrl_known_at):
    # IREN 2026-12-21: feed = portada del 10-Q de nov-26 (424,4M); companyfacts solo trae el dei del 10-Q de may-26
    # (357,4M) porque los filings posteriores lo reportan con eje por clase. market_cap/precio ≈ 424,3M.
    return _Pack([
        _Pt("shares_outstanding", 424_357_381, _Src("Yahoo Finance")),
        _Pt("shares_outstanding", 357_378_674, _Src("SEC XBRL (companyfacts)"), known_at=xbrl_known_at),
        _Pt("precio", 13.767, _Src("Yahoo Finance")),
        _Pt("market_cap", 5_841_279_488, _Src("Yahoo Finance")),
        _Pt("liquidez", 5e8, _Src("SEC XBRL (companyfacts)")),
        _Pt("deuda_neta", 1e9, _Src("ev:v2")),
    ])


def test_xbrl_superado_por_filings_posteriores_usa_feed_sin_bloquear(monkeypatch):
    monkeypatch.setattr(bf.dp, "ensamblar", lambda tk, as_of=None: _pack_iren(date(2026, 5, 8)))
    d = bf._datos_de_pack("IREN", as_of=date(2026, 12, 21))
    assert d["acciones"] == 424_357_381                       # el conteo real (feed = portada del 10-Q)
    assert d["datos_conflicted"] is False                     # ya no inventa un "conteo no reconciliado"
    assert not any("no reconciliado" in m for m in d["motivos_conflicted"])


def test_xbrl_fresco_que_no_reconcilia_sigue_bloqueando(monkeypatch):
    # mismo desvío pero con el XBRL FRESCO (60 días): es una discrepancia real → conflicted como antes.
    monkeypatch.setattr(bf.dp, "ensamblar", lambda tk, as_of=None: _pack_iren(date(2026, 10, 22)))
    d = bf._datos_de_pack("IREN", as_of=date(2026, 12, 21))
    assert d["datos_conflicted"] is True
    assert any("no reconciliado" in m for m in d["motivos_conflicted"])


def test_xbrl_viejo_con_feed_basura_sigue_mandando_el_xbrl(monkeypatch):
    # SNDK (feed 8x): aunque el XBRL sea viejo, una divergencia absurda NO se resuelve a favor del feed.
    pack = _pack(1_138_314_920, 142_289_365)
    pack.puntos[1].known_at = date(2026, 5, 1)
    monkeypatch.setattr(bf.dp, "ensamblar", lambda tk, as_of=None: pack)
    d = bf._datos_de_pack("SNDK", as_of=date(2026, 12, 21))
    assert d["acciones"] == 142_289_365 and d["datos_conflicted"] is True
