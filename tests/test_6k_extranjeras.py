"""6-K / 20-F / 40-F de extranjeras en el poller (auditoría tanda 2, punto 8 — caso ERO)."""
from datetime import datetime
from types import SimpleNamespace as NS

from backend.agentes.event_monitor import clasificar_filing
from backend.services import edgar


def _fila(desc, doc, tipo):
    return (f'<tr><td scope="row">{desc}</td>\n<td scope="row"><a href="/x/{doc}">{doc}</a></td>\n'
            f'<td scope="row">{tipo}</td></tr>')


def test_6k_trimestral_de_ero_por_el_indice():
    idx = (_fila("", "ero-2026q3x6k.htm", "6-K") + _fila("EX-99.1", "erocopper-mdax2026q3.htm", "EX-99.1")
           + _fila("EX-99.2", "erocopper-fsx2026q3.htm", "EX-99.2"))
    assert edgar._clasificar_6k(idx, lambda n: "") == "FS"


def test_comunicado_suelto_no_es_financiero_y_la_asamblea_tampoco():
    pr = _fila("FORM 6-K", "f6k_122026.htm", "6-K") + _fila("PRESS RELEASE", "exh_991.htm", "EX-99.1")
    assert edgar._clasificar_6k(pr, lambda n: "Update on the Tucumã Operation. pH reading…") == ""
    agm = (_fila("", "erocopper-6xkx2026xmanagem.htm", "6-K") + _fila("EX-99.1", "noticeofmeeting.htm", "EX-99.1")
           + _fila("EX-99.2", "circular.htm", "EX-99.2") + _fila("EX-99.3", "proxy.htm", "EX-99.3"))
    assert edgar._clasificar_6k(agm, lambda n: "Notice of annual general meeting") == ""   # 3+ exhibits ≠ financiero


def test_exhibit_generico_se_lee_y_se_clasifica_por_contenido():
    idx = _fila("FORM 6-K", "x_6k.htm", "6-K") + _fila("EXHIBIT 99.1", "x_ex99-1.htm", "EX-99.1")
    leidos = []

    def _leer(n):
        leidos.append(n)
        return "Condensed consolidated interim … for the six months ended June 30 … statement of financial position"
    assert edgar._clasificar_6k(idx, _leer) == "FS" and leidos == ["x_ex99-1.htm"]
    assert edgar._clasificar_6k(idx, lambda n: "for the six months ended June 30") == ""     # 1 sola marca: no


def test_tiers_de_formularios_extranjeros():
    assert clasificar_filing("6-K", "FS")[0] == "REVISION"
    assert clasificar_filing("6-K", "")[0] == "TRIAGE"
    assert clasificar_filing("40-F")[0] == "REVISION" and clasificar_filing("20-F")[0] == "REVISION"
    assert clasificar_filing("F-1")[0] == "DILUCION" and clasificar_filing("F-3")[0] == "DILUCION"


def test_filings_poller_marca_los_6k_y_un_error_cierra_solo_ese_nombre(monkeypatch):
    fl = [NS(tipo="6-K", accession_number="a1", items="", fecha=datetime(2026, 12, 21)),
          NS(tipo="6-K", accession_number="a2", items="", fecha=datetime(2026, 12, 22)),
          NS(tipo="8-K", accession_number="a3", items="8.01", fecha=datetime(2026, 12, 22))]
    pedidos = {}
    monkeypatch.setattr(edgar, "get_recent_filings", lambda tk, tipos, dias: pedidos.setdefault("tipos", tipos) and fl)

    def _clase(tk, accn):
        if accn == "a2":
            raise RuntimeError("404 del índice")
        return ""
    monkeypatch.setattr(edgar, "clase_6k", _clase)
    out = edgar.filings_poller("ERO", dias=7)
    assert {"6-K", "20-F", "40-F", "F-1", "F-3"} <= set(pedidos["tipos"])
    assert [f.items for f in out] == ["", "FS", "8.01"]          # el que falló → como de resultados (fail-closed)
