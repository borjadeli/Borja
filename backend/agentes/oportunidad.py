"""Motor de oportunidad (r9, doc 80 §D · P1) — qué merece el deep caro.

Dos poblaciones, dos lógicas (doc 80 §D):
- **Con ficha vigente:** NO necesita score — tiene la DISTANCIA EXACTA a su zona de compra (del reloj rápido).
- **Sin ficha vigente (ficha-less):** se rankea con un SCORE determinista:

    score = (V · M · C)^(1/3) × A + bonus
    V = pctl(g_entregado − g_exigido)   # BRECHA DE EXPECTATIVAS dentro del cluster (no baratura)
    M = pctl(momentum de fundamentales)  # aceleración de ventas, RPO/ventas, Δ margen
    C = estado_cuello × prioridad_macro × rol_en_cuello
    A = compuerta de supervivencia ∈ {0, 0.5, 0.7, 1}

Media geométrica: un CERO en cualquier pata mata el candidato (no se compra barato-que-muere). Percentiles
DENTRO del cluster (un cuello tiene pocos nombres). 100% determinista — el ranking NO usa ningún insumo escrito
por el Analista. El LLM (Triage) solo elige dentro del top-K; no produce el ranking.
"""
from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass, field

# --------------------------------------------------------------------------- patas del score (puras)

_ESTADO_CUELLO = {"confirmado": 1.0, "vigilancia": 0.6, "promesa": 0.3, "resolviendose": 0.15, "resuelto": 0.0}
_ROL = {"lider": 1.0, "retador": 0.8, "periferico": 0.5, "periférico": 0.5}


def cuello_score(estado: str | None, *, prioridad_macro: float = 0.75, rol: str | None = None) -> float:
    """C ∈ [0,1]: calidad del cuello × prioridad macro del ciclo × rol de la empresa en el cuello."""
    e = _ESTADO_CUELLO.get((estado or "").lower(), 0.3)
    r = _ROL.get((rol or "").lower(), 0.6)
    return round(e * max(0.0, min(1.0, prioridad_macro)) * r, 4)


def compuerta_supervivencia(*, runway_meses: float | None = None, going_concern: bool = False,
                            dilucion_overhang: bool = False, deuda_neta_sobre_equity: float | None = None) -> float:
    """A ∈ {0, 0.5, 0.7, 1}: gate duro de supervivencia (doc 80 §D, anti value-trap). going_concern o runway muy
    corto → 0 (no es oportunidad, es riesgo). Para la filosofía power-law: una empresa puede 5× sus ventas y
    destruir valor por acción emitiendo — la supervivencia manda."""
    if going_concern:
        return 0.0
    if runway_meses is not None and runway_meses < 6:
        return 0.0
    penal = dilucion_overhang or (deuda_neta_sobre_equity is not None and deuda_neta_sobre_equity > 2.0)
    if runway_meses is not None and runway_meses < 12:
        return 0.5 if penal else 0.7
    return 0.7 if penal else 1.0


def percentiles_cluster(valores: dict[str, float | None]) -> dict[str, float | None]:
    """Percentil [0,1] de cada valor DENTRO del dict (el cluster): 1.0 = el mejor (mayor), 0.0 = el peor. None
    queda None (sin dato). Un cluster de 1 → 0.5 (neutral, no se puede rankear)."""
    vivos = [(tk, v) for tk, v in valores.items() if v is not None]
    out: dict[str, float | None] = {tk: None for tk in valores}
    if not vivos:
        return out
    if len(vivos) == 1:
        out[vivos[0][0]] = 0.5
        return out
    ordenado = sorted(vivos, key=lambda x: x[1])      # ascendente: menor = peor
    n = len(ordenado)
    for i, (tk, _v) in enumerate(ordenado):
        out[tk] = round(i / (n - 1), 4)               # i=0 (peor) → 0.0, i=n-1 (mejor) → 1.0
    return out


def score_ficha_less(*, v: float | None, m: float | None, c: float, a: float, bonus: float = 0.0) -> float | None:
    """(V·M·C)^(1/3) × A + bonus. V None (sin ventas → sin brecha) → score None (compite solo por exploración)."""
    if v is None:
        return None
    m = 0.5 if m is None else m                       # sin momentum medible → neutral
    prod = max(0.0, v) * max(0.0, m) * max(0.0, c)
    base = prod ** (1.0 / 3.0)
    return round(base * a + bonus, 4)


