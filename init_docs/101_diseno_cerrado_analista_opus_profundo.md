# Doc 101 (v3) — Analista = Opus profundo (PENSAR→EXTRAER)

> Fecha: 2026-12-15. Estado: **APROBADO por DOS re-auditorías externas convergentes (IA1 + IA2). Para sign-off
> del operador.** v1 propuesta → v2 incorpora IA1 → v3 incorpora IA2 (con hallazgos de código concretos).
> Premisa cerrada (no se rediscute): un Opus+web profundo iguala/supera al comité en el análisis de un nombre.
> El diferencial de BORJA es el **PM** + el **scaffold**, no el análisis.
>
> **Principio rector:** la estructura debe representar fielmente el razonamiento, NUNCA completarlo
> artificialmente. El Analista investiga y estima · el determinismo verifica hechos y calcula consecuencias ·
> el PM ejerce el juicio económico y asigna capital · el Auditor cuestiona la decisión.

## 0. Tesis
El Analista pasa a ser **un Opus profundo** (web + thinking, prompt de rigor ③). El edge vive en el **PM**
(cartera + disciplina + continuidad) y el scaffold (datos point-in-time, monitoreo por eventos, ledger,
dashboard). **El PM no se reescribe.**

## 1. Qué encajona hoy al Analista (corrección de IA2)
NO es el orden ni el `strict` (el tool `emitir_dossier` ya se llama al final y ya NO es strict). Encajonan:
(a) el **manual de ~40 campos de 300 líneas en el `system`** durante TODA la investigación, y (b) la prosa
viviendo **dentro de strings del JSON** (`negocio_y_posicion`, `bull.tesis`). Si cambiás el orden pero el manual
sigue en el system, Opus investiga para llenar casilleros. Detalles verificados: `base.agentico()` devuelve el
payload del tool + fuentes + meta, NO la prosa; en Opus 5.5 el campo de thinking llega vacío. → implementar esto
es **cambiar el contrato de salida**, no el prompt.

## 2. PENSAR → EXTRAER en dos turnos, con ANCLAS
- **Turno 1 — investigar y escribir.** El `system` lleva **solo el MÉTODO** (rigor ③, marco sectorial, análisis
  del futuro), SIN el manual de campos. Salida = **memo en texto visible** con secciones fijas, que cierra con
  una sección corta **"Compromisos"** en prosa: los ~10 juicios que el sistema consume (escenarios, falsador con
  métrica/umbral/fecha, clasificación, arquetipo + métrica obligatoria, factores). No es jaula: es el resumen que
  cualquier analista escribe después de pensar.
- **Persistir el MEMO** como artefacto principal, versionado por hash, con las **citas nativas de web_search**
  (url + cited_text generados por la API — hoy el `cited_text` lo escribe el propio modelo dentro del JSON, o sea
  que el Verificador contrasta contra algo que escribió el mismo modelo).
- **Turno 2 — extraer**, mismo hilo (mecanismo del "empujón" de `agentico`, contexto de caché). El manual de
  campos va en ESTE mensaje. **Regla de ANCLA:** cada campo de juicio lleva una **cita textual corta del memo**;
  sin ancla → el campo va `null`. Fidelidad checkeable POR CÓDIGO: la cita aparece *tal cual* en el memo y el
  número (escala normalizada) figura en esa cita.
- **Árbitro memo-only:** un extractor en contexto NUEVO que solo ve memo + citas + data pack (fidelidad
  garantizada por construcción). Como mínimo en el gate: si la extracción en-hilo y la memo-only difieren en un
  campo, ese campo no sale de la prosa.

Ventajas: reintentar la extracción sin re-pagar el deep · reprocesar memos viejos cuando cambia el schema (pasó
en docs 83/85/91/95/98) · medir calidad analítica vs de extracción por separado · una truncación del JSON no
pierde la investigación. A probar en el spike: mantener las tools iguales en los 2 turnos (no perder caché); **no
se puede forzar una tool en Opus 5.5** (`tool_choice` forzado → 400) → que no emita antes de tiempo depende del prompt.

## 3. Fidelidad de la extracción (objeción central de ambas IAs)
Se RETRACTA "el mismo Opus no se contradice": el mismo modelo NO garantiza fidelidad semántica. Modos de falla
(JSON válido, números razonables, banda monótona, sin contradicción XBRL — y aun así cambian la decisión):
condicional→incondicional · múltiplo de un escenario→todos · prob inventada · "core si se financia"→"core hoy" ·
**inversión de polaridad del falsador** · "no requiere capital si llega a breakeven"→"no requiere capital" ·
cambio de base del múltiplo (el 4,3x de ICHR) · horizonte 2029→2027.

