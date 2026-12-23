"""Fichas EN_REVISION por un motivo CONCRETO se arreglan sin deep nuevo (operador 2026-12-22).

Casos reales del 22-12 (10 fichas trabadas): puente↔memo (BELFB/LMND/VST/NRG/SHMD/HIMS → test_ficha.py), deuda del
inventario citada al filing (S → test_ficha.py), y acá:
- VST: salidas de caja posteriores al balance mayores que la caja (no es error de escala) → se aplican.
- MTZ: balance desactualizado por 8-K posteriores al XBRL que el deep YA leyó y reconcilió → no bloquea.
- SYM: conteo de acciones reconciliado por CLASE (portada) ≈ market cap/precio → el feed de una sola clase no bloquea.
- POET: número central de un EX-99 de un 6-K (MD&A) contrastado TEXTUAL contra el documento de la SEC.
"""
from dataclasses import dataclass, field
from datetime import date, datetime, timezone

from backend.agentes import schemas as sc
from backend.agentes.data_pack import fuente_consistencia
from backend.agentes.ficha import aplicar_ajustes_balance, backfill_desde_dossier, balance_cubierto_por_deep
from backend.agentes.provenance import DataKind, DataPoint, Source
from backend.agentes.verificador import contraste_documental, numero_en_documento

SEC_8K = "https://www.sec.gov/Archives/edgar/data/15615/000119312526470279/d174795d8k.htm"


# ------------------------------------------------------------------ stubs mínimos (mismo estilo que test_ficha)

@dataclass
class _Inv:
    analyst_classification: str = "satelite"


@dataclass
class _E:
    nombre: str
    metrica_terminal: float
    multiplo_salida: float
    anios: int
    prob: float


@dataclass
class _Fals:
    afirmacion: str = "no llega"
    fecha_limite: str = "2027-06-30"


@dataclass
class _Meta:
    created_at: datetime


@dataclass
class _Claim:
    source_url: str | None = None


@dataclass
class _D:
    escenarios: list
    ajustes_balance: list = field(default_factory=list)
    instrumentos: list = field(default_factory=list)
    claims: list = field(default_factory=list)
    invertibilidad: _Inv = field(default_factory=_Inv)
    falsador: object = field(default_factory=_Fals)
    dilucion_esperada_pct: float = 0.0
    negocio_y_posicion_cuello: str = "x"
    variant: object = None
    memo: str | None = None
    meta: object = None


def _esc():
    return [_E("bear", 3e9, 6, 3, 0.25), _E("base", 6e9, 8, 3, 0.5), _E("bull", 7e9, 10, 3, 0.25)]


def _aj(tipo, monto, url=SEC_8K):
    return sc.AjusteBalance(concepto=f"{tipo} {monto:.0f}", tipo=tipo, monto_usd=monto, source_url=url)


# ------------------------------------------------------------------ VST: salidas de caja post-balance > caja

def test_salidas_de_caja_mayores_que_la_caja_se_aplican_como_deuda():
    # VST real: Cogentrix $2.200M + redención preferidas $1.000M + $1.000M = $4.200M vs caja del pack $2.743M (1,5×).
    d = _D(_esc(), [_aj("caja_no_disponible", 2.2e9), _aj("caja_no_disponible", 1.0e9),
                    _aj("caja_no_disponible", 1.0e9)])
    dn, acc, caja, reg, mot = aplicar_ajustes_balance(d, deuda_neta=18e9, acciones=339e6, caja=2.743e9)
    assert mot == []                                     # no es error de escala → no bloquea
    assert abs(dn - (18e9 + 4.2e9)) < 1                  # la deuda neta sube por el TOTAL
    assert caja == 0.0                                   # la caja no queda negativa
    assert all(r["aplicado"] for r in reg) and any("entra como deuda neta" in (r.get("nota") or "") for r in reg)


