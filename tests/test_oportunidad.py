"""Motor de oportunidad (r9, doc 80 §D · P1): score ficha-less + compuerta de supervivencia + carriles."""
from backend.agentes.oportunidad import (CandidatoOportunidad, asignar_carriles, candidato_desde_metricas,
                                         compuerta_supervivencia, cuello_score, g_exigido, medianas_mult_ref,
                                         percentiles_cluster, rankear_oportunidades, score_ficha_less)


def test_medianas_mult_ref_por_cuello():
    # #5 (auditoría): el múltiplo de salida sale de la mediana EV/ventas del cuello, no de un 4x fijo.
    met = {"SW1": {"enterprise_value": 10e9, "revenue": 1e9},   # 10x
           "SW2": {"enterprise_value": 8e9, "revenue": 1e9},    # 8x
           "SW3": {"enterprise_value": 12e9, "revenue": 1e9},   # 12x  → mediana software = 10x
           "MIN1": {"enterprise_value": 2e9, "revenue": 1e9},   # 2x (cuello con <3 pares → fallback)
           "X": {"enterprise_value": 5e9}}                      # sin ventas → se ignora
    cuellos = {"SW1": "software_ia", "SW2": "software_ia", "SW3": "software_ia", "MIN1": "cobre", "X": "software_ia"}
    med = medianas_mult_ref(met, cuellos)
    assert med["software_ia"] == 10.0 and "cobre" not in med    # cobre tiene 1 solo par → cae a fallback (no en el dict)


def test_g_exigido_y_brecha():
    # EV 4B, ventas 1B, mult_ref 4x, 4a, hurdle 20%: rev_term_req = 4B×1.2^4/4 = 2.0736B → g = 2.0736^.25−1 ≈ 20%
    g = g_exigido(ev=4e9, revenue=1e9, mult_ref=4.0, anios=4, hurdle=0.20)
    assert abs(g - 0.2011) < 0.01
    # una growth real (40% YoY) que el precio solo exige ~20% → brecha POSITIVA (barata vs lo que entrega)
    cand = candidato_desde_metricas("A", cluster="x",
                                    metricas={"enterprise_value": 4e9, "revenue": 1e9, "revenue_growth_yoy": 40.0})
    assert cand.brecha_raw is not None and cand.brecha_raw > 0.15
    # sin ventas → brecha None (compite solo por exploración)
    assert candidato_desde_metricas("B", cluster="x", metricas={"enterprise_value": 2e9}).brecha_raw is None


def test_cuello_score():
    assert cuello_score("confirmado", prioridad_macro=1.0, rol="lider") == 1.0
    assert cuello_score("resuelto", rol="lider") == 0.0          # cuello que se disolvió → 0
    assert 0 < cuello_score("vigilancia", prioridad_macro=0.75, rol="retador") < 1


def test_compuerta_supervivencia():
    assert compuerta_supervivencia(going_concern=True) == 0.0
    assert compuerta_supervivencia(runway_meses=4) == 0.0       # <6m → 0
    assert compuerta_supervivencia(runway_meses=9) == 0.7       # <12m sin penal → 0.7
    assert compuerta_supervivencia(runway_meses=9, dilucion_overhang=True) == 0.5
    assert compuerta_supervivencia(runway_meses=40) == 1.0


def test_percentiles_cluster():
    p = percentiles_cluster({"A": 2.0, "B": 5.0, "C": 10.0})
    assert p["A"] == 0.0 and p["C"] == 1.0 and 0 < p["B"] < 1
    assert percentiles_cluster({"X": 3.0})["X"] == 0.5          # singleton → neutral
    assert percentiles_cluster({"X": None})["X"] is None


def test_score_cero_en_una_pata_mata():
    # media geométrica: C=0 (cuello resuelto) → score 0 pese a V y M altos
    assert score_ficha_less(v=1.0, m=1.0, c=0.0, a=1.0) == 0.0
    # A=0 (no sobrevive) → score 0
    assert score_ficha_less(v=1.0, m=1.0, c=1.0, a=0.0) == 0.0
    # sin ventas (V None) → score None (compite solo por exploración)
    assert score_ficha_less(v=None, m=1.0, c=1.0, a=1.0) is None
    # todo máximo → 1.0
    assert score_ficha_less(v=1.0, m=1.0, c=1.0, a=1.0) == 1.0


