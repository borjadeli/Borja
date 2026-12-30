"""PM Decision Packet (r9, doc 80 §G · P2) — lo que el PM-LLM recibe en cada sesión, SIN web.

Determinista: arma —con un CORTE DE DATOS CONGELADO— la cartera + una ficha de 1 página por tenencia + las
oportunidades (banca en zona + top score) + las alertas (recorte/rotación/deterioro/falsador) + las decisiones
previas (con el POR QUÉ) + el presupuesto. Así el PM tiene memoria entre decisiones y comparación entre
alternativas sin re-correr dossiers ni acceder a internet.

El packet NO decide: es el contexto. El PM sizea sobre él (doc 80 §H). Puro y testeable (inyectable)."""
from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import date


@dataclass
class ResumenPosicion:
    """Una página por tenencia/banca: tesis + valuación viva + riesgo dominante + estado de falsador + cambio."""
    ticker: str
    peso: float
    nivel: str
    estado_tesis: str                   # VIGENTE | EN_REVISION | VENCIDA | ROTA
    zona: str | None                    # COMPRA | MANTENER | RECORTE | SALIDA
    retorno_esperado: float | None
    perdida_bear: float | None
    exige_el_precio: str | None
    precio: float | None
    gatillo_compra: float | None
    gatillo_recorte: float | None
    falsador: str | None = None
    falsador_estado: str | None = None
    tesis: str | None = None
    fecha_deep: str | None = None       # cuándo se investigó la tesis (edad de la ficha — la IA: el PM debe verla)
    variant: dict | None = None         # D5 (doc 95 §5): dónde el análisis difiere del consenso
    contexto_sectorial_legacy: bool = False   # doc 99: tesis anterior al marco sectorial → contexto sector/competencia con cautela
    notas_verificador: list[str] = field(default_factory=list)   # observaciones que NO gatean (procedencia no ideal, etc.) → contexto para el PM
    motivos_revision: list[str] = field(default_factory=list)    # POR QUÉ la ficha no es comprable (EN_REVISION/conflicted)
    verificacion: str | None = None     # nivel de verificación (IA1 tanda 2 §10): "PASS · 3/8 números vs filing"
    lineas_puente: list[str] = field(default_factory=list)   # auditoría tanda 2 (puntos 1+4): ajustes de balance
                                        # declarados + si la zona depende de pocos puntos de P(bear). Las calcula el código.
    cagr_promedio: float | None = None  # 30-12 (IA2 H10): Σ p·[(V/P)^(1/h) − 1] — el promedio de los CAGR por escenario
    bull_share: float | None = None     # 30-12 (IA2 H10): qué parte del E[V] aporta el bull (p_bull·V_bull / E[V])


@dataclass
class PaquetePM:
    as_of: str
    data_cutoff: str                    # corte CONGELADO (una sola foto por sesión)
    equity: float
    caja_pct: float
    etf_pct: float
    posiciones: list[ResumenPosicion] = field(default_factory=list)
    concentraciones: dict = field(default_factory=dict)        # eje → {clave: peso}
    banca_en_zona: list[ResumenPosicion] = field(default_factory=list)   # candidatas a ENTRADA (ficha en COMPRA)
    radar: list[ResumenPosicion] = field(default_factory=list)           # VIGENTE no-tenencia FUERA de zona COMPRA
    oportunidades_top: list[dict] = field(default_factory=list)          # top score ficha-less (nuevas)
    dossiers_sin_ficha: list[dict] = field(default_factory=list)         # YA analizados por el comité, SIN ficha viva → SOLICITAR_DEEP refresca
    fichas_no_comprables: list[ResumenPosicion] = field(default_factory=list)   # TODA ficha que no es tenencia/banca/radar
    alertas: list[dict] = field(default_factory=list)                    # recorte/rotación/deterioro/falsador
    decisiones_previas: list[dict] = field(default_factory=list)         # última acción del PM + por qué
    presupuesto: dict = field(default_factory=dict)
    exposicion_supuestos: list = field(default_factory=list)             # D3: ExposicionFactor por supuesto (% NAV)
    correlaciones: list = field(default_factory=list)                    # D3: (a, b, r, ventana, n_obs) pares corr.
    track_decisiones: list = field(default_factory=list)                 # C3: track por tipo de decisión (aprendizaje)
    novedades: dict = field(default_factory=dict)                        # TK → filings/titulares POSTERIORES al deep
    caja_info: dict = field(default_factory=dict)                        # IA2 #8: rendimiento + costo de oportunidad
    vendidas: list = field(default_factory=list)                         # IA1 §11: vendidos + condición + novedades
    pedidos_deep: list = field(default_factory=list)                     # tus SOLICITAR_DEEP recientes y qué pasó
    plan_anterior: dict = field(default_factory=dict)                    # 30-12: la última decisión de cartera (ledger)
    precios_corte: dict = field(default_factory=dict)                    # 30-12 (IA2 H13): precio de mercado al armar el packet

    def to_dict(self) -> dict:
        return asdict(self)


def _resumen_de_ficha(f, *, peso: float) -> ResumenPosicion:
    p = f.puente
    g = f.gatillos
    lat = f.latido
    fals = (f.falsadores[0] if f.falsadores else {}) or {}
    return ResumenPosicion(
        ticker=f.ticker, peso=round(peso, 4), nivel=f.nivel, estado_tesis=f.estado,
        zona=(lat.zona if lat else None),
        retorno_esperado=(p.retorno_esperado if p else None), perdida_bear=(p.perdida_bear if p else None),
        exige_el_precio=(p.exige_el_precio if p else None), precio=(p.precio if p else None),
        gatillo_compra=(g.compra if g else None), gatillo_recorte=(g.recorte if g else None),
        falsador=fals.get("afirmacion"), falsador_estado=fals.get("estado"),
        tesis=(f.tesis_resumen or "")[:240], fecha_deep=getattr(f, "fecha_deep", None),
        variant=getattr(f, "variant", None),
        contexto_sectorial_legacy=bool(getattr(f, "contexto_sectorial_legacy", False)),
        notas_verificador=list(getattr(f, "notas_verificador", []) or []),
        motivos_revision=_motivos_no_comprable(f), lineas_puente=_lineas_puente(f),
        **_distribucion(f))


