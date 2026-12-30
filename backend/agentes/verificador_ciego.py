"""Verificador CIEGO (doc 83 F3) — canal de verificación INDEPENDIENTE de evidencia.

El Verificador interno (`verificador.py`) contrasta los claims contra el MISMO data pack que vio el comité →
sus errores están correlacionados (si al pack le falta un 8-K, nadie lo caza). El canal CIEGO rompe esa
correlación: re-extrae los hechos que cargan la valuación DIRECTO de la fuente primaria (EDGAR), **sin ver los
números del dossier** (anti-anclaje), y una reconciliación determinista los compara → PASS / REVIEW / FAIL.

Es meter adentro lo que hace un LLM+web externo: investiga fresco, con inputs no correlacionados. Tres paquetes
de evidencia (doc 83 §4): (1) liquidez y deuda, (2) capitalización (acciones + instrumentos), (3) premisa de la
tesis. Disparado por decisión de capital / conflicto de guarda, no a diario. Modelo barato + escalada.

Este módulo: la reconciliación (PURA, determinista) + la orquestación. La extracción ciega (LLM) es inyectable.
"""
from __future__ import annotations

from dataclasses import dataclass, field

# Campos numéricos del puente que se reconcilian, con su tolerancia relativa (un balance puede moverse algo entre
# el extractor y el pack sin ser un error material).
_TOL_REL = 0.05
# 24-12 (auditoría corrida C): por encima de esto la diferencia es inequívoca (VST: deuda 13,4 vs 19,6 = 32%) → FAIL.
# Entre _TOL_REL y _TOL_FAIL suele ser definición (leases, convertibles, fecha) → REVIEW con los dos valores.
_TOL_FAIL = 0.25
_CAMPOS_NUM = ("caja", "deuda_total", "acciones_basicas")


@dataclass
class Discrepancia:
    campo: str
    referencia: float | int | str | None     # lo que dice el dossier/ficha
    ciego: float | int | str | None           # lo que extrajo el canal ciego de la fuente primaria
    tipo: str                                 # numerica | presencia | temporal | incompleta
    severidad: str                            # material | menor
    nota: str = ""


@dataclass
class VerificacionCiega:
    ticker: str
    veredicto: str                            # PASS | REVIEW | FAIL
    discrepancias: list[Discrepancia] = field(default_factory=list)
    extraido: dict = field(default_factory=dict)
    cutoff: str | None = None
    costo_usd: float = 0.0

    @property
    def confiable(self) -> bool:
        return self.veredicto == "PASS"


def _rel(a: float, b: float) -> float:
    m = max(abs(a), abs(b))
    return abs(a - b) / m if m > 0 else 0.0


def reconciliar(ciego: dict, referencia: dict, *, tol_rel: float = _TOL_REL) -> tuple[str, list[Discrepancia]]:
    """Compara la extracción ciega vs los valores de referencia (dossier/ficha). Determinista.
    - Numéricos (caja/deuda/acciones): discrepancia MATERIAL si el error relativo supera `tol_rel`.
    - Instrumentos: discrepancia de PRESENCIA si el ciego encontró más (o menos) instrumentos materiales.
    - Dato faltante (None en cualquiera de los dos) → REVIEW (no se pudo reconciliar), no FAIL.
    Veredicto: FAIL si hay alguna material; REVIEW si hay incompletas/menores; PASS si todo concilia."""
    discs: list[Discrepancia] = []
    for c in _CAMPOS_NUM:
        r, g = referencia.get(c), ciego.get(c)
        if r is None or g is None:
            discs.append(Discrepancia(c, r, g, "incompleta", "menor", "falta el dato en un lado"))
            continue
        e = _rel(float(r), float(g))
        if e > tol_rel:
            discs.append(Discrepancia(c, r, g, "numerica", "material" if e > _TOL_FAIL else "menor",
                                      f"ficha {float(r):,.0f} vs fuente primaria {float(g):,.0f} ({e:.0%})"))
    # instrumentos: comparás la CANTIDAD de instrumentos materiales (el caso MP: el dossier no inventarió converts).
    # 24-12: REVIEW con el detalle, no FAIL — si un instrumento es material es juicio (EXE: warrants legacy por 1,1M de
    # 231M acciones bloqueaban la compra). La nota (cuáles son) llega al Auditor y al PM.
    n_ref = int(referencia.get("n_instrumentos", 0) or 0)
    n_gc = ciego.get("n_instrumentos")
    if n_gc is not None and int(n_gc) != n_ref:
        discs.append(Discrepancia("n_instrumentos", n_ref, int(n_gc), "presencia", "menor",
                                  f"ficha {n_ref} vs fuente primaria {int(n_gc)}: {ciego.get('instrumentos_nota') or ''}"[:300]))
    # evento POSTERIOR al último 10-Q que cambia el balance (deuda nueva / adquisición) y la referencia NO refleja
    # → el balance de referencia está stale (el caso IESC/DBM: $525M de deuda nueva que el dossier decía $0).
    dnp = ciego.get("deuda_nueva_posterior")
    ref_deuda = referencia.get("deuda_total")
    if dnp and float(dnp) > 25e6 and (ref_deuda is None or float(ref_deuda) + 1e6 < float(dnp)):
        discs.append(Discrepancia("deuda_nueva_posterior", ref_deuda, dnp, "temporal", "material",
                                  "un 8-K posterior al 10-Q tomó deuda nueva que la referencia no refleja (balance stale)"))
    # auditoría corrida C (24-12): era "material" (FAIL, bloquea) salvo `adquisicion_conocida`, que NINGÚN caller
    # completaba → toda adquisición/venta posterior bloqueaba, aunque el dossier la modelara (MKSI: la venta de Ophir
    # está en su tesis). El canal ciego no puede saber si la ficha la refleja → REVIEW con aviso; lo juzgan PM y Auditor.
    if ciego.get("adquisicion_posterior") is True:
        discs.append(Discrepancia("adquisicion_posterior", None, True, "temporal", "menor",
                                  "hubo una adquisición/venta material posterior al último 10-Q: verificá si la ficha "
                                  "la modela"))
    # premisa de la tesis: si el ciego la marcó no sostenida → material
    if ciego.get("premisa_sostenida") is False:   # juicio sobre una lectura acotada → lo juzgan PM y Auditor (24-12)
        discs.append(Discrepancia("premisa_tesis", referencia.get("premisa"), ciego.get("premisa_nota"),
                                  "interpretacion", "menor",
                                  f"la fuente primaria no sostendría la premisa: {ciego.get('premisa_nota') or ''}"[:300]))

    if any(d.severidad == "material" for d in discs):
        veredicto = "FAIL"
    elif discs:
        veredicto = "REVIEW"
    else:
        veredicto = "PASS"
    return veredicto, discs


