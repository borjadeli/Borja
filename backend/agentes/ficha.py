"""Ficha viva (r9, doc 80 §F) — la PRIMITIVA CENTRAL del sistema (reemplaza al dossier como objeto principal).

DOS RELOJES:
- **Lento** (tesis, escenarios, falsadores, clase): solo lo cambia el comité citando un hecho con `known_at` nuevo.
- **Rápido** (puente de valuación + zonas/gatillos + latido): 100% determinista, recalculado a diario y en cada
  filing, a costo $0. Los gatillos se DERIVAN de los escenarios con la aritmética del doc 80 — **ningún agente
  escribe un precio** (anti price-target libre).

El dossier (pydantic, inmutable, cacheado) es la EVIDENCIA que origina la ficha; la ficha es la VISTA VIVA que lo
envuelve y lo trasciende. Este módulo es PURO y determinista (testeable sin red ni LLM).

Aritmética del puente (doc 83 — cash bridge por escenario; supera al doc 80):
    EV_i = métrica_i × múltiplo_i                                                         # enterprise value terminal
    equity_i = EV_i − deuda_neta₀ + FCF_acum_i + emisión_i − distribuciones_i + deuda_convertida_i − K_i
    V_i  = max(0, equity_i) / (acciones₀ × (1 + dilución_SBC_i) + acciones_nuevas_i + acciones_conversión_i)
    E[V] = Σ prob_i · V_i ;  r(P) = (E[V] / P)^(1/T) − 1
    COMPRA  ⇔ r(P) ≥ hurdle[clase]  Y  pérdida esperada ≤ piso[clase]
    RECORTE ⇔ r(P) < hurdle_min ;  SALIDA ⇔ P > V_bull / (1 + hurdle_min)^T

Cash bridge (doc 83 §2): la deuda ya NO está congelada. Cada escenario lleva sus propios flujos de fuentes y
usos (FCF acumulado, emisión, deuda nueva/repago, distribuciones, conversión de instrumentos). new_debt y
debt_repaid se cancelan entre caja y deuda → el equity usa deuda_neta₀ + los flujos netos. `max(0,…)`: el común
no puede valer menos que cero (responsabilidad limitada). Con todos los flujos en 0 se reduce al puente viejo.
**El LLM aporta los flujos (hipótesis); el código hace la contabilidad** (ningún agente escribe la deuda terminal).
"""
from __future__ import annotations

import re
from dataclasses import asdict, dataclass, field, fields, replace
from datetime import date, timedelta

# Política por clase (hurdles/pisos), aprobada por el operador 2026-11-12 (doc 80 §3). Se puede pasar desde el
# ips.yaml; estos son los defaults. piso None = sin piso (especulativa: la limita el tamaño, no el downside).
# r9a #1 (calibración): hurdles bajados (el bear ya está en E[V] → sin doble-castigo); el piso es PÉRDIDA
# ESPERADA (prob_bear × pérdida_bear ≤ piso), no peor-caso; especulativa exige V_bull ≥ 5×P en vez de piso.
# #11 (auditoría IA1+IA2, 2026-12-17): estos hurdles son PROVISIONALES y están puestos A OJO — COMPRA exige
# E[V]/precio ≈ 1,40x (core) / 1,52x (satélite) / 1,73x (watchlist) a 3 años, lo que empuja casi todo a RECORTE.
# NO re-tunearlos a mano: CALIBRARLOS con la cartera SOMBRA cuando madure (≥20 decisiones) — medir qué hurdle
# separa ganadores de perdedores, no elegirlo por intuición. Hasta entonces, tratá las zonas como orientativas.
# C1 (auditoría IA1+IA2, 2026-12-17): "sin_clasificar" = clase de invertibilidad AUSENTE (el Analista no la
# fundamentó). NO es la más restrictiva en silencio: la ficha cae en datos_conflicted (EN_REVISION, no comprable)
# y usa este bucket neutro (hurdle conservador, SIN la regla 5x de especulativa, cap 0 en el IPS) hasta clasificar.
HURDLES_DEFAULT = {"core": 0.12, "satelite": 0.15, "especulativa": 0.20, "watchlist": 0.20, "sin_clasificar": 0.20}
# R5 (auditoría tanda 4, IA1+IA2 → operador 23-12): el piso de pérdida esperada SALE de la zona (no restringía a
# ninguna de las 58 fichas; la pérdida del bear queda como INFORMACIÓN para el PM). Se conserva el parámetro.
PISOS_DEFAULT = {"core": None, "satelite": None, "especulativa": None, "watchlist": None, "sin_clasificar": None}
HURDLE_MIN_DEFAULT = 0.08
_INF = float("inf")


@dataclass
class EscenarioF:
    nombre: str          # bull | base | bear
    metrica_terminal: float
    multiplo_salida: float
    anios: int
    prob: float
    # Cash bridge por escenario (doc 83 F1) — flujos de fuentes y usos. Default 0 → se reduce al puente viejo.
    # Los emite el comité como HIPÓTESIS; el código reconcilia. NO son un modelo de capital markets.
    fcf_cumulative: float = 0.0        # FCF operativo acumulado a T (incluye CAPEX de mantenimiento)
    new_equity_proceeds: float = 0.0   # caja NETA levantada por emisión primaria
    new_equity_shares: float = 0.0     # acciones nuevas emitidas por esa emisión
    new_debt: float = 0.0              # deuda nueva tomada (solo afecta el assert de caja; se cancela en el equity)
    debt_repaid: float = 0.0           # deuda repagada (idem)
    distributions: float = 0.0         # dividendos + recompras (salida de caja TOTAL)
    buyback_shares: float = 0.0        # acciones RECOMPRADAS (retiradas): bajan el denominador (recompra barata = accretiva)
    # auditoría tanda 3 (IA1+IA2, P0.2): la parte de `distributions` que son DIVIDENDOS. Salen de la caja de la empresa
    # (por eso están en distributions) pero los COBRA el accionista → el puente se los acredita en el retorno. None =
    # no separados (legacy): ver `_dividendos_por_accion`.
    dividends: float | None = None
    debt_converted: float = 0.0        # deuda que convierte a equity (F2): baja deuda → sube equity
    shares_converted: float = 0.0      # acciones emitidas por conversión de instrumentos (F2)
    senior_claims: float = 0.0         # K: claims senior al común que NO están en la deuda (preferidas, F2)
    dilucion_sbc: float | None = None  # dilución SBC específica del escenario (None → usa la de la ficha)
    # Valor por acción que el Analista calculó en el MEMO (COMPROMISOS), SOLO cuando difiere >5% del puente
    # (2026-12-22, operador: "que no quede en revisión por algo concreto"). Es un TOPE: el puente usa el MENOR de los
    # dos → la ficha nunca valúa más optimista que el propio memo (lectura conservadora), sin bloquearla. None = sin tope.
    valor_memo: float | None = None


@dataclass
class Puente:
    valor_accion: dict[str, float]      # por escenario (bear/base/bull)
    e_v: float                          # E[V] = Σ prob·V_i (equity por acción esperado)
    precio: float
    retorno_esperado: float             # r(P) anualizado
    perdida_bear: float                 # V_bear/P − 1
    horizonte: int
    exige_el_precio: str                # reverse: qué métrica/retorno pide el precio de hoy
    # auditoría tanda 3 (P0.2): dividendos cobrados por acción a T, por escenario, YA incluidos en `valor_accion`
    # (valor_accion = valor de la acción a T + dividendos cobrados). Vacío = ninguno.
    dividendos_accion: dict[str, float] = field(default_factory=dict)


@dataclass
class Gatillos:
    compra: float | None                # precio_equiv: P ≤ esto → zona COMPRA
    recorte: float | None               # P > esto → r(P) < hurdle_min
    salida: float | None                # P > esto → ni el bull paga el mínimo


@dataclass
class Latido:
    zona: str                           # COMPRA | MANTENER | RECORTE | SALIDA
    dist_a_compra: float | None         # precio/compra − 1 (cuán arriba de la zona de compra)
    eventos_abiertos: list[str] = field(default_factory=list)
    ultima_revision_llm: str | None = None