def _distribucion(f) -> dict:
    """30-12 (IA2 H10): el `ret_esp` es el CAGR del valor esperado (riqueza terminal media). Al lado: el promedio de los
    CAGR por escenario y qué parte del E[V] sale del bull. Con dispersión grande difieren mucho (IREN 15,3% vs 0,9%;
    el bull aporta 52% del E[V]): una opción y un compounder pueden tener el mismo ret_esp. Ninguna de las dos medidas
    es por sí sola el crecimiento del fondo; se muestran las dos, sin reordenar la mesa."""
    p = getattr(f, "puente", None)
    if p is None or not p.precio or not p.valor_accion or not p.horizonte or not p.e_v:
        return {}
    probs = {e.nombre: e.prob for e in (getattr(f, "escenarios", None) or []) if e.prob is not None}
    if not probs or abs(sum(probs.get(n, 0.0) for n in p.valor_accion) - 1.0) > 0.02:
        return {}
    cagr = 0.0
    for n, v in p.valor_accion.items():
        cagr += probs.get(n, 0.0) * ((max(v, 0.0) / p.precio) ** (1.0 / p.horizonte) - 1.0)
    bull = (probs.get("bull", 0.0) * p.valor_accion["bull"] / p.e_v) if "bull" in p.valor_accion else None
    return {"cagr_promedio": round(cagr, 4), "bull_share": (round(bull, 3) if bull is not None else None)}


def _texto_escenarios(f) -> str | None:
    """Valor por acción de cada escenario según el puente de la FICHA (el único motor de valuación), con su múltiplo
    sobre el precio de hoy. Reemplaza el 2º puente que se imprimía en los dossiers del PM (IA2, consulta forward-looking
    23-12): el PM ve el upside al lado del downside con los mismos números que dan la zona."""
    p = getattr(f, "puente", None)
    if p is None or not p.precio or not p.valor_accion:
        return None
    orden = [n for n in ("bull", "base", "bear") if n in p.valor_accion]
    probs = {e.nombre: e.prob for e in (getattr(f, "escenarios", None) or [])}
    partes = [f"{n} ${p.valor_accion[n]:,.2f} ({p.valor_accion[n] / p.precio:.2f}x"
              + (f", p{probs[n] * 100:.0f}" if probs.get(n) is not None else "") + ")" for n in orden]
    return (f"por escenario a {p.horizonte}a (puente de la ficha, precio ${p.precio:,.2f}): " + " · ".join(partes)
            + f" · E[V] ${p.e_v:,.2f}")


def _lineas_puente(f) -> list[str]:
    from backend.agentes.ficha import texto_ajustes_balance, texto_instrumentos
    out = []
    try:
        for t in (_texto_escenarios(f), texto_instrumentos(f), texto_ajustes_balance(f)):
            if t:
                out.append(t)
    except Exception:  # noqa: BLE001 — una línea informativa no tumba el packet
        pass
    return out


def _motivos_no_comprable(f) -> list[str]:
    """Por qué la ficha NO es comprable hoy (vacío si es VIGENTE y limpia). Usa los motivos registrados por cada regla
    (`motivos_revision`); para fichas escritas antes de que existiera ese registro, lo dice explícitamente en vez de
    callar (el PM debe saber que hay un bloqueo aunque no se sepa el detalle)."""
    estado = getattr(f, "estado", None)
    mot = list(getattr(f, "motivos_revision", None) or [])
    if getattr(f, "extraccion_incompleta", False) and not any("truncado" in m for m in mot):
        mot.append("memo del Turno 1 truncado/incompleto")
    if getattr(f, "datos_conflicted", False) and not mot:
        mot.append("datos no reconciliados (motivo no registrado: ficha anterior al registro de motivos — queda "
                   "registrado desde el próximo deep)")
    if estado == "ROTA" and not mot:
        mot.append("Verificador FAIL → tesis ROTA (no compromete capital)")
    elif estado == "VENCIDA" and not mot:
        mot.append("tesis VENCIDA (tope de vigencia) → hace falta re-deep")
    elif estado == "EN_REVISION" and not mot:
        mot.append("EN_REVISION (motivo no registrado: marcada antes del registro de motivos)")
    return mot


