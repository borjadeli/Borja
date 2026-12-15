# Doc 101 (v2) — Analista = Opus profundo (PENSAR→EXTRAER)

> Fecha: 2026-12-15. Estado: **APROBADO por re-auditoría IA1, condicionado a 2 fixes (ya bakeados en esta v2).
> Para sign-off del operador.** v1 era la propuesta; v2 incorpora IA1 (docs 100 §7/§8 + esta revisión).
> Premisa cerrada (no se rediscute): un Opus+web profundo iguala/supera al comité en el análisis de un nombre
> (docs 49/82/86 + IA1/IA2). El diferencial de BORJA es el **PM** + el **scaffold**, no el análisis.
>
> **Principio rector (IA1):** *la estructura debe representar fielmente el razonamiento, NUNCA completarlo
> artificialmente.* El Analista investiga y estima · el determinismo verifica hechos y calcula consecuencias ·
> el PM ejerce el juicio económico y asigna capital · el Auditor cuestiona la decisión.

## 0. Tesis
El Analista pasa a ser **un Opus profundo** (web + thinking, prompt de rigor ③). Se deja de construir un agente
que intente pensar mejor que Opus. El edge vive en el **PM** (cartera + disciplina + continuidad) y el scaffold
(datos point-in-time, monitoreo por eventos, ledger, dashboard). **El PM no se reescribe.**

## 1. El problema del Analista actual
`analista.py` es Opus+web pero fuerza la estructura por adelantado (tool `emitir_dossier`, ~40 campos). Opus
gasta razonamiento llenando casilleros en vez de pensar. Detalles de implementación (IA1, verificados):
`base.agentico()` devuelve el payload del tool + fuentes + meta, **NO la prosa** de la investigación; y el tool
**ya no es `strict`** (schema muy grande). → implementar esto es **cambiar el contrato de salida**, no solo el prompt.

## 2. PENSAR → EXTRAER en DOS TURNOS (revisado por IA1)
Dos turnos dentro de la MISMA sesión (no dos agentes, no un 2º análisis):
1. **PENSAR** — Opus profundo + web, **SIN schema de salida** → análisis en prosa libre (prompt ③).
2. **PERSISTIR EL MEMO** — prosa + fuentes + fecha de corte + versión. Documento **inmutable**.
3. **EXTRAER** — 2º turno, mismo Opus, **sin nueva investigación**: emite el schema estructurado A PARTIR del memo
   cerrado. Es una transformación de información, no un nuevo análisis fundamental.

Por qué 2 turnos y no "tool al final de una llamada" (corrección de IA1 a la v1): aunque le pidas razonar primero,
si ve el schema desde el inicio sigue condicionado. Separar da ventajas reales: reintentar la extracción **sin
re-pagar el deep**, reprocesar memos viejos con un schema nuevo, medir calidad analítica y de extracción por
separado, y que una truncación del JSON no pierda la investigación ya pagada. (La variante de una llamada es
defendible si demuestra igual fidelidad, menor costo y cero truncación — no es dogma; sí se exige memo COMPLETO
antes de extraer.)

## 3. Fidelidad de la extracción (la objeción central de IA1)
**Se RETRACTA la premisa de la v1 "el mismo Opus no se contradice".** El mismo modelo NO garantiza fidelidad
semántica: un gran análisis puede simplificarse mal al estructurarlo. Modos de falla (JSON válido, números
razonables, banda monótona, sin contradicción XBRL — y aun así cambian la decisión):
condicional→incondicional · múltiplo de un escenario→todos · prob inventada · "podría ser core si se financia"→
"core hoy" · **inversión de polaridad del falsador** (el bug de ICHR) · "no requiere capital si llega a breakeven"→
"no requiere capital" · dilución condicional→uniforme · horizonte 2029→2027.

### 3.1 Estados semánticos (anti default-cero)
`EscenarioValuacion` tiene los flujos de capital con **default 0** (`new_equity_proceeds`, `new_debt`, etc.).
**No mencionado ≠ cero** → en una small cap intensiva en capital, 0 emisiones futuras = sobrevaluación enorme sin
error aritmético (riesgo LATENTE hoy, no solo en el rediseño). La extracción distingue 4 estados por campo:
`explicit` (el memo lo dice) · `derivable` (de valores explícitos) · `no_aplica` (con justificación) ·
`desconocido` (el análisis no lo determina → NO default a 0). Vía metadata de extracción + validación previa al
dossier (no rewrite del schema).

