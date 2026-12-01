"""Hook EN VIVO de la sombra P1 (doc 91 §8.ter, decisión gated del operador 2026-12-01).

Por cada decisión REAL del comité, corre la pasada P1 en SOMBRA (`evaluar_sombra`) y la registra append-only en
`data/shadow_p1.jsonl`. **NO toca la autoridad ni el resultado de la decisión real** — solo observa y anota qué habría
decidido P1, si cambiaría la propuesta del PM, y qué campos económicos faltaron. Es la pieza que convierte el sistema
terminado en algo que PRODUCE EVIDENCIA (el norte del doc 91: el próximo salto viene de datos, no de más diseño).

Honesto por diseño: con lo que el sistema sabe HOY (acción + verif + peso + sector + presencia de falsador estructurado)
la mayoría de los campos económicos estructurados FALTAN (los emite el Analista — harness real, gated aparte) → P1
fail-closed BLOQUEA/DIFIERE. Eso es lo correcto y queda registrado en `missing_fields`. A medida que el bloque
`underwriting` del Analista fluya, la sombra se enriquece sola.

Seguridad: el hook es BEST-EFFORT — si el logger falla, la decisión real NUNCA se afecta (se reporta, no se traga en
silencio). Gated por el flag de IPS `hook_sombra_p1` (default OFF para no ensuciar tests; ON en el ips.yaml real).
"""
from __future__ import annotations

import logging

log = logging.getLogger(__name__)

# El PM habla en comprar/vender/recortar/aumentar/mantener/caja; la sombra en abrir/aumentar/reducir/salir/mantener.
_ACCION_PM_A_SOMBRA = {
    "comprar": "abrir", "aumentar": "aumentar", "vender": "salir",
    "recortar": "reducir", "caja": "salir", "mantener": "mantener",
}


def _d_de_accion(a, *, verif, ctx, falsador_estructurado: bool) -> dict:
    """Arma el dict que consume `evaluar_sombra` con lo que el sistema REALMENTE sabe. Los campos económicos
    estructurados (banda_in, arquetipo_confirmado, tier_declarado, métrica, falsador_id/sobre_metrica) los emite el
    Analista (gated) → acá faltan → fail-closed. NO se inventan."""
    sig: dict = {}
    if ctx is not None and getattr(ctx, "sector", None):
        sig["sector"] = ctx.sector                      # alcanza para PROPONER arquetipo (cíclica/infra/…)
    return {
        "accion": _ACCION_PM_A_SOMBRA.get((getattr(a, "accion", "") or "").lower(), getattr(a, "accion", None)),
        "motivo": "discrecional",
        "verif": verif,
        "peso_objetivo": getattr(a, "peso_objetivo", None),
        "sig": sig,
        "falsador_estructurado": bool(falsador_estructurado),
    }


def construir_records_sombra(decision, *, verifs, contexto, fals_dossier, cfg, ciclo: str,
                             ips_version: str = "p1-v1") -> list[dict]:
    """Por cada acción del PM arma el registro de sombra (veredicto P1 + si cambiaría la decisión). Puro salvo la
    lectura de cfg. NO escribe."""
    from backend.agentes.evaluar_sombra import evaluar_sombra
    from backend.agentes.shadow_log import construir_shadow_decision
    verifs = verifs or {}
    contexto = contexto or {}
    fals_dossier = fals_dossier or {}
    out: list[dict] = []
    for a in getattr(decision, "acciones", []) or []:
        tk = a.ticker.upper()
        d = _d_de_accion(a, verif=verifs.get(tk), ctx=contexto.get(tk),
                         falsador_estructurado=bool(fals_dossier.get(tk)))
        veredicto = evaluar_sombra(d, cfg=cfg)
        out.append(construir_shadow_decision(
            ciclo=ciclo, ticker=tk, accion_pm=d["accion"], veredicto=veredicto,
            dossier_ref=getattr(a, "dossier_hash", None), peso_propuesto=getattr(a, "peso_objetivo", None),
            ips_version=ips_version))
    return out


def registrar_sombra_de_decision(decision, *, verifs, contexto, fals_dossier, cfg, ciclo: str, path=None) -> int:
    """HOOK en vivo. Corre la sombra P1 de la decisión y la registra append-only. Devuelve cuántos registros escribió.
    BEST-EFFORT: cualquier fallo se loguea y devuelve 0 — la decisión real NO se afecta."""
    from backend.agentes.shadow_log import registrar_corrida
    try:
        records = construir_records_sombra(decision, verifs=verifs, contexto=contexto,
                                           fals_dossier=fals_dossier, cfg=cfg, ciclo=ciclo)
        if not records:
            return 0
        return registrar_corrida(records, path=path)
    except Exception as e:  # noqa: BLE001 — el logger NUNCA debe romper la decisión real
        log.warning("hook sombra P1 no registró (la decisión real NO se afecta): %s: %s", type(e).__name__, e)
        return 0
