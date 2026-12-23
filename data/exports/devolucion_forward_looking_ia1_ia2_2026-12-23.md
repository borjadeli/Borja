# BORJA — Devoluciones a la consulta forward-looking (23-12-2026): cruce y verificación

Consulta: `data/exports/consulta_auditores_forward_looking_alpha_2026-12-23.md` (rama `destete-v2-fase3`, d6fd82a).
Estado: **IA2 (§1-§4) e IA1 (§5) completas; cruce en §6, propuesta mínima en §7.** No se tocó ningún prompt. Se corrigió un dato (SHMD) y un bug de la nota puente↔memo (§2a).

## 0. Qué dice IA2, en un párrafo

"Tu percepción es correcta a medias. El sistema describe mal la cola, pero en OKLO, LEU, WULF y WOLF describirla mejor
no cambia la conclusión: el problema es el precio de entrada, y eso apunta a discovery más que a valuación." SHMD es
la única donde la cola puede faltar de verdad. APLD, IREN y CSU.TO tienen el futuro bien representado. Prioridad:
(1) discovery con hipótesis de desajuste y precio registrado; (2) sección de cola + historial del management, con
un test controlado; (3) packet simétrico con "qué hay que creer". Qué no hacer: subir P(bull), sumar la cola al E[V],
alargar el horizonte a todos, bajar hurdles, cupo obligatorio de especulativas, medir por cantidad de candidatos.
IA2 corrige su propio cálculo de la tanda 4 (la P(bull) necesaria de 47-98% estaba mal; IA1 tenía razón).

## 1. Verificación de lo que IA2 marca como verificable

| # | Afirmación de IA2 | Resultado |
|---|---|---|
| 1 | Cola de OKLO: $320 para igualar la caja, $831 para el hurdle | ✔ exacta con la ficha: bull $49,48, E[V] $11,66; caja 4,33% a 5a → $25,20; 20% a 5a → $50,74; 5 pp del bull a la cola |
| 2 | `discovery_v1.md` no pide por qué el precio no lo ve; el doc 90 §5 (l.75-81) lo exigía | ✔ solo pide `por_que_ahora`; la "hipótesis de desajuste" del doc 90 nunca llegó al prompt |
| 3 | Un cuello nuevo no puede traer empresas (l.18-23) | ✔ |
| 4 | Un nombre sin score se saltea en las oportunidades del PM (`packet_pm.py:238`); cupos 6 contra 1 (`ips.yaml:73-74`) | ✔ |
| 5 | El futuro ocupa 5 líneas del método (`analista_metodo.md:135-139`); "bajá la convicción" si los escenarios superan lo normalizado (l.79-83) | ✔ |
| 6 | Los memos modelo del goteo no incluyen ningún pre-revenue; l.21 bloquea la pregunta del PM | ✔ (ICHR, LMND, MKSI; "el pedido es CIEGO") |
| 7 | La mesa muestra retorno y downside, sin upside (`packet_pm.py:283-287`); el radar no muestra tesis, variant ni bull (l.402-417) | ✔ |
| 8 | El Auditor solo tiene tipos de objeción a la baja; "Cómo objetás" duplicado; referencia vieja al ~90% invertido | ✔ y además el párrafo manda al "estacionamiento en ETFs", que **contradice la directiva vigente** (los ETF no se compran) |
| 9 | Segundo motor del "qué exige el precio" (`pm.py:95-103` → `futuro.puente_economico`): hurdle 15% para todas las clases y una sola caja neta terminal | ✔ WULF: el dossier trae −$13,27B (la del base) y se aplica también al bull y al bear. Es solo display, pero el PM ve dos "qué exige el precio" distintos para el mismo nombre |
| 10 | La calibración guarda solo el base (`calibracion_analista.py:66-69`); NOT_APPLICABLE con métrica ≤0 (l.101-102) | ✔ |
| 11 | El éxito de discovery = convicción ≥0,6 (`discovery_hitrate.py:54-60`); la propuesta no guarda el precio (`descubrimiento.py:32-40`) | ✔ |
| 12 | El triage juzga solo materialidad | ✔ |
| 13 | Residuo de la regla 2× (`tasas_base.calibracion_bull`, `verificador.py:574`) | ✔ nunca gatea (0 de 11 filas verificadas), pero sigue escribiendo la nota "calibración bull (D3)" en la ficha (p.ej. SHMD) |
| 14 | El encabezado del user prompt dice "ancla de la P(bull); elegí UNA" (`analista.py:384, 406`) | ✔ contradice el prompt nuevo ("punto de partida, no techo") |

