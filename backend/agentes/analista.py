"""Agente Analista (v2 Fase 3, doc 54 §4.1/§4.2) — la pieza central, validada en spike.

Opus 5.5 + `web_search` + tool cliente `emitir_dossier` (strict). Investiga agénticamente y emite el
Dossier como el `input` de ese tool (NO `output_config.format`, que es incompatible con las citas de
web search). No se puede forzar `tool_choice` con thinking always-on → `base.agentico` reintenta una vez.
Las URLs que trajo web_search se devuelven como `fuentes` (procedencia para el Verificador).
"""
from __future__ import annotations

import hashlib
import logging
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

from backend.agentes.arquetipo import ARQUETIPOS
from backend.agentes.base import Agente
from backend.agentes.provenance import DataPack
from backend.agentes.schemas import AgentMeta, Dossier
from backend.agentes.tasas_base import render_tabla as _tabla_tasas_base

_log = logging.getLogger("agentes.analista")
_PROMPT = (Path(__file__).resolve().parent.parent.parent / "prompts" / "analista_v1.md").read_text()
# doc 101 PENSAR→EXTRAER — Turno 1 (método, prosa, sin schema). El Turno 2 (extracción) reusa _PROMPT (ya trae el
# manual de campos + emitir_dossier); el memo va en el mensaje de usuario. Separar los turnos evita que una
# truncación de la emisión tire el deep (bug MKSI) y saca el "manual de 40 campos" del system de la investigación.
_PROMPT_METODO = (Path(__file__).resolve().parent.parent.parent / "prompts" / "analista_metodo.md").read_text()
_MEMO_DIR = Path(__file__).resolve().parent.parent.parent / "data" / "memos_turno1"


def _persistir_memo_turno1(ticker: str, memo: str, incompleto: bool) -> None:
    """Re-audit doc 101 (IA1 6.1): guardar el memo del Turno 1 a disco APENAS sale, ANTES de la extracción — así el
    deep pagado no se pierde aunque el Turno 2 falle del todo (dossier=None) o el proceso muera. Best-effort (nunca
    interrumpe el análisis). El memo es la profundidad; el dossier es solo el índice extraído de acá."""
    try:
        _MEMO_DIR.mkdir(parents=True, exist_ok=True)
        marca = "INCOMPLETO" if incompleto else "ok"
        # re-audit IA1+IA2: incluir un hash del contenido en el nombre → dos corridas del MISMO día no se pisan
        # (habilita el experimento de varianza de 3 corridas); misma investigación → mismo archivo (idempotente).
        h = hashlib.md5(memo.encode("utf-8")).hexdigest()[:8]
        (_MEMO_DIR / f"{ticker.upper()}_{date.today().isoformat()}_{h}.md").write_text(
            f"<!-- memo Turno 1 · {ticker.upper()} · {date.today().isoformat()} · extraccion={marca} -->\n{memo}",
            encoding="utf-8")
    except Exception:  # noqa: BLE001 — persistir el memo nunca debe romper el análisis
        _log.warning("analista: no se pudo persistir el memo de %s a disco (best-effort)", ticker)
# Versionado por HASH del prompt (doc 100 P0.4, igual que el PM): cada cambio del prompt bumpea la versión
# solo → queda marcado antes/después en el ledger y la migración puede detectar dossiers con metodología vieja
# (el cambio de reglas de rigor financiero NO se reflejaba porque la versión era una cadena fija). Prefijo
# estable "analista_v1_sector" = era del marco sectorial (doc 99); el hash distingue revisiones dentro de ella.
PROMPT_VERSION = "analista_v1_sector-" + hashlib.sha256(_PROMPT.encode("utf-8")).hexdigest()[:8]
# Prefijos de prompt que YA llevan el marco sectorial (doc 99). Un dossier cuya prompt_version NO empieza con
# ninguno es LEGACY: su análisis de posición está enmarcado en "cuello", no en sector/cadena de valor → el
# PM/ficha lo marcan y lo tratan con cautela (migración gradual, sin invalidar el cache; se completa en el
# próximo deep/delta).
PREFIJOS_MARCO_SECTORIAL = ("analista_v1_sector", "analista_v1_flat")


def es_marco_sectorial(prompt_version: str | None) -> bool:
    """True si el dossier se generó con un prompt de la era del marco sectorial (doc 99). Reemplaza al chequeo
    de pertenencia EXACTA, que se rompía al versionar por hash (doc 100 P0.4): ahora es por PREFIJO."""
    return bool(prompt_version) and prompt_version.startswith(PREFIJOS_MARCO_SECTORIAL)

# doc 101 (fino IA — palanca de costo sin perder calidad): el Turno 2 (EXTRACCIÓN del dossier desde el memo) es un
# transform MECÁNICO (no investiga, no juzga) → corre en Sonnet, ~mitad del costo de Opus. El Turno 1 (PENSAR, donde
# está el alpha del análisis) SIGUE en Opus. Poné None para extraer también en Opus (el modelo del agente).
EXTRACCION_MODEL: str | None = "claude-sonnet-5-5"

