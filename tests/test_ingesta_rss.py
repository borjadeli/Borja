"""Ingesta automática de Substack/RSS del roster (doc 90): parseo + cursor + límite de backfill. Sin red."""
from datetime import date

from backend.agentes.ingesta_rss import ingerir_fuente, ingerir_roster, parsear_feed

# Feed Substack mínimo: dos posts con cashtags, content:encoded (HTML) + pubDate RFC822.
_FEED = """<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:content="http://purl.org/rss/1.0/modules/content/">
<channel><title>Moody</title>
  <item>
    <title>Nueva tesis: $SOI</title>
    <link>https://moodywriter13.substack.com/p/soitec</link>
    <pubDate>Mon, 01 Dec 2026 12:00:00 GMT</pubDate>
    <content:encoded><![CDATA[<p>Me gusta <b>$SOI</b> y también $SIVE acá.</p>]]></content:encoded>
  </item>
  <item>
    <title>Post viejo $OKLO</title>
    <link>https://moodywriter13.substack.com/p/oklo</link>
    <pubDate>Sat, 01 Nov 2025 12:00:00 GMT</pubDate>
    <content:encoded><![CDATA[<p>$OKLO sigue barata</p>]]></content:encoded>
  </item>
</channel></rss>"""


def test_parsear_feed_saca_titulo_cuerpo_y_fecha():
    posts = parsear_feed(_FEED)
    assert len(posts) == 2
    p = posts[0]
    assert "SOI" in p.texto and "Nueva tesis" in p.titulo and p.fecha == "2026-12-01"
    assert "<b>" not in p.texto                      # el HTML se limpió
    assert p.url.endswith("/soitec")


def test_ingerir_fuente_primera_vez_respeta_backfill():
    # 1ª corrida (sin cursor): solo procesa lo de los últimos `dias_backfill` días → el post de 2025 queda afuera.
    encolados = []
    nuevos, cursor = ingerir_fuente("Moody", "u", universo=set(), encolar_fn=lambda tk, **k: encolados.append(tk),
                                    cursor=None, dias_backfill=21, hoy=date(2026, 12, 2),
                                    http_fn=lambda u: _FEED, path="/tmp/claude_test_rss.jsonl")
    assert [p.titulo for p in nuevos] == ["Nueva tesis: $SOI"]       # solo el reciente
    assert "SOI" in encolados and "SIVE" in encolados and "OKLO" not in encolados
    assert cursor == posts_ts(_FEED)                                 # cursor = el post más nuevo


def test_ingerir_fuente_con_cursor_solo_lo_posterior():
    # con un cursor justo antes del post de dic, ese es el único nuevo; el de nov queda afuera.
    cursor_previo = "2026-11-30T00:00:00+00:00"
    nuevos, _ = ingerir_fuente("Moody", "u", universo=set(), encolar_fn=None, cursor=cursor_previo,
                               http_fn=lambda u: _FEED, path="/tmp/claude_test_rss.jsonl")
    assert [p.titulo for p in nuevos] == ["Nueva tesis: $SOI"]


def test_ingerir_fuente_sin_novedades_no_procesa():
    # cursor en el futuro → ningún post nuevo.
    nuevos, cur = ingerir_fuente("Moody", "u", universo=set(), cursor="2027-01-01T00:00:00+00:00",
                                 http_fn=lambda u: _FEED, path="/tmp/claude_test_rss.jsonl")
    assert nuevos == []


def test_ingerir_fuente_feed_caido_no_rompe():
    nuevos, cur = ingerir_fuente("X", "u", universo=set(), cursor="c", http_fn=lambda u: None)
    assert nuevos == [] and cur == "c"


def test_ingerir_roster_persiste_cursor_y_aisla_fallos(tmp_path):
    roster = [{"nombre": "Moody", "rss": "u1"}, {"nombre": "SinRSS", "rss": None},
              {"nombre": "Rota", "rss": "u2"}]
    def _http(u):
        if u == "u2":
            raise RuntimeError("feed roto")
        return _FEED
    cur_path = tmp_path / "cur.json"
    res = ingerir_roster(universo=set(), roster=roster, http_fn=_http, hoy=date(2026, 12, 2),
                         cursor_path=cur_path, log_path=tmp_path / "ib.jsonl")
    assert res["Moody"] == 1 and res["Rota"] == -1 and "SinRSS" not in res   # sin rss se saltea
    import json
    assert "Moody" in json.loads(cur_path.read_text())                       # cursor persistido


def posts_ts(xml):
    return max(p.ts for p in parsear_feed(xml))


def test_ingiere_loguea_post_para_digest_aunque_no_haya_cashtags(tmp_path):
    # autor de prosa sin cashtags: no encola nada (cero ruido) pero el POST queda logueado para leerlo.
    from backend.agentes.inbox_discovery import posts_recientes
    feed = """<?xml version="1.0"?><rss version="2.0"><channel>
      <item><title>Guillotines and Gigawatts</title><link>http://x/p/1</link>
      <pubDate>Mon, 01 Dec 2026 12:00:00 GMT</pubDate>
      <description>Marvell and Credo earnings, no cashtags here</description></item>
    </channel></rss>"""
    encolados = []
    log = tmp_path / "ib.jsonl"
    nuevos, _ = ingerir_fuente("Irrational Analysis", "u", universo=set(),
                               encolar_fn=lambda tk, **k: encolados.append(tk), cursor=None,
                               hoy=date(2026, 12, 2), http_fn=lambda u: feed, path=log)
    assert encolados == []                                  # prosa sin cashtags → NADA a research (cero ruido)
    posts = posts_recientes(log)
    assert len(posts) == 1 and posts[0]["titulo"] == "Guillotines and Gigawatts" and posts[0]["n_tickers"] == 0