### 3.2 Taxonomía de campos de juicio (consecuencias distintas)
- **Paramétricos** (métrica terminal, múltiplos, márgenes, prob, dilución): alimentan cálculos deterministas →
  riesgo: una opinión mal extraída AMPLIFICADA por aritmética correcta.
- **Clasificatorios** (core/satélite/especulativa/watchlist): determinan caps de exposición → riesgo: convertir
  una descripción cualitativa en una AUTORIZACIÓN de riesgo que el analista no dio.
- **Operativos** (falsador: métrica/umbral/fecha/consecuencia SALIDA/RECORTE_50): pueden ACTIVAR mecanismos →
  riesgo: una mala extracción vende, bloquea una compra o sostiene una tesis invalidada. **Un extractor NO
  convierte por inferencia un riesgo cualitativo en un falsador DURO con consecuencia operativa.**

### 3.3 Trazabilidad semántica mínima (no otro Verificador LLM)
Cada campo de juicio **material** (los que mueven valuación/admisibilidad/sizing/salida — NO los 40) lleva
`memo_ref` (párrafo del memo que lo sustenta), `origen` (explicit/derivable/no_aplica/desconocido) y
`condiciones`. Separa **integridad** (¿el dato es correcto? → XBRL) de **fidelidad** (¿el campo refleja lo que
sostuvo el analista? → memo). Que el memo sustente una estimación no la hace correcta; garantiza que no fue
alterada en la extracción.

## 4. Contraste adversarial sin Bear (revisado por IA1)
Tres funciones del adversario, y quién las cubre:

| Función | PM | Auditor |
|---|---|---|
| Cuestionar la lógica económica | Sí | Parcial |
| Cuestionar retorno/riesgo y tamaño | Sí | Sí |
| **Descubrir evidencia adversa que el analista omitió** | No necesariamente | **Parcial (web)** |

La tercera es la única difícil de sustituir. **Hallazgo de IA1: el Auditor YA tiene web** (`auditor.py` 64-110 —
busca eventos vinculantes, cláusulas de filings, cambios de guidance/capex, novedades de competidores), aunque su
header diga que no. Falta: **no recibe el memo profundo**. → Decisión: **retirar el Bear; mantener el Auditor con
su búsqueda adversarial + darle los fragmentos del memo** de la decisión que cuestiona.
- **Red-team (2º Opus independiente): NO inicial.** Solo excepcional, cuando hay incertidumbre MATERIAL que PM+
  Auditor no resuelven (p.ej. tesis que depende de un único contrato/refinanciación/expansión no demostrada).
  Disparador = materialidad económica, no sector ni score. Consulta ESPECÍFICA, no re-análisis completo.
- **Cobertura de holds:** una decisión de MANTENER una posición material también merece cuestionamiento si aparece
  evidencia nueva → se gestiona con el **monitoreo por eventos** ya existente, sin auditar todas las tenencias a diario.

## 5. El PM bajo la nueva modalidad (necesario, 3 agregados de IA1)
- **Ve la prosa, con packet de DOS NIVELES** (evita romper la capacidad comparativa: un memo de 6.000 palabras no
  vale más que uno de 2.000 por ser largo): nivel **vista general** (todos los nombres, dossier estructurado,
  tesis/escenarios/riesgo/retorno comparable) + nivel **profundidad** (memo completo de los nombres con decisión
  material; el resto, bajo demanda). El dossier extraído es el ÍNDICE, el memo la profundidad. *No* construir
  recuperación selectiva ni resúmenes LLM hasta que el volumen demuestre ser un problema.
- **Puede DISENTIR de los supuestos** (4.1): si el PM no comparte el underwriting (p.ej. EBITDA $150M×10x vs el
  $200M×15x del analista), corre **sensibilidades sobre la calculadora determinista existente** y **persiste su
  desacuerdo en la memoria de decisión**. NO edita el dossier (queda intacto), NO levanta admisibilidad
  reinterpretando la clasificación. El determinismo calcula, el PM juzga.