# re-audit doc 101 (IA2 §5): max_uses=6 cortaba la investigación — las dos "brechas mayores" (causa del drawdown,
# términos del convertible) se cerraban con 2-3 búsquedas más, que el Analista no tenía. 6→10.
WEB_SEARCH_TOOL = {"type": "web_search_20260209", "name": "web_search", "max_uses": 10}
# delta-deep (doc 76): re-análisis barato → menos búsquedas (solo valida lo nuevo, no re-investiga de cero).
DELTA_WEB_SEARCH_TOOL = {"type": "web_search_20260209", "name": "web_search", "max_uses": 4}

_TIPO_CLAIM = ["hecho", "declaracion_empresa", "estimacion", "inferencia"]
_MATERIALITY = ["central", "soporte", "secundaria"]
_VERIF = ["confirmed_by_filing", "company_statement", "media_report", "search_summary",
          "analyst_prior", "hypothesis"]
_CAT_TIPO = ["earnings", "contrato", "capacidad", "producto", "regulatorio", "financiamiento", "otro"]
_SEV = ["alta", "media", "baja"]


def _obj(props: dict, required: list[str] | None = None) -> dict:
    # strict: todo required, additionalProperties false (doc 54 §4.1)
    return {"type": "object", "properties": props, "required": required or list(props),
            "additionalProperties": False}


_S = {"type": "string"}