### 3.1 El schema OBLIGA a inventar (hallazgo de IA2 — cambia mi §3.1 de v2)
`metrica_terminal`, `multiplo_salida`, `prob`, `anios`, `analyst_classification`, `riesgo_remanente`,
`traccion_0_4`, `falsador.tipo/consecuencia`, `conviccion_0_1` son **required y NO aceptan null**. El "INCOMPLETE
honesto" solo existe en `underwriting`. → **hay que hacer NULLABLES los campos de juicio** (no solo metadata): sin
ancla en el memo, el campo es `null`, no un valor inventado. 4 estados: explicit / derivable / no_aplica / desconocido.

### 3.2 Correcciones silenciosas → RECHAZAR, no ajustar
`_finalizar` clampea `prob:30→1.0`; `dilucion 0.5` (pensado 0,5%) se lee 50%. Un error de extracción termina en
un número plausible. Estos casos deben **rechazar el dossier**, no ajustar el valor.

### 3.3 Chequeos baratos en el Verificador-integridad (campo vs memo = integridad, igual que campo vs XBRL)
- **Ancla:** la cita existe en el memo y contiene el número.
- **Falsador el día que nace:** evaluarlo contra el data pack; si ya está disparado o el umbral está a >10x del
  valor actual → error de extracción (polaridad/escala). Un extractor NO convierte un riesgo cualitativo en
  falsador DURO con consecuencia operativa por inferencia.
- **Clasificación:** `clasificacion.py` ya calcula un techo por hechos → chequear la clasificación extraída.
- **Coherencia entre campos** (no solo banda monótona de R3): bear sobre los peores años reales (ICHR), core con
  tracción 1, `checkpoint_12m` que no cuadra con el base.
- **Error CON SIGNO:** el sesgo pro-tesis es chico pero sistemático; un spot-check de 2 nombres no lo ve.

## 4. Contraste adversarial sin Bear
El Bear ya no corre (doc 87, nadie leía su salida). Tres funciones y quién las cubre:

| Función | PM | Auditor |
|---|---|---|
| Cuestionar la lógica económica | Sí | Parcial |
| Cuestionar retorno/riesgo y tamaño | Sí | Sí |
| **Descubrir evidencia adversa omitida** | No necesariamente | **Parcial (web)** |

**El Auditor YA tiene web** (`auditor.py` — eventos vinculantes ≤90d, cláusulas de filings, guidance/capex,
competidor), pero: **no ve el memo**, tiene 5 búsquedas para TODA la cartera, y **se auto-silenciaba por
truncación** (`max_tokens=2048` + `payload or {}` → "sin objeciones"). **Bug ya CORREGIDO** (commit 7ed2665:
8192 + objeción ALTA fail-safe). Falta: **darle el memo** de los nombres que el PM opera.
- **Red-team = Opus+web que se activa SOLO al comprometer capital** (abrir/aumentar sobre un umbral): recibe el
  memo SIN la convicción, con presupuesto propio (4–6 búsquedas/nombre) + el checklist de omisiones + las 3 clases
  de error del doc 100. Entra por la devolución que ya tiene el Auditor (el PM contesta una vez, queda registrado,
  se puntúa). Puede SER el propio Auditor con presupuesto por nombre + memo. **Prueba de valor:** correrlo sobre
  los dossiers VIEJOS de ICHR/MKSI; si encuentra lo que encontraron IA1/IA2 → reemplaza la triangulación manual;
  si no, no se justifica.
- **Errores por OMISIÓN** (power-law: el error caro es descartar al ganador): registrar rechazos y watchlists como
  **predicciones puntuables**, igual que los falsadores. Hoy todo el escepticismo empuja a "no comprar".
- **Holds:** una decisión de MANTENER una posición material también merece cuestionamiento ante evidencia nueva →
  vía el monitoreo por eventos, sin auditar todas las tenencias a diario.

## 5. El PM bajo la nueva modalidad (necesario; 4 agregados de IA2)
- **Ve la prosa SIN romper la llamada — vía tool `leer_memo(ticker)`** (no inyectar 10–25 memos: el PM ya truncó
  el 12-14 con muchas fichas, pm.py:221; sumar memos + rol escéptico lo agrava). Mismo mecanismo que `validar_ips`:
  el PM lee los memos de los nombres que va a tocar, y **queda registrado cuáles leyó** → "compró sin leer el memo"
  es una objeción auditable. (No construir recuperación/resúmenes LLM hasta que el volumen lo exija.)
- **Escepticismo que produce algo CONCRETO** (no "cuestionalo" genérico): en cada compra/aumento, de qué juicio del
  analista depende el TAMAÑO (múltiplo / nivel del bear / prob), si lo acepta o lo recorta y a qué valor. El tipo de
  escepticismo del PM es el **COMPARATIVO** (misma vara para todos, supuestos coherentes entre nombres del mismo
  driver, separar hechos de juicios) — re-examinar cada nombre es trabajo del red-team.