**14 de 14 se sostienen.** No encontré afirmaciones falsas. Lo que IA2 marca como supuesto propio (planta completa de
LEU, economía por unidad de OKLO, MW de WULF) no lo re-hice.

## 2. Lo que IA2 no vio (verificado acá)

**a) SHMD: la tabla de IA2 usa los números del memo (+4,8%); la ficha dice −9,5%.** La diferencia es un dato. El pack
trae una deuda neta de $89M, que son los pasivos financieros CORRIENTES de dic-2025: incluyen la obligación con XJ
Harbour, liquidada en acciones en enero de 2026, y warrants a valor razonable. El memo ya lo advertía (memo SHMD l.21-26)
y estima ~$40M incluyendo los convertibles, que el puente ya cuenta aparte como instrumentos. Simulación con el motor de
la ficha (sin escribir nada):

| Deuda neta | bull | base | bear | E[V] | Retorno/año |
|---|---|---|---|---|---|
| $89M (pack, hoy en la ficha) | $4,82 | $1,62 | $0,00 | $1,69 | −9,5% |
| $40M (memo, con convertibles: doble conteo) | $5,46 | $2,36 | $0,39 | $2,29 | 0,0% |
| $25M (aprox. sin convertibles) | $5,65 | $2,56 | $0,60 | $2,49 | +3,0% |

La zona no cambia: sigue debajo de la caja y del hurdle del 20%. Pero el "bear = 0" de SHMD que viste en la tanda 3 es
en buena parte un error de dato, no de juicio.

**HECHO 23-12 18:30Z (mantenimiento por dato, protocolo):** verificado en fuente primaria y cargado como override del
deep del 21-12. Deuda sin convertibles €23,4M al 30-jun (6-K 2026-08-25, accn 0001104659-26-100518) + arrendamientos
€8,3M − caja €18,3M al 31-ago (424B3 2026-10-01, accn 0001104659-26-112578, Capitalization; €1 = $1,1394) = $15,27M,
más el préstamo convertible Black Forest ($3,44M, marcado dentro de la deuda en el inventario) = **$18,7M**. Las notas
2028/2029 y los warrants siguen como instrumentos. Acciones sin tocar. Resultado al precio de hoy ($2,705): bull $5,73 ·
base $2,64 · bear $0,68 (antes $4,82 / $1,62 / $0,00); retorno esperado **−9,5% → −1,7%/año**; zona sin cambio. El
puente concilia con el memo en bull y base; queda una diferencia en el bear ($0,68 contra $0,80). Backups
`data/fichas_v2.json.bak_20261223_shmd_deuda` y `data/overrides_fichas.json.bak_20261223_shmd_deuda`.

**Bug encontrado al hacerlo (arreglado, con test):** la nota "puente↔memo NO CONCILIADO" se calculaba con la deuda del
PACK, antes de aplicar el override. La ficha quedaba valuada con el dato corregido, pero la nota mostraba los números
viejos. Pasaba en SHMD y en EXE: la nota decía bear $26,18, cuando el puente ya daba $30,74. Ahora
`ficha.refrescar_reconciliacion` rehace la nota después del override (`ficha_store.escribir_ficha_desde_dossier`). Test:
`tests/test_escribir_ficha.py::test_override_de_datos_rehace_la_nota_puente_memo`, que falla sin el arreglo. Suite:
1850 verdes. SHMD y EXE se rehicieron con el código nuevo. Las otras 9 fichas con override no tienen nota vieja. Queda
pendiente: `mantenimiento_fichas.liberar` recalcula sin rehacer la nota (no tiene el dossier a mano), pero hoy no hay
ninguna ficha afectada.