def _emitir_dossier_schema() -> dict:
    claim = _obj({
        "claim_id": _S, "contenido": _S, "tipo": {"type": "string", "enum": _TIPO_CLAIM},
        "source_url": _S, "cited_text": _S, "source_date": _S, "known_at": _S,
        "materiality": {"type": "string", "enum": _MATERIALITY},
        "verification": {"type": "string", "enum": _VERIF},
        # claim NUMÉRICO: a qué métrica del data pack se contrasta (por id). "" / null si no es numérico.
        "ref_metrica": _S, "valor_num": {"type": ["number", "null"]}, "escala": _S, "periodo": _S,
    })
    evidencia = _obj({"claim": _S, "source_url": _S, "source_date": _S,
                      "verification": {"type": "string", "enum": _VERIF}})
    escenario = _obj({"tesis": _S, "supuestos": {"type": "array", "items": _S},
                      "contraste_con_calculadoras": _S})
    catalizador = _obj({"descripcion": _S, "fecha_esperada": _S,
                        "tipo": {"type": "string", "enum": _CAT_TIPO}})
    red_flag = _obj({"tipo": _S, "severidad": {"type": "string", "enum": _SEV}, "cita": evidencia})
    vara_externa = _obj({
        "tipo": {"type": "string", "enum": ["hito_tercero", "economico", "competitivo"]},
        "metrica": _S, "umbral": _S, "comparador": _S, "fuente_medicion": _S,
        "accion_si_dispara": _S, "no_aplica": {"type": "boolean"}, "razon_no_aplica": _S,
    })
    falsador = _obj({"afirmacion": _S, "fecha_limite": _S, "que_lo_mataria": _S, "vara_externa": vara_externa,
                     # id ESTRUCTURADO estable (P1 doc 91 §8.ter): el harness lo usa como falsador_id (no el texto
                     # de `afirmacion`, que el PM reescribe). Sin él el falsador no cuenta como estructurado.
                     "id": {"type": ["string", "null"]},
                     # estructura (doc 85 F2): métrica + operador + umbral (o hito con fecha) → regla de salida.
                     # `operador` enum-constrainado + null: pre_revenue (funding gap) no mapea a un comparador → null
                     # (NO "" — pydantic rechaza el string vacío y se pierde el dossier entero; cazado en el piloto).
                     "metrica": _S,
                     "operador": {"type": ["string", "null"], "enum": ["<", "<=", ">", ">=", "==", "!=", None]},
                     "umbral": {"type": ["number", "null"]},
                     "periodo_objetivo": {"type": ["string", "null"],
                         "description": "el PERÍODO que evalúa el falsador (ej. '2027' para ventas FY2027). Sin esto "
                                        "se confirmaría hoy sobre el último dato (un año anterior). null = continuo "
                                        "(caja/liquidez: se evalúa sobre el valor actual)."},
                     "tipo": {"type": "string", "enum": ["DURO", "BLANDO"]},
                     "consecuencia": {"type": "string", "enum": ["SALIDA", "RECORTE_50", "REVISION"]}})
    # ficha de invertibilidad temporal (doc 70 D2) — el análisis de FUTURO
    invertibilidad = _obj({
        "riesgo_remanente": {"type": "string", "enum": ["cientifico", "ingenieria", "comercial", "escala"]},
        "next_value_inflection": _S, "months_to_inflection": {"type": ["integer", "null"]},
        "fundamental_impact_if_successful": _S, "independent_evidence": _S,
        "traccion_0_4": {"type": "integer"},
        "milestone_funding_coverage": _S, "stress_funding_gap": _S, "subsequent_capital_need": _S,
        "dilution_exposure": _S, "price_implied_requirements": _S, "dependencia_politica_publica": _S,
        "critical_unverified_assumption": _S, "test_de_atraso": _S,
        "analyst_classification": {"type": "string", "enum": ["core", "satelite", "especulativa", "watchlist"]},
    })
    # escenarios NUMÉRICOS del puente económico (doc 74 D1): el analista pone métrica/múltiplo/año/prob; el
    # bear debe ser "la tesis FALLA" (≈ caja remanente). Comparten horizonte (MOIC comparable).
    escenario_val = _obj({
        "nombre": {"type": "string", "enum": ["bull", "base", "bear"]},
        "metrica_terminal": {"type": "number"},
        "tipo_metrica": {"type": "string", "enum": ["revenue", "ebitda"]},
        "multiplo_salida": {"type": "number"},
        "margen_terminal_pct": {"type": ["number", "null"]},
        "anios": {"type": "integer"},
        "prob": {"type": "number"},
        "ancla_tasa_base": {"type": ["string", "null"]},   # D3: id de fila de tasas base, o "sin_muestra"
        # auditoría tanda 2: de dónde sale ESTA prob (tasa base + traslado al caso, o juicio + evidencia). null si
        # el memo no la fundamenta — no inventar.
        "justificacion_prob": {"type": ["string", "null"]},
        # cash bridge por escenario (doc 83 F1): fuentes y usos hasta el año terminal, en USD. 0 si no aplica.
        "fcf_cumulative": {"type": "number"},              # FCF acumulado a T (incluye CAPEX; negativo = quema).
                                                           # SOLO flujo futuro: ajustes del balance de hoy → ajustes_balance
        "new_equity_proceeds": {"type": "number"},         # caja neta por emisión primaria
        "new_equity_shares": {"type": "number"},           # acciones nuevas emitidas
        "new_debt": {"type": "number"}, "debt_repaid": {"type": "number"},
        "distributions": {"type": "number"},               # dividendos + recompras (caja)
        # tanda 3 (P0.2): la parte de distributions que son DIVIDENDOS (el puente se los acredita al accionista).
        "dividends": {"type": ["number", "null"]},
        "buyback_shares": {"type": "number"},              # acciones recompradas/retiradas (bajan el conteo)
        "dilucion_sbc": {"type": ["number", "null"]},      # dilución SBC del escenario (null → usa dilucion_esperada_pct)
        # IA1 23-12 (APLD): lo que se lleva un TERCERO del valor del escenario antes que el común (socio en un vehículo)
        "senior_claims": {"type": "number"},
        "valor_accion_memo": {"type": ["number", "null"],
            "description": "el valor por acción (equity terminal, SIN sumar dividendos cobrados — el puente los "
                           "descuenta como distribución) que calculaste para ESTE escenario. El harness lo compara "
                           "contra su puente; si el puente sale >5% MÁS OPTIMISTA marca la ficha. NO lo omitas."},
    })
    # inventario de instrumentos de capital (doc 83 F2): el analista provee términos + cita; el código resuelve.
    instrumento = _obj({
        "id": _S, "tipo": {"type": "string", "enum": ["convertible", "convertible_preferred", "warrant", "term_debt"]},
        "principal": {"type": "number"}, "conversion_price": {"type": ["number", "null"]},
        "potential_shares": {"type": "number"}, "en_deuda_xbrl": {"type": "boolean"},
        "liq_preference": {"type": "number"}, "strike": {"type": ["number", "null"]},
        "hedge_cap": {"type": ["number", "null"]}, "mandatory": {"type": "boolean"}, "cita": _S,
    })
    # auditoría tanda 2 (punto 1): ajustes del balance de HOY, fuera del FCF; el código los aplica una vez.
    ajuste_balance = _obj({
        "concepto": _S,
        "tipo": {"type": "string", "enum": ["caja_no_disponible", "caja_adicional", "activo_no_operativo",
                                            "pasivo_tipo_deuda"]},
        "monto_usd": {"type": "number"},                   # USD absolutos, POSITIVO (el signo lo da el tipo)
        "acciones": {"type": "number"},                    # acciones emitidas asociadas (caja_adicional por ATM), si no 0
        "fecha": {"type": ["string", "null"]}, "source_url": _S, "cited_text": _S,
        "ancla_memo": {"type": ["string", "null"]},        # frase TEXTUAL del memo que lo declara
    })
    # bloque económico ESTRUCTURADO (P1 doc 91 §7/§8) — el eje que el harness/sombra CONSUME (no extrae de narrativa).
    # El código PROPONE el arquetipo; el Analista lo CONFIRMA/override y emite la métrica obligatoria + los insumos de
    # banda. Todos nullable: donde el Analista no tiene el dato, emite null y el harness fail-closea (no inventa).
    underwriting = _obj({
        "arquetipo_propuesto": {"type": ["string", "null"]},            # informativo (lo pone el código)
        "arquetipo_confirmado": {"type": ["string", "null"], "enum": [*ARQUETIPOS, None]},
        "override_razon": {"type": ["string", "null"]},
        "metrica_obligatoria_nombre": {"type": ["string", "null"]},     # incremental_roic / normalized_owner_fcf_per_share
                                                                        # / stabilized_fcfe_per_share / funding_gap
        "metrica_obligatoria_bajo": {"type": ["number", "null"]},       # rango [bajo, alto] (se usa el extremo desfavorable)
        "metrica_obligatoria_alto": {"type": ["number", "null"]},
        # claves que consume calcular_banda por arquetipo (cobertura_ig_bajo · valor_mitad_ciclo_bajo/alto + precio ·
        # g_exigido + g_sost_bajo/alto · p_implicita_alto + p_razonada_bajo). Objeto libre de números.
        "banda_inputs": {"type": "object", "additionalProperties": {"type": "number"}},
        "precio_referencia": {"type": ["number", "null"]},              # precio al que escribió los insumos precio-dependientes
        "financing_gap": {"type": ["number", "null"]},                  # pre_revenue: capital hasta breakeven de caja
        "mid_cycle_metrica_usd": {"type": ["number", "null"],
            "description": "cíclicos: el nivel NORMALIZADO through-cycle en USD (EBITDA o revenue) que usás como "
                           "mid-cycle. OJO: debe estar ENTRE el promedio y el récord de la serie histórica — si lo "
                           "ponés por ENCIMA del récord ya no es normalización, es expansión (el harness lo marca)."},
        "mid_cycle_tipo": {"type": ["string", "null"], "enum": ["ebitda", "revenue", None]},
        "permanent_loss_mechanism": {"type": ["string", "null"]},
        "status": {"type": "string", "enum": ["COMPLETE", "INCOMPLETE", "UNKNOWN"]},
    })
    # variant perception (D5 doc 95 §5): dónde el análisis difiere del consenso. Sin cociente ni score.
    variant = _obj({"consenso_mercado": _S, "vista_propia": _S, "evidencia_que_resuelve": _S, "cuando": _S})
    # checkpoint a 12m (D4-B doc 98): proyección EXPLÍCITA → habilita calibración verdadera del Analista.
    checkpoint_12m = _obj({"tipo_metrica": _S, "valor": {"type": ["number", "null"]}, "period_end": _S})
    return _obj({
        "negocio_y_posicion": _S,
        "claims": {"type": "array", "items": claim},
        "tesis_claims_soporte": {"type": "array", "items": _S},
        "valuacion_que_exige_el_precio": _S,
        "bull": escenario, "bear": escenario,
        "catalizadores": {"type": "array", "items": catalizador},
        "red_flags": {"type": "array", "items": red_flag},
        "falsador": falsador,
        # re-audit doc 101 (IA1): conservar TODOS los falsadores del memo, no solo el principal. Mismo schema.
        "falsadores_secundarios": {"type": "array", "items": falsador,
            "description": "los OTROS falsadores que escribiste en el memo (el principal va en `falsador`). "
                           "Vacío si solo hay uno. NO los tires: cada uno es una condición que mataría la tesis."},
        "underwriting": underwriting,
        "variant": variant,
        "checkpoint_12m": checkpoint_12m,
        "invertibilidad": invertibilidad,
        "escenarios": {"type": "array", "items": escenario_val},
        "instrumentos": {"type": "array", "items": instrumento},
        "ajustes_balance": {"type": "array", "items": ajuste_balance},
        "factores_carga": {"type": "array", "items": _obj({   # F4: drivers comunes con intensidad
            "factor": _S, "intensidad": {"type": "number"}})},
        "caja_neta_terminal": {"type": ["number", "null"]},
        "dilucion_esperada_pct": {"type": ["number", "null"],
            # doc 101 (fino IA): unidad EXPLÍCITA en la extracción — FRACCIÓN, no porcentaje ni puntos. 0.35 = 35%,
            # 0.08 = 8%. NUNCA escribas 35 para 35% (el código lo coacciona /100, pero puede confundir 0.5% con 50%).
            "description": "dilución acumulada al terminal como FRACCIÓN (0.35 = 35%, 0.08 = 8%). NO en porcentaje. "
                "null = NO la cuantificaste (términos del convertible/emisión desconocidos) — NO pongas 0: 0 significa "
                "'no hay dilución', null significa 'no lo sé' (re-audit doc 101 IA1 6.3: la ficha marca el hueco)."},
        # 30-12 (IA1 H5 + IA2 H10/H12): la cola que el bull promedia y el historial de quien asigna el capital, en una
        # línea cada uno, para que lleguen a la vista del PM (en el memo quedaban en prosa).
        "desenlace_excepcional": {"type": ["string", "null"]},
        "historial_capital": {"type": ["string", "null"]},
        "conviccion_0_1": {"type": "number"},
    })


