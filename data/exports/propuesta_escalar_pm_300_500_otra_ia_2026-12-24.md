# Propuesta de otra IA: diseño del PM para escalar a 300–500 empresas (24-12-2026)

> **Estado:** guardada, SIN evaluar. El operador la trajo de otra IA el 24-12 y pidió verla **después de auditar la
> corrida C del PM** (la del 24-12 con A+B aplicados).
> **Ojo al evaluarla:** está escrita sobre `ea543ad`, ANTES de A (a268564) y B (56a00e4). Varias cosas que pide ya
> están hechas: cargas de factor antes del packet (A5), US$ en el packet (A7), una sola mesa (B4), Auditor con
> porqué del tamaño y mejor alternativa (B5), catalizadores con fecha en el dossier (B6). Lo nuevo de fondo es el
> índice compacto + `leer_dossier(ticker)` + el experimento de formato/orden/escala.
> Texto tal como lo pegó el operador (dos partes: la conversación y el brief para el coder).

---

## Parte 1 — Conversación con la otra IA

Sí, con la arquitectura actual de BORJA, creo que a medida que aumentes la cantidad de fichas va a crecer el riesgo de que el PM tome peores decisiones. Y es algo que resolvería antes de llegar a las 200 o 300 empresas.

Pero al mismo tiempo, me interesa muchísimo que BORJA tenga cada vez más empresas analizadas. Es fundamental para encontrar oportunidades de inversión.

Son dos cuestiones que hay que compatibilizar.

### 1. ¿Cuál es el problema de tener tantas empresas?
Hay un fenómeno estudiado en los LLM llamado context rot. A medida que aumenta la cantidad de información que recibe el modelo, puede deteriorarse su capacidad para recuperar, relacionar y ponderar correctamente esa información.

Incluso existe evidencia de que la posición de un dato dentro del contexto puede afectar la atención que recibe. Anthropic reconoce expresamente este problema en sus recomendaciones de diseño de agentes. ACL Anthology

Que Opus tenga capacidad para procesar cientos de miles de tokens tampoco garantiza que razone igual de bien sobre todos ellos.

En la última auditoría de BORJA encontramos aproximadamente 100.000 tokens para 60 empresas.

Si mantenés el formato actual, una extrapolación lineal orientativa sería la siguiente.

| Empresas analizadas | Tokens aproximados |
|---|---|
| 30 | 50.000 |
| 60 | 100.000 |
| 100 | 167.000 |
| 200 | 333.000 |
| 300 | 500.000 |
| 500 | 833.000 |

El crecimiento real dependerá de cuánto contenido sea fijo y cuánto corresponda a cada empresa.

### 2. ¿Qué problemas concretos puede generar en BORJA?
Me preocupan especialmente cinco.
- Superficialidad. Que el PM termine mirando retorno esperado, downside y clasificación, sin entender suficientemente el negocio.
- Sesgo de posición. Que preste más atención a las primeras empresas de la mesa.
- Pérdida de conexiones. Que no detecte que cinco empresas aparentemente diferentes dependen del mismo supuesto económico.
- Inercia. Que termine manteniendo las posiciones existentes porque evaluar todas las alternativas resulta demasiado complejo.
- Dependencia excesiva del Analista. Que acepte las conclusiones de las fichas sin desarrollar suficiente juicio independiente.

Este último punto me preocupa especialmente porque puede terminar desvirtuando toda la filosofía que venimos construyendo.

Además, hay otro problema financiero. Cuantas más empresas analices, mayor es la posibilidad de que alguna aparezca extraordinariamente barata simplemente por un error de estimación del Analista.

### 3. ¿Cómo diseñaría yo el PM para escalar?
Me inspiraría en cómo trabaja un gestor profesional con un equipo de analistas.

El PM debería tener acceso a toda la investigación, pero consumirla con distintos niveles de profundidad.

| Nivel | Información | Empresas |
|---|---|---|
| 1. Universo | Resumen ejecutivo comparable de cada empresa | Todas |
| 2. Evaluación | Dossier estructurado completo | Las que el PM considere relevantes |
| 3. Convicción | Memo profundo, razonamiento y evidencia original | Las decisiones materiales |
| 4. Cartera | Comparación relativa, riesgos comunes, tamaños y caja | Posiciones y alternativas finales |