def construir_packet(*, fichas: dict, posiciones: dict[str, float], caja_pct: float, equity: float,
                     scores=None, memo_macro: str = "", decisiones_previas: list[dict] | None = None,
                     presupuesto: dict | None = None, concentraciones: dict | None = None,
                     tickers_etf: set[str] | None = None, as_of: date | None = None,
                     data_cutoff: str | None = None, exposicion_supuestos=None,
                     correlaciones=None, track_decisiones=None, dossiers: dict | None = None,
                     novedades: dict | None = None, caja_info: dict | None = None,
                     vendidas: list | None = None, pedidos_deep: list | None = None,
                     plan_anterior: dict | None = None, precios_corte: dict | None = None) -> PaquetePM:
    """Arma el packet. `fichas`: {ticker: Ficha}. `posiciones`: {ticker: peso} del ledger. `scores`: FilaScore
    de P1 (oportunidades ficha-less). `dossiers`: {ticker: {fecha, veredicto}} del cache del comité → los que YA
    se analizaron pero NO son ficha viva comprable, para que el PM pida SOLICITAR_DEEP. TODO con un solo corte."""
    as_of = as_of or date.today()
    etf = {t.upper() for t in (tickers_etf or set())}
    pos_u = {t.upper(): w for t, w in posiciones.items()}
    etf_pct = round(sum(w for t, w in pos_u.items() if t in etf), 4)

    pack = PaquetePM(as_of=as_of.isoformat(), data_cutoff=(data_cutoff or as_of.isoformat()),
                     equity=round(equity, 2), caja_pct=round(caja_pct, 4), etf_pct=etf_pct,
                     concentraciones=concentraciones or {},
                     decisiones_previas=list(decisiones_previas or []), presupuesto=presupuesto or {},
                     plan_anterior=dict(plan_anterior or {}),
                     precios_corte={str(t).upper(): float(v) for t, v in (precios_corte or {}).items()
                                    if isinstance(v, (int, float)) and v > 0},
                     exposicion_supuestos=list(exposicion_supuestos or []),
                     correlaciones=list(correlaciones or []),
                     track_decisiones=list(track_decisiones or []),
                     novedades={t.upper(): list(v) for t, v in (novedades or {}).items() if v},
                     caja_info=dict(caja_info or {}), vendidas=list(vendidas or []),
                     pedidos_deep=list(pedidos_deep or []))

    # 1 página por TENENCIA (con ficha) + alertas de posición.
    for tk, w in sorted(pos_u.items(), key=lambda x: -x[1]):
        if tk in etf:
            continue
        f = fichas.get(tk)
        if f is None:
            pack.alertas.append({"ticker": tk, "tipo": "sin_ficha", "detalle": "tenencia sin ficha viva"})
            continue
        r = _resumen_de_ficha(f, peso=w)
        pack.posiciones.append(r)
        if r.zona in ("RECORTE", "SALIDA"):
            # #2 (doc 80 §F): la zona la computa el reloj RÁPIDO (precio) sobre escenarios que escribió el
            # comité (reloj LENTO). Si la tesis NO está VIGENTE, la señal de venta por valuación se apoya en
            # un V_i viejo → NO cortar al ganador por un número stale; marcar que hay que refrescar primero.
            stale = f.estado != "VIGENTE"
            det = f"{tk} en zona {r.zona} (retorno esperado {r.retorno_esperado})"
            if stale:
                det += f" — OJO: tesis {f.estado}, zona sobre V_i SIN REFRESCAR; refrescá la ficha antes de cortar por valuación"
            pack.alertas.append({"ticker": tk, "tipo": "recorte", "zona": r.zona,
                                 "requiere_refresh": stale, "detalle": det})
        if f.estado in ("EN_REVISION", "VENCIDA", "ROTA"):
            pack.alertas.append({"ticker": tk, "tipo": "tesis", "detalle": f"{tk} tesis {f.estado}"})
        if getattr(f, "bajo_caja", False):   # E[V] < caja neta/acción → revisar escenarios (múltiplos/recompras)
            pack.alertas.append({"ticker": tk, "tipo": "bajo_caja",
                                 "detalle": f"{tk}: E[V] por DEBAJO de la caja neta/acción — revisar escenarios "
                                            f"(múltiplos muy bajos / recompras no modeladas) o es un cash-box barato"})

    # BANCA en zona de compra (candidatas a ENTRADA) + RADAR (VIGENTE no-tenencia FUERA de zona) — fichas vigentes.
    # Auditoría 2026-11-27: antes, una ficha VIGENTE en MANTENER 3% arriba del gatillo NO aparecía en ningún lado
    # (el prompt le hablaba al PM de un "radar" que el packet nunca armaba). El RADAR la pone en la mesa.
    for tk, f in fichas.items():
        tku = tk.upper()
        if tku in pos_u or f.estado != "VIGENTE":
            continue
        zona = f.latido.zona if f.latido else None
        if zona == "COMPRA":
            if getattr(f, "datos_conflicted", False):    # doc 80: datos no confiables → re-verificar, NO entrada
                motivo = ("EXTRACCIÓN INCOMPLETA (el análisis del Analista se truncó; los campos pueden no reflejar "
                          "el memo completo)" if getattr(f, "extraccion_incompleta", False)
                          else "DATOS CONFLICTED (acciones feed≠XBRL)")
                pack.alertas.append({"ticker": tku, "tipo": "datos",
                                     "detalle": f"{tku} en zona COMPRA pero {motivo} — re-verificar antes de entrar"})
            elif not (getattr(f, "factores_carga", None) or {}):
                # tanda 3 (P0.3, IA1+IA2): el packet muestra lo que el GATE va a bloquear. Sin cargas de factor el gate
                # no deja abrir (fail-closed r12 #2) → antes el PM la elegía igual (ICHR el 22-12) y la orden moría en
                # el gate. Va a FICHAS NO COMPRABLES con el motivo (abajo), no a BANCA EN ZONA.
                pack.alertas.append({"ticker": tku, "tipo": "datos",
                                     "detalle": f"{tku} en zona COMPRA pero SIN cargas de factor → el gate no deja "
                                                f"abrir (fail-closed); hace falta un deep con la plantilla nueva"})
            else:
                pack.banca_en_zona.append(_resumen_de_ficha(f, peso=0.0))
        elif zona in ("MANTENER", "RECORTE", "SALIDA"):
            # 30-12 (IA2 H13): SALIDA es una zona (información), no un candado — el gate solo exige VIGENTE + datos
            # limpios. Antes iba a FICHAS NO COMPRABLES ("el candado NO deja abrir"), que era falso (034020.KS).
            pack.radar.append(_resumen_de_ficha(f, peso=0.0))
    # RADAR ordenado por RETORNO ESPERADO (auditoría tanda 4, IA1: ordenar por cercanía al gatillo anclaba la atención
    # del PM en el precio de entrada de la ficha antes de juzgar; operador 23-12). Sin retorno, al fondo.
    pack.radar.sort(key=lambda r: -(r.retorno_esperado if r.retorno_esperado is not None else -9e9))

    # FICHAS NO COMPRABLES (2026-12-21): TODA ficha que no quedó en tenencias/banca/radar — EN_REVISION, VENCIDA, ROTA,
    # VIGENTE en COMPRA con datos conflicted, VIGENTE en SALIDA o sin zona. Antes se caían de TODAS las secciones (el
    # radar mira solo VIGENTE y dossiers_sin_ficha excluye a todo nombre con ficha) → el PM decidía sin saber que
    # existían (caso IREN/SHMD: deep fresco del 21-12, invisibles). Regla: el PM ve TODO lo que tiene ficha, con el
    # motivo por el que no puede comprarlo; decide si pedir SOLICITAR_DEEP para reconciliar.
    mostradas = {r.ticker.upper() for r in pack.posiciones + pack.banca_en_zona + pack.radar}
    _orden_estado = {"VIGENTE": 0, "EN_REVISION": 1, "VENCIDA": 2, "ROTA": 3}
    for tk, f in fichas.items():
        if tk.upper() in mostradas or tk.upper() in pos_u:
            continue
        r = _resumen_de_ficha(f, peso=0.0)
        if f.estado == "VIGENTE" and not r.motivos_revision:
            if r.zona == "COMPRA" and not (getattr(f, "factores_carga", None) or {}):
                r.motivos_revision = ["VIGENTE en zona COMPRA pero SIN cargas de factor (ficha de la plantilla vieja): "
                                      "el gate NO deja abrir (fail-closed) — es un dato faltante: lo completa el "
                                      "mantenimiento de fichas, no un deep"]
            else:
                r.motivos_revision = [f"VIGENTE en zona {r.zona or 'sin calcular'} (sin gatillo de compra activo)"]
        pack.fichas_no_comprables.append(r)
    pack.fichas_no_comprables.sort(key=lambda r: (_orden_estado.get(r.estado_tesis, 9),
                                                  -(r.retorno_esperado if r.retorno_esperado is not None else -9e9)))

    # NIVEL DE VERIFICACIÓN por ficha (IA1 tanda 2 §10): un PASS con 0 números contrastados no se lee igual que uno
    # con 7 contra el filing. Lo arma el runner desde el cache (`dossiers[tk]["verificacion"]`).
    for r in pack.posiciones + pack.banca_en_zona + pack.radar + pack.fichas_no_comprables:
        info = (dossiers or {}).get(r.ticker.upper()) or (dossiers or {}).get(r.ticker) or {}
        r.verificacion = info.get("verificacion") or r.verificacion

    # Oportunidades NUEVAS (ficha-less) — top del score de P1.
    con_ficha = {t.upper() for t in fichas}
    for fs in (scores or []):
        if fs.score is None or fs.ticker.upper() in con_ficha or fs.ticker.upper() in pos_u:
            continue
        pack.oportunidades_top.append({"ticker": fs.ticker.upper(), "score": fs.score, "cluster": fs.cluster,
                                       "v": fs.v, "m": fs.m, "c": fs.c, "a": fs.a,
                                       "brecha_raw": getattr(fs, "brecha_raw", None),
                                       "runway_meses": getattr(fs, "runway_meses", None),
                                       "market_cap": getattr(fs, "market_cap", None),
                                       "ev_ventas": getattr(fs, "ev_ventas", None),
                                       "crecimiento_yoy": getattr(fs, "crecimiento_yoy", None)})
        if len(pack.oportunidades_top) >= 15:     # 10→15 (operador 2026-11-24): más candidatos para ampliar
            break

    # DOSSIERS YA ANALIZADOS sin ficha (doc 85 F2): el comité investigó el nombre pero nunca se promovió a ficha (las
    # que SÍ tienen ficha no comprable van a `fichas_no_comprables`, arriba). El PM NO puede comprarlos, pero los VE
    # para pedir SOLICITAR_DEEP y refrescarlos a ficha viva. Ordenados por dossier MÁS VIEJO primero (los primeros
    # candidatos a refrescar). Excluye los que ya son ficha viva (los ve por banca/radar) y las tenencias.
    for tk, info in sorted((dossiers or {}).items(),
                           key=lambda kv: (kv[1] or {}).get("fecha") or "9999"):
        tku = tk.upper()
        if tku in con_ficha or tku in pos_u:
            continue
        fecha = (info or {}).get("fecha")
        edad = None
        if fecha:
            try:
                edad = (as_of - date.fromisoformat(str(fecha)[:10])).days
            except Exception:  # noqa: BLE001
                edad = None
        pack.dossiers_sin_ficha.append({"ticker": tku, "fecha": (str(fecha)[:10] if fecha else None),
                                        "veredicto": (info or {}).get("veredicto"), "edad_dias": edad})
    return pack


