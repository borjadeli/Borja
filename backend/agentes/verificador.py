"""Agente Verificador (v2 Fase 3, doc 54 §4.5) — determinista-primero por PROCEDENCIA, 3 estados.

Núcleo determinista (sin API, testeable):
- **procedencia**: la `source_url` de cada claim tiene que estar entre las URLs que trajo web_search en el
  loop del Analista (`fuentes`) o en el fact store. NO se chequea que la URL "resuelva" por HTTP (frágil:
  paywalls, 403 a bots) — se chequea que sea TRAZABLE. Elimina URLs inventadas a costo cero.
- regla de la tesis: cualquier claim en `tesis_claims_soporte` (central) sin procedencia → **FAIL**.
  Claim no-central sin procedencia, o claim central que es declaración de empresa tratada como hecho → **REVIEW**.
- `flags_supervivencia`: going concern / material weakness / restatement detectados en las red flags → el
  PM DEBE responderlos (doc 54 §4.7); no vetan por sí solos.

Un pase LLM opcional (`consistencia_fn`, Sonnet 5.5) puede DEGRADAR el veredicto por inconsistencia
narrativa↔números; nunca lo mejora. El chequeo numérico fino (cited_text vs fuente) queda como mejora futura.
"""
from __future__ import annotations

import re
from collections.abc import Callable
from datetime import date, timedelta
from urllib.parse import urlparse

from backend.agentes.contraste import contrastar_numero
from backend.agentes.schemas import AgentMeta, Check, Dossier, VerificationReport

# Gracia de vigencia: un claim/ref cuya fecha está dentro de N días del último filing es el MISMO evento de
# reporte (el press release suele salir 1-2 días antes del 8-K/10-Q) → no es "dato viejo". Sin esta tolerancia
# se marcaba stale con 1 día de diferencia (MKSI: PR del 11-04 vs filing del 11-05). Validación 2026-12-15.
_GRACIA_VIGENCIA_DIAS = 7

# Clase epistémica DERIVADA DEL CÓDIGO (de la URL), no de lo que declare el Analista (auditoría P1, corr. 4).
_DOM_REGULADOR = ("sec.gov", "nrc.gov", "fda.gov", "ferc.gov", "federalregister.gov", "uspto.gov",
                  "energy.gov", "treasury.gov", "cftc.gov", "europa.eu",
                  # Repositorios REGULATORIOS oficiales de mercados no-US (equivalentes a EDGAR): toda URL es
                  # un filing primario. Sin esto, un nombre extranjero NUNCA llegaba a PASS (su filing caía como
                  # 'media_o_busqueda') y quedaba atrapado en REVIEW — por diseño, no por mérito. doc universo-extranjeras.
                  "hkexnews.hk",        # Hong Kong (HKEX)
                  "sedarplus.ca", "sedar.com",   # Canadá
                  "asx.com.au",         # Australia (ASX announcements)
                  "londonstockexchange.com",     # Reino Unido (RNS)
                  # auditoría tanda 4 (IA1 H4): Corea (DART/KIND), Japón (EDINET/TDnet), Brasil (CVM). Doosan
                  # (dart.fss.or.kr) caía como 'media_o_busqueda' y sus ajustes favorables se rechazaban.
                  "dart.fss.or.kr", "kind.krx.co.kr", "edinet-fsa.go.jp", "release.tdnet.info", "cvm.gov.br")
_MARCA_PR = ("globenewswire", "prnewswire", "businesswire", "newswire", "accesswire", "/press-release",
             "ir.", "investors.", "/investors")


# Marcas de PRESS RELEASE dentro de un filing SEC (anexos EX-99.x): son comunicados de la empresa, NO el
# cuerpo del 10-K/10-Q/8-K → company_statement, no primaria regulatoria (auditoría r3 #2).
_MARCA_EX99 = ("ex99", "ex-99", "ex_99", "/press", "pressr", "-pr.", "_pr.")

# Páginas de BÚSQUEDA/ÍNDICE dentro de un dominio regulador (p.ej. browse-edgar, full-text search): NO son
# un documento, no verifican nada → media_o_busqueda, no primaria (doc 72, B4). Un filing real vive en
# /Archives/edgar/data/<cik>/<accession>/...
_MARCA_BUSQUEDA = ("browse-edgar", "cgi-bin", "efts.sec.gov", "/search", "searchedgar", "action=getcompany",
                   "full-text")


def _fecha_iso(s) -> date | None:
    try:
        return date.fromisoformat(s) if s else None
    except (TypeError, ValueError):
        return None


_CITA_MIN_CHARS = 25        # un cited_text más corto no es un span verificable (nombre propio/cifra suelta) → no se chequea


_UNIDAD_NUM = [("millones", "m"), ("million", "m"), ("billones", "b"), ("billion", "b"), ("thousand", "k")]


def _norm_cita(s: str | None) -> str:
    """Normaliza un fragmento citado para comparar: minúsculas + colapsa espacios/comillas + unifica el formato de
    números (quita el separador de miles, pega la unidad al número: "$676 million" → "$676m"). Re-audit doc 101: sin
    esto, una reescritura del extractor (Sonnet) de "$676 million" a "$676M" rompía el match literal con la cita
    nativa y degradaba un claim central válido a REVIEW. NO reordena ni parafrasea: un literal-check debe fallar la
    paráfrasis."""
    if not s:
        return ""
    t = " ".join(s.lower().replace("“", '"').replace("”", '"').replace("’", "'").split())
    t = re.sub(r"(?<=\d)[,.](?=\d{3}\b)", "", t)        # separador de miles: "1,413" / "1.413" → "1413"
    for palabra, abbr in _UNIDAD_NUM:
        t = re.sub(rf"(\d)\s*{palabra}\b", rf"\1{abbr}", t)   # "676 million" → "676m"
    return re.sub(r"(\d)\s+([mbk])\b", r"\1\2", t)      # "676 m" → "676m"


