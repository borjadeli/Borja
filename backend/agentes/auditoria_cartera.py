"""Chequeos de cartera deterministas para el Auditor (v2 doc 70 D3 + adenda) — hechos que el análisis
individual (por nombre) no ve.

Dos piezas, puras y testeables, que el orquestador de decisión computa y le pasa al Auditor como insumo:
- **Correlaciones ocultas por FACTOR DE TESIS:** 10 nombres "diversificados" pueden depender del mismo
  cuello, el mismo cliente, la misma ventana de financiamiento o el mismo programa de gobierno. Se mide la
  exposición agregada por factor, no solo por sector/ticker.
- **Tesis CONGELADA:** una posición cuya tesis actual difiere de la de ENTRADA es una decisión nueva
  disfrazada de continuación (el error más caro, doc 70 adenda). Se detecta contra el ledger append-only.
"""
from __future__ import annotations

from dataclasses import dataclass, field

# doc 99 Fase 1: factor "sin driver compartido" para no-cuello genuinamente idiosincráticos. Es una CARGA válida
# (pasa el fail-closed del gate: el nombre está clasificado) pero NO acumula exposición → EXENTO del cap por
# factor (no correlaciona con nada, no puede romper un cap). El operador lo controla vía la taxonomía del IPS.
FACTOR_IDIOSINCRATICO = "idiosincratico"


@dataclass
class ExposicionFactor:
    factor: str                       # p.ej. "cuello:SMR", "financiacion:ventana_abierta", "cliente:hyperscaler"
    peso: float                       # suma de pesos de la cartera expuestos a ese factor
    tickers: list[str] = field(default_factory=list)
    perdida: float | None = None      # D3 (re-audit): pérdida del NAV si FALLA el supuesto = Σ peso·carga·|bear|
    perdidas_nombre: dict[str, float] = field(default_factory=dict)   # 30-12 (IA2 H8): el aporte de cada nombre


def exposicion_ponderada(pesos: dict[str, float], cargas: dict[str, dict[str, float]]) -> dict[str, float]:
    """Exposición por factor con CARGAS DE INTENSIDAD (doc 83 §3): Exposure_f = Σ w_j · s_{j,f}, donde s ∈ {1.0,
    0.5, 0}. `cargas` = ticker → {factor: intensidad}. Supera al binario (doc 70): un nombre con dependencia
    secundaria (0.5) pesa la mitad. Devuelve {factor: exposición ponderada}."""
    acc: dict[str, float] = {}
    for tk, w in pesos.items():
        if w <= 0:
            continue
        for f, s in (cargas.get(tk.upper(), {}) or {}).items():
            if f == FACTOR_IDIOSINCRATICO:   # doc 99: "sin driver compartido" → NO acumula (exento del cap y de D3)
                continue
            acc[f] = round(acc.get(f, 0.0) + w * max(0.0, min(1.0, s)), 6)
    return acc


def factores_excedidos(pesos: dict[str, float], cargas: dict[str, dict[str, float]], *, cap: float):
    """Factores cuya exposición ponderada supera `cap` (doc 83 §3, cap duro del IPS). Devuelve (set de factores
    excedidos, holguras) — mismo contrato que _grupos_excedidos para el gate."""
    from backend.agentes.ips import Violacion
    exp = exposicion_ponderada(pesos, cargas)
    over = {f: v for f, v in exp.items() if v > cap + 1e-9}
    holg = [Violacion("max_por_factor", f"factor={f}: {v:.1%} > {cap:.0%}", round(cap - v, 6), "agregada")
            for f, v in sorted(over.items(), key=lambda x: -x[1])]
    return set(over), holg


def perdida_por_shock(pesos: dict[str, float], perdidas: dict[str, dict[str, float]], shock: str) -> float:
    """PortfolioLoss_shock = Σ w_j · Loss_{j,shock} (doc 83 §3): informa al PM la MAGNITUD económica de la
    concentración (dos nombres con el mismo tag pueden perder 20% vs 65%). `perdidas` = ticker → {shock: pérdida
    fraccional estimada por el PM}. Devuelve la pérdida de cartera bajo ese shock."""
    return round(sum(w * (perdidas.get(tk.upper(), {}) or {}).get(shock, 0.0)
                     for tk, w in pesos.items() if w > 0), 6)