@dataclass
class Ficha:
    ticker: str
    nivel: str                          # CARTERA | BANCA | RADAR | COLA | ARCHIVO
    clase_d4: str                       # core | satelite | especulativa | watchlist
    cuello: str | None
    cobertura_datos: str                # FULL | PARCIAL
    # reloj LENTO (del comité)
    tesis_resumen: str
    dossier_id: str | None
    visto_hasta: str | None             # p.ej. "10-Q 2026Q2"
    estado: str                         # VIGENTE | EN_REVISION | VENCIDA | ROTA
    tope_duro: str | None               # YYYY-MM-DD (re-suscripción obligatoria)
    escenarios: list[EscenarioF]
    dilucion_total: float               # SBC/baseline al terminal (fallback si el escenario no trae dilucion_sbc)
    deuda_neta: float                   # deuda − caja HOY = D₀ − C₀ (puede ser negativa = caja neta)
    acciones: float
    caja: float | None = None           # C₀ (caja+liquidez hoy) — para el assert de caja del cash bridge (doc 83 F1)
    bajo_caja: bool = False             # E[V] < caja neta/acción → sospechoso (negocio destruye caja o escenarios malos; caso NNDM)
    instrumentos: list[Instrumento] = field(default_factory=list)   # inventario de capital (doc 83 F2)
    falsadores: list[dict] = field(default_factory=list)
    factores_carga: dict = field(default_factory=dict)   # {factor: intensidad 0/0.5/1} (F4/r12 #2: cap por factor toda la cartera)
    variant: dict | None = None          # D5 (doc 95 §5): variant perception del dossier (dónde difiere del consenso)
    conocido_hasta: str | None = None   # known_at del hecho más nuevo que vio la tesis (vigencia por evento)
    fecha_deep: str | None = None       # YYYY-MM-DD en que se (re)escribió la ficha — la REFERENCIA de vigencia
                                        # (triangulación 2ª IA): el poller compara eventos contra max(conocido_hasta,
                                        # fecha_deep) → un re-deep frena el loop de EN_REVISION; da TTL a extranjeros sin XBRL
    datos_conflicted: bool = False      # r9: banderas CONFLICTED (acciones feed≠XBRL, etc.) → NO comprable sin re-verificar
    extraccion_incompleta: bool = False  # doc 101 P0.3: el memo del Turno 1 se truncó/no cerró → los campos
                                        # estructurados pueden no reflejar el análisis completo; cae en datos_conflicted
    notas_verificador: list[str] = field(default_factory=list)   # observaciones del Verificador que NO gatean
                                        # (procedencia no ideal, etc.) → viajan al PM como CONTEXTO; el PM decide (operador 2026-12-17)
    contexto_sectorial_legacy: bool = False   # doc 99: dossier anterior al marco sectorial (posición en 'cuello', NO en
                                        # sector/cadena de valor) → el PM lo trata con cautela y puede pedir re-deep
    # auditoría tanda 2 (punto 1): ajustes EXPLÍCITOS del balance inicial que declaró el Analista (fuera del FCF), con
    # si se aplicaron a `deuda_neta`/`acciones`/`caja` y por qué no. Se muestran al PM. Vacío = ninguno / legacy.
    ajustes_balance: list[dict] = field(default_factory=list)
    motivos_revision: list[str] = field(default_factory=list)   # POR QUÉ quedó datos_conflicted / EN_REVISION (cada
                                        # regla que la marcó deja su motivo) → el PM lo ve en el packet (2026-12-21:
                                        # antes la ficha decía "EN_REVISION" sin decir por qué)
    # reloj RÁPIDO (del código) — None hasta recalcular
    puente: Puente | None = None
    gatillos: Gatillos | None = None
    latido: Latido | None = None
    historial: list[dict] = field(default_factory=list)

    def to_dict(self) -> dict:
        d = asdict(self)
        # `valor_memo` solo se escribe cuando hay tope (2026-12-22): una ficha sin tope queda IDÉNTICA al formato
        # previo → la lee también un proceso que todavía corre el código anterior (host sin reiniciar / rollback).
        for e in d.get("escenarios") or []:
            for k in ("valor_memo", "dividends"):
                if e.get(k) is None:
                    e.pop(k, None)
        if d.get("puente") is not None and not d["puente"].get("dividendos_accion"):
            d["puente"].pop("dividendos_accion", None)
        return d

    @classmethod
    def from_dict(cls, d: dict) -> "Ficha":
        d = _solo_campos(cls, dict(d))
        d["escenarios"] = [EscenarioF(**_solo_campos(EscenarioF, e)) for e in d.get("escenarios", [])]
        d["instrumentos"] = [Instrumento(**_solo_campos(Instrumento, i)) for i in d.get("instrumentos", [])]
        d["puente"] = Puente(**_solo_campos(Puente, d["puente"])) if d.get("puente") else None
        d["gatillos"] = Gatillos(**_solo_campos(Gatillos, d["gatillos"])) if d.get("gatillos") else None
        d["latido"] = Latido(**_solo_campos(Latido, d["latido"])) if d.get("latido") else None
        return cls(**d)


def _solo_campos(tipo, d: dict) -> dict:
    """Descarta claves que el dataclass no conoce (2026-12-22). Antes, una clave nueva escrita por código más nuevo
    hacía `TypeError` al cargar → el store quedaba VACÍO y el próximo `guardar()` pisaba todas las fichas."""
    campos = {f.name for f in fields(tipo)}
    return {k: v for k, v in d.items() if k in campos}


# auditoría tanda 4 (IA2, operador 23-12): 30 días vencía las extranjeras ANTES de sus próximos resultados (CSU.TO el
# 21-1, resultados ≈10-3) y una tenencia vencida no se re-deepeaba. ~100 días = un trimestre + el plazo de publicación:
# la ficha vive hasta los resultados siguientes. poller.revalidaciones_por_tiempo usa la misma constante.
_TTL_EXTRANJERO_DIAS = 100


def _es_extranjero(ticker: str) -> bool:
    """Ticker sin filings SEC (mercado no-US o numérico). Copia del heurístico de `poller._es_extranjero`
    (duplicado trivial a propósito: evita el import circular ficha↔poller)."""
    t = (ticker or "").upper()
    return ("." in t) or t[:1].isdigit()


def _tope_duro(ticker: str, fecha_deep: str) -> str | None:
    """Expiración DURA de la ficha. US → None (vigencia por EVENTO: el poller ve sus filings SEC). EXTRANJEROS →
    fecha_deep + TTL: no reportan a la SEC → sin tope quedarían VIGENTE/comprables para siempre hasta que la
    revalidación por tiempo (2/ciclo) los alcance (bug IA2). Al vencer → VENCIDA (el candado bloquea la compra)."""
    if not _es_extranjero(ticker):
        return None
    try:
        return (date.fromisoformat(str(fecha_deep)[:10]) + timedelta(days=_TTL_EXTRANJERO_DIAS)).isoformat()
    except Exception:  # noqa: BLE001
        return None


def _fecha_investigacion(dossier, hoy: date) -> str:
    """Fecha en que el dossier fue REALMENTE investigado (review IA1 #14: un dossier reutilizado del cache NO debe
    aparentar re-investigación de hoy). Se deriva de `meta.created_at`; si no está, cae a hoy (dossier fresco)."""
    meta = getattr(dossier, "meta", None)
    creado = getattr(meta, "created_at", None) if meta else None
    if creado is None:
        return hoy.isoformat()                      # sin meta → hoy (antes str(None)="None" truthy → "None", bug)
    try:
        return creado.date().isoformat() if hasattr(creado, "date") else (str(creado)[:10] or hoy.isoformat())
    except Exception:  # noqa: BLE001
        return hoy.isoformat()


def evaluar_vigencia(ficha: Ficha, *, ultimo_filing: str | None = None, hoy: date | None = None) -> str:
    """Vigencia por EVENTO (doc 80 §F), no TTL. Devuelve el estado nuevo (no lo fuerza): VENCIDA si pasó el tope
    duro; EN_REVISION si apareció un 10-Q/10-K POSTERIOR a lo que vio la tesis (comprar exige revisión posterior
    al último filing). Si no, conserva el estado. `ultimo_filing`/`conocido_hasta` = fechas ISO (YYYY-MM-DD)."""
    hoy = (hoy or date.today()).isoformat()
    if ficha.estado in ("ROTA",):
        return ficha.estado
    if ficha.tope_duro and hoy > ficha.tope_duro:
        return "VENCIDA"
    if ultimo_filing and ficha.conocido_hasta and ultimo_filing > ficha.conocido_hasta:
        return "EN_REVISION"
    return ficha.estado


# --------------------------------------------------------------------------- puente + zonas (puro)

def valor_accion(e: EscenarioF, *, deuda_neta: float, acciones: float, dilucion_total: float) -> float | None:
    """Equity por acción en el escenario `e` vía CASH BRIDGE (doc 83 §2.2). `deuda_neta`/`acciones` son los de
    HOY (D₀−C₀ y acciones₀); los flujos del escenario (FCF/emisión/conversión/distribuciones/K) salen de `e`.
    V_i = max(0, EV − deuda_neta₀ + FCF + emisión − distrib + deuda_convertida − K) / (acc₀×(1+SBC) + nuevas + conv).
    (new_debt y debt_repaid NO entran al equity: se cancelan entre caja y deuda; solo cuentan en el assert de caja.)"""
    if acciones is None or acciones <= 0:
        return None
    equity_terminal, acc_T = _equity_y_acciones(e, deuda_neta=deuda_neta, acciones=acciones,
                                                dilucion_total=dilucion_total)
    if acc_T <= 0:
        return None
    return max(0.0, equity_terminal) / acc_T              # el común no vale menos que cero (responsabilidad limitada)


def _equity_y_acciones(e: EscenarioF, *, deuda_neta, acciones, dilucion_total,
                       dc: float = 0.0, sc: float = 0.0, senior: float = 0.0, wcash: float = 0.0
                       ) -> tuple[float, float]:
    """Numerador (equity terminal) y denominador (acciones terminales) del cash bridge. `dc`/`sc`/`senior`/`wcash`
    son los efectos de los INSTRUMENTOS resueltos para el escenario (F2): deuda convertida, acciones por conversión,
    claims senior no-convertidos, caja por ejercicio de warrants. En 0 = sin resolver instrumentos (solo flujos)."""
    ev = e.metrica_terminal * e.multiplo_salida
    equity = (ev - (deuda_neta or 0.0)
              + (e.fcf_cumulative or 0.0) + (e.new_equity_proceeds or 0.0) - (e.distributions or 0.0)
              + (e.debt_converted or 0.0) + dc + wcash         # deuda que convierte a equity + caja de ejercicio
              - (e.senior_claims or 0.0) - senior)             # claims senior al común (preferidas no convertidas)
    dil = e.dilucion_sbc if e.dilucion_sbc is not None else (dilucion_total or 0.0)
    acc_T = (acciones * (1.0 + max(0.0, dil)) + (e.new_equity_shares or 0.0) + (e.shares_converted or 0.0)
             + sc - (e.buyback_shares or 0.0))        # recompras retiran acciones (la caja ya salió en distributions)
    return equity, acc_T


# --------------------------------------------------------------------------- inventario de instrumentos (doc 83 F2)

@dataclass
class Instrumento:
    """Un instrumento de capital material (doc 83 §2.1). El inventario con cita al filing es la pieza que faltaba:
    sin él, un share count 'fully diluted' sumado a mano es engañoso (caso MP). El resolver decide por TÉRMINOS."""
    id: str
    tipo: str                           # convertible | convertible_preferred | warrant | term_debt
    principal: float = 0.0              # nominal (USD)
    conversion_price: float | None = None   # convierte si V_i ≥ este precio (if-converted)
    potential_shares: float = 0.0       # acciones si convierte/ejerce
    en_deuda_xbrl: bool = False         # YA está contado en deuda_neta → al convertir se RESTA (no doble-contar)
    liq_preference: float = 0.0         # preferida: piso de liquidación (USD), senior al común si no convierte
    strike: float | None = None         # warrant: precio de ejercicio (entra caja al ejercer)
    hedge_cap: float | None = None      # capped call: hasta este precio la dilución del convertible se neutraliza
    mandatory: bool = False             # preferida/nota MANDATORY: convierte SÍ o SÍ a T (nunca queda senior), aunque OTM
    liquidacion_efectivo: bool = False  # convertible con principal CASH-SETTLED (caso MKSI): al convertir el principal
                                        # se paga en EFECTIVO, NO vuelve al equity; solo el exceso se liquida en acciones
                                        # (auditoría IA1+IA2 2026-12-18) → no se resta de la deuda al convertir.
    cita: str | None = None             # accession/filing (procedencia obligatoria)

    def umbral(self) -> float | None:
        """Precio sobre el que el instrumento convierte/se ejerce. Un warrant listado SIN strike se asume
        penny/vested (in-the-money) → umbral 0 (siempre se ejerce, diluye) en vez de caer al vacío (caso ACHR)."""
        if self.tipo == "warrant":
            return self.strike if self.strike is not None else 0.0
        return self.conversion_price


