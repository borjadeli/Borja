# BRIEF para triangular — MEMORIA DE DECISIONES DEL PM (BORJA, 2026-12-03)

> Para mandar a IAs independientes. **Pregunta central a validar/refutar:** ¿La forma correcta de que el PM
> decida mejor es darle MEMORIA de sus propias decisiones (no reglas nuevas)? ¿El diseño de abajo es el
> mínimo que lo logra, o sobra/falta algo? **No buscamos más límites deterministas** — buscamos mejor juicio.

## 1. El diagnóstico (el hallazgo que dispara esto)

El PM-LLM decide **cada día desde cero**. Recibe el análisis (la ficha/dossier), pero **no recibe lo que él
mismo decidió y pensó antes**. Lo verificamos en el código: `LedgerDecisiones` *registra* cada decisión
(convicción, objeciones del Auditor, falsadores), pero en el momento de decidir de nuevo al PM no se le muestra
nada de ese pasado; el único "historial" que ve es el del loop de reintentos de la misma corrida.

Consecuencia observada en la auditoría de la corrida: MP comprada y recortada al día siguiente; OKLO vendida
"por cara" y después abaratándose; tenencias de un día con tesis a años. **Relectura clave:** buena parte de lo
que se marcó como *mala decisión* puede ser **falta de memoria, no falta de criterio** — es lo que hace
cualquiera que decide cada día sin recordar lo que dijo ayer.

## 2. El principio (y lo que NO es)

Un buen PM humano no se disciplina con reglas: se disciplina **recordando lo que dijo y viendo cómo le fue**.
Entonces la solución es memoria + track record, **no** candados deterministas. Esto es coherente con la
directiva del operador: *el PM juzga el futuro y DECIDE; el determinismo solo aporta hechos reales y límites
duros del IPS*. **Nada de lo de abajo es una regla que bloquee al PM** — es INFORMACIÓN que ve al decidir.
Puede cambiar de opinión cuando quiera; solo lo hace sabiendo qué pensaba antes.

## 3. Lo que YA existe (no hay que construir de cero)

| Pieza | Estado |
|---|---|
| Registro por decisión (acción, convicción en buckets, tesis, falsador) | `LedgerDecisiones.RegistroDecision` |
| Objeciones del Auditor + su resolución (quién tuvo razón) | `ObjecionRegistrada` + `ResolucionObjecion` |
| Falsadores y bulls pendientes que vencen | `ResolucionFalsador` / `ResolucionBull` / `pendientes()` |
| Resultado honesto de cada decisión | **Bloque 1**: NAV fiel + `decision_id` linkea decisión→fills→P&L |
| Feedback "acá está tu cartera y lo que dijiste de cada nombre, decidí en ese contexto" | **Prototipado hoy en `opus_solo` persistente** — el mismo mecanismo va al PM |

**El gap es solo el LAZO**, no el sustrato: (a) alimentar al PM con su pasado al decidir; (b) computar el track
record temprano.

## 4. Diseño propuesto (3 partes — las que nombró la IA externa)

### 4.1 Diario por nombre → inyectado al contexto del PM
Al decidir sobre un ticker, el PM ve su propio historial de ese nombre: cada decisión con **fecha, precio,
convicción, tesis completa, qué lo haría cambiar de opinión (falsador), y cómo le fue después** (retorno de la
posición y **vs. el ETF del sector**, usando el NAV fiel). Construido desde `LedgerDecisiones` + `decision_id`
+ las curvas de las carteras de control (el ETF-del-cuello ya existe, A.2.iii).

### 4.2 Track record que no espera a 2027
Resultado de las decisiones a **1, 4 y 12 semanas**, incluidas **las veces que decidió NO comprar** (la
decisión implícita se loguea por ciclo×nombre — ya contemplado en el spec IA-2 A.3). Incluye el score
**PM vs. objeción del Auditor** (quién acertó). **Caveat honesto de ruido:** con pocos casos es ruido; se
muestra con n y un aviso explícito para que el PM **no sobrerreaccione** a una racha corta.

### 4.3 Ver el razonamiento de ayer al cambiar de opinión
Cuando el PM va a decidir distinto de lo que decidió antes sobre un nombre, se le **muestra qué pensaba** y se
le pide **decir qué cambió**. No es un gate: decide lo que quiera; solo queda explícito el cambio (y se registra
para el track record).

## 5. Preguntas abiertas para la triangulación
1. ¿El diario+track record va en el **prompt del PM** (lo ve al decidir) o como **tool que consulta** cuando
   quiere? (costo de tokens vs. que siempre lo mire).
2. Ventanas 1/4/12 semanas: ¿sirven con el horizonte "tesis a años" o inducen cortoplacismo? ¿Mejor marcar
   solo falsadores vencidos + movimientos materiales?
3. ¿Qué es "le fue bien/mal" sin inducir anclaje al precio de entrada? (¿retorno absoluto, vs ETF sector, vs
   la tesis que escribió?).
4. ¿El "qué cambió" lo juzga alguien (Auditor) o solo se registra?
5. ¿Riesgo de que recordar su pasado lo haga **terco** (no cortar un error por coherencia con lo que dijo)?
   ¿Cómo se equilibra memoria vs. anti-anclaje?

## 6. Qué NO hacer (límites del alcance)
- No agregar reglas/caps que bloqueen decisiones (no es más determinismo).
- No esperar significancia estadística antes de mostrar el track record (se muestra con caveat de n).
- No construir sustrato nuevo donde ya existe (reusar `LedgerDecisiones`, `decision_id`, NAV fiel, carteras de
  control). El trabajo es el LAZO de feedback, no otra base de datos.