- **La duda NO se pierde entre corridas:** si el PM cree que el bear es benigno, hoy solo puede achicar el tamaño y
  zona/gatillos/`perdida_bear` se siguen calculando con el bear del analista. Salidas: (a) un **override del PM sobre
  ese campo** que la ficha use (persiste en memoria hasta evidencia nueva), o (b) una **pregunta ciega** al re-deep
  ("¿la caja subió por una emisión?" no revela la conclusión que espera el PM — compatible con `SolicitudDeep`).
- **Alimentarle el SESGO MEDIDO del analista:** `calibracion_analista.py` EXISTE y el PM no lo recibe. Sirve más
  que cualquier instrucción de "sé escéptico". Inyectarlo como el hit-rate cuando haya muestra (D4-A ya; D4-B con
  `checkpoint_12m` maduro).
- **NO cambia:** IPS, caps, mesa, falsadores, caja justificada.

## 6. ★ Gate de fidelidad (el candado — ampliado por ambas IAs)
**Memos CONGELADOS** (una investigación por nombre; muchas extracciones baratas). Muestra: **6–8 nombres, 4
arquetipos + ≥1 estructura de capital compleja** (ICHR cíclica · MKSI deuda/converts · fotónica capex · neocloud
FCF/dilución · biotech binaria · minera preproducción · madura convencional · extranjera no-SEC). Por nombre: **2
extracciones en-hilo + 1 memo-only**. Métricas: anclas válidas en campos críticos · desacuerdo en-hilo vs memo-only
· **DECISIONES que cambian** (zona/gatillos/banda/cap/clasificación efectiva/estado del falsador al nacer,
recalculadas con los campos extraídos vs los correctos) · tasa de INCOMPLETE por campo (si la mitad sale INCOMPLETE,
el patrón perdió la estructura que el PM necesita = falla) · error con signo. **Premiar la ABSTENCIÓN correcta**
(no el % de campos llenos) + **pruebas negativas** (memos sin múltiplo/prob/fecha/capital → reconocer que falta).
Umbral fijado de antemano: **ninguna decisión cambiada por la extracción** en toda la muestra. Separar el error de
ANÁLISIS (memo vs realidad, doc 100 §8) del de EXTRACCIÓN (campo vs memo). Distinguir el **gate experimental**
(pre-adopción) de los **controles ligeros** que quedan operativos en el Verificador (anclas + §3.3 por dossier).

## 7. Mandatos (investigar bien ≠ construir bien la cartera)

| Responsabilidad | Analista | PM | Auditor |
|---|---|---|---|
| Entender negocio/industria | Principal | Evalúa | — |
| Proyectar resultados/escenarios | Principal | Cuestiona | Refuta |
| ¿Precio atractivo? | Propone | **Decide** | Cuestiona |
| Comparar oportunidades | — | **Principal** | Cuestiona |
| Tamaño | — | **Decide** | Cuestiona |
| Correlación de tesis | Informa | **Principal** | Refuta |
| Continuidad | Informa | **Principal** | Controla |
| Evidencia adversa material | Sí | Identifica dudas | Búsqueda dirigida |

El Analista **no** justifica por qué comprar ni cuánto pesar (8 empresas excelentes = pésima cartera si dependen
del mismo supuesto de capex de hyperscalers → ahí vive el diferencial del PM).

## 8. Prioridades (consensuadas IA1+IA2)
1. **P0** Sacar el manual de campos del prompt de investigación + agregar ANCLAS (Turno 1 solo método; Turno 2 con
   manual; contrato de salida persiste el memo).
2. **P0** Campos de juicio NULLABLES + errores de escala RECHAZAN (no ajustan).
3. **P0** Gate que cuenta DECISIONES cambiadas sobre los 4 arquetipos + pruebas negativas (memos congelados).
4. **P1** Red-team que se activa con capital, probado sobre los dossiers viejos de ICHR/MKSI.
5. **P1** `leer_memo` para el PM + pasar el memo al Auditor (bug de truncación ya corregido).
6. **P1** `memo_ref`/ancla en campos materiales · desacuerdos del PM explícitos + sensibilidades + override/pregunta.
7. **P2** acceso selectivo si crece el contexto · inyectar `calibracion_analista` cuando haya muestra.
- **NO:** agente de fidelidad permanente, otro scoring, clasificador determinista de calidad, 2º comité encubierto.

## 9. Qué queda / qué se retira
- **Queda:** PM, scaffold, Verificador como **integridad de datos** (ahora también campo-vs-memo), Auditor (con web
  + memo + max_tokens sano).
- **Se retira:** manual de campos up-front, Bear, framing de comité, delta-deep (a revisar).