def test_salidas_de_caja_mayores_dan_ficha_vigente_con_nota():
    d = _D(_esc(), [_aj("caja_no_disponible", 4.2e9)])
    f = backfill_desde_dossier("VST", d, deuda_neta=18e9, acciones=339e6, precio=150.0, caja=2.743e9)
    assert f.estado == "VIGENTE" and not f.datos_conflicted
    assert f.caja == 0.0 and abs(f.deuda_neta - 22.2e9) < 1
    assert sum("entra como deuda neta" in n for n in f.notas_verificador) == 1
    # con VARIOS ajustes de caja (caso VST: 3) la nota sale UNA vez, no una por ajuste
    d3 = _D(_esc(), [_aj("caja_no_disponible", 2.2e9), _aj("caja_no_disponible", 1.0e9),
                     _aj("caja_no_disponible", 1.0e9)])
    f3 = backfill_desde_dossier("VST", d3, deuda_neta=18e9, acciones=339e6, precio=150.0, caja=2.743e9)
    assert sum("entra como deuda neta" in n for n in f3.notas_verificador) == 1


def test_caja_no_disponible_10x_sigue_siendo_error_de_escala():
    # el error de escala real es de ÓRDENES de magnitud (miles de millones escritos como millones…) → sigue bloqueando.
    d = _D(_esc(), [_aj("caja_no_disponible", 40e9)])
    dn, acc, caja, reg, mot = aplicar_ajustes_balance(d, deuda_neta=-2e9, acciones=100e6, caja=2e9)
    assert dn == -2e9 and caja == 2e9 and mot and reg[0]["aplicado"] is False


def test_caja_negativa_de_origen_no_se_toca_sin_ajustes():
    dn, acc, caja, reg, mot = aplicar_ajustes_balance(_D(_esc()), deuda_neta=1e9, acciones=1e8, caja=-5e6)
    assert caja == -5e6 and reg == [] and mot == []


# ------------------------------------------------------------------ MTZ: balance desactualizado ya cubierto por el deep

_MEMO_MTZ = ("**Frescura:** 10-Q 3T26, 8-K 2026-11-20 (préstamo 364 días/Murphy), 424B5 2026-11-30, 8-K 2026-12-01 y\n"
             "2026-12-07 (notas 2030/2034).\n- **8-K 2026-12-07 (1.01/2.03) — cierre de las notas: MATERIAL.**")
_EV_MTZ = [{"fecha": "2026-11-20", "accn": "0001193125-26-470279"},
           {"fecha": "2026-12-07", "accn": "0001193125-26-489854"}]


def _d_mtz(memo=_MEMO_MTZ, creado=datetime(2026, 12, 21, 21, 30, tzinfo=timezone.utc), ajustes=None):
    return _D(_esc(), ajustes_balance=ajustes or [], memo=memo, meta=_Meta(creado))


def test_balance_cubierto_si_el_memo_cita_los_8k():
    ok, det = balance_cubierto_por_deep(_d_mtz(), _EV_MTZ)
    assert ok and "2026-11-20" in det and "2026-12-07" in det


def test_balance_no_cubierto_si_el_deep_es_anterior_al_8k():
    ok, _ = balance_cubierto_por_deep(_d_mtz(creado=datetime(2026, 12, 2, tzinfo=timezone.utc)), _EV_MTZ)
    assert not ok                                        # el 8-K del 07-12 salió DESPUÉS del deep: no pudo verlo


def test_balance_no_cubierto_si_falta_un_8k():
    memo = "8-K 2026-11-20 (préstamo Murphy)."           # no menciona el del 07-12
    ok, _ = balance_cubierto_por_deep(_d_mtz(memo=memo), _EV_MTZ)
    assert not ok


def test_balance_cubierto_por_accession_en_las_fuentes():
    d = _d_mtz(memo="", ajustes=[_aj("pasivo_tipo_deuda", 1.25e9, url=SEC_8K)])     # 000119312526470279 en la URL
    ok, _ = balance_cubierto_por_deep(d, [_EV_MTZ[0]])
    assert ok


def test_fecha_suelta_en_el_memo_sin_8k_cerca_no_alcanza():
    memo = "El 2026-11-20 el CEO habló en una conferencia sobre el backlog y la estrategia de largo plazo."
    ok, _ = balance_cubierto_por_deep(_d_mtz(memo=memo), [_EV_MTZ[0]])
    assert not ok


