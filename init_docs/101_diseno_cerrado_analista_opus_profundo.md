# Doc 101 — Diseño cerrado: Analista = Opus profundo (patrón PENSAR→EXTRAER)

> Fecha: 2026-12-15. Estado: **PROPUESTA para acuerdo** (regla del operador: nada de código sin esquema cerrado).
> Origen: dos auditorías externas (doc 100 §7/§8) + la medición repetida (docs 49/82/86) de que **un Opus+web
> profundo iguala o supera al comité en el análisis de un nombre**. Decisión del operador (2026-12-15): el Analista
> debe ser un Opus profundo; **el diferencial de BORJA es el PM** (ya configurado), no el análisis.

## 0. Tesis

Dejar de construir un Analista a medida que intente pensar mejor que Opus — no puede, está medido. El Analista
pasa a ser **un Opus profundo** (web + thinking extendido, con el prompt de rigor de ③). El edge vive en lo que
Opus-solo NO da: el **PM** (construcción de cartera, disciplina IPS, caja justificada, memoria viva, falsadores,
continuidad) + el **scaffold** (datos point-in-time, monitoreo por eventos, ledger, dashboard). **El PM no se toca.**

## 1. El problema del Analista actual

`analista.py` es Opus+web, PERO fuerza la estructura **por adelantado**: el tool `emitir_dossier` (strict, ~40
campos). Opus gasta presupuesto de razonamiento llenando casilleros en vez de pensar — por eso las consultas
sueltas a Opus (sin esa camisa) leen mejor. La estructura-como-jaula degrada el razonamiento.

## 2. La decisión: PENSAR → EXTRAER (misma llamada)

Invertir el orden dentro de la MISMA llamada de Opus:
1. **PENSAR** — Opus hace el análisis profundo en **prosa libre** (su mejor razonamiento), guiado por el prompt
   de rigor ③ (funding por flujo, normalización honesta, puente reproducible drivers→EBITDA→FCF→valor/acción,
   escenarios calibrados, comparables). Web + thinking extendido, presupuesto de búsqueda más amplio que hoy.
2. **EXTRAER** — al final, un tool emite los campos estructurados **a partir de ese análisis ya escrito**. Lo hace
   el MISMO Opus (no un modelo chico): la estructura queda *río abajo* del razonamiento, no como jaula.

**Por qué los campos cargan BIEN** (la objeción clave del operador):
- La extracción la hace el mismo Opus que razonó → calidad de carga = calidad de su razonamiento (que mejora con
  prosa libre). No es un extractor tonto.
- ③ obliga a que los números aparezcan EN la prosa (el puente reproducible) → la extracción los **levanta**, no
  los inventa. Si un número decisivo no está en la prosa, el campo queda INCOMPLETE (fail-closed honesto), no
  inventado.

## 3. Garantía por tipo de campo (qué nos protege de una carga mala)

| Tipo de campo | Ejemplos | Qué garantiza que esté bien |
|---|---|---|
| **Factual point-in-time** | caja, deuda, revenue, acciones | Verificador: contraste XBRL → una carga que contradice el filing da FAIL. *Acá el determinismo gana su sueldo: verifica fidelidad de la extracción.* |
| **Escala / formato / banda** | USD absolutos, banda bull≥base≥bear | Guards ya construidos (P0.1 escala; R3 banda monótona). |
| **De juicio** | métrica terminal, múltiplos, prob, clasificación, falsador | No son "correctos/incorrectos" — son la vista del analista. "Bien cargado" = FIEL a la prosa; el mismo Opus no se contradice. Se spot-checkea en el gate de fidelidad (§5). |

## 4. Qué queda, qué se retira

- **QUEDA intacto:** el **PM** (`pm.py`, prompt + schema), el scaffold (data_pack point-in-time, poller/event
  monitor, ledger fiel, dashboard), y el **Verificador como capa de INTEGRIDAD de datos** (procedencia/XBRL/
  overrides/stale/flags de supervivencia) — NO como crítico del análisis.
- **Se retira/achica:** la camisa estructurada up-front del Analista (el strict tool de ~40 campos pasa a tool
  de extracción post-razonamiento); el framing de "comité que supera a Opus"; **delta-deep a revisar** (si
  confiamos en un deep fresco en los nombres que importan, el delta que arrastra tesis vieja con menos web
  —IA1 P0.4— deja de tener sentido).