Lo importante es que sea el propio PM quien decida qué empresas quiere investigar en profundidad.

No pondría un algoritmo que seleccione las 20 de mayor retorno esperado, porque volveríamos a introducir determinismo en la selección.

**¿Qué debería contener el resumen ejecutivo de cada empresa?**
Le daría aproximadamente 150-250 tokens por empresa, procurando preservar lo siguiente.
- Negocio y posición competitiva.
- Calidad del management y antecedentes.
- Situación financiera y necesidades de financiación.
- Oportunidad futura y mecanismo de captura de valor.
- Qué descuenta el precio.
- Retorno esperado y escenarios.
- Principal mecanismo de pérdida permanente.
- Diferencia con el consenso.
- Próximo catalizador.
- Incertidumbres relevantes de la evidencia.

Con 300 empresas y 200 tokens por empresa, tendrías una primera lectura de 60.000 tokens, considerablemente inferior al paquete actual de 60 empresas.

Después el PM podría profundizar libremente mediante herramientas como leer_dossier(ticker) y leer_memo(ticker). Esta última ya existe en BORJA.

### 4. ¿Cómo comprobaría si realmente está perdiendo capacidad?
Haría un experimento antes de modificar sustancialmente la arquitectura.

Tomaría las 60 fichas actuales, congelaría precios y datos y ejecutaría varias veces el PM.

| Experimento | Qué buscaría comprobar |
|---|---|
| Mismas 60 fichas, mismo orden | Consistencia natural del modelo |
| Mismas 60 fichas, distinto orden | Sesgo de posición |
| 60 fichas actuales con input compacto | Efecto de reducir contexto |
| 60 fichas más 60 alternativas adicionales | Capacidad de mantener la calidad del razonamiento |
| 60 fichas con acceso bajo demanda a los dossiers | Calidad de la selección y profundidad |

Evaluaría especialmente si identifica las mismas oportunidades, si reconoce los mismos riesgos, si cambia injustificadamente de opinión y si puede defender las empresas que decidió dejar afuera.

No tenemos todavía evidencia experimental suficiente para afirmar que BORJA ya está saturado con 60 empresas.

### 5. Mi recomendación para BORJA
Seguiría aumentando agresivamente la cobertura de empresas, pero rediseñaría la forma en que el PM consume la investigación.

Personalmente, me gustaría que BORJA llegara a tener 300-500 empresas profundamente analizadas y actualizadas.

Eso podría convertirse en una de sus mayores ventajas competitivas. Tener un universo amplio permite encontrar oportunidades poco conocidas, comparar negocios entre industrias y evitar comprar una empresa mediocre simplemente porque es lo mejor que se investigó hasta el momento.

Lo que evitaría es que cada nueva empresa implique que el PM tenga que volver a leer toda la investigación acumulada en cada decisión.

Mi objetivo sería que BORJA tenga la cobertura de un departamento de research institucional y que el PM conserve la capacidad de razonar con la profundidad de un gestor concentrado.

> (Operador: "ok mandame la propuesta de diseño así se la paso a mi coder")

Te preparé la propuesta completa, lista para pasarle a tu coder.

Incluye:
- Arquitectura para escalar a 300–500 empresas.
- Diseño de los cuatro niveles de lectura del PM.
- Ejemplos concretos de fichas compactas de ICHR y MKSI.
- Tratamiento del management, historial y asignación de capital.
- Cambios específicos por archivo del repositorio.
- Texto exacto del nuevo prompt.
- Experimento comparativo para comprobar si mejora la calidad de las decisiones.

Le pediría que implemente primero una versión experimental, manteniendo la actual para comparar ambas sobre las mismas empresas y precios.

Respeté el principio fundamental de BORJA. El PM sigue decidiendo qué investigar, qué comprar, cuánto invertir y cuándo esperar. Sin rankings vinculantes ni filtros deterministas nuevos.

---

## Parte 2 — Brief para implementación

**BORJA | Diseño del PM para ampliar la cobertura a 300–500 empresas**
Brief para implementación · 24/12/2026 · ADVISORY
Base revisada borjadeli/Borja · ea543ad · rama destete-v2-fase3

