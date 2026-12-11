# D4 — Calibración del Analista (BORJA, CERRADO 2026-12-10)

> Cerrado tras triangular IA1 + IA2 (convergieron fuerte, sin contradicciones de fondo — como doc 82, sin IA3).
> Briefs: doc 96. **Las dos IAs RECHAZARON el default del ingeniero** ("CAGR terminal vs YoY = error de
> calibración") con el mismo argumento, y verificado contra el repo: el default medía lo que NO es común y daba
> señal engañosa. Principio intacto: hecho MEDIDO, sin LLM nuevo, sin gate, NUNCA ajusta P(bull)/score/zona/pesos.

## 0. Lo que se verificó en el repo (no de memoria)
- **82% de los escenarios base son EBITDA, no revenue** (cache: 53 EBITDA / 11 revenue). → calibrar solo revenue
  cubre 1/5. EBITDA se trata en sus términos.
- **`margen_terminal_pct` cargado: 0/65** y **claims `declaracion_empresa` (guía): 0/65.** → la descomposición
  revenue/margen (IA1) y "base − guía de management" (IA1) **NO son viables hoy**: dependen de output que el
  Analista no emite. Se DIFIEREN hasta que los emita (y se mide la cobertura antes de darlos por buenos).
- **`arquetipo_confirmado` vacío: 23/65** → no es clave de agregación confiable sola; fallback a clase/cuello.
- `RegistroDecision.escenarios` existe solo para nombres que el PM TOCÓ → **sesgo de selección + duplicación**
  (el mismo dossier usado N veces contaría N). El 2.01 (M&A) ya lo detecta `data_pack.py`.

## 1. El error del default (por qué se rechazó)
El escenario base es un PUNTO TERMINAL (métrica a T años), no un camino. Tres trayectorias que terminan en el
MISMO terminal (los tres Analistas ACIERTAN) dan, al año 1, "errores" de −26pp / 0 / +34pp con el método del
brief. **Eso no es calibración, es trayectoria** — y penalizaría sistemáticamente a los arquetipos de ramp-up
tardío (pre-revenue, infra en rampa, cíclicas de mitad de ciclo), que son el corazón del universo de BORJA.

## 2. Diseño cerrado — DOS señales distintas (IA2 §3), nunca mezcladas
### D4-A · Seguimiento de TRAYECTORIA (disponible YA, desde los escenarios terminales que ya existen)
No es "error". Es **cuánto cambió la EXIGENCIA** para alcanzar el escenario original (se conecta con el *burden*
que BORJA ya usa):
- Al emitir: `g₀ = (R_T / R₀)^(1/T) − 1`.
- Tras cada reporte: `g_restante = (R_T / R_t)^(1/(T−t)) − 1`, y `Δg = g_restante − g₀`.
- `R₀` = **revenue TTM conocido al emitir** (NO el FY — IA2: una empresa en rampa tiene FY ≪ TTM en diciembre →
  el FY infla el CAGR implícito), congelado. `R_t` = TTM comparable al reporte. `R_T`/`T` = terminal original.
- Interpretación: "alcanzar el base ahora exige +6,3pp de crecimiento" → NO "la tesis está falsada".

### D4-B · CALIBRACIÓN verdadera (requiere una predicción EXPLÍCITA)
No hay forma matemática de deducir la proyección del año 1 del terminal sin suponer una curva. → **extensión
mínima del output del Analista (convergencia IA1+IA2): un campo `checkpoint_12m`** {tipo_metrica, valor,
period_end}, emitido en la llamada habitual (sin LLM nuevo, sin agente nuevo). Al publicarse el resultado
comparable: `e = (R_real − R_proyectado) / R_proyectado`. Solo ESTO habilita decir "sobreestimó X%".
- Si el operador NO quiere tocar el Analista: solo D4-A para intermedios + D4-B al vencer el TERMINAL.
- Se construye el código de D4-B YA; da DATOS recién cuando el Analista empiece a emitir el checkpoint.

## 3. Unidad de análisis = PRONÓSTICO ÚNICO, snapshot al EMITIR (IA1+IA2, el punto más importante)
Evento append-only de **emisión del pronóstico ANTES de que el PM decida** (no `RegistroDecision`). Mata el
sesgo de selección (se puntúa TODO lo que el Analista emitió, lo compre o no el PM) y la duplicación.
- **Vintages / anti "moving the goalposts":** un dossier cacheado usado N veces = UN pronóstico (dedup por
  `dossier_hash`/hash del escenario). Un re-análisis que cambia el escenario = NUEVA versión con su propio reloj;
  **la versión vieja se sigue puntuando contra el período en que estuvo vigente, no se reescribe.** Actualizar
  precio ≠ nuevo pronóstico.
- Snapshot inmutable: `forecast_id · ticker · dossier_hash · issued_at · analyst_model · analyst_method_version ·
  arquetipo (congelado) · scenario · metric · metric_basis (TTM_USD) · metric_0 + period_end + known_at ·
  metric_terminal + terminal_period_end · checkpoint_12m`. El `model`/versión es el del DOSSIER, no el de la
  decisión del PM.

## 4. EBITDA y métricas (IA2 §2)
Calibrar la variable que determina el valor, no exigir revenue:
- revenue > 0 → crecimiento requerido + error relativo.
- EBITDA > 0 y **definición reconciliable con XBRL (op. income + D&A, GAAP-derivado)** → mismo método.
- EBITDA ≤ 0 o ~0 → error ABSOLUTO, no CAGR (`NOT_APPLICABLE` para el CAGR).
- EBITDA **ajustado** (no reconcilia con XBRL) → `NOT_COMPARABLE`.
- pre-revenue → hitos, revenue frecuentemente N/A.
- **XBRL ausente → `UNKNOWN`. NUNCA se imputa cero ni se declara error ni entra al denominador** (IA2: no heredar
  la política de "resolver por silencio" de `resolucion.py`).

## 5. Reporte válido (IA2 §3) + M&A/dilución (IA2 §6)
- Reporte = período fiscal único, `filed` POSTERIOR a la emisión, cuyo período el dossier NO conocía (el primer
  reporte tras el dossier del 3-dic es el PRÓXIMO, no el Q3 que ya estaba en el pack). Valor FIRST-reported (no
  re-expresado). Dedup: misma presentación / mismo 10-Q reprocesado / refresh de precio / repetición del PM = NO
  cuentan. Q4 = FY − 9M.
- No mezclar pronósticos a 12m con pronósticos a 1 semana (distinta dificultad) → separar por horizonte.
- M&A material (8-K 2.01 entre emisión y reporte) → la observación se marca **inorgánica** y sale del agregado
  orgánico. NO reconstruir revenue orgánico del XBRL (más errores que los que resuelve). Dilución NO corrige el
  revenue consolidado: se mira aparte como revenue/EBITDA por acción (informativo).

## 6. Agregación (IA2 §6) + habilidad vs sesgo (IA1+IA2)
- **Sesgo medio** (optimista/conservador) + **MAE relativo** (precisión) + **mediana** (robusta). Reportar los
  tres: un Analista con errores +30/−30 tiene sesgo 0 pero es peor que otro con −5/−5.
- **Agregar por EMPRESA primero, después por arquetipo**, en horizontes comparables → que una empresa con muchos
  reportes/versiones no domine. Mostrar **n de empresas distintas**, no solo n de observaciones.
- Claves: **por nombre** (deterioro de tesis), **por arquetipo** (transferencia de mecanismo, `arquetipo_
  confirmado` congelado; arquetipo ≠ sector), **por modelo/versión del Analista** (¿mejoró tras un cambio?).
- **Habilidad ≠ sesgo:** vara ingenua obligatoria — ¿el Analista le gana a extrapolar (revenue del mismo período
  del año previo / continuación del TTM)? + **rank-correlation** entre crecimiento proyectado y realizado entre
  nombres (IA1: con 50+ nombres sale en 1-2 trimestres, mucho antes que el sesgo por arquetipo). Si ordena bien,
  sirve aunque esté sesgado (el PM descuenta el nivel).

## 7. Surface (informativo — IA2 §6, conserva autoridad del PM)
Bloque `ANALYST CALIBRATION` en el packet: tabla por arquetipo (sesgo/MAE/n + n empresas + caveat de correlación)
+ trayectoria por tenencia (`CAGR base / CAGR requerido restante / Δexigencia`). Feedback TAMBIÉN al Analista (su
historial por arquetipo en su próxima llamada — el lugar más barato para corregir) y al Auditor. **NUNCA** baja
P(bull) ni toca score/zona/pesos/gate automáticamente.

## 8. Orden de implementación
1. (ahora) snapshot inmutable del pronóstico al EMITIR + stores append-only (`pronosticos`/`observaciones`).
2. (ahora) motor D4-A (trayectoria/burden) + EBITDA/UNKNOWN + agregación sesgo/MAE/mediana por-empresa→arquetipo
   + baseline ingenuo + rank-correlation. Puro, testeado.
3. (ahora) campo `checkpoint_12m` en el schema + tool + prompt del Analista (habilita D4-B; da datos a futuro).
4. (ahora) evaluación al llegar XBRL nuevo + surface en el packet + feedback al Analista/Auditor.
5. (diferrido, 0% cobertura hoy) descomposición revenue/margen (`margen_terminal_pct`) + base − guía
   (`declaracion_empresa` numérica) — cuando el Analista los emita y se mida la cobertura.

## 9. Tests de aceptación (IA2 §7 — imprescindibles)
Mismo dossier en N corridas → 1 pronóstico · mismo reporte 2× → 1 observación · dossier actualizado tras earnings
→ no puede predecirlos retro · revenue inicial revisado → snapshot intacto · aceleración tardía → mayor exigencia
restante, NO error · EBITDA inicial ≤0 → CAGR NOT_APPLICABLE · EBITDA ajustado vs contable → NOT_COMPARABLE ·
XBRL ausente → UNKNOWN sin penalizar · pronóstico de empresa nunca comprada → SÍ entra al histórico del Analista ·
modelo del Analista cambia → resultados separados por versión · horizontes distintos → no se agregan ·
arquetipo cambia después → se conserva el original. **+ test BORJA: D4 NO modifica score/clasificación/zona/
P(bull)/pesos/gate — estrictamente informativo.**

## 10. Lo que NO se hace
No gate/cap · no LLM nuevo · no auto-ajuste de P(bull)/score/zona · no imputar cero por dato faltante · no heredar
"resolver por silencio" · no reconstruir revenue orgánico del XBRL · no mezclar FY/TTM/períodos sin alinear la
ventana · no una base nueva donde el ledger/cache alcanzan (pero SÍ snapshotear al emitir).