# --------------------------------------------------------------------------- brecha de expectativas (v1)

def g_exigido(*, ev: float | None, revenue: float | None, mult_ref: float = 4.0, anios: int = 4,
              hurdle: float = 0.20) -> float | None:
    """CAGR de ventas que el EV de HOY descuenta: para rendir `hurdle` saliendo a `mult_ref` (EV/ventas) en
    `anios`, las ventas tienen que crecer a esta tasa. g = (EV·(1+hurdle)^anios / (mult_ref·ventas))^(1/anios) − 1.
    v1 con `mult_ref` de referencia (a afinar con la mediana del cuello). None si faltan insumos o ventas ≤ 0."""
    if not ev or ev <= 0 or not revenue or revenue <= 0 or mult_ref <= 0:
        return None
    rev_terminal_req = ev * ((1.0 + hurdle) ** anios) / mult_ref
    ratio = rev_terminal_req / revenue
    return round(ratio ** (1.0 / anios) - 1.0, 4) if ratio > 0 else None


def medianas_mult_ref(metricas_por_tk: dict, cuellos: dict, *, fallback: float = 4.0, min_peers: int = 3) -> dict:
    """mult_ref (múltiplo de salida EV/ventas) por CUELLO = mediana del EV/ventas de sus pares con ventas. Auditoría
    2026-11-27: hardcodear 4x para TODOS los sectores exige CAGR absurdos a los cíclicos (EV/ventas bajo) y regala a
    los de múltiplo alto → empuja el ranking a value cíclico. Un cuello con <`min_peers` nombres con dato → `fallback`
    (lo decide el caller al leer el dict). Puro, $0."""
    from collections import defaultdict
    from statistics import median
    grupos: dict[str, list[float]] = defaultdict(list)
    for tk, m in (metricas_por_tk or {}).items():
        ev, rev = m.get("enterprise_value"), m.get("revenue")
        c = cuellos.get(tk) or cuellos.get(tk.upper())
        if c and ev and rev and rev > 0:
            grupos[c].append(ev / rev)
    return {c: round(median(v), 2) for c, v in grupos.items() if len(v) >= min_peers}


def candidato_desde_metricas(ticker: str, *, cluster: str | None, metricas: dict,
                             cuello_estado: str | None = None, cuello_rol: str | None = None,
                             prioridad_macro: float = 0.75, runway_meses: float | None = None,
                             dilucion_overhang: bool = False, mult_ref: float = 4.0,
                             anios: int = 4, hurdle: float = 0.20) -> CandidatoOportunidad:
    """Arma un CandidatoOportunidad desde la lente de valuación (fuente_valuacion). brecha = g_entregado −
    g_exigido; momentum v1 = crecimiento YoY + señal de backlog (proxy; la aceleración real necesita 2 YoY)."""
    ev = metricas.get("enterprise_value")
    rev = metricas.get("revenue")
    g_ent = metricas.get("revenue_growth_yoy")
    g_ent = (g_ent / 100.0) if g_ent is not None else None                  # viene en % → fracción
    g_exig = g_exigido(ev=ev, revenue=rev, mult_ref=mult_ref, anios=anios, hurdle=hurdle)
    vc = metricas.get("valor_contratado_ajustado")                          # RPO × margen bruto
    if g_ent is not None and g_exig is not None:
        brecha = g_ent - g_exig
    elif (not rev or rev <= 0) and vc and ev and ev > 0:
        # r9a #3b: SIN ventas pero CON contrato firme (RPO ajustado por margen) → "un contrato firme cuenta
        # aunque no genere caja". brecha = cobertura del EV por el valor contratado − 1 (>0 = el contrato ya
        # cubre el EV → barato). Así una pre-revenue con backlog compite por OPORTUNIDAD, no solo exploración.
        brecha = round(vc / ev - 1.0, 4)
    else:
        brecha = None
    cov = metricas.get("backlog_coverage")
    momentum = None if g_ent is None else round(g_ent + (0.1 if (cov and cov >= 1.0) else 0.0), 4)
    if momentum is None and brecha is not None:     # pre-revenue con contrato: momentum = la cobertura de backlog
        momentum = round(min(1.0, (cov or 0.0) / 3.0), 4) if cov else 0.3
    ev_ventas = (ev / rev) if (ev and rev and rev > 0) else None
    return CandidatoOportunidad(
        ticker=ticker.upper(), cluster=cluster, brecha_raw=brecha, momentum_raw=momentum,
        cuello_estado=cuello_estado, cuello_rol=cuello_rol, prioridad_macro=prioridad_macro,
        runway_meses=runway_meses, dilucion_overhang=dilucion_overhang,
        market_cap=metricas.get("market_cap"), ev_ventas=(round(ev_ventas, 2) if ev_ventas else None),
        crecimiento_yoy=g_ent)


