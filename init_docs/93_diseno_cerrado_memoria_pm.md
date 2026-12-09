# PARTE C — Memoria y track del PM (BORJA, CERRADO 2026-12-09)

> Cerrado tras triangular con IA1 + IA2 (convergieron, casi sin contradicciones). Extiende el spec IA-2 de
> medición. **Principio:** la memoria INFORMA al PM, no le quita autoridad — cero gates nuevos, cero agentes
> nuevos, cero base de datos nueva. Todo se construye DETERMINISTA desde el sustrato existente
> (`LedgerDecisiones`, NAV fiel + `decision_id`, falsadores, arquetipos, objeciones del Auditor).

## 0. Corrección del diagnóstico (factual, verificada en código)
El PM NO decide "desde cero total": `runner_semanal._packet_txt` arma `decisiones_previas` (última acción +
tesis[:80] por ticker) y `packet_pm.py:202` las muestra (primeras 12). PERO: (a) es pobre (solo la ÚLTIMA
acción, sin tesis original, sin resultado posterior, sin falsador), y (b) **todo el packet está en un
`except Exception: return "" ` desnudo (`runner_semanal.py:176`) → si falla, el PM decide ciego y nadie se
entera.** → **Fix 0 (independiente, ya):** que falle FUERTE (loguear/alertar) + confirmar que en prod llega.

## 1. Distinción rectora (IA2)
**Memoria ≠ aprendizaje. Consistencia ≠ calidad de decisión.** El diseño debe lograr 3 cosas a la vez:
- **Continuidad** — recordar qué pensó y por qué.
- **Aprendizaje** — distinguir qué de su razonamiento resultó correcto (no solo el P&L).
- **Adaptabilidad** — poder ABANDONAR una tesis sin sentirse obligado a defenderla.
El peor resultado posible: convertir un PM amnésico en uno que **racionaliza errores**. (IA2 puntuó la
protección anti-sesgo 5.5/10 → es la parte a clavar; ver §6.)

## 2. Arquitectura de memoria (3 capas, IA2)
- **Capa 1 — Memoria activa (SIEMPRE en el prompt, ~200-400 tok/nombre relevante):** tesis ORIGINAL de
  entrada (inmutable) · última decisión y fundamento · falsadores pendientes/resueltos · cambios materiales
  desde la última decisión · objeciones del Auditor todavía abiertas. Guardar original + última es clave
  (anti-deriva: si solo ves la última, derivás hasta defender otra inversión).
- **Capa 2 — Track record resumido (SIEMPRE, acotado, ~500-1000 tok):** resultados por tipo de decisión,
  horizonte, arquetipo y n. Formato §5.
- **Capa 3 — Archivo histórico (TOOL bajo demanda):** decisiones completas, tesis anteriores, razonamientos,
  objeciones, contrafactuales.
Híbrido prompt+tool porque justo cuando el PM está MÁS convencido de una tesis nueva es cuando menos
consultaría el historial solo — la capa 1 va obligatoria.

## 3. Orden de presentación del contexto (anti-anclaje, IA2)
1. **Realidad actual** (precio, datos, valuación, riesgos, alternativas de hoy). 2. **Memoria económica**
(tesis anterior, supuestos, falsadores, evidencia nueva). 3. **Resultados históricos** (retornos, contrafactuales,
predicciones resueltas). 4. **Nueva decisión**.
**NO mostrar el precio de compra ni la P&L no realizada en el contexto de decisión** (efecto disposición —
dispara vender ganadores y aferrarse a perdedores). Queda disponible solo para evaluación histórica/reportes.

## 4. Qué es "salió bien/mal" — 3 dimensiones INDEPENDIENTES (IA2), nunca un score único
- **A. Resultado económico vs CONTRAFÁCTUAL** (no P&L absoluto): comprar→conservar caja; aumentar→mantener
  peso; vender→seguir teniendo; rotar A→B vs conservar A. Reusa las carteras de control de A.2. El retorno se
  mide **desde la ÚLTIMA decisión** (resetea el contador: "con el precio de hoy, ¿la tendría?"), no desde la compra.