def _shares_efectivas(j: Instrumento, v: float) -> float:
    """Acciones NETAS que emite el instrumento al convertir/ejercer a valor por acción `v`, según su MODALIDAD de
    liquidación y su capped call (auditoría IA1 2026-12-21, que completa el fix del 18-12). Con N = potential_shares,
    K = precio de conversión y C = hedge_cap, el capped call le DEVUELVE a la empresa acciones por
    N·(min(v,C) − K)/v (su payoff entre K y C):
    - principal en ACCIONES (físico): el tenedor recibe N y la deuda vuelve al equity →
      neto = N − N·max(0, min(v,C) − K)/v. Bajo el cap = N·K/v (las acciones del PRINCIPAL siempre se emiten; antes
      devolvía 0 y además sumaba el principal al equity → equity gratis).
    - principal en EFECTIVO (net-share, `liquidacion_efectivo`): solo el EXCESO N·(v−K)/v sale en acciones; con cap
      el neto es N·max(0, v − max(K, min(v,C)))/v (= 0 bajo el cap, N·(v−C)/v arriba). Antes, SIN cap devolvía N
      enteras además de dejar el principal en la deuda → doble conteo.
    Warrants: N (el cash del strike lo suma el resolver)."""
    n = j.potential_shares
    if j.tipo == "warrant" or n <= 0:
        return n
    k = j.conversion_price if j.conversion_price else (j.principal / n if j.principal else None)
    if k is None or v <= 0:
        return 0.0 if j.liquidacion_efectivo else n
    c = j.hedge_cap
    if j.liquidacion_efectivo:
        piso = max(k, min(v, c)) if c is not None else k
        return n * max(0.0, v - piso) / v
    devuelto = n * max(0.0, min(v, c) - k) / v if c is not None else 0.0
    return n - devuelto


def resolver_instrumentos(e: EscenarioF, *, deuda_neta: float, acciones: float, dilucion_total: float,
                          instrumentos: list["Instrumento"], iters: int = 60) -> tuple[float | None, dict]:
    """Resuelve los instrumentos POR TÉRMINOS en el escenario `e` (doc 83 §2.4), no por etiqueta: convierte si
    V_i ≥ umbral (if-converted del EPS diluido). Itera a punto fijo (V depende de la resolución y viceversa).
    - convertible/preferida que convierte → + acciones; si en_deuda_xbrl, además −deuda (vuelve al equity).
    - convertible/preferida que NO convierte y NO está en deuda → claim SENIOR = max(principal, liq_preference).
    - warrant in-the-money → + acciones + caja de ejercicio (strike×acciones).
    - term_debt → se maneja en el cash bridge (flujos), no acá.
    Devuelve (V_i, detalle). V_i=None si faltan insumos."""
    if acciones is None or acciones <= 0:
        return None, {}
    reales = [j for j in (instrumentos or []) if j.tipo != "term_debt"]
    mand = {j.id for j in reales if getattr(j, "mandatory", False)}   # mandatory: siempre convierte, nunca senior
    convertidos: set[str] = set(mand)
    v = 0.0
    v_prev = None
    for _ in range(iters):
        dc = sc = senior = wcash = 0.0
        for j in reales:
            if j.id in convertidos:
                s = _shares_efectivas(j, v)
                sc += s
                if j.tipo == "warrant":
                    wcash += (j.strike or 0.0) * s
                elif j.en_deuda_xbrl and not j.liquidacion_efectivo:
                    dc += j.principal          # convierte y estaba en deuda → vuelve al equity
                elif j.liquidacion_efectivo and not j.en_deuda_xbrl:
                    # auditoría tanda 4 (IA1 §7.2): el principal CASH-SETTLED se paga igual aunque el instrumento no
                    # esté en deuda_neta → se resta (antes no se restaba en ningún lado: 19,09 vs 18,18 del mismo
                    # pasivo declarado dentro de la deuda). Ninguna ficha actual usa esta combinación.
                    senior += j.principal
                # liquidacion_efectivo: el principal se paga en CASH (no vuelve al equity) → queda en deuda_neta
                # (equity más bajo por el principal); solo el exceso diluye vía `sc` (auditoría IA1+IA2 MKSI).
            elif j.tipo != "warrant" and not j.en_deuda_xbrl:   # no convierte y no está en deuda → senior al común
                senior += max(j.principal, j.liq_preference)
        equity, acc_T = _equity_y_acciones(e, deuda_neta=deuda_neta, acciones=acciones,
                                           dilucion_total=dilucion_total, dc=dc, sc=sc, senior=senior, wcash=wcash)
        if acc_T <= 0:
            return None, {}
        v = max(0.0, equity) / acc_T
        nuevos = mand | {j.id for j in reales if j.umbral() is not None and v >= j.umbral()}
        # Convergencia (auditoría IA1 2026-12-21): las acciones netas dependen CONTINUAMENTE de v (capped call /
        # net-share) → no alcanza con que no cambie el SET de convertidos; también tiene que estabilizarse v.
        if nuevos == convertidos and v_prev is not None and abs(v - v_prev) <= 1e-6 * max(1.0, abs(v)):
            break
        convertidos, v_prev = nuevos, v
    return round(v, 4), {"convertidos": sorted(convertidos), "deuda_convertida": round(dc, 2),
                         "acciones_nuevas": round(sc, 2), "claims_senior": round(senior, 2)}


def cash_terminal(e: EscenarioF, *, caja_hoy: float) -> float:
    """Caja terminal del escenario C_T = C₀ + FCF_acum + emisión + deuda_nueva − repago − distribuciones (doc 83)."""
    return ((caja_hoy or 0.0) + (e.fcf_cumulative or 0.0) + (e.new_equity_proceeds or 0.0)
            + (e.new_debt or 0.0) - (e.debt_repaid or 0.0) - (e.distributions or 0.0))


def cash_bridge_ok(e: EscenarioF, *, caja_hoy: float, caja_minima: float = 0.0) -> tuple[bool, float]:
    """Assert anti-doble-conteo (doc 83): la caja terminal no puede caer bajo la mínima operativa. Si cae, el
    escenario gastó caja que no tiene (funding_unresolved: el Analista debe explicar cómo se cubre). (ok, C_T)."""
    ct = cash_terminal(e, caja_hoy=caja_hoy)
    return (ct >= (caja_minima or 0.0) - 1e-6, round(ct, 4))


def _por_nombre(escenarios: list[EscenarioF], *, deuda_neta, acciones, dilucion_total,
                instrumentos: list["Instrumento"] | None = None) -> dict[str, float]:
    """Valor por acción de cada escenario. Si hay inventario de instrumentos (F2), los RESUELVE por términos
    (if-converted, iterativo); si no, usa el cash bridge de flujos directo (F1)."""
    out: dict[str, float] = {}
    for e in escenarios:
        if instrumentos:
            v, _det = resolver_instrumentos(e, deuda_neta=deuda_neta, acciones=acciones,
                                            dilucion_total=dilucion_total, instrumentos=instrumentos)
        else:
            v = valor_accion(e, deuda_neta=deuda_neta, acciones=acciones, dilucion_total=dilucion_total)
        if v is not None:
            # R4 (operador 23-12, auditoría tanda 4 IA1+IA2): el "menor entre memo y puente" SALE como valuación
            # central — elegía el error cuando el equivocado era el memo y no era "nunca más optimista" (ASPI, WOLF).
            # `valor_memo` queda como CONTRASTE informativo (nota al PM con las dos cifras y su zona).
            out[e.nombre] = round(v, 4)
    return out


_TOL_SUMA_PROB = 0.02           # las probabilidades deben sumar 1 (±2pp de redondeo)


def validar_escenarios(escenarios: list[EscenarioF]) -> str | None:
    """¿Los escenarios dan un número? (auditoría tanda 3, IA2: `calcular_puente` descartaba EN SILENCIO un escenario
    incompleto, renormalizaba las probabilidades y usaba el horizonte mayor → un número que no era el del Analista).
    Regla general: un escenario incompleto NO da número; horizontes distintos NO se mezclan; las probabilidades suman 1.
    Devuelve el motivo (texto) si NO son válidos, None si sí. Pura."""
    esc = [e for e in (escenarios or []) if e is not None]
    if not esc:
        return "sin escenarios"
    # auditoría tanda 4 (IA1 §7.2): con SOLO el base (p=1) la ficha quedaba en COMPRA — faltaban los extremos y nadie lo
    # notaba. El método promete bull/base/bear: si falta uno (o se repite), no hay número (no se inventa ni renormaliza).
    nombres = sorted(str(e.nombre) for e in esc)
    if nombres != ["base", "bear", "bull"]:
        return f"faltan escenarios: se esperan bull/base/bear y hay {', '.join(nombres)}"
    incompletos = [e.nombre for e in esc if e.metrica_terminal is None or e.multiplo_salida is None
                   or not e.anios or e.anios <= 0 or e.prob is None or e.prob < 0]
    if incompletos:
        return f"escenario(s) incompleto(s): {', '.join(map(str, incompletos))} (falta métrica, múltiplo, horizonte o prob)"
    horizontes = sorted({int(e.anios) for e in esc})
    if len(horizontes) > 1:
        return f"horizontes distintos entre escenarios ({', '.join(map(str, horizontes))} años): no se mezclan"
    suma = sum(e.prob for e in esc)
    if abs(suma - 1.0) > _TOL_SUMA_PROB:
        return f"las probabilidades suman {suma:.2f}, no 1"
    return None