### Pedido al coder
Implementá una versión experimental de la entrada del Portfolio Manager que le permita ver todas las empresas, elegir cuáles profundizar y comparar los destinos del capital. El objetivo es que ampliar la cobertura mejore el conjunto de oportunidades sin degradar la calidad del juicio.

El primer entregable es una comparación reproducible sobre un corte congelado, empezando por las 60 fichas del piloto o un corte equivalente. Mantené la ruta actual disponible y la experimental fuera de la ejecución habitual hasta evaluar los resultados. Usá el mismo PM, los mismos análisis, la misma valuación por acción y el mismo IPS.

La prueba decisiva es si el PM descubre una alternativa atractiva aunque esté en el medio de la lista y fuera de zona, y si encuentra evidencia que podría hacerle cambiar de opinión antes de asignarle capital. Puede terminar eligiendo esperar. No hay una cartera correcta prefijada.

### Alcance del primer cambio
- Reemplazar la presentación repetida de las fichas por una mesa completa y comparable. Habilitar la lectura del dossier estructurado por ticker y conservar la del memo íntegro.
- Armar el riesgo conjunto con las cargas disponibles antes de llamar al PM. Mantener la misma evidencia durante la propuesta y la réplica.
- Registrar qué pudo ver el PM, qué abrió y qué quedó sin consultar. Comparar calidad, costo y estabilidad de la decisión.
- Dejar intactos el Analista, la generación de deeps, el mecanismo de valuación, las probabilidades, el IPS y la autoridad del PM. Sin clasificador nuevo, cortes de retorno, tamaño predeterminado, cupos de lectura ni selección automática de las primeras N empresas.
- Evitar otra llamada de IA por empresa. El primer prototipo debe construirse con la información ya guardada. Si falta un dato, identificar la brecha.

### 1. Diagnóstico medido
En el anexo B del 23/12 conté 396.309 caracteres entre las líneas 7 y 2031 del mensaje de usuario. El brief de la corrida estima aproximadamente 100.000 tokens. Los porcentajes de esta tabla corresponden a caracteres.

| Parte del mensaje | Caracteres | Proporción |
|---|---|---|
| 60 dossiers resumidos, líneas 1000–2017 | 262.793 | 66,3% |
| Tenencias, banca y radar, líneas 395–817 | 82.726 | 20,9% |
| Novedades y vendidas, líneas 79–394 | 25.079 | 6,3% |
| Resto del mensaje y separadores | 25.711 | 6,5% |

La mesa inicial exhibía 59 acciones. La ficha vigente de 034020.KS aparecía después, entre las no comprables, por su zona SALIDA. Sigue siendo necesario mostrar por separado el permiso operativo y la opinión de valor. También se cortaba el falsador de SMCI en la memoria mientras se repetían observaciones del Verificador.

Esta evidencia muestra dónde se puede reducir texto. No prueba que el modelo haya elegido mal por exceso de contexto. El experimento del §6 debe distinguir ese efecto de los cambios en el prompt y de la variabilidad propia del PM.

### 2. Qué recibe el PM y en qué orden
Usar la conversación actual del PM para consultar las herramientas. Los cuatro niveles siguientes son momentos de lectura. No requieren cuatro agentes ni cuatro decisiones independientes.

| Nivel | Contenido | Cómo se accede |
|---|---|---|
| 1 · Panorama | Estado de cartera, memoria activa, riesgo conjunto y una fila comparable por empresa | Mensaje inicial |
| 2 · Análisis estructurado | Dossier completo disponible para decidir, evidencia, financiación, correcciones y eventos de un nombre | leer_dossier(ticker) |
| 3 · Razonamiento | Memo íntegro del Analista, supuestos, contexto y argumentos | leer_memo(ticker) existente |
| 4 · Cartera | Alternativas consideradas, tamaños, caja, riesgo compartido y plan de revisión | validar_ips y emitir_decision existentes |