def test_rankear_percentil_dentro_del_cluster():
    cand = [
        CandidatoOportunidad("A", "nuclear", brecha_raw=0.3, momentum_raw=0.2, cuello_estado="confirmado",
                             cuello_rol="lider", prioridad_macro=1.0, runway_meses=40),
        CandidatoOportunidad("B", "nuclear", brecha_raw=-0.1, momentum_raw=0.0, cuello_estado="confirmado",
                             cuello_rol="lider", prioridad_macro=1.0, runway_meses=40),
        CandidatoOportunidad("C", "semis", brecha_raw=None, momentum_raw=0.1),   # sin ventas → score None
    ]
    filas = rankear_oportunidades(cand)
    d = {f.ticker: f for f in filas}
    assert d["A"].v == 1.0 and d["B"].v == 0.0        # A mejor brecha que B dentro de 'nuclear'
    assert d["A"].score > (d["B"].score or 0)
    assert d["C"].score is None                       # sin brecha
    assert filas[0].ticker == "A" and filas[-1].ticker == "C"   # None al final


def test_calibracion_cuellos_finos_diferencian():
    # 4 nombres en cuellos de 1 (antes saturaban todos a V=1/M=1); con fallback global + estado de cuello el
    # score diferencia, y la compuerta de supervivencia MATA al barato-que-no-sobrevive.
    cand = [
        CandidatoOportunidad("A", "c1", brecha_raw=0.30, momentum_raw=0.4, cuello_estado="confirmado", runway_meses=40),
        CandidatoOportunidad("B", "c2", brecha_raw=0.10, momentum_raw=0.2, cuello_estado="vigilancia", runway_meses=40),
        CandidatoOportunidad("C", "c3", brecha_raw=-0.2, momentum_raw=-0.1, cuello_estado="promesa", runway_meses=40),
        CandidatoOportunidad("D", "c4", brecha_raw=0.25, momentum_raw=0.3, cuello_estado="confirmado", runway_meses=4),
    ]
    d = {f.ticker: f for f in rankear_oportunidades(cand)}
    assert d["A"].v == 1.0 and d["C"].v == 0.0        # percentil GLOBAL (no satura en cuellos de 1)
    assert d["A"].score > d["B"].score > 0            # el estado del cuello + la brecha diferencian
    assert d["D"].score == 0.0 and d["D"].v > 0       # barato pero runway 4m → compuerta A=0 lo mata


def _fila(tk, score):
    from backend.agentes.oportunidad import FilaScore
    return FilaScore(ticker=tk, cluster="c", score=score, v=0.5, m=0.5, c=0.5, a=1.0)


def test_asignar_carriles():
    sel = asignar_carriles(
        posiciones={"MP"},
        fichas_zona={"OKLO": "COMPRA", "RKLB": "MANTENER", "VIEJA": "COMPRA"},
        fichas_estado={"OKLO": "VIGENTE", "RKLB": "VIGENTE", "VIEJA": "VENCIDA"},
        scores=[_fila("NUEVA1", 0.9), _fila("NUEVA2", 0.8), _fila("NUEVA3", 0.7)],
        cupo_oportunidad=2)
    assert sel.tenencias == ["MP"]                    # posición siempre
    assert sel.banca == ["OKLO"]                      # ficha vigente en COMPRA
    # oportunidad: la VENCIDA en zona primero + top score, capeado a 2
    assert sel.oportunidad == ["VIEJA", "NUEVA1"]
    assert ("NUEVA3", "sobre el cupo de oportunidad") in sel.espera


def test_carril_exploracion_mete_los_sin_score(tmp_path):
    # triangulación: los nombres SIN score (pre-revenue/extranjeras/sin comparables = cola power-law) llegan al PM
    # vía el carril de EXPLORACIÓN (antes exploracion existía pero nunca se llenaba).
    cur = tmp_path / "cursor.json"
    sel = asignar_carriles(
        posiciones=set(), fichas_zona={}, fichas_estado={},
        scores=[_fila("CONSCORE", 0.9), _fila("SIN1", None), _fila("SIN2", None)],
        cupo_oportunidad=4, cupo_exploracion=1, cursor_exploracion=cur)
    assert sel.oportunidad == ["CONSCORE"]            # el con score va a oportunidad
    assert len(sel.exploracion) == 1 and sel.exploracion[0] in ("SIN1", "SIN2")   # un sin-score a exploración
    # rota: la próxima corrida toma el OTRO (el cursor recuerda el ya visto)
    sel2 = asignar_carriles(
        posiciones=set(), fichas_zona={}, fichas_estado={},
        scores=[_fila("SIN1", None), _fila("SIN2", None)],
        cupo_oportunidad=4, cupo_exploracion=1, cursor_exploracion=cur)
    assert sel2.exploracion[0] != sel.exploracion[0]