def _dividendos_por_accion(e: EscenarioF, *, acciones: float, dilucion_total: float) -> float:
    """Dividendos COBRADOS por acción hasta T (auditoría tanda 3, IA1+IA2 P0.2). Regla económica: un dividendo sale de
    la caja de la empresa (ya está restado en `distributions`) pero lo cobra el accionista → es parte de su retorno.
    Antes el puente lo restaba y nunca lo acreditaba (0522.HK: 6,9% vs 9,7% total según su propio memo).
    - `dividends` explícito → ese monto, topeado a `distributions` (solo se acredita lo que salió de la caja).
    - legacy (None) y SIN recompra modelada (`buyback_shares` = 0) → toda la distribución es efectivo que recibe el
      accionista (dividendo puro, o recompra sin acciones retiradas: si no, ese efectivo se perdería del modelo).
    - legacy con recompra (`buyback_shares` > 0) → la parte de dividendo no se sabe → 0 (conservador; re-extraer).
    Por acción sobre el MAYOR conteo entre hoy y T (conservador: no infla el dividendo por recompras). Sin reinversión."""
    dist = max(0.0, e.distributions or 0.0)
    if dist <= 0:
        return 0.0
    if e.dividends is not None:
        div = min(max(0.0, e.dividends), dist)
    elif (e.buyback_shares or 0.0) <= 0:
        div = dist
    else:
        return 0.0
    dil = e.dilucion_sbc if e.dilucion_sbc is not None else (dilucion_total or 0.0)
    acc_T = (acciones * (1.0 + max(0.0, dil)) + (e.new_equity_shares or 0.0) + (e.shares_converted or 0.0)
             - (e.buyback_shares or 0.0))
    denom = max(acciones, acc_T)
    return div / denom if denom > 0 else 0.0


ACCIONES_MIN = 1000      # conteo de acciones por debajo de esto = placeholder del pack, no un dato


def calcular_puente(escenarios: list[EscenarioF], *, precio: float, deuda_neta: float, acciones: float,
                    dilucion_total: float, clase: str,
                    hurdles=None, pisos=None, hurdle_min: float = HURDLE_MIN_DEFAULT,
                    bull_min_especulativa: float | None = None, instrumentos: list["Instrumento"] | None = None,
                    valores_override: dict[str, float] | None = None
                    ) -> tuple[Puente, Gatillos, Latido] | None:
    """Corazón del reloj rápido: de los escenarios (reloj lento) + el precio de hoy → puente, zonas y latido.
    Puro. None si faltan insumos (precio/acciones/escenarios). `clase` elige hurdle y piso. `instrumentos` (F2):
    inventario que el resolver aplica por escenario (converts/preferidas/warrants). `valores_override` (solo para
    INFORMAR, p.ej. "¿qué zona daría el memo?"): reemplaza el valor por acción de esos escenarios."""
    hurdles = hurdles or HURDLES_DEFAULT
    pisos = pisos or PISOS_DEFAULT
    # auditoría tanda 3 (IA2): escenarios inválidos (incompletos / horizontes distintos / probs que no suman 1) NO dan
    # número. Antes se descartaba el incompleto en silencio y se renormalizaba (el motivo lo registra el backfill).
    if validar_escenarios(escenarios) is not None:
        return None
    vivos = [e for e in escenarios if e is not None]
    # 28-12 (SNG.DE): el pack traía acciones=1.0 (relleno) y el puente daba 39% / bull 20x a la vista del PM.
    # Un conteo menor a ACCIONES_MIN no es de ninguna empresa cotizada: es un dato faltante.
    if precio is None or precio <= 0 or not acciones or acciones < ACCIONES_MIN:
        return None
    por = _por_nombre(vivos, deuda_neta=deuda_neta, acciones=acciones, dilucion_total=dilucion_total,
                      instrumentos=instrumentos)
    if valores_override:      # valores del MEMO: son SIN dividendos (como `por`) → se reemplazan antes de sumarlos
        por.update({k: round(float(v), 4) for k, v in valores_override.items() if k in por and v is not None})
    if len(por) != len(vivos):     # un escenario sin valor (faltan insumos) → sin número (no se renormaliza)
        return None
    # P0.2 (tanda 3): valor total por acción a T = valor de la acción + dividendos cobrados en el camino.
    divs = {e.nombre: round(_dividendos_por_accion(e, acciones=acciones, dilucion_total=dilucion_total), 4)
            for e in vivos}
    por = {n: round(v + divs.get(n, 0.0), 4) for n, v in por.items()}
    suma_prob = sum(e.prob for e in vivos) or 1.0
    e_v = sum((e.prob / suma_prob) * por[e.nombre] for e in vivos)
    T = vivos[0].anios                                            # horizonte compartido (validado: todos iguales)
    hurdle = float(hurdles.get(clase) if hurdles.get(clase) is not None else HURDLES_DEFAULT.get(clase, 0.30))
    piso = pisos.get(clase)                                        # None = sin piso
    v_bear = por.get("bear")
    v_bull = por.get("bull")
    prob_bear = next((e.prob / suma_prob for e in vivos if e.nombre == "bear"), 0.0)

    r_p = (e_v / precio) ** (1.0 / T) - 1.0 if e_v > 0 else -1.0
    perdida_bear = (v_bear / precio - 1.0) if v_bear is not None else None

    # precios equivalentes de cada gatillo (la condición es política; el precio es su equivalente de hoy):
    p_compra_ret = e_v / ((1.0 + hurdle) ** T) if e_v > 0 else None
    # piso = pérdida ESPERADA máxima (r9a #1): prob_bear × (1 − V_bear/P) ≤ piso → P ≤ V_bear/(1 − piso/prob_bear)
    if v_bear is not None and piso is not None and piso < 1 and prob_bear > 0:
        k = 1.0 - piso / prob_bear
        p_compra_piso = (v_bear / k) if k > 0 else _INF           # k≤0 → la pérdida esperada nunca excede el piso
    else:
        p_compra_piso = _INF
    # R2 (operador 23-12, auditoría tanda 4): el bull ≥5× de las especulativas SALE por default (None). El upside
    # queda como dato (valor_accion bull / precio) para el juicio del PM.
    p_compra_bull = (v_bull / bull_min_especulativa) if (clase == "especulativa" and v_bull is not None
                                                         and bull_min_especulativa) else _INF
    compra = None if p_compra_ret is None else round(min(p_compra_ret, p_compra_piso, p_compra_bull), 4)
    recorte = round(e_v / ((1.0 + hurdle_min) ** T), 4) if e_v > 0 else None
    salida = round(v_bull / ((1.0 + hurdle_min) ** T), 4) if v_bull is not None else None

    # zona (de más barato a más caro: COMPRA ≤ compra < MANTENER ≤ recorte < RECORTE ≤ salida < SALIDA)
    if compra is not None and precio <= compra:
        zona = "COMPRA"
    elif recorte is not None and precio > recorte and (salida is None or precio <= salida):
        zona = "RECORTE"
    elif salida is not None and precio > salida:
        zona = "SALIDA"
    else:
        zona = "MANTENER"
    dist = round(precio / compra - 1.0, 4) if compra and compra > 0 else None

    exige = (f"rendir {hurdle:.0%} a {T}a pide ≤ ${p_compra_ret:,.2f}; hoy ${precio:,.2f} "
             f"(retorno esperado {r_p:.0%})") if p_compra_ret else "sin insumos para el reverse"
    puente = Puente(valor_accion=por, e_v=round(e_v, 4), precio=round(precio, 4),
                    retorno_esperado=round(r_p, 4), perdida_bear=round(perdida_bear, 4) if perdida_bear is not None else None,
                    horizonte=T, exige_el_precio=exige,
                    dividendos_accion={n: d for n, d in divs.items() if d > 0})
    gatillos = Gatillos(compra=compra, recorte=recorte, salida=salida)
    latido = Latido(zona=zona, dist_a_compra=dist)
    return puente, gatillos, latido


# --------------------------------------------------------------------------- backfill desde el dossier

def _variant_a_dict(v) -> dict | None:
    """Normaliza la variant perception (D5) a dict. Acepta pydantic (model_dump), dict o None. Si todos los
    campos de texto están vacíos (dossier legacy o Analista que no diferenció) → None (no ensucia la ficha)."""
    if v is None:
        return None
    d = v.model_dump() if hasattr(v, "model_dump") else dict(v)
    if not any((d.get(k) or "").strip() for k in ("consenso_mercado", "vista_propia", "evidencia_que_resuelve")):
        return None
    return d


# re-audit IA2 §1: métricas de falsador que `valor_fn` (poller) puede resolver desde el pack XBRL → un falsador
# DURO sobre una de estas (con operador+umbral) es "mecánico" (dispara por dato); una métrica fuera de acá
# (margen no-GAAP, hito cualitativo) NO es mecánica → no entra a la regla de salida automática.
_METRICAS_FALSADOR_PACK = {"revenue", "revenue_q", "cash", "liquidez", "operating_income_loss", "gross_profit",
                           "fcf", "long_term_debt", "debt_current", "deuda_neta", "shares_outstanding",
                           "cash_runway_months", "market_cap", "enterprise_value"}
# re-audit IA2 ronda 3: métricas de FLUJO (período-dependientes). Un falsador de flujo (ventas FY2027 < X) se
# compararía contra el último FY REPORTADO (FY2025) y daría un falso CONFIRMED al nacer. Por eso un falsador de
# flujo SOLO es mecánico si trae `periodo_objetivo` (así `confirmados_para_salida` lo pospone hasta que el período
# sea reportable). Sin período → cae a REVISIÓN (no auto-dispara). Los SALDOS (cash/deuda/shares) son "actuales" → ok.
_METRICAS_FALSADOR_FLUJO = {"revenue", "revenue_q", "operating_income_loss", "gross_profit", "fcf"}