# --------------------------------------------------------------------------- ranking de ficha-less

@dataclass
class CandidatoOportunidad:
    ticker: str
    cluster: str | None
    brecha_raw: float | None                          # g_entregado − g_exigido (None = sin ventas)
    momentum_raw: float | None
    cuello_estado: str | None = None
    cuello_rol: str | None = None
    prioridad_macro: float = 0.75
    runway_meses: float | None = None
    going_concern: bool = False
    dilucion_overhang: bool = False
    deuda_neta_sobre_equity: float | None = None
    bonus: float = 0.0
    # datos crudos para mostrarle al PM (no entran al score; solo informan)
    market_cap: float | None = None
    ev_ventas: float | None = None
    crecimiento_yoy: float | None = None


@dataclass
class FilaScore:
    ticker: str
    cluster: str | None
    score: float | None
    v: float | None
    m: float | None
    c: float
    a: float
    # datos económicos CRUDOS (triangulación: el PM debe poder JUZGAR el score, no solo ver su resultado).
    brecha_raw: float | None = None     # g_entregado − g_exigido (la brecha real, no el percentil)
    runway_meses: float | None = None
    market_cap: float | None = None
    ev_ventas: float | None = None      # EV / ventas (múltiplo crudo)
    crecimiento_yoy: float | None = None


def rankear_oportunidades(candidatos: list[CandidatoOportunidad], *, min_peers: int = 4) -> list[FilaScore]:
    """Computa V (brecha) y M (momentum) como PERCENTILES, luego el score. Ordena desc (mejor primero; None al
    final). FIX de calibración (r9 P1): el percentil es DENTRO del cluster solo si tiene ≥`min_peers` nombres con
    dato; si no (cuellos de 1-2 nombres, donde saturaba en 0/1), cae al percentil GLOBAL del universo — así el
    score diferencia en vez de empatar a todos los 'mejores de su cuello'."""
    v_global = percentiles_cluster({c.ticker: c.brecha_raw for c in candidatos})
    m_global = percentiles_cluster({c.ticker: c.momentum_raw for c in candidatos})
    por_cluster: dict[str | None, list[CandidatoOportunidad]] = defaultdict(list)
    for c in candidatos:
        por_cluster[c.cluster].append(c)
    v_pct: dict[str, float | None] = {}
    m_pct: dict[str, float | None] = {}
    for grupo in por_cluster.values():
        n_valid = sum(1 for c in grupo if c.brecha_raw is not None)
        if n_valid >= min_peers:
            vb = percentiles_cluster({c.ticker: c.brecha_raw for c in grupo})
            vm = percentiles_cluster({c.ticker: c.momentum_raw for c in grupo})
        else:                                             # cuello fino → percentil global (no satura)
            vb = {c.ticker: v_global[c.ticker] for c in grupo}
            vm = {c.ticker: m_global[c.ticker] for c in grupo}
        v_pct.update(vb)
        m_pct.update(vm)
    filas: list[FilaScore] = []
    for c in candidatos:
        cs = cuello_score(c.cuello_estado, prioridad_macro=c.prioridad_macro, rol=c.cuello_rol)
        a = compuerta_supervivencia(runway_meses=c.runway_meses, going_concern=c.going_concern,
                                    dilucion_overhang=c.dilucion_overhang,
                                    deuda_neta_sobre_equity=c.deuda_neta_sobre_equity)
        s = score_ficha_less(v=v_pct.get(c.ticker), m=m_pct.get(c.ticker), c=cs, a=a, bonus=c.bonus)
        filas.append(FilaScore(ticker=c.ticker, cluster=c.cluster, score=s,
                               v=v_pct.get(c.ticker), m=m_pct.get(c.ticker), c=cs, a=a,
                               brecha_raw=c.brecha_raw, runway_meses=c.runway_meses,
                               market_cap=c.market_cap, ev_ventas=c.ev_ventas, crecimiento_yoy=c.crecimiento_yoy))
    filas.sort(key=lambda f: (f.score is None, -(f.score or 0.0)))
    return filas