def cita_es_literal(cited_text: str | None, source_url: str | None,
                    citas_nativas: list[dict] | None) -> bool | None:
    """P1.2 (doc 101): ¿el `cited_text` que el Analista puso en un claim es LITERALMENTE uno de los fragmentos que
    web_search devolvió (citas nativas) PARA LA MISMA URL del claim? Guarda contra citas inventadas/parafraseadas.
    Devuelve True/False, o None si no es chequeable (sin citas nativas de esa URL, o el fragmento es demasiado corto
    → fail-open). Match = el fragmento del claim es substring de una cita nativa, o viceversa (tolera recorte/
    extensión, NO reordenar palabras: un literal-check debe fallar la paráfrasis).
    re-audit doc 101 (IA1 5.3): se compara el PAR url+fragmento — una cita nativa de OTRA URL no puede 'validar' el
    cited_text de este claim (antes bastaba el fragmento suelto contra cualquier cita)."""
    if not citas_nativas:
        return None                                  # no hay con qué comparar (delta sin web / legacy) → fail-open
    q = _norm_cita(cited_text)
    if len(q) < _CITA_MIN_CHARS:
        return None                                  # muy corto para verificar significativamente
    u = (source_url or "").strip().lower().rstrip("/")
    nativas_url = [c for c in citas_nativas
                   if isinstance(c, dict) and (c.get("url") or "").strip().lower().rstrip("/") == u]
    if not u or not nativas_url:
        return None                                  # el claim no cita URL, o no hay cita nativa de ESA URL → fail-open
    for c in nativas_url:
        n = _norm_cita(c.get("cited_text"))
        # la cita nativa que matchea también debe ser un span sustancial (≥ _CITA_MIN_CHARS): si no, un fragmento
        # nativo corto (un nombre propio / cifra suelta) sería substring de un cited_text fabricado y largo y lo
        # daría por literal (laxitud señalada en la re-audit doc 101). Simétrico con el umbral del lado del claim.
        if n and len(n) >= _CITA_MIN_CHARS and (q in n or n in q):
            return True
    return False


def clase_por_url(url: str | None) -> str:
    """Clase epistémica de una fuente SEGÚN SU URL (no según la etiqueta del LLM):
    `primaria_regulatoria` (cuerpo de filing SEC / regulador) · `company_statement` (press release / IR /
    EX-99 adjunto) · `media_o_busqueda` · `sin_fuente`. Un central que NO es primaria no cuenta como hecho
    verificado → REVIEW."""
    if not url:
        return "sin_fuente"
    dom = urlparse(url).netloc.lower()
    u = url.lower()
    if any(m in u for m in _MARCA_BUSQUEDA):
        return "media_o_busqueda"       # página de búsqueda/índice (browse-edgar, FTS): no es un documento
    if any(d in dom for d in _DOM_REGULADOR):
        # dentro de sec.gov un EX-99.x (comunicado adjunto) NO es el cuerpo del filing → company_statement.
        return "company_statement" if any(m in u for m in _MARCA_EX99) else "primaria_regulatoria"
    if any(m in u for m in _MARCA_PR):
        return "company_statement"
    return "media_o_busqueda"

# Contraste DOCUMENTAL (2026-12-22, caso POET): un número central cuya URL es un EX-99 en sec.gov cae como
# company_statement (para un 8-K US, el EX-99.1 es el comunicado). Pero en un 6-K de un emisor extranjero el EX-99 suele
# ser el MD&A o los estados financieros INTERMEDIOS — el reporte periódico que presentó ante la SEC, sin XBRL con qué
# contrastarlo. Si el documento citado es un reporte financiero (≥2 marcas) y el número aparece TEXTUAL en él, el hecho
# está contrastado contra lo que la empresa presentó al regulador → no es "central sin verificar". Lo marca como nota
# (contrastado contra documento, no contra XBRL). Sin `leer_doc` (tests / caminos sin red) no corre → comportamiento previo.
_RE_DOC_FINANCIERO = re.compile(r"(statements? of financial position|balance sheets?|condensed (consolidated )?interim"
                                r"|three months ended|six months ended|nine months ended|management.?s discussion"
                                r"|statements? of (income|operations|cash flows|comprehensive))", re.I)
_ESCALA_MULT = {"": 1.0, "K": 1e3, "M": 1e6, "B": 1e9}


def numero_en_documento(valor_num: float | None, escala: str | None, texto: str | None) -> str | None:
    """La forma en que `valor_num` (en `escala`) aparece TEXTUAL en `texto`, o None. Prueba unidades, miles y
    millones/miles de millones con separador de miles; exige ≥5 dígitos (una cifra corta aparece por azar) y bordes
    numéricos (no matchea dentro de un número más largo). Pura."""
    if valor_num is None or not texto:
        return None
    mult = _ESCALA_MULT.get((escala or "").strip().upper())
    if mult is None:
        return None
    v = abs(float(valor_num)) * mult
    variantes = {f"{round(v):,}", f"{round(v / 1e3):,}", f"{v / 1e6:,.1f}", f"{v / 1e6:,.2f}",
                 f"{v / 1e9:,.2f}", f"{v / 1e9:,.3f}"}
    for var in sorted(variantes, key=len, reverse=True):
        if sum(ch.isdigit() for ch in var) < 5:
            continue
        if re.search(rf"(?<![\d.,]){re.escape(var)}(?!\d|[.,]\d)", texto):
            return var
    return None


def contraste_documental(claim, leer_doc: Callable[[str], str | None] | None) -> str | None:
    """Detalle si el número del claim aparece TEXTUAL en un reporte financiero archivado en sec.gov; None si no se
    pudo contrastar (sin lector, URL fuera de sec.gov, documento no financiero, número ausente o error de red)."""
    url = getattr(claim, "source_url", None) or ""
    if leer_doc is None or getattr(claim, "valor_num", None) is None or "sec.gov/" not in url.lower():
        return None
    try:
        texto = leer_doc(url)
    except Exception:  # noqa: BLE001 — sin documento no hay contraste (queda como antes: sin verificar)
        return None
    if not texto or len({m.group(0).lower() for m in _RE_DOC_FINANCIERO.finditer(texto[:400_000])}) < 2:
        return None
    var = numero_en_documento(claim.valor_num, getattr(claim, "escala", ""), texto)
    return f"'{var}' textual en {url.rsplit('/', 1)[-1]}" if var else None