**b) El discovery no corre.** Ningún job del scheduler llama al `AgenteDiscovery`: solo se lanza a mano con
`ops.cola_propuestas`. Hay 15 propuestas en total, todas de noviembre. De los 227 pedidos de la Research Queue, ninguno
viene de discovery ni del inbox. Son del operador (re-deeps de fichas perdidas y extranjeras), del PM y de
revalidaciones. Los 23 pendientes de hoy son casi todos nombres muy cubiertos (MU, MRVL, CCJ, COHR, LITE, RKLB, CRWV…).
Esto refuerza la prioridad 1 de IA2: el motor de alpha está apagado. Mejorar el prompt de un agente que no corre no
cambia nada; el primer paso es que corra.

**c) "Cada semana sin registro se pierde" es cierto a medias.** El precio del día de la propuesta se puede reconstruir
después con el historial de precios y la fecha. Lo que no se puede reconstruir es la hipótesis de desajuste escrita
antes de saber el resultado. Lo urgente es ese campo.

**d) El reparo de IA2 sobre el diagnóstico es válido.** "Sacar los límites no generó candidatos" se midió recalculando
60 fichas con memos escritos con los prompts viejos. El cambio del Analista (la tasa base es un punto de partida, no un
techo) no se probó en ningún deep nuevo.

## 3. Dónde coincido y dónde matizo

**Coincido:**
- **El diagnóstico central.** En OKLO, LEU, WULF y WOLF la cola necesaria es de 10 a 41 veces el precio. Ahí no falla
  la representación: están caros. El sistema no está ciego en esos nombres.
- **La sección de cola descriptiva**, que no toca los escenarios ni el E[V], y el historial del management. Cumple el
  mandato: es información, no una regla.
- **Un Auditor con `upside_omitido` y `cola_sin_sustento`**, sin obligación de usarlos y con el mismo hit-rate.
- **Un packet simétrico**: el upside junto al downside, y las alternativas rechazadas con su precio de entonces y el de hoy.
- **Medir el bull y los hitos.** Hoy nada detecta un sesgo optimista.
- **La lista de qué no hacer**, completa.

**Matizo:**
- **"Cada escenario representa el promedio de su grupo de resultados".** IA2 lo deja a criterio del operador. Mi
  opinión: es una definición, no una regla, y es la correcta para que el E[V] sea de verdad un valor esperado. Con una
  cola larga, el promedio de los casos buenos queda por encima del caso bueno típico, y ahí se pierde la tesis
  power-law sin que nadie lo note. Pero cambia los escenarios, así que no lo metería en el mismo brazo del test.
- **El costo del test.** 2 brazos × 3 réplicas × 6 nombres = 36 corridas de escenarios. Por goteo serían unas 5 horas
  de cupo. Por API serían unos $8 (Opus, reescribiendo solo escenarios y futuro con las secciones 1-2 congeladas).
  Propongo hacerlo por API: es reproducible, con el mismo modelo y esfuerzo. La otra opción es bajar a 2 réplicas.
- **El orden dentro de discovery.** Primero que corra por disparador (doc 90), después los campos nuevos.

## 4. Propuesta

**A. Mantenimiento (protocolo, sin preguntar)**
1. ~~SHMD: verificar la deuda neta en el 6-K de H1-2026, cargar override y recalcular.~~ HECHO (§2a).
2. NBIS: el goteo la ingestó EN_REVISION por un conflicto de acciones Clase A/B. La resuelve el Paso 0 del goteo cuando
   se renueve el cupo (22:10 UTC).

