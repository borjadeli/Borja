# Devolución IA2 — auditoría tanda 3 (16 deeps, 29 fichas y PM) — 2026-12-22

> Texto de IA2 tal como lo pegó el operador, en tres pegados (el 2º y 3º completan desde CRDO). "El archivo" que
> IA2 menciona con el desarrollo de cada uno de los 16 nombres está al final, en el **Anexo** (pegado el 22-12).
> Los gráficos/interactivos que IA2 renderizó en su interfaz se resumen en texto.

---

## 1. Veredicto general

Mi conclusión es que BORJA mejoró considerablemente como sistema de investigación, pero todavía tiene problemas importantes para convertirse en un gestor de cartera confiable.

| Componente | Mi evaluación |
|---|---|
| Investigación fundamental | 8,5/10 |
| Comprensión del negocio y sector | 8,5/10 |
| Underwriting financiero | 7/10 |
| Valuación y escenarios | 6,5/10 |
| Fundamentación de probabilidades | 5,5/10 |
| Falsadores | 7/10 |
| Verificador | 6/10 |
| Motor determinista | 6/10 |
| Portfolio Manager | 5,5/10 |
| Auditor | 5/10 |

Son calificaciones cualitativas de esta corrida. Todavía falta evidencia de desempeño fuera de muestra.

¿Continuaría haciendo deeps? Sí. ¿Le confiaría la administración autónoma de capital real? Todavía no.

Encontré varios problemas que ninguna de las preguntas del paquete identificaba explícitamente y que pueden cambiar decisiones.

## 2. Hallazgos por severidad

### 🔴 P0.1 — El motor confunde valor económico con efectivo disponible

Este es, para mí, el hallazgo financiero más importante de la tanda.

El nuevo mecanismo de ajustes de balance es una buena idea, pero su implementación permite que activos y reclasificaciones contables aparezcan como efectivo.

| Empresa | Ajuste tratado como caja adicional |
|---|---|
| AG1.DE | US$1.739 M de deuda ABS reclasificada |
| 0522.HK | US$275 M de participación accionaria |
| MOD | US$199 M utilizados para cancelar deuda |
| CENX | Efectivo restringido |
| UEC | Participaciones financieras |

El ejemplo más grave es AUTO1. Reproduje el cálculo de ficha.py con las cifras de la corrida.

| Concepto | Millones de USD |
|---|---|
| Caja inicial | 757 |
| Reclasificación ABS | +1.739 |
| Caja que termina mostrando BORJA | 2.496 |

La empresa puede tener una deuda neta corporativa económicamente negativa y, simultáneamente, disponer de mucho menos efectivo del que muestra BORJA.

El tratamiento del ABS como financiación operativa es defendible. La propia compañía explica su estructura de financiación y las restricciones sobre determinados saldos. ir.auto1-group.com

El problema es que BORJA necesita distinguir entre cinco conceptos.
- Caja disponible.
- Caja restringida.
- Activos financieros no operativos.
- Deuda corporativa.
- Financiación operativa sin recurso.

Hoy esos conceptos pueden terminar mezclados. Esto afecta el análisis de liquidez, supervivencia y capacidad de financiar el crecimiento, aunque el valor terminal resulte aproximadamente correcto.

### 🔴 P0.2 — El motor penaliza incorrectamente a las empresas que pagan dividendos

Este problema ya cambia dos zonas de la tanda.

BORJA resta los dividendos de la caja de la empresa al calcular su valor terminal, pero omite lo que cobró el accionista durante el período.

Recalculé los retornos incorporando los dividendos futuros de los propios memos, sin reinversión ni impuestos.

| Empresa | BORJA | Con dividendos |
|---|---|---|
| ASMPT (0522.HK) | 6,88% | 9,69% |
| RS Technologies (3445.T) | 6,83% | 8,10% |
| Vistra (VST) | 4,89% | 5,50% |
| EMCOR (EME) | 0,29% | 0,54% |

El umbral de MANTENER es 8% anual.

ASMPT y RS Technologies pasan de RECORTE a MANTENER en términos brutos. RS queda particularmente sensible a impuestos y tipo de cambio.

El propio Analista detectó el problema en ASMPT y lo explicó correctamente en el memo. El motor siguió usando el retorno inferior.

Eso demuestra que el razonamiento del Analista puede ser mejor que la información que finalmente gobierna la decisión del PM.

### 🔴 P0.3 — El mínimo entre memo y puente introduce un sesgo bajista artificial

No aprobaría esta modificación tal como está implementada.

Construí un contraejemplo con probabilidades 25/50/25.

| Escenario | Memo | Puente | BORJA |
|---|---|---|---|
| Bull | 150 | 130 | 130 |
| Base | 100 | 100 | 100 |
| Bear | 20 | 40 | 20 |
| Valor esperado | 92,50 | 92,50 | 87,50 |

A un precio de 71 y tres años de horizonte, ocurre lo siguiente.
- Memo → 9,2% anual. MANTENER.
- Puente → 9,2% anual. MANTENER.
- BORJA → 7,2% anual. RECORTE.

El sistema puede recomendar una venta que ninguno de los dos modelos originales recomienda.

La regla introduce un sesgo especialmente peligroso para posiciones que ya están en cartera.

NRG es el caso real que exige revisión inmediata.

| Método | Retorno |
|---|---|
| Solo memo | 10,3% |
| Solo puente | 4,5% |
| Mínimo por escenario | 0,8% |

Además, se actualizaron US$2.194 millones de deuda neta conservando un veredicto anterior.

Mantendría la posibilidad de destrabar fichas sin repetir el deep. Cuando la discrepancia cambia la acción, exigiría reconciliar el campo concreto antes de operar por valuación.

### 🔴 P0.4 — El circuito PM–Auditor está trabado

Reconstruí lo que ocurrió.

1. Primera decisión del PM: 3% AUTO1 · 97% caja.
2. Después de la primera auditoría: 3% AUTO1 · 3% ICHR · 94% caja.
3. Después del gate determinista: ICHR bloqueada por falta de factores. AUTO1 autorizada.
4. Resultado final: 100% caja. La objeción alta sobre ICHR demora también AUTO1.

Hay tres fallas graves.
1. El PM recomienda una empresa que el sistema ya sabe que resulta incomprable.
2. El Auditor modifica la decisión del PM y su primera auditoría desaparece del registro.
3. Una objeción sobre una orden bloqueada termina impidiendo otra operación independiente.

B7 debe corregirse por nombre, salvo que la objeción afecte una concentración común, la financiación de la cartera o una restricción global.

Verifiqué este comportamiento en orquestador_decision.py.

### 🔴 P0.5 — Persisten errores importantes del data pack

Coincido con P1 y P2 del documento. Encontré además evidencia de que algunas diferencias llegan a la ficha final, pese a que el export sostiene que las fichas están protegidas.

El caso más ilustrativo es TGB.

| FY2025 | Millones de CAD |
|---|---|
| Flujo operativo | 219,6 |
| Inversión Gibraltar | −149,9 |
| Inversión Florence | −269,5 |
| FCF | −199,8 |

El pack mostraba aproximadamente US$153 millones positivos porque tomaba capex ausente como cero. Contrasté las cifras con el informe financiero de la compañía. trekormetals.com

El Analista lo detecta. El screen de descubrimiento puede haber seleccionado o descartado otras empresas utilizando ese mismo error.

Esto importa especialmente cuando escales a cientos de nombres.

### 🔴 P0.6 — Encontré un caso de falla adicional en convertibles

Ejecuté una prueba aislada sobre el código del motor.

Con un convertible cuyo principal se paga en efectivo, 50 de principal, 200 de valor empresa y diez acciones, el valor económico es 15 por acción.

El resolver devuelve 15 cuando el instrumento está incluido en la deuda inicial y 20 cuando queda fuera de la deuda XBRL y convierte, bajo las condiciones de la prueba.

El principal desaparece del cálculo.

No encontré evidencia de que este caso concreto esté afectando a MKSI. Es una vulnerabilidad que corregiría antes de ampliar el universo.

## 3. Auditoría individual de las 16 empresas

Recalculé los 48 escenarios publicados. La ponderación aritmética cierra en todos los nombres, con diferencias inferiores a un centavo por acción respecto del valor esperado informado.

Los problemas aparecen principalmente en los supuestos y en el tratamiento financiero previo.

| Empresa | Retorno BORJA | Mi veredicto | Calidad del deep |
|---|---|---|---|
| AG1.DE | 15,2% | Esperar | Buena, balance pendiente |
| TLN | 9,0% | Mantener | Muy buena |
| 0522.HK | 6,9% | Mantener | Muy buena |
| 3445.T | 6,8% | Mantener límite | Buena |
| CRDO | 6,4% | Recorte sensible | Muy buena |
| MTZ | 6,0% | Recorte | Muy buena |
| S | 5,8% | Recorte | Buena |
| TGB | 5,5% | Recorte | Muy buena |
| VST | 4,9% | Recorte | Buena |
| POET | 4,8% | Recorte | Aceptable |
| SANM | 3,0% | Recorte | Buena |
| CENX | 3,0% | Recorte | Buena |
| EME | 0,3% | Recorte | Buena |
| MOD | 0,2% | Carril separado | Buena |
| CIEN | −0,9% | Recorte | Buena |
| UEC | −4,8% | Recorte | Muy buena |

En el archivo está desarrollado cada nombre individualmente, incluyendo supuestos, escenarios, múltiplos, variante frente al consenso, falsadores, dilución, riesgos y convicción.

Destaco cinco.

**AUTO1 — No aprobaría la compra todavía.** Es una tesis interesante y genuinamente diferente del resto de la cartera. Sin embargo, el margen de seguridad es insignificante.
- Precio utilizado de US$16,04.
- Precio máximo de compra de US$16,14.
- Valor terminal esperado de US$28,23.
- Valor terminal necesario de US$28,05.

Alcanza con subir la probabilidad bajista del 25% al 25,78% para perder la condición de compra. También alcanza con que el euro pierda aproximadamente 1% frente al dólar sobre el valor terminal. La financiación ABS merece un puente anual completo. El memo reconoce el capital que debe aportar AUTO1, pero todavía faltan reconciliaciones suficientes para confiar en una diferencia de apenas 0,18 puntos porcentuales de retorno anual.

**TLN — Uno de los mejores análisis, con un agujero financiero.** El tratamiento de la monetización de capacidad futura por US$1.500 millones es conceptualmente bueno. Los pagos comprometidos están documentados en el 10-Q. sec.gov. Sin embargo, reconstruyendo las recompras del escenario bull aparece una necesidad intermedia de financiación de US$269 millones por encima de la caja inicial durante 2027-2028. Es posible financiarla. El memo tiene que explicar cómo, especialmente cuando supone ausencia de deuda nueva.

**ASMPT — El sistema la está castigando indebidamente.** Me gusta el análisis industrial. El Analista entiende la diferencia entre las distintas tecnologías de packaging y reconoce el riesgo de normalización. Con dividendos, da aproximadamente 9,7% anual. La mantendría entre los nombres prioritarios para seguimiento.

**CRDO — Revisaría especialmente su escenario bajista.** El supuesto de 35% de probabilidad de terminar con apenas US$250 millones de EBITDA tiene un impacto enorme. Con los supuestos restantes constantes, alrededor de 30% de probabilidad bajista ya queda cerca de MANTENER. Un múltiplo base de 15,5× también la lleva a aproximadamente 8,2%. La preocupación por concentración competitiva es legítima. La presentación trimestral respalda una guía de ventas de US$645–655 millones, por lo que la magnitud de la reversión merece una fundamentación más exigente. sec.gov