def exposicion_por_factor(pesos: dict[str, float], factores: dict[str, list[str]], *,
                          umbral: float = 0.30) -> list[ExposicionFactor]:
    """Agrega el peso de la cartera por FACTOR DE TESIS (doc 70). `factores` = ticker → lista de factores
    (cuello, fuente de financiación, cliente, programa de gobierno). Devuelve los factores cuyo peso agregado
    supera `umbral` — concentración oculta que el análisis por nombre no ve. Ordenado por peso desc."""
    acc: dict[str, ExposicionFactor] = {}
    for tk, w in pesos.items():
        if w <= 0:
            continue
        for f in factores.get(tk.upper(), []):
            e = acc.setdefault(f, ExposicionFactor(factor=f, peso=0.0))
            e.peso = round(e.peso + w, 6)
            e.tickers.append(tk.upper())
    return sorted((e for e in acc.values() if e.peso > umbral + 1e-9), key=lambda e: -e.peso)


def mapa_exposicion(pesos: dict[str, float], cargas: dict[str, dict[str, float]], *,
                    umbral: float = 0.0) -> list[ExposicionFactor]:
    """D3 (doc 95 §3): mapa de exposición a SUPUESTOS para el PM — % del NAV que depende de cada driver, con las
    cargas de intensidad (0/0.5/1) de `factores_carga`. A diferencia de `exposicion_por_factor` (binario, para el
    Auditor), usa la intensidad y lista los tickers que cargan el factor. Ordenado por peso desc. Es INFORMACIÓN
    para el PM (diversificación por supuesto, no por etiqueta de sector), NO un gate."""
    acc: dict[str, ExposicionFactor] = {}
    for tk, w in pesos.items():
        if w <= 0:
            continue
        for f, s in (cargas.get(tk.upper(), {}) or {}).items():
            inten = max(0.0, min(1.0, s))
            if inten <= 0:
                continue
            e = acc.setdefault(f, ExposicionFactor(factor=f, peso=0.0))
            e.peso = round(e.peso + w * inten, 6)
            e.tickers.append(tk.upper())
    return sorted((e for e in acc.values() if e.peso > umbral + 1e-9), key=lambda e: -e.peso)


def perdidas_por_nombre(pesos: dict[str, float], cargas: dict[str, dict[str, float]],
                        bears: dict[str, float]) -> dict[str, dict[str, float]]:
    """{factor: {ticker: peso·carga·|bear|}} — el desglose de `perdida_por_factor` (30-12, IA2 H8: el factor
    idiosincrático no es un shock común y no se suma; y un nombre que carga dos supuestos no cae dos veces)."""
    acc: dict[str, dict[str, float]] = {}
    for tk, w in pesos.items():
        bear = bears.get(tk.upper())
        if w <= 0 or bear is None:
            continue
        for f, s in (cargas.get(tk.upper(), {}) or {}).items():
            inten = max(0.0, min(1.0, s))
            if inten > 0:
                acc.setdefault(f, {})[tk.upper()] = w * inten * abs(bear)
    return acc


def perdida_por_factor(pesos: dict[str, float], cargas: dict[str, dict[str, float]],
                       bears: dict[str, float]) -> dict[str, float]:
    """D3 (re-audit IA1⊕IA2): PÉRDIDA del NAV si FALLA cada supuesto = Σ peso·carga·|bear| (el bear es la pérdida
    fraccional del nombre en su escenario bear). Cuantifica la exposición EN PÉRDIDA, no solo en % de NAV —
    reemplaza con un número al control por-nombre que se sacó. `bears` = {ticker: perdida_bear} (fracción, <0)."""
    acc: dict[str, float] = {}
    for tk, w in pesos.items():
        if w <= 0:
            continue
        bear = bears.get(tk.upper())
        if bear is None:
            continue
        for f, s in (cargas.get(tk.upper(), {}) or {}).items():
            inten = max(0.0, min(1.0, s))
            if inten > 0:
                acc[f] = acc.get(f, 0.0) + w * inten * abs(bear)
    return {f: round(v, 6) for f, v in acc.items()}