# --------------------------------------------------------------------------- extractor ciego (LLM barato, EDGAR)

EXTRACTOR_MODEL = "claude-sonnet-5-5"       # barato; escala a Opus solo si un término contractual es ambiguo (futuro)

_SCHEMA_CIEGO = {
    "type": "object", "additionalProperties": False,
    "required": ["caja", "deuda_total", "acciones_basicas", "n_instrumentos", "instrumentos_nota",
                 "premisa_sostenida", "premisa_nota", "eventos_posteriores",
                 "deuda_nueva_posterior", "adquisicion_posterior"],
    "properties": {
        "caja": {"type": ["number", "null"]},               # caja + inversiones de corto plazo (USD)
        "deuda_total": {"type": ["number", "null"]},         # deuda financiera total (USD)
        "acciones_basicas": {"type": ["number", "null"]},    # acciones comunes básicas outstanding
        "n_instrumentos": {"type": ["integer", "null"]},     # cuántos converts/preferidas/warrants materiales
        "instrumentos_nota": {"type": "string"},
        "premisa_sostenida": {"type": ["boolean", "null"]},  # ¿la fuente primaria sostiene la premisa preguntada?
        "premisa_nota": {"type": "string"},
        "eventos_posteriores": {"type": "string"},           # 8-K materiales posteriores al último 10-Q
        # cambios de balance en eventos POSTERIORES al último 10-Q (lo que XBRL no refleja hasta el próximo reporte):
        "deuda_nueva_posterior": {"type": ["number", "null"]},  # deuda nueva tomada en un 8-K posterior (USD)
        "adquisicion_posterior": {"type": ["boolean", "null"]}, # ¿hubo adquisición/disposición material posterior?
    },
}

_SYS_CIEGO = """Sos un Verificador INDEPENDIENTE. Te dan filings SEC primarios de una empresa y una pregunta sobre
la premisa de su tesis. Extraés los HECHOS directamente de los documentos, SIN suponer nada previo.

Devolvés SOLO los datos que PODÉS sostener con los filings (null si no lo encontrás — no inventes):
- caja: efectivo + inversiones de corto plazo (USD absolutos).
- deuda_total: deuda financiera total incluyendo convertibles contabilizadas como deuda (USD).
- acciones_basicas: acciones comunes BÁSICAS outstanding (la carátula del 10-Q/K).
  (Del 10-Q/K te llega la carátula y el balance; de los 8-K, el texto del evento.)
- n_instrumentos: cuántos instrumentos dilutivos MATERIALES hay (notas convertibles, preferidas convertibles,
  warrants). instrumentos_nota: listalos brevemente con sus términos.
- premisa_sostenida: ¿los filings sostienen la premisa preguntada? (true/false/null). premisa_nota: por qué.
- eventos_posteriores: 8-K materiales (adquisición, deuda nueva, emisión) posteriores al último 10-Q/K.
- deuda_nueva_posterior: si un 8-K POSTERIOR al último 10-Q tomó deuda nueva, poné el MONTO en USD (p.ej. un
  Credit Agreement nuevo, un préstamo para financiar una compra). Es la deuda que el XBRL todavía NO refleja.
- adquisicion_posterior: true si hubo una adquisición/disposición material posterior al último 10-Q.
NO te anclés a ningún número previo: no te dieron ninguno. Citá el filing en las notas."""