def aplicar_ajustes_balance(dossier, *, deuda_neta: float, acciones: float, caja: float | None,
                            rechazados: list[int] | None = None) -> tuple[float, float, float | None, list[dict], list[str]]:
    """Aplica UNA vez los `ajustes_balance` del Analista a la foto de HOY (auditoría tanda 2, punto 1):
    caja_no_disponible → +deuda neta, −caja · caja_adicional → −deuda neta, +acciones · activo_no_operativo → −deuda
    neta · pasivo_tipo_deuda → +deuda neta.
    `caja` = caja DISPONIBLE (auditoría tanda 3, IA2 P0.1): una reclasificación o un activo financiero NO es caja (AG1.DE
    declaraba caja $2.496M con ~$757M de efectivo contable: la reclasificación ABS se había sumado como caja). Regla
    general: un ajuste que no es efectivo que entró tiene variación de caja CERO — solo mueve la deuda neta (el valor).
    La única caja_adicional que entra a `caja` es una EMISIÓN posterior al cierre (trae acciones: efectivo que entró).
    NO se aplica: (a) un ajuste que SUBE el valor sin fuente trazable (`rechazados`, del Verificador);
    (b) caja no disponible que en total supera 10× la caja del pack (error de ESCALA: órdenes de magnitud → no se
    ajusta, se marca para reconciliar). Devuelve (deuda_neta, acciones, caja, registro, motivos).

    2026-12-22 (caso VST): salidas de caja POSTERIORES al balance (una adquisición pagada, una preferida redimida)
    pueden superar la caja del pack sin ser un error — el excedente se pagó con deuda (revolver/deuda nueva). Antes el
    umbral era 1,05× y se rechazaba todo (VST: $4.200M vs caja $2.743M) → ficha EN_REVISION. Ahora se aplica: la deuda
    neta sube por el total (mismo efecto que pagar con caja + deuda), la caja queda en 0 y el registro lo explica."""
    aj = list(getattr(dossier, "ajustes_balance", None) or [])
    rech = set(rechazados or [])
    no_disp = sum(max(0.0, float(getattr(a, "monto_usd", 0.0) or 0.0)) for a in aj
                  if getattr(a, "tipo", "") == "caja_no_disponible")
    escala_mala = caja is not None and no_disp > max(0.0, caja) * 10.0 + 1.0
    caja0 = caja
    registro: list[dict] = []
    motivos: list[str] = []
    for i, a in enumerate(aj):
        tipo, monto = getattr(a, "tipo", ""), float(getattr(a, "monto_usd", 0.0) or 0.0)
        acc_extra = float(getattr(a, "acciones", 0.0) or 0.0)
        aplicado, motivo = True, None
        if monto < 0 or acc_extra < 0:
            aplicado, motivo = False, "monto/acciones NEGATIVOS (el signo lo da el tipo): error de extracción"
            motivos.append(f"ajuste de balance '{getattr(a, 'concepto', '')[:60]}' con signo inválido → no se "
                           "aplicó; re-extraer (doc 101: rechazar, no corregir)")
        elif i in rech:
            aplicado, motivo = False, "sin ancla textual en el memo (Verificador: fidelidad de la extracción)"
        elif tipo == "caja_no_disponible" and escala_mala:
            aplicado, motivo = False, "la caja no disponible total supera 10× la caja del pack (probable error de escala)"
        if aplicado:
            if tipo == "caja_no_disponible":
                deuda_neta += monto
                caja = None if caja is None else caja - monto
            elif tipo == "caja_adicional":
                deuda_neta -= monto
                if acc_extra > 0:          # emisión posterior al cierre: efectivo que entró → caja disponible
                    caja = None if caja is None else caja + monto
                # Sin emisión NO entra a `caja` (IA2 tanda 3 P0.1): los Analistas usan este tipo también para caja
                # restringida (CENX, WULF), caja ya usada para pagar deuda (MOD) e inversiones (UEC). La corrección de
                # un tag de caja VIEJO del pack (AAOI 2015, TMDX 2022, IESC 2023) se arregla en el pack, no acá.
                acciones += acc_extra
            elif tipo == "activo_no_operativo":   # participación/inversión fuera de la métrica: valor, NO caja
                deuda_neta -= monto
            elif tipo == "pasivo_tipo_deuda":
                deuda_neta += monto
            elif tipo == "deuda_ya_cancelada":
                # R10 (operador 23-12, IA2; caso EXE $875M): deuda que el pack cuenta pero ya NO existe a la fecha del
                # balance (tag viejo / rescatada antes del cierre) → baja la deuda neta. No es caja.
                deuda_neta -= monto
        registro.append({"concepto": getattr(a, "concepto", ""), "tipo": tipo, "monto_usd": monto,
                         "acciones": acc_extra, "aplicado": aplicado, "motivo": motivo,
                         "source_url": getattr(a, "source_url", None)})
    if escala_mala:
        motivos.append(f"caja no disponible declarada (${no_disp / 1e6:,.0f}M) más de 10× la caja del pack "
                       f"(${(caja or 0.0) / 1e6:,.0f}M) → no se aplicó; reconciliar la escala")
    elif caja is not None and caja < 0 and caja0 is not None and caja0 >= 0 and no_disp > 0:
        # salidas de caja post-balance mayores que la caja: el excedente se financió con deuda. La deuda neta ya subió
        # por el total (arriba); la caja no puede quedar negativa → 0. Se deja la explicación en el registro.
        excedente = -caja
        caja = 0.0
        # auditoría tanda 4 (IA2, IESC): si el Analista declaró caja que el pack no ve, el "excedente" puede no existir
        # (la caja del pack es un tag viejo) → no se afirma deuda nueva. La deuda neta ya refleja todo en ambos casos.
        caja_no_vista = sum(r["monto_usd"] for r in registro
                            if r["tipo"] == "caja_adicional" and r["aplicado"] and not r["acciones"])
        for r in registro:
            if r["tipo"] == "caja_no_disponible" and r["aplicado"]:
                r["nota"] = ((f"las salidas de caja declaradas (${no_disp / 1e6:,.0f}M) superan la caja del pack "
                              f"(${(caja0 or 0) / 1e6:,.0f}M), pero el Analista declara ${caja_no_vista / 1e6:,.0f}M de "
                              "caja que el pack no ve: puede no haber deuda nueva. La deuda neta ya refleja ambas; la "
                              "caja de la ficha queda en 0 hasta reconciliar el dato del pack")
                             if caja_no_vista > 0 else
                             # auditoría tanda 4 (IA1 §7.1, VST): que el puente cierre NO documenta deuda nueva → no
                             # se afirma el origen del financiamiento; solo cómo entra al cálculo.
                             (f"las salidas de caja declaradas (${no_disp / 1e6:,.0f}M) superan la caja del pack "
                              f"(${(caja0 or 0) / 1e6:,.0f}M): el excedente (${excedente / 1e6:,.0f}M) entra como deuda "
                              "neta; el origen de ese financiamiento no está documentado (reconciliar)"))
    return deuda_neta, acciones, caja, registro, motivos


_RE_ACCN = re.compile(r"\b\d{10}-?\d{2}-?\d{6}\b")
# documento concreto en EDGAR: /Archives/edgar/data/<cik>/... o el visor inline (/ix?doc=/Archives/...)
_RE_SEC_DOC = re.compile(r"sec\.gov/(?:ix\?doc=/)?archives/edgar/data/\d+", re.IGNORECASE)


def _cita_es_filing(cita: str | None) -> bool:
    """¿La cita apunta a un filing CONCRETO? (accession number o URL de un documento en EDGAR). Pura.
    Auditoría tanda 3 (IA2): antes bastaba que dijera "sec.gov" → "https://www.sec.gov/" pelado contaba como filing y
    la deuda del inventario pisaba la del pack sin conflicto."""
    c = (cita or "").strip()
    return bool(c) and (bool(_RE_ACCN.search(c)) or bool(_RE_SEC_DOC.search(c)))