EMITIR_DOSSIER_TOOL = {
    "name": "emitir_dossier",
    "description": "Emití el dossier final de la empresa. Es tu única salida; llamala cuando terminaste de investigar.",
    # NO strict: con la ficha de invertibilidad el schema supera el límite de grammar de la API strict
    # ("compiled grammar too large", detectado en el smoke). La garantía de formato la da la validación
    # pydantic post-hoc (Dossier.model_validate → sin_dossier si no cumple), más robusta y sin límite de tamaño.
    "input_schema": _emitir_dossier_schema(),
}


@dataclass
class ResultadoAnalista:
    dossier: Dossier | None            # None si el modelo no emitió el dossier (tras el reintento)
    fuentes: list[str]                 # URLs que trajo web_search (procedencia del Verificador)
    meta: AgentMeta
    memo: str | None = None            # PENSAR→EXTRAER: el memo del Turno 1, SIEMPRE que haya salido — aunque la
    #   extracción (Turno 2) falle. Así NO se pierde el deep ya pagado (se re-extrae del memo). (IA1/IA2 P0.1)
    memo_incompleto: bool = False      # el Turno 1 se truncó / le falta COMPROMISOS → la ficha no es confiable
    citas: list[dict] = field(default_factory=list)   # P1.2: citas NATIVAS de web_search ({url, cited_text}) — el
    #   Verificador chequea que el cited_text de cada claim central sea LITERAL (no inventado/parafraseado).


