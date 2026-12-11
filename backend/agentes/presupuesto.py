"""Ledger de presupuesto en USD (v2 Fase 3, doc 54 §4.6) — el freno duro del comité.

Diseño convergido (IA2): `task_budget` NO es tope → el control vive acá, en el orquestador.
- **sobre semanal** (~$9 de los $40/mes) con **reserva 20-25% para eventos** (el trabajo agendado solo
  puede usar el resto; los eventos pueden tocar la reserva).
- **reserva de peor-caso ANTES de cada llamada** (output×max_tokens + web×$0.01 + input estimado), se
  libera la diferencia al confirmar con el costo real. Así un loop largo no se pasa del límite.
- **escalera de degradación** por nivel consumido: 70% restringido (baja max_uses, solo posiciones/eventos),
  90% solo reutilización, 100% corte.
"""
from __future__ import annotations

import logging
from dataclasses import dataclass
from datetime import date, datetime, timezone

_plog = logging.getLogger("agentes.presupuesto")


def peor_caso_usd(model: str, *, max_tokens: int, max_uses: int, input_estimado: int) -> float:
    """Costo de peor caso de una llamada (para reservar antes de ejecutar)."""
    from backend.agentes.base import PRECIOS   # lazy: evita el ciclo base↔presupuesto (el gate vive acá)
    p = PRECIOS.get(model) or PRECIOS["claude-opus-5-5"]
    return round(input_estimado / 1e6 * p["input"]
                 + max_tokens / 1e6 * p["output"]
                 + max_uses * 0.01, 6)


@dataclass
class LedgerPresupuesto:
    sobre_semanal: float                 # ritmo agendado de la corrida (ej. presupuesto_mes / semanas restantes)
    reserva_eventos_pct: float = 0.22     # 20-25% reservado para eventos tardíos
    gastado: float = 0.0                  # costo real confirmado
    reservado: float = 0.0                # peor-caso de llamadas en vuelo
    tope_evento_usd: float | None = None  # tope para EVENTOS (ej. todo lo que queda del mes); None = sobre
    modo_forzado: str | None = None       # si está, modo() lo devuelve (fail-closed → "solo_reuso")

    def _tope(self, para_evento: bool) -> float:
        # el trabajo AGENDADO accede a (1 - reserva) del sobre; los EVENTOS pueden tocar `tope_evento_usd`
        # (todo el resto del mes) o el sobre completo si no se fijó.
        if para_evento:
            return self.tope_evento_usd if self.tope_evento_usd is not None else self.sobre_semanal
        return self.sobre_semanal * (1 - self.reserva_eventos_pct)

    def disponible(self, *, para_evento: bool = False) -> float:
        return round(self._tope(para_evento) - self.gastado - self.reservado, 6)

    def nivel(self) -> float:
        """Fracción del sobre consumida (gastado + reservado). 0..1+."""
        return (self.gastado + self.reservado) / self.sobre_semanal if self.sobre_semanal > 0 else 1.0

    def modo(self) -> str:
        if self.modo_forzado:
            return self.modo_forzado
        n = self.nivel()
        if n >= 1.0:
            return "corte"          # 100%: no más llamadas
        if n >= 0.9:
            return "solo_reuso"     # 90%: solo dossiers reutilizados
        if n >= 0.7:
            return "restringido"    # 70%: baja max_uses, solo posiciones/eventos
        return "normal"

    def reservar(self, peor_caso: float, *, para_evento: bool = False) -> bool:
        """Autoriza una llamada reservando su peor-caso. False si no hay margen (no reserva)."""
        if peor_caso <= self.disponible(para_evento=para_evento):
            self.reservado += peor_caso
            return True
        return False

    def confirmar(self, peor_caso: float, real: float) -> None:
        """Libera la reserva de peor-caso y contabiliza el costo REAL."""
        self.reservado = max(0.0, round(self.reservado - peor_caso, 6))
        self.gastado = round(self.gastado + real, 6)


# --------------------------------------------------------------------------- presupuesto MENSUAL persistente

def gastado_mes_usd(hoy: date | None = None, *, session=None) -> float | None:
    """Gasto LLM acumulado en el MES CALENDARIO de `hoy`, leído de `llm_calls` (persistente, TODOS los
    agentes). Devuelve **None si NO se pudo leer** (sin DB / error) → el caller aplica fail-closed
    (auditoría r2 4c). 0.0 = se leyó y no hay gasto. `session` inyectable para tests."""
    hoy = hoy or date.today()
    inicio = datetime(hoy.year, hoy.month, 1)
    try:
        from sqlalchemy import func

        from backend.models import LLMCall

        def _q(s) -> float:
            return float(s.query(func.coalesce(func.sum(LLMCall.cost_usd), 0.0))
                         .filter(LLMCall.timestamp >= inicio).scalar() or 0.0)

        if session is not None:
            return _q(session)
        from backend.database import session_scope
        with session_scope() as s:
            return _q(s)
    except Exception as e:  # noqa: BLE001 — no se pudo leer el gasto → fail-closed en el caller
        _plog.warning("no pude leer el gasto del mes (fail-closed): %s", e)
        return None


