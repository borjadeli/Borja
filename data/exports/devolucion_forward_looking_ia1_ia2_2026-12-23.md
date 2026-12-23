# BORJA — Devoluciones a la consulta forward-looking (23-12-2026): cruce y verificación

Consulta: `data/exports/consulta_auditores_forward_looking_alpha_2026-12-23.md` (rama `destete-v2-fase3`, d6fd82a).
Estado: **IA2 completa (§1-§4 de este doc). IA1 pendiente.** No se tocó ningún prompt. Se corrigió un dato (SHMD) y un bug de la nota puente↔memo (§2a).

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

## 5. IA1

(pendiente)