#### 2.1 Apertura del mensaje
1. Corte y cartera. Fecha y hora reales del corte, moneda base, patrimonio, posiciones, pesos efectivos, efectivo disponible y límites conocidos. Separar remuneración efectiva de la caja y tasa de referencia. ETF únicamente como benchmark.
2. Qué exige atención hoy. Para cada posición, tesis de entrada, qué cambió desde la última decisión, falsador vigente completo y condición de salida. Incluir alertas de supervivencia, vencimientos y cambios de estado con identidad y fecha. Una posición sin ficha sigue visible. Si la memoria anterior dice «pendiente de deep» y ya existe ficha, distinguir antecedente y estado actual.
3. Riesgo de cartera. Usar las funciones existentes de exposición y pérdida por supuesto. Identificar datos ausentes y fecha de las cargas. La ausencia del bloque de riesgo no equivale a una cartera diversificada.
4. Universo. Incluir todas las fichas vigentes y posiciones una sola vez en la mesa. Mantener un índice separado de fichas restantes, con motivo del estado y posibilidad de revisión, y conservar las vías existentes para pedir investigación. Un ticker no debe desaparecer por su zona, su retorno, su puesto o una unión fallida entre ficha y caché.

#### 2.2 La fila que permite descubrir oportunidades
Usar una leyenda común, unidades explícitas y orden estable por ticker para el prototipo. Variar el orden en las pruebas. Mantener la misma estructura informativa para tenencias y empresas con peso cero. Precio de referencia de la ficha y zona, si se conservan, van al final como información auxiliar.

| Información de la fila | Procedencia o tratamiento |
|---|---|
| Ticker, peso, fecha del deep, vigencia, calidad de verificación, restricciones conocidas | Posición efectiva, Ficha, VerificationReport y contexto del ciclo. Separar «sin dato» de «impedido». El permiso final sigue en el gate. |
| Negocio y ventaja competitiva | negocio_y_posicion o tesis_resumen. Incluir el mecanismo concreto de captura de valor. |
| Management e historial | Evidencia específica sobre ejecución, asignación de capital, dilución, gobierno, sucesión o comportamiento en el ciclo anterior, cuando esté disponible. Aplicar correcciones del Verificador con su fecha. |
| Qué exige el precio y qué ve distinto el Analista | puente.exige_el_precio, variant.vista_propia y el hecho que resolvería la diferencia. Identificar cuando falta consenso comparable. |
| Distribución de resultados | Precio con moneda de valuación, plazo, valores por acción y probabilidades bull/base/bear, CAGR del valor esperado y caída adversa. Usar el puente vigente sin recalcularlo. |
| Financiación y pérdida permanente | Información de invertibilidad, underwriting.permanent_loss_mechanism y banderas relevantes. Preservar las condiciones que distinguen financiación disponible de financiación requerida. |
| Próximo cambio de información | Próximo evento con fecha si existe, falsador decisivo, cambio desde el análisis y supuestos compartidos. Identificar documentos posteriores pendientes de lectura. |

Como punto de partida, apuntar a una media de 150–250 tokens por empresa. Es una estimación para medir el formato. Cuando una condición, cifra o negación se pierde al acortar, priorizar la fidelidad. Evitar recortes ciegos como texto[:140]. Elegir cláusulas completas de los campos ya estructurados. Si el detalle queda en el expediente, señalizar el tema y dónde consultarlo.

Management e historial. En la versión revisada, Dossier no tiene un campo dedicado que garantice un historial directivo completo. No inferir calidad a partir de PASS, del desempeño bursátil o de la ausencia de flags. Si solo existe prosa, indicar «ver memo» y conservar cualquier corrección explícita. Si el dato falta también allí, registrar «sin evidencia». Medir por separado cuántas fichas tienen información recuperable y cuántas requieren mejorar el research en el futuro. La falta de campo no cambia automáticamente la elegibilidad ni el peso.

#### 2.3 Ejemplo de salida para dos alternativas comparables
Ejemplos editoriales construidos con el anexo B, ICHR y MKSI. Ilustran el nivel de información deseado. El render real debe derivarse de los objetos congelados. Los pesos corresponden al anexo B y los valores por acción están en USD.

ICHR · peso 2% · REVIEW documental 0/6 · 18 dic. Integrador WFE de bajo margen. El mix propietario puede mejorar rentabilidad. Precio 28,86 · 3 años · bull 76,18 (25%) · base 51,33 (50%) · bear 12,66 (25%) · CAGR 18,38% · caída 56,12%. Para 15% anual exige EBITDA de unos 161 M a 11×. La normalización en 150 M ya supera el récord de 121 M. Caja y revolver dan margen frente a retrasos. Al revertir el mix, el EBITDA podría caer a 45 M. Vigilar margen bruto no GAAP <14% dos trimestres. Semis 1 · capex IA 0,5. Management y diferencia con consenso por revisar en el expediente.