# ───────────────────────── TOPE GLOBAL DURO del mes (triangulación núcleo, P0 presupuesto) ─────────────────────────
# El sobre semanal (ledger_mensual) + el capeo del drenaje (disponible_para_cola) ya controlan el RITMO; esto es el
# BACKSTOP que ningún canal puede pasar: Triage/PM/Auditor/re-evals/loops agénticos también cuentan. Un gasto cuyo
# registro en llm_calls FALLÓ se acumula en memoria (`_GASTO_NO_PERSISTIDO`) para que igual cuente contra el tope.
_GASTO_NO_PERSISTIDO: float = 0.0
_GASTO_NP_MES: str = ""              # mes (YYYY-MM) del acumulador — review IA2: se resetea al cambiar de mes

# Agentes de DECISIÓN (review IA2 #4): el tope global frena el RESEARCH nuevo pero NO las decisiones — si no, al llegar
# al tope el comité se muere a mitad de mes (triage/PM/auditor abortan) y no hay ninguna decisión hasta fin de mes. Los
# decisores acceden hasta el tope COMPLETO; el research se corta antes (tope − reserva). El triage es casi gratis y gatea
# todo → va acá (respaldo).
_AGENTES_DECISION = {"triage", "pm", "auditor", "juicio_pm", "pm_loop", "pm_gather"}


def _reserva_decision() -> float:
    try:
        from backend.agentes.ips import IPS
        return float(IPS.cargar().cfg.get("reserva_decision_usd", 15.0))
    except Exception:  # noqa: BLE001
        return 15.0


def _mes_actual() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m")


def registrar_gasto_no_persistido(usd: float) -> None:
    """Un costo que NO se pudo escribir en llm_calls (fail-silent) igual debe contar contra el tope global. Se resetea
    al cambiar de mes (review IA2: si no, el acumulador del proceso del scheduler arrastraba el gasto de meses previos)."""
    global _GASTO_NO_PERSISTIDO, _GASTO_NP_MES
    m = _mes_actual()
    if m != _GASTO_NP_MES:
        _GASTO_NO_PERSISTIDO = 0.0
        _GASTO_NP_MES = m
    _GASTO_NO_PERSISTIDO += max(0.0, float(usd or 0.0))


class PresupuestoAgotado(RuntimeError):
    """Se alcanzó el TOPE GLOBAL del mes — no se autoriza una nueva llamada LLM (backstop del presupuesto)."""


_CAP_MES_CACHE: float | None = None


def cap_mes() -> float | None:
    """Tope mensual del IPS, cacheado. None si NUNCA se pudo leer (review IA1 #4.4: NO asumir $100 — un fallback
    permisivo podría autorizar hasta $100 cuando el operador configuró $40). El caller trata None como fail-closed."""
    global _CAP_MES_CACHE
    if _CAP_MES_CACHE is None:
        try:
            from backend.agentes.ips import IPS
            _CAP_MES_CACHE = float(IPS.cargar().cfg.get("presupuesto_usd_mes", 100.0))
        except Exception:  # noqa: BLE001 — no se pudo leer → None (fail-closed en el gate), no un default permisivo
            return None
    return _CAP_MES_CACHE


def verificar_tope_o_abortar(agente: str = "llm") -> None:
    """BACKSTOP global (chokepoint ÚNICO, review IA1 #4.5): antes de CUALQUIER llamada LLM real (Agente Y las funciones
    legacy de services/llm.py), si el mes alcanzó el tope EFECTIVO del agente → PresupuestoAgotado. Fail-closed: cap None
    o gasto None → aborta. El RESEARCH se corta en (tope − reserva); los agentes de DECISIÓN acceden al tope completo
    (review IA2 #4: el comité no debe morir a mitad de mes)."""
    from datetime import date
    c = cap_mes()
    if c is None:
        raise PresupuestoAgotado(f"{agente}: no se pudo leer el tope del mes — fail-closed, no se autoriza la llamada")
    efectivo = c if (agente or "").lower() in _AGENTES_DECISION else max(0.0, c - _reserva_decision())
    if not hay_margen_mes(cap_mes=efectivo, gastado_mes=gastado_mes_usd(date.today())):
        tipo = "decisión" if (agente or "").lower() in _AGENTES_DECISION else "research"
        raise PresupuestoAgotado(f"{agente}: tope {tipo} del mes alcanzado (${efectivo:.0f} de ${c:.0f}) — "
                                 f"no se autoriza la llamada")