- **② se replantea:** si se quiere contraste adversarial, lo honesto es un **segundo Opus independiente**
  (red-team), literalmente lo que hacen IA1/IA2 — NO un verificador determinista del razonamiento. Pero **solo
  si se mide que agrega** sobre el PM; no se agrega por reflejo. Fuera del alcance de este doc.

## 4bis. El PM bajo la nueva modalidad (ajustes mínimos, NO rewrite)

El PM consume la salida del Analista, así que hay que considerarlo — pero el cambio es acotado:

- **Mecánicamente NO se rompe.** El paso EXTRAER preserva la FORMA de los campos que el PM ya consume
  (escenarios→zonas/puente, `invertibilidad`→caps de clase, falsador, red flags). El schema y la lógica de
  sizing del PM no cambian. Su prompt tampoco en lo estructural.
- **Cambio real #1 — el PM debe VER la prosa del análisis profundo (packet/render, no prompt).** Hoy
  `_render_dossiers` comprime el dossier a one-liners (tesis bull/bear en una línea). El valor de un Opus
  profundo está en su RAZONAMIENTO completo; si el PM solo ve los one-liners + los números extraídos, tiramos
  lo mejor. → el Dossier debe cargar el **texto del análisis** y el packet surfacearlo al PM. Es cambio de
  packet, no del juicio del PM.
- **Cambio real #2 — el PM pasa a ser el ESCÉPTICO principal (1-2 líneas de prompt).** Sin Bear y con el
  Verificador reducido a integridad de DATOS, nadie aguas arriba ataca el RAZONAMIENTO del análisis salvo el
  PM y el Auditor. El prompt del PM ya dice que PASS/REVIEW no certifica las cifras comparativas; reforzar:
  *"el análisis es UNA opinión profunda de un solo analista; los HECHOS están verificados, el JUICIO no —
  cuestionalo activamente (dónde podría estar equivocado), no lo selles."* No es rewrite; es afinar el rol.
- **NO cambia:** IPS, caps, mesa de asignación, memoria viva, falsadores del PM, caja justificada, el Auditor.

## 5. ★ Gate de fidelidad (el candado — no se adopta sin esto)

El patrón PENSAR→EXTRAER **no se da por bueno hasta MEDIR** que los campos cargan fiel. Experimento, sobre
**ICHR + MKSI** (los casos de la auditoría, con números correctos conocidos — doc 100 §8):
1. Correr el Analista nuevo (deep → extraer) sobre ambos.
2. Comparar los campos extraídos contra: (a) los **números correctos** (XBRL / checklist de la auditoría) y
   (b) la **prosa** que Opus escribió (¿el campo refleja lo que razonó?).
3. **Criterio de adopción:** factuales dentro de tolerancia vs XBRL; de juicio fieles a la prosa; sin campos
   inventados (lo no fundamentado queda INCOMPLETE). Si falla → ajustar (menos campos obligatorios, o un loop
   de verificación de extracción) ANTES de adoptar. **No apostamos, medimos.**

Este gate se solapa con la "prueba real" del doc 100 §8 (misma corrida sirve para las dos cosas: medir calidad
del análisis Y fidelidad de la extracción).

## 6. Pasos de implementación (tras acuerdo + gate verde)

1. `analista.py`: separar PENSAR (prosa libre, web ampliado, thinking) de EXTRAER (tool al final de la misma
   llamada). Mantener el prompt ③. El tool de extracción emite el Dossier estructurado que ya consume el PM.
2. Correr el gate de fidelidad (§5) sobre ICHR/MKSI. Ajustar si hace falta.
3. Revisar delta-deep (probablemente retirar para los nombres que deciden; mantener para refresco barato por
   evento si se justifica).
4. Dejar el Verificador como integridad (ya está); no construir ② salvo medición posterior.

## 7. Riesgos / abiertos

- **Fidelidad de la extracción de campos de JUICIO** — el riesgo central; lo cubre el gate §5. Si Opus escribe
  un gran análisis pero no "pinea" un número terminal, la extracción debe dejar INCOMPLETE, no inventar.
- **Costo** — un deep con web ampliado + thinking es más caro por nombre que el Analista actual; se acota con el
  presupuesto + triage (deep solo en los nombres que deciden, no en todo el universo).
- **Un solo Opus = un solo punto de vista** — sin Bear/red-team, se pierde el contraste adversarial. Decisión:
  el PM + el Auditor ya cuestionan; si se mide que falta, el red-team es un 2º Opus (§4), no determinismo.