def evalua_vara_falsador(falsador) -> str | None:
    """D2 (doc 74): motivo de REVIEW si el falsador es autorreferencial / infalsable; None si está bien. Una
    excepción fundamentada (`no_aplica` + razón) se permite (IA1: no todo sector tiene benchmark limpio)."""
    v = getattr(falsador, "vara_externa", None)
    if v is None:
        return "sin vara externa (autorreferencial: usa el propio roadmap, no un benchmark externo/económico)"
    if v.no_aplica:
        return None if (v.razon_no_aplica or "").strip() else "no_aplica sin razón (cumplimiento teatral)"
    faltan = [k for k in ("metrica", "umbral", "fuente_medicion") if not (getattr(v, k, "") or "").strip()]
    if faltan:
        return f"vara externa incompleta ({'/'.join(faltan)}): infalsable sin fuente de medición/umbral"
    return None


def consistencia_escenarios(escenarios) -> list[str]:
    """① (doc 100) — integridad INTERNA de la banda de escenarios numéricos. NO juzga la tesis: chequea que la
    aritmética sea coherente consigo misma. (a) un solo valor por escenario (bull/base/bear sin duplicados —
    'un solo valor bear' del audit); (b) banda monótona: el EV terminal implícito (métrica terminal × múltiplo
    de salida, ambos en USD → comparable aunque difiera el tipo de métrica) debe cumplir bull ≥ base ≥ bear.
    Un bear por ENCIMA del base no es una vista, es una banda incoherente. Devuelve motivos de REVIEW (vacío ok)."""
    if not escenarios:
        return []
    motivos: list[str] = []
    por_nombre: dict[str, list] = {}
    for e in escenarios:
        por_nombre.setdefault(e.nombre, []).append(e)
    for nombre, lst in sorted(por_nombre.items()):
        if len(lst) > 1:
            motivos.append(f"escenario '{nombre}' con {len(lst)} valores — debe haber uno solo (banda ambigua)")

    def _ev(nombre: str) -> float | None:
        lst = por_nombre.get(nombre)
        if not lst:
            return None
        e = lst[0]
        mt, ms = getattr(e, "metrica_terminal", None), getattr(e, "multiplo_salida", None)
        return mt * ms if (mt is not None and ms is not None) else None

    def _lt(a: float, b: float) -> bool:   # a < b con banda del 0,5% para no marcar empates por redondeo
        return a < b - 0.005 * max(abs(a), abs(b), 1.0)

    ev = {"bull": _ev("bull"), "base": _ev("base"), "bear": _ev("bear")}
    for na, nb in (("bull", "base"), ("base", "bear"), ("bull", "bear")):
        va, vb = ev[na], ev[nb]
        if va is not None and vb is not None and _lt(va, vb):
            motivos.append(f"banda incoherente: EV {na} ({va:,.0f}) < EV {nb} ({vb:,.0f}) — "
                           f"el escenario optimista vale menos que el pesimista")
    return motivos


PROMPT_VERSION = "verificador_v1"

_PALABRAS_SUPERVIVENCIA = {
    "going_concern": ("going concern", "going_concern", "empresa en marcha"),
    "material_weakness": ("material weakness", "material_weakness", "debilidad material"),
    "restatement": ("restatement", "restate", "reexpresión", "reexpresion"),
}


def flags_supervivencia(red_flags) -> list[str]:
    """Detecta red flags de supervivencia por palabra clave en el tipo/cita (case-insensitive)."""
    out: list[str] = []
    for rf in red_flags:
        texto = f"{getattr(rf, 'tipo', '')} {getattr(getattr(rf, 'cita', None), 'claim', '')}".lower()
        for flag, claves in _PALABRAS_SUPERVIVENCIA.items():
            if flag not in out and any(k in texto for k in claves):
                out.append(flag)
    return out


def _es_filing(fuente: str | None) -> bool:
    """¿La referencia del pack sale de un filing de la SEC (XBRL companyfacts / inline / portada)?"""
    return bool(fuente) and ("SEC" in fuente or "XBRL" in fuente)


def resumen_verificacion(verif, dossier=None) -> dict:
    """Niveles de verificación (auditoría tanda 2, IA1 §10: "un PASS con cero números contrastados no debería tener la
    misma interpretación que otro PASS con veinte claims centrales verificados"). Cuenta los claims cuyo NÚMERO
    coincidió con el filing estructurado, los que coincidieron solo con un dato de mercado, y los que contradicen.
    Se deriva de los checks → sirve también para los reportes ya cacheados (sin `ref_fuente`: el motivo "XBRL:")."""
    checks = list(getattr(verif, "checks", None) or [])
    # reportes viejos (sin `ref_fuente`): el motivo decía "XBRL:" aunque la referencia fuera Yahoo. Un ticker sin
    # filings en la SEC (con punto: 034020.KS, BESI.AS…) no puede haber contrastado contra un filing.
    tk = str(getattr(verif, "ticker", "") or "")
    sin_sec = "." in tk or tk[:1].isdigit()

    def _coincide(c) -> bool:
        return ": coincide" in (c.motivo or "")

    def _vs_filing(c) -> bool:
        if c.ref_fuente is not None:
            return _es_filing(c.ref_fuente)
        return (c.motivo or "").startswith("XBRL:") and not sin_sec

    filing = sum(1 for c in checks if _coincide(c) and _vs_filing(c))
    mercado = sum(1 for c in checks if _coincide(c) and not _vs_filing(c))
    contradicen = sum(1 for c in checks if not c.numeros_ok)
    nivel = ("numérica vs filing" if filing else "numérica vs dato de mercado" if mercado else "solo documental")
    # 30-12 (IA2 H6, AG1.DE): "1 contradicen" sin decir cuál no se podía evaluar desde el packet. Va el claim y el
    # motivo (a veces el claim CORRIGE al pack: AG1.DE c8 = ingresos FY2025 contra un TTM mal rotulado).
    contenido = {getattr(c, "claim_id", None): (getattr(c, "contenido", "") or "")
                 for c in (getattr(dossier, "claims", None) or [])}
    detalle = []
    for c in checks:
        if not c.numeros_ok:
            txt = (contenido.get(c.claim_id) or "").strip()
            detalle.append(f"{c.claim_id}" + (f" «{txt[:110]}»" if txt else "") + f": {(c.motivo or '')[:110]}")
    return {"veredicto": getattr(verif, "veredicto", None), "claims": len(checks), "vs_filing": filing,
            "vs_mercado": mercado, "contradicen": contradicen, "nivel": nivel, "contradicen_detalle": detalle}


