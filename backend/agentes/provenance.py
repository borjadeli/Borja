"""Trazabilidad de datos — el contrato del data pack (Capa A, v2 doc 51 §3A).

Adaptado de `src/qa/provenance.py` del Sistema-Quant. Todo número relevante es un `DataPoint` con
fuente, fecha, unidad y una *clase epistemológica* explícita (`DataKind`):

- ORIGINAL: dato tal como lo publica la fuente (10-K, press release, precio de mercado).
- DERIVED: cálculo determinista sobre originales (owner-FCF, dilución, g_D...). Guarda sus insumos.
- ESTIMATE: supuesto o proyección. Guarda quién lo estimó.
- INTERPRETATION: juicio de un agente LLM o del analista. NUNCA se mezcla con los anteriores.

`known_at` = fecha en que el dato estuvo disponible públicamente (p.ej. fecha de filing). Es la clave
anti look-ahead: una decisión en t solo puede usar datapoints con known_at <= t.
"""
from __future__ import annotations

import math
from datetime import date, datetime, timezone
from enum import Enum

from pydantic import BaseModel, Field, field_validator


class DataKind(str, Enum):
    ORIGINAL = "original"
    DERIVED = "derived"
    ESTIMATE = "estimate"
    INTERPRETATION = "interpretation"


class Verification(str, Enum):
    """Grado de verificación de un hecho cualitativo."""
    CONFIRMED_FILING = "confirmed_by_filing"   # documento regulatorio (hecho verificado)
    COMPANY_STATEMENT = "company_statement"     # press release / earnings call (NO es hecho verificado)
    MEDIA_REPORT = "media_report"               # prensa / research de terceros
    SEARCH_SUMMARY = "search_summary"           # resumen de buscador, no el documento primario
    ANALYST_PRIOR = "analyst_prior"             # conocimiento previo NO verificado acá
    HYPOTHESIS = "hypothesis"                   # inferencia, requiere confirmación
    SYNTHETIC = "synthetic_test_data"           # dataset de prueba, jamás para decisiones


class Source(BaseModel):
    name: str
    url: str | None = None
    document_type: str | None = None            # 10-K, 10-Q, 8-K, press_release, api, transcript...
    published_at: date | None = None
    retrieved_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class DataPoint(BaseModel):
    """Un número con procedencia completa. La unidad del data pack que reciben los agentes."""
    entity: str                                 # ticker / company_id / bottleneck_id
    metric: str                                 # revenue, owner_fcf, dilucion_24m, runway, g_D...
    value: float | None
    unit: str = "USD"                           # USD, USD_millones, shares, pct, ratio, dias...
    currency: str | None = "USD"
    # monto en la MONEDA DE ORIGEN (extranjeras): el `value` en USD depende del FX del día; el hash del pack usa ESTE
    # → el dossier de una extranjera en EUR/KRW/HKD no se invalida a diario por el tipo de cambio (bug 2026-12-21).
    valor_local: float | None = None
    period_end: date | None = None
    period_type: str | None = None              # FY, Q, TTM, instant, spot
    fiscal_label: str | None = None             # "FY2025", "Q2 2026"
    kind: DataKind = DataKind.ORIGINAL
    # NO default a CONFIRMED_FILING (auditoría P1): marcaba datos de mercado/Yahoo como "confirmados por
    # filing". None = no aseverado (p.ej. un dato de mercado, que no es un hecho cualitativo de un filing);
    # los hechos cualitativos DEBEN setear su grado explícitamente.
    verification: Verification | None = None
    source: Source
    known_at: date | None = None                # disponibilidad pública (point-in-time)
    inputs: list[str] = Field(default_factory=list)       # métricas insumo (legible, para DERIVED)
    input_refs: list[str] = Field(default_factory=list)   # ids/accn de los hechos insumo (linaje, P1)
    stalest_input_at: date | None = None         # known_at del insumo MÁS VIEJO (antigüedad del derivado)
    estado: str | None = None                    # COMPUTED | MISSING | STALE | CONFLICTED | NOT_APPLICABLE
    author: str | None = None                   # agente / persona (ESTIMATE / INTERPRETATION)
    xbrl_tag: str | None = None                  # concepto XBRL que GANÓ (reconciliación estructurada, doc 101 P1.1):
    #   evita que consumidores (EV/deuda) tengan que parsear el string de `note` para saber qué tag se usó.
    note: str | None = None

    @classmethod
    def derivado(cls, entity: str, metric: str, value: float | None, *, unit: str, formula_id: str,
                 insumos: list["DataPoint"], estado: str = "COMPUTED", note: str | None = None) -> "DataPoint":
        """Construye un DataPoint DERIVED con el contrato de linaje de P1 (doc 59): `known_at = max(insumos)`
        (NO el más viejo — eso es look-ahead), `stalest_input_at = min(insumos)`, refs de insumo, estado."""
        conocidos = [p.known_at for p in insumos if p.known_at is not None]
        return cls(
            entity=entity, metric=metric, value=value, unit=unit, kind=DataKind.DERIVED, verification=None,
            source=Source(name=formula_id, document_type="calculadora"),
            known_at=max(conocidos) if conocidos else None,
            stalest_input_at=min(conocidos) if conocidos else None,
            inputs=[p.metric for p in insumos],
            input_refs=[(p.note or p.metric) for p in insumos],
            estado=estado, note=note)

    @field_validator("value")
    @classmethod
    def _finito(cls, v: float | None) -> float | None:
        if v is not None and (math.isnan(v) or math.isinf(v)):
            raise ValueError("value debe ser finito (no NaN/inf)")
        return v


class DataPack(BaseModel):
    """El paquete de datos de una empresa que recibe el Analista — solo inputs, nunca veredicto."""
    ticker: str
    as_of: date
    puntos: list[DataPoint] = Field(default_factory=list)
    # Barrido determinista de EVENTOS MATERIALES posteriores al último filing periódico (8-K/6-K/424B/S-3):
    # cada dict = {tipo, fecha, items, url}. El Analista debe CITARLOS o DESCARTARLOS (auditoría IA1+IA2 2026-12-17:
    # omitió Ophir $650M, la emisión de BELFB, la compra de Enercon, la guía Q4 — todo en filings recientes).
    eventos_recientes: list[dict] = Field(default_factory=list)

    def visible_en(self, t: date) -> list[DataPoint]:
        """Anti look-ahead: solo los datapoints conocidos públicamente al tiempo t."""
        return [p for p in self.puntos if p.known_at is None or p.known_at <= t]