def backfill_desde_dossier(ticker: str, dossier, *, deuda_neta: float, acciones: float, precio: float | None,
                           cuello: str | None = None, nivel: str = "BANCA", cobertura: str = "FULL",
                           visto_hasta: str | None = None, conocido_hasta: str | None = None,
                           datos_conflicted: bool = False, caja: float | None = None,
                           dossier_id: str | None = None, hoy: date | None = None,
                           motivos_datos: list[str] | None = None, ajustes_rechazados: list[int] | None = None,
                           **pol) -> Ficha:
    """Construye la ficha desde un Dossier ya cacheado ($0). Reloj lento = escenarios/clase/falsador del dossier;
    reloj rápido = calculado con el precio actual. `dossier` = schemas.Dossier (o stub con los mismos campos)."""
    hoy = hoy or date.today()
    motivos: list[str] = list(motivos_datos or [])
    notas_backfill: list[str] = []    # observaciones que NO bloquean (viajan al PM en notas_verificador)
    if datos_conflicted and not motivos:
        motivos.append("datos del pack no reconciliados (motivo no detallado por el caller)")
    inv = getattr(dossier, "invertibilidad", None)
    # C1 (auditoría IA1+IA2, 2026-12-17): clase AUSENTE ≠ "la más restrictiva en silencio". Antes `or "especulativa"`
    # forzaba la regla V_bull≥5×P + cap 10% SIN que el Analista la fundamentara (caso BELFB/ICHR/SHMD por goteo:
    # gatillo de compra $73 para una acción de $210, por debajo del propio bear). Ahora: sin clase explícita → la
    # ficha NO sale VIGENTE (datos_conflicted → EN_REVISION) y usa `sin_clasificar` (sin 5x, cap 0 en el IPS) → el PM
    # ve que falta clasificar y el determinismo no decide en silencio. El Analista debe emitir la clase; no se inventa.
    _clase_declarada = getattr(inv, "analyst_classification", None)
    clase_ausente = _clase_declarada is None
    clase = _clase_declarada or "sin_clasificar"
    if clase_ausente:
        datos_conflicted = True
        motivos.append("clase de invertibilidad AUSENTE (el Analista no la emitió)")
    escen = [EscenarioF(nombre=e.nombre, metrica_terminal=e.metrica_terminal, multiplo_salida=e.multiplo_salida,
                        anios=e.anios, prob=e.prob,
                        fcf_cumulative=getattr(e, "fcf_cumulative", 0.0) or 0.0,
                        new_equity_proceeds=getattr(e, "new_equity_proceeds", 0.0) or 0.0,
                        new_equity_shares=getattr(e, "new_equity_shares", 0.0) or 0.0,
                        new_debt=getattr(e, "new_debt", 0.0) or 0.0,
                        debt_repaid=getattr(e, "debt_repaid", 0.0) or 0.0,
                        distributions=getattr(e, "distributions", 0.0) or 0.0,
                        buyback_shares=getattr(e, "buyback_shares", 0.0) or 0.0,
                        dividends=getattr(e, "dividends", None),
                        dilucion_sbc=getattr(e, "dilucion_sbc", None),
                        senior_claims=getattr(e, "senior_claims", 0.0) or 0.0)
             for e in (getattr(dossier, "escenarios", None) or [])]
    # auditoría tanda 3 (IA2): escenarios que no dan número (incompletos / horizontes distintos / probs ≠ 1) → la
    # ficha NO sale limpia (antes el puente renormalizaba en silencio y daba otro número).
    _mot_esc = validar_escenarios(escen)
    if _mot_esc:
        datos_conflicted = True
        motivos.append(f"escenarios inválidos: {_mot_esc} → sin valuación; re-extraer del memo")
    # IA1 6.3 (re-audit doc 101): "desconocido" ≠ "cero". Si el Analista NO cuantificó la dilución esperada
    # (dilucion_esperada_pct=None) y el nombre TIENE dilución material (instrumentos/convertibles o emite equity en
    # algún escenario), usar 0 silenciosamente da una valuación por acción optimista (caso MKSI: +4,1M del convertible
    # que se perdió) → se marca conflicted (no comprable hasta cuantificarla). Si la cuantificó (incluso 0.0 = "no hay
    # dilución"), se respeta. Esto cierra el único problema de diseño de extracción que IA1 dejaba materialmente abierto.
    _dil_raw = getattr(dossier, "dilucion_esperada_pct", None)
    if _dil_raw is None:
        dil = 0.0
        # self-review: solo instrumentos DILUTIVOS cuentan (term_debt es deuda, no diluye equity → no debe gatillar
        # el flag por dilución desconocida).
        _dilucion_material = any(
            getattr(i, "tipo", "") in ("convertible", "convertible_preferred", "warrant")
            for i in (getattr(dossier, "instrumentos", None) or [])) or any(
            (getattr(e, "new_equity_shares", 0.0) or 0.0) > 0 for e in (getattr(dossier, "escenarios", None) or []))
        if _dilucion_material:
            datos_conflicted = True
            motivos.append("dilución esperada SIN cuantificar (hay convertibles/warrants o emisión en escenarios)")
    else:
        dil = (float(_dil_raw) / 100.0) if _dil_raw > 1.5 else float(_dil_raw)  # % → fracción si vino en %
    instrumentos = [Instrumento(
        id=getattr(i, "id", None) or f"inst_{n}", tipo=getattr(i, "tipo", "convertible"),
        principal=getattr(i, "principal", 0.0) or 0.0, conversion_price=getattr(i, "conversion_price", None),
        potential_shares=getattr(i, "potential_shares", 0.0) or 0.0, en_deuda_xbrl=bool(getattr(i, "en_deuda_xbrl", False)),
        liq_preference=getattr(i, "liq_preference", 0.0) or 0.0, strike=getattr(i, "strike", None),
        hedge_cap=getattr(i, "hedge_cap", None), mandatory=bool(getattr(i, "mandatory", False)),
        liquidacion_efectivo=bool(getattr(i, "liquidacion_efectivo", False)), cita=getattr(i, "cita", None))
        for n, i in enumerate(getattr(dossier, "instrumentos", None) or [])]
    # Reconciliación de deuda (doc 83): si el Analista inventarió term_debt materialmente MAYOR que la deuda del
    # pack (XBRL crudo, que pudo quedar viejo/mal — caso VST: motor $13,4B vs real $21B) → usar la verificada
    # (la mayor, conservadora) + marcar conflicted (no comprable hasta reconciliar). El pack no manda sobre el filing.
    if caja is not None:
        d_pack_gross = (deuda_neta or 0.0) + caja
        # TODOS los instrumentos contabilizados como deuda (term_debt + convertibles en_deuda_xbrl): el caso WOLF
        # mostró que sumar solo term_debt subcontaba (los converts también están en la deuda del balance).
        d_inv = sum(i.principal for i in instrumentos
                    if i.en_deuda_xbrl and i.tipo in ("term_debt", "convertible", "convertible_preferred"))
        if d_inv > 0 and d_inv > d_pack_gross * 1.20:
            deuda_neta = d_inv - caja
            # 2026-12-22 (caso S: convertible 2031 de $1.437M del 10-Q de oct-26; el pack decía deuda $0): si TODOS
            # los instrumentos de deuda del inventario citan un FILING (accession o sec.gov), el filing manda sobre el
            # pack → se usa la mayor (como antes, conservador) y queda como NOTA, no como bloqueo. Sin cita a filing
            # sigue siendo conflicted (no sabemos de dónde salió el número).
            _deuda_inv = [i for i in instrumentos
                          if i.en_deuda_xbrl and i.tipo in ("term_debt", "convertible", "convertible_preferred")]
            if all(_cita_es_filing(getattr(i, "cita", None)) for i in _deuda_inv):
                notas_backfill.append(
                    f"deuda del inventario del Analista (${d_inv/1e6:,.0f}M) >20% sobre la del pack "
                    f"(${d_pack_gross/1e6:,.0f}M): los instrumentos citan el filing → se usó la del filing (la mayor, "
                    f"conservadora); el pack estaba atrasado")
            else:
                datos_conflicted = True
                motivos.append(f"deuda del inventario del Analista (${d_inv/1e6:,.0f}M) >20% sobre la del pack "
                               f"(${d_pack_gross/1e6:,.0f}M) → se usó la mayor; reconciliar")
    # auditoría tanda 2 (punto 1): ajustes EXPLÍCITOS del balance inicial (fuera del FCF), aplicados una vez, después
    # de la reconciliación de deuda (que razona sobre la deuda del pack) y antes del puente.
    deuda_neta, acciones, caja, ajustes_reg, _mot_aj = aplicar_ajustes_balance(
        dossier, deuda_neta=deuda_neta, acciones=acciones, caja=caja, rechazados=ajustes_rechazados)
    if _mot_aj:
        datos_conflicted = True
        motivos.extend(_mot_aj)
    notas_backfill.extend(dict.fromkeys(r["nota"] for r in ajustes_reg if r.get("nota")))   # una sola vez
    # P0.3 (doc 101): si el memo del Turno 1 se truncó o no cerró COMPROMISOS, los campos estructurados pueden no
    # reflejar el análisis completo → la ficha NO debe figurar como valuación limpia/comprable. Cae en el carril
    # datos_conflicted (nace EN_REVISION, el packet la marca "NO entrada", el candado la excluye de comprable).
    extraccion_incompleta = bool(getattr(dossier, "memo_incompleto", False))
    if extraccion_incompleta:
        datos_conflicted = True
        motivos.append("memo del Turno 1 truncado/incompleto → los campos pueden no reflejar el análisis")
    # re-audit doc 101 (IA1): persistir TODOS los falsadores del memo (principal + secundarios), no solo uno. Cada
    # uno lleva `clase`: "mecanico" (DURO reducible a métrica+operador+umbral → puede disparar la regla de salida) o
    # "revision" (compuesto/cualitativo → DESPIERTA al PM, no auto-ejecuta). `principal` marca el falsador central.
    def _fals_dict(f, principal: bool) -> dict:
        tipo = getattr(f, "tipo", "BLANDO") or "BLANDO"
        metrica = getattr(f, "metrica", None) or (getattr(f, "afirmacion", "") or "")[:60]
        # re-audit IA2 §1: "mecánico" = la métrica EXISTE en el pack (la puede resolver `valor_fn`) + operador +
        # umbral. Antes bastaba "DURO + triple", así un falsador sobre una métrica que NO está en el pack (ej. margen
        # bruto no-GAAP) quedaba mecánico y despertaría al PM todos los días en SUSPECTED. `fuente` se PERSISTE (un
        # tag XBRL) para que `_es_numerico` corra y el umbral se MIRE (sin fuente, `_es_numerico` siempre daba False
        # y el falsador nunca disparaba por dato).
        # IA2 ronda 3: un falsador de FLUJO solo es mecánico si trae periodo_objetivo (si no, se compararía contra
        # el último FY reportado → falso CONFIRMED al nacer). Los saldos no lo necesitan.
        _po = getattr(f, "periodo_objetivo", None)
        mecanico = (tipo == "DURO" and metrica in _METRICAS_FALSADOR_PACK
                    and getattr(f, "operador", None) is not None and getattr(f, "umbral", None) is not None
                    and (metrica not in _METRICAS_FALSADOR_FLUJO or bool(_po)))
        return {"id": getattr(f, "id", None) or (getattr(f, "afirmacion", None) or "falsador")[:40],  # id ESTABLE (IA1 §6)
                "afirmacion": getattr(f, "afirmacion", None), "metrica": metrica,
                "fuente": f"xbrl:{metrica}" if mecanico else "evento",   # IA2 §1: sin esto _es_numerico=False siempre
                "operador": getattr(f, "operador", None), "umbral": getattr(f, "umbral", None),
                "periodo_objetivo": getattr(f, "periodo_objetivo", None),   # IA1 ronda 3: no confirmar antes del período
                "fecha_limite": getattr(f, "fecha_limite", None),
                # self-review + IA2 §1: el `tipo` persistido es DURO solo si es mecánico (métrica en el pack) → un
                # secundario compuesto/no-pack marcado DURO se degrada y NO entra a la regla de salida.
                "tipo": "DURO" if mecanico else "BLANDO",
                "consecuencia": getattr(f, "consecuencia", "REVISION") or "REVISION",
                "clase": "mecanico" if mecanico else "revision", "principal": principal, "estado": "OK"}
    fals = getattr(dossier, "falsador", None)
    falsadores = ([_fals_dict(fals, True)] if fals else []) + [
        _fals_dict(f, False) for f in (getattr(dossier, "falsadores_secundarios", None) or [])]
    fdeep = _fecha_investigacion(dossier, hoy)
    # doc 99: marcar si el dossier es anterior al marco sectorial (prompt_version fuera del set nuevo) → el PM lo
    # ve y trata su contexto de sector/competencia con cautela. Import local para evitar el ciclo ficha↔analista.
    from backend.agentes.analista import es_marco_sectorial
    _pv = getattr(getattr(dossier, "meta", None), "prompt_version", "") or ""
    legacy_sector = not es_marco_sectorial(_pv)
    ficha = Ficha(
        ticker=ticker.upper(), nivel=nivel, clase_d4=clase, cuello=cuello, cobertura_datos=cobertura,
        tesis_resumen=(getattr(dossier, "negocio_y_posicion_cuello", "") or "")[:600],
        # datos_conflicted ⇒ nace EN_REVISION (no VIGENTE): una ficha con acciones/deuda sin reconciliar NO debe
        # figurar "limpia", y así la toma la revalidación automática (revalidaciones_a_encolar mira EN_REVISION) →
        # re-deep que reconcilia, sin depender de que el PM lo pida. (operador 2026-12-02: "debería ser automático")
        dossier_id=dossier_id, visto_hasta=visto_hasta,
        estado=("EN_REVISION" if datos_conflicted else "VIGENTE"), tope_duro=_tope_duro(ticker, fdeep),
        escenarios=escen, dilucion_total=dil, deuda_neta=deuda_neta, acciones=acciones, caja=caja,
        instrumentos=instrumentos,
        falsadores=falsadores, conocido_hasta=conocido_hasta, fecha_deep=fdeep,
        datos_conflicted=datos_conflicted, extraccion_incompleta=extraccion_incompleta,
        contexto_sectorial_legacy=legacy_sector, motivos_revision=list(dict.fromkeys(motivos)),
        ajustes_balance=ajustes_reg,
        factores_carga={c.factor: c.intensidad for c in (getattr(dossier, "factores_carga", None) or [])},
        variant=(_variant_a_dict(getattr(dossier, "variant", None))),
        historial=[{"fecha": hoy.isoformat(), "evento": "backfill", "motivo_codigo": "DESDE_DOSSIER"}])
    if clase_ausente:
        ficha.notas_verificador = list(getattr(ficha, "notas_verificador", None) or []) + [
            "clasificación de invertibilidad AUSENTE: el Analista no fundamentó core/satélite/especulativa/watchlist "
            "→ ficha NO VIGENTE hasta clasificar (no se asume la más restrictiva en silencio); el gatillo de compra "
            "no es confiable mientras falte la clase (C1, auditoría IA1+IA2)"]
    if notas_backfill:
        ficha.notas_verificador = list(getattr(ficha, "notas_verificador", None) or []) + notas_backfill
    if precio is not None:
        recalcular(ficha, precio=precio, deuda_neta=deuda_neta, acciones=acciones, **pol)
        _reconciliar_puente_memo(ficha, dossier, precio=precio, **pol)
    return ficha