def _retornos_por_fecha(serie: dict, ventana: int) -> dict:
    """{fecha: retorno diario} de los últimos `ventana`+1 cierres (necesita el día previo para el 1er retorno)."""
    fechas = sorted(serie)[-(ventana + 1):]
    out = {}
    for a, b in zip(fechas, fechas[1:]):
        pa, pb = serie.get(a), serie.get(b)
        if pa and pb and pa > 0:
            out[b] = pb / pa - 1.0
    return out


def _pearson(xs: list[float], ys: list[float]) -> float | None:
    n = len(xs)
    if n < 2:
        return None
    mx, my = sum(xs) / n, sum(ys) / n
    sx = sum((x - mx) ** 2 for x in xs)
    sy = sum((y - my) ** 2 for y in ys)
    if sx <= 0 or sy <= 0:
        return None
    cov = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    return cov / (sx ** 0.5 * sy ** 0.5)


def correlacion_pares(series: dict[str, dict], *, ventana: int, min_obs: int = 20,
                      umbral: float = 0.6) -> list[tuple]:
    """D3 (doc 95 §3): correlación empírica |r| ≥ `umbral` de los retornos diarios en los últimos `ventana` días,
    sobre las FECHAS COMUNES de cada par (sin LLM, $0; la correlación estadística complementa a la económica por
    factor). `series` = ticker → {fecha: cierre_ajustado}. Pares con menos de `min_obs` días comunes se omiten
    (fail-closed: sin datos no se afirma correlación). Devuelve [(a, b, r, n_obs)] ordenado por |r| desc."""
    rets = {tk.upper(): _retornos_por_fecha(s, ventana) for tk, s in series.items() if s}
    tickers = sorted(rets)
    pares = []
    for i, a in enumerate(tickers):
        for b in tickers[i + 1:]:
            fechas = sorted(set(rets[a]) & set(rets[b]))
            if len(fechas) < min_obs:
                continue
            c = _pearson([rets[a][f] for f in fechas], [rets[b][f] for f in fechas])
            if c is not None and abs(c) >= umbral:
                pares.append((a, b, round(c, 2), len(fechas)))
    return sorted(pares, key=lambda p: -abs(p[2]))


def tesis_cambiada(ledger_decisiones, posiciones: set[str]) -> list[dict]:
    """Posiciones VIVAS cuya tesis ACTUAL difiere de la de ENTRADA (doc 70 adenda: 'congelar la tesis'). Una
    tesis nueva es una decisión nueva que debe pasar por el gate desde cero, no una continuación silenciosa.
    Compara, por ticker en cartera, la tesis de la PRIMERA decisión de compra vs la última registrada."""
    por_ticker: dict[str, list] = {}
    for d in ledger_decisiones.decisiones():
        if d.ticker.upper() in {p.upper() for p in posiciones}:
            por_ticker.setdefault(d.ticker.upper(), []).append(d)
    out = []
    for tk, decs in por_ticker.items():
        decs.sort(key=lambda d: d.ts)
        entrada = next((d for d in decs if d.accion in ("comprar", "aumentar")), decs[0])
        ultima = decs[-1]
        if _norm(entrada.tesis) and _norm(ultima.tesis) and _norm(entrada.tesis) != _norm(ultima.tesis):
            out.append({"ticker": tk, "tesis_entrada": entrada.tesis, "tesis_actual": ultima.tesis})
    return out


def _norm(s: str) -> str:
    return " ".join((s or "").lower().split())


def render_para_auditor(exposiciones: list[ExposicionFactor], tesis_cambiadas: list[dict]) -> str:
    """Texto para inyectar en el prompt del Auditor (insumo, no instrucción)."""
    partes = []
    if exposiciones:
        partes.append("CONCENTRACIÓN POR FACTOR DE TESIS (no solo sector):")
        for e in exposiciones:
            partes.append(f"  · {e.factor}: {e.peso:.0%} ({', '.join(e.tickers)})")
    if tesis_cambiadas:
        partes.append("POSICIONES CON TESIS CAMBIADA vs ENTRADA (revisar como decisión nueva):")
        for t in tesis_cambiadas:
            partes.append(f"  · {t['ticker']}: entrada «{t['tesis_entrada'][:60]}» → actual «{t['tesis_actual'][:60]}»")
    return "\n".join(partes) if partes else "(sin concentraciones por factor ni tesis cambiadas)"
