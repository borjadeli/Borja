# Corrida real ICHR / MKSI — validación doc 100 §8 + re-audit doc 101 (2026-12-16)

> Corrida del Analista NUEVO (dos-turnos PENSAR→EXTRAER) + Verificador sobre el **pipeline real de BORJA**, con los
> 5 fixes de la re-auditoría de código (commit `8f6a504`). Objetivo doc 100 §8: comprobar que el análisis corregido
> produce los números corregidos y deja a ICHR **bajo el hurdle** (el dossier VIEJO lo tenía en zona ~7,7%).
> Artefactos crudos para auditar con IAs independientes: `deep_ichr_reaudit.md` (dump completo: memo + claims +
> procedencia + reporte del Verificador + data pack). Costo: ~$0,80/deep (dentro del target $1-2 del operador).

## ICHR — Ichor Holdings (proveedor WFE/semicap, cíclico de bajo margen)

**Veredicto del Verificador: REVIEW** (no comprable). En una corrida previa idéntica dio **FAIL** → ver *no-determinismo* abajo.

**Qué produjo el Analista (memo de alta calidad, convicción 0,35):**
- Normaliza sobre la **serie histórica real del pack** (FY18-25, no "de memoria"): EBITDA proxy mid-cycle ~$96M (récord $121M FY22, peores años $23-24M FY23-24).
- Tres escenarios explícitos (EBITDA FY29 / múltiplo / prob): **Bull** $237,5M×11x, 20%, $75,1 (+164%) · **Base** $145M×9x, 50%, $40,0 (+40%) · **Bear** $25,5M×15x, 30%, $12,8 (−55%).
- **Retorno: valor esperado $38,9 → CAGR 10,9%, por DEBAJO del hurdle 15%.** Clasificación: **watchlist**.
- Diagnóstico central honesto: la caja neta ($94M) viene de **emisión** (ATM $200M a $80,70, ~3x el precio actual), no de flujo (FCF negativo 3 años); el EBITDA run-rate del 3T ya está en el **récord histórico** → el base depende de que el margen de 16% sea estructural, no probado.
- Falsador DURO: ingresos FY2027 < $1.050M (umbral estructurado métrica+operador+umbral → NO se degrada, correcto).

**Veredicto doc 100 §8 — CUMPLE:** el análisis corregido deja a ICHR **bajo el hurdle** (CAGR 10,9% < 15%, watchlist, no comprable). El dossier VIEJO lo tenía en zona de compra ~7,7%. El prompt + dos-turnos bastaron; **no hizo falta ② verificación económica**.

**Motivos del REVIEW (el Verificador funcionó):**
- Dos claims centrales (C6 FCF FY25, C9 margen bruto no-GAAP 16%) se apoyan en **press releases** (EX-99.1 / businesswire = `company_statement`, no cuerpo de filing) → no cuentan como hecho verificado.
- C6 además **stale** (fuente 2026-02-20 < último filing 2026-11-03).
- Los claims numéricos del balance (C1 caja, C2 ventas, C3 op income, C7 shares, C8 equity) **coinciden con XBRL** (contraste numérico OK).

**BUG-1 (deuda) validado en vivo:** ICHR reporta deuda bajo `LongTermDebtNoncurrent` → el EV **suma** la porción corriente: `EV $977,4M = mcap $1.071,9M + deuda $119,1M (LP no-corriente $112,8M + corriente $6,25M) − liquidez $213,5M`. El fix no altera ICHR (ya era correcto) y confirma que no lo rompe.