**MOD — La sacaría del circuito ordinario.** Samsung ofrece US$267,35 en efectivo. sec.gov. A US$252,40, el spread simple es 5,92%. Con el descuento temporal utilizado y un rendimiento alternativo de 4,33%, la probabilidad máxima de ruptura para empatar la caja ronda 5,8% sin considerar una oferta superior. BORJA supone 10%. Comparto la decisión de evitarla. Crearía un carril independiente de arbitraje de fusiones si ese tipo de inversión te interesa.

## 4. ¿Por qué BORJA sigue queriendo comprar ICHR en lugar de MKSI?

Acá mantengo mi preferencia por MKSI como negocio. Ahora entiendo mejor qué está haciendo BORJA.

| Variable | ICHR | MKSI |
|---|---|---|
| Precio utilizado | US$30,68 | US$207,19 |
| Retorno BORJA | 16,0% | 10,5% |
| Pérdida bear | −58,7% | −41,1% |
| Margen bruto GAAP 3T26 | 15,8% | 47,7% |
| FCF primeros nueve meses | −US$73 M | +US$460 M |
| EBITDA trimestral anualizado | US$121 M | US$1.736 M ajustado |
| EBITDA base 2029 | US$165 M | US$2.100 M ajustado |
| Crecimiento hasta el base | 36,1% | 21,0% |
| Múltiplo base | 11× | 11× |
| Múltiplo bear | 10× | 9× |

Los márgenes, flujos y resultados trimestrales están contrastados con las publicaciones de ambas empresas. sec.gov

Hay tres motivos fundamentales por los que gana ICHR.
- Parte de una valuación inferior respecto de sus ganancias trimestrales anualizadas.
- BORJA le reconoce una recuperación operativa proporcionalmente mayor.
- Le concede el mismo múltiplo base que a MKSI y un múltiplo superior en el bear.

Mi principal discrepancia está en el tercer punto. ICHR tiene menor margen, concentración de clientes, menor generación de caja y mayor sensibilidad operativa. Puede merecer un múltiplo elevado sobre resultados deprimidos, pero el Analista tiene que demostrarlo con referencias de ciclo completo.

[Interactivo de IA2: sensibilidad de ICHR a P(bear), múltiplo base y EBITDA base 2029, a US$30,68 y 3 años, con bull fijo en 25% y 39,6M acciones terminales. Botones: "BORJA original" (25% / 11× / US$165M), "Primera lectura PM" (33% / 11× / 165), "Escenario prudente" (33% / 10× / 150).]

Con una probabilidad bajista del 28,2%, ICHR deja de ser compra. También deja de serlo reduciendo el múltiplo base de 11× a 10×. Por eso considero más defendible la primera decisión del PM de dejarla afuera.

**Además encontré problemas que perjudican a MKSI.** El memo proyecta los siguientes importes.

| Concepto | Millones de USD |
|---|---|
| Deuda neta inicial | 3.170 |
| FCF acumulado proyectado | −1.800 |
| Venta de Ophir | −650 |
| Deuda neta final implícita | 720 |
| Deuda neta final asumida | 1.500 |
| Diferencia pendiente de explicar | 780 |

La desinversión de Ophir está anunciada por US$650 millones brutos, sujeta al cierre de la operación. investor.mks.com. También encontré que el memo insiste en riesgos de covenants financieros de mantenimiento sobre préstamos que el propio 10-Q aclara que carecen de esos covenants. sec.gov. Recalculando los escenarios declarados de MKSI con el resolver actualizado de convertibles, bajo los supuestos detallados en el informe, obtengo 11,48% anual frente al 10,5% publicado. Sigue en MANTENER.

Mi conclusión personal sigue siendo que MKSI ofrece mejor calidad empresarial y una estructura de retornos potencialmente más robusta. A los precios de esta corrida, esperaría antes de comprar cualquiera de las dos.

## 5. ¿El sistema es demasiado conservador?

En parte, sí. Pero encontré algo que cambia el diagnóstico. Recalculé cuántas de las 16 empresas nuevas serían compras si modificáramos el retorno mínimo exigido, manteniendo sus escenarios publicados.

| Hurdle uniforme | Compras de 16 |
|---|---|
| 15% | 1 |
| 12% | 1 |
| 10% | 1 |
| 8% | 2 |
| 6% | 6 |
| 5% | 8 |

Bajar el hurdle del 15% al 10% no incorpora una sola empresa nueva. Por lo tanto, cambiar ahora ese parámetro sería atacar una parte secundaria del problema.

Hay cuatro explicaciones posibles que todavía conviven.
- El universo seleccionado está efectivamente caro.
- Discovery está encontrando empresas conocidas cuyas expectativas ya están incorporadas al precio.
- El Analista puede estar sobreponderando la reversión a la media y las pérdidas bajistas.
- El motor introduce descuentos adicionales por errores contables y de implementación.

Los 16 análisis permiten identificar las últimas dos posibilidades, pero todavía falta evidencia para cuantificar cuánto explica cada una.

**Las probabilidades siguen siendo una debilidad.** Ocho de los 16 deeps utilizan solamente dos distribuciones: 20/55/25 (4) y 20/50/30 (4). Además, doce escenarios bull remiten a tasas base cuyas fuentes todavía figuran sin verificar. La incorporación de justificacion_prob mejora mucho la capacidad de auditar. Todavía puede existir una racionalización posterior de probabilidades elegidas intuitivamente. El test de anclaje con dos empresas tampoco alcanza para descartar el sesgo. Hay contaminación de información y un cambio de horizonte en LMND que dificulta la comparación.

## 6. ¿Está justificado tener 100% de caja?

Para esta fecha concreta, puedo defenderlo. Como política sostenida de cartera, todavía no. Hay una diferencia importante entre el resultado económico y el mecanismo que lo produjo.

Las dos únicas compras propuestas tenían ventajas extremadamente estrechas sobre el hurdle: ICHR 16,0% (1,0 pp sobre el hurdle) y AUTO1 15,2% (0,2 pp). A pesos del 3% cada una, el exceso conjunto sobre el hurdle equivale a apenas 0,036% anual del patrimonio. Frente a la caja remunerada al 4,33%, la ventaja estimada por el PM asciende a aproximadamente 0,68 puntos anuales de patrimonio. La cuenta es razonable como aproximación. En un escenario donde ambas materializaran sus respectivos bears, la pérdida agregada sería aproximadamente 3,43% del patrimonio inicial, antes del rendimiento de la caja y con horizontes diferentes.

Mi decisión habría sido esperar hasta reconciliar ambas tesis.

Lo que me preocupa es que el sistema todavía no demostró que sabe desplegar capital cuando encuentra una oportunidad suficientemente buena.

Tampoco aprobaría el falsador de caja del PM, que exige simultáneamente que la canasta suba 10% y que MKSI o IREN suban 20% sin tocar sus gatillos. Podría producirse un rally generalizado y que esa condición nunca se active. Mantendría la alerta independiente de cinco puntos porcentuales de rezago y una cartera contrafáctica de oportunidades rechazadas.

## 7. Qué corregiría antes de la próxima tanda

En este orden.

| Prioridad | Corrección |
|---|---|
| 🔴 1 | Separar caja, activos no operativos y reclasificaciones de deuda. |
| 🔴 2 | Incorporar dividendos al retorno total del accionista. |
| 🔴 3 | Reemplazar el mínimo por escenario como valuación central. |
| 🔴 4 | B6, B7 y B5. Elegibilidad previa, demora por nombre y persistencia de ambas auditorías. |
| 🔴 5 | P1 y P2. Deuda obsoleta y capex ausente. |
| 🔴 6 | Corregir el caso de convertibles fuera de la deuda XBRL. |
| 🟠 7 | B3, B2 y B1. Verificación web y clasificación de noticias. |
| 🟠 8 | P4 y P3. Extranjeras y períodos trimestrales. |
| 🟠 9 | Campos de juicio anulables y pruebas de fidelidad con memos congelados. |
| 🟠 10 | Ampliar el experimento de anclaje y contrastar probabilidades. |
| 🟡 11 | P5, P6, B4 y B8. Asociadas, runway, costes y documentación. |

## 8. Mi recomendación estratégica

Después de todas estas auditorías, creo que llegaste a un punto en el que el mayor retorno de desarrollo está en conseguir que el sistema utilice correctamente lo que el Analista ya investigó.

No seguiría agregando exigencias indefinidamente al prompt del Analista. Varios de estos memos tienen un nivel de investigación fundamental considerablemente bueno.

Haría lo siguiente.
1. Mantener el goteo autónomo de nuevas empresas.
2. Corregir los problemas críticos sin gastar nuevamente en los 16 deeps.
3. Reprocesar las 29 fichas con los mismos dossiers.
4. Volver a ejecutar el PM sobre la misma fotografía de mercado.
5. Comparar cuánto cambia la cartera exclusivamente por corregir el sistema.
6. Preparar una prueba controlada con oportunidades claramente atractivas para evaluar si el PM sabe invertir.

Esa última prueba me parece fundamental. Con 29 empresas, 24 en RECORTE y dos compras marginales, todavía es difícil distinguir un PM extraordinariamente disciplinado de uno estructuralmente incapaz de asumir riesgo.

Mi veredicto final es continuar el proyecto y el goteo, manteniendo la cartera en simulación y la revisión humana de las decisiones materiales. La investigación fundamental merece seguir escalando. La transformación de esa investigación en cartera necesita otra ronda de correcciones.

La auditoría incluye verificaciones externas seleccionadas y pruebas aisladas del código. No ejecuté la aplicación completa ni la suite integral, y la ausencia del primer dictamen del Auditor impide reconstruir con certeza toda la deliberación. Esas limitaciones están identificadas en el informe.

---