- **B. Capacidad de selección:** vs ETF del cuello/sector + benchmark amplio (con aviso: el ETF sectorial puede
  diferir mucho del nombre — composición/duración/riesgo).
- **C. Calidad de la hipótesis económica** (lo MÁS importante para una estrategia fundamental): ¿pasó lo que el
  PM dijo que pasaría? Matriz 2D **tesis correcta/incorrecta × retorno +/−** + estado **PENDIENTE**. El
  aprendizaje valioso es "sobreestimé el margen normalizado usando ganancias de pico", no "mis 5 compras
  perdieron → compro menos".
**Requiere:** el diario guarda **predicciones con FECHA** (1-2 por decisión, verificables) — se logra
extendiendo los **falsadores** (ya fechados) para llevar también hitos positivos.

## 5. Track record SIN inducir sobreconfianza (IA2)
Nada de "PM: 67% de aciertos". Tabla por tipo de decisión (comprar/aumentar/recortar/vender/no-comprar) con
**exceso de retorno a 12 sem vs contrafáctual + n**, + hipótesis resueltas/pendientes. Avisos obligatorios:
n chico · episodios correlacionados · mismo régimen de mercado o factor único dominante ("10 decisiones de
fotónica en una corrección del capex de IA ≠ 10 experimentos independientes") · **no mezclar versiones** de
prompt/IPS/arquitectura sin avisar bajo qué condiciones se generaron.
**Ventanas:** registrar 1/4/12 sem + 6/12/24 meses (costo de registrar ≈ 0). Mostrar con el horizonte de la
tesis al lado; 1 sem es timing/mercado, NO calificación de tesis. Carril "mercado" separado de carril "fundamental".

## 6. Anti-terquedad (el punto débil — máxima prioridad de diseño)
- **Tesis original inmutable** + mostrar la condición de cambio que el PM mismo fijó; si se cumplió, aparece
  PRIMERO y visible (es su propio compromiso, no una regla externa).
- **Pregunta desde cero** para toda posición material: *"si hoy no la tuvieras y tuvieras su valor en cash,
  ¿qué peso elegirías dadas las oportunidades de hoy?"* No es regla automática (hay razones válidas para
  mantener lo que no abrirías: costos, liquidez, banda compra/venta), pero fuerza a separar oportunidad de historia.
- **Contar los DOS tipos de error:** "cambié y me costó" Y "mantuve después de que se cumplió mi condición de
  salida y me costó". Mostrar uno solo enseña la lección equivocada.
- El Auditor también ve el diario y puede marcar "seguís sosteniendo X pese a Y".

## 7. Cambios de opinión ("qué cambió") (IA1+IA2)
Se **registra siempre** que haya cambio material (no por 6%→5.8%). El PM PUEDE cambiar sin dato nuevo
(corrección intelectual / otra lectura) — no se exige un filing. El **Auditor interviene selectivamente**
(aperturas, liquidaciones, rotaciones, cambios sustanciales de tesis, o contradecir una predicción propia
aún vigente) y responde UNA pregunta: *"¿la nueva decisión está económicamente justificada vs la anterior y
vs las alternativas de hoy?"* — NO "¿es consistente con su pasado?" (mala función objetivo). Etiqueta sin veto:
"dato nuevo" vs "mismo dato, otra lectura". El track muestra cuánto rindió cada tipo de cambio.
**Atribución PM-vs-Auditor (IA2):** NO usar el retorno posterior como árbitro universal. Separar: predicciones
económicas comprobables (sí tienen ganador objetivo) · objeciones de proceso · advertencias de exposición de
riesgo (una "posición muy grande" puede ser buena advertencia aunque la acción suba).