def test_flag_de_balance_trae_los_8k_estructurados():
    class _F:
        def __init__(self, items, fecha, accn):
            self.items, self.fecha, self.accession_number = items, fecha, accn
    xbrl = Source(name="EDGAR XBRL companyfacts", document_type="xbrl")
    puntos = [DataPoint(entity="X", metric="cash", value=1e9, unit="USD", source=xbrl, known_at=date(2026, 10, 29))]
    filings = [_F("1.01,2.03", date(2026, 11, 20), "0001193125-26-470279"),
               _F("1.01", date(2026, 12, 1), "0001193125-26-483788"),          # solo 1.01 → no es duro
               _F("1.01,2.03", date(2026, 12, 7), "0001193125-26-489854")]
    f = {p.metric: p for p in fuente_consistencia("X", date(2026, 12, 22), puntos, filings_fn=lambda t: filings)}
    refs = f["flag_balance_desactualizado"].input_refs
    assert sorted(refs) == ["2026-11-20|0001193125-26-470279", "2026-12-07|0001193125-26-489854"]


def test_escribir_ficha_saca_solo_el_motivo_de_balance_cubierto(tmp_path):
    from backend.agentes.ficha_store import StoreFichas, escribir_ficha_desde_dossier
    store = StoreFichas(tmp_path / "f.json")
    datos = {"acciones": 80e6, "deuda_neta": 3.7e9, "caja": 0.48e9, "precio": 191.0, "datos_conflicted": True,
             "motivos_conflicted": ["flags del pack: flag_balance_desactualizado"], "balance_8k_posteriores": _EV_MTZ}
    f = escribir_ficha_desde_dossier("MTZ", _d_mtz(), "pass", datos=datos, store=store)
    assert f.estado == "VIGENTE" and not f.datos_conflicted
    assert any("los\nleyó" in n or "los leyó" in n for n in f.notas_verificador)
    # si además queda OTRO motivo de datos, la ficha sigue trabada por ese (solo se saca el del balance)
    datos2 = dict(datos, motivos_conflicted=["flags del pack: flag_balance_desactualizado",
                                             "deuda o liquidez AUSENTE en el pack (se sustituiría por 0)"])
    f2 = escribir_ficha_desde_dossier("MTZ", _d_mtz(), "pass", datos=datos2, store=store)
    assert f2.estado == "EN_REVISION" and f2.motivos_revision == ["deuda o liquidez AUSENTE en el pack (se sustituiría por 0)"]
    # y si el deep NO cubrió los 8-K, el motivo queda
    f3 = escribir_ficha_desde_dossier("MTZ", _d_mtz(memo="sin mención"), "pass", datos=datos, store=store)
    assert f3.estado == "EN_REVISION" and "flags del pack: flag_balance_desactualizado" in f3.motivos_revision


# ------------------------------------------------------------------ SYM: conteo reconciliado por clase

class _Pack:
    def __init__(self, puntos):
        self.puntos = puntos


def _pts_sym(portada_total=605_703_440.0, flags=("flag_market_cap_no_reconcilia",)):
    yahoo = Source(name="Yahoo Finance", document_type="api")
    port = Source(name="SEC XBRL (portada 10-K, suma de clases)", document_type="10-K")
    calc = Source(name="calc", document_type="calculadora")
    hoy = date(2026, 12, 22)
    pts = [DataPoint(entity="SYM", metric="precio", value=34.42, unit="USD", source=yahoo, known_at=hoy),
           DataPoint(entity="SYM", metric="shares_outstanding", value=130_791_113.0, unit="shares", source=yahoo,
                     known_at=hoy),
           DataPoint(entity="SYM", metric="market_cap", value=20_868_241_408.0, unit="USD", source=yahoo, known_at=hoy),
           DataPoint(entity="SYM", metric="shares_outstanding", value=portada_total, unit="shares", source=port,
                     known_at=date(2026, 11, 23),
                     note="accn=0001837240-26-000049 · CommonClassA 130,791,113 + CommonClassV1 71,353,131 + "
                          "CommonClassV3 403,559,196"),
           DataPoint(entity="SYM", metric="liquidez", value=2.025e9, unit="USD", source=calc, known_at=hoy),
           DataPoint(entity="SYM", metric="deuda_neta", value=-2.025e9, unit="USD", source=calc, known_at=hoy)]
    pts += [DataPoint(entity="SYM", metric=fl, value=1.0, unit="flag", kind=DataKind.DERIVED, estado="CONFLICTED",
                      source=calc, known_at=hoy) for fl in flags]
    return pts


def test_conteo_por_clase_reconciliado_no_bloquea(monkeypatch):
    import ops.backfill_fichas as bf
    monkeypatch.setattr(bf.dp, "ensamblar", lambda tk, as_of=None: _Pack(_pts_sym()))
    d = bf._datos_de_pack("SYM", as_of=date(2026, 12, 22))
    assert d["datos_conflicted"] is False and d["motivos_conflicted"] == []
    assert d["acciones"] == 605_703_440.0                # la SUMA de clases de la portada, no el feed (clase A)
    assert any("reconciliado por CLASE" in n for n in d["notas_datos"])