def _render_pack(pack: DataPack) -> str:
    if not pack.puntos:
        return "(sin datos deterministas)"
    # muestra known_at (point-in-time) de cada dato → el Analista ve qué tan fresca es su evidencia (r3 #1b).
    # Incluye la NOTA de cada punto: ahí viven las explicaciones de los flags CONFLICTED, la serie histórica,
    # el detalle del EV y los overrides — contexto que el Analista necesita y que antes el render descartaba.
    lineas = [f"- {p.metric} = {p.value} {p.unit} [{p.kind.value}, {p.source.name}, known_at={p.known_at}]"
              + (f" — {p.note}" if getattr(p, "note", None) else "")
              for p in pack.puntos]
    # "último filing periódico": solo known_at de datos XBRL/filing — NO del mercado (Yahoo, known_at=hoy),
    # que contaminaría la fecha (mismo bug que se corrigió en el Verificador; r4 #3).
    knowns = [p.known_at for p in pack.puntos
              if p.known_at is not None and "xbrl" in (p.source.name or "").lower()]
    if knowns:
        lineas.append(f"(último filing periódico disponible: {max(knowns)})")
    # Barrido determinista de EVENTOS MATERIALES posteriores al último filing periódico (auditoría IA1+IA2): el
    # Analista DEBE citarlos o descartarlos explícitamente — no puede omitir una emisión / adquisición / guía / venta
    # que está en un 8-K/6-K/424B reciente. Sin esto se perdieron Ophir $650M, la emisión de BELFB, Enercon, etc.
    ev = getattr(pack, "eventos_recientes", None) or []
    if ev:
        lineas.append("\n⚠ EVENTOS MATERIALES DESDE EL ÚLTIMO FILING PERIÓDICO (8-K/6-K/424B/S-3) — citá o descartá "
                      "CADA UNO (emisiones, adquisiciones, deuda, recompras, guía en EX-99, management):")
        for e in ev[:20]:
            it = f" items {e['items']}" if e.get("items") else ""
            lineas.append(f"  · {e.get('tipo','?')} {e.get('fecha','?')}{it} — {e.get('url','')}")
    return "\n".join(lineas)


def _combinar_meta(m1: AgentMeta, m2: AgentMeta) -> AgentMeta:
    """Suma el costo/tokens de los dos turnos (investigar + extraer) para el ledger de presupuesto."""
    return AgentMeta(agent="analista", prompt_version=PROMPT_VERSION, model=m2.model or m1.model,
                     cost_usd=round(m1.cost_usd + m2.cost_usd, 6),
                     input_tokens=m1.input_tokens + m2.input_tokens,
                     output_tokens=m1.output_tokens + m2.output_tokens,
                     web_searches=m1.web_searches + m2.web_searches)


def _finalizar(payload, fuentes, meta, ticker: str) -> ResultadoAnalista:
    """Post-procesa el payload del Analista (clamps + normalización de escala + validación) → ResultadoAnalista.
    Compartido por `analizar` (full) y `actualizar` (delta) para que el delta herede las mismas garantías."""
    if payload is None:
        return ResultadoAnalista(dossier=None, fuentes=fuentes, meta=meta)
    payload["conviccion_0_1"] = max(0.0, min(1.0, float(payload.get("conviccion_0_1", 0.0))))
    # IA2 (doc 100/101): un valor FUERA de dominio en un campo que alimenta la valuación/caps (prob ∈[0,1],
    # traccion ∈[0,4]) es un ERROR DE ESCALA de la extracción que CAMBIA el significado — `prob=30` clampeado a 1.0
    # distorsiona la matemática de expectativas (futuro.py). Se RECHAZA el dossier, NO se clampea en silencio.
    # (conviccion es un insumo SOFT del Brier, no multiplica una decisión → se clampea; `anios` es un piso, no error.)
    escala: list[str] = []
    inv = payload.get("invertibilidad")
    if isinstance(inv, dict) and inv.get("traccion_0_4") is not None:
        try:
            if not (0 <= int(inv["traccion_0_4"]) <= 4):
                escala.append(f"traccion_0_4={inv['traccion_0_4']} fuera de [0,4]")
        except (TypeError, ValueError):
            escala.append(f"traccion_0_4={inv['traccion_0_4']!r} no es entero")
    for e in (payload.get("escenarios") or []):
        if isinstance(e, dict):
            if e.get("prob") is not None and not (-1e-6 <= float(e["prob"]) <= 1.0 + 1e-6):
                escala.append(f"prob={e['prob']} del escenario '{e.get('nombre')}' fuera de [0,1]")
            if e.get("anios") is not None:
                e["anios"] = max(1, int(e["anios"]))
    if escala:
        _log.warning("analista: ERROR DE ESCALA en %s (%s) → sin_dossier (no se clampea en silencio, doc 101)",
                     ticker, "; ".join(escala))
        return ResultadoAnalista(dossier=None, fuentes=fuentes, meta=meta)
    dsp = payload.get("dilucion_esperada_pct")                  # % → fracción (smoke 2026-11-03)
    if dsp is not None:
        payload["dilucion_esperada_pct"] = (float(dsp) / 100.0) if float(dsp) > 1.0 else float(dsp)
    # falsador.operador: el modelo a veces emite "" (p.ej. pre_revenue, sin comparador natural) → pydantic lo
    # rechaza (Literal) y se pierde el dossier ENTERO. Coerción defensiva "" → None (cazado en el piloto 2026-12-02).
    for fz in [payload.get("falsador"), *(payload.get("falsadores_secundarios") or [])]:
        if isinstance(fz, dict) and fz.get("operador") == "":
            fz["operador"] = None
    try:
        dossier = Dossier.model_validate({"meta": meta.model_dump(), "ticker": ticker.upper(), **payload})
    except Exception as e:  # noqa: BLE001 — dossier incompleto → sin_dossier, no crash
        _log.warning("analista: dossier inválido para %s (%s) → sin_dossier", ticker, e)
        return ResultadoAnalista(dossier=None, fuentes=fuentes, meta=meta)
    return ResultadoAnalista(dossier=dossier, fuentes=fuentes, meta=meta)


