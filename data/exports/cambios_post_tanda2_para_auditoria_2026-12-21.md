# Cambios hechos después de la auditoría tanda 2 — para revisar junto con la tanda 3

Fecha: 2026-12-21 · rama `destete-v2-fase3` · commits 24db96c → 4a40f77 (locales).

## A revisar con atención: cambios que mueven NÚMEROS que ve el PM

1. **Conteo de acciones por clase desde la portada** (inline XBRL del último 10-Q/10-K, suma de
   `dei:EntityCommonStockSharesOutstanding` por clase).
   OSCR 310,69M (A 275,51M + B 35,18M) · HIMS 234,41M (A 226,03M + V 8,38M) · IREN 424,36M.
   Guardas: descarta contextos de otra entidad; no suma dos veces el total sin dimensión.
   *Pregunta:* ¿la suma de clases es el conteo económico correcto en todos los casos? (Up-C, clases sin derecho
   económico).

2. **Deuda que el pack no veía.**
   - HIMS: convertibles como toda la deuda LP → deuda 0 → $1.367,4M; EV $2,47B → $3,83B.
   - LMND: deuda con General Catalyst tageada con DebtInstrumentAxis (companyfacts la descarta) → 0 → $231,6M.
   - Regla: primero un total sin dimensión; si solo hay facts dimensionales, la suma mayor, marcada "PUEDE SER
     PARCIAL"; nunca baja una deuda total previa; un valor igual no cambia nada.
   - Cambia el hash del pack en 12 de 77 nombres (APLD, CRWV, GLXY, HIMS, LMND, MU, NRG, NVMI, S, SMCI, TMDX, WULF).
   *Pregunta:* ¿la heurística de dimensionales puede contar deuda de más o de menos en algún caso típico?

3. **Avisos (no entran a la deuda ni al hash):** pasivos en tags propios (HIMS $733,8M de adquisiciones/earn-outs),
   compromisos fuera de balance (IREN $18,9B de capex), liquidez regulada por SIC (OSCR, LMND).

4. **Caja del holding de aseguradoras** (10-K, estados del registrante solo): OSCR caja $335,9M / deuda $430,1M al
   2025-12-31. Ancla, todavía NO entra al puente (el dossier de OSCR ya resta el float dentro de `fcf_cumulative`).

5. **Convertibles por modalidad** (físico vs principal en efectivo, capped call) + convergencia del resolver.

## Información nueva para el PM y el Auditor (no cambia números ni autoridad)

6. Traza en el ledger de toda decisión (hash, veredicto, estado de la ficha), también con fichas no VIGENTES; el
   Auditor ve la convicción del PM y la del Analista.
7. NOVEDADES POSTERIORES AL DEEP: filings y titulares publicados después del corte (ERO: 6-K + Tucumã).
8. La CAJA en números: rendimiento del T-bill (^IRX) + costo de oportunidad contra la canasta desde que la caja es
   material + falsador de caja del código de una condición (>5 pp). Al 21-12: canasta −6,86% vs caja +0,55% desde el
   04-11.

## Bug encontrado y corregido

9. Los 10 deeps del goteo (ICHR, MKSI, LMND, BELFB, HROW, OSCR, ERO, SHMD, HIMS, IREN) le llegaban al PM marcados
   "contexto sectorial LEGACY / metodología anterior" por una etiqueta de versión mal puesta en la plantilla.
   *Pregunta:* en las decisiones de las tandas 1 y 2, ¿ven señales de que el PM descontó esos análisis por esa marca?

## Pendiente (no hecho)

Puntos 1 y 4 (ajustes de balance fuera de `fcf_cumulative` y ancla de P(bear): tocan la salida del Analista),
7 (aviso para reconsiderar nombres vendidos), 8 (extranjeras ifrs-full / 6-K), 10 (test de anclaje).