def balance_cubierto_por_deep(dossier, eventos: list[dict], *, hoy: date | None = None) -> tuple[bool, str | None]:
    """¿El deep ya leyó y reconcilió los 8-K duros (2.01/2.03/3.02) posteriores al último XBRL? (2026-12-22, caso MTZ)

    El flag `balance_desactualizado` del pack avisa que la deuda/acciones de companyfacts pueden estar vencidas. Pero
    si el deep es POSTERIOR a esos 8-K y los cita (accession en cualquier fuente/cita/memo, o la fecha del 8-K junto
    a "8-K" en el memo — el barrido de eventos materiales se los da al Analista con "citar o descartar"), el balance
    YA lo reconcilió el Analista (p.ej. con un `ajuste_balance` por la deuda nueva) → el pack atrasado no bloquea.
    Pura. Devuelve (cubierto, detalle para el PM)."""
    eventos = [e for e in (eventos or []) if e.get("fecha")]
    if not eventos:
        return False, None
    fdeep = _fecha_investigacion(dossier, hoy or date.today())
    memo = getattr(dossier, "memo", None) or ""
    fuentes = [getattr(c, "source_url", None) for c in (getattr(dossier, "claims", None) or [])]
    fuentes += [getattr(a, "source_url", None) for a in (getattr(dossier, "ajustes_balance", None) or [])]
    fuentes += [getattr(i, "cita", None) for i in (getattr(dossier, "instrumentos", None) or [])]
    corpus = " ".join(str(x) for x in fuentes if x) + " " + memo

    def _cubierto(ev: dict) -> bool:
        if str(ev["fecha"])[:10] > str(fdeep)[:10]:
            return False                                 # el deep es ANTERIOR al 8-K: no pudo verlo
        accn = (ev.get("accn") or "").strip()
        if accn and (accn in corpus or accn.replace("-", "") in corpus):
            return True
        f = str(ev["fecha"])[:10]
        for m in re.finditer(re.escape(f), memo):
            if "8-K" in memo[max(0, m.start() - 60):m.end() + 20]:
                return True
        return False

    faltan = [e for e in eventos if not _cubierto(e)]
    if faltan:
        return False, None
    fechas = ", ".join(sorted({str(e["fecha"])[:10] for e in eventos}))
    return True, (f"balance: el pack tiene 8-K posteriores a su último XBRL ({fechas}), pero el deep del {fdeep} los "
                  f"leyó y los reconcilió (citados en el memo/fuentes; ver ajustes de balance) → no bloquea")


# --------------------------------------------------------------------------- puente ↔ memo (2026-12-22)

_TOL_PUENTE_MEMO = 0.05          # diferencia que se considera material (igual que el chequeo IA2 §2 original)
_RATIO_NO_COMPARABLE = 3.0       # puente vs memo más de 3× aparte en un escenario → otra escala/moneda, no comparables
_PISO_RATIO = 0.05               # el ratio solo se mira si ambos valen ≥5% del precio (cerca de 0 el ratio es ruido)
_CERO, _MATERIAL = 0.01, 0.25    # base/bull: uno ≈0 (≤1% del precio) y el otro material (≥25%) → no comparables


def _no_comparables(puente: dict[str, float], memo: dict[str, float], precio: float) -> tuple[str, float, float] | None:
    """¿Puente y memo están en escalas distintas? (auditoría tanda 3, IA2: el chequeo miraba SOLO el base y exigía ambos
    >0 → pasaban base 0 vs 100 y un error de unidad solo en el bull). Mira TODOS los escenarios. En el bear un 0 contra
    un valor chico es legítimo (el puente pisa en 0 por responsabilidad limitada), así que ahí solo cuenta el ratio.
    Devuelve (escenario, puente, memo) del primero que no es comparable, o None."""
    orden = ("base", "bull", "bear")
    for n in sorted(memo, key=lambda x: orden.index(x) if x in orden else 9):
        a, b = puente.get(n), memo[n]
        if a is None:
            continue
        lo, hi = sorted((a, b))
        if lo >= _PISO_RATIO * precio and hi / lo > _RATIO_NO_COMPARABLE:
            return n, a, b
        if n != "bear" and lo <= _CERO * precio and hi >= _MATERIAL * precio:
            return n, a, b
    return None


def _reconciliar_puente_memo(ficha: Ficha, dossier, *, precio: float, **pol) -> None:
    """¿El puente determinista reproduce el valor por acción que el Analista calculó en el memo (COMPROMISOS)?

    Historia: IA2 §2 marcaba conflicted (EN_REVISION) si difería >5% en algún escenario; C3 (IA1+IA2 2026-12-17) lo
    hizo simétrico. Resultado: 6 de 10 fichas EN_REVISION el 2026-12-22 por diferencias que NO cambiaban ninguna
    decisión, y la única salida era un deep nuevo. Directiva del operador (2026-12-22): lo concreto se arregla sin deep.

    Ahora (R4, operador 23-12): en cada escenario que difiere >5%, el valor del memo queda como CONTRASTE
    y la ficha valúa con el PUENTE; el PM ve las dos cifras, la zona según cada una y la nota "no conciliado" hasta que
    se arregle el dato que falta (APLD: el socio de TopCo 2). Bloquea (EN_REVISION) solo si NO son comparables (algún
    escenario difiere >3× o uno ≈0: escala, moneda o unidad del memo). Si la ZONA cambia según la lectura, AVISA sin
    bloquear (revisión de código 2026-12-22). Muta `ficha` (notas). Opt-in: solo si el Analista emitió valor_accion_memo."""
    _p = getattr(ficha, "puente", None)
    _divs = dict(getattr(_p, "dividendos_accion", None) or {})
    # el memo da el valor de la acción SIN dividendos cobrados → se compara contra el puente sin dividendos (P0.2)
    va = {n: round(v - _divs.get(n, 0.0), 4) for n, v in (getattr(_p, "valor_accion", None) or {}).items()}
    memo = {getattr(e, "nombre", None): getattr(e, "valor_accion_memo", None)
            for e in (getattr(dossier, "escenarios", None) or [])}
    memo = {k: float(v) for k, v in memo.items() if k in va and v is not None}
    if not memo:
        return
    nc = _no_comparables(va, memo, precio)
    if nc is not None:
        ref, vb, vm = nc
        x = (max(vb, vm) / min(vb, vm)) if min(vb, vm) > 0 else _INF
        ficha.datos_conflicted = True
        ficha.estado = "EN_REVISION"
        ficha.motivos_revision = list(ficha.motivos_revision) + [
            f"puente y memo NO comparables (escenario {ref}: puente ${vb:,.2f} vs memo ${vm:,.2f}"
            + (f", ×{x:.1f}" if x != _INF else ", uno ≈0") + ") → ¿escala, moneda o unidad del valor del memo? "
            "reconciliar re-extrayendo del memo"]
        return
    difieren: dict[str, tuple[float, float, float]] = {}
    for e in ficha.escenarios:
        if e.nombre not in memo:
            continue
        gap = (va[e.nombre] - memo[e.nombre]) / max(abs(memo[e.nombre]), precio * 0.01)
        if abs(gap) > _TOL_PUENTE_MEMO:
            difieren[e.nombre] = (gap, va[e.nombre], memo[e.nombre])
            # R4 sale (23-12): el valor del memo NO se persiste en el escenario — el código nuevo no lo lee y un
            # proceso con el código anterior (host sin reiniciar) lo usaría como TOPE. Las dos cifras van en la nota.
    if not difieren:
        return
    p_solo, z_solo = ficha.puente, (ficha.latido.zona if ficha.latido else None)   # el puente: lo que queda
    r_memo = calcular_puente([replace(e, valor_memo=None) for e in ficha.escenarios], precio=precio,
                             deuda_neta=ficha.deuda_neta, acciones=ficha.acciones, dilucion_total=ficha.dilucion_total,
                             clase=ficha.clase_d4, instrumentos=ficha.instrumentos, valores_override=memo, **pol)
    z_memo = r_memo[2].zona if r_memo else None

    def _ret(p) -> str:
        return f"{p.retorno_esperado:.1%}" if p is not None and p.retorno_esperado is not None else "—"

    orden = ("bull", "base", "bear")
    det = ", ".join(f"{n} {difieren[n][0]:+.0%} (puente ${difieren[n][1]:,.2f} vs memo ${difieren[n][2]:,.2f})"
                    for n in sorted(difieren, key=lambda x: orden.index(x) if x in orden else 9))
    zonas = (f"zona {z_solo} (retorno esperado {_ret(p_solo)}) con el puente · con los valores del memo: {z_memo} "
             f"({_ret(r_memo[0] if r_memo else None)})")
    # ACUERDO DE ZONA (auditoría tanda 3, IA1+IA2; caso NRG) → INFORMACIÓN, no bloqueo. La lectura conservadora toma
    # el MENOR valor por escenario: nunca es más optimista que el puente ni que el memo, así que no puede empujar una
    # compra equivocada. Bloquear (EN_REVISION) solo frenaba fichas en el borde según el precio del día (CENX entraba y
    # salía entre dos mediciones; IREN a 0,1pp de COMPRA) y el poller las mandaba a re-deep — contra la directiva del
    # operador del 22-12 (lo concreto se arregla sin deep). Revisión de código 2026-12-22. El PM ve las tres lecturas
    # y juzga; si la diferencia decide una venta de una tenencia, la nota se lo dice.
    cambia = len({z for z in (z_solo, z_memo) if z}) > 1
    if cambia:
        zonas += (" — ⚠ la zona CAMBIA según la lectura: juzgá cuál está bien; una acción que dependa de esa "
                  "diferencia merece conciliar el dato primero (mantenimiento de fichas)")
    else:
        zonas += " — la diferencia no cambia la zona"
    ficha.notas_verificador = list(getattr(ficha, "notas_verificador", None) or []) + [
        f"puente↔memo NO CONCILIADO: el puente difiere >5% del valor del memo en {det} → la ficha valúa con el "
        f"PUENTE; el memo es el contraste. Posible insumo perdido o duplicado en la extracción (o un derecho de un "
        f"tercero que el puente no representa): juzgá cuál está bien", zonas]


