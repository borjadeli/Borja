"""Monitor de noticias (prensa) → EN_REVISION. Núcleo puro, news_fn inyectado (sin red)."""
from datetime import date, datetime, timedelta
from types import SimpleNamespace

from backend.agentes.noticias_monitor import noticias_materiales

HOY = date(2026, 12, 2)


def _ficha(estado="VIGENTE", conocido_hasta="2026-11-01", fecha_deep=None, nombre="X Corp"):
    return SimpleNamespace(estado=estado, conocido_hasta=conocido_hasta, fecha_deep=fecha_deep, nombre=nombre)


def _news(titulo, cat, dias_atras=0, kw=None):
    return SimpleNamespace(titulo=titulo, categoria=cat, url=f"http://x/{titulo}",
                           keywords_match=kw or [], publicado=datetime(2026, 12, 2, 12, 0) - timedelta(days=dias_atras))


def test_noticia_material_nueva_marca_en_revision():
    fichas = {"NVDAQ": _ficha()}
    news = {"NVDAQ": [_news("Nvidia cancels supply agreement", "negativo", kw=["contract"])]}
    nr, ev = noticias_materiales(fichas, news_fn=lambda tk, nm: news.get(tk, []), hoy=HOY)
    assert nr == ["NVDAQ"]
    assert fichas["NVDAQ"].estado == "EN_REVISION"
    assert len(ev) == 1 and ev[0].categoria == "negativo"


def test_noticia_vieja_anterior_al_deep_se_ignora():
    # el deep ya vio hasta el 2026-12-01; una noticia del 2026-11-20 ya está digerida
    fichas = {"MP": _ficha(fecha_deep="2026-12-01")}
    news = {"MP": [_news("MP supply agreement", "contrato", dias_atras=12)]}
    nr, ev = noticias_materiales(fichas, news_fn=lambda tk, nm: news.get(tk, []), hoy=HOY)
    assert nr == [] and ev == [] and fichas["MP"].estado == "VIGENTE"


def test_noticia_no_material_se_ignora():
    fichas = {"S": _ficha()}
    news = {"S": [_news("earnings call scheduled", None), _news("CEO insider selling", "insider")]}
    nr, ev = noticias_materiales(fichas, news_fn=lambda tk, nm: news.get(tk, []), hoy=HOY)
    assert nr == [] and ev == [] and fichas["S"].estado == "VIGENTE"


def test_no_vigente_registra_evento_pero_no_remarca():
    # una ficha que ya estaba EN_REVISION: la noticia queda registrada pero el estado no cambia (ni la re-lista)
    fichas = {"EXE": _ficha(estado="EN_REVISION")}
    news = {"EXE": [_news("contract award DoD", "contrato")]}
    nr, ev = noticias_materiales(fichas, news_fn=lambda tk, nm: news.get(tk, []), hoy=HOY)
    assert nr == [] and len(ev) == 1 and fichas["EXE"].estado == "EN_REVISION"


def test_sin_fecha_se_incluye():
    fichas = {"LEU": _ficha()}
    it = SimpleNamespace(titulo="guidance cut", categoria="negativo", url="u", keywords_match=[], publicado=None)
    nr, ev = noticias_materiales(fichas, news_fn=lambda tk, nm: [it], hoy=HOY)
    assert nr == ["LEU"] and ev[0].fecha == HOY.isoformat()


def test_fallo_de_rss_no_tumba_el_resto():
    fichas = {"A": _ficha(), "B": _ficha()}
    def news_fn(tk, nm):
        if tk == "A":
            raise RuntimeError("RSS caído")
        return [_news("supply agreement signed", "contrato")]
    nr, ev = noticias_materiales(fichas, news_fn=news_fn, hoy=HOY)
    assert nr == ["B"] and len(ev) == 1


# --- titulares YA REVISADOS (auditoría tanda 3, B1: NRG/Trefis volvía a EN_REVISION en cada corrida) ---------------

def test_titular_revisado_no_reabre_la_ficha_por_ninguna_de_las_dos_fuentes():
    """La misma nota llega por Yahoo (sin sufijo) y por Google News (" - Trefis", otra URL): ninguna reabre."""
    revisadas = {"NRG": [{"titulo": "What Would A Short Seller Say About NRG Energy?", "url": "https://trefis/x"}]}
    yahoo = _news("What Would A Short Seller Say About NRG Energy?", "negativo")
    google = _news("What Would A Short Seller Say About NRG Energy? - Trefis", "negativo")
    for it in (yahoo, google):
        fichas = {"NRG": _ficha()}
        nr, ev = noticias_materiales(fichas, news_fn=lambda tk, nm: [it], hoy=HOY, revisadas=revisadas)
        assert nr == [] and ev == [] and fichas["NRG"].estado == "VIGENTE"


def test_titular_revisado_no_tapa_uno_nuevo():
    revisadas = {"NRG": [{"titulo": "What Would A Short Seller Say About NRG Energy?"}]}
    nuevo = _news("NRG discloses SEC investigation", "negativo")
    fichas = {"NRG": _ficha()}
    nr, _ = noticias_materiales(fichas, news_fn=lambda tk, nm: [nuevo], hoy=HOY, revisadas=revisadas)
    assert nr == ["NRG"] and fichas["NRG"].estado == "EN_REVISION"
    # y lo revisado de OTRO ticker no aplica acá
    fichas = {"VST": _ficha()}
    it = _news("What Would A Short Seller Say About NRG Energy?", "negativo")
    nr, _ = noticias_materiales(fichas, news_fn=lambda tk, nm: [it], hoy=HOY, revisadas=revisadas)
    assert nr == ["VST"]


def test_cargar_revisadas_tolera_archivo_ausente_o_roto(tmp_path):
    from backend.agentes.noticias_monitor import cargar_revisadas
    assert cargar_revisadas(tmp_path / "no.json") == {}
    (tmp_path / "roto.json").write_text("{no es json")
    assert cargar_revisadas(tmp_path / "roto.json") == {}
    (tmp_path / "ok.json").write_text('{"nrg": [{"titulo": "x"}]}')
    assert cargar_revisadas(tmp_path / "ok.json") == {"NRG": [{"titulo": "x"}]}