def _render_previo(d: Dossier) -> str:
    """Render COMPACTO del dossier previo para el delta-deep (no re-manda todo; lo esencial de la tesis)."""
    inv = d.invertibilidad
    esc = " · ".join(f"{e.nombre} {e.metrica_terminal:.2e}×{e.multiplo_salida}@{e.anios}a p={e.prob}"
                     for e in d.escenarios) or "(sin escenarios)"
    uw = d.underwriting
    if uw is not None:
        uw_str = (f"\nUnderwriting previo: arquetipo={uw.arquetipo_confirmado} · "
                  f"métrica={uw.metrica_obligatoria_nombre} [{uw.metrica_obligatoria_bajo}, {uw.metrica_obligatoria_alto}] · "
                  f"precio_ref={uw.precio_referencia} · banda_inputs={uw.banda_inputs} · status={uw.status}")
    else:
        uw_str = "\nUnderwriting previo: (ninguno — derivalo de cero)"
    return (f"Negocio/posición: {d.negocio_y_posicion}\n"
            f"Qué exige el precio: {d.valuacion_que_exige_el_precio}\n"
            f"Bull: {d.bull.tesis}\nBear: {d.bear.tesis}\n"
            f"Falsador: {d.falsador.afirmacion} (límite {d.falsador.fecha_limite})\n"
            f"Clasificación: {inv.analyst_classification if inv else '?'} · tracción "
            f"{inv.traccion_0_4 if inv else '?'}/4\nEscenarios: {esc}\nConvicción previa: {d.conviccion_0_1}"
            f"{uw_str}")