- **Escepticismo VISIBLE** (4.3, no 40 campos): ante una decisión material deja constancia breve de 3 cosas — qué
  supuesto decisivo del analista es el más débil y por qué · qué impacto tendría si fuera falso (valor/retorno/
  pérdida) · por qué la posición merece ese tamaño vs alternativas y caja. Puede coincidir con el analista; lo que
  cambia es que se DEMUESTRA que evaluó. El cuestionamiento **sobrevive en la memoria** hasta que haya evidencia nueva.
- **NO cambia:** IPS, caps, mesa, falsadores, caja justificada, Auditor.

## 6. ★ Gate de fidelidad (ampliado por IA1 — el candado)
No se adopta sin medir. **Memos CONGELADOS** (una investigación por nombre, muchas pruebas de extracción baratas):

| Caso | Qué ejercita |
|---|---|
| ICHR | normalización cíclica, márgenes, funding |
| MKSI | deuda, convertibles, valuación |
| Fotónica en expansión | capex, crecimiento, múltiplos terminales |
| Neocloud intensiva en capital | FCF, apalancamiento, dilución |
| Biotech pre-revenue | escenarios binarios, métricas no convencionales |
| Minera preproducción | financiamiento condicionado, cronograma |
| Madura rentable | extracción convencional sin complejidad |
| Extranjera no-SEC | procedencia e integridad sin XBRL US |

Criterio de adopción: **100% de fidelidad en campos que activan decisiones mecánicas** · 0 números decisivos
inventados · 0 conversiones silenciosas desconocido→cero · 0 pérdidas de condiciones materiales · **0 inversiones
de polaridad de falsador** · 3 extracciones por memo (estabilidad) · **premiar la ABSTENCIÓN correcta** (no el %
de campos llenos) · incluir **pruebas negativas** (memos sin múltiplo/prob/fecha/capital → resultado correcto =
reconocer que falta). Distinguir el **gate experimental** (pre-adopción) de los **controles ligeros** que quedan
operativos (XBRL/escala/banda/polaridad). Se solapa con la prueba real de doc 100 §8.

## 7. Mandatos (IA1 §5 — investigar bien ≠ construir bien la cartera)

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

El Analista **no** justifica por qué comprar ni cuánto pesar (8 empresas excelentes pueden ser una pésima cartera
si dependen del mismo supuesto de capex de hyperscalers — ahí vive el diferencial del PM).

## 8. Qué queda / qué se retira
- **Queda:** PM, scaffold (datos/monitoreo/ledger/dashboard), Verificador como **integridad de datos**, Auditor
  (con web + memo).
- **Se retira:** camisa estructurada up-front del Analista, el Bear, el framing de comité, delta-deep (a revisar).

## 9. Punch list (prioridades de IA1)
- **P0** separar finalización del memo de su extracción (contrato de salida) · retirar la premisa "mismo Opus =
  consistencia" (hecho acá) · estados desconocido/cero/derivable/no_aplica · gate ampliado a arquetipos + negativos.
- **P1** `memo_ref` en campos materiales · Auditor recibe el memo que cuestiona · desacuerdos del PM explícitos +
  sensibilidades.
- **P2** acceso selectivo a memos si crece el contexto · red-team excepcional solo si se detecta necesidad real.
- **NO:** agente de fidelidad permanente, otro scoring, clasificador determinista de calidad, 2º comité encubierto.

## 10. Riesgos / abiertos
- **Fidelidad de campos de juicio** — riesgo central; lo cubre §3 + el gate §6.
- **Costo** del deep con web ampliado — se acota con presupuesto + triage (deep solo en los que deciden).
- **Preservar el schema ≠ preservar el significado** (IA1): el extractor no debe obligar a opinar sobre lo
  indeterminable, ni el PM quedar condicionado por una opinión solo porque terminó en un campo numérico. Son las
  2 condiciones del sí de IA1 — ambas resueltas por §3 (estados + trazabilidad) y §5 (disenso + sensibilidades).