def _es_nota_reconciliacion(n: str) -> bool:
    return n.startswith("puente↔memo NO CONCILIADO") or (n.startswith("zona ") and "con los valores del memo" in n)


def refrescar_reconciliacion(ficha: Ficha, dossier, **pol) -> None:
    """Rehace la nota puente↔memo con los datos ACTUALES de la ficha (bug 23-12, SHMD/EXE): el backfill la calcula
    con la deuda/acciones del PACK y el override de datos se aplica después → la nota quedaba con los números viejos
    ("puente $4,82 vs memo $6,01" cuando el puente ya daba $5,73). Si la ficha está bloqueada por NO comparables se deja
    como está (conservador: lo libera el mantenimiento con el motivo resuelto)."""
    if ficha.puente is None or not ficha.puente.precio:
        return
    if any(str(m).startswith("puente y memo NO comparables") for m in (ficha.motivos_revision or [])):
        return
    ficha.notas_verificador = [n for n in (ficha.notas_verificador or []) if not _es_nota_reconciliacion(str(n))]
    _reconciliar_puente_memo(ficha, dossier, precio=ficha.puente.precio, **pol)


def recalcular(ficha: Ficha, *, precio: float, deuda_neta: float | None = None, acciones: float | None = None,
               **pol) -> Ficha:
    """Recalcula SOLO el reloj rápido (puente/gatillos/latido) sin tocar la tesis. Es el trabajo diario por nombre
    y lo que hace que una caída de precio actualice la zona SIN re-correr el comité (doc 80 §F, caso del operador)."""
    # auditoría tanda 4 (IA1 §7.2): con precio y acciones en 0 la ficha quedaba VIGENTE con el precio viejo y, peor,
    # guardaba acciones=0 (ningún recálculo posterior volvía a dar número). Un precio inválido es un fallo transitorio
    # del feed → no se toca nada; un conteo inválido NO se guarda.
    if precio is None or not precio > 0:
        return ficha
    if deuda_neta is not None:
        ficha.deuda_neta = deuda_neta
    if acciones is not None and acciones > 0:
        ficha.acciones = acciones
    res = calcular_puente(ficha.escenarios, precio=precio, deuda_neta=ficha.deuda_neta, acciones=ficha.acciones,
                          dilucion_total=ficha.dilucion_total, clase=ficha.clase_d4,
                          instrumentos=ficha.instrumentos, **pol)
    if res is not None:
        ficha.puente, ficha.gatillos, ficha.latido = res
        ficha.bajo_caja = bajo_caja_neta(ficha.puente.e_v, ficha.deuda_neta, ficha.acciones)
        return ficha
    # revisión de código 2026-12-22: escenarios inválidos (incompletos, horizontes distintos, probs que no suman 1) ya
    # no se renormalizan en silencio → calcular_puente da None. Sin esto, una ficha VIGENTE del store quedaba con la
    # zona CONGELADA al precio viejo (p.ej. COMPRA) y el packet la seguía ofreciendo. Se marca para revisión.
    motivo = validar_escenarios(ficha.escenarios)
    if not motivo and not (ficha.acciones and ficha.acciones >= ACCIONES_MIN):
        motivo = "sin conteo de acciones válido"
    if motivo:
        m = f"escenarios inválidos: {motivo} → sin valuación; re-extraer del memo"
        ficha.datos_conflicted = True
        ficha.estado = "EN_REVISION"
        if m not in (ficha.motivos_revision or []):
            ficha.motivos_revision = list(ficha.motivos_revision or []) + [m]
    return ficha


_TIPO_INSTR = {"convertible_preferred": "preferida conv.", "convertible": "convertible", "warrant": "warrants"}


def texto_instrumentos(ficha: Ficha) -> str | None:
    """Qué hace el puente con los instrumentos en cada escenario: cuáles convierte (y cuántas acciones netas suma) y
    cuánto queda como claim senior al común. Lo calcula el MISMO resolver que da el valor. 28-12 (SMCI): el input no lo
    decía → el PM sumó la caja de la preferida dos veces y el Auditor creyó que la ficha no la convertía."""
    inst = [j for j in (getattr(ficha, "instrumentos", None) or []) if j.tipo != "term_debt"]
    p = getattr(ficha, "puente", None)
    if not inst or p is None or not p.valor_accion or not ficha.acciones or ficha.acciones < ACCIONES_MIN:
        return None
    partes = []
    for nombre in ("bull", "base", "bear"):
        e = next((x for x in (ficha.escenarios or []) if x is not None and x.nombre == nombre), None)
        if e is None or nombre not in p.valor_accion:
            continue
        v, det = resolver_instrumentos(e, deuda_neta=ficha.deuda_neta, acciones=ficha.acciones,
                                       dilucion_total=ficha.dilucion_total, instrumentos=ficha.instrumentos)
        if v is None:
            continue
        conv = set(det.get("convertidos") or [])
        txt = ", ".join(f"{_TIPO_INSTR.get(j.tipo, j.tipo)} {j.id} +{_shares_efectivas(j, v) / 1e6:,.1f}M"
                        for j in inst if j.id in conv) or "no convierte ninguno"
        senior = det.get("claims_senior") or 0.0
        partes.append(f"{nombre}: {txt}" + (f"; ${senior / 1e6:,.0f}M senior al común" if senior else ""))
    if not partes:
        return None
    return (f"acciones e instrumentos YA incluidos en el valor por escenario: {ficha.acciones / 1e6:,.1f}M en circulación"
            + (f" + dilución {ficha.dilucion_total:.0%}" if ficha.dilucion_total else "") + " · " + " · ".join(partes))


def texto_ajustes_balance(ficha: Ficha) -> str | None:
    """Línea para el PM con los ajustes del balance inicial que declaró el Analista (auditoría tanda 2, punto 1)."""
    aj = list(getattr(ficha, "ajustes_balance", None) or [])
    if not aj:
        return None
    signo = {"caja_no_disponible": "−", "caja_adicional": "+", "activo_no_operativo": "+", "pasivo_tipo_deuda": "−"}
    partes = []
    for a in aj:
        t = f"{signo.get(a.get('tipo'), '?')}${(a.get('monto_usd') or 0.0) / 1e6:,.0f}M {a.get('concepto', '')[:70]}"
        if not a.get("aplicado", True):
            t += f" [NO aplicado: {a.get('motivo')}]"
        partes.append(t)
    return "ajustes del balance inicial (fuera del FCF, sobre la deuda neta de hoy): " + " · ".join(partes)


def bajo_caja_neta(e_v: float, deuda_neta: float, acciones: float) -> bool:
    """¿El valor esperado por acción quedó por DEBAJO de la caja neta por acción? (doc 83, hallazgo NNDM). Un
    negocio no vale menos que su efectivo de liquidación salvo que lo esté destruyendo — o que los escenarios
    estén mal (múltiplos bajos, recompras no modeladas). Advisory: marca para revisión, NO bloquea (un cash-box
    barato puede ser una oportunidad). net_cash_ps = −deuda_neta/acciones (deuda_neta<0 = caja neta)."""
    if not acciones or acciones <= 0:
        return False
    net_cash_ps = -(deuda_neta or 0.0) / acciones
    return net_cash_ps > 0 and e_v is not None and e_v < net_cash_ps