def texto_verificacion(r: dict | None) -> str:
    """Una línea para el packet: 'PASS · 3/8 números vs filing' / 'PASS · solo documental (0/8 números)'."""
    if not r or not r.get("veredicto"):
        return ""
    v = str(r["veredicto"]).upper()
    # 30-12 (IA2 H6, B9): "PASS · 0 números vs filing" se leía como más confianza de la que hay. El veredicto es la
    # admisión técnica (formato, fuentes, sin contradicción grave); la cobertura numérica va aparte y con su nombre.
    if r.get("vs_filing"):
        txt = f"admisión técnica {v} · cobertura numérica {r['vs_filing']}/{r['claims']} vs filing"
        if r.get("vs_mercado"):
            txt += f" (+{r['vs_mercado']} vs dato de mercado)"
    elif r.get("vs_mercado"):
        txt = (f"admisión técnica {v} · cobertura numérica: 0 vs filing, {r['vs_mercado']}/{r['claims']} solo vs dato "
               f"de mercado")
    else:
        txt = f"admisión técnica {v} · cobertura numérica: ninguna (0/{r['claims']}; solo documental)"
    if r.get("contradicen"):
        det = r.get("contradicen_detalle") or []
        txt += f" · {r['contradicen']} no coincide{'n' if r['contradicen'] > 1 else ''}"
        if det:
            txt += " (" + " | ".join(det[:2]) + ")"
    return txt


def notas_probabilidades(escenarios) -> list[str]:
    """Una línea con el respaldo de cada probabilidad (auditoría tanda 2): `tasa base <id> (<tasa>)` si el escenario
    ancla a una fila de tasas_base · `juicio fundamentado` si trae `justificacion_prob` · `SIN fundamento` si nada.
    Más una nota aparte si el BEAR no tiene fundamento (IA2: el Verificador lo exige igual que el bull)."""
    from backend.agentes.tasas_base import tasa_base
    partes, bear_sin = [], False
    for e in escenarios or []:
        if e.prob is None:
            continue
        tb = tasa_base(getattr(e, "ancla_tasa_base", None))
        just = (getattr(e, "justificacion_prob", None) or "").strip()
        if tb is not None:
            soporte = (f"tasa base {tb.id} ({tb.tasa:.0%}{'' if tb.verificada else ', fila sin verificar'})"
                       + (" + traslado explicado" if just else " SIN explicar cómo se traslada al caso"))
        elif just:
            soporte = "juicio fundamentado"
        else:
            soporte = "SIN fundamento"
            bear_sin = bear_sin or e.nombre == "bear"
        partes.append(f"{e.nombre} {e.prob:.0%} = {soporte}")
    out = []
    if partes:
        out.append("respaldo de las probabilidades: " + " · ".join(partes))
    if bear_sin:
        out.append("P(bear) SIN fundamento (ni tasa base del modo de falla ni justificación): es la probabilidad que "
                   "más mueve el E[V] — tratala como juicio no fundamentado")
    return out


def revisar_ajustes_balance(ajustes, *, memo: str | None) -> tuple[list[int], list[str]]:
    """(índices a NO aplicar, notas). R6 SIMÉTRICO (operador 23-12, auditoría tanda 4 IA1+IA2, H4): el MISMO estándar
    para el ajuste que sube el valor y para el que lo baja. Antes se rechazaba un favorable con la misma objeción de
    fuente con la que se aceptaba un adverso (CSU.TO: +$769M rechazados y $811M de pasivos aceptados, mismo informe).
    - Fidelidad (hecho): si hay memo y el `ancla_memo` falta o no aparece textual → NO se aplica, en las dos direcciones
      (la extracción no se puede atar a lo que el Analista escribió).
    - Calidad de la fuente (no primaria): se APLICA con nota, en las dos direcciones — el PM la pondera."""
    rech, notas = [], []
    memo_n = _norm_cita(memo) if memo else None
    for i, a in enumerate(ajustes):
        clase = clase_por_url(getattr(a, "source_url", None))
        con_fuente = clase in ("primaria_regulatoria", "company_statement")
        ancla = (getattr(a, "ancla_memo", None) or "").strip()
        ancla_ok = None if memo_n is None else bool(ancla) and _norm_cita(ancla) in memo_n
        problemas = ([] if con_fuente else [f"fuente {clase}"]) + (
            [] if ancla_ok in (None, True) else ["ancla ausente del memo" if ancla else "sin ancla al memo"])
        if not problemas:
            continue
        concepto = (getattr(a, "concepto", "") or "")[:70]
        if ancla_ok is False:                                    # fidelidad: no se ata al memo → no se aplica
            rech.append(i)
            notas.append(f"ajuste de balance '{concepto}' NO aplicado: {', '.join(problemas)}")
        else:
            notas.append(f"ajuste de balance '{concepto}' aplicado, con respaldo a ponderar: {', '.join(problemas)}")
    return rech, notas


