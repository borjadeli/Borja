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
    fichas = {"NVDAQ": _ficha(nombre="Nvidia Corp")}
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
    news = {"EXE": [_news("EXE contract award DoD", "contrato")]}
    nr, ev = noticias_materiales(fichas, news_fn=lambda tk, nm: news.get(tk, []), hoy=HOY)
    assert nr == [] and len(ev) == 1 and fichas["EXE"].estado == "EN_REVISION"


def test_sin_fecha_se_incluye():
    fichas = {"LEU": _ficha()}
    it = SimpleNamespace(titulo="LEU guidance cut", categoria="negativo", url="u", keywords_match=[], publicado=None)
    nr, ev = noticias_materiales(fichas, news_fn=lambda tk, nm: [it], hoy=HOY)
    assert nr == ["LEU"] and ev[0].fecha == HOY.isoformat()


def test_fallo_de_rss_no_tumba_el_resto():
    fichas = {"A": _ficha(), "B": _ficha()}
    def news_fn(tk, nm):
        if tk == "A":
            raise RuntimeError("RSS caído")
        return [_news(f"Acme ({tk}) supply agreement signed", "contrato")]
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
    # y lo revisado de OTRO ticker no aplica acá (titular que nombra a los dos; revisado solo para NRG)
    revisadas = {"NRG": [{"titulo": "Short sellers circle NRG and VST"}]}
    fichas = {"VST": _ficha()}
    it = _news("Short sellers circle NRG and VST", "negativo")
    nr, _ = noticias_materiales(fichas, news_fn=lambda tk, nm: [it], hoy=HOY, revisadas=revisadas)
    assert nr == ["VST"]


def test_cargar_revisadas_tolera_archivo_ausente_o_roto(tmp_path):
    from backend.agentes.noticias_monitor import cargar_revisadas
    assert cargar_revisadas(tmp_path / "no.json") == {}
    (tmp_path / "roto.json").write_text("{no es json")
    assert cargar_revisadas(tmp_path / "roto.json") == {}
    (tmp_path / "ok.json").write_text('{"nrg": [{"titulo": "x"}]}')
    assert cargar_revisadas(tmp_path / "ok.json") == {"NRG": [{"titulo": "x"}]}


# --- el titular tiene que NOMBRAR a la empresa (~20 de 73 alertas del log hasta el 22-12 eran de otra empresa) -------

def _g(titulo, cat="negativo"):
    it = _news(titulo, cat)
    it.fuente = "Google News"
    return it


def test_titular_de_otra_empresa_no_marca_y_queda_en_descartados():
    """Caso HIMS 22-12: Google News devolvió una nota de Hepsiburada (HEPS) para "HIMS stock"."""
    fichas = {"HIMS": _ficha(nombre=None)}
    it = _g("Hepsiburada (HEPS) Stock May Be A Bargain Despite Nasdaq Delisting - Yahoo Finance")
    desc = []
    nr, ev = noticias_materiales(fichas, news_fn=lambda tk, nm: [it], hoy=HOY,
                                 nombres={"HIMS": ["Hims & Hers Health, Inc."]}, descartados=desc)
    assert nr == [] and ev == [] and fichas["HIMS"].estado == "VIGENTE"
    assert desc == [("HIMS", it.titulo)]


def test_nota_relacionada_del_feed_de_yahoo_no_marca():
    """El RSS de Yahoo por ticker mezcla notas de otras empresas (ERock bajo VST, SPXC bajo CARR)."""
    fichas = {"VST": _ficha(nombre=None), "CARR": _ficha(nombre=None)}
    news = {"VST": [_news("ERock (EROC) Faces Double Whammy From Investors, Short Seller", "negativo")],
            "CARR": [_news("SPXC Stock Slides 24% in Three Months: Is a Rebound Ahead?", "negativo")]}
    nr, ev = noticias_materiales(fichas, news_fn=lambda tk, nm: news[tk], hoy=HOY,
                                 nombres={"VST": ["Vistra Corp."], "CARR": ["Carrier Global"]})
    assert nr == [] and ev == []


def test_nombra_por_ticker_por_nombre_o_por_la_primera_palabra_distintiva():
    from backend.agentes.noticias_monitor import alias_empresa, nombra_empresa
    centrus = alias_empresa(["CENTRUS ENERGY CORP"])
    assert nombra_empresa("Centrus Accelerates Uranium Enrichment Buildout", "LEU", centrus)
    assert nombra_empresa("Should You Buy LEU After a 220% Surge?", "LEU", centrus)
    assert nombra_empresa("Marvell\u2019s CEO Sees a Line Out the Door", "MRVL", alias_empresa(["Marvell Technology, Inc."]))
    assert nombra_empresa("Can MP's Strategic Partnerships Fuel Its Rare Earth Ambitions?", "MP",
                          alias_empresa(["MP Materials Corp. / DE"]))
    assert nombra_empresa("Kulicke & Soffa wins order", "KLIC", alias_empresa(["Kulicke and Soffa Industries"]))
    # ticker en minúsculas o pegado a otra palabra no cuenta
    assert not nombra_empresa("Lemonade stand economics", "LMNDX", [])