**B. Arreglos chicos que cambian lo que ve el PM o el Analista — HECHOS 23-12 con el OK del operador ("dale")**
3. **Un solo puente.** Sale `pm._puente_txt`, el 2º motor que imprimía `futuro.puente_economico` en cada dossier del
   PM (hurdle 15% fijo y la caja neta del base en los tres escenarios). En su lugar, cada ficha del paquete trae una
   línea con su propio puente por escenario, el mismo que da la zona. Ejemplo:
   `por escenario a 5a (puente de la ficha, precio $20.39): bull $49.48 (2.43x, p10) · base $12.12 (0.59x, p50) ·
   bear $1.63 (0.08x, p40) · E[V] $11.66`. Así el PM ve el upside al lado del downside, que era el hueco de la mesa
   señalado por IA2, sin agregar ningún motor nuevo. `futuro.puente_economico` queda en la biblioteca, pero ya no lo
   usa el PM.
4. **Sale el residuo del 2×.** `tasas_base.calibracion_bull` → `ancla_desconocida`: solo queda la procedencia, porque
   un ancla que no está en la tabla es una cita inventada y eso es review. Ya no hay tope ni nota de "calibración bull
   (D3)". La nota desaparece de cada ficha en su próximo rehacer o deep. El encabezado del Analista ahora dice "punto
   de partida para tus probabilidades, no un techo" (`analista.py`, los 3 lugares).
5. **Auditor (`prompts/auditor_v1.md`).** La objeción de coherencia queda, pero sin el "~90% invertido" ni el
   "estacionamiento en ETFs": si no hay dónde poner el capital, la respuesta es la caja justificada. Se borró la sección
   "Cómo objetás" duplicada.

Tests: `test_render_pm_no_imprime_un_segundo_puente`, `test_packet_muestra_cada_escenario_con_el_puente_de_la_ficha`,
`test_verificador_sin_tope_2x_ni_nota_de_calibracion`, `test_verificador_review_con_ancla_inventada` y
`test_ancla_desconocida_solo_mira_la_procedencia`. Suite: 1848 verdes.

**Qué mirar en la próxima corrida real del PM:**
- que en DOSSIERS VIGENTES no aparezca ningún "PUENTE ECONÓMICO";
- que cada ficha del paquete traiga su línea "por escenario";
- que el PM no cite un "qué exige el precio" del 15% en una especulativa.

El PM corre como subproceso y ve el código nuevo sin reiniciar el host.

**C. Lo de fondo — EN ESPERA de IA1.** Directiva del operador (23-12): "seamos inteligentes, no agreguemos código por
agregar". Cuando llegue IA1 se elige lo mínimo que cambie decisiones; no se construye la lista entera.
6. Discovery: que corra por disparador; campos `desajuste`, `que_lo_haria_visible` y `quien_mas_lo_sabe`; precio y
   múltiplo del día, puestos por código; registro con las rechazadas a 6, 12 y 24 meses; nombres sin score visibles
   para el PM.
7. Analista: sección de cola + historial del management (sin tocar escenarios) y reemplazar "bajá la convicción".
   Pasa a producción solo después del test controlado.
8. Packet: upside simétrico, "qué hay que creer" con el motor de la ficha, alternativas rechazadas.
9. Auditor: `upside_omitido` y `cola_sin_sustento`.
10. Medición: congelar bull y hitos, revisión a 6, 12 y 24 meses.

## 5. IA1 (llegó 23-12 noche): verificación