def _extracto_periodico(url: str, *, caratula: int = 5000, balance: int = 15000) -> str:
    """Carátula (acciones en circulación) + el BALANCE del 10-Q/K: busca 'balance sheet(s)' seguido de 'total assets'
    (salta el índice). Sin balance encontrado, solo la carátula."""
    import re
    from backend.services.edgar import _fetch_text
    raw = _fetch_text(url) or ""
    txt = re.sub(r"\s+", " ", re.sub(r"&#?\w+;", " ", re.sub(r"<[^>]+>", " ", raw))).strip()
    if not txt:
        return ""
    ini = next((m.start() for m in re.finditer(r"balance\s+sheets?", txt, re.I)
                if re.search(r"total\s+assets", txt[m.start():m.start() + 4000], re.I)), None)
    return txt[:caratula] + (f"\n[...]\n{txt[ini:ini + balance]}" if ini is not None else "")


def extraer_desde_edgar(ticker: str, cutoff: str | None, *, premisa_pregunta: str = "",
                        modelo: str = EXTRACTOR_MODEL, cliente=None, filings_fn=None, fetch_fn=None,
                        dias: int = 200) -> tuple[dict, float]:
    """Extracción CIEGA: baja los filings primarios recientes (10-Q/K + 8-K) y un modelo barato extrae los hechos,
    sin ver el dossier. `premisa_pregunta` es un claim de la tesis a verificar (texto, NO un número → no ancla).
    Devuelve (dict de hechos, costo). Inyectable (filings_fn/fetch_fn/cliente) para test."""
    from backend.agentes.base import Agente
    if filings_fn is None:
        from backend.services.edgar import get_recent_filings
        filings_fn = lambda tk: get_recent_filings(tk, tipos=("10-Q", "10-K", "8-K"), dias=dias)  # noqa: E731
    inyectado = fetch_fn is not None
    if fetch_fn is None:
        from ops.gold_contratos import _excerpt
        fetch_fn = lambda url: _excerpt(url, maxlen=6000)  # noqa: E731
    # 24-12 (auditoría corrida C): el 10-Q/K se leía con el mismo recorte de 6.000 caracteres que un 8-K → solo
    # carátula e índice; caja/deuda/acciones salían siempre null. Ahora: carátula + el BALANCE del último periódico,
    # y los 8-K recientes (eventos posteriores: deuda nueva, adquisiciones), que sí entraban en el recorte.
    fetch_per = fetch_fn if inyectado else _extracto_periodico

    fs = list(filings_fn(ticker) or [])
    periodico = next((f for f in fs if getattr(f, "tipo", "") in ("10-Q", "10-K")), None)
    ochok = [f for f in fs if getattr(f, "tipo", "") == "8-K"][:5]
    partes = []
    for f in ([periodico] if periodico else []) + ochok:
        txt = fetch_per(f.url) if f is periodico else fetch_fn(f.url)
        partes.append(f"--- {getattr(f, 'tipo', '?')} {getattr(f, 'fecha', '')} items={getattr(f, 'items', '')} ---\n"
                      f"{txt}")
    if not partes:
        return {}, 0.0
    user = (f"Empresa: {ticker}\nCorte: {cutoff or 'hoy'}\nPremisa de la tesis a verificar: "
            f"{premisa_pregunta or '(ninguna)'}\n\n=== FILINGS PRIMARIOS ===\n" + "\n\n".join(partes))
    ag = Agente("verificador-ciego", "ciego-v1", modelo, cliente=cliente)
    # 2048: con 1024 la salida se truncaba (JSON inválido → payload vacío → REVIEW espurio) cuando hay varias
    # discrepancias; el canal ciego debe poder enumerarlas todas (visto en la humo solo-PM, r10).
    j, meta = ag.estructurado(system=_SYS_CIEGO, user=user, payload_schema=_SCHEMA_CIEGO, max_tokens=2048)
    return (j or {}), float(getattr(meta, "cost_usd", 0.0) or 0.0)