def test_primera_palabra_generica_no_alcanza():
    """"Powell" (la Fed), "Constellation" (Constellation Energy), "Applied" (Applied Materials): hace falta el resto."""
    from backend.agentes.noticias_monitor import alias_empresa, nombra_empresa
    powl = alias_empresa(["Powell Industries"])
    assert not nombra_empresa("Powell says rates will stay higher", "POWL", powl)
    assert nombra_empresa("Powell Industries wins utility contract", "POWL", powl)
    csu = alias_empresa(["Constellation Software Inc."])
    assert not nombra_empresa("Constellation Energy signs supply agreement", "CSU.TO", csu)
    assert nombra_empresa("Constellation Software acquires vertical-market vendor", "CSU.TO", csu)
    assert nombra_empresa("CSU stock jumps on deal", "CSU.TO", csu)          # base del ticker extranjero
    assert not nombra_empresa("Super Bowl ads", "SMCI", alias_empresa(["Super Micro Computer, Inc."]))


def test_tickers_cortos_exigen_forma_de_ticker():
    from backend.agentes.noticias_monitor import alias_empresa, nombra_empresa
    s = alias_empresa(["SentinelOne, Inc."])
    assert not nombra_empresa("U.S. probe hits S&P names", "S", s)
    assert nombra_empresa("Short report on SentinelOne", "S", s)
    assert nombra_empresa("Hunterbrook shorts (S) on fraud claims", "S", s)
    assert nombra_empresa("NYSE: S falls after short report", "S", s)
    # dos letras en un titular todo en mayúsculas: "ON" es palabra
    assert not nombra_empresa("DEAL ON TRACK AFTER SUPPLY AGREEMENT", "ON", [])
    assert nombra_empresa("What Do ON Semiconductor (ON) Deals Mean?", "ON", [])
    # base numérica de un extranjero no vale sola
    assert not nombra_empresa("3445 units shipped", "3445.T", [])
    assert nombra_empresa("RS Technologies raises guidance", "3445.T", alias_empresa(["RS Technologies Co., Ltd."]))


def test_el_sufijo_de_fuente_de_google_no_cuenta_como_mencion():
    from backend.agentes.noticias_monitor import alias_empresa, nombra_empresa
    al = alias_empresa(["Benzinga Inc"])
    assert not nombra_empresa("Market wrap: chips slide - Benzinga", "BNZ", al, fuente="Google News")
    assert nombra_empresa("Benzinga raises prices - Reuters", "BNZ", al, fuente="Google News")


def test_news_fn_recibe_el_nombre_de_busqueda_sin_forma_legal():
    vistos = []
    fichas = {"HIMS": _ficha(nombre=None), "CSU.TO": _ficha(nombre=None), "ZZZ": _ficha(nombre=None)}
    noticias_materiales(fichas, news_fn=lambda tk, nm: vistos.append((tk, nm)) or [], hoy=HOY,
                        nombres={"HIMS": ["Hims & Hers Health, Inc."], "CSU.TO": ["Constellation Software Inc."]})
    assert dict(vistos) == {"HIMS": "Hims & Hers Health", "CSU.TO": "Constellation Software", "ZZZ": None}


def test_nombre_busqueda():
    from backend.agentes.noticias_monitor import nombre_busqueda
    assert nombre_busqueda("MP Materials Corp. / DE") == "MP Materials"
    assert nombre_busqueda("Nebius Group N.V.") == "Nebius"
    assert nombre_busqueda("BEL FUSE INC /NJ") == "BEL FUSE"
    assert nombre_busqueda("") is None and nombre_busqueda(None) is None