**Qué dice, en un párrafo.** "Comparto parcialmente tu percepción, pero estás subestimando cuánto futuro ya incorporan
algunos análisis." Hay tres problemas distintos: llegar antes; entender cómo una transformación industrial se vuelve
riqueza **por acción** para el que compra hoy; y que el PM se anime cuando la ventaja es defendible. Sus prioridades:
(1) una sola cuenta por acción, arreglar los problemas financieros y registrar las alternativas rechazadas;
(2) mecanismo + historial del management en el turno que investiga; (3) discovery desde fuentes primarias
adelantadas, que mida también lo perdido. Cierre: *"un sistema para industrias del futuro puede terminar siendo
excelente explicando por qué todas las empresas innovadoras son riesgosas; eso es útil, pero insuficiente para el
mandato"*.

| # | Afirmación de IA1 | Resultado |
|---|---|---|
| 1 | Cola genérica (5 pp del bull a 10× el precio): OKLO −10,6% → −1,0%; 0 de 10 nombres negativos llegan a su referencia | ✔ recalculado (OKLO −1,01%) |
| 2 | OKLO: si la emisión del bull se hace a $20,39 y no a $40-50, el bull baja de $49,48 a $42,53 | ✔ exacto (284,49M de acciones) |
| 3 | LEU: el memo dice 34% de P(bull) implícita; la cuenta impresa da 37,0% | ✔ error de aritmética del memo (prosa, no código) |
| 4 | El PM leía dos cálculos distintos | ✔ — **ya arreglado** en 17968cb |
| 5 | Bug en `probabilidad_implicita_bull`: `or 1.0` convierte un peso 0 en 1 | ✔ (`futuro.py:248`). Hoy solo lo usa el snapshot de Brier del runner (contexto, no decide) |
| 6 | SHMD: XJ se canceló en acciones (€64,3M) y quedó un derivado de €6,8M | ✔ y además: es protección de precio **liquidable en ACCIONES** si XJ vende < $2,15, con tope (activo de €5,5M). A $2,70 está fuera del dinero. Es dilución del bear, no deuda → la corrección de §2a vale |
| 7 | APLD: el override de MAM no sobrevive a un deep nuevo (`senior_claims` no viaja del dossier) | ✔ **riesgo concreto**: el schema del dossier no tiene el campo y el backfill no lo copia. El 10-Q de enero dispara un deep por cadencia → la ficha nueva pierde el 13,5-15% de MAM y sale sobrevaluada (con nota "no conciliado", pero la zona se calcula con el valor inflado) |
| 8 | La curva de sombras descarta movimientos > 50% entre cortes | ✔ (`carteras_sombra.py:95`). Era un guard contra prints malos de ETFs (ITA); también borra a los ganadores (y perdedores) extremos, justo lo que se quiere medir |
| 9 | El Auditor no recibe el memo, ni el motivo del tamaño, ni las alternativas rechazadas; su schema pide el ticker de una orden o null → una omisión queda ambigua | ✔ (`auditor.py:106-129`) |
| 10 | Discovery descarta las empresas ya conocidas; si a una propuesta le falta la fuente, hereda las 2 primeras globales | ✔ las dos (`descubrimiento.py:425`, `:437`) |
| 11 | El T1 del Analista todavía dice "rendimiento mínimo exigido… compará contra el hurdle" | ✔ (`analista.py:409`) — contradice R1 (el hurdle es referencia), que solo se aplicó al PM |
| 12 | 27 de 55 vigentes rendían > 4,33% y el PM dejó 87% en caja | ✔ hoy son **32 de 60** (5 COMPRA, 13 MANTENER, 14 RECORTE). IREN 19,5% (especulativa, ref. 20%), SMCI 19,4% y ICHR 18,4% en COMPRA |
| 13 | El doc 90 l.84 supone que el cliente ≥10% sale con nombre en el 10-K; ASC 280 no lo exige | correcto como norma (no re-verificado en la fuente) |

No re-hice las sensibilidades de APLD (Serie G a $8) ni de IREN (emisión a $10): son juicio con aritmética simple.

## 6. Cruce IA1 × IA2

**Convergen (las dos, por separado):**
1. **La cola genérica no rescata a OKLO, LEU, WULF ni WOLF.** Lo que importa es el *mecanismo* que cambia el valor por
   acción y su fecha. No se suma una cola al E[V].