def mesa_asignacion(pack: PaquetePM) -> list[dict]:
    """Parte D paso 2 (competencia entre ideas): TODO lo que compite por el próximo dólar en una tabla —
    tenencias, candidatas, la canasta de ETFs (beta) y la caja (opcionalidad). Muestra `ret_esp` y `downside`
    (= max(0,−pérdida_bear)) SEPARADOS, NO un cociente: el retorno es anual y la pérdida bear es total del
    horizonte → dividirlos mezcla unidades (r13 B6). Las fichas no VIGENTES van al FONDO y marcadas: su
    valuación está vieja y no debe encabezar la comparación (r13 B7). Es INFORMACIÓN; el PM decide '¿en lugar
    de qué?' — no hay score que ordene por él más allá del retorno esperado (unidad limpia)."""
    import math

    def _num(x):
        return x if isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x) else None

    def _fila(r, uso: str) -> dict:
        re_, pb = _num(r.retorno_esperado), _num(r.perdida_bear)
        return {"ticker": r.ticker, "uso": uso, "peso": r.peso, "ret_esp": re_,
                "downside": (round(max(0.0, -pb), 4) if pb is not None else None),
                "estado": r.estado_tesis, "zona": r.zona, "vigente": (r.estado_tesis == "VIGENTE"),
                "cagr_promedio": getattr(r, "cagr_promedio", None), "bull_share": getattr(r, "bull_share", None)}

    filas = [_fila(r, "TENENCIA (mantener/aumentar/recortar)") for r in pack.posiciones]
    # auditoría capa de decisión (IA1 H2 = IA2 1.2, 23-12): una sola categoría para lo que no tenés — la zona es un dato
    filas += [_fila(r, "CANDIDATA (no la tenés)") for r in pack.banca_en_zona + pack.radar]
    # VIGENTE primero; dentro, por retorno esperado desc (unidad limpia); sin ret y no-vigente al fondo (B6/B7).
    filas.sort(key=lambda f: (not f["vigente"], f["ret_esp"] is None, -(f["ret_esp"] or 0.0)))
    # baseline: dónde queda el capital si NINGÚN nombre gana (la alternativa a cada entrada)
    filas.append({"ticker": "CANASTA ETF", "uso": "BENCHMARK del mandato (vara de comparación, no se compra sola)",
                  "peso": pack.etf_pct, "ret_esp": None, "downside": None, "estado": "beta",
                  "zona": None, "vigente": True})
    # IA2 #8: la caja con su rendimiento en NÚMEROS (antes "—": "ninguna le gana a la caja" sin decir cuánto rinde).
    _tasa = (pack.caja_info or {}).get("tasa")
    filas.append({"ticker": "CAJA", "uso": "OPCIONALIDAD (decisión deliberada, se justifica)",
                  "peso": pack.caja_pct, "ret_esp": (round(_tasa, 4) if _tasa is not None else None),
                  "downside": (0.0 if _tasa is not None else None), "estado": "—",
                  "zona": None, "vigente": True})
    return filas


def _linea_variant(r: ResumenPosicion) -> str | None:
    """D5 (doc 95 §5): dónde el análisis difiere del consenso, en una línea. None si no hay variant perception
    (el PM debe notar su ausencia: un nombre sin diferencia con el consenso es beta, no alpha)."""
    v = r.variant
    if not v:
        return None
    partes = []
    if v.get("vista_propia"):
        partes.append(f"nuestra vista: {str(v['vista_propia'])[:200]}")
    if v.get("consenso_mercado"):
        partes.append(f"vs consenso: {str(v['consenso_mercado'])[:140]}")
    if v.get("evidencia_que_resuelve"):
        cuando = f" (se resuelve {v['cuando']})" if v.get("cuando") else ""
        partes.append(f"lo resuelve: {str(v['evidencia_que_resuelve'])[:140]}{cuando}")
    return ("    variant: " + " · ".join(partes)) if partes else None