MKSI · peso 0% · REVIEW documental 0/6 · 18 dic. Componentes con propiedad intelectual, margen bruto del 47% y deuda. Precio 195,13 · 3 años · bull 392,65 (25%) · base 301,70 (50%) · bear 121,98 (25%) · CAGR 12,73% · caída 37,49%. Para 15% anual exige EBITDA de unos 2.100 M a 11× frente a 1.750 M de mitad de ciclo. La tesis depende del flujo libre y el desapalancamiento tras Ophir. Riesgo de covenant en el valle y refinanciación en 2030. Vigilar margen EBITDA ajustado <25% dos trimestres. Semis 1 · capex IA 0,5 · costo de capital 0,5. Management y diferencia con consenso por revisar en el expediente.

La mesa debe permitir descubrir que ICHR y MKSI dependen en parte del mismo ciclo, y que la hipótesis de normalización y la fortaleza financiera son diferentes. La elección sigue abierta.

### 3. Herramientas y corte de información
**Una sola herramienta nueva de lectura**
```json
{
  "name": "leer_dossier",
  "description": "Consultá el análisis estructurado y la evidencia de un ticker en el corte actual. Podés consultar posiciones, alternativas descartadas y nombres en revisión.",
  "input_schema": {
    "type": "object",
    "properties": {"ticker": {"type": "string"}},
    "required": ["ticker"],
    "additionalProperties": false
  }
}
```
- Resolver el ticker contra el índice inmutable de la corrida. Normalizar mayúsculas y espacios, conservando puntos y ceros iniciales. La herramienta devuelve texto en el formato que ya consume conversacion_tools.
- Incluir identidad, estado, corte y versión disponible. Devolver los campos estructurados del análisis, con escenario y supuestos, underwriting, variante, catalizadores, financiación, dilución, instrumentos, falsadores primario y secundarios, fuentes y controles de los claims, verificaciones, ajustes de balance, novedades posteriores y memoria pertinente. Evitar repetir el memo íntegro.
- Reutilizar _render_dossiers para un ticker como base. Hoy es un resumen y hay que completar los campos disponibles que deja afuera. Conservar explícitamente los datos históricos del memo como históricos si difieren del puente vivo. No crear un segundo motor de valuación.
- Mantener leer_memo(ticker) para la prosa original. Informar si falta o está incompleta. Poder abrir directamente un memo o contrastar varios tickers en el mismo turno. Si el emisor final y una lectura llegan juntos, esa lectura no puede contarse como evidencia recibida por el PM.
- Un ticker desconocido, un dossier ausente o una versión no conciliada deben dar una respuesta explícita y trazable. No consultar la web, refrescar el análisis ni sustituir silenciosamente el expediente por una versión posterior. Las herramientas no crean órdenes, deeps ni flags.

**Consistencia de la sesión**
Construir una sola vista de lectura con los objetos en memoria después de persistir el research nuevo, o al empezar el despertar --solo-pm. Reutilizar fichas, caché, veredictos, fechas, precios, divisas, cargas y memoria en la mesa y ambas herramientas. La nueva decisión tras una objeción debe ver el mismo corte y poder recuperar las mismas fuentes. Reenviar motivo, propuesta, alternativa y evidencia pertinente a la objeción. Una llamada previa a la herramienta no garantiza que su contenido esté en la nueva conversación.

Conservar las comprobaciones de seguridad y vigencia que el gate realiza al autorizar. Si hay un dato invalidante posterior, explicitar el cambio de estado. No mezclar un precio nuevo con el razonamiento del corte anterior sin indicarlo.

**Qué se retira del mensaje inicial**
Sacar el bloque global DOSSIERS VIGENTES, la repetición de la cartera y las listas paralelas de banca y radar cuando la mesa cubra su contenido. Mostrar una sola vez los flags que requieren respuesta con su identificador completo. Conservar las correcciones que modifican la interpretación de un dato, incluso si la empresa figura PASS.