### Observaciones para la auditoría independiente
1. **No-determinismo entre corridas:** dos deeps idénticos de ICHR dieron **FAIL** y **REVIEW**. Es inherente al Opus+web (distinta ruta de búsqueda / distinto set de claims centrales). Ninguno es comprable, así que la DECISIÓN es estable (no-compra en ambos), pero el veredicto exacto varía. A medir: ¿cuánto varía la decisión final, no solo el veredicto?
2. **Citas nativas vacías → P1.2 inerte esta corrida:** `r.citas = []` pese a 6 web_searches y 38 fuentes — el modelo escribió el memo sin emitir citas inline (`b.citations`), así que el chequeo LITERAL de citas (P1.2 / BUG-3) **fail-opeó para todos los claims**. La línea de defensa real que produjo el REVIEW fue `clase_por_url` + contraste XBRL (no necesitan citas nativas). El chequeo literal es defensa-en-profundidad que queda dormida cuando el modelo no cita inline. **Decisión:** NO forzar citas inline por prompt (riesgo de degradar el memo); registrar que el guard primario es clase_por_url + XBRL.
3. **C10 sin procedencia (serie histórica):** el claim del EBITDA histórico viene del data pack (serie derivada de companyfacts) pero el Analista no le puso URL → el Verificador lo marcó NOTA (no-central). La serie ESTÁ en el pack con procedencia; es cosmético que el claim no la refleje.

---

## MKSI — MKS Instruments (componentes/subsistemas semicap + packaging, mayor margen)

**Veredicto del Verificador: REVIEW** (no comprable). Artefacto crudo: `deep_mksi_reaudit.md`.

**Qué produjo el Analista (memo de alta calidad, convicción 0,35):**
- Tres escenarios (valor/acción, CAGR 3a): **Bull** ~$396 (+24,5%), 25% · **Base** ~$233 (+4,4%), 45% · **Bear** ~$94 (−22,8%, pérdida permanente −54%), 30%. *(Corrección 2026-12-16, IA1: una versión previa de este resumen puso Base 50% / Bear 25% por error de transcripción; el memo y el dossier extraído dicen 45% / 30%. El CAGR del valor esperado correcto es 4,2% — el crudo, no el relato.)*
- **Retorno: valor esperado ~$232 → CAGR 4,2%, por DEBAJO del hurdle (~12% ref).** Clasificación: **watchlist**.
- Honesto sobre la **brecha informativa mayor**: no pudo explicar la caída de −54% desde el máximo ($447,62 → $204,92) mientras la empresa reporta récords → convicción reducida.
- Falsador DURO estructurado: ventas FY2027 < $4,2B (métrica+operador+umbral → no se degrada, correcto).

**Veredicto doc 100 §8 — CUMPLE:** deja a MKSI **bajo el hurdle** (CAGR 4,2%, watchlist, no comprable).

**Doble-conteo de deuda (el bug que motivó el fix del doc 100) — correcto:** `EV $17,03B = mcap $13,86B + deuda $3,85B (override de deuda TOTAL, NO vuelve a sumar los $1,4B corrientes del tag ShortTermBorrowings) − liquidez $0,68B`. El override de deuda total se trata como total (no está en `_DEUDA_LP_NONCURRENT`) → mi BUG-1 no interfiere. Los $1,4B de convertibles en corto están dentro del override.

**Motivos del REVIEW:** claims centrales c3/c4/c6 (figuras de earnings) citan **press releases** (`company_statement`) y c6 stale (2026-02-24 < último filing 2026-11-05). Mismo patrón que ICHR.

---

# VEREDICTO CONJUNTO (doc 100 §8) — CORREGIDO tras la re-auditoría de IA1

**⚠️ Corrección de criterio (IA1, 2026-12-16).** La versión previa de este veredicto decía "CUMPLE" porque ambos
nombres quedaron **bajo el hurdle / watchlist**. Ese criterio está MAL: doc 100 §8 dejaba el resultado de inversión
LIBRE — el PM podía comprar ICHR si llegaba a esa conclusión con fundamentos sólidos. **El éxito no es "quedó bajo el
hurdle"; es "llegó a la conclusión correcta por las razones correctas".** Si mañana otro Opus fundamenta un EBITDA
normalizado mayor, BORJA debe poder comprarla. No se valida "la conclusión esperada".

**Qué SÍ demostró esta corrida:**
- El Analista entiende mejor el **funding** (reconstruye la quema trimestral, ve que la caja neta viene de emisión). ✓
- Los **escenarios** son económicamente más explícitos (EBITDA/múltiplo/prob, normalización sobre serie real). ✓
- La **extracción (Turno 2, Sonnet)** preserva los parámetros numéricos materiales. ✓ (con pérdidas — ver abajo).
- Costo de investigación excelente (< $1/empresa). ✓