def hay_margen_mes(*, cap_mes: float, gastado_mes: float | None, no_persistido: float | None = None) -> bool:
    """¿Queda margen bajo el TOPE GLOBAL del mes? FAIL-CLOSED (IA): si no se pudo leer el gasto (None) → NO hay margen
    (ante imposibilidad de determinar el presupuesto, no se gasta). `no_persistido` = gasto de registros fallidos."""
    if gastado_mes is None:
        return False
    np = _GASTO_NO_PERSISTIDO if no_persistido is None else no_persistido
    return (gastado_mes + np) < cap_mes


def disponible_para_cola(*, gastado_mes: float | None, tope_mes: float, reserva_comite: float,
                         tope_diario: float) -> float:
    """F3 (2ª IA): cuánto puede gastar el drenaje diario de la cola SIN romper el tope mensual ni el colchón del comité
    semanal. = min(tope_diario, max(0, tope_mes − gastado − reserva_comite)). Si no se pudo leer el gasto (None) →
    FAIL-CLOSED: devuelve 0 (review IA2 #4: no arriesgar el mes con el tope diario completo sin saber cuánto se gastó)."""
    if gastado_mes is None:
        return 0.0
    restante = max(0.0, tope_mes - gastado_mes - reserva_comite)
    return min(tope_diario, restante)


def _semanas_restantes_mes(hoy: date) -> int:
    """Semanas (calendario, ≥1) que quedan en el mes de `hoy`, contando la actual."""
    import calendar
    ultimo = calendar.monthrange(hoy.year, hoy.month)[1]
    dias_restantes = ultimo - hoy.day + 1
    return max(1, -(-dias_restantes // 7))        # ceil(dias/7)


def ledger_mensual(presupuesto_usd_mes: float, hoy: date | None = None, *,
                   reserva_eventos_pct: float = 0.22, session=None) -> LedgerPresupuesto:
    """Ledger de ESTA corrida con tope MENSUAL persistente + RITMO SEMANAL (auditoría r2 4a/4c):
    - `gastado del mes` se lee de `llm_calls` (persistente, todos los agentes). Si NO se puede leer →
      **fail-closed**: sobre 0 + modo `solo_reuso` (no se gasta, solo reutilización).
    - el sobre AGENDADO de la corrida = min(restante del mes, presupuesto_mes / semanas restantes del mes);
      los EVENTOS pueden tocar todo el restante del mes (`tope_evento_usd`)."""
    hoy = hoy or date.today()
    gastado = gastado_mes_usd(hoy, session=session)
    if gastado is None:
        return LedgerPresupuesto(sobre_semanal=0.0, reserva_eventos_pct=reserva_eventos_pct,
                                 modo_forzado="solo_reuso")
    restante = max(0.0, round(presupuesto_usd_mes - gastado, 6))
    ritmo = round(min(restante, presupuesto_usd_mes / _semanas_restantes_mes(hoy)), 6)
    return LedgerPresupuesto(sobre_semanal=ritmo, reserva_eventos_pct=reserva_eventos_pct,
                             tope_evento_usd=restante)


def ledger_bootstrap(presupuesto_bootstrap_usd: float, *, reserva_eventos_pct: float = 0.0) -> LedgerPresupuesto:
    """Ledger para la primera pasada del universo (bootstrap): tope PROPIO, separado del mensual
    (auditoría r2 4b; `presupuesto_bootstrap_usd` vive en ips.yaml)."""
    return LedgerPresupuesto(sobre_semanal=max(0.0, presupuesto_bootstrap_usd),
                             reserva_eventos_pct=reserva_eventos_pct)


# --------------------------------------------------------------------------- escalera MENSUAL por categorías

# Categorías de trabajo del embudo, de más a menos prioritaria (doc 64 §A5).
CATEGORIAS = ("red_flag_posicion", "posicion_con_evento", "novedad_material", "cobertura", "bootstrap",
              "reanalisis_sin_novedades")


def categorias_habilitadas(gastado_mes: float, tope_mes: float) -> set[str]:
    """Qué categorías de gasto están habilitadas según el nivel del sobre MENSUAL (doc 64 §A5):
    <70% todo · 70-90% se cortan bootstrap+cobertura+reanálisis · 90-100% solo posiciones con evento +
    red flags · ≥100% solo red flag en posición (con override manual). Arrastre: es sobre el MES, no semanal."""
    nivel = (gastado_mes / tope_mes) if tope_mes > 0 else 1.0
    if nivel >= 1.0:
        return {"red_flag_posicion"}
    if nivel >= 0.90:
        return {"red_flag_posicion", "posicion_con_evento"}
    if nivel >= 0.70:
        return {"red_flag_posicion", "posicion_con_evento", "novedad_material"}
    return set(CATEGORIAS)