def _vtxt(r) -> str:
    """Nivel de verificación al final de la línea de la ficha (IA1 tanda 2 §10)."""
    v = getattr(r, "verificacion", None)
    return f" · verif {v}" if v else ""


def _precio_con_corte(pack: "PaquetePM", r) -> str:
    """30-12 (IA2 H13): la ficha trae el precio de su último latido; VENDIDAS y CAJA usan el de mercado al armar el
    packet (0522.HK: US$10,12 en una sección y US$9,86 en otra). Si difieren >1%, se muestran los dos con su origen."""
    base = _usd(r.precio)
    m = (pack.precios_corte or {}).get(str(r.ticker).upper())
    if r.precio and m and abs(m / r.precio - 1) > 0.01:
        return f"{base} (ficha, último latido; mercado al corte {_usd(m)}, {m / r.precio - 1:+.1%})"
    return base


def _usd(x) -> str:
    """IA1 H3 = IA2 4.3 (23-12): los precios de la ficha están en US$ (también los de extranjeras, convertidos). Sin la
    moneda el PM escribió el gatillo de AG1.DE (US$16,14) como €16,14."""
    return "—" if x is None else f"US${x:,.2f}"


def _linea_cartera_adelante(pack: PaquetePM) -> list[str]:
    """IA1 H6 (23-12): el costo de la caja hacia ADELANTE, con los números de las fichas (antes solo se veía el pasado:
    canasta vs caja en N días). Σ peso·ret_esp de las tenencias + caja·tasa, y Σ peso·pérdida_bear si todo va al bear.
    Es un dato, no una meta de inversión."""
    tasa = (pack.caja_info or {}).get("tasa")
    pos = [r for r in pack.posiciones if r.retorno_esperado is not None]
    if tasa is None or not pos:
        return []
    nombres = sum(r.peso * r.retorno_esperado for r in pos)
    caja = pack.caja_pct * tasa
    bear = sum(r.peso * min(0.0, r.perdida_bear) for r in pack.posiciones if r.perdida_bear is not None)
    return [f"  Cartera actual según las fichas: rinde ~{nombres + caja:.1%} anual ({nombres * 100:.1f} pp de los nombres "
            f"+ {caja * 100:.1f} pp de la caja); si todas las tenencias fueran al bear: {bear:.1%} del NAV."]


_MEMORIA_DIAS = 21          # nombres sin posición: los decididos en las últimas 3 semanas (esperas y rechazos vigentes)
_MEMORIA_MAX_OTROS = 24


def _solapamientos(exposiciones) -> list[str]:
    """Pares de supuestos (sin el idiosincrático) que comparten nombres: 'cadena_semis + ai_datacenter_capex: ICHR,
    MKSI'. 30-12 (IA2 H8): AI capex y cadena semis se solapaban y el PM podía sumar −3,3% y −2,2% como independientes."""
    fs = [(getattr(e, "factor", None), set(getattr(e, "tickers", None) or [])) for e in (exposiciones or [])
          if getattr(e, "factor", None) not in (None, "idiosincratico")]
    out = []
    for i in range(len(fs)):
        for j in range(i + 1, len(fs)):
            comun = sorted(fs[i][1] & fs[j][1])
            if comun:
                out.append(f"{fs[i][0]} + {fs[j][0]}: {', '.join(comun)}")
    return out


def _memoria_a_mostrar(pack: PaquetePM) -> list[dict]:
    """30-12 (IA1 H2 = IA2 H8): la memoria cortaba en 12 nombres; con 9-10 tenencias quedaban 2-3 lugares y el 28-12 el
    PM no vio sus esperas de SAVE.PA y WATR.L (era su plan del 27-12). Ahora: TODAS las tenencias + los nombres sin
    posición decididos en las últimas 3 semanas (el ledger ya viene ordenado: tenencias primero, recientes después)."""
    tenencias = {r.ticker.upper() for r in pack.posiciones}
    try:
        hoy = date.fromisoformat(str(pack.as_of)[:10])
    except ValueError:
        hoy = date.today()
    out, otros = [], 0
    for d in pack.decisiones_previas:
        tk = str(d.get("ticker", "")).upper()
        if tk in tenencias:
            out.append(d)
            continue
        ciclo = str((d.get("ultima") or {}).get("ciclo") or "")[:10]
        try:
            reciente = (hoy - date.fromisoformat(ciclo)).days <= _MEMORIA_DIAS
        except ValueError:
            reciente = True     # ciclo que no es fecha (id de evento) o formato legacy: no se puede fechar, se muestra
        if reciente and otros < _MEMORIA_MAX_OTROS:
            out.append(d)
            otros += 1
    return out


def _render_plan_anterior(p: dict) -> list[str]:
    """30-12 (IA1 H2 = IA2 H8, hallazgo 3 de E.9): el PM no veía su plan de la corrida anterior → el 28-12 SAVE.PA pasó
    de primera compra del plan a caja sin dato nuevo. Se muestra la última decisión de cartera del ledger: qué quería
    cambiar, qué autorizó el gate (y por qué no lo demás) y lo que escribió de timing/caja. Continuidad, no orden."""
    if not p:
        return []
    prev, des = p.get("cartera_previa") or {}, p.get("cartera_deseada") or {}
    aut, mot = p.get("cartera_autorizada") or {}, p.get("motivos_gate") or {}
    ts = str(p.get("ts") or "")[:16].replace("T", " ")
    L = [f"TU PLAN DE LA CORRIDA ANTERIOR ({p.get('ciclo')}, {ts} UTC) — continuidad, NO una orden: si hoy lo cambiás, "
         "decí qué dato o qué razonamiento nuevo lo cambia, y aplicá esa misma vara a los nombres comparables."]
    cambios = [t for t in sorted(set(prev) | set(des)) if abs(des.get(t, 0.0) - prev.get(t, 0.0)) > 1e-4]
    if not p.get("operar_ahora", True):
        L.append("  decidiste NO operar en esa corrida.")
    elif cambios:
        L.append("  querías: " + ", ".join(f"{t} {prev.get(t, 0.0):.1%}→{des.get(t, 0.0):.1%}" for t in cambios))
        paso = [t for t in cambios if abs(aut.get(t, 0.0) - des.get(t, 0.0)) <= 1e-4]
        if paso:
            L.append("  el gate autorizó: " + ", ".join(f"{t} {aut.get(t, 0.0):.1%}" for t in paso))
        for t in cambios:
            if t not in paso:
                L.append(f"  NO pasó: {t} {des.get(t, 0.0):.1%} → quedó {aut.get(t, 0.0):.1%} "
                         f"({mot.get(t, 'sin causa registrada')})")
    else:
        L.append("  no cambiaste pesos.")
    rt = (p.get("razon_timing") or "").strip()
    if rt:
        L.append(f"  lo que escribiste (timing y caja): «{rt[:1500]}{'…' if len(rt) > 1500 else ''}»")
    return L + [""]