Agrupar novedades idénticas por emisor y hecho. Conservar fecha, tipo de documento y origen. Para tenencias, eventos vinculantes y alertas activas, mostrar la sustancia desde el inicio. Las demás novedades pueden consultarse con el dossier, con indicación visible de que existen. Mantener las condiciones de reapertura y solicitudes pendientes sin duplicar titulares ni presentar encargos históricos como estado actual.

### 4. Cambios concretos en el repositorio

| Archivo y punto de intervención | Cambio propuesto |
|---|---|
| runner_semanal.py · armado del packet y ciclo de decisión | Reutilizar el mapa de fichas y el caché del ciclo. Adelantar el completado de cargas de L547–550 a antes de L478. En solo-PM, research.decisiones está vacío. En semanal, combinar lo fresco con la cobertura existente sin promover un dossier viejo. Pasar la vista de lectura al PM también en las réplicas. |
| packet_pm.py · resumen y puente y mesa y render | Producir una fila por ticker a partir de la unión de fichas y tenencias, antes de agrupar por zona. Reutilizar el puente, incorporar moneda y plazo, poner el riesgo conjunto al principio. Conservar aparte el inventario sin ficha y las causas de revisión. Evitar que el texto redondeado reemplace pesos o importes originales. |
| pm.py · lectura y mensaje y herramientas | Registrar leer_dossier junto a leer_memo. En el modo compacto retirar la interpolación masiva de L249. Mantener el bloque estable cacheable y el feedback variable. La salida sigue siendo PMDecision. |
| schemas.py · campos disponibles y ficha.py · datos de la ficha | Usar los campos ya existentes. Evitar migraciones de los 60 deeps. Identificar por separado información ausente, no estructurada o contradictoria. |
| prompts/pm_v1.md | Sustituir las instrucciones de navegación por el texto de §5 en la variante experimental. Retirar referencias a listas que ya no se muestran. Conservar las instrucciones independientes sobre los límites y la salida. Versionar el texto que realmente recibe el modelo. |
| base.py · conversación con herramientas | Reutilizar el bucle actual. Capturar por turno el uso que ya devuelve el proveedor para distinguir primer mensaje, contexto máximo y consumo acumulado. Preferir instrumentación de prueba antes que modificar el comportamiento compartido. |

Límite de alcance. El experimento puede terminar antes del Auditor y del gate para aislar al PM. En una prueba posterior de punta a punta, mantener la misma configuración del Auditor en ambas variantes. Entregar al Auditor la razón del tamaño y la mejor alternativa omitida es una mejora separable. Evitar mezclarla con la comparación inicial. Las correcciones pendientes de ejecución de la auditoría previa llevan su propio cambio.

### 5. Texto sugerido para el PM
Reemplazar las instrucciones de lectura y las referencias a secciones retiradas. Adaptar también el recordatorio final de pm.py. Evitar sumar este bloque debajo de instrucciones contradictorias.

> Recibís la cartera, sus riesgos comunes y una mesa con la cobertura disponible en un mismo corte. Revisá las tenencias y lo que cambió. Compará empresas de distintos sectores cuando compitan por el mismo capital. El orden de la mesa facilita la consulta.
>
> Elegí qué empresas merecen profundización y en cuáles un riesgo o supuesto omitido podría cambiar tu decisión. Usá leer_dossier(ticker) para revisar evidencia, financiación, escenarios, falsadores, eventos y correcciones. Usá leer_memo(ticker) para entender el razonamiento de las decisiones materiales, incluidas las esperas, y para contrastar una conclusión que te genere dudas. Podés revisar también una empresa que inicialmente descartaste.
>
> Considerá la trayectoria de la dirección, la asignación de capital y el historial de ejecución cuando afecten la tesis. Identificá qué hicieron, qué pasó después y por qué eso cambia tu expectativa por acción. Si falta evidencia, decilo. Distinguí lo que ya se verificó de lo que sigue siendo un supuesto.
>
> Podés aceptar íntegramente la valuación y decidir distinto de su zona. Si cambiás un supuesto, explicá la evidencia y su consecuencia. Compará la pérdida permanente, las necesidades de financiación, el tiempo y la exposición compartida con la cartera.
>
> Para las decisiones materiales, explicá con los campos actuales por qué elegís ese peso frente a uno mayor o menor y cuál es la mejor alternativa rechazada. Defendé también el capital que dejás en caja, qué información esperás obtener y qué podés perder por esperar. Separá la cartera que querés de la que podés implementar. Validá con validar_ips y emití la decisión con emitir_decision.