## 8. Aprendizaje TRANSFERIBLE por mecanismo económico (IA2 §6 — mayor valor a largo plazo)
El puente entre el diario-por-ticker y el track agregado: qué TIPOS de error repite el sistema (cíclicas sobre
márgenes de pico; neoclouds subestimando capex/dilución; recortes prematuros post-earnings). Tabla agregada por
**arquetipo · tipo de decisión · motivo económico · resultado de la hipótesis · retorno relativo · nº de
episodios independientes**. La memoria por ticker evita repetir el error con ICHR; la memoria por MECANISMO lo
evita con el próximo nombre de subsistemas de semis que nunca vio. Reusa arquetipos/falsadores/clasificaciones
existentes. NO genera reglas automáticas — el PM recibe el patrón y decide si aplica.

## 9. No-compras: episodios, no ciclos (IA2)
Registrar todos los ciclos, PERO evaluar por **episodios de decisión** (agrupar repeticiones de la misma tesis:
20 días de no-comprar RKLB ≠ 20 observaciones). Distinguir estados: `NO_COMPRAR` (evaluada y descartada) ·
`DIFERIR` (interesa, falta evidencia/precio) · `NO_EVALUADA` · `NO_ELEGIBLE` (IPS) · `NO_PRIORIZADA`. Esto
**corrige** el "logueá la decisión implícita de TODOS los nombres" del spec IA-2 A.3.

## 10. Narrativa por decisión (pedido del operador — estilo "AI Finance Labs")
Cada decisión material genera un **resumen en prosa** (el artefacto que hoy falta): TL;DR · por qué compró/vendió ·
tesis + ancla de valuación · **qué me haría estar equivocado** (falsador) · **próximo test con fecha** (catalizador) ·
retorno esperado. **Es la entrada del diario renderizada** — misma data de Capa 1, para transparencia/auditoría.
Para rotaciones, el contrafáctual explícito ("vendí A que rinde X esperado, compré B que rinde Y").

## 11. Diseño experimental (IA2 §8) — opus_solo TAMBIÉN con memoria
Factorial: A=Opus sin memoria · B=Opus con memoria · C=BORJA sin memoria · D=BORJA con memoria.
D−B = aporte del comité con ambos con memoria (la comparación indispensable). **`opus_solo` persistente (A.2.ii)
toma el MISMO mecanismo de memoria que el PM** → control y PM difieren solo en el comité. A y C (sin memoria) =
ablaciones SELECTIVAS sobre decisiones materiales, no las 4 celdas a diario (presupuesto). Hipótesis a testear:
quizá buena parte del valor esperado del comité se logra solo con memoria+continuidad en un buen modelo
individual — no sería un fracaso, sería un hallazgo para SIMPLIFICAR.
**Métricas de PROCESO (en semanas, no años):** cambios de opinión sin dato nuevo ↓ · rotación ↓ · tenencia
mediana vs horizonte de la tesis ↑ · % de cambios justificados con dato nuevo ↑. Correr `pm_sin_memoria` en
sombra para tener contra qué comparar.

## 12. Orden de implementación (IA2; no bloquear la memoria esperando el track completo)
1. **Fix 0** (independiente): el `except` mudo del packet falla fuerte + confirmar prod.
2. **Cerrar el lazo (Capa 1):** inyectar tesis original + última decisión + falsadores + objeciones desde
   `LedgerDecisiones`, en el orden anti-anclaje de §3, sin precio de entrada/PnL no realizada. + narrativa §10.
   Mismo mecanismo a `opus_solo`.
3. **Feedback económico (Capa 2):** retornos + contrafactuales desde el NAV fiel, incl. no-compras (episodios §9).
4. **Registrar cambios de opinión** (§7) con la etiqueta del Auditor.
5. **Aprendizaje agregado** (§8) a medida que vencen las predicciones.
6. **Medir valor incremental** (§11): vs opus_solo con memoria; ablaciones después.

## 13. Lo que NO se hace
Nuevos gates/caps · nuevos agentes · nueva base de datos · esperar significancia estadística para mostrar el
track (se muestra con caveat de n) · reconstruir sustrato que ya existe. El trabajo es el LAZO de feedback.