def verificar(dossier: Dossier, fuentes: list[str], *, hechos_store: list[str] | None = None,
              pack: dict | None = None, ultimo_filing_periodico: date | None = None,
              hoy: date | None = None, delta_sin_web: bool = False,
              citas_nativas: list[dict] | None = None,
              consistencia_fn: Callable[[Dossier], tuple[str | None, list[str], AgentMeta | None]] | None = None,
              model: str = "claude-sonnet-5-5",
              leer_doc: Callable[[str], str | None] | None = None) -> VerificationReport:
    hoy = hoy or date.today()
    trazables = set(fuentes) | set(hechos_store or [])
    central = set(dossier.tesis_claims_soporte)
    checks: list[Check] = []
    motivos: list[str] = []
    notas: list[str] = []
    falla_central = False
    hay_review = False
    n_no_central = 0
    gaps_no_central = 0           # no-centrales sin procedencia (doc 64 B1: tasa, no cada uno)
    confirmed_sin_respaldo: list[tuple[str, bool]] = []   # ① (doc 100): (claim_id, es_central) de números que
                                                          # se declaran 'confirmed_by_filing' pero no se pueden comprobar
    central_num_sin_verif = False   # IA2 2026-12-17: hecho central NUMÉRICO de fuente no-primaria sin contraste XBRL
                                    # → no verificable → la ficha NO sale VIGENTE (no bloquea el veredicto; marca conflicted)

    # Un dossier sin claims centrales, o con centrales COLGANTES (ids que no existen en `claims`), no tiene
    # respaldo verificable para su tesis → FAIL (antes daba PASS; auditoría P1 §2-B / bug IA 1).
    ids_existentes = {c.claim_id for c in dossier.claims}
    colgantes = central - ids_existentes
    if not central:
        falla_central = True
        motivos.append("sin claims centrales (tesis_claims_soporte vacío): la tesis no tiene respaldo")
    if colgantes:
        falla_central = True
        motivos.append(f"tesis_claims_soporte referencia ids inexistentes: {sorted(colgantes)}")

    # 1e — falsador VENCIDO: si la fecha límite ya pasó, el dossier es viejo y no es decidible (FAIL). El
    # monitoreo de eventos (o una re-corrida) tiene que resolver el falsador antes de que el PM lo use.
    fl = _fecha_iso(getattr(dossier.falsador, "fecha_limite", None))
    if fl is not None and fl < hoy:
        falla_central = True
        motivos.append(f"falsador vencido ({dossier.falsador.fecha_limite} < hoy {hoy}): dossier desactualizado")

    for c in dossier.claims:
        es_central = c.claim_id in central
        if not es_central:
            n_no_central += 1
        clase = clase_por_url(c.source_url)
        no_primaria = clase in ("company_statement", "media_o_busqueda", "sin_fuente")
        proc_url = bool(c.source_url) and c.source_url in trazables

        # Contraste NUMÉRICO contra nuestro XBRL del pack (paso 3): si el claim referencia una métrica y
        # tenemos ese DataPoint, la fuente primaria la tenemos NOSOTROS → vale sin importar la URL citada.
        contraste = None
        if pack is not None and c.ref_metrica and c.valor_num is not None:
            # si el claim es trimestral, buscar la métrica `_q` del pack (revenue_q, etc.); si no, la base.
            dp_ref = pack.get(f"{c.ref_metrica}_q") if (c.periodo or "").upper() == "Q" else None
            dp_ref = dp_ref or pack.get(c.ref_metrica)
            contraste = contrastar_numero(c.valor_num, dp_ref,
                                          escala=(c.escala or 1.0), periodo=c.periodo)
            # doc 100 (IA2): un "match" solo CONFIRMA si la referencia del pack es INDEPENDIENTE y FRESCA. NO cuenta:
            # (a) un OVERRIDE MANUAL (no es fuente independiente → el claim que originó el override se auto-confirma);
            # (b) una referencia ANTERIOR al último filing periódico (stale: el valor corriente pudo cambiar — caso
            # caja MKSI $511M del Q1 vs $676M del Q3). La CONTRADICCIÓN sí se conserva (si el claim difiere incluso de
            # una referencia imperfecta, es señal); solo se neutraliza el match engañoso.
            if contraste is not None and contraste.ok and dp_ref is not None:
                es_ovr = ((getattr(dp_ref, "note", "") or "").startswith("OVERRIDE MANUAL")
                          or "override" in (getattr(getattr(dp_ref, "source", None), "name", "") or "").lower())
                # re-audit doc 101 (operador): la frescura aplica a SALDOS point-in-time (caja/deuda: "instant"),
                # que un filing nuevo supersede (caso caja MKSI Q1 $511M vs Q3 $676M). Un flujo de un AÑO FISCAL
                # CERRADO (periodo="FY": ventas/FCF/op income de FY2025) es un hecho histórico FIJO — NO se vuelve
                # "viejo" porque después salga un 10-Q; su dato del pack SIEMPRE tiene known_at del 10-K (meses antes),
                # así que anular ese match como stale era un falso positivo (caso C6 FCF FY2025 de ICHR).
                stale = (c.periodo != "FY"
                         and getattr(dp_ref, "known_at", None) is not None and ultimo_filing_periodico is not None
                         and dp_ref.known_at < ultimo_filing_periodico - timedelta(days=_GRACIA_VIGENCIA_DIAS))
                if es_ovr or stale:
                    notas.append(f"{c.claim_id}: match NO confirma — "
                                 + ("la referencia es OVERRIDE MANUAL (no es fuente independiente)" if es_ovr
                                    else f"la referencia del pack ({dp_ref.known_at}) es anterior al último filing "
                                         f"({ultimo_filing_periodico})"))
                    contraste = None

        numeros_ok = not (contraste is not None and contraste.contradice)
        proc = (contraste.ok if contraste is not None else False) or proc_url
        # niveles de verificación (IA1 tanda 2 §10): el motivo dice CONTRA QUÉ se contrastó. Antes decía "XBRL:" aunque
        # la referencia del pack fuera Yahoo (caso ERO: liquidez vs Yahoo quoteSummary) → un match contra un dato de
        # mercado se leía como verificado contra el filing.
        ref_src = (getattr(getattr(dp_ref, "source", None), "name", None)
                   if contraste is not None and dp_ref is not None else None)
        etq = "XBRL" if (ref_src is None or _es_filing(ref_src)) else f"dato de mercado ({ref_src})"
        motivo = (f"{etq}: {contraste.detalle}" if contraste is not None
                  else (f"procedencia trazable ({clase})" if proc_url else "source_url no trazable"))
        checks.append(Check(claim_id=c.claim_id, procedencia_ok=proc, numeros_ok=numeros_ok,
                            es_declaracion_corporativa=no_primaria, dato_vigente=True, motivo=motivo,
                            ref_fuente=ref_src))

        # ① (doc 100) — INTEGRIDAD del label `confirmed_by_filing`: un NÚMERO que el Analista declara "confirmado
        # por filing" tiene que ser comprobable — matchear nuestro XBRL (±2%) o citar fuente primaria regulatoria.
        # Si lleva número pero no matchea ni es primaria (y no contradice, que ya es FAIL aparte), la confirmación
        # no es verificable → no es un hecho (caso MKSI: caja declarada ≠ caja del 8-K). No juzga la tesis.
        # 2026-12-22: contraste DOCUMENTAL (número textual en el reporte presentado en sec.gov) — se calcula una vez
        # por claim y solo si hace falta (sin XBRL que lo confirme y fuente no primaria); ver `contraste_documental`.
        doc_ok = None
        if (c.valor_num is not None and clase != "primaria_regulatoria"
                and (es_central or c.verification == "confirmed_by_filing")
                and not (contraste is not None and (contraste.ok or contraste.contradice))):
            doc_ok = contraste_documental(c, leer_doc)
            if doc_ok:
                notas.append(f"{'central' if es_central else 'no-central'} {c.claim_id}: contrastado contra el "
                             f"documento presentado en la SEC ({doc_ok}) — no contra XBRL")
        if (c.verification == "confirmed_by_filing" and c.valor_num is not None
                and not (contraste is not None and (contraste.ok or contraste.contradice))
                and clase != "primaria_regulatoria" and not doc_ok):
            confirmed_sin_respaldo.append((c.claim_id, es_central))

        if contraste is not None and contraste.contradice:          # el número CONTRADICE el XBRL
            if es_central:
                falla_central = True
                motivos.append(f"central {c.claim_id} CONTRADICE XBRL: {contraste.detalle}")
            else:                                                   # contradicción no-central es material → REVIEW
                hay_review = True
                motivos.append(f"no-central {c.claim_id} contradice XBRL: {contraste.detalle}")
        elif contraste is not None and contraste.ok:
            continue                                                # hecho verificado por XBRL (gana a la URL)
        elif not proc_url:
            if es_central:
                falla_central = True
                motivos.append(f"central {c.claim_id} sin procedencia")
            else:                                                   # gap no-central: NOTA (no baja a REVIEW por sí solo)
                gaps_no_central += 1
                notas.append(f"no-central {c.claim_id} sin procedencia")
        elif no_primaria and es_central:
            # Directiva operador (2026-12-17): una fuente NO IDEAL (press release / IR / medios) para un central
            # NO bloquea — la URL es trazable (llegamos acá solo si proc_url es True) y el número NO contradice el
            # XBRL. Antes degradaba a REVIEW, lo que le RECORTABA el tamaño al PM sin decirle por qué. Ahora pasa con
            # OBSERVACIÓN: el PM lo analiza con esa procedencia y decide. Las guardas DURAS siguen intactas: una cita
            # INVENTADA/parafraseada (cita_es_literal, abajo) baja a REVIEW, y una CONTRADICCIÓN con XBRL es FAIL.
            notas.append(f"central {c.claim_id}: fuente NO primaria ({clase}) — cifra trazable pero NO del cuerpo del "
                         f"filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL")
            # Refinamiento IA2: si ese central lleva un NÚMERO (ingresos/caja/deuda/acciones) y no se pudo contrastar
            # contra XBRL, es un hecho central no verificable → la ficha no debe salir VIGENTE (caso SHMD: ingresos
            # FY de una fuente secundaria/errada). Sigue sin bloquear el veredicto (pasa con observación).
            if c.valor_num is not None and not doc_ok:
                central_num_sin_verif = True

        # 1d — vigencia: un DATO FINANCIERO central (lleva `ref_metrica`) cuya fuente es ANTERIOR al último
        # filing periódico y NO se pudo contrastar contra XBRL está desactualizado → REVIEW. Solo aplica a
        # datos que se actualizan cada filing (caja/revenue trimestral/…), NO a hechos cualitativos (una
        # licencia/OTA de mayo no se "vence" porque después salga un 10-Q; falso positivo del smoke #3) NI a un
        # flujo de AÑO FISCAL CERRADO (periodo="FY": re-audit doc 101 — el FCF/ventas de FY2025 no se vuelve viejo).
        if (es_central and c.ref_metrica and ultimo_filing_periodico is not None and c.periodo != "FY"
                and not (contraste is not None and contraste.ok)):
            sd = _fecha_iso(c.source_date)
            if sd is not None and sd < ultimo_filing_periodico - timedelta(days=_GRACIA_VIGENCIA_DIAS):
                hay_review = True
                checks[-1].dato_vigente = False
                motivos.append(f"central {c.claim_id}: fuente del {c.source_date} anterior al último filing "
                               f"({ultimo_filing_periodico}) — dato viejo")

        # P1.2 (doc 101) — CITA LITERAL: el cited_text de un claim tiene que ser un fragmento REAL que trajo
        # web_search, no uno inventado/parafraseado. Un match XBRL ya es verificación independiente más fuerte
        # (el número cuadra con NUESTRO filing) → ahí la literalidad de la frase es irrelevante. Fail-open si no
        # hay citas nativas (delta sin web / legacy) o el fragmento es muy corto.
        if not (contraste is not None and contraste.ok):
            literal = cita_es_literal(c.cited_text, c.source_url, citas_nativas)
            if literal is False:
                if es_central:
                    hay_review = True
                    motivos.append(f"central {c.claim_id}: cited_text no coincide con ninguna cita nativa de "
                                   f"web_search (posible cita inventada/parafraseada)")
                else:
                    notas.append(f"no-central {c.claim_id}: cited_text no literal (sin cita nativa que lo respalde)")

    # Tasa de gaps no-centrales (doc 64 B1): PASS con notas mientras sean pocos — ≤3 absoluto O ≤1/3 del total
    # (OR permisivo: gaps aislados no bajan a REVIEW). Solo si una fracción ALTA no tiene procedencia el
    # Analista citó de memoria → contamina la confianza → REVIEW.
    if gaps_no_central > 3 and gaps_no_central > n_no_central / 3:
        hay_review = True
        motivos.append(f"tasa alta de gaps no-centrales ({gaps_no_central}/{n_no_central}) — "
                       f"el dossier cita de memoria")

    # D3 — verificar el INSUMO del gate de invertibilidad que es un hecho presente: una tracción de CONTRATO
    # VINCULANTE declarado (nivel 3) tiene que estar respaldada por un claim de FUENTE PRIMARIA; si se declara
    # sin ningún central primario que lo sostenga → tracción inflada (MOU vendido como contrato) → REVIEW.
    # Risk4 (triangulación 2026-12-09): el nivel 4 (REVENUE RECURRENTE) NO entra acá — su respaldo es el income
    # statement (XBRL), que ya se contrasta numéricamente; pedirle un "claim de contrato primario" hacía caer mal
    # en REVIEW a una empresa con revenue real (EME, contratista con RPO de $18,6B, salía "posible MOU inflado").
    inv = dossier.invertibilidad
    if inv is not None and inv.traccion_0_4 == 3:
        hay_primaria = any(clase_por_url(c.source_url) in ("primaria_regulatoria",)
                           for c in dossier.claims if c.claim_id in central)
        if not hay_primaria:
            hay_review = True
            motivos.append(f"tracción declarada {inv.traccion_0_4}/4 (vinculante) sin claim central de fuente "
                           f"primaria que lo respalde — posible MOU inflado")

    # D2 (doc 74): el falsador tiene que apoyarse en una vara EXTERNA/económica, no en el propio roadmap. Sin
    # vara (o con una incompleta/ no_aplica sin razón) es autorreferencial → REVIEW (no FAIL: permite excepción
    # fundamentada, IA1). El Bear endurece la vara aguas arriba; acá se controla que exista y sea falsable.
    motivo_vara = evalua_vara_falsador(dossier.falsador)
    if motivo_vara:
        hay_review = True
        motivos.append(f"falsador (D2): {motivo_vara}")

    # doc 101 §3.3 (falsador compuesto / "2-falsador") — un falsador marcado DURO tiene una CONSECUENCIA operativa
    # (puede disparar RECORTE/SALIDA por máquina), así que SOLO vale si se reduce a un triple único métrica+operador+
    # umbral. Una condición COMPUESTA o CUALITATIVA (going concern, "si pasa A y además B") NO es reducible → si el
    # extractor igual la marcó DURO, lo hizo por inferencia (modo de falla de la extracción). Se baja a REVIEW: el
    # dossier sigue, pero el falsador no se trata como regla de salida automática hasta re-verificar (NO auto-ejecuta).
    fals = dossier.falsador
    if getattr(fals, "tipo", "BLANDO") == "DURO":
        triple_completo = (fals.metrica and fals.operador is not None and fals.umbral is not None)
        if not triple_completo:
            hay_review = True
            fals.tipo = "BLANDO"   # degradación REAL (re-audit doc 101): antes solo se escribía el motivo y el
                                   # DURO seguía viajando a la ficha → despertaba al PM como regla de salida tier-B.
            motivos.append("falsador marcado DURO sin triple único (métrica+operador+umbral) — condición compuesta/"
                           "cualitativa no reducible a regla de salida por máquina; se degrada a BLANDO (no auto-ejecuta)")

    # Procedencia de la tasa base del bull: un ancla que no está en la tabla es una cita inventada → REVIEW. El tope
    # "P(bull) ≤ 2× la tasa base" (D3) se sacó el 23-12 (IA1+IA2): la tasa base informa, no pone techo.
    bull_esc = next((e for e in dossier.escenarios if e.nombre == "bull"), None)
    if bull_esc is not None:
        from backend.agentes.tasas_base import ancla_desconocida
        motivo_ancla = ancla_desconocida(bull_esc.ancla_tasa_base)
        if motivo_ancla:
            hay_review = True
            motivos.append(f"tasa base: {motivo_ancla}")

    # Probabilidades DEFAULT sin tasa base (auditoría IA1+IA2 2026-12-18): 3 de 4 memos usaron 25/50/25 (o 30/45/25)
    # con una frase de "tasa base" que no mueve nada. Si la banda es exactamente un default simétrico Y ningún
    # escenario declara `ancla_tasa_base`, marcar que las probabilidades no están fundamentadas (NOTA, no bloquea:
    # el PM las pondera igual, pero sabe que son juicio, no frecuencia empírica).
    _probs = sorted((e.prob for e in (dossier.escenarios or []) if e.prob is not None))
    _DEFAULTS = ([0.25, 0.25, 0.50], [0.25, 0.30, 0.45])   # 25/50/25 · 30/45/25 (ordenados)
    _sin_ancla = not any(getattr(e, "ancla_tasa_base", None) for e in (dossier.escenarios or []))
    if _sin_ancla and any(all(abs(a - b) < 1e-6 for a, b in zip(_probs, d)) for d in _DEFAULTS if len(_probs) == len(d)):
        notas.append("probabilidades DEFAULT (25/50/25 o 30/45/25) sin ancla de tasa base — son juicio, no "
                     "frecuencia empírica; anclá a una tasa base (ciclos del sector / hit-rate de guías) o declaralo")

    # Auditoría tanda 2 (IA1 §5 + IA2 #3): ¿de DÓNDE sale cada probabilidad? Distingue tasa base comprobada (fila de
    # tasas_base) / juicio fundamentado (justificación escrita) / sin evidencia — las TRES, incluido el BEAR, que es la
    # que más mueve el E[V] y la que ninguno de los seis memos de la tanda 2 anclaba. NOTA (igual que el bull sin
    # ancla): el PM pondera igual; sabe cuál es frecuencia empírica y cuál es juicio.
    notas.extend(notas_probabilidades(dossier.escenarios))

    # Auditoría tanda 2 (punto 1): ajustes del balance inicial declarados FUERA del FCF. Uno que SUBE el valor
    # (caja_adicional) necesita respaldo verificable — filing o comunicado de la empresa, y (si hay memo) su ancla
    # textual en el memo; sin eso la ficha NO lo aplica. Los que BAJAN el valor se aplican igual (conservador) con nota.
    rechazados, notas_aj = revisar_ajustes_balance(getattr(dossier, "ajustes_balance", None) or [],
                                                   memo=getattr(dossier, "memo", None))
    notas.extend(notas_aj)

    # B6 parte 2 (triangulación 2026-12-09): un DELTA que no hizo NINGUNA búsqueda web no pudo re-verificar la
    # frescura (8-K/noticias nuevas) → no puede certificar PASS. Degrada a REVIEW (no FAIL: la tesis previa sigue,
    # pero sin confirmar lo nuevo). Caza el caso EME/ICHR: deltas que salían PASS arrastrando el deep anterior.
    if delta_sin_web:
        hay_review = True
        motivos.append("delta sin búsqueda web: no se pudo re-verificar frescura (8-K/noticias) → REVIEW")

    # IA2 (re-audit doc 101): un mid-cycle NORMALIZADO que SUPERA el récord histórico de la serie no es normalización,
    # es expansión (el error clase doc 100, ahora en el campo que se guarda). Chequeo determinista, $0. NOTA (informa
    # al PM; no gatea — es juicio de normalización, no un hecho falso).
    uw = getattr(dossier, "underwriting", None)
    mc = getattr(uw, "mid_cycle_metrica_usd", None) if uw is not None else None
    if mc and pack is not None:
        rec_metric = {"ebitda": "ebitda_proxy_record_fy", "revenue": "revenue_record_fy"}.get(
            getattr(uw, "mid_cycle_tipo", None))
        if rec_metric is None:        # self-review: valor sin tipo → el guard quedaba mudo; marcarlo
            notas.append(f"mid-cycle ${mc / 1e6:,.0f}M declarado SIN tipo (ebitda/revenue) → no verificable vs récord")
        else:
            rec = getattr(pack.get(rec_metric), "value", None)
            if rec is not None and rec > 0 and mc > rec * 1.05:
                notas.append(f"mid-cycle {uw.mid_cycle_tipo} ${mc / 1e6:,.0f}M SUPERA el récord histórico "
                             f"${rec / 1e6:,.0f}M de la serie — no es normalización sino expansión (revisar)")

    # #9 (auditoría IA1+IA2): consistencia ARQUETIPO↔MÉTRICA↔ESCENARIOS. La métrica obligatoria del underwriting es
    # a nivel EQUITY (FCFE / owner-FCF por acción, típico de aseguradoras/financieras) pero los escenarios valúan por
    # EV/EBITDA (nivel enterprise). Para una financiera el EV/EBITDA no captura reservas/capital regulatorio/reaseguro
    # → la base de valuación no condice con la métrica declarada (caso LMND). NOTA (informa al PM; no gatea).
    nombre_m = (getattr(uw, "metrica_obligatoria_nombre", None) or "").lower() if uw is not None else ""
    escs_ev = [e for e in (getattr(dossier, "escenarios", None) or []) if getattr(e, "tipo_metrica", None) in ("ebitda", "revenue")]
    if ("fcfe" in nombre_m or "owner_fcf" in nombre_m) and escs_ev:
        notas.append(f"underwriting declara métrica obligatoria de EQUITY ('{uw.metrica_obligatoria_nombre}') pero los "
                     f"escenarios valúan por EV/{escs_ev[0].tipo_metrica} (enterprise) — base inconsistente con la "
                     f"métrica (p.ej. una aseguradora no se valúa por EV/EBITDA); reconciliá antes de dimensionar")

    # ① (doc 100) — confirmaciones de filing no comprobables. Central → REVIEW (no FAIL: no probamos que esté mal,
    # solo que no se puede dar por confirmado); no-central → nota.
    if confirmed_sin_respaldo:
        centrales = [cid for cid, ce in confirmed_sin_respaldo if ce]
        no_centrales = [cid for cid, ce in confirmed_sin_respaldo if not ce]
        if centrales:
            hay_review = True
            central_num_sin_verif = True   # IA2: central numérico no verificable → la ficha tampoco sale VIGENTE
            motivos.append(f"números centrales marcados 'confirmed_by_filing' sin respaldo comprobable (ni "
                           f"XBRL ni fuente primaria): {centrales} — confirmación no verificable")
        if no_centrales:
            notas.append(f"'confirmed_by_filing' sin respaldo comprobable (no-central): {no_centrales}")

    # ① (doc 100) — consistencia interna de la banda de escenarios (un solo valor / banda monótona).
    for m in consistencia_escenarios(dossier.escenarios):
        hay_review = True
        motivos.append(f"escenarios (①): {m}")

    flags = flags_supervivencia(dossier.red_flags)
    if falla_central:
        veredicto = "fail"
    elif hay_review:
        veredicto = "review"
    else:
        veredicto = "pass"

    meta = AgentMeta(agent="verificador", prompt_version=PROMPT_VERSION, model=model)
    if consistencia_fn is not None:
        override, motivos_llm, meta_llm = consistencia_fn(dossier)
        motivos.extend(motivos_llm)
        if meta_llm is not None:
            meta = meta_llm
        if override in ("review", "fail"):   # el LLM solo DEGRADA
            orden = {"pass": 0, "review": 1, "fail": 2}
            if orden[override] > orden[veredicto]:
                veredicto = override

    return VerificationReport(meta=meta, ticker=dossier.ticker, checks=checks,
                              veredicto=veredicto, flags_supervivencia=flags, motivos=motivos, notas=notas,
                              central_numerico_sin_verificar=central_num_sin_verif,
                              ajustes_rechazados=rechazados)