# ------------------------------------------- medición incremental del smart money (control vs tratamiento, doc 90 §7)

@dataclass
class IncrementalSmartMoney:
    """Qué cambió el bonus de smart money (insiders/activismo/contratos) en el CUPO de deep research.
    Control = ranking SIN bonus; Tratamiento = ranking CON bonus. `entraron` = nombres que el bonus METIÓ al cupo;
    `desplazados` = nombres que el bonus SACÓ. Es el contrafáctico de rotación (doc 90 §7): mide el efecto incremental
    de la señal, NO 'cuánto rindió el que compraron los insiders' (métrica circular)."""
    cupo: int
    tratamiento: list[str]              # top-cupo CON bonus
    control: list[str]                  # top-cupo SIN bonus
    entraron: list[str]                 # en tratamiento y NO en control → el bonus los priorizó a deep
    desplazados: list[str]              # en control y NO en tratamiento → el bonus los desplazó
    bonos: dict[str, float]             # ticker → bonus aplicado (solo los que tenían señal)


def medir_incremental_smart_money(candidatos: list[CandidatoOportunidad], *, cupo: int) -> IncrementalSmartMoney:
    """Rankea DOS veces —con el bonus de smart money y sin él— y reporta qué nombres entran/salen del cupo de deep
    por efecto de la señal. Puro, $0. Es la instrumentación de doc 90 §7 para medir alpha incremental (no circular)."""
    from dataclasses import replace
    tratamiento = rankear_oportunidades(candidatos)
    control = rankear_oportunidades([replace(c, bonus=0.0) for c in candidatos])
    top_t = [f.ticker for f in tratamiento[:max(0, cupo)]]
    top_c = [f.ticker for f in control[:max(0, cupo)]]
    set_t, set_c = set(top_t), set(top_c)
    return IncrementalSmartMoney(
        cupo=cupo, tratamiento=top_t, control=top_c,
        entraron=[t for t in top_t if t not in set_c],
        desplazados=[t for t in top_c if t not in set_t],
        bonos={c.ticker: round(c.bonus, 4) for c in candidatos if c.bonus},
    )


# --------------------------------------------------------------------------- carriles (doc 80 §D)

@dataclass
class Seleccion:
    tenencias: list[str] = field(default_factory=list)      # obligatorio (post-earnings / ruptura)
    banca: list[str] = field(default_factory=list)          # fichas vigentes en/cerca de zona de compra
    contrato_nuevo: list[str] = field(default_factory=list)  # #3c: contrato firme/condicional FRESCO → deep garantizado
    oportunidad: list[str] = field(default_factory=list)    # top score ficha-less + fichas vencidas con gatillo
    exploracion: list[str] = field(default_factory=list)
    espera: list[tuple[str, str]] = field(default_factory=list)


def _rotar_exploracion(candidatos: list[str], cupo: int, *, cursor_path=None, persistir: bool = True) -> list[str]:
    """Elige `cupo` nombres de `candidatos` ROTANDO por un cursor persistido → cada corrida toca nombres distintos
    (así la cola power-law sin score no queda siempre afuera). `persistir=False` (dry-run) NO muta el cursor (review
    IA1 #15). Sin cursor (tests sin path) → los primeros `cupo`."""
    if cupo <= 0 or not candidatos:
        return []
    import json
    from pathlib import Path
    p = Path(cursor_path) if cursor_path else (Path(__file__).resolve().parent.parent.parent / "data" / "exploracion_cursor.json")
    try:
        ult = set(json.loads(p.read_text()).get("ultimos", []))
    except Exception:  # noqa: BLE001
        ult = set()
    frescos = [t for t in candidatos if t not in ult]
    if frescos:
        elegidos = frescos[:cupo]
        nuevos_ult = ult | set(elegidos)                 # vuelta en curso: acumula los vistos
    else:
        elegidos = candidatos[:cupo]                     # review IA1 #15: ya se vieron todos → REINICIA la vuelta
        nuevos_ult = set(elegidos)                       #   (ult se resetea, si no el cursor quedaba pegado)
    if persistir:
        try:
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(json.dumps({"ultimos": sorted(nuevos_ult)[-200:]}, ensure_ascii=False), encoding="utf-8")
        except Exception:  # noqa: BLE001 — el cursor no es crítico
            pass
    return elegidos


