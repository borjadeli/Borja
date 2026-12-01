"""Inbox de discovery (doc 90): una mención de una cuenta seguida es un LEAD (no evidencia) → ResearchQueue. $0."""
from backend.agentes.inbox_discovery import (extraer_tickers, leads_pendientes, procesar_post)


def test_extrae_cashtags_y_descarta_jerga():
    # cashtags explícitos = tickers; la jerga ($AI, $CEO, $US) se descarta.
    txt = "Me gusta $OKLO y $SMR acá. Ojo con $AI y $CEO que no son tickers."
    assert extraer_tickers(txt) == ["OKLO", "SMR"]


def test_token_suelto_solo_si_es_conocido():
    # 'MP' suelto (sin $) solo cuenta si está en el universo conocido; 'CEO' nunca.
    txt = "MP sigue barata, el CEO compró. RKLB también."
    assert extraer_tickers(txt, conocidos={"MP"}) == ["MP"]           # RKLB sin $ y no conocido → no entra
    assert extraer_tickers(txt, conocidos={"MP", "RKLB"}) == ["MP", "RKLB"]
    assert extraer_tickers(txt) == []                                 # sin universo, un token suelto no se asume ticker


def test_cashtag_con_sufijo_de_mercado():
    # ADR/extranjera con sufijo de mercado ($ASML.AS → ASML). Los tickers NUMÉRICOS ($7203 Tokio) se dejan fuera a
    # propósito: chocan con montos en dólares ($100) → el operador los agrega a mano si hace falta.
    assert extraer_tickers("mirá $ASML.AS y $BABA") == ["ASML", "BABA"]
    assert extraer_tickers("subió $100 y vale $50") == []            # montos, no tickers


def test_lead_nuevo_se_encola_conocido_no(tmp_path):
    encolados = []
    def _encolar(tk, *, origen, prioridad, motivo):
        encolados.append((tk, origen, prioridad))
    # OKLO ya en universo → conocido (no encola); XYZ nuevo → lead (encola P2 con origen inbox:Moody).
    res = procesar_post(texto="banco $OKLO y encontré $XYZ", fuente="Moody", universo={"OKLO"},
                        fecha="2026-12-01", encolar_fn=_encolar, path=tmp_path / "ib.jsonl")
    assert res.leads == ["XYZ"] and res.conocidos == ["OKLO"]
    assert encolados == [("XYZ", "inbox:Moody", "P2")]               # la mención es el ORIGEN, no evidencia


def test_mencion_social_nunca_es_evidencia_solo_origen(tmp_path):
    # el motivo encolado deja claro que viene de una cuenta (no es una fuente primaria).
    motivos = []
    procesar_post(texto="$NUEVA brutal", fuente="Shawarma Capital", universo=set(),
                  fecha="2026-12-01", url="https://x.com/x/1", encolar_fn=lambda tk, **k: motivos.append(k["motivo"]),
                  path=tmp_path / "ib.jsonl")
    assert "Shawarma Capital" in motivos[0] and "2026-12-01" in motivos[0]


def test_leads_pendientes_ordena_por_fuentes_distintas(tmp_path):
    p = tmp_path / "ib.jsonl"
    # ABC lo nombran 2 cuentas distintas; DEF una sola (3 veces). ABC debe ir primero (fuentes independientes > repetición).
    procesar_post(texto="$ABC", fuente="Moody", universo=set(), fecha="2026-11-30", path=p)
    procesar_post(texto="$ABC", fuente="PhotonCap", universo=set(), fecha="2026-12-01", path=p)
    for _ in range(3):
        procesar_post(texto="$DEF", fuente="Moody", universo=set(), fecha="2026-12-01", path=p)
    filas = leads_pendientes(p)
    assert filas[0]["ticker"] == "ABC" and filas[0]["n_fuentes"] == 2
    assert filas[1]["ticker"] == "DEF" and filas[1]["n_fuentes"] == 1 and filas[1]["menciones"] == 3


def test_sin_tickers_no_rompe(tmp_path):
    res = procesar_post(texto="gran día para el sector sin nombres", fuente="Moody", universo={"OKLO"},
                        path=tmp_path / "ib.jsonl")
    assert res.leads == [] and res.conocidos == []