class Analista:
    def __init__(self, agente: Agente):
        self.ag = agente

    def analizar(self, ticker: str, *, data_pack: DataPack, contexto_cuello: str = "",
                 memo_macro: str = "", max_tokens: int = 64000) -> ResultadoAnalista:
        user = (
            f"Fecha de hoy: {date.today().isoformat()}\n"
            f"Empresa a analizar: {ticker}\n\n"
            f"=== DATA PACK (números deterministas, con procedencia) ===\n{_render_pack(data_pack)}\n\n"
            f"=== CONTEXTO DE SECTOR / CUELLO (si aplica) ===\n{contexto_cuello or '(sin contexto de mapa)'}\n\n"
            f"=== MEMO MACRO ===\n{memo_macro or '(sin memo macro)'}\n\n"
            f"=== TASAS BASE DISPONIBLES (punto de partida para tus probabilidades, no un techo; citá la id que "
            f"uses o 'sin_muestra') ===\n"
            f"{_tabla_tasas_base()}\n\n"
            f"Investigá con web_search y después llamá a emitir_dossier."
        )
        payload, fuentes, meta = self.ag.agentico(
            system=_PROMPT, user=user, tools=[WEB_SEARCH_TOOL, EMITIR_DOSSIER_TOOL],
            emisor="emitir_dossier", max_tokens=max_tokens,
        )
        return _finalizar(payload, fuentes, meta, ticker)

    def analizar_profundo(self, ticker: str, *, data_pack: DataPack, contexto_cuello: str = "",
                          memo_macro: str = "", max_tokens_memo: int = 64000,
                          max_tokens_extraccion: int = 64000) -> ResultadoAnalista:
        """doc 101 PENSAR→EXTRAER (camino v2, paralelo a `analizar`): Turno 1 investiga y escribe el MEMO en prosa
        (sin schema) → Turno 2 EXTRAE el dossier del memo (sin web). El memo queda en `dossier.memo`. Una
        truncación de la extracción NO pierde la investigación (el memo ya está) — arregla el bug de MKSI."""
        user_t1 = (
            f"Fecha de hoy: {date.today().isoformat()}\n"
            f"Empresa a analizar: {ticker}\n\n"
            f"=== DATA PACK (números deterministas, con procedencia) ===\n{_render_pack(data_pack)}\n\n"
            f"=== CONTEXTO DE SECTOR / CUELLO (si aplica) ===\n{contexto_cuello or '(sin contexto de mapa)'}\n\n"
            f"=== MEMO MACRO ===\n{memo_macro or '(sin memo macro)'}\n\n"
            f"=== TASAS BASE DISPONIBLES (punto de partida para tus probabilidades, no un techo; citá la id que "
            f"uses o 'sin_muestra') ===\n"
            f"{_tabla_tasas_base()}\n\n"
            f"=== REFERENCIA DE RENDIMIENTO DE BORJA (IPS; R1 23-12: es REFERENCIA, no un mínimo) ===\n"
            f"Las referencias por clase son core 12% · satélite 15% · especulativa/watchlist 20% (piso de la mesa 8%). "
            f"Sirven para que el PM compare: describí la distribución que ves y su retorno esperado, y contralo con "
            f"la referencia de la clase que asignás — sin ajustar tus escenarios para llegar (o no llegar) a ella y "
            f"sin inventar una referencia propia distinta en cada análisis.\n\n"
            f"Investigá con web_search y escribí el MEMO (secciones fijas + COMPROMISOS). NO hay tool de salida. "
            f"El memo es el ANÁLISIS FINAL: no vuelques notas internas de scratch/sanity (ej. chequeos de unidad "
            f"'EV in $B → shares in M') en el texto."
        )
        memo, fuentes, citas, memo_incompleto, meta1 = self.ag.investigar(
            system=_PROMPT_METODO, user=user_t1, tools=[WEB_SEARCH_TOOL], max_tokens=max_tokens_memo)
        if not memo:
            _log.warning("analista: Turno 1 sin memo para %s → sin_dossier", ticker)
            return ResultadoAnalista(dossier=None, fuentes=fuentes, meta=meta1)
        # P0.2 (IA1/IA2): un Turno 1 cortado (truncación/pausas agotadas) o SIN la sección COMPROMISOS no es una
        # investigación honesta → se marca; la ficha que salga no es confiable (COMPROMISOS va al final = lo 1º que se corta).
        if memo_incompleto or "COMPROMISO" not in memo.upper():
            memo_incompleto = True
            _log.warning("analista: Turno 1 de %s INCOMPLETO (truncado/sin COMPROMISOS) → ficha marcada no confiable", ticker)
        # IA1 6.1 (re-audit doc 101): persistir el memo a disco ACÁ, antes de extraer → el deep pagado no se pierde
        # aunque el Turno 2 falle del todo o el caller descarte el resultado (orquestador/drenar con dossier=None).
        _persistir_memo_turno1(ticker, memo, memo_incompleto)

        # Turno 2: extraer el dossier estructurado del MEMO (sin web; si trunca, el memo ya está salvado).
        # doc 101 nivel B: las CITAS nativas (url + cited_text) son la procedencia REAL → cada claim cita una URL
        # real con su texto. Sin esto el extractor fabrica un `browse-edgar?...` genérico (FAIL en ICHR, 2026-12-15).
        if citas:
            # no cortar en 40: las citas de la COLA del memo (COMPROMISOS, donde están los números clave) se
            # perdían (IA2). Cap generoso (80) para no reventar el contexto pero sin cortar un memo normal.
            fuentes_txt = "\n".join(f"- {c['url']}  «{c['cited_text']}»" for c in citas[:80])
            instr_url = "Para cada claim usá una CITA de arriba: su url en `source_url` y su texto en `cited_text`. "
        else:
            fuentes_txt = "\n".join(f"- {u}" for u in fuentes) if fuentes else "(la investigación no dejó URLs)"
            instr_url = "Para `source_url` usá SOLO una de las URLs de arriba. "
        user_t2 = (
            f"Empresa: {ticker}. Fecha de hoy: {date.today().isoformat()}\n\n"
            f"=== MEMO DE INVESTIGACIÓN (FUENTE DE VERDAD — no investigues ni agregues nada que no esté acá) ===\n"
            f"{memo}\n\n"
            f"=== CITAS / URLS DE LA INVESTIGACIÓN (la procedencia REAL) ===\n{fuentes_txt}\n\n"
            f"=== DATA PACK (para `ref_metrica`/contraste de los claims numéricos) ===\n{_render_pack(data_pack)}\n\n"
            f"Extraé el dossier del MEMO llamando a `emitir_dossier`. Cada campo tiene que reflejar lo que dice el "
            f"memo (no lo cambies). {instr_url}**NUNCA fabriques una URL** de búsqueda/índice (nada de "
            f"`cgi-bin`/`browse-edgar`/`/search`): no son documentos y el Verificador las rechaza. Si un claim no "
            f"tiene una cita/URL real que lo respalde, dejá `source_url` vacío. Si el memo dijo 'desconocido' para "
            f"un juicio, no inventes un número.\n"
            f"**CONCISIÓN (importante — el dossier es un ÍNDICE, el memo es la profundidad):** los campos de PROSA "
            f"(`negocio_y_posicion`, `valuacion_que_exige_el_precio`, `bull.tesis`, `bear.tesis`, los textos de "
            f"`invertibilidad`) van en **2-4 frases** cada uno — NO copies párrafos enteros del memo (el PM lo lee "
            f"aparte). Emití solo los claims MÁS materiales (máx ~8, los que sostienen la tesis central), no todos. "
            f"Un dossier compacto evita que la emisión se trunque."
        )
        def _extraer():
            return self.ag.agentico(system=_PROMPT, user=user_t2, tools=[EMITIR_DOSSIER_TOOL],
                                    emisor="emitir_dossier", max_tokens=max_tokens_extraccion,
                                    model=EXTRACCION_MODEL)
        payload, _f2, meta2 = _extraer()
        if payload is None:                     # P0.1: REINTENTO de la extracción (el memo ya está → barato, no re-investiga)
            _log.info("analista: Turno 2 de %s no emitió → reintento de extracción sobre el mismo memo", ticker)
            payload, _f2b, meta2b = _extraer()
            meta2 = _combinar_meta(meta2, meta2b)
        meta = _combinar_meta(meta1, meta2)
        # P0.1 (IA1/IA2): el memo SIEMPRE viaja en el resultado — aunque la extracción falle no se pierde el deep
        # pagado (se re-extrae del memo persistido). Antes se devolvía dossier=None y el memo se descartaba (el log
        # mentía diciendo que "no se perdió").
        if payload is None:
            _log.warning("analista: Turno 2 de %s sin emisión tras reintento → sin dossier, PERO el memo se devuelve "
                         "para re-extraer (deep NO perdido)", ticker)
            return ResultadoAnalista(dossier=None, fuentes=fuentes, meta=meta, memo=memo, memo_incompleto=memo_incompleto)
        res = _finalizar(payload, fuentes, meta, ticker)
        res.memo = memo
        res.memo_incompleto = memo_incompleto
        res.citas = citas or []            # P1.2: las citas nativas viajan al Verificador para el chequeo literal
        if res.dossier is not None:
            res.dossier.memo = memo
            res.dossier.memo_incompleto = memo_incompleto   # P0.3: persiste la bandera al cache → ficha
        return res

    def actualizar(self, ticker: str, dossier_previo: Dossier, *, data_pack: DataPack,
                   evento_resumen: str = "", contexto_cuello: str = "", memo_macro: str = "",
                   max_tokens: int = 64000) -> ResultadoAnalista:
        """DELTA-DEEP (doc 76): re-análisis BARATO sobre la tesis previa + lo nuevo. Menos web (2 vs 6): no
        re-investiga desde cero, solo valida el evento/los números nuevos y ACTUALIZA lo que cambió. Emite el
        dossier COMPLETO y actualizado (mismo schema → el Verificador/PM lo tratan igual)."""
        user = (
            f"Fecha de hoy: {date.today().isoformat()}\n"
            f"Empresa: {ticker} — ACTUALIZACIÓN (delta) de un dossier previo, NO análisis desde cero.\n\n"
            f"=== TU DOSSIER PREVIO ===\n{_render_previo(dossier_previo)}\n\n"
            f"=== QUÉ CAMBIÓ (evento/filings nuevos desde ese dossier) ===\n{evento_resumen or '(sin resumen)'}\n\n"
            f"=== DATA PACK ACTUALIZADO (números deterministas) ===\n{_render_pack(data_pack)}\n\n"
            f"=== CONTEXTO DE SECTOR / CUELLO (si aplica) ===\n{contexto_cuello or '(sin contexto)'}\n\n"
            f"=== MEMO MACRO ===\n{memo_macro or '(sin memo)'}\n\n"
            f"=== TASAS BASE (punto de partida para tus probabilidades, no un techo) ===\n{_tabla_tasas_base()}\n\n"
            f"Verificá SOLO lo nuevo con web_search (pocas búsquedas) y volvé a emitir el dossier COMPLETO "
            f"con lo que cambió actualizado y lo que sigue válido conservado. Si el evento ROMPE la tesis, "
            f"decílo en bull/bear/falsador.\n"
            f"MARCO SECTORIAL (si el dossier previo es LEGACY): si `negocio_y_posicion` previo NO trae el análisis "
            f"de posición en el sector/cadena de valor (captura de valor, ventaja/durabilidad, respuesta de la "
            f"oferta, qué paga el mercado sobre ganancias normalizadas, recorrido de reinversión, evidencia "
            f"cuantitativa de posición con su fecha/fuente), COMPLETALO ahora — no conserves el párrafo viejo tal cual.\n"
            f"BLOQUE `underwriting` (obligatorio también en el delta): CONSERVÁ el arquetipo y la métrica "
            f"obligatoria del underwriting previo salvo que un hecho nuevo los cambie (si cambian, poné "
            f"`override_razon`). REFRESCÁ `precio_referencia` y los `banda_inputs` dependientes del precio con el "
            f"precio/números ACTUALES del data pack. Nunca lo dejes vacío: si no hay previo, derivá el bloque de cero.\n"
            f"Llamá a emitir_dossier."
        )
        payload, fuentes, meta = self.ag.agentico(
            system=_PROMPT, user=user, tools=[DELTA_WEB_SEARCH_TOOL, EMITIR_DOSSIER_TOOL],
            emisor="emitir_dossier", max_tokens=max_tokens,
        )
        return _finalizar(payload, fuentes, meta, ticker)
