"""D3 (doc 74) — tabla curada de TASAS BASE que el sistema POSEE (determinismo trae el dato).

Problema que resuelve: el "<10% de comparables logró esto" aparecía sin cohorte ni fuente, y pedirle una cita
al LLM invita al LAVADO DE CITAS (citar el Base Rate Book para lo que no dice — peor que "juicio sin muestra"
porque parece fundado). Solución: una tabla acotada, con fuente y cohorte, de la que el Analista ELIGE una
fila para anclar la probabilidad del escenario bull. Si ninguna aplica → "sin_muestra" (juicio explícito).

Conexión con D1 (el control de calibración): si la P(bull) del analista supera 2x la tasa base de su ancla,
el Verificador baja a REVIEW. Así D3 deja de ser nota al pie y calibra D1.

Valores ORIENTATIVOS (orden de magnitud + fuente); varias filas son computables del propio universo (TODO).
NO son verdad estadística fina — son el contraste anti-optimismo.
"""
from __future__ import annotations

from dataclasses import dataclass

_MAUBOUSSIN = "Mauboussin & Callahan, 'The Base Rate Book' (2016)"
_FLYVBJERG = "Flyvbjerg, 'How Big Things Get Done' (2023)"
_CLINICO = "BIO/Informa/QLS, clinical development success rates"


@dataclass(frozen=True)
class TasaBase:
    id: str
    descripcion: str
    fuente: str
    tasa: float            # fracción histórica (0-1) de la cohorte que logró el resultado
    nota: str = ""         # cohorte / período / limitaciones (survivorship, selección)
    verificada: bool = False   # r5 item 1: True solo cuando se verificó contra la fuente (tabla/página).
    cita: str = ""             # referencia exacta (tabla/página) — se completa al verificar


# NOTA (r5 item 1): ninguna fila está `verificada` todavía → por ahora TODAS son "juicio del operador". Desde el 23-12
# ninguna fila gatea, verificada o no (la tasa base es un punto de partida, no un techo). El operador o una IA externa verifica cada una contra la fuente (tabla/página),
# completa `cita` y pone `verificada=True`. Las filas "propio universo (a computar)" se sacaron hasta que se
# computen de verdad desde el universo. Los valores son ORIENTATIVOS (orden de magnitud).
_FILAS: tuple[TasaBase, ...] = (
    # Persistencia de crecimiento (Mauboussin/Callahan): decae fuerte con el umbral y el horizonte.
    TasaBase("gr_sales_20_3y", "Sostener ≥20% CAGR de ventas por 3 años", _MAUBOUSSIN, 0.22),
    TasaBase("gr_sales_20_5y", "Sostener ≥20% CAGR de ventas por 5 años", _MAUBOUSSIN, 0.12),
    TasaBase("gr_sales_30_5y", "Sostener ≥30% CAGR de ventas por 5 años", _MAUBOUSSIN, 0.06),
    TasaBase("gr_sales_40_5y", "Sostener ≥40% CAGR de ventas por 5 años", _MAUBOUSSIN, 0.03),
    TasaBase("gr_sales_50_5y", "Sostener ≥50% CAGR de ventas por 5 años", _MAUBOUSSIN, 0.015,
             "cola extrema"),
    TasaBase("margin_expand_5y", "Expansión de margen operativo sostenida 5 años (domina la reversión)",
             _MAUBOUSSIN, 0.20),
    TasaBase("tech_leader_captura", "El líder tecnológico de una ola captura el valor económico de la ola",
             _MAUBOUSSIN, 0.25, "crecimiento del sector ≠ captura por una empresa"),
    # Megaproyectos (Flyvbjerg): sobrecostos y atrasos; nuclear en la PEOR cola.
    TasaBase("mega_ontime_onbudget", "Megaproyecto de infraestructura on-time Y on-budget", _FLYVBJERG, 0.085,
             "8,5% cumple tiempo+presupuesto; solo ~0,5% también cumple beneficios"),
    TasaBase("mega_nuclear", "Central nuclear sin sobrecosto/atraso mayor", _FLYVBJERG, 0.05,
             "nuclear en la peor cola; sobrecosto medio alto"),
    TasaBase("mega_proc_minerales", "Planta de procesamiento de minerales en tiempo y presupuesto",
             _FLYVBJERG, 0.15, "alta tasa de atrasos en procesamiento"),
    # Biotech.
    TasaBase("drug_ph1_approval", "Fármaco en Fase 1 llega a aprobación regulatoria", _CLINICO, 0.08,
             "~7.9% de éxito acumulado Fase 1→aprobación"),
)

_TABLA = {f.id: f for f in _FILAS}
SIN_MUESTRA = "sin_muestra"


def filas() -> list[TasaBase]:
    return list(_FILAS)


def tasa_base(id: str | None) -> TasaBase | None:
    return _TABLA.get(id) if id else None


def render_tabla() -> str:
    """Para inyectar en el prompt del Analista: las filas disponibles (id — descripción (tasa) [fuente])."""
    lineas = [f"- {f.id}: {f.descripcion} (~{f.tasa:.0%}) [{f.fuente.split(',')[0]}]" for f in _FILAS]
    return "\n".join(lineas) + f"\n- {SIN_MUESTRA}: ninguna fila aplica (juicio del analista, sin cohorte)"


def ancla_desconocida(ancla_id: str | None) -> str | None:
    """PROCEDENCIA de la tasa base (no es una regla sobre la probabilidad): un `ancla_tasa_base` que no existe en la
    tabla es una cita inventada → motivo de REVIEW. Sin ancla o `sin_muestra` → None (es juicio declarado, válido).
    El tope "P(bull) ≤ 2× la tasa base" (D3, doc 74 / r5) SE SACÓ el 23-12 (IA1+IA2, tanda 4 + consulta forward-looking):
    la tasa base es un punto de partida, no un techo; el Analista explica el traslado y el PM juzga."""
    if not ancla_id or ancla_id == SIN_MUESTRA or ancla_id in _TABLA:
        return None
    return f"ancla de tasa base desconocida (inventada): '{ancla_id}'"