def test_conteo_por_clase_que_no_cuadra_sigue_bloqueando(monkeypatch):
    import ops.backfill_fichas as bf
    monkeypatch.setattr(bf.dp, "ensamblar", lambda tk, as_of=None: _Pack(_pts_sym(portada_total=450e6)))
    d = bf._datos_de_pack("SYM", as_of=date(2026, 12, 22))
    assert d["datos_conflicted"] is True                 # 450M vs 606M implícito → no reconciliado
    assert any("flag_market_cap_no_reconcilia" in m for m in d["motivos_conflicted"])


def test_clases_ok_no_tapa_otros_flags(monkeypatch):
    import ops.backfill_fichas as bf
    pts = _pts_sym(flags=("flag_market_cap_no_reconcilia", "flag_balance_desactualizado"))
    monkeypatch.setattr(bf.dp, "ensamblar", lambda tk, as_of=None: _Pack(pts))
    d = bf._datos_de_pack("SYM", as_of=date(2026, 12, 22))
    assert d["datos_conflicted"] is True
    assert d["motivos_conflicted"] == ["flags del pack: flag_balance_desactualizado"]
    assert d["acciones"] == 605_703_440.0                # aun conflicted por otro motivo, usa la suma de clases


# ------------------------------------------------------------------ POET: contraste documental contra la SEC

_MDNA = ("EX-99.2 Management's Discussion and Analysis For the Three and Nine Months Ended September 30, 2026 ... "
         "statement of financial position ... cash and cash equivalents of $774,372,772 ... net cash used in operating "
         "activities of $33,669,803 for the nine months ended ... the 2025 figure was 1,774,372,7720 (sic)")
URL_6K = "https://www.sec.gov/Archives/edgar/data/1437424/000149315226051994/ex99-2.htm"


def test_numero_en_documento_formatos_y_bordes():
    assert numero_en_documento(774.372772, "M", _MDNA) == "774,372,772"
    assert numero_en_documento(-33.669803, "M", _MDNA) == "33,669,803"         # el signo no importa (uso de caja)
    assert numero_en_documento(774_373, "K", "total 774,373 thousand") == "774,373"
    assert numero_en_documento(12.0, "M", "12,000,000 y 12.0") == "12,000,000"
    assert numero_en_documento(33.7, "", "33.7") is None                         # <5 dígitos: azar, no cuenta
    assert numero_en_documento(74.372772, "M", _MDNA) is None                    # NO dentro de 774,372,772
    assert numero_en_documento(1.0, "X", "1") is None                            # escala desconocida → no


def test_contraste_documental_solo_sec_y_reporte_financiero():
    @dataclass
    class _C:                                           # lo único que mira contraste_documental
        source_url: str
        valor_num: float
        escala: str
    c = _C(URL_6K, 774.372772, "M")
    assert contraste_documental(c, lambda u: _MDNA)                               # MD&A en sec.gov + número → ok
    assert contraste_documental(c, None) is None                                 # sin lector → no corre
    assert contraste_documental(c, lambda u: "Press release: cash $774,372,772") is None   # no es reporte financiero
    c.source_url = "https://ir.poet.com/news/q3"
    assert contraste_documental(c, lambda u: _MDNA) is None                      # fuera de sec.gov → no

    def _boom(u):
        raise RuntimeError("EDGAR 429")
    c.source_url = URL_6K
    assert contraste_documental(c, _boom) is None                                # error de red → sin contraste


