"""Narrativa por decisión (Parte C §10, doc 93) — el resumen en PROSA de cada decisión material del PM, estilo
diario de inversión ("AI Finance Labs"). Es la ENTRADA DEL DIARIO renderizada: la MISMA data de la Capa 1
(`RegistroDecision`/`RegistroCartera` del ledger de decisiones), sin inventar nada.

Para TRANSPARENCIA/AUDITORÍA (dashboard + export) — NO entra al contexto de decisión del PM (ese es el packet;
mostrarle su propia prosa sería anclaje). Puro y testeable: no toca DB ni red.
"""
from __future__ import annotations

_ACCION_VERBO = {
    "comprar": "Compré", "aumentar": "Aumenté", "recortar": "Recorté",
    "vender": "Vendí", "mantener": "Mantuve", "caja": "Dejé en caja",
}


def _pct(x: float | None) -> str:
    return f"{x*100:.0f}%" if isinstance(x, (int, float)) else "—"


def narrativa_decision(reg) -> str:
    """Prosa de UNA decisión (`RegistroDecision`). Secciones (doc 93 §10): TL;DR · por qué · ancla de
    valuación · qué me haría estar equivocado (falsador con fecha) · convicción. Solo campos presentes."""
    verbo = _ACCION_VERBO.get(reg.accion, reg.accion.capitalize())
    L = [f"**{reg.ticker} — {verbo} ({_pct(reg.peso_resultante)}, convicción {_pct(reg.conviccion_0_1)})**"]
    if reg.peso_objetivo and abs(reg.peso_resultante - reg.peso_objetivo) > 1e-4:
        L.append(f"_(el gate del IPS recortó {_pct(reg.peso_objetivo)}→{_pct(reg.peso_resultante)})_")
    if reg.tesis:
        L.append(f"Tesis: {reg.tesis}")
    # ancla de valuación: lo que el analista asigna vs lo que el precio exige (doc 74 D1)
    if reg.prob_bull is not None or reg.prob_bull_implicita is not None:
        linea = f"Valuación: el analista asigna P(bull)={_pct(reg.prob_bull)}"
        if reg.prob_bull_implicita is not None:
            comp = ("el precio YA exige más que eso → caro" if (reg.prob_bull or 0) < reg.prob_bull_implicita
                    else "el precio exige menos → hay margen")
            linea += f"; el precio exige {_pct(reg.prob_bull_implicita)} ({comp})"
        L.append(linea + ".")
    if reg.fuera_de_zona and reg.justificacion_zona:
        L.append(f"Entré FUERA de zona de compra (zona {reg.zona_al_entrar}): {reg.justificacion_zona}")
    if reg.falsador_afirmacion:
        test = f" (próximo test: {reg.falsador_fecha_limite})" if reg.falsador_fecha_limite else ""
        L.append(f"Qué me haría estar equivocado: {reg.falsador_afirmacion}{test}")
    if reg.objeciones_auditor:
        obj = "; ".join(f"{o.tipo} ({o.severidad})" for o in reg.objeciones_auditor)
        L.append(f"El Auditor objetó: {obj}.")
    if not reg.ejecutada:
        L.append("_(intención registrada; el gate/Auditor la frenó este ciclo.)_")
    return "\n".join(L)


def narrativa_cartera(regc, decisiones: list | None = None) -> str:
    """Prosa de la decisión a nivel SESIÓN/CARTERA (`RegistroCartera`): TL;DR de qué entró/salió, el porqué del
    timing y la caja (la caja se justifica IGUAL que una empresa). El contrafáctual de rotación (doc 93 §10):
    qué salió vs qué entró. `decisiones`: los `RegistroDecision` del ciclo (para el detalle por nombre)."""
    previa, desea = regc.cartera_previa or {}, regc.cartera_autorizada or {}
    entraron = sorted(t for t in desea if desea.get(t, 0) > previa.get(t, 0) + 1e-4)
    salieron = sorted(t for t in previa if desea.get(t, 0) < previa.get(t, 0) - 1e-4)
    cab = "Operé" if regc.operar_ahora else "NO operé (me quedé como estaba)"
    L = [f"### Ciclo {regc.ciclo} — {cab}"]
    if entraron:
        L.append("Entré/aumenté: " + ", ".join(entraron) + ".")
    if salieron:
        L.append("Recorté/salí: " + ", ".join(salieron) + ".")
    if regc.razon_timing:
        L.append(f"Timing y caja ({_pct(regc.caja_previa)}→{_pct(regc.caja_final)}): {regc.razon_timing}")
    if regc.deeps_pedidos:
        L.append("Pedí profundizar: " + ", ".join(regc.deeps_pedidos) + ".")
    for reg in (decisiones or []):
        L.append("")
        L.append(narrativa_decision(reg))
    return "\n".join(L)
