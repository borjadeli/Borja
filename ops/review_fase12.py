"""Paquete de triangulación del CÓDIGO NUEVO (Fase 1 bugs de correctitud + Fase 2 monitoreo de eventos).

Para las MISMAS IAs que triangularon el núcleo (doc: triangulacion-nucleo-2026-11-30) → ya tienen el contexto de QUÉ
se debía construir; acá revisan CÓMO quedó implementado. Concatena la orientación + la mecánica de cada fix + el código
de los módulos nuevos/tocados. $0.

  .venv/bin/python -m ops.review_fase12
"""
from __future__ import annotations

from pathlib import Path

_REPO = Path(__file__).resolve().parent.parent
_OUT = _REPO / "data" / "corridas" / "review_fase12.md"

# Código a revisar, agrupado por bloque. Orden de lectura.
_BLOQUES = {
    "Fase 1 — candado inequívoco (P0 del Principio 2)": [
        "backend/agentes/runner_semanal.py",            # P0-B: persistir ficha antes del PM/gate
        "backend/agentes/ficha_store.py",               # P0-candado-1: sin acciones → datos_conflicted
        "backend/agentes/orquestador_decision.py",      # P0-gate-2: verifs en el re-gate
    ],
    "Fase 1 — nada desaparece (P0 del Principio 1)": [
        "backend/agentes/embudo.py",                    # P0-A: doble corte + invariante
        "backend/agentes/poller.py",                    # F1/F2/F4/F5 + revalidación priorizada + cobertura
    ],
    "Fase 1 — presupuesto global duro (P0 del Principio 3)": [
        "backend/agentes/base.py",                      # _gate_presupuesto backstop en cada llamada LLM
        "backend/agentes/presupuesto.py",               # hay_margen_mes (fail-closed) + disponible_para_cola
    ],
    "Fase 1 — visibilidad del PM": [
        "backend/agentes/packet_pm.py",                 # banca/radar con tesis+bear+edad; shortlist con datos crudos
        "backend/agentes/radar_store.py",               # el PM diario carga el radar persistido
        "backend/agentes/oportunidad.py",               # FilaScore con datos crudos + carril de exploración
    ],
    "Fase 2 — monitoreo de eventos (la capa NUEVA)": [
        "backend/agentes/evento_ledger.py",             # cola persistente de eventos (nada se olvida)
        "backend/agentes/evaluador_eventos.py",         # capa web que evalúa los leads (material/consecuencia)
        "backend/agentes/gate_contexto.py",             # el '¿por qué cayó?' — cierra el candado
    ],
    "Fase 2 — cableado en vivo (el orquestador)": [
        "ops/ciclo_diario.py",                          # dónde se enganchan ledger + evaluador + gate de contexto
    ],
}

_PREGUNTAS = """\
## Qué queremos de ustedes (revisión de IMPLEMENTACIÓN, no de concepto)

Ya triangulamos QUÉ construir (núcleo: universo/monitoreo/priorización/info del PM, los 3 principios). Acá revisen
**cómo quedó el código** — con el mismo escepticismo con que cazaron, en rondas anteriores, que fixes míos (F1/F2,
el rework fail-open) estaban MAL. Lean el código (es la fuente de verdad), no asuman.

**Respondan concreto, con file:line:**
1. **¿Los fixes de correctitud están BIEN implementados?** En particular:
   - P0-B: ¿la ficha se persiste efectivamente ANTES de que el gate consulte el candado? (runner_semanal._persistir_fichas + el orden en correr()).
   - P0-candado-1: sin acciones → datos_conflicted → ¿el candado (comprable_por_ticker/admisible_duro) la excluye de verdad?
   - P0-A: el doble corte — ¿queda UNA sola selección? ¿el invariante del embudo es correcto? ¿la banca sin re-deep es visible igual?
   - Presupuesto: ¿el backstop (base._gate_presupuesto) es realmente un tope global duro? ¿fail-closed bien? ¿algún camino de llamada LLM que lo saltee?
2. **La capa NUEVA de eventos (Fase 2):** ¿evento_ledger + evaluador + gate_contexto están bien? ¿El dedup del ledger es correcto?
   ¿El drenaje prioriza bien? ¿El gate de contexto cierra el candado en el caso correcto? ¿Hay loops / fugas de presupuesto?
3. **El cableado en vivo (ciclo_diario):** ¿los bloques nuevos tienen las variables en scope? ¿son best-effort de verdad
   (no tumban el ciclo)? ¿algún orden de ejecución mal (ej. evaluar antes de persistir)?
4. **¿Rompe algo?** Regresiones, efectos no deseados, suposiciones frágiles.

**NO re-discutan el diseño** (ya triangulado). Foco en bugs de implementación — lo que costaría plata/un ciclo si sale en vivo.
Suite: 1269 tests verdes; verificación en seco ($0) OK. Pero los tests no ejercitan la orquestación viva con red+LLM.
"""


def main() -> int:
    L: list[str] = []
    L.append("# BORJA — Triangulación del CÓDIGO de Fase 1 (correctitud) + Fase 2 (monitoreo de eventos)\n")
    L.append("> Para las mismas IAs que triangularon el núcleo. Ya saben QUÉ se debía construir; revisen CÓMO quedó.\n")
    L.append(_PREGUNTAS)
    for bloque, archivos in _BLOQUES.items():
        L.append(f"\n\n{'='*100}\n# {bloque}\n{'='*100}")
        for rel in archivos:
            p = _REPO / rel
            L.append(f"\n\n### FILE: {rel}\n")
            if p.exists():
                lang = "python" if rel.endswith(".py") else "text"
                L.append(f"```{lang}\n{p.read_text(encoding='utf-8')}\n```")
            else:
                L.append("_(no encontrado)_")
    md = "\n".join(L)
    _OUT.parent.mkdir(parents=True, exist_ok=True)
    _OUT.write_text(md, encoding="utf-8")
    print(f"paquete escrito: {_OUT} ({len(md):,} chars ≈ {len(md)//4:,} tokens aprox)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
