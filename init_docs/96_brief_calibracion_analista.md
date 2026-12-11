# BRIEF para triangular — CALIBRACIÓN DEL ANALISTA (BORJA, 2026-12-10)

> Para mandar a IAs independientes. **Pregunta central a validar/refutar:** ¿Cómo convertir las proyecciones
> del Analista (escenarios con métrica TERMINAL a N años) en una señal de calibración que, reporte a reporte,
> le diga al PM *"los escenarios base del Analista sobreestimaron el revenue X% en N reportes"* — **sin
> engañar, sin LLM, reusando lo que ya hay**? Es Parte D §4 (doc 95). **No es un gate**: es FEEDBACK sobre la
> calidad del análisis, que el PM usa para descontar o no los números del dossier.

## 1. El diagnóstico (por qué importa)
El PM confía en los números del dossier (escenarios bull/base/bear, P(bull)) sin saber si el Analista tiene un
sesgo sistemático. En la corrida auditada, **39 de 56 fichas tenían P(bull) = la tasa base** (sin visión
diferenciada) — ya lo ataca D5 (variant perception). Pero falta el otro lado: **¿los escenarios que SÍ emite
se cumplen?** Si el base del Analista sobreestima el revenue trimestre tras trimestre, el PM debería saberlo y
descontar. Es el feedback MÁS RÁPIDO sobre la calidad del análisis (trimestral, no a años).

## 2. El principio (y lo que NO es)
Coherente con la directiva del operador (*el PM juzga y decide; el determinismo aporta hechos y límites*): esto
es un **hecho medido** (reportado vs proyectado), no una regla. El PM ve el sesgo histórico del Analista y
decide cuánto pesarlo. **No** bloquea nada, **no** usa LLM (reusa el chequeo XBRL + los escenarios ya
persistidos), **no** espera significancia (se muestra con n + caveat).

## 3. Lo que YA existe (no hay que construir de cero)
| Pieza | Estado |
|---|---|
| Escenarios del dossier (métrica terminal, tipo_metrica revenue/ebitda, años, prob) | `RegistroDecision.escenarios` (snapshot persistido por decisión) |
| P(bull) del Analista + implícita del precio | `prob_bull` / `prob_bull_implicita` en el ledger |
| Revenue reportado point-in-time (XBRL) | `fuente_xbrl` (backbone financiero, tags `revenue`, period FY/Q) |
| Ciclo de resolución de predicciones (falsador/bull al vencer) | `backend/agentes/resolucion.py` + `pendientes()` |
| Arquetipos (para cortar el sesgo por mecanismo) | `underwriting.arquetipo_confirmado` + clasificación |

**El gap:** el escenario base es un PUNTO TERMINAL (métrica a N años), no un camino trimestral; falta definir
CÓMO se compara contra un reporte trimestral, y persistir el revenue_0 (el de partida al momento del dossier).

## 4. Diseño propuesto (default del ingeniero — a validar/mejorar)
### 4.1 Comparar CRECIMIENTO, no niveles
En vez de interpolar el nivel de revenue del base a cada fecha (frágil: ¿lineal? ¿curva S?), comparar tasas:
- **CAGR implícito del base** = (métrica_terminal / revenue_0)^(1/años) − 1, calculado y **persistido al emitir
  el dossier** (revenue_0 = revenue FY del pack en ese momento).
- **YoY reportado** = revenue del trimestre vs el mismo trimestre del año previo (XBRL; el YoY neutraliza
  estacionalidad y no necesita anualizar).
- **Error de calibración** = YoY_reportado − CAGR_implícito (negativo = el base del Analista era optimista).
### 4.2 Agregar por ARQUETIPO (no solo por nombre)
Tabla: arquetipo → error medio + n reportes. "Los bases de *neoclouds* sobreestiman el revenue ~12% (n=5)".
Conecta con el aprendizaje transferible de Parte C §8: el PM lleva el patrón al PRÓXIMO nombre del arquetipo.
### 4.3 Surface al PM (informativo)
Una línea por nombre/arquetipo en el packet. Se MUESTRA con n + caveat de ruido; con n chico, solo informa.

## 5. Preguntas abiertas para la triangulación
1. ¿Comparar **crecimiento** (CAGR implícito vs YoY) o **nivel** (revenue reportado vs camino interpolado)?
   ¿El CAGR implícito-a-terminal es una vara justa para el PRIMER año (curva S: el revenue llega tarde)?
2. Escenarios con `tipo_metrica = ebitda` (no revenue): ¿se calibran igual contra EBITDA reportado, se omiten,
   o se exige revenue siempre?
3. ¿Qué cuenta como "un reporte"? ¿Solo 10-Q/10-K nuevos? ¿Cuántos antes de mostrar la señal (vs mostrar n=1
   con caveat)?
4. ¿Por nombre, por arquetipo, o ambos? ¿El sesgo es del Analista (modelo) o del nombre (idiosincrático)?
5. ¿Qué pasa con dossiers **reutilizados del cache** o **viejos** (el revenue_0 quedó stale)? ¿Se recalibra el
   revenue_0 al refrescar la ficha?
6. ¿Se corrige por **dilución/M&A** (el revenue sube por adquisición, no por la tesis)? ¿Revenue orgánico?
7. ¿La señal debería alimentar algo más que al PM — p.ej. bajar la P(bull) del próximo dossier del arquetipo?

## 6. Qué NO hacer (límites del alcance)
- No un gate ni un cap: el PM decide cuánto descontar.
- No LLM: reusa XBRL + escenarios persistidos.
- No esperar significancia: mostrar con n + caveat.
- No construir base nueva: reusar `RegistroDecision.escenarios` + `fuente_xbrl` + arquetipos.