def asignar_carriles(*, posiciones: set[str], fichas_zona: dict[str, str], fichas_estado: dict[str, str],
                     scores: list[FilaScore], cupo_oportunidad: int = 4, cupo_exploracion: int = 1,
                     blackout: set[str] | None = None, contratos_nuevos: set[str] | None = None,
                     cursor_exploracion=None, persistir_cursor: bool = True) -> Seleccion:
    """Reparte el deep en carriles (doc 80 §D). `fichas_zona`: ticker→zona (COMPRA/MANTENER/RECORTE/SALIDA) de las
    fichas vigentes. `blackout`: nombres YA analizados a ≤14d de earnings (no se re-analizan). `contratos_nuevos`:
    nombres con un contrato de ingresos firme/condicional FRESCO (#3c) → deep GARANTIZADO (un contrato firme es un
    hecho duro que merece mirada, no espera cupo). Las posiciones van siempre (reserva, fuera del cupo). Banca =
    ficha vigente en zona COMPRA. Oportunidad = top score ficha-less + fichas VENCIDAS con gatillo, capeado."""
    posiciones = {t.upper() for t in posiciones}
    blackout = {t.upper() for t in (blackout or set())}
    contratos_nuevos = {t.upper() for t in (contratos_nuevos or set())}
    sel = Seleccion()
    sel.tenencias = sorted(posiciones)
    con_ficha = set(fichas_zona) | set(fichas_estado)

    # Carril contrato nuevo (#3c): hecho duro (contrato firme/condicional fresco) → deep garantizado, fuera del
    # cupo de oportunidad. Excluye posiciones (ya tienen ficha) y blackout (pre-earnings ya analizado).
    sel.contrato_nuevo = sorted(t for t in contratos_nuevos if t not in posiciones and t not in blackout)

    # Banca: ficha VIGENTE (no posición) cuya zona es COMPRA → va al PM barato (distancia a zona = 0).
    for tk, zona in fichas_zona.items():
        tku = tk.upper()
        if tku in posiciones or tku in blackout:
            continue
        if zona == "COMPRA" and fichas_estado.get(tk, "VIGENTE") == "VIGENTE":
            sel.banca.append(tku)

    # Oportunidad: top score de ficha-less (sin ficha) + fichas VENCIDAS con gatillo en zona de compra.
    vencidas_en_zona = [tk.upper() for tk, z in fichas_zona.items()
                        if z == "COMPRA" and fichas_estado.get(tk) in ("VENCIDA", "EN_REVISION")
                        and tk.upper() not in posiciones and tk.upper() not in blackout]
    ranked_ficha_less = [f.ticker.upper() for f in scores
                         if f.score is not None and f.ticker.upper() not in con_ficha
                         and f.ticker.upper() not in posiciones and f.ticker.upper() not in blackout
                         and f.ticker.upper() not in sel.contrato_nuevo]      # ya tiene deep garantizado
    cola = vencidas_en_zona + ranked_ficha_less
    sel.oportunidad = cola[:max(0, cupo_oportunidad)]
    sel.espera = [(tk, "sobre el cupo de oportunidad") for tk in cola[max(0, cupo_oportunidad):]]

    # EXPLORACIÓN (triangulación: los nombres SIN score — pre-revenue sin RPO, extranjeras, sin comparables = la cola
    # power-law — nunca llegaban al PM. Un cupo chico, rotando, les da acceso. Es también grupo de control del score).
    ya = posiciones | con_ficha | blackout | set(sel.oportunidad) | set(sel.contrato_nuevo)
    sin_score = [f.ticker.upper() for f in scores if f.score is None and f.ticker.upper() not in ya]
    sel.exploracion = _rotar_exploracion(sin_score, max(0, cupo_exploracion), cursor_path=cursor_exploracion,
                                         persistir=persistir_cursor)
    return sel