2. **Una sola cuenta por acción para el PM.** HECHO.
3. **SHMD: primero el balance.** HECHO y re-verificado con el derivado de XJ.
4. **El Analista: mecanismo + historial del management**, en prosa, sin tocar los escenarios. IA1 agrega que no hacen
   falta campos de salida nuevos (el PM lee el memo).
5. **Cada escenario como media condicional de su grupo.** IA2 lo propone; IA1: "tres estados bastan si cada importe es
   una media condicional defendible". Es una definición, no una regla.
6. **"Bajá la convicción" (método l.79-83) es una penalización a toda expansión** → reemplazarla por una descripción
   (IA2: "qué parte está probada, contratada o supuesta"; IA1: un solo contraste del valle).
7. **El Auditor tiene que poder objetar la espera**, sin cuota de tesis alcistas y con el mismo hit-rate.
8. **Discovery desde el primer documento primario** (contrato, permiso, financiación, calificación), siguiendo el dinero
   y diciendo por qué todavía no está en el precio. Registrar el precio y lo rechazado.
9. **Probar barato primero.** IA1: repetir el PM con las fichas congeladas antes de pagar réplicas de deeps.
10. **Qué no hacer**: cuarto escenario, prima de cola, alargar el horizonte para todos, bajar hurdles, cupos, score de
    management, medir por cantidad de compras.