**Qué NO demostró (honestidad intelectual):**
- **La calidad de decisión del PM** — NO se corrió el PM en esta corrida (es la pieza que falta de doc 100 §8).
- **El checklist de funding de MKSI** — NO se cumplió: términos del convertible de memoria (3 corridas, 3 números
  distintos) y FCF 9M "desconocido" pese a estar el 10-Q entre las fuentes. El acceso a evidencia sigue irregular.
- **Ficha económicamente completa** — ambos `underwriting` salen INCOMPLETE (`banda_inputs {}`), así que la corrida
  todavía NO prueba que el proceso entero produzca una ficha usable con todos los mecanismos.

**Lo que sí se sostiene:** la **arquitectura PENSAR→EXTRAER está aprobada** (IA1), la calidad económica de ICHR mejoró
claramente (IA1: 8/10) y **no hace falta reconstruir agentes ni ② verificación económica**. El próximo paso real es
**correr el PM** sobre estos memos (la validación que falta) + cerrar el **acceso a evidencia** de MKSI, no tocar más
el prompt.

## Patrón común para la auditoría independiente
1. **No-determinismo del veredicto:** ICHR dio FAIL en una corrida y REVIEW en otra (idénticas). La DECISIÓN (no-compra)
   es estable; el veredicto exacto varía. Medir la varianza de la decisión, no del veredicto.
2. **Earnings-figures citadas al press release:** en AMBOS nombres el Analista tagueó figuras de earnings (margen no-GAAP,
   FCF) con la URL del press release (EX-99/businesswire = `company_statement`) en vez del cuerpo del 10-Q/10-K donde
   también están → el Verificador las degrada a REVIEW. Es conducta del ANALISTA, no bug del Verificador (REVIEW es el
   lado seguro). Un nudge de prompt ("para figuras que están en el 10-Q, citá el cuerpo del filing, no el press release")
   movería estos deeps de REVIEW a PASS — tuning futuro, no urgente.
3. **Citas nativas vacías → P1.2 inerte** (ver detalle en ICHR §obs 2): el guard literal de citas no se ejecutó porque el
   modelo no emitió citas inline; la defensa real fue `clase_por_url` + contraste XBRL.

## Estado para el LOCK
- **Código** (lista cerrada + 5 fixes de la re-audit + fix FY): LISTO. 1522 tests verdes.
- **Corrida empírica** (doc 100 §8): HECHA y registrada acá — con los matices de IA1 (criterio corregido; PM no corrido).
- **NO se firma el LOCK formal todavía** (IA1): aprobar la arquitectura + usar en paper, pero quedan hallazgos abiertos.

---

# RE-AUDITORÍA IA1 (2026-12-16) — hallazgos y disposición