def test_blackout_excluye():
    sel = asignar_carriles(
        posiciones=set(), fichas_zona={"OKLO": "COMPRA"}, fichas_estado={"OKLO": "VIGENTE"},
        scores=[_fila("NUEVA1", 0.9)], cupo_oportunidad=4, blackout={"OKLO", "NUEVA1"})
    assert sel.banca == [] and sel.oportunidad == []   # ambos en blackout → no entran


def test_pre_revenue_con_contrato_tiene_brecha():
    # r9a #3b: SIN ventas pero CON valor contratado (RPO×margen) → brecha = vc/EV − 1 (no None) → compite por
    # oportunidad, no solo exploración. Es el criterio del operador: un contrato firme cuenta sin caja.
    c = candidato_desde_metricas("PRE", cluster="nuclear",
                                 metricas={"enterprise_value": 2e9, "valor_contratado_ajustado": 2.6e9,
                                           "backlog_coverage": 2.0})          # revenue ausente
    assert c.brecha_raw is not None and abs(c.brecha_raw - 0.3) < 1e-6        # 2.6/2.0 − 1 = 0.30 (barato)
    assert c.momentum_raw is not None
    # sin ventas y SIN contrato → sigue None (solo exploración)
    assert candidato_desde_metricas("X", cluster="n", metricas={"enterprise_value": 1e9}).brecha_raw is None


def test_cursor_exploracion_reinicia_la_vuelta(tmp_path):
    # review IA1 #15: al verse TODOS los candidatos, la vuelta REINICIA (el cursor no queda pegado en los primeros).
    from backend.agentes.oportunidad import _rotar_exploracion
    cur = tmp_path / "c.json"
    assert _rotar_exploracion(["A", "B"], 1, cursor_path=cur) == ["A"]
    assert _rotar_exploracion(["A", "B"], 1, cursor_path=cur) == ["B"]   # rota al 2º
    # ya se vieron los 2 → reinicia la vuelta (vuelve a A), no queda pegado
    assert _rotar_exploracion(["A", "B"], 1, cursor_path=cur) == ["A"]


def test_cursor_exploracion_dry_run_no_muta(tmp_path):
    # review IA1 #15: persistir=False (dry-run) NO modifica el cursor.
    from backend.agentes.oportunidad import _rotar_exploracion
    cur = tmp_path / "c.json"
    _rotar_exploracion(["A", "B"], 1, cursor_path=cur, persistir=False)
    assert not cur.exists()                      # no se escribió
    assert _rotar_exploracion(["A", "B"], 1, cursor_path=cur) == ["A"]   # el real sigue empezando por A


def test_incremental_smart_money_entra_y_desplaza():
    # doc 90 §7: el bonus de smart money cambia quién entra al cupo de deep → se mide (control vs tratamiento).
    from backend.agentes.oportunidad import medir_incremental_smart_money
    def mk(t, g, b=0.0):
        c = candidato_desde_metricas(t, cluster="x",
                                     metricas={"enterprise_value": 4e9, "revenue": 1e9, "revenue_growth_yoy": g})
        c.bonus = b
        return c
    # A>B>C>D por growth; sin bonus el cupo=2 es [A,B]. Una COMPRA_FUERTE de insiders en C (bonus 0.15) lo mete y saca a B.
    inc = medir_incremental_smart_money([mk("A", 40), mk("B", 35), mk("C", 30, 0.15), mk("D", 25)], cupo=2)
    assert inc.control == ["A", "B"] and inc.tratamiento == ["A", "C"]
    assert inc.entraron == ["C"] and inc.desplazados == ["B"] and inc.bonos == {"C": 0.15}


def test_incremental_sin_senal_no_cambia_nada():
    from backend.agentes.oportunidad import medir_incremental_smart_money
    met = {"enterprise_value": 4e9, "revenue": 1e9, "revenue_growth_yoy": 25.0}
    cands = [candidato_desde_metricas(t, cluster="x", metricas=met) for t in ("A", "B", "C")]
    inc = medir_incremental_smart_money(cands, cupo=2)
    assert inc.entraron == [] and inc.desplazados == [] and inc.bonos == {}