def test_verificador_poet_central_contrastado_contra_el_6k():
    # integración: un central NUMÉRICO 'confirmed_by_filing' cuya URL es el EX-99.2 (MD&A) de un 6-K. Sin lector →
    # como antes: REVIEW (confirmación no verificable) + central_numerico_sin_verificar (la ficha no sale VIGENTE).
    # Con el lector de la SEC → contrastado textual: sin ese motivo ni el flag, con nota de CONTRA QUÉ se contrastó.
    from backend.agentes.verificador import verificar
    meta = sc.AgentMeta(agent="analista", prompt_version="v1", model="claude-opus-5-5")
    esc = sc.Escenario(tesis="t", supuestos=["a"], contraste_con_calculadoras="vs T*")
    c2 = sc.Claim(claim_id="c2", contenido="caja 30-sep", tipo="hecho", source_url=URL_6K, cited_text="cash",
                  source_date="2026-11-13", known_at="2026-11-13", materiality="central",
                  verification="confirmed_by_filing", ref_metrica="liquidez", valor_num=774.372772, escala="M",
                  periodo="instant")
    vara = sc.VaraExterna(tipo="competitivo", metrica="m", umbral="u", comparador="c", fuente_medicion="f",
                          accion_si_dispara="a")
    d = sc.Dossier(meta=meta, ticker="POET", negocio_y_posicion_cuello="x", claims=[c2],
                   tesis_claims_soporte=["c2"], valuacion_que_exige_el_precio="T*", bull=esc, bear=esc,
                   falsador=sc.Falsador(afirmacion="a", fecha_limite="2099-01-01", que_lo_mataria="q",
                                        vara_externa=vara),
                   conviccion_0_1=0.5)
    sin = verificar(d, [URL_6K])
    assert sin.central_numerico_sin_verificar is True
    assert any("confirmed_by_filing" in m for m in sin.motivos)
    con = verificar(d, [URL_6K], leer_doc=lambda u: _MDNA)
    assert con.central_numerico_sin_verificar is False
    assert not any("confirmed_by_filing" in m for m in con.motivos)
    assert any("contrastado contra el documento presentado en la SEC" in n for n in con.notas)
    # y si el número NO está en el documento, sigue sin verificar (no se regala)
    c2.valor_num = 999.123456
    otro = verificar(d, [URL_6K], leer_doc=lambda u: _MDNA)
    assert otro.central_numerico_sin_verificar is True


# ------------------------------------------------------------------ compatibilidad del archivo de fichas

def _ficha_con_tope():
    d = _D(_esc())
    f = backfill_desde_dossier("ZZZ", d, deuda_neta=0.0, acciones=100e6, precio=20.0)
    f.escenarios[1].valor_memo = 10.0
    return f


def test_ficha_sin_tope_se_escribe_en_el_formato_previo():
    f = backfill_desde_dossier("ZZZ", _D(_esc()), deuda_neta=0.0, acciones=100e6, precio=20.0)
    assert all("valor_memo" not in e for e in f.to_dict()["escenarios"])     # la lee también el código anterior
    con = _ficha_con_tope().to_dict()["escenarios"]
    assert [("valor_memo" in e) for e in con] == [False, True, False]


def test_clave_desconocida_no_vacia_el_store(tmp_path):
    import json

    from backend.agentes.ficha import Ficha
    from backend.agentes.ficha_store import StoreFichas
    d = _ficha_con_tope().to_dict()
    d["campo_del_futuro"] = 1
    d["escenarios"][0]["otro_campo_futuro"] = "x"
    d["puente"]["campo_puente_futuro"] = 2
    p = tmp_path / "f.json"
    p.write_text(json.dumps({"ZZZ": d}), encoding="utf-8")
    s = StoreFichas(p)
    assert s.get("ZZZ") is not None and s.get("ZZZ").escenarios[1].valor_memo == 10.0
    assert isinstance(Ficha.from_dict(d), Ficha)


def test_store_que_no_se_pudo_leer_no_se_pisa(tmp_path):
    import json

    import pytest

    from backend.agentes.ficha_store import StoreFichas
    p = tmp_path / "f.json"
    d = _ficha_con_tope().to_dict()
    del d["acciones"]                                    # ficha ilegible (falta un campo obligatorio) → TypeError
    p.write_text(json.dumps({"ZZZ": d, "OTRA": d}), encoding="utf-8")
    antes = p.read_text(encoding="utf-8")
    s = StoreFichas(p)
    assert s.todos() == {}                               # los lectores siguen sin caerse
    with pytest.raises(RuntimeError, match="NO se escribe"):
        s.guardar()                                      # pero NO reemplaza el archivo por un store vacío
    assert p.read_text(encoding="utf-8") == antes
    # un store nuevo (archivo inexistente) se escribe normal
    s2 = StoreFichas(tmp_path / "nuevo.json")
    s2.set(_ficha_con_tope())
    s2.guardar()
    assert StoreFichas(tmp_path / "nuevo.json").get("ZZZ") is not None