| # | Hallazgo (IA1) | Sev | Disposición |
|---|----------------|-----|-------------|
| 1 | **Criterio de validación equivocado** — "bajo el hurdle" ≠ éxito; el éxito es la conclusión correcta por las razones correctas | ALTO | **ACEPTADO** — veredicto reescrito arriba. |
| 2 | **FY histórico tratado como "dato viejo"** en el Verificador (`verificador.py:250-259 y 299-310`) — falso positivo | ALTO | **YA ARREGLADO** (commit `3b0b2f6`, excluye `periodo="FY"` de los 2 chequeos; +3 tests). IA1 auditó el código pre-fix. CONVERGE con el hallazgo del operador. |
| 3 | **Error de probabilidades de MKSI en el resumen** (Base 50/Bear 25 vs 45/30 real) | MEDIO | **CORREGIDO** arriba. CAGR correcto 4,2%. |
| 4 | **PM no demostrado** — la corrida no corrió el PM | ALTO | **ACEPTADO** — es la validación que falta; próximo paso. |
| 5 | **MKSI: términos del convertible de memoria** (3 corridas, 3 números); FCF 9M "desconocido" pese a estar el 10-Q | P0/P1 | **ABIERTO** — acceso a evidencia. Fix propuesto: hacer los términos del instrumento accesibles/verificables, O dejar INCOMPLETE el cálculo que depende de ellos (no usar números no verificados). A DISEÑAR. |
| 6 | **Falsadores secundarios se pierden** en la extracción; `ficha.py:453-466` persiste solo UN falsador | P1 | **ABIERTO** — recomendación IA1 (simple, sin motor de reglas): conservar TODOS los falsadores del memo, marcando cuál es mecánico vs cuál requiere revisión humana/PM. A DISEÑAR. |
| 7 | **`clase_por_url` trata todo EX-99 igual** — un EX-99.1 de resultados (con reconciliación GAAP/non-GAAP) ≠ un PR promocional; algunas métricas ajustadas que se necesitan no están en el cuerpo del 10-Q | P1 | **ABIERTO** — NO resolver solo con "citá el 10-Q" (IA1 advierte que incentiva mal). Distinguir earnings-release de PR promocional. A DISEÑAR. |
| 8 | Supuestos discutibles de ICHR (base 51% sobre mid-cycle; múltiplo bear 15x) | BAJO | **NO-FIX** (IA1: "no modificaría el prompt por estos motivos") — es juicio del PM, no bug. |
| 9 | Underwriting INCOMPLETE en ambos | — | Correcto reconocerlo; pero la corrida aún no prueba ficha económica completa. Ligado a #5. |
| 10 | **5.3 — chequeo de cita literal compara contra CUALQUIER cita nativa, sin exigir misma URL que el claim** (`verificador.py:83-103`) | P1 | **A HACER (chico)** — comprobar el par URL+fragmento, no solo el fragmento. (Nota: en estas corridas las citas nativas salieron vacías → el guard ni se ejercitó; no está validado.) |
| 11 | **6.1 — el memo NO se persiste de forma recuperable** cuando la extracción falla del todo (dossier=None): `orquestador.py:282-294` / `drenar_cola.py:53-59` lo devuelven al caller pero no lo cachean | P0 | **A HACER** — persistir el memo al terminar el Turno 1 (no perder el deep pagado). |
| 12 | **6.3 — "desconocido" ≠ `memo_incompleto`**: un memo completo puede declarar que desconoce financiamiento/términos del convertible, el schema igual exige números y `ficha.py:420-426` rellena con CEROS → valuación aparentemente completa sobre info incompleta | P0 | **A HACER** — IA1: "el único problema de diseño de la extracción materialmente abierto". Campos de juicio NULLABLES + no zero-fill de insumos materiales. (Era el "diferido experimental" — IA1 dice que es el que importa.) |
| 13 | **6.2 — frescura es transversal**: el pack de MKSI mezcla D&A de 2013 con OCF/capex de 2026; liquidez excluye >120d pero deja combinar trimestres consecutivos | P1 | **ABIERTO** — NO abrir proyecto de limpiar todo el universo; SÍ impedir que componentes de períodos incompatibles se combinen silenciosamente en cálculos materiales. A DISEÑAR. |
| 14 | **6.4 — delta-deep sigue en el camino viejo**; el Auditor no recibe los memos directamente | P2 | **FLAG** — verificar que una actualización no reemplace un memo profundo por un dossier que perdió esa info. |
| 15 | **7 — no-determinismo**: estabilidad del candado ≠ estabilidad del PM. El experimento real = dar distintas extracciones válidas del MISMO memo congelado al PM y medir si cambia la asignación; + N análisis independientes para medir varianza del juicio | — | **MEDICIÓN** (no fix) — diseño de la validación del PM. Ligado a #4. |
| — | Sonnet como extractor | — | **OK** (IA1): razonable; validar con memos congelados + pruebas negativas, no volver a Opus por reflejo. |
| — | Costo ~$0,82/deep (~$35/mes a 10/sem) | — | **Resultado empírico favorable.** No garantiza el promedio en empresas más complejas. |