> **Verificación del armado (22-12):** ICHR múltiplo bear 10× vs MKSI 9× (mismo 11× base) = cierto en las fichas.
> MKSI: la ficha llega a deuda neta final ~$1.500M (3.174 − FCF base 1.670) SIN los $650M de Ophir (el schema no tiene
> campo de desinversiones) → castiga a MKSI. Conteos de hurdle (1/1/1/2/6/8 de 16) y de distribuciones (4+4) = ciertos.
> P0.1 confirmado en `ficha.py:520-523` (`caja_adicional` suma a `caja`; AG1.DE
> caja $2.496M). P0.2 confirmado en `ficha.py:247` (converge con IA1 #4). P0.3: NRG deuda neta +$2.194M con
> veredicto cacheado = cierto (anexo §8d433c7). P0.6 reproducido: convertible con principal en efectivo FUERA de
> la deuda XBRL que convierte → el principal no se resta (mismo caso: $13,33 en deuda vs $16,67 fuera); hoy no afecta
> a ninguna ficha (único caso MKSI, en deuda). P0.5 "diferencias que llegan a la ficha final": el texto no muestra un
> caso (en TGB el Analista lo corrige) — no verificado.

---

# Anexo — "el archivo" de IA2: auditoría detallada (texto tal como lo pegó el operador, 22-12)

> Las tablas venían separadas por tabuladores; se pasaron a tablas markdown sin tocar el contenido.

BORJA | Auditoría independiente de la tanda 3
22 de diciembre de 2026 · Corte de decisión 14:21–14:26 UTC · ADVISORY

Dictamen. Continuaría el goteo para investigación y la cartera sombra. No habilitaría que el ranking actual determine compras, recortes o rotaciones de dinero real sin revisión de las cifras decisivas. El sistema distingue negocios, reconoce problemas contables y formula tesis discutibles en buen sentido. Todavía transforma incertidumbres pequeñas en decisiones binarias, aplica criterios diferentes a riesgos semejantes y puede bloquear una orden independiente.

Decisión al corte. Convalidaría provisionalmente no abrir posiciones, con revisión inmediata de los dos casos marginales. El 100% de caja realizado es explicable por una falla de proceso. El PM quiso 97% y luego 94%. El sistema autorizó una compra por 3% y terminó ejecutando cero por una demora común. Quedar en caja ese día es defendible. Falta demostrar si conviene sostener el 100% de caja durante semanas.

Alcance. Revisé el principal, los 16 memos A/B, el anexo de cambios, las dos versiones históricas de ICHR/MKSI y funciones de la rama enlazada. Rehice la ponderación de los 48 escenarios, revisé los supuestos y puentes por nombre, contrasté hechos seleccionados contra documentos externos y ejecuté casos unitarios independientes sobre funciones de ficha.py. No modifiqué el repositorio, no corrí el servicio, la suite completa ni las llamadas de los modelos. El paquete no permite reproducir el primer dictamen del Auditor, todos los datos XBRL point-in-time, las 10 versiones previas y actuales de los dossiers ni el coste efectivo de ejecución. Las conclusiones sobre esos puntos son condicionales. No uso resultados publicados después del corte para juzgar la decisión.
1. Hallazgos ordenados por severidad

| Prioridad | Hallazgo y caso de falla | Consecuencia y reparación |
|---|---|---|
| P0.1 | Una reclasificación o un activo financiero se vuelve caja. AG1 declara US$2.496 M con efectivo contable cercano a US$757 M. En cuatro de los cinco emisores con ajustes de caja adicional hay ABS, participaciones o efectivo restringido. En MOD el ingreso ya canceló deuda. | Separar caja libre, restringida, activos no operativos, deuda financiera y financiación operativa. Llevar una identidad de fuentes y usos con fechas. Una reclasificación debe tener variación de caja cero. |
| P0.2 | El motor sustrae dividendos comunes de la sociedad y omite el cobro del accionista. ASMPT y RS pasan de RECORTE a MANTENER en el cálculo bruto. | Valuar acciones y comparar contra T-bills con retorno total en la misma moneda. Revisar el histórico de las posiciones vendidas y evitadas. |
| P0.3 | El PM puede elegir candidatos inelegibles. La segunda propuesta agrega ICHR y una objeción sobre esa orden ya bloqueada demora AG1. Falta el primer dictamen. | Anticipar elegibilidad, guardar ambas rondas y auditar por orden autorizada, grupo o cartera. Revalidar la cartera residual tras cualquier exclusión. |
| P0.4 | Los errores del pack sobreviven a la corrección narrativa. UEC arrastra US$19,8 M y CENX unos US$28,65 M. TGB cambia de signo en el flujo del filtro. | Reconciliar período, perímetro, concepto y unidades antes de derivar EV, rendimiento del FCF y meses de caja. Eliminar el cero por ausencia de dato. |
| P0.5 | VIGENTE se interpreta como confianza suficiente pese a un valor sin reconciliar. NRG da 0,8%, 4,5% o 10,3% según la lectura. | Guardar por separado vigencia, calidad de datos, cobertura de verificación y robustez de la acción. Resolver discrepancias que cambian la decisión antes de operar por precio. |
| P0.6 | Un convertible pagadero en efectivo omitido de la deuda puede perder su principal cuando convierte. Prueba aislada de US$15 frente a US$20. | Mantener el principal una sola vez en todos los estados o rechazar la combinación de campos. No atribuyo este caso a MKSI. |
| P1 | Al Auditor le falta evidencia web efectiva, un titular hipotético congela NRG y cinco errores 429 lucen como consultas vacías. | Elevar a P0 si afecta una posición o una orden con evento crítico pendiente. Guardar resultados, fallos, coberturas y evidencia. |
| P1 | Calibración insuficiente y posible anclaje. Dos ternas explican 8 de 16. Doce bull remiten a filas sin verificar. | Evaluar intervalos, sensibilidad y calibración fuera de muestra. La justificación escrita de una probabilidad no demuestra frecuencia. |
| P2 | Coste de la segunda llamada, documentación del modelo y observabilidad operativa. | Instrumentar y ensayar con entradas congeladas. No cambiar de modelo para corregir un fallo de datos o de autorización. |

2. Reconstrucción de los 48 escenarios
En USD por acción, con precios de P §2 y los tres valores publicados por la ficha. La línea de cada escenario ya incorpora las hipótesis de métrica, múltiplo, estructura de capital y flujos del motor. Las probabilidades son bull/base/bear. Las cuatro columnas de tasas se expresan en % anual. «+10» transfiere 10 puntos de base a bear y «−10» los devuelve. Son pruebas de sensibilidad, sin inferencia estadística. P* es el límite de entrada por retorno utilizando 12% para core, 15% para satélite y 20% para especulativa. No implica autorización del IPS. En POET, además, el límite por 5× bull es US$2,70 y resulta menos restrictivo.

| Empresa | Años | Precio | p | E[V] | CAGR de E[V] | E[CAGR] | +10 | −10 | P* |
|---|---|---|---|---|---|---|---|---|---|
| AG1.DE | 4 | 16,04 | 20/55/25 | 28,23 | 15,18 | 11,25 | 12,79 | 17,43 | 16,14 |
| TLN | 3 | 422,12 | 25/55/20 | 547,44 | 9,05 | 6,54 | 6,66 | 11,35 | 359,95 |
| 0522.HK | 3 | 10,15 | 20/50/30 | 12,39 | 6,88 | 4,02 | 5,17 | 8,53 | 8,15 |
| 3445.T | 3 | 26,77 | 20/55/25 | 32,64 | 6,83 | 4,92 | 4,94 | 8,67 | 21,46 |
| CRDO | 3 | 100,83 | 15/50/35 | 121,50 | 6,41 | 0,85 | 3,10 | 9,53 | 79,89 |
| MTZ | 3 | 191,11 | 20/55/25 | 227,93 | 6,05 | 3,53 | 3,53 | 8,45 | 149,87 |
| S | 5 | 34,05 | 20/50/30 | 45,20 | 5,83 | 1,99 | 4,17 | 7,39 | 22,47 |
| TGB | 3 | 6,07 | 20/50/30 | 7,13 | 5,49 | -0,23 | 2,13 | 8,64 | 4,68 |
| VST | 3 | 148,90 | 20/55/25 | 171,82 | 4,89 | 2,00 | 2,03 | 7,60 | 122,30 |
| POET | 5 | 4,08 | 15/40/45 | 5,16 | 4,82 | 1,22 | 3,56 | 6,03 | 2,08 |
| SANM | 3 | 183,08 | 20/53/27 | 200,02 | 2,99 | -0,83 | 0,12 | 5,72 | 131,52 |
| CENX | 3 | 27,97 | 20/50/30 | 30,54 | 2,97 | -1,25 | 0,79 | 5,07 | 20,08 |
| EME | 3 | 690,30 | 23/50/27 | 696,35 | 0,29 | -1,93 | -1,94 | 2,43 | 495,65 |
| MOD | 1 | 252,40 | 4/86/10 | 253,03 | 0,25 | 0,25 | -5,86 | 6,36 | 220,03 |
| CIEN | 3 | 293,56 | 22/53/25 | 285,97 | -0,87 | -4,96 | -3,38 | 1,52 | 203,55 |
| UEC | 5 | 5,63 | 12/60/28 | 4,40 | -4,79 | -7,63 | -5,65 | -3,96 | 2,19 |

Con precios de salida redondeados, la diferencia máxima con el E[V] impreso es menor a US$0,01. Las tasas pueden diferir en una décima por redondeo. El control valida el último paso. No demuestra que las entradas sean correctas.
- E[V] = Σ pᵢ Vᵢ. La tasa ordenadora es (E[V]/P)^(1/T) − 1. El texto de P §1 la denomina «retorno anual ponderado». Ese nombre corresponde a Σ pᵢ [(Vᵢ/P)^(1/T) − 1], la columna E[CAGR]. Esta última ofrece otra lectura de la dispersión. No reemplazaría la primera por la segunda sin cambiar explícitamente el objetivo. Ninguna equivale al crecimiento logarítmico esperado.
- Para comparar el retorno de una acción mantenida hasta T con caja, usar Wᵢ = Vᵢ + Σ dividendos ordinarios por acción recibidos desde la compra, con una convención explícita de reinversión, impuestos y FX. Llevar los dividendos al mismo horizonte o descontar cada cobro. Las recompras ya reducen acciones. Las retenciones por SBC, los pagos a preferidas y los dividendos previos a la fecha de compra no son cobros de ese tenedor.
- El umbral de mantenimiento es 8%. Con +10 puntos de bear caen de zona AG1 y TLN. Con −10 suben ASMPT, RS, CRDO, MTZ y TGB bajo la convención actual. La prueba más útil es calcular el movimiento exacto que cambia la decisión. Para el traslado base a bear es (E[V] − P·(1+h)^T)/(Vbase − Vbear).
- Si bajara el umbral de entrada a 12% o incluso 10% para todos los 16 nuevos, se seguiría clasificando solamente una compra con las cifras de P. En las 29 fichas, bajar el requisito satélite a 12% tampoco incorpora a MKSI. IREN con 16% sigue sujeto a su clase y restricciones.
- El «piso» de riesgo de ficha.py L423–432 limita p(bear) × pérdida en el bear. Con p(bear) de 25% y límite de 50%, incluso un cero cumple. Para todos los nuevos core y satélites esta restricción por defecto es matemáticamente inactiva. Tampoco suma pérdidas del base si lo hubiera. Si el objetivo es controlar riesgo, medir pérdida bajo estrés por posición y factor, incluyendo escenarios de pérdidas simultáneas. Un precio terminal de valle no prueba por sí solo destrucción permanente de capital.
Qué exige cada precio
En la tabla, V₈ es la riqueza terminal necesaria para rendir 8% anual. V* es la necesaria para la compra en la clase de cada emisor. La probabilidad de bull requerida mantiene la proporción relativa entre base y bear. Es una prueba de exigencia bajo una convención, sin imputar al mercado una distribución observada. La holgura mide E[V]/V* − 1. Todos los importes por acción están en USD y corresponden al motor antes de corregir dividendos.

| Empresa | V₈ | V* | Bull asignado | Bull requerido | Holgura |
|---|---|---|---|---|---|
| AG1.DE | 21,82 | 28,05 | 20% | 19,36% | 0,6% |
| TLN | 531,75 | 641,99 | 25% | 48,23% | -14,7% |
| 0522.HK | 12,79 | 15,44 | 20% | 41,19% | -19,7% |
| 3445.T | 33,72 | 40,71 | 20% | 50,59% | -19,8% |
| CRDO | 127,02 | 153,35 | 15% | 35,39% | -20,8% |
| MTZ | 240,74 | 290,65 | 20% | 57,38% | -21,6% |
| S | 50,03 | 68,49 | 20% | 60,16% | -34,0% |
| TGB | 7,65 | 9,23 | 20% | 48,16% | -22,8% |
| VST | 187,57 | 209,19 | 20% | 53,64% | -17,9% |
| POET | 5,99 | 10,15 | 15% | 65,99% | -49,1% |
| SANM | 230,63 | 278,44 | 20% | 63,83% | -28,2% |
| CENX | 35,23 | 42,54 | 20% | 49,31% | -28,2% |
| EME | 869,58 | 969,82 | 23% | 78,50% | -28,2% |
| MOD | 272,59 | 290,26 | 4% | 89,16% | -12,8% |
| CIEN | 369,80 | 412,43 | 22% | 62,67% | -30,7% |
| UEC | 8,27 | 11,32 | 12% | 83,25% | -61,1% |

La distancia de TLN a COMPRA y la de CRDO a MANTENER son dos problemas diferentes. TLN necesita casi duplicar el peso del bull para entrar con estos precios terminales. CRDO puede pasar a MANTENER con un cambio económico mucho menor. Para MOD la mecánica genérica infla la probabilidad de una oferta superior, porque el acuerdo vigente no paga el 15%. La prueba apropiada es el spread por fecha y riesgo de ruptura de la sección 3.

Control adicional de extracción. En ficha.py L400–419, si se invoca el cálculo con estados incompletos se omiten los que carecen de campos, se normalizan las probabilidades supervivientes y se usa el mayor horizonte. Por ejemplo, si desaparece el bear de AUTO1 y llegan solo los otros dos estados, E[V] pasaría a US$35,26 y la tasa a cerca de 21,8%. Es una vulnerabilidad de la función ante entradas incompletas, sin evidencia de que haya afectado a estos 16. Antes de admitir campos nulos, probar que falte un estado, se repita un nombre, la suma difiera de uno o haya años incompatibles. El estado debe quedar visible e incompleto hasta resolverlo.
3. Tesis, evidencia y veredicto por empresa
Las convicciones son del Analista. Las zonas de auditoría expresan mi lectura a los precios del paquete. MANTENER para alguien sin posición equivale a esperar. RECORTE no significa necesariamente que el precio supere el valor terminal ni que se deba abrir un corto.
1 · AG1.DE / AUTO1 — COMPRA mecánica, esperaría. Convicción 0,40 exigente para iniciar
Lo defendible. 3T26 con EBITDA ajustado de €75,6 M, €378 por unidad Merchant y crecimiento de unidades desacelerando. El base usa Merchant creciendo al 8%, con €370 por unidad en 2030, y Retail al 18% hasta €350 por unidad. La aritmética 1,15 M × €370 + 250.000 × €350 produce €513 M de EBITDA ajustado. El tramo Merchant tiene una referencia trimestral observable. El salto de Retail requeriría que un negocio en pérdida aportase €87,5 M. Sería un 17% del resultado del grupo. El 11× terminal sobre €477,9 M post-floorplan y el bull de 13× exigen éxito sostenido. El propio memo está debajo del consenso en 2027. La hipótesis de que el mercado interpreta mal el ABS es comprobable, pero todavía carece de evidencia de qué modelos de analistas lo tratan mal.

Balance. El reporte 3T26 muestra €707,425 M de caja, €1.637,521 M nominales dispuestos y €1.635,011 M de pasivos financieros contables. La diferencia es de costos de transacción. La compañía presenta aproximadamente €695 M contra inventario, €260 M contra cuentas Merchant y €683 M contra consumidores, con unos €11 M de repo de recurso parcial. El anual 2025 reconoce que la caja incluye saldos con restricciones vinculadas al ABS. Se puede tratar la financiación sin recurso como operativa si todos los costos y el capital propio retenido se descuentan de manera consistente. El inventario tampoco se suma otra vez como activo excedente.

Dónde se rompe. A L37–46 y 324–331 dicen explícitamente que es reclasificación. P L77–79 y ficha.py L517–525 la tratan como caja. Reproduje en millones de USD el paso de deuda neta +1.053, caja 757, ajuste +1.739 y leasing 39 a deuda neta −647 y caja 2.496. Los −647 pueden ser una aproximación económica razonable. Los 2.496 son inválidos para liquidez. Quito la reclasificación de la caja y la mantengo en el cálculo de deuda corporativa. Restar US$1.739 M al valor otra vez sin modificar el flujo generaría el sesgo contrario.

Flujo. A L164–182 sí especifica los tramos propios. El enfoque es correcto en principio. Falta la reconciliación anual del saldo de cada cartera, anticipos, emisiones y amortizaciones de ABS, pérdidas, intereses, tramo retenido y caja bloqueada. El capital neto financiado por AUTO1 en las tres bases del 3T ronda €353 M antes de afinar el repo (878−695 + 330−260 + 783−683). Con un aumento ilustrativo del 10% y tasas de anticipo estables demandaría €35 M extra, magnitud comparable al margen de compra. No deduzco que el memo haya omitido ese importe. La revisión debe demostrar lo ya incluido. Separaría interés sobre caja excedente, interés de floorplan y leasing para evitar capitalizar interés de caja que después se suma entera y para no duplicar principal o gasto de alquiler. La variación de caja IFRS puede servir como control histórico, no como FCF recurrente sin puente.

Decisión. US$16,04 × 1,15⁴ = US$28,054. E[V] = US$28,231. Sobran US$0,177 por acción, equivalentes a unos €38–40 M con 231–245 M de acciones y el FX del memo. A precio inicial fijo, una baja del 1% del EUR frente al USD sobre el valor terminal lleva a 14,89%. P(bear) de 25,78% agota la ventaja y 26% deja 14,95%. El memo usa 222,07 M de acciones mientras la ficha usa 221,2 M. La página de IR confirma 222.071.557. Reconciliar fecha, acciones propias y LTIP. La diferencia bruta de 0,39% consume buena parte del 0,63% de holgura en precio.

Falsación y acción. EBIT IFRS FY27 inferior a €150 M se observa externamente, pero el umbral se elige internamente y espera hasta marzo de 2028. Revisaría primero la renovación o sustitución de Merchant antes de la amortización de enero de 2027, la guía del 24 de febrero y las primeras cifras de aportes retenidos, pérdida crediticia y GPU. No consideraría la renovación incumplida por no encontrar un comunicado. Un 3% puede ser admisible como prueba bajo el IPS. Mi decisión al corte es 0% hasta conciliar caja, acciones y fondeo. La tesis no justifica pagar un precio tan cerca del máximo.
2 · TLN / Talen — MANTENER frágil. 0,35 razonable
Buen análisis de la renta de capacidad, contratos, exposición merchant y financiación del ASR. El 10-Q confirma US$432 M, 757 M y 311 M de capacidad cedida a Citi. Agregar la obligación de US$1.500 M al balance y calcular el FCF bruto de esa cesión evita restarla dos veces. Para liquidez real, sin embargo, hay que descontar los pagos dirigidos a Citi. El base genera 1.400−432−1.000 = −32 M en 2027 y 1.705−757−1.000 = −52 M en 2028 después de recompras. Con US$220 M iniciales conserva US$136 M antes de otros usos. En el bull, 1.430−432−1.200 y 1.870−757−1.400 dejan un déficit acumulado de US$489 M, US$269 M por encima de la caja inicial. En todo el bull 220+5.350−1.500−4.200 = −130 M. El 4T26, caja disponible de otras fuentes o menor recompra podrían cubrirlo. El memo A L544–575 y 665–675 no muestran ese puente mientras asumen deuda nueva nula. El ajuste a la deuda neta terminal por sí solo no detecta el bache.

La variante sobre FCF distribuible es real. La persistencia del collar y de la capacidad contratada importa más que extrapolar el último trimestre. A L405–407 la subasta 2029/30 todavía está pendiente, pero A L581–583 y 673–674 hablan de capacidad ya liquidada hasta mayo de 2030. Separar collar, bilaterales y precio final. No usar el resultado posterior al PM. El falsador PJM/FERC 2030/31 por debajo de US$250/MW-día es de los mejores por su vara externa. Falta una rama por demora. La prueba de apalancamiento y recompras agrega valor. Reducir solo el múltiplo base de 10 a 9,5× baja el retorno a 7,57%. Al superar aproximadamente 24,44% de bear en lugar de 20% pasa a RECORTE. Consideraría RECORTE si la financiación obliga a cancelar la recompra y empeoran los precios. No iniciaría.
3 · 0522.HK / ASMPT — MANTENER con dividendos brutos. 0,40 en el extremo alto
El 3T confirma pedidos de HK$8.850 M y book-to-bill de 1,69. Distingue correctamente TCB chip-to-substrate de la carrera por HBM. La diferencia con consenso está en los HK$3.500 M de EBITDA normalizado para 2029 y el múltiplo 9×. Un ciclo comparable no valida el 30% de bear ni que 12× en valle sea realizable.

A L916–925 y 960–971 ya advierte al lector lo que pierde el motor. Dividendos futuros ponderados de US$427,6 M sobre unas 425,7 M de acciones agregan US$1,005. De US$12,39 pasa a US$13,40 frente a US$10,15. El retorno total bruto da 9,69%. Excluí el interino ya pagado. La participación en la asociada entra por US$275 M como efectivo, aunque tiene riesgo de precio, bloqueo e impuestos. Si la valuara a cero, el retorno total caería a aproximadamente 7,9%. Verificarla antes de defender MANTENER. El falsador de beneficio operativo FY27 inferior a HK$2.800 M llega tarde. Los pedidos de HBM, el book-to-bill y margen juntos son mejores avisos. No compraría.
4 · 3445.T / RS Technologies — borde MANTENER/RECORTE. 0,35 coherente
Acertado separar reclaim de China y usar EBITDA atribuible. El base de ¥22.900 M a 5× presupone utilización creciente, margen EBITDA de reclaim de 44%, capex alto y una colocación de GRITEK que neutralice las necesidades del proyecto. La participación vale opcionalidad, no un piso líquido. Hay que rearmar el cálculo matriz/filial y fechas. El memo aplica a la caja consolidada de septiembre de 2026 un ajuste de minoritarios con datos de diciembre de 2025 y atribuye unos ¥23.000 M de caja de acceso limitado.

Los dividendos ponderados suman US$31,41 M, unos US$1,17 por acción. E[V] bruto de US$33,82 sobre 26,77 da 8,10%. Bastan unos US$0,094 por acción de menor recuperación, impuestos o FX para cruzar hacia abajo. Hay un problema adicional de calendario. Solo el FCF base acumulado hasta 2028 más dividendos consume unos ¥21.590 M frente a ¥19.000 M de caja neta propia estimada a nivel matriz. Los flujos son atribuibles, así que esa comparación señala una necesidad de conciliación entre entidades, sin demostrar un déficit legal. El OI consolidado inferior a ¥10.000 M puede moverse por China. Daría prioridad al OI de reclaim y a la capacidad utilizada. Sin variante fuerte frente al mercado.
5 · CRDO / Credo — RECORTE sensible. 0,35 razonable
Se sostiene la ventaja en AEC y la concentración es material. La guía trimestral de US$645–655 M y el margen bruto GAAP de 63,9% son comprobables. La cuota de 93–99% requiere validar mercado, fuente y definición. El base pide ventas FY30 de US$4.400 M, margen EBITDA después de SBC de 39% y 14×. La diferencia está en la erosión de cuota y margen después del crecimiento ya conocido. El 35% de probabilidad de volver a US$250 M de EBITDA terminal es una apuesta grande con poca historia.

El EBITDA terminal neto de SBC y las acciones emitidas hasta T pueden coexistir si representan períodos distintos. No sumaría el SBC de vuelta automáticamente. Separar acciones ya ganadas, concesiones futuras, earn-out y remuneración después del horizonte. El memo menciona el posible solapamiento. Con P(bear) de aproximadamente 30% queda en el borde del 8%. A 15,5× en el base, todo lo demás fijo, da 8,21%. Para comprar necesita E[V] de US$153,35, bastante por encima de US$121,50. Revenue FY28 inferior a US$3.000 M tiene referencia contra consenso. El margen y la dependencia del mayor cliente son señales más tempranas. La pondría arriba en la lista para revisar, sin forzar compra.
6 · MTZ / MasTec — RECORTE. 0,35 coherente
El memo separa crecimiento orgánico y comprado, reconoce el costo de Murphy, el refinanciamiento y los earn-outs. La divergencia con la gerencia en margen y caja importa. Evitar comparar US$2.088 M con una meta implícita de US$2.600 M sin igualar el perímetro de adquisiciones. El puente base descontado de US$2.643 M de deuda económica concilia con los compromisos. En A L1827–1837 los flujos de 450+770+803+943 suman US$2.966 M frente a 2.950 M. La deuda financiera de la tabla es US$2.221 M y la diferencia obedece casi toda a minoritarios y obligaciones contingentes. 9,2% sobre 22.700 M da 2.088 M. El riesgo es sostener ese margen y recuperar capital de trabajo mientras paga intereses. Falsador FY27 de OI inferior a 950 M útil con backlog, margen y covenant. Unas ocho unidades porcentuales menos de bear cambian a MANTENER. No invalidaría este deep por citar deuda nueva.
7 · S / SentinelOne — RECORTE. 0,35 prudente
El 10-Q confirma nominal de US$1.437,5 M. Ajustarlo contra el cero viejo funcionó. Quedan US$317,7 M en activos estratégicos dentro de los US$1.955 M que la ficha llama caja. A L2087–2118 reconoce liquidez de 1.637,2 M. Tras convertible y pasivo fiscal quedarían apenas US$39,4 M netos líquidos frente a 357 M de valor neto económico incluyendo inversiones. No son intercambiables. La deuda vence en octubre de 2031 y el precio de diciembre de 2031 no puede decidir retroactivamente el canje.

Buena variante sobre billings, dilución y calidad del FCF. Aun el base capitaliza 7,3 veces ventas con margen FCF de 24,5%, casi 30× FCF antes de ajustar caja, para crecimiento terminal de 11%. El 13× del bull pide ejecución extraordinaria. Controlaría crecimiento de ARR y pérdida GAAP junto al revenue FY28 de 1.380 M. Si la política vigente conserva la exclusión histórica por SBC/ventas superior a 25%, los 27,6% TTM requieren revisar elegibilidad por separado. No presupongo que hoy sea una regla dura.
8 · TGB / Trekor — RECORTE. 0,35 razonable
Uno de los mejores puentes físicos. La tesis es cobre, ramp de Florence, costo por libra y refinanciación. La variante existe frente a los supuestos de cobre más altos. Los US$50 M de Mitsui son financiación por venta de participación y deben ir acompañados de la menor porción económica en Florence. El memo la contempla. Separar ese ingreso del FCF operativo y verificar atribución temporal. El bear de US$1,51 incorpora 50 M de nuevas acciones y tiene sentido como prueba de dilución.

FY25 entrega C$219,6 M de flujo operativo frente a C$149,9 M en Gibraltar y C$269,5 M en Florence. Al descontar la inversión de ambos proyectos resulta un FCF de −C$199,8 M, frente a +US$152,8 M en el pack. No restar el ajuste dos veces al memo que ya lo detectó. Revenue FY27 en USD mezcla cobre, FX y volumen. Priorizar las 15 Mlb trimestrales y C1 de Florence, además del cobre LME. Validaría el múltiplo con NAV por mina y costo del proyecto futuro.
9 · VST / Vistra — RECORTE. 0,45 aceptable para calidad, alta para precisión de la tesis
El 10-Q confirma redención A por US$1.000 M, efectivo por Cogentrix de 2.200 M y cancelación de 1.700 M con uso de líneas. P L201–206 suma correctamente US$6.998 M de ajustes económicos. No equiparar reclamaciones preferentes con deuda bancaria ni inferir que toda diferencia de caja fue financiada del mismo modo. Exigir el estado de la serie B, el efectivo posterior y capacidad remanente. En B L194–201 las distribuciones del base por año suman 4.510 M frente a 4.500 M. Es inmaterial. Los aproximadamente US$1.000 M de dividendos comunes en cada estado agregan unos US$3 por acción y elevan el retorno hacia 5,5%.

La apuesta diferencial es que el beneficio de la nuclear contratada queda limitado por exposición merchant, costo de obras y cambios regulatorios. El 98% cubierto se debe interpretar en la métrica cubierta, no como garantía de EBITDA. El base de 9.000 M a 9× implica una apuesta por persistencia. El bear combina deterioro político, precios y apalancamiento. Falsador de OCF FY28 inferior a 4.800 M demasiado tardío y contaminable por colateral. Preferir guía 2028, márgenes realizados netos de cobertura y aportes de garantías.
10 · POET — RECORTE / investigación especulativa. 0,25 coherente
US$276.018.170 de efectivo y US$498.354.602 de inversiones cortas dan US$774.372.772. Es una suma que se puede verificar aun sin XBRL. El aval documental del número no cubre libre disposición ni el uso económico del dinero. Buena discrepancia con la tesis de que la caja constituye un piso. US$230 M a 2,5× ventas en el base, con margen EBITDA terminal de 9,8%, equivalen a unas 25,5 veces ese EBITDA. La asignación de 40% base y 15% bull es difícil de defender con ventas comerciales tan pequeñas. Los US$40 M del bear a 1× aun perdiendo 87,5% de ventas en EBITDA son valor de opción.

B L524–527 tiene una inconsistencia aritmética. US$575 M de EV + 522 M de caja neta + 31,9 M y 11,1 M de ejercicio dan 1.140 M, no 1.154 M. Sobre 214,9 M de acciones se obtiene US$5,30, por lo que la ficha base es coherente con el numerador corregido.

El defecto operativo es el calendario. Los warrants vencen en varias fechas de 2029–30, el valor final es FY31 y parte de Lumilens depende de pagos. El esquema de ficha.py L258–282 no tiene fecha de vencimiento ni devengo de warrants. Examinar ejercicio y caja por fecha y estado antes de usar el bull. El falsador de US$18 M de ventas FY27 gana mucho con margen, cobro efectivo del cliente y caja restante. No usaría el número de un solo analista como consenso firme.
11 · SANM / Sanmina — RECORTE. 0,40 algo alta
Buena descomposición de ZT, concentración por programa, capital de trabajo, dependencia de Helios y margen de ensamblaje. La diferencia con consenso FY28 por reparto entre proveedores es plausible. La compra pierde atractivo si los anticipos de clientes se revierten. El base de US$1.500 M de EBITDA a 8× con 1.000 M de FCF acumulado y 900 M de recompra deja poco colchón incremental.

Corrección factual en B L753–756. El 10-K incluye en los US$1.622 M iniciales netos de efectivo adquirido US$111 M de contraprestación contingente. La caja neta inicial de 1.356 M más 155 M de acciones suma 1.511 M. Tras el ajuste de 243 M, el total neto quedó en 1.379 M. Agregar el máximo de 450 M a los 1.622 M duplica los 111 M iniciales. El pasivo actualizado es 261 M, que sí reconoce la ficha. No detecté ese mismo doble conteo en el puente terminal. Ventas FY27 inferiores a 16.500 M contra guía son buena prueba. El secundario de margen de racks y caja debería pesar más si crecen ventas de bajo valor agregado.
12 · CENX / Century Aluminum — RECORTE. 0,30 adecuada
La renta ligada a la prima Midwest y el riesgo arancelario son la tesis correcta para cuestionar el múltiplo bajo. EBITDA base de US$394 M a 5,5× y bear de US$60 M a 14× incorporan reversión del ciclo. Cruzaría el valor de valle contra costo de reposición, cierres y costo de reinicio. Vigilar arancel, prima y electricidad además del OI FY27 inferior a US$300 M. La asignación del 30% necesita condicionar la respuesta del aluminio al arancel.

B L1190–1204 y 1308–1315. Caja económica del memo US$143,25 M frente a ficha de 115 M. El memo declara deuda obsoleta por 28,65 M que queda en el motor. Los US$32,4 M restringidos solo financian usos elegibles. En Oklahoma se resta una pérdida de 180 M sobre un aporte de 600 M. Puede ser una convención de valoración, pero económicamente salen 600 M y queda un activo de 420 M. No confundir esos 420 M con efectivo. La deuda convertible vence en mayo de 2028, antes de FY29. Separar el precio de canje del de salida.
13 · EME / EMCOR — RECORTE. 0,42 aceptable para negocio
RPO de US$18.570 M verificado. El desglose de centros de datos viene de la llamada y requiere conciliación. El base ya supone crecimiento hasta US$25.200 M y margen EBITDA de 9,6% frente al 6,3% previo al auge. A 11× no ofrece margen frente a la normalización. La variante de compresión de margen es razonable, con debilidad en cuánto explica cada factor. El bull incorpora M&A y descuenta el desembolso, buen tratamiento.

B L1412–1415 y 1608–1613. La alerta compara US$1.785 M de mitad de ciclo con US$928 M de una serie incompleta. El TTM ajustado del memo es 2.174 M y FY25 cerca de 1.760 M. Validar misma definición antes de concluir expansión sin precedente. El pack también sobrestima el FCF anual en unos 113 M. Los dividendos agregan unos US$5,19 por acción y llevan el retorno a 0,54%. El límite de OI FY27 de 1.900 M es medible. RPO más margen y anticipo neto avisan antes.
14 · MOD / Modexus — excluir del carril ordinario. 0,30 razonable
La oferta contractual de Samsung por US$267,35 está documentada. A US$252,40 el spread de cierre simple es 5,92%. Con 0,56 años equivale a 10,82% anual condicional al éxito. Ponderar 4% a 295, 86% a 267,35 y 10% a 113,12 da 253,033. Ese 0,25% simple pierde contra caja. Si se usa 4,33% efectivo anual como aproximación y misma duración de 0,56 años para todos los estados, el porcentaje máximo de ruptura para empatar caja es 5,76% sin oferta mejor y 6,48% con 4% de mejora traspasado desde el caso de cierre normal. A 10% no alcanza.

B L1824–1837 dice que la tasa histórica de ruptura incluye ofertas superadoras. Al usar 10% de fracaso y 4% de mejora se asume 14% de eventos fuera del acuerdo original. Debe justificarlo con categorías excluyentes. Separar bloqueo regulatorio con o sin comisión inversa, rechazo de voto, comprador alternativo y extensiones. El EBITDA superior del bear es de otro ejercicio y los múltiplos de los dos cierres son residuales del contrato. Cambiar la métrica a pago por estado y fecha. La terminación efectiva de la oferta invalida el arbitraje aunque el seguimiento automático esté clasificado como blando. Mantener solo si el mandato admite situaciones especiales.
15 · CIEN / Ciena — RECORTE. 0,40 algo alta para visibilidad a tres años
La empresa publicó ventas FY26 de US$6.466,5 M y guía FY27 de 8.600 ±200 M. El informe distingue correctamente backlog cancelable, RPO y compras firmes. El base supone US$10.400 M y 27% de margen ajustado a 14×. El bull exige ventas de 14.000 M, margen de 30% y 18×. Conceder 22% a esa conjunción usando como ancla solamente crecimiento de ventas es débil. La comparación con consenso muestra cautela para FY28, sin una gran diferencia de valor frente al precio.

B L2095–2098. Los US$4.180 M de EBITDA inverso a 14× son razonables con la caja y acciones del base. El 25% de bull que figura al lado corresponde aproximadamente a empatar el precio sin retorno, no al 12%. Manteniendo la relación base/bear, la probabilidad requerida es 24,44% al 0% y 62,67% al 12%. No sumar las retenciones de acciones al retorno como dividendos. Verificar que la dilución esté medida después de retenciones. El falsador de revenue FY28 inferior a 8.600 M llega tarde para pedidos, obsolescencia y caída de margen. Usaría como alertas tempranas la conversión del backlog y el margen bruto.
16 · UEC / Uranium Energy — RECORTE. 0,35 coherente
Buena distinción entre monetizar inventario y producir a escala. 80.399 libras producidas en el primer trimestre fiscal de 2027 y US$434,7 M de efectivo al 31 de octubre son consistentes con las publicaciones. El base exige llegar a 2,5 M de libras en FY31, ventas por US$243 M, apoyo del ATM y un componente de recursos de US$840 M. Evitar valorar dos veces las mismas libras en el múltiplo operativo y en recursos. La probabilidad inversa de bull de 83% para 15% anual sí se reproduce. Es una de las variantes mejor especificadas al apelar a reinicios comparables, aunque la muestra es pequeña.

B L2405–2407 y 2584–2589 reconocen deuda rancia de US$19,8 M. La caja económica de 524,8 M cae a unos 505 M en P. El efecto ronda US$0,037 por acción y explica la mayor parte de la brecha 4,44 frente a 4,41. La inversión cotizada tiene valor pero no es caja a la vista. Revisar también el comienzo de los flujos FY27, porque el efectivo ya incluye el primer trimestre y las tablas arrancan en FY27. Descontar otra vez el FCF del primer trimestre duplicaría unos 56 M si el pronóstico fuera anual completo. Es un riesgo pendiente de conciliación, no un error confirmado. El falsador de ventas FY28 inferior a 70 M puede fallar por ventas de inventario. Preferir producción propia, costo por libra y caja hasta el siguiente hito.
4. Por qué sigue ganando ICHR frente a MKSI
Evolución. En el export inicial del 14/12 se comparaban tres años para ICHR con dos para MKSI y escenarios de ICHR mucho más generosos. En F, el 18/12, ambas pasan a tres años y 25/50/25. El propio Analista pone 0,42 a MKS y 0,40 a Ichor. El 22/12 las dos fichas siguen fechadas el 18. Cambió el precio y también evolucionó el tratamiento del convertible. Es incorrecto inferir una nueva validación de la tesis de ICHR.

| Variable | ICHR | MKSI |
|---|---|---|
| Precio aproximado usado al corte | US$30,68 | US$207,19 |
| Gatillo ficha | US$31,48 | US$183,80 |
| CAGR de E[V] publicado | 16,0% | 10,5% |
| Pérdida del bear | 58,7% | 41,1% |
| FCF 9M26 | −US$73,2 M | +US$460 M |
| Margen bruto GAAP 3T26 | 15,8% | 47,7% |
| EBITDA 3T26 anualizado | US$121,2 M | US$1.736 M ajustado |
| EBITDA base FY29 | US$165 M | US$2.100 M ajustado |
| Múltiplo bull / base / bear | 12 / 11 / 10× | 12 / 11 / 9× |
| Variación del EBITDA de la referencia trimestral anualizada al base | +36,1% | +21,0% |

La palanca decisiva. A ICHR se le reconoce mayor expansión operativa, el mismo múltiplo base y bull, y un múltiplo bear mayor pese a menor margen y concentración. Es posible que el EBITDA de valle de ICHR esté más deprimido y merezca un múltiplo mayor. Exigiría evidencia de múltiplos sobre beneficios comparables de ciclo completo. Además, el EBITDA de ICHR parte de operación GAAP más depreciación y amortización. MKSI añade ajustes, entre ellos SBC. No son bases idénticas. El EV de ICHR equivale a unas 8,7× la referencia del trimestre anualizada, contra unas 9,9× ajustadas para MKS. Esa diferencia y el potencial de absorción de gastos fijos explican por qué se acerca más al gatillo. El precio de ICHR cayó 6,6% desde el memo y MKSI cerca de 2,1%.
ICHR · el Auditor identificó una incertidumbre válida, no una contradicción
3T26 genera EBITDA GAAP aproximado de (22,810 + 7,497) × 4 = US$121,228 M anualizados. El ingreso operativo más D&A es una medida derivada. A US$30,68, 15% y tres años se necesitan US$46,66 por acción. Sobre 39,6 M de acciones y 11×, la métrica requerida es (46,66 × 39,6 − caja neta terminal) / 11. Con US$224 M da 147,6 M. Con 94,4 M da 159,4 M. Con cero da 168,0 M. Son estados de balance distintos. El 32% de crecimiento de WFE previsto por SEMI para 2027 respalda la demanda, sin garantizar la caja ni el margen de Ichor en 2029. El cumplimiento de un escenario base no basta para superar el objetivo después de ponderar pérdidas.

Errores concretos en F L68–150 que todavía viajan en la tesis del 18/12.
- El 16% del 3T es non-GAAP. Con 9M de US$879,551 M de ingresos y US$127,174 M de beneficio bruto ajustado, FY26 al 16% y ventas de 355 M en el 4T requieren 19,82% en ese trimestre. Con GAAP exigiría 20,35%. No está sustentado por la guía de crecimiento secuencial sola. Si 16% era margen de salida, la etiqueta anual está mal.
- Caja de 213,5 menos deuda neta de costos de emisión de 119,073 da 94,43. Usar nominal 120,3 da 93,2. Explicitar la base. Al partir de 94 y sumar los FCF 180/135/−40, los saldos son 274/229/54. El memo usa 274/224/64. El base también muestra 210→224 sin puente. Las diferencias tienen signo opuesto y se cancelan parcialmente al ponderar.
- Los precios redondeados 76/51/13 producen E[V] 47,75. La ficha arroja 47,88. Es una diferencia menor. A US$32,85, E[CAGR] con esos números ronda 9,3%. A US$30,68 se acerca a 11,8%, frente al 16% del CAGR de E[V]. No atribuir toda la caída de cotización a múltiplos sin serie histórica de estimaciones.
Sensibilidad propia. Uso E[V] de la ficha y diferenciales redondeados del memo. Muevo probabilidad desde base a bear manteniendo bull en 25%. Mantengo títulos terminales en 39,6 M para estresar múltiplos.

| Cambio aislado salvo la última fila | E[V] aprox. | Tasa | Precio límite al 15% |
|---|---|---|---|
| Ficha | 47,88 | 16,0% | 31,48 |
| Bear 33% | 44,84 | 13,48% | 29,48 |
| Base 10× en vez de 11×, o EBITDA base de 150 M en vez de 165 M | 45,80 | 14,29% | 30,11 |
| Bear 33% y una vuelta menos en bull y base, con base reducido a 42% | 41,64 | 10,72% | 27,38 |

La última fila aplica 44,84 − (0,25 × 230 + 0,42 × 165) / 39,6. El punto crítico es 28,2% de bear, o unos US$8,8 M menos de EBITDA solo en el base, o 0,59 vueltas menos en su múltiplo. No hace falta aceptar el 33% como verdad. El PM no identifica de dónde salen esos 8 puntos. Tampoco se deduce US$28,50 de moverlos solo desde el base. Si provinieran del bull o proporcionalmente de ambos estados el resultado cambiaría. Pedir el vector completo. La primera negativa a ICHR fue defendible. La segunda propuesta no documenta por qué dejó de creer su propio ajuste. Vigilar dos trimestres consecutivos de margen non-GAAP inferior al 14% con la misma definición, capital de trabajo, FCF y nueva financiación. Un trimestre aislado no cumple el falsador.
MKSI · negocio preferible, valuación todavía sin reconciliar
El 10-Q aclara que los tramos B en dólares y euros no tienen covenants financieros de mantenimiento. El memo insiste en ese riesgo. Sí existen riesgo de refinanciación y obligaciones contractuales. La tasa vigente del convertible al 30/9 era 6,4820 por mil, aproximadamente US$154,27, frente a los 154,32 iniciales usados. El principal se liquida en efectivo y la cobertura inicial llega a US$237,42, sujeta a ajustes. El 10-Q muestra deuda nominal por 3.849 M y contable por 3.777 M. Evitar duplicar los 1.400 M de convertible reclasificados a corto plazo.
- F L258–265 parte de deuda neta 3.170 M y proyecta FCF de 650+600+550 M y 650 M de Ophir. Sin otros usos, la deuda neta final sería 720 M, frente a 1.500 M asumidos. Faltan usos por 780 M. Incluso 59 M de dividendos anuales por tres años dejarían unos 603 M por explicar. Conciliar impuestos, costos, recompras y sus acciones. La autorización de recompra no basta. Ophir ofrece 650 M brutos sujetos a cierre, a más de 18× EBITDA FY26 estimado. Si el negocio sale, retirar sus resultados futuros del perímetro. No sumar el bruto sin aclarar ambos efectos.
- F L284–342 contiene tres cifras de valor esperado, alrededor de 320, 272 y 296. Los precios 383/292/122 implican 272,25. El gatillo actual 183,8 implica aproximadamente 279,54 si manda el retorno. Ejecuté el resolver de la rama con los terminales declarados 2.480×12−1.000, 2.100×11−1.500 y 1.200×9−2.300, 67,62 M de acciones, 9,07 M potenciales, cap 237,42, principal en deuda, sin añadir SBC ni dividendos. Da 403,10 / 309,73 / 125,70, E[V] 287,07, retorno 11,48%, precio de entrada 188,75. Es una reconstrucción condicional de los compromisos, no el dossier vivo. Mostrar los insumos que explican el residual. Las dos lecturas dan MANTENER.
- Con ese denominador y caja del base, 15% al precio de 207,19 exigiría alrededor de US$2.137 M de EBITDA a 11× incluyendo dilución neta por encima del cap. El base de 2.100 M no alcanza por sí solo. Controlar margen ajustado inferior al 25% dos trimestres, desinversión, deuda neta y FCF.
Conclusión comparativa. Mantengo mi preferencia por MKSI ante un mandato de calidad y preservación. Acepto que ICHR puede ofrecer mayor retorno bruto ante un ciclo favorable. Mi objeción al análisis inicial no equivale a prohibir que ICHR gane a cualquier precio. En un estrés plausible la ventaja se achica hasta desaparecer. Para resolverlo, correr los mismos tres estados de WFE, traducirlos a ingresos y márgenes por compañía, aplicar bases de EBITDA y SBC comparables y modelar las fuentes y usos de cada una. Con la evidencia del corte no abriría ninguna. No exigiría que el PM llegue necesariamente a mi preferencia.
5. Decisión del PM, Auditor y caja
Qué ocurrió y cómo lo calificaría
1. El universo de 29 tenía 2 COMPRAS, 3 MANTENER y 24 RECORTES al armar la tabla. El PM vio 28 vigentes, porque NRG volvió a revisión. De las dos COMPRAS, ICHR carecía de cargas de factores. A ese precio quedaba una sola candidatura de compra ordinaria autorizable. El PM también puede argumentar excepciones dentro de las facultades del IPS. No confundir zona con permiso.
2. Primera propuesta de 3% en AG1. Positivo que el PM se aparte del 25% en ICHR si lo fundamenta y valore la independencia de los riesgos. Pero la cartera ya estaba vacía. No había otra acción que diversificar. La comparación debía hacerse frente a caja y las otras candidatas. AUTO1 resiste incluso menos cambio probabilístico. Si se aplica el mismo estrés de 25% a 33%, da 13,28% frente al 13,48% de ICHR. Eso no implica que las dos empresas deban tener la misma probabilidad. La obligación es usar un criterio de evidencia comparable.
3. El primer dictamen no está guardado. Solo se infiere la objeción por la respuesta del PM. La revisión a 3% + 3% es débil porque recupera el 25% inicial para satisfacer coherencia sin dejar un puente de convicción ni nueva evidencia. Exigir en cada ronda una tabla de supuesto anterior, objeción, evidencia, supuesto revisado, decisión y razón.
4. El gate actuó bien al impedir el aumento sin factores. Debía informarse al PM antes de seleccionar. El Auditor mezcla una incompatibilidad operativa real con una diferencia entre EBITDA actual y exigido que es inherente al crecimiento. El +81% desde mínimos requiere precio y fecha. Con US$17,40 de mínimo del memo y US$30,68 da +76,3%. Esa comparación no fundamenta un veto. El margen estrecho y REVIEW sí justifican cautela. El 3% está debajo del piso guía. Eso por sí mismo no implica una infracción.
5. AG1 se demoró por una objeción referida a otra empresa. La objeción alta identifica ICHR según el export. En auditor.py L36–43 el esquema no exige ticker, alcance ni identidad de orden. En orquestador_decision.py L242–252 se marcan todas las acciones de aumento de la propuesta. El Auditor recibe la decisión y alertas, sin un detalle inequívoco de propuesta vs autorización por línea. Separar la revisión de mérito de una orden prohibida de la revisión de las que sobreviven.
Cuánto vale la caja
- Doy 4,33% como dato de la corrida. Una cotización de descuento de T-bill a 13 semanas no asegura esa tasa por tres o cuatro años ni acredita que la cuenta cobre ese rendimiento. Usar rendimiento realizable neto del vehículo y trayectoria de reinversión. Medir la porción realmente invertida en letras, saldos sin remunerar, comisiones y FX.
- El cálculo aproximado del PM es reproducible. 3% × (16,0−4,33) + 3% × (15,2−4,33) = 0,676 puntos de NAV por año. Solo AG1 explica 0,326 puntos. Es una aproximación con tasas anualizadas de horizontes diferentes, no una proyección literal de alfa a un año. El estrés de ambos bears sería −3,43 puntos de NAV sobre capital inicial antes de carry, con realizaciones en fechas distintas. No es VaR ni una pérdida esperada.
- La afirmación de que el spread y FX necesariamente consumen 0,676 puntos no está demostrada. A modo de escala, 50 puntos básicos de fricción por el 6% del NAV son 3 puntos básicos del NAV una vez. La incertidumbre de valoración sí puede superar el excedente sobre el hurdle, que a esos pesos es apenas 3,6 puntos básicos anuales. Sobre caja, el juicio es distinto.
- A P L435 el PM atribuye 9,8% de bull implícito a AUTO1. Manteniendo la relación 55:25 entre base y bear, el resultado medio condicional sin bull es US$22,743. Para 15% a cuatro años se requiere 19,36% de bull. Fijando bear en 25% se requiere 19,13%. El 9,8% con la primera convención equivale a exigir aproximadamente 12,2% anual. No lo usaría como evidencia de ventaja sin la tasa y la regla de redistribución. Una cotización sola no identifica tres probabilidades.
- El −7,4 de la canasta respecto de la caja en el anexo sale de −6,86% frente a +0,55%. Es ventaja histórica de caja en ese intervalo. No demuestra que convenga extenderla. El falsador del PM, que exige canasta +10% y además MKSI o IREN +20% sin tocar gatillos al 31/3, puede ignorar un rally amplio. Mantener independiente la alerta automática de rezago de 5 puntos del anexo. Añadir revisión semanal de la mejor alternativa admisible y libro contrafáctico con hora de decisión, primer precio operable, motivo de rechazo, cartera propuesta, autorizada y ejecutada. La corrida fue antes de la apertura regular de EE.UU. No usar un cierre anterior como precio ejecutable garantizado.
- La medida del sesgo requiere separar rechazo por valoración, por calidad de dato, por IPS y por demora. Repetir la sesión corrigiendo solo factores, solo demora y luego ambas cosas. Manteniendo fijas las órdenes de la segunda propuesta y la objeción local, quitar solo la demora global permitiría considerar AG1 al 3%. Corregir factores por sí solo no garantiza que desaparezca la objeción. Una nueva llamada podría decidir otra cartera.
Política propuesta
Alta por ticker demora solo la orden afectada y las dependientes. Alta por concentración restringe al grupo que la agrava. Alta sistémica, precios indisponibles de manera general, IPS agregado o financiación común no reconciliada pueden demorar todos los aumentos. Tras quitar una orden, volver a calcular caja, factores, límites y vinculaciones. Mantener las reducciones justificadas y no ejecutar automáticamente órdenes diferidas al ciclo siguiente. Diferenciar técnicamente «bloqueada» de «demorada». Una alerta alta sin alcance válido exige clasificación, no inferir alcance desde prosa.
6. Las diez fichas reconstruidas y las reglas 16 a 22
Decisión de diseño. Conservar la reconstrucción barata desde el dossier. Diferenciar una reparación verificable de una discrepancia pendiente. Ninguna de las diez cambió de zona al destrabarse. Eso limita el efecto directo en compras ese día, pero no elimina el impacto en ventas, prioridades y precios futuros.

| Ficha | Lectura y dictamen |
|---|---|
| BELFB | 3,6% → −1,9%. RECORTE estable en el cálculo publicado. Un diferencial del 14% en el bull amerita reconstruir clases, acciones e intereses antes de creer el nivel. Veredicto antiguo. |
| HIMS | 1,6% sin cambio. Cero frente a 0,20 en el bear es poco material en dólares. Aceptar la zona por ahora. Seguir convertible y earn-outs sin duplicarlos. |
| LMND | 5,0% → −0,6%. Cotejar el 10% de diferencia del bull y todo el puente, incluido capital regulado y General Catalyst. Recuperar la valoración por patrimonio o excedente realmente distribuible. Veredicto antiguo. |
| MTZ | 6,0%. Destrabe razonable en este caso por la conciliación del préstamo. Citar una fecha próxima a «8-K» no prueba que el analista ajustó el balance. Verificar la refinanciación completa, sin sumar la emisión y el crédito cancelado. |
| NRG | Puente 4,5%, combinación 0,8%, memo 10,3%. No elegiría mecánicamente ninguna. La deuda neta pasó de 20.710 a 22.904 M, +2.194 M, y se reutilizó el veredicto anterior. Conciliar los tres escenarios con el mismo balance y calcular valor por acción. Puede esperar sin compra en las tres lecturas. No vender por valoración mientras difiera la acción. |
| POET | 4,8%. Acepto la verificación documental parcial. Localizar una secuencia de dígitos en un documento no acredita fila, período, signo, moneda o uso de fondos. Pedir encabezados más fila y separar efectivo de instrumentos. |
| S | 5,8%. Acepto el principal de 1.437,5 M del filing frente al cero viejo. La regla general es demasiado permisiva. Distinguir nominal de saldo contable y comprobar instrumento por instrumento. |
| SHMD | −11,0%. El bear cero frente a 0,80 no cambia la salida del motor porque el puente ya eligió cero. Reconciliar efectivo, prelación y dilución antes de concluir pérdida total. |
| SYM | −4,3%. Corregir una sola clase es razonable. 605,7 M frente a 606,3 M implícitos es un control de plausibilidad. En Up-C contar derechos económicos A y unidades intercambiables externas una sola vez, sin sumar de nuevo las acciones de voto ni deducir dos veces minoritarios. Veredicto antiguo. |
| VST | 7,5% → 4,9%. Déficit de 1.457 M bajo la convención del pack. El cambio de deuda neta puede aproximar el uso de caja. No permite inferir qué se tomó prestado, cuándo ni cuánto efectivo quedó. |

El mínimo por escenario puede ordenar una venta que ninguna tesis respalda
Con probabilidades 25/50/25, el modelo A da 150/100/20 y el B da 130/100/40. Ambos valen 92,50. El mínimo por estado da 130/100/20, es decir 87,50. A 71 y tres años los dos modelos dan 9,2% anual, MANTENER. El híbrido da 7,2%, RECORTE. Es un límite inferior útil en un estrés. Tratarlo como el pronóstico central castiga sistemáticamente la discrepancia. La prudencia de entrada puede inducir una salida agresiva.

En ficha.py L765–845 el tope se activa donde la diferencia supera el 5%. La prueba de 3× solo observa el base o un sustituto y exige dos positivos. Puede pasar un base 0 frente a 100, un error de 2,9× o una unidad equivocada solo en el bull. El recálculo conserva el tope, pero por sí solo no regenera las notas comparativas. Se puede mostrar la zona de ayer junto a la vigente. Persistir ambos conjuntos de valores con sus entradas y actualizar las tres lecturas todos los días.

Usaría el puente conciliado como valor reproducible y el memo como control de fidelidad. Comparar primero moneda, fecha, período, perímetro y acciones. Medir el efecto absoluto ponderado y la distancia a cada frontera. Si todas las lecturas sostienen la acción, mantener la ficha visible con un incidente trazable. Si el desacuerdo invierte una acción, suspender esa acción de valoración y reextraer el campo divergente. Preservar siempre la gestión del riesgo por tesis rota o IPS. Antes de reabrir NRG comparar con el memo actualizado por la nueva deuda. El titular de Trefis es un incidente distinto.
Pruebas aisladas del código de la rama

| Prueba | Resultado | Reparación |
|---|---|---|
| AG1, importes redondeados de P | +1.739 M de reclasificación y 39 M de pasivo elevan la caja de 757 a 2.496 M. | Tipar el ajuste por su naturaleza económica, con cambios independientes de deuda, caja libre, restringida y otras inversiones. |
| EV final 200, diez acciones, deuda neta cero y 20 de dividendos comunes | El valor por acción cae de 20 a 18. Al sumar el cobro de 2, el accionista conserva 20 antes de impuestos y reinversión. | Guardar calendario de cobros y títulos en cada fecha. Repetir con recompra y retención de SBC, donde no se debe sumar el importe repartido. |
| Convertible con principal 50 pagadero en efectivo, 5 acciones potenciales, strike 10, cap 30, EV 200 y 10 acciones | Si el principal está en deuda, el resolver da 15. Si se excluye del saldo inicial y se marca fuera de deuda XBRL da 20. El valor económico, bajo idénticos compromisos y cobertura, sigue siendo 15. | Revisar ficha.py L335–347. Restar principal exactamente una vez también al convertir. Verificar que la combinación sea alcanzable en ingesta o prohibirla explícitamente. Probar debajo del strike, entre strike y cap y por encima. Detectar falta de convergencia tras 60 pasos y publicar residual. |
| Cita de deuda con solo la portada https://www.sec.gov/ | La función de clasificación de cita la acepta. La bifurcación de deuda de ficha.py L620–643 tiene un umbral del 20%. No es una regla universal de máximo. | Exigir emisor, accession, fecha disponible, tabla, concepto, escala y monto. Probar también una deuda vieja demasiado alta y diferencias menores al 20% que mueven zona. |

El caso sintético de conversión no demuestra un error en MKSI. Aun con principal correcto, una función terminal no garantiza que haya liquidez para liquidarlo al vencimiento. El medio de pago, las fechas y el ejercicio de la cobertura importan.

Regla 22. Aprobado impedir escritura después de error de lectura y guardar backup. Ignorar campos desconocidos puede perderlos al reescribir desde un lector antiguo. Exigir versión de esquema, conservación de los campos o rechazo de escritura, reemplazo atómico, control de escritor concurrente y prueba de ida y vuelta. Validar el contenido y los topes de cada una de las 29 fichas además de contarlas. Si se reutiliza un veredicto, registrar su fecha, versión y los campos no revalidados.
7. ¿Se sostiene la calidad sin supervisión?
Se sostiene la capacidad de investigación. La fidelidad de la valuación sigue necesitando supervisión. Hay análisis de unidades, contratos, colateral, competidores y pérdidas permanentes que aportan diferencia real. Los propios memos advierten de cifras que el motor continúa usando. Los 14 PASS y 2 REVIEW de ingesta tampoco miden lo mismo en todos los países. Las cinco extranjeras muestran problemas diferentes. AUTO1 necesita reconciliar ABS, las dos asiáticas dependen de fuentes locales y dividendos, TGB exige capex en su moneda y POET necesita verificar vencimientos y acceso a caja.
Normalización, probabilidades y falsadores
- Ocho alertas de récord. Para TLN, VST y SANM armar primero historia pro forma del perímetro adquirido y su deuda. Para CRDO probar volumen, cuota y margen sobre la escala nueva. S usa ventas como métrica terminal y una alerta de EBITDA no valida el múltiplo de ventas. CENX requiere normalizar electricidad y política comercial. EME tiene una serie incompleta y MOD es perímetro escindido más una adquisición pendiente. La etiqueta conjunta no identifica por sí sola optimismo. Pedir para cada expansión un puente del récord al año medio con volumen orgánico, negocios adquiridos, precio, margen y capital incremental. Las proyecciones generosas pueden coexistir con una baja rentabilidad a precios altos.
- Frecuencias. Cuatro veces 20/55/25 y cuatro veces 20/50/30. Doce bull citan tasas base de filas pendientes de verificación. El bear de TGB es un decimotercer uso. La redacción de una justificación mejoró, la calibración sigue abierta. Una frecuencia de crecimiento de ventas no mide la probabilidad conjunta de crecimiento, margen récord y múltiplo alto. El trabajo de TLN, MTZ y UEC contextualiza mejor el mecanismo. Las compensaciones que vuelven al punto de partida en AUTO1 o un ciclo comparable en ASMPT convencen menos.
- Prueba operativa. Conservar ±10 puntos como estrés común, sumar la distancia exacta al cambio de acción y un rango calculado con pares comparables. Una probabilidad sin fundamento merece REVIEW si puede mover la decisión, financiar un riesgo de ruina o justificar una concentración. Medir después con rangos excluyentes de resultado definidos antes de la fecha, Brier multiclase y calibración por grupos. Comparar contra un pronóstico simple registrado a la vez. Guardar también las ideas descartadas.
- Falsación. Un número reportado por la compañía es observable, pero la vara puede seguir siendo un umbral inventado por el analista. Registrar fuente y fecha de la guía, consenso con número de estimaciones, comparable o serie sectorial, normalización, unidad, período, fecha de publicación y acción si se cumple o falta. Los secundarios aportan cuando distinguen demanda, margen, cuota, liquidez o financiación antes del cierre anual. Hacer seguimiento de un deterioro probable sin afirmar que ya ocurrió el evento final.
- Anclaje. El test de dos casos no identifica sesgo ni permite descartarlo. ICHR varía +12%, LMND −10%, con cambio de horizonte en la segunda y filtraciones en ambas. Anonimizar el ejemplo de LMND, retirar commits, múltiplos implícitos, capitalización y objetivos de la etapa ciega. Mantener idénticos corte, fuentes operativas, horizonte y reglas. Sortear orden, repetir con y sin precio y medir dispersión entre corridas idénticas. Usar 4–6 nombres para depurar y después una cohorte mayor predefinida, por ejemplo 20–30 para estimar la variabilidad inicial. No prometer potencia estadística por ese tamaño. Comparar cambio de valor y de zona frente a la repetición de control. Para la marca LEGACY hacer un segundo experimento que varíe solo esa etiqueta. Las decisiones históricas no identifican su efecto causal.
Otros cambios del anexo
1. Acciones y deuda. La portada mejora la actualidad. Validar derecho económico, fecha de recuento, unidades, ADR, autocartera y emisiones posteriores. La suma mayor de contextos dimensionales puede duplicar total y componente, o perder instrumentos en otro eje. Reconciliar cada familia una vez con notas y vencimientos, separar nominal y valor libro. El máximo histórico puede conservar deuda amortizada. Marcar una estimación incompleta como tal.
2. Aseguradoras y compromisos. La caja del holding de OSCR a diciembre de 2025 es un ancla histórica. Pedir dividendos permitidos, excedente regulatorio y liquidez actual. Pasar earn-outs de HIMS, obligaciones de IREN y restricciones relevantes al registro de dependencias. Un cambio material debe reabrir el control aunque el hash principal no se mueva. Evitar deducir capex y después el mismo compromiso como deuda. Emparejar escrow y pasivo garantizado solo si compensan económicamente y por contrato.
3. Extranjeras. Conservar FY verificable y TTM claramente separado. Reconstruir TTM como FY más acumulado presente menos acumulado comparable. Un EV de hoy sobre último FY es válido si se identifica el rezago. No proyectar desde ese FY volviendo a acreditar flujos que el balance reciente ya contiene. Registrar cierre, publicación y acceso efectivo. Aprobar el hash en moneda de origen con recálculo independiente de precio, FX y límites. Incorporar hechos críticos de 6-K y mercados locales incluso sin estados contables. Parada física, impago, pérdida de licencia o retirada de guía merecen revisión acotada si se confirman.
4. Verificación. Conservar la cobertura XBRL y documental por separado y extender las mismas garantías al camino pago. La cita textual en el memo prueba la fidelidad de extracción, no la fuente externa. En verificador.py L162–175 y 327–349 exigir contexto del documento y respaldo simétrico. Aplicar siempre lo que reduce valor puede perjudicar al tenedor. De 15 deeps con ajustes, cero rechazos es compatible con controles insuficientes. Hacer anulables los campos de juicio faltantes y usar memos congelados para detectar invenciones de métrica, múltiplo, clase o probabilidad.
5. Operación. El avance exigido y la recuperación tras reinicio son mejoras. Cinco minutos de gracia son plausibles con lock inmediato, pero un lock común no identifica al dueño. Probar reloj atrasado, cuota que vuelve a fallar sin progreso, dos lanzadores, reinicio entre escritura y cierre, pedido inválido y lote parcial. Usar identificador por intento, bloqueo atómico, reanudación idempotente, máximo de reintentos sin progreso y alerta sobre antigüedad. Un PM diario es suficiente para nuevas ideas ordinarias. Una tesis rota, evento de solvencia o riesgo de posición exige aviso y revisión extraordinaria antes de la siguiente ventana operable. El export no acredita que cada una de estas rutas haya sido probada en vivo.
8. Orden de reparación y prueba de aceptación
El orden siguiente cubre P1–P6 y B1–B8 del principal. Las pérdidas de dividendos, la tipificación de ajustes y la conciliación del memo, halladas fuera de esa lista, tienen la misma prioridad que la primera etapa.

| Orden | Incidencia | Criterio de aceptación |
|---|---|---|
| 1 | B6, B7, B5 | Clasificar ICHR, MKSI, LMND y BELFB con evidencia sin inventar cargas cero. PM ve elegibilidad antes de proponer. Guardar ambas auditorías, inputs y acciones por orden. Bloqueo de ICHR no demora AG1 salvo dependencia expresa. Una alerta sistémica sí demora ambas. |
| 2 | P1, P2 | En data_pack.py L850–868, una deuda vieja igual a cero no debe impedir usar evidencia vigente. Probar S, EME y UEC y un caso con convertible ya incluido. En L769 y 911, capex ausente deja FCF, yield y toda métrica dependiente sin dato salvo prueba explícita de cero. TGB debe salir negativo al incorporar inversiones reales. |
| 3 | B3, B2, B1 | Registrar éxito, resultados utilizables, hora, documentos y errores por proveedor. Cinco intentos no equivalen a cinco verificaciones. Los 429 de HIMS, MTZ, CENX, CIEN y BELFB se muestran como cobertura parcial. Distinguir hipótesis en Trefis de una acusación o informe real. Escalar de inmediato si una noticia crítica afecta una orden. |
| 4 | P4, P3 | Mercado de origen, FX y eventos posteriores. Rechazar una columna trimestral anterior presentada como la última. Probar 0522.HK, 3445.T, POET, CIEN y MOD, preservando comparables de igual duración. |
| 5 | P5, P6 | Añadir asociadas con participación, impuestos, descuento y bloqueo, evitando duplicar resultados. Si cambian zona, adelantar a la primera etapa. Distinguir en runway falta de liquidez, falta de consumo de caja y consumo no positivo. |
| 6 | B4, B8 | Medir prefijo reutilizable de los 336.000 tokens y coste efectivo, sin cachear cambios de decisión o fuentes caducadas. Corregir la diferencia documental Sonnet 5.5/Opus. Comparar ambos a ciegas sobre las mismas objeciones con acceso a evidencia equivalente. |

Condición para escalar
Repetir la foto del 22/12 en sombra. Primero reproducir lo observado. Luego corregir por bloques para atribuir cada movimiento e informar qué habría cambiado en precio, selección, peso y ejecución. Incluir una compra holgada con financiación y datos buenos, una venta por tesis rota, una venta inducida solo por el mínimo de dos modelos, una rotación con restricciones compartidas y un mercado sin oportunidades. Medir coste de los rechazos contra caja y una canasta invertible fijada ex ante.

Seguiría generando investigación. Esperaría para delegar capital hasta reproducir las órdenes y sus motivos, cerrar las conciliaciones materiales, observar que el PM despliega cuando la ventaja es amplia y comprobar que puede abstenerse sin depender de un bloqueo incidental. El test decisivo de la próxima tanda es que la recomendación sobreviva a corregir los datos, explicitar los supuestos y quitar los impedimentos accidentales.
Evidencia y reproducibilidad
Las referencias P, A, B, D y F identifican el principal, ambos anexos de memos, cambios y tanda anterior. Las líneas corresponden a las copias leídas. La rama puede cambiar. Se identifican los blobs de Git, no commits del despliegue.
- P · data/exports/auditoria_tanda3_16deeps_PM_2026-12-22.md · blob 9cbc65aa5ef6
- A · data/exports/auditoria_tanda3_memos_A_2026-12-22.md · blob 86da4eb57b31
- B · data/exports/auditoria_tanda3_memos_B_2026-12-22.md · blob aaa90692c24a
- D · data/exports/cambios_post_tanda2_para_auditoria_2026-12-21.md · blob 18821d292578
- F · data/exports/auditoria_conjunto_4deeps_PM_2026-12-18.md · blob a927f07b7646
- old · data/exports/analisis_ichr_mksi.md · blob 2beb98ab0719
- ficha · backend/agentes/ficha.py · blob f5b9e6c81572
- data_pack · backend/agentes/data_pack.py · blob a374c30c5e3a
- auditor · backend/agentes/auditor.py · blob 26370ccf5b46
- orquestador_decision · backend/agentes/orquestador_decision.py · blob 4fde189e2e20
- verificador · backend/agentes/verificador.py · blob 3a9bde34709e
- packet_pm · backend/agentes/packet_pm.py · blob 2d6e2be9cc22
- rehacer_fichas · ops/rehacer_fichas.py · blob 6ce096e61959
- claude_programado · ops/claude_programado.py · blob 0cc9ef399ea1
- news · backend/services/news.py · blob 1090ae5f8985
Contrastes externos seleccionados
- AUTO1 · informe anual 2025, colateral ABS y efectivo restringido
- AUTO1 · informe 3T26, copia del reporte
- AUTO1 · presentación 3T26, pp. de fondeo y balance
- AUTO1 · acciones en circulación
- TLN · resultados y recompra acelerada
- TLN · obligación por capacidad futura
- ASMPT · resultados 3T26 y pedidos
- RS Technologies · información trimestral japonesa
- Credo · resultados del segundo trimestre fiscal de 2027
- MasTec · 8-K de diciembre
- SentinelOne · 10-Q de octubre de 2026
- Trekor · informe FY25, inversión y operación
- Trekor · 3T26
- Vistra · 10-Q, liquidez y hechos posteriores
- POET · efectivo e inversiones de corto plazo
- Sanmina · contraprestación de ZT y ajustes
- Century Aluminum · desglose de liquidez 3T26
- EMCOR · RPO y cargos
- MOD · acuerdo de fusión con Samsung
- Ciena · ventas y guía anual
- UEC · estados a octubre de 2026
- Ichor · resultados y conciliaciones GAAP
- Ichor · 10-Q
- MKS · resultados, FCF y EBITDA
- MKS · 10-Q y nota de deuda
- MKS · desinversión prevista de Ophir
- SEMI · actualización de diciembre, previsión WFE
- ICHR · referencia de precio
- MKSI · referencia de precio