**Solo IA1 (y verificado):** APLD pierde a MAM en el próximo deep; sombras que borran los saltos > 50%; el bug del
peso 0; el T1 con "mínimo exigido"; discovery que hereda fuentes y descarta conocidas ("una oportunidad nueva en una
empresa vieja"); el Auditor sin contexto para juzgar una omisión; IREN como el caso a mirar.

**Solo IA2:** discovery como prioridad 1 (IA1 la pone 3ª); campos estructurados en discovery; un test de 2 brazos. IA1
propone 4 brazos (con y sin tabla de tasas × con y sin mecanismo) y avisa que cuestan 20-60 deeps.

## 7. Propuesta mínima (criterio del operador: nada de código por agregar)

**A. Bugs que pueden dar una decisión o una medición equivocadas (chicos, con test):**
1. APLD: que `senior_claims` por escenario viaje del dossier a la ficha (el motor ya lo soporta; falta el campo en el
   schema, la copia y una línea en la extracción).
2. Sombras: el guard del 50% solo para los ETF; una acción que sube 70% es un dato, no un error.
3. `probabilidad_implicita_bull`: respetar los pesos 0.
4. Discovery: sin fuentes heredadas. Una empresa conocida con novedad queda visible en los descartes con su
   `por_que_ahora`, en lugar de desaparecer.

**B. Texto de prompts (las dos IAs convergen, sin campos nuevos):**
5. Analista T1: el hurdle como referencia (completa R1); cada escenario es la media de su grupo; "bajá la convicción"
   → "decí qué parte de la expansión está probada, contratada o supuesta"; los dos párrafos de IA1 en prosa: *qué
   podría cambiar materialmente el valor por acción* y *el historial de quienes asignan el capital*.
6. Discovery: el texto de IA1 ("partí del primer documento… seguí el dinero… qué parte pudo capturar ya el precio…
   podés concluir que no hay novedad").
7. Auditor: puede objetar la espera (`ticker` null y el nombre en el detalle), con la lista corta de las mejores
   alternativas no compradas que ya tiene el paquete.

**C. Medir antes de construir más:**
8. Repetir el PM con las fichas de hoy (~$3) o auditar el comité del domingo: ¿IREN, SMCI y APLD cambian con el
   paquete nuevo (un solo cálculo, el upside a la vista)? Es la prueba barata de IA1.
9. Una corrida manual de discovery con el texto nuevo (~$1), para ver si trae algo fuera del consenso antes de
   agendarla.
10. El efecto del texto del Analista se mira en los próximos deeps naturales de la cola, con VICR como control si
    entra. El experimento de 4 brazos queda diferido.

**Diferido (no se construye ahora):** el registro estructurado de eventos de discovery, los campos de alternativa
rechazada en la decisión del PM, la calibración del bull y los hitos, el experimento A-D con réplicas y la interfaz
del triage.

## 8. Prueba: PM corrido con el paquete (23-12, 19:16 UTC) y auditado

**Aplicado antes de correr** (commit `2103f34`, 1853 tests verdes): A.1-A.4 y B.5-B.7 de la §7.

**Decisión:** compra SMCI. El PM propuso 3% y la bajó a 2% después de la primera ronda del Auditor. Mantiene CSU.TO
7,5%, INTR 3% e ICHR 2%. Caja 85,5% (antes 87%). Fills del paper: SMCI 75 acciones a $27,17; INTR −4 acciones
(rebalanceo). Costo: solo PM + Auditor; el mes va en $162 de $200.

**Lo que se ve, con la lente de IA1:**
1. **SMCI no la trajo el paquete:** su ficha nueva entró a las 16:39 (re-deep de las fichas perdidas), después del PM
   de las 14:57. Ret. 19,4%, zona COMPRA, Verificador PASS. El conteo es diluido (659M básicas + ~157M de la
   preferida mandatoria a $27,50 ≈ 845M), así que la primera objeción del Auditor ("se calcula con 660M básicas")
   partía de una premisa falsa. El PM la contestó con el conteo correcto.
2. **El Auditor vio las alternativas no compradas** (IREN, APLD, AG1.DE, MKSI, GNRC) y **no objetó la espera**: el
   PM explicó cada una con un disparador fechado (APLD: 10-Q del 7-ene, ≤400M acciones o ≤$9,5; IREN: gatillo $12,19).
   Es coherente; n=1.
3. **El Auditor objeta "omisiones" que el análisis sí cubre.** La objeción ALTA (caso DOJ/Megaspeed) y la media
   (autorizado de 1.000M a 1.750M, ATM) ya están en el dossier de SMCI: red flag "legal_exportaciones" de
   severidad alta, el catalizador del voto del 4-feb y el ATM de $1,25B sin usar. El Auditor no ve el dossier, solo
   la tesis corta del PM. Es el punto 9 de IA1 (§5), visto en una corrida real.
4. **El hurdle sigue funcionando como umbral en el PM:** IREN queda afuera por 0,5 pp (19,5% contra 20%) y EXE se
   rechaza como "motivo (b): rinde bajo el hurdle". Causa: `prompts/pm_v1.md` l.101-104 obliga a elegir entre tres
   motivos de no compra, y uno es "(b) rinde bajo el hurdle". Esa lista contradice la l.17 ("el hurdle es la
   REFERENCIA… podés comprar por debajo"). Es un residuo de R1 en el prompt del PM.
5. **El arreglo de las notas puente↔memo llegó al PM:** EXE se lee con el retorno corregido (8,5%/a, 1,28× a 3 años).

**Propuesta (pide OK: son prompts y código):**
- **P1 (texto, 1 línea, PM):** el motivo (b) pasa a ser "le gana a la caja pero no a la referencia: decí qué del
  downside o de la evidencia no te deja aceptar ese retorno". Así quedarse a menos de 1 pp de la referencia no es una
  razón por sí sola. Cambia la decisión en los nombres de borde (hoy IREN; mañana cualquiera a 1 pp).
- **P2 (chico, Auditor):** pasarle las red flags y los catalizadores del dossier de cada nombre que el PM opera (2-4
  líneas), para que no gaste objeciones en lo que el análisis ya cubre, y decirle "si el dossier ya lo trae, objetá
  la valoración, no la omisión". Alternativa sin código: mirar el comité del domingo antes de decidir.