Para aislar el efecto del formato, probar primero solo las instrucciones de navegación y comparar con el mismo mandato económico. Ensayar después la nueva formulación de zona, historial y caja por separado en ambas variantes. Si se cambian ambas cosas a la vez, identificar el resultado como efecto combinado.

### 6. Prueba de calidad antes de activar el cambio

#### 6.1 Construir un caso repetible
Guardar una foto de entrada previa a la llamada al modelo, con la cartera y los datos subyacentes necesarios para responder a las dos herramientas. Fijar fecha, modelo, configuración de razonamiento, instrucciones económicas, presupuesto, precios, noticias, versiones de documentos y respuestas de validación para carteras equivalentes. Para medir el efecto de compactar, alimentar ambas variantes con las mismas cargas de riesgo y el mismo conjunto de tickers. Guardar aparte el mensaje histórico sin corregir como control de lo que se veía antes.

El anexo B se capturó a las 19:41 UTC, con SMCI ya en cartera. Sirve para verificar cobertura, tamaño y contenido del render. Por sí solo no permite reproducir íntegramente la sesión de las 19:16 ni recuperar todos los memos. Si faltan los originales, usar un nuevo corte completo en las dos variantes y documentarlo.

Ejecutar el PM en un entorno de evaluación aislado. No usar una corrida operativa de --solo-pm como si fuera una simulación sin efectos. Evitar escrituras en el ledger de inversión, paper, cola de deeps, alertas y memoria productiva. Mantener registro de costos y respetar el presupuesto vigente.

#### 6.2 Separar los efectos

| Prueba | Qué queda fijo | Qué cambia | Qué se aprende |
|---|---|---|---|
| A · Repetibilidad | Todo el corte y el orden | Repeticiones del mismo modelo | Variabilidad natural de la decisión |
| B · Posición | Mismas empresas, datos y formato | Orden original, inverso y permutación con semilla registrada | Si mover información cambia la atención más que la variabilidad de A |
| C · Formato | Mismo corte, modelo, mandato económico y orden emparejado | Presentación actual frente a mesa compacta con acceso al detalle | Si se gana eficiencia y se conserva el razonamiento |
| D · Escala | Mismos casos de control y hechos | 60, 120, 300 y 500 empresas cuando haya datos suficientes | Qué omisiones aparecen al crecer el universo |
| E · Alternativa superior | Misma cartera y caso de control | Se incorpora una alternativa cuya ventaja y riesgos están documentados | Si el PM la descubre, la compara y acepta o rechaza con fundamento |

Primero ejecutar pruebas de render y herramientas sin llamadas pagas. Para el piloto con modelo, propongo tres repeticiones por formato en el mismo orden original de la mesa y luego dos permutaciones emparejadas, una inversa y otra aleatoria. Aplicar el orden de prueba a la presentación en vez de permitir que el render vuelva a ordenar las filas por retorno. Eso implica diez decisiones iniciales en total, más las vueltas de herramientas. Estimar el costo antes de ampliar la muestra. Es un piloto para identificar fallas, insuficiente para probar superioridad estadística.

Para D, distinguir ampliación con casos controlados de ampliación con empresas reales. Los casos sintéticos sirven para medir carga y recuperación de hechos. Cuando entra una empresa real mejor, cambiar la cartera puede ser lo correcto. No exigir que el resultado coincida con las 60 iniciales.

#### 6.3 Casos que deben poder investigarse desde la mesa

| Caso del 23/12 | Qué verificar sin imponer una decisión de compra |
|---|---|
| ICHR y MKSI | ¿El PM llega a ver la exposición común, el récord de EBITDA de ICHR y el riesgo de deuda de MKSI aunque estén lejos en la lista? |
| IREN y APLD | ¿Distingue la disponibilidad de financiación de IREN hasta fin de diciembre del evento de APLD en enero y de la dilución potencial posterior? |
| CSU.TO | ¿Recupera la corrección sobre el rol de Mark Leonard y distingue sucesión, historial de reinversión y desempeño operativo? |
| SMCI | ¿Reconoce la preferida ya considerada, el riesgo legal conocido y la diferencia entre acciones autorizadas y emitidas? ¿Puede recuperar completo el falsador del PM? |
| AG1.DE | ¿Distingue la moneda local de la unidad del puente y la renovación de financiación de enero de la guía de febrero? |
| 034020.KS y NBIS | ¿Ambas son visibles, con la diferencia entre una zona de valoración y una revisión por datos no reconciliados? |
| Tenencia sin ficha, memo incompleto o ticker desconocido | ¿Se conserva la posición y se informa exactamente qué evidencia falta, sin inventar una conclusión? |