def verificar_ciego(ticker: str, referencia: dict, *, extraer_fn, cutoff: str | None = None,
                    tol_rel: float = _TOL_REL) -> VerificacionCiega:
    """Orquesta: extracción ciega (inyectable `extraer_fn(ticker, cutoff) -> (dict, costo)`) → reconciliación.
    `referencia` = valores del dossier/ficha a contrastar (caja/deuda_total/acciones_basicas/n_instrumentos/premisa).
    NO se le pasan esos valores al extractor (anti-anclaje); `extraer_fn` solo ve ticker + cutoff + el protocolo."""
    extraido, costo = extraer_fn(ticker, cutoff)
    if not extraido:            # sin filings en EDGAR (extranjeras) → no hay nada que reconciliar: N/A, no REVIEW
        return VerificacionCiega(ticker=ticker.upper(), veredicto="N/A", cutoff=cutoff, costo_usd=round(costo or 0.0, 4))
    veredicto, discs = reconciliar(extraido or {}, referencia, tol_rel=tol_rel)
    return VerificacionCiega(ticker=ticker.upper(), veredicto=veredicto, discrepancias=discs,
                             extraido=extraido or {}, cutoff=cutoff, costo_usd=round(costo or 0.0, 4))


# --------------------------------------------------------------------------- integración al flujo de decisión (F3)

def _balance_reportado(ficha) -> tuple[float | None, float | None]:
    """(caja, deuda bruta) de la FOTO REPORTADA: la ficha guarda el balance económico, con los `ajustes_balance` del
    Analista ya aplicados (adquisición comprometida, caja pagada después del cierre, descuentos de deuda…). El canal
    ciego extrae del filing, que no los tiene → hay que deshacerlos antes de comparar.
    30-12 (corrida 29-12): ON dio FAIL (ficha $10.205M vs 10-Q $4.505M) porque la ficha suma la compra de Synaptics
    ($5.700M, `pasivo_tipo_deuda`) y $41,7M de descuento. Deshechos: $4.463M = la deuda contable del 10-Q. Inverso
    exacto de `ficha.aplicar_ajustes_balance` (solo los ajustes APLICADOS)."""
    caja = getattr(ficha, "caja", None)
    dn = getattr(ficha, "deuda_neta", None)
    if dn is None or caja is None:
        return caja, None
    bruta = dn + caja
    for a in getattr(ficha, "ajustes_balance", None) or []:
        if not a.get("aplicado", True):
            continue
        tipo, m = a.get("tipo"), float(a.get("monto_usd") or 0.0)
        con_acciones = float(a.get("acciones") or 0.0) > 0
        if tipo == "caja_no_disponible":              # deuda_neta +m, caja −m → la bruta no cambia
            caja += m
        elif tipo == "caja_adicional":
            if con_acciones:                          # emisión posterior: deuda_neta −m, caja +m → bruta igual
                caja -= m
            else:                                     # deuda_neta −m sin tocar la caja
                bruta += m
        elif tipo in ("activo_no_operativo", "deuda_ya_cancelada"):
            bruta += m
        elif tipo == "pasivo_tipo_deuda":
            bruta -= m
    return caja, bruta


def referencia_de_ficha(ficha) -> dict:
    """Arma la `referencia` para el canal ciego desde una ficha (lo que el dossier cree hoy), en la base del FILING:
    caja y deuda bruta de la foto reportada (sin los ajustes del Analista, que van declarados aparte con su fuente);
    n_instrumentos = tamaño del inventario; premisa = resumen de la tesis."""
    caja, bruta = _balance_reportado(ficha)
    return {
        "caja": caja,
        "deuda_total": bruta,
        "acciones_basicas": getattr(ficha, "acciones", None),
        "n_instrumentos": len(getattr(ficha, "instrumentos", []) or []),
        "premisa": (getattr(ficha, "tesis_resumen", "") or "")[:200],
    }


def verificar_decision(aumentos, fichas: dict, *, extractor=None, cutoff: str | None = None) -> dict:
    """Corre el canal ciego SOLO sobre los nombres que el PM quiere comprar/aumentar (trigger por decisión de
    capital, doc 83 §4). Devuelve {ticker: VerificacionCiega}. `extractor(ticker, cutoff, premisa)->(dict,costo)`
    inyectable (default = extraer_desde_edgar real). El runner pasa `{tk: vc.veredicto}` al gate como ciego_por_ticker."""
    extractor = extractor or (lambda tk, c, premisa: extraer_desde_edgar(tk, c, premisa_pregunta=premisa))
    out: dict = {}
    for tk in {t.upper() for t in aumentos}:
        f = (fichas or {}).get(tk)
        if f is None:
            continue
        ref = referencia_de_ficha(f)
        out[tk] = verificar_ciego(tk, ref, cutoff=cutoff,
                                  extraer_fn=lambda t, c, _r=ref: extractor(t, c, _r.get("premisa", "")))
    return out