def test_cargar_nombres_roster_sec_y_yahoo_con_cache(tmp_path):
    from backend.agentes.noticias_monitor import cargar_nombres
    cache = tmp_path / "nombres.json"
    llamadas = []

    def yahoo(tk):
        llamadas.append(tk)
        return {"CSU.TO": "Constellation Software Inc."}.get(tk)

    def sec(tk):
        if tk == "BOOM":
            raise RuntimeError("SEC caída")
        return {"HIMS": "Hims & Hers Health, Inc.", "MP": "MP Materials Corp. / DE"}.get(tk)

    kw = dict(nx_fn=lambda: {"MP": "MP Materials"}, sec_fn=sec, yahoo_fn=yahoo, cache_path=cache, hoy=HOY)
    out = cargar_nombres(["MP", "HIMS", "CSU.TO", "BOOM"], **kw)
    assert out["MP"] == ["MP Materials", "MP Materials Corp. / DE"]
    assert out["HIMS"] == ["Hims & Hers Health, Inc."]
    assert out["CSU.TO"] == ["Constellation Software Inc."]
    assert "BOOM" not in out                                  # fuente caída → sin nombre, sin error
    assert llamadas == ["CSU.TO", "BOOM"]                     # Yahoo solo para las que no tienen nombre
    # 2ª corrida: CSU.TO sale de la cache; BOOM (sin nombre en Yahoo) se vuelve a intentar
    llamadas.clear()
    assert cargar_nombres(["CSU.TO", "BOOM"], **kw)["CSU.TO"] == ["Constellation Software Inc."]
    assert llamadas == ["BOOM"]
    # a los 30+ días se refresca
    llamadas.clear()
    cargar_nombres(["CSU.TO"], **{**kw, "hoy": date(2027, 1, 15)})
    assert llamadas == ["CSU.TO"]


def test_cargar_nombres_roster_caido_no_rompe(tmp_path):
    from backend.agentes.noticias_monitor import cargar_nombres

    def nx_roto():
        raise RuntimeError("DB bloqueada")

    out = cargar_nombres(["HIMS"], nx_fn=nx_roto, sec_fn=lambda tk: "Hims & Hers Health, Inc.",
                         yahoo_fn=lambda tk: None, cache_path=tmp_path / "c.json", hoy=HOY)
    assert out == {"HIMS": ["Hims & Hers Health, Inc."]}


def test_consulta_de_google_codifica_el_ampersand(monkeypatch):
    from backend.services import news
    urls = []
    monkeypatch.setattr(news, "_http_get", lambda url: urls.append(url) or None)
    news.fetch_google_news("HIMS", "Hims & Hers Health")
    assert "%26" in urls[0] and "&hl=en-US" in urls[0]
    assert "q=%22Hims+%26+Hers+Health%22+OR+HIMS+stock" in urls[0]


def test_titulo_sec_por_ticker(monkeypatch):
    from backend.services import edgar
    monkeypatch.setattr(edgar, "_titulos_cache", None)
    monkeypatch.setattr(edgar, "_company_tickers_raw", lambda: {
        "0": {"cik_str": 1, "ticker": "HIMS", "title": "Hims & Hers Health, Inc."},
        "1": {"cik_str": 2, "ticker": "BRK-B", "title": "BERKSHIRE HATHAWAY INC"}})
    assert edgar.get_company_title("hims") == "Hims & Hers Health, Inc."
    assert edgar.get_company_title("BRK.B") == "BERKSHIRE HATHAWAY INC"
    assert edgar.get_company_title("CSU.TO") is None


def test_titular_recortado_del_motivo_igual_cuenta_como_revisado():
    # el motivo de EN_REVISION guarda el titular recortado a 120 caracteres (puede cortar una palabra)
    largo = "AeroVironment Holders Got Wrong Before The Slide, and What the Next Two Quarters of Switchblade Deliveries Will Show"
    revisadas = {"AVAV": [{"titulo": largo[:120 - 15]}]}
    fichas = {"AVAV": _ficha(nombre="AeroVironment")}
    nr, ev = noticias_materiales(fichas, news_fn=lambda tk, nm: [_news(largo, "negativo")], hoy=HOY,
                                 revisadas=revisadas)
    assert nr == [] and fichas["AVAV"].estado == "VIGENTE"
    # cortado a mitad de palabra: el prefijo exacto alcanza si es largo (≥60 caracteres normalizados)
    revisadas = {"AVAV": [{"titulo": largo[:79]}]}
    assert largo[78] != " " and largo[79] != " "              # corta "Quarters" por la mitad
    fichas = {"AVAV": _ficha(nombre="AeroVironment")}
    nr, _ = noticias_materiales(fichas, news_fn=lambda tk, nm: [_news(largo, "negativo")], hoy=HOY,
                                revisadas=revisadas)
    assert nr == []


def test_registrar_revisada_es_idempotente(tmp_path):
    from backend.agentes.noticias_monitor import cargar_revisadas, registrar_revisada
    p = tmp_path / "rev.json"
    assert registrar_revisada("avav", "What AeroVironment Holders Got Wrong", motivo="m", por="goteo", path=p)
    assert not registrar_revisada("AVAV", "What AeroVironment Holders Got Wrong", motivo="m", por="goteo", path=p)
    assert [r["titulo"] for r in cargar_revisadas(p)["AVAV"]] == ["What AeroVironment Holders Got Wrong"]