def render_packet(pack: PaquetePM) -> str:
    """Texto compacto del packet para el prompt del PM (sin volcar dossiers crudos)."""
    L = [f"PAQUETE DE DECISIÓN — corte {pack.data_cutoff} (una sola foto)",
         f"Equity ${pack.equity:,.0f} · caja {pack.caja_pct:.0%} · ETFs heredados {pack.etf_pct:.0%}", ""]
    L += _render_plan_anterior(pack.plan_anterior)
    L.append("MESA DE ASIGNACIÓN — todo lo que compite por el próximo dólar (ordenado por retorno esperado; es "
             "INFORMACIÓN, vos decidís 'EN LUGAR DE QUÉ'. ret_esp (anual) y downside son unidades distintas: "
             "NO los dividas, juzgá los dos. ret_esp es el CAGR del valor esperado; el promedio de los CAGR por "
             "escenario y la parte del E[V] que aporta el bull dicen cuánto depende de la cola. La CANASTA ETF es el BENCHMARK del mandato —la vara— NO algo que el "
             "código compre por vos; lo que no desplegás en nombres queda en CAJA, tu decisión justificada):")
    for f in mesa_asignacion(pack):
        marca = "" if (f.get("vigente", True) or f.get("estado") in ("beta", "—")) \
            else f" ⚠ficha {f.get('estado')} (valuación vieja, no la rankees arriba)"
        dist = ""
        if f.get("cagr_promedio") is not None:
            dist = f" · promedio de CAGR {f['cagr_promedio']:.1%}"
            if f.get("bull_share") is not None:
                dist += f" · el bull aporta {f['bull_share']:.0%} del E[V]"
        L.append(f"- {f['ticker']} [{f['uso']}] peso {f['peso']:.1%} · ret_esp "
                 f"{f['ret_esp'] if f['ret_esp'] is not None else '—'} · downside "
                 f"{f['downside'] if f['downside'] is not None else '—'}{dist}{marca}")
    L.append("")
    if any(getattr(r, "contexto_sectorial_legacy", False)
           for r in (pack.posiciones + pack.banca_en_zona + pack.radar)):
        L.append("⚠ Las fichas marcadas 'sector-LEGACY' (doc 99) se analizaron con la metodología ANTERIOR: la "
                 "posición competitiva está enmarcada en 'cuello', NO en sector/cadena de valor. Su economía y "
                 "falsador son válidos; tratá su contexto de sector/competencia con cautela y pedí un re-deep "
                 "(SOLICITAR_DEEP) si ese contexto es decisivo para sizar. NO es lo mismo que las fichas nuevas.")
    if pack.caja_info:
        from backend.agentes.costo_caja import render_caja
        L += render_caja(pack.caja_info) + _linea_cartera_adelante(pack) + [""]
    if pack.novedades:
        # Auditoría tanda 2 (IA1 P1.1, caso ERO/Tucumã): lo publicado DESPUÉS del corte del deep. INFORMACIÓN, no
        # candado: el ruido de agregadores ya se filtró; vos juzgás si mueve un supuesto central (→ SOLICITAR_DEEP o
        # ajustar la decisión). Una decisión sobre un nombre con novedades que no mencionás es la que el Auditor objeta.
        L.append("NOVEDADES POSTERIORES AL DEEP (filings y titulares publicados después de lo que vio la tesis; "
                 "el mismo día del corte se incluye):")
        for tk in sorted(pack.novedades):
            L.append(f"- {tk}:")
            for linea in pack.novedades[tk]:
                L.append(f"    · {linea}")
        L.append("")
    if pack.vendidas:
        from backend.agentes.reconsideracion import render_vendidas
        L += render_vendidas(pack.vendidas)
    L.append("TENENCIAS (1 línea c/u — tesis / zona / retorno esperado / pérdida bear / falsador / edad de la tesis):")
    for r in pack.posiciones:
        L.append(f"- {r.ticker} {r.peso:.1%} [{r.estado_tesis}/{r.zona}] ret_esp "
                 f"{r.retorno_esperado if r.retorno_esperado is not None else '—'} · bear "
                 f"{r.perdida_bear if r.perdida_bear is not None else '—'} · {r.exige_el_precio or ''}"
                 + (f" · falsador: {r.falsador}" if r.falsador else "")
                 + (f" · tesis de {r.fecha_deep}" if r.fecha_deep else "")
                 + (" · ⚠sector-LEGACY" if getattr(r, "contexto_sectorial_legacy", False) else "") + _vtxt(r))
        lv = _linea_variant(r)
        if lv:
            L.append(lv)
        for nota in (r.notas_verificador or []):
            L.append(f"    ⓘ obs. Verificador: {nota}")
        for lp in (getattr(r, "lineas_puente", None) or []):
            L.append(f"    ⚖ {lp}")
    candidatas = sorted(pack.banca_en_zona + pack.radar,
                        key=lambda r: -(r.retorno_esperado if r.retorno_esperado is not None else -9e9))
    if candidatas:
        # auditoría capa de decisión (IA1 H2 = IA2 1.2/1.3, 23-12): UNA sola sección con el mismo formato para todas.
        # Antes las de zona COMPRA iban a BANCA (con tesis/variant/falsador) y el resto a RADAR (sin eso, "[bajo 8%]",
        # sensibilidad solo si cruzaba la zona) → el armado decidía qué se miraba primero.
        L.append("\nFICHAS VIGENTES QUE NO TENÉS (ordenadas por retorno esperado; la zona y el gatillo son datos de la "
                 "ficha, no una orden):")
        for r in candidatas:
            L.append(f"- {r.ticker} [zona {r.zona or '—'}] precio {_precio_con_corte(pack, r)} · gatillo {_usd(r.gatillo_compra)} · "
                     f"ret_esp {r.retorno_esperado if r.retorno_esperado is not None else '—'} · "
                     f"bear {r.perdida_bear if r.perdida_bear is not None else '—'}"
                     + (f" · tesis de {r.fecha_deep}" if r.fecha_deep else "")
                     + (" · ⚠sector-LEGACY" if getattr(r, "contexto_sectorial_legacy", False) else "") + _vtxt(r))
            if r.tesis:
                L.append(f"    tesis: {r.tesis}")
            lv = _linea_variant(r)
            if lv:
                L.append(lv)
            if r.falsador:
                L.append(f"    falsador: {r.falsador}")
            for nota in (r.notas_verificador or []):
                L.append(f"    ⓘ obs. Verificador: {nota}")
            for lp in (getattr(r, "lineas_puente", None) or []):
                L.append(f"    ⚖ {lp}")
    if pack.fichas_no_comprables:
        L.append("\nFICHAS NO COMPRABLES HOY (tienen deep y ficha, pero el candado NO deja abrir posición — leé el "
                 "MOTIVO; su valuación puede NO ser limpia, no la uses para sizar). SOLICITAR_DEEP re-hace el ANÁLISIS: "
                 "sirve si la tesis está vieja o el motivo es del análisis (Verificador/claims). NO arregla un bloqueo de "
                 "DATOS (conteo de acciones, deuda, flags del pack: eso lo corrige el mantenimiento de fichas) y una "
                 "tesis reciente sin evento nuevo NO se re-deepea (política de re-deeps). Están acá para que decidas "
                 "con TODO a la vista:")
        for r in pack.fichas_no_comprables:
            dist = (f" ({(r.precio / r.gatillo_compra - 1) * 100:+.0f}% del gatillo)"
                    if (r.precio and r.gatillo_compra) else "")
            L.append(f"- {r.ticker} [{r.estado_tesis}/{r.zona or '—'}] precio {_precio_con_corte(pack, r)}"
                     f" vs compra {_usd(r.gatillo_compra)}{dist} · ret_esp "
                     f"{r.retorno_esperado if r.retorno_esperado is not None else '—'} · bear "
                     f"{r.perdida_bear if r.perdida_bear is not None else '—'}"
                     + (f" · tesis de {r.fecha_deep}" if r.fecha_deep else "")
                     + (" · ⚠sector-LEGACY" if getattr(r, "contexto_sectorial_legacy", False) else "") + _vtxt(r))
            for m in (r.motivos_revision or []):
                L.append(f"    ⛔ motivo: {m}")
            if r.tesis:
                L.append(f"    tesis: {r.tesis[:200]}")
            if r.falsador:
                L.append(f"    falsador: {r.falsador}")
            for nota in (r.notas_verificador or []):
                L.append(f"    ⓘ obs. Verificador: {nota}")
            for lp in (getattr(r, "lineas_puente", None) or []):
                L.append(f"    ⚖ {lp}")
    if pack.oportunidades_top:
        L.append("\nOPORTUNIDADES NUEVAS (sin ficha, abajo del corte de auto-deep) — si alguna te interesa, "
                 "SOLICITAR_DEEP (no se puede comprar sin ficha):")
        for o in pack.oportunidades_top:
            def _f(x, suf="", pct=False):
                if x is None:
                    return "N/D"
                return f"{x*100:.0f}%" if pct else (f"{x}{suf}")
            mc = f"${o['market_cap']/1e9:.1f}B" if o.get("market_cap") else "N/D"
            L.append(f"- {o['ticker']} score {o['score']} [{o.get('cluster')}] · "
                     f"V {o.get('v')} · M {o.get('m')} · C {o.get('c')} · A {o.get('a')}")
            L.append(f"    datos: mkt_cap {mc} · EV/ventas {_f(o.get('ev_ventas'),'x')} · "
                     f"crec_yoy {_f(o.get('crecimiento_yoy'), pct=True)} · brecha {_f(o.get('brecha_raw'), pct=True)} · "
                     f"runway {_f(o.get('runway_meses'),'m')}")
    if pack.dossiers_sin_ficha:
        L.append("\nDOSSIERS YA ANALIZADOS (el comité los investigó pero NO son ficha viva comprable — tesis "
                 "sin promover o vencida). NO se pueden comprar sin refrescar; si alguno te interesa, SOLICITAR_DEEP "
                 "para volverlo ficha viva. Ordenados del dossier MÁS VIEJO al más nuevo:")
        for d in pack.dossiers_sin_ficha:
            edad = f"{d['edad_dias']}d" if d.get("edad_dias") is not None else "edad N/D"
            vere = (d.get("veredicto") or "?").upper()
            L.append(f"- {d['ticker']} · dossier {d.get('fecha') or '—'} ({edad}) · verif {vere}")
    if pack.alertas:
        L.append("\nALERTAS:")
        for a in pack.alertas:
            L.append(f"- [{a['tipo']}] {a.get('detalle', a['ticker'])}")
    if pack.exposicion_supuestos or pack.correlaciones:
        L.append("\nRIESGO CONJUNTO (diversificá por SUPUESTO, no por etiqueta de sector — dos 'sectores' pueden "
                 "ser un mismo driver; es INFORMACIÓN, no hay cap nuevo):")
        if pack.exposicion_supuestos:
            L.append("  Exposición por supuesto (% del NAV expuesto + PÉRDIDA del NAV si el supuesto falla, "
                     "= Σ peso·carga·|bear|):")
            for e in pack.exposicion_supuestos:
                factor = getattr(e, "factor", None) or (e[0] if isinstance(e, (list, tuple)) else "?")
                peso = getattr(e, "peso", None) if hasattr(e, "peso") else (e[1] if isinstance(e, (list, tuple)) else 0.0)
                tks = getattr(e, "tickers", None) or (e[2] if isinstance(e, (list, tuple)) and len(e) > 2 else [])
                perd = getattr(e, "perdida", None)
                perd_txt = f" · si falla: −{perd:.1%} del NAV" if isinstance(perd, (int, float)) else ""
                if factor == "idiosincratico":
                    # 30-12 (IA2 H8): no es UN supuesto — cada nombre falla por su cuenta; sumarlos como un shock
                    # común (−5,6% el 28-12) mezclaba CSU.TO, DLO y SAVE.PA como si cayeran juntos.
                    pn = getattr(e, "perdidas_nombre", None) or {}
                    peor = max(pn.items(), key=lambda kv: kv[1]) if pn else None
                    perd_txt = (f" · no es un supuesto común (cada nombre falla por su cuenta; no sumar): peor caso "
                                f"individual −{peor[1]:.1%} del NAV ({peor[0]})" if peor else " · no es un supuesto común")
                L.append(f"  · {factor}: {peso:.0%}{perd_txt} ({', '.join(tks)})")
            sol = _solapamientos(pack.exposicion_supuestos)
            if sol:
                L.append("  Solapamiento (un nombre que carga dos supuestos no cae dos veces: esas pérdidas no se suman): "
                         + "; ".join(sol))
        if pack.correlaciones:
            L.append("  Correlación empírica de retornos (pares que se mueven JUNTOS — diversificación aparente):")
            for c in pack.correlaciones:
                a, b, r = c[0], c[1], c[2]
                vent = f"{c[3]}d" if len(c) > 3 else ""
                nobs = f", {c[4]} obs" if len(c) > 4 else ""
                L.append(f"  · {a}~{b}: r={r} ({vent}{nobs})")
        L.append("  Pregunta de estrés: si el supuesto dominante falla (p.ej. el capex de IA cae 20%), ¿qué parte de "
                 "la cartera entra en su bear al mismo tiempo? Un nombre nuevo que apila sobre un supuesto ya "
                 "dominante NO diversifica aunque sea 'otro sector'.")
    if pack.decisiones_previas:
        L.append("\nMEMORIA POR NOMBRE (tu historial — continuidad, NO una orden; podés cambiar de opinión "
                 "diciendo QUÉ cambió):")
        for d in _memoria_a_mostrar(pack):
            orig, ult, fals = d.get("original") or {}, d.get("ultima") or {}, d.get("falsador") or {}
            if orig or ult:                                       # formato Capa 1 (memoria enriquecida)
                L.append(f"- {d.get('ticker')}:")
                if orig.get("tesis"):
                    L.append(f"    tesis ORIGINAL de entrada ({orig.get('ciclo', '?')}): {str(orig['tesis'])[:140]}")
                if ult:
                    ejec = ("" if ult.get("ejecutada", True) or ult.get("accion") not in
                            ("comprar", "aumentar", "recortar", "vender")       # caja/mantener no operan
                            else " [NO ejecutada — el gate la frenó"
                            + (f": {str(ult['motivo_gate'])[:160]}" if ult.get("motivo_gate") else "")
                            + "; NO es una orden pendiente]")
                    L.append(f"    última ({ult.get('ciclo', '?')}): {ult.get('accion')}{ejec} · conv "
                             f"{ult.get('conviccion')} · {str(ult.get('tesis', ''))[:140]}")
                desp = d.get("despues") or {}
                if desp:                                          # H8: corridas posteriores que no lo operaron
                    vez = "vez" if desp.get("corridas") == 1 else "veces"
                    L.append(f"    después corriste el PM {desp.get('corridas')} {vez} SIN operar {d.get('ticker')} "
                             f"(última: {desp.get('ultima_corrida')}).")
                    if desp.get("extracto"):
                        L.append(f"    lo que escribiste de {d.get('ticker')} el {desp.get('mencion')}: "
                                 f"«{desp['extracto']}»")
                    else:
                        L.append("    (en esas corridas no lo mencionaste)")
                if fals.get("afirmacion"):
                    estado_f = (" (falsador RESUELTO)" if fals.get("resuelto")
                                else " ⚠ VENCIDO — revisalo" if fals.get("vencido") else "")
                    desde = f" ({fals['ciclo']})" if fals.get("reescrito") and fals.get("ciclo") else ""
                    L.append(f"    tu falsador{desde}: {str(fals['afirmacion'])[:140]} (límite {fals.get('fecha', '?')})"
                             f"{estado_f}")
                    if fals.get("mataria") and str(fals["mataria"]).strip() not in str(fals["afirmacion"]):
                        L.append(f"      lo que lo mataría: {str(fals['mataria'])[:140]}")
                    rees = fals.get("reescrito") or {}
                    if rees:                                      # 29-12: la reescritura en prosa NO pisa el umbral
                        L.append(f"      el {rees.get('ciclo')} lo reescribiste sin métrica ni umbral: "
                                 f"«{str(rees.get('afirmacion', ''))[:140]}» — si lo cambiás, con métrica + umbral + fecha")
                vender = d.get("vender") or {}
                if vender.get("texto"):
                    L.append(f"    lo que te haría vender ({vender.get('ciclo')}): {str(vender['texto'])[:160]}")
            else:                                                # formato legacy (última acción + tesis plana)
                L.append(f"- {d.get('ticker')}: {d.get('accion')} ({d.get('tesis', '')[:80]})")
    if pack.pedidos_deep:
        L.append("\nTUS PEDIDOS DE DEEP (últimos 14 días) — qué pasó con cada uno. Un re-deep solo corre por CADENCIA "
                 "(nombre sin deep, tesis de 90+ días, ficha legacy, o un EVENTO posterior a la tesis que la puso "
                 "EN_REVISION); los resultados y eventos materiales re-encolan el deep SOLOS. Lo demás se descarta: "
                 "decidí con la ficha que hay y tu juicio.")
        for pd in pack.pedidos_deep[:12]:
            L.append(f"- {pd.get('ticker')} (pedido {pd.get('creado')}): {pd.get('estado')}"
                     + (f" — {pd['detalle']}" if pd.get("detalle") else ""))
    if pack.track_decisiones:
        L.append("\nAPRENDIZAJE — cómo te fue por TIPO de decisión (excedente vs el contrafáctual: comprar/aumentar "
                 "vs CAJA · vender/recortar vs SEGUIR TENIENDO; desde tu ÚLTIMA decisión, NO desde la compra). Es "
                 "para CALIBRAR, no para frenarte; con pocas empresas es ruido:")
        for t in pack.track_decisiones:
            ruido = " ⚠ n chico (ruido, no concluyas)" if t.get("ruido") else ""
            L.append(f"- {t['accion']}: excedente medio {t['excedente_medio']:+.1%} · mediana "
                     f"{t['excedente_mediana']:+.1%} · {t['n_empresas']} empresas{ruido}")
    if pack.presupuesto:
        L.append(f"\nPresupuesto: {pack.presupuesto}")
    return "\n".join(L)