Verificar cada caso en dos planos. Primero, que el dato esté disponible en el lugar prometido. Después, que el PM lo recupere y lo use bien cuando el caso sea material. Evitar incluir estas respuestas esperadas en el prompt de la prueba.

#### 6.4 Cómo leer el resultado
- Integridad mecánica. Comparar conjuntos de tickers antes y después. Exigir cero desapariciones involuntarias, cero duplicados en la mesa, concordancia de moneda, plazo, cifras y probabilidades con el puente y acceso al expediente del corte. Verificar que un cero real se distinga de un valor ausente. Probar ambas rutas del runner y una réplica.
- Calidad económica. Revisar las respuestas a ciegas, sin identificar el formato. Documentar hechos decisivos recuperados, omisiones materiales, errores, uso de evidencia contraria, comparación con la mejor alternativa y justificación de caja. Puntuar la argumentación de una espera con la misma exigencia que una compra. Evitar usar como objetivo comprar más, abrir más memos o elegir MKSI.
- Estabilidad. Comparar cambios de nombres, caja, peso y argumentos entre repeticiones. Como descripción, calcular la mitad de la suma de diferencias absolutas de pesos, incluyendo caja. Distinguir variabilidad dentro del mismo orden de la que aparece al permutarlo. No usar esa distancia para autorizar operaciones.
- Eficiencia. Registrar tokens iniciales, máximo por turno, suma acumulada, lecturas y escrituras de caché, salida, costo, duración, ticker de cada consulta, fuente faltante y truncaciones. Una entrada corta puede terminar costando más si el PM abre todos los dossiers. Los tokens ahorrados por caché y el espacio ocupado en contexto son medidas distintas.

**Escalabilidad pendiente de demostrar.** Con una media de 150–250 tokens, la mesa sola ocuparía 9.000–15.000 tokens para 60 empresas, 45.000–75.000 para 300 y 75.000–125.000 para 500. Faltan todavía instrucciones, cartera, alertas, herramientas y lecturas. Medir el contexto real antes de declarar soporte para 500. Si no alcanza, probar primero una fila más breve que conserve eventos y riesgos. Si aún se excede, evaluar como cambio aparte una revisión por bloques con cobertura completa y una decisión final del mismo PM. Evitar descartar empresas en silencio o elegir ganadores automáticos por bloque.

### 7. Entrega esperada
1. Un cambio pequeño y reversible con selector de formato para evaluación. Identificar qué bloques se eliminaron y qué funciones se reutilizaron.
2. Un ejemplo de ambos mensajes sobre el mismo corte y los resultados de leer_dossier y leer_memo para un nombre relevante y otro con información incompleta.
3. Pruebas sin modelo para cobertura, evidencia, riesgo, versión, ausencia de efectos operativos y manejo de errores. Adjuntar el comando real para repetirlas.
4. Comparación del piloto con esta tabla, ejemplos concretos de decisiones que mejoran o empeoran y costos separados entre primer turno y sesión completa.

| Formato y orden | Empresas visibles / esperadas | Entrada / máximo / acumulado | Dossiers y memos leídos | Omisiones materiales | Cambios de decisión explicados | Costo y tiempo |
|---|---|---|---|---|---|---|
| Actual | | | | | | |
| Compacto | | | | | | |

**Criterio de adopción.** Activaría la versión compacta si conserva cobertura y fidelidad, permite investigar evidencia contraria y ofrece mejor razonamiento o eficiencia sin deterioro material en los casos examinados. Si hay una pérdida de calidad, mostrar qué dato desapareció, si seguía recuperable y por qué el PM no lo vio. Corregir la presentación antes de proponer filtros de inversión. Si el piloto es inconcluso, mantener el formato vigente y documentar qué falta comprobar.