**Lista P0/P1 de IA1 (§9) — qué hacer YA:**
- **P0** falsos positivos de vigencia sobre históricos → **HECHO** (#2, commit 3b0b2f6).
- **P0** evitar valuaciones completas con insumos materiales desconocidos → #12 (nullables + no zero-fill).
- **P0** persistir el memo antes de extraer → #11.
- **P1** acceso a evidencia de instrumentos financieros → #5.
- **P1** validar extracciones con memos congelados + casos negativos.
- **P1** **ejecutar el PM y observar la decisión completa** → #4 (la validación que falta).
- **P2** postergar. **NO**: otro agente de verificación económica · rediseñar el Analista.

**Scores IA1:** Arquitectura 9 · Análisis fundamental 8 · Costo 9,5 · Fidelidad extracción 8 · Integridad/frescura datos 7 ·
Verificador 6,5 · Listo-para-paper 8,5.

**Mensaje central de IA1 (alinea con [[pm-juzga-el-futuro-no-lo-decide-el-determinismo]]):** cerrar el diseño del Analista,
arreglar estos bugs puntuales, y **mover el foco al PM y a la construcción de cartera** — ahí está el diferencial. El
riesgo mayor NO es comprar una empresa mala, es un **Verificador excesivamente restrictivo que descarte empresas buenas**
por problemas de clasificación/procedencia sin relevancia económica. "Impecable en una auditoría de seguridad, pésimo en
un sistema de inversión."

**Resumen disposición:** 2 arreglados (#2, #3) · 3 P0 a hacer (incluye #11, #12; #2 ya) · P1 (acceso a evidencia, memos
congelados, **correr el PM**) · resto flag/medición. Ninguno exige reconstruir agentes ni ② verificación económica.

---

# RE-AUDITORÍA IA2 (2026-12-16) — hallazgos nuevos + convergencias

IA2 recalculó los puentes de ficha desde lo extraído (ICHR da exacto; MKSI bull +6% por las 4,1M acciones del convertible
que la extracción perdió) y **buscó en la web las dos "brechas mayores" que los memos dejaron abiertas — las cerró con 3
búsquedas**, probando que eran accesibles.

**Convergencias con IA1 (alta confianza):**
- **Vigencia sobre datos históricos** = el fix FY que ya hice (`3b0b2f6`). IA2: "comparar el período del dato con el último
  período disponible, no la fecha de presentación". ✓ HECHO.
- **Criterio de validación / "la prueba no puede fallar"**: ambas acciones quedan no-comprables por 3 caminos a la vez
  (REVIEW + watchlist + bajo hurdle). No prueba nada si el experimento está sobredeterminado. ✓ veredicto ya corregido.
- **Correr el PM** (la validación que falta) + **no-GAAP: exigir la versión GAAP cuando existe** (ICHR margen bruto GAAP
  del 3T está en XBRL: 52,0/328,7 = 15,8%).
- **No ② verificación económica** — pero SÍ chequeos deterministas baratos primero.

**Hallazgos NUEVOS de IA2 (casi todos costo cero):**
| # | Hallazgo | Sev | Disposición |
|---|----------|-----|-------------|
| 16 | **CONTROL POSITIVO ausente** — nunca se probó que un nombre que DEBERÍA ser comprable salga PASS + VIGENTE. Si no puede, el candado es una pared y el sistema se va a caja sin avisar | **P0** | **A HACER** — correr un nombre comprable de control. Crítico: sin esto no sabemos si el sistema puede decir "sí". |
| 17 | **El Verificador solo mira los ~8-10 claims extraídos**; los números que sostienen la valuación (términos del convertible, historia de EBITDA de memoria, comparables) viven solo en la PROSA del memo y nadie los verifica | **P0** | **A DISEÑAR** — casi todos los centrales apuntan a URLs de sec.gov → chequear contra el documento con el cliente EDGAR que YA existe, sin depender de que el modelo cite. Costo $0 (EDGAR gratis). |
| 18 | **Mid-cycle > récord** sin marcar: la métrica obligatoria guardada de MKSI es "EBITDA mid-cycle $1,25-1,45B" pero el propio §4 dice promedio $0,96B / récord $1,04B / "es expansión, no normalización" (el error clase doc 100, ahora en el campo que se GUARDA) | **P0** | **A HACER** — chequeo determinista $0: si el mid-cycle supera el récord de la serie del pack, marcar. |
| 19 | **Data pack: flujo de caja trimestral mal** — los `*_q` de cash flow son siempre del 1T (en los 10-Q el flujo es acumulado YTD) → el pack nunca muestra 6/9 meses → de ahí el "no verifiqué el flujo de 9M" (que SÍ está: $588M OCF 9M en el 10-Q citado) | **P0** | **A HACER** — emitir el acumulado YTD + TTM. |
| 20 | **Override de caja no vence** con un filing de período posterior (bloquea la confirmación de c4) | P1 | **A HACER** — que el override venza cuando llega un filing posterior. |
| 21 | **Hurdle distinto en cada memo** (15% ICHR, 12% MKSI) — el hurdle del IPS no llega al Turno 1 | P1 | **A HACER** — inyectar el hurdle del IPS al prompt del Turno 1. |
| 22 | **max_uses sigue en 6** (`analista.py:50`) — el cap de búsquedas causó las "brechas mayores" que IA2 cerró con 3 búsquedas | P1 | **A HACER** — subir max_uses. |
| 23 | **Datos rancios fuera de liquidez**: D&A de MKSI es de 2013 (→ sin D&A no hay ebitda_proxy → historia de memoria), antidilutivas 2017, recompras ICHR 2020/22 | P1 | **ABIERTO** — tags alternativos de D&A + no combinar períodos incompatibles en cálculos materiales. |
| 24 | **cited_text en castellano/paráfrasis** ("Ingresos récord de $1.413M" — ningún filing en inglés lo contiene); el chequeo literal no corre (sin citas nativas + omite <25 chars) | P1 | Ligado a #17 (verificar contra el doc SEC resuelve esto de raíz). |
| 25 | **Múltiplos opuestos para el mismo ciclo** (MKSI bear 9x vs ICHR bear 15x); "pérdida permanente" mal usado (es precio en el valle, no pérdida permanente) | BAJO | Juicio del PM, no bug duro (alinea con IA1 #8). |
| 26 | Nota interna pegada al memo de MKSI ("Unit fix (EV in \$B → shares in M)") | TRIVIAL | Limpieza de prompt. |

**Postura LOCK de IA2:** LOCK de la MECÁNICA del Analista (dos turnos · memo persistido · `leer_memo` · EV/liquidez). NO
LOCK de las reglas del Verificador ni de "no ②" hasta tener: (a) **control positivo en PASS**, (b) **PM corrido con la
posición de ICHR**, (c) **varianza de 3 corridas** (mismo prompt, mismo día — si el CAGR oscila ±3-4 pts, cualquier nombre
entre 11% y 19% cruza el hurdle por azar).

---

# SÍNTESIS IA1 + IA2 — plan consolidado (lo que AMBAS endosan)

**Ya hecho:** fix FY (#2, triple convergencia) · criterio de validación corregido · error de probs MKSI (#3).

**P0 — costo cero, quirúrgico (ambas IAs):**
1. Persistir el memo aunque falle la extracción (#11).
2. No rellenar con ceros insumos materiales desconocidos / campos de juicio nullables (#12).
3. Chequeo "mid-cycle > récord de la serie" → marcar (#18).
4. Emitir cash flow YTD + TTM en el pack (#19).
5. Inyectar el hurdle del IPS al Turno 1 (#21) · subir max_uses (#22) · cita literal URL+fragmento (#10).

**P0 — la validación que falta (ambas IAs, necesita crédito):**
6. **Control positivo**: un nombre comprable → ¿sale PASS + VIGENTE? (#16).
7. **Correr el PM** sobre ICHR/MKSI (#4).
8. **Varianza**: 3 corridas mismo prompt mismo día (#15).

**P1 — más trabajo, alto valor, $0 de API:**
9. Verificar los centrales contra el documento SEC vía EDGAR (#17) — resuelve de raíz el "números en la prosa sin verificar" + las citas-paráfrasis (#24).
10. Acceso a evidencia de instrumentos (términos del convertible) (#5) · override vence con filing posterior (#20) · tags D&A (#23).

**NO hacer (ambas IAs explícitas):** ② agente de verificación económica · rediseñar el Analista.

