# 102 — Devoluciones de la auditoría independiente del PM (IA1 + IA2, 30-12-2026): inventario y plan

Material auditado: el paquete del 28-12 (`data/exports/auditoria_PM_2026-12-28*.md`, remoto c8ffc7a). Las dos
devoluciones las trajo el operador el 30-12. Este doc lista **cada** sugerencia o corrección, si la verificamos contra
el repo y qué hacemos. Estados: **AHORA** (en curso), **HECHO** (commit), **ENERO** (con las corridas aisladas y el
diseño de escala), **NO** (con la razón).

Principios que filtran la lista: el PM decide nombres y tamaños; el determinismo trae datos y aplica el IPS. De
cada recomendación, lo mínimo que cambie decisiones o la medición. Reemplazar antes que sumar.

## Conclusión que comparten las dos

- Con estas mismas fichas, las dos dejarían 55-62% de caja (IA1 ~55%, IA2 61,6%). El problema de desplegar capital
  está aguas arriba (fichas y método) y en el mandato que reciben los modelos, no solo en el PM.
- Prefieren MKSI (4%) sobre ICHR. Mantienen CSU.TO, INTR, SMCI e IREN. Difieren en AG1.DE (IA1 la sostiene, IA2
  sale) y en los nombres a sumar (IA1: ON, VICR, TMDX; IA2: VLX.L, 0522.HK, CRDO, CRWV).
- La corrida del 29-12 compró VLX.L 2% (IA2 la tenía al 3%) y quiso ON 2% (IA1 la tenía al 2,5%). El gate bloqueó ON
  por la verificación ciega (ver E12).

## A. Ejecución y medición

| # | Origen | Qué | Verificado | Decisión |
|---|---|---|---|---|
| A1 | IA2 H1 | El paper llena con precios que no se podían operar: WATR.L el 28-12 al cierre del 24-12 (Londres cerrado), ITECH.ST el 25-12 (Estocolmo cerrado), venta de 0522.HK el domingo 27-12, DLO y VLX.L al cierre del mismo día con la decisión posterior al cierre. Comisión y slippage en 0. | Sí (`nx_fill`) | HECHO 88437a0: órdenes (nx_orden) llenadas a la apertura de la primera sesión local posterior, 10 bps EE.UU. / 25 bps resto; corre en cada corrida del PM y en el ciclo diario; la salida tier A también va por orden. |
| A2 | IA2 H1 | Reconstruir 23-29 con el mismo reloj para la cartera y las sombras; separar P&L de selección, demora y costos. | — | HECHO (medición, 30-12): ver "Resultados A2" abajo. |
| A3 | IA2 H2 | El ledger da por ejecutado lo autorizado antes de que el paper redondee (CSU.TO). | Sí | HECHO 42846cb (el gate redondea a acciones enteras). |
| A4 | IA2 H2 | Cupo semanal: una sesión sin fill real podría consumir cupo. | Sí (código) | HECHO en lo principal (42846cb: un aumento que redondea a 0 ya no se marca ejecutado). Con A1, el ciclo cuenta si mandó órdenes. |
| A5 | IA2 H2 | Rotación: el código mide min(Σ↑, Σ↓) por ciclo; el IPS dice "suma semanal". No acumula la semana. | Sí | HECHO 1e14f13: el gate suma la rotación ya autorizada en la semana ISO. |
| A6 | IA2 §2 | El input exacto de cada corrida del PM no se guarda: no se puede reproducir ni comparar. | Sí (F.1) | HECHO 1e14f13: data/corridas/{pm,auditor}/<fecha>/*.json.gz (mensaje completo, herramientas con respuesta, salida, costo). |
| A7 | IA1 F, IA2 §2 | Corridas aisladas, una mejora por vez (~US$12-18). | — | ENERO (presupuesto de diciembre casi agotado). Con A6 se puede hacer sobre inputs congelados. |
| A8 | IA1, IA2 | Medir comprados, esperados y rechazados a 3, 6 y 12 meses, y cada objeción del Auditor (aceptar vs mantener). | — | ENERO, sobre A1/A2. |

## B. Lo que ve el PM

| # | Origen | Qué | Verificado | Decisión |
|---|---|---|---|---|
| B1 | IA1 H1 | El ledger descartaba `que_lo_mataria`, `que_me_haria_vender` y `por_que_ese_tamano`. | Sí | HECHO 42846cb + a8fd23b (`por_que_ese_tamano` y `motivo_gate` en el ledger). |
| B2 | IA1 H2, IA2 H8 | La memoria corta en 12 nombres (`packet_pm.py:521`): el 28-12 el PM no vio las esperas de SAVE.PA y WATR.L. Falta la última cartera deseada. | Sí | HECHO a8fd23b: tenencias + no tenencias ≤21 días (máx 24) y sección "tu plan anterior" (deseada / autorizada / no pasó, con motivo). |
| B3 | IA2 H8 | Comparar la cartera con la mejor versión que invierte algo más y con la que arriesga algo menos. | — | HECHO b41397c (cierre del prompt del PM). |
| B4 | IA1 H9 | `validar_ips` debería devolver peso, retorno, bear y costo del bear por nombre, para comparar tamaños entre sí. | — | HECHO 6bbbfce: `por_nombre` y `resumen_por_nombre` en validar_ips. |
| B5 | IA1 H8, IA2 H8 | Riesgo por supuesto: "idiosincrático" se suma como si fallara en bloque (−5,6%); INTR y DLO no aparecen juntos por Brasil/FX; capex de IA y semis se solapan. | Sí | HECHO 6bbbfce: idiosincrático = peor caso individual; aviso de solapamiento de factores; factor `emergentes_latam` (INTR 1,0; DLO 0,5 vía override). |
| B6 | IA2 H13 | 034020.KS figura como "no comprable" por estar en zona SALIDA; la zona no es candado. | Sí | HECHO a8fd23b (la zona SALIDA va al radar, no a "no comprable"). |
| B7 | IA2 H13 | "Tus pedidos de deep" muestra DLO e INTR EN_REVISION cuando están VIGENTE (estado viejo). | Sí | HECHO a8fd23b ("ficha X (hoy)"). |
| B8 | IA2 H13 | Precios con cortes distintos en el mismo input (0522, EXE, OKLO); el precio del memo parece cotización actual. | Sí | HECHO 6bbbfce: si la ficha (último latido) y el mercado al corte difieren >1%, se muestran los dos. |
| B9 | IA2 H6 | "verif PASS · 0 números vs filing" transmite más confianza que su cobertura. | Sí | HECHO 9d31429: "admisión técnica PASS · cobertura numérica …". |
| B10 | IA2 H10 | La mesa ordena por una sola métrica. Falta el promedio de CAGR por escenario y cuánto del E[V] aporta el bull. | Sí (A600 ya las pide) | HECHO 6bbbfce: promedio de CAGR por escenario y parte del E[V] que aporta el bull. |
| B11 | IA1 H8, IA2 H12 | Noticias: titulares de otras empresas (Micron en HBM, una aerolínea en S), duplicados, subas de precio como noticia; una de esas puso USAR EN_REVISION. | Sí | HECHO 3a5b942: emisor en el titular (ticker corto solo con forma de ticker), dedupe, sin titulares de solo precio. |
| B12 | IA1 H8, IA2 H13 | Input en capas con índice para 300-500 fichas. | — | ENERO (diseño de escala pendiente; medir con A6/A7). |
| B13 | IA2 H13 | El prompt dice que el gatillo está "abajo del precio" (no siempre: DLO) y prohíbe llamar caro a algo con retorno positivo. | Sí | HECHO b41397c. |
| B14 | IA2 H13 / E8 | La clase funciona como tope verbal además del cap del IPS. | Sí | HECHO b41397c. |
| B15 | IA2 H11 | Falsadores: reutilizar el anterior por ID y reescribir solo lo que cambia; separar fecha económica, gracia y primera publicación; resultado no publicado = pendiente. CAJA y EXE vencidos sin resolver. | Sí | HECHO: EXE 917b851d resuelto disparado y CAJA 809cc847 no_disparado (backup del ledger bak_20261230_resolucion); pendientes = 0. |

## C. Auditor

| # | Origen | Qué | Verificado | Decisión |
|---|---|---|---|---|
| C1 | IA1 H7, IA2 H4/H9 | No recibe la línea ⚖ (instrumentos ya incluidos, ajustes del balance) ni `que_lo_mataria`: trató el autorizado de SMCI como emisión. | Sí (`auditor.py`) | HECHO a8fd23b (que_lo_mataria + líneas ⚖ al Auditor). |
| C2 | IA2 H9 | Sugiere tamaños (F90-92) aunque su prompt lo prohíbe; el PM puede anclarse. | Sí | HECHO b41397c. |
| C3 | IA2 H9 | Si el PM no opera, solo una objeción ALTA le vuelve; si opera, alcanza con MEDIA. | Sí (código) | HECHO a8fd23b (media+ vuelve al PM también si no opera). |
| C4 | IA1 H3, IA2 H9 | Pedir espera sin los dos números; comparar el costo de esperar contra el riesgo de toda la posición en vez del incremento (CSU, F97). | Sí | HECHO b41397c. |
| C5 | IA1 H7 | Si la búsqueda web falla, que lo diga y no complete con objeciones de coherencia. | Sí (25-12) | HECHO b41397c. |
| C6 | IA2 H9 | La verificación ciega no corre sobre un nombre que aparece recién en la re-decisión; `validar_ips` corre sin ella (el 29-12 el PM escribió "validadas sin recortes" y ON quedó bloqueada). El ledger no registra la causa. | Sí | HECHO a8fd23b (ciega para nombres nuevos de la re-decisión; validar_ips la ve antes de decidir). |
| C7 | IA2 H9 | Los 5 ausentes excluyen tenencias que se venden. | Sí | NO por ahora: el Auditor ya ve la cartera completa y las ventas; bajo impacto. |
| C8 | IA2 H9 | Dos convenciones para la réplica (marca vs severidad). | Sí | HECHO b41397c. |
| C9 | IA1 H7, IA2 §2 | Pruebas adversas (omitir el mejor nombre; crítica falsa vs verdadera). | — | ENERO (A7). |

## D. Mandato y decisión del PM

| # | Origen | Qué | Verificado | Decisión |
|---|---|---|---|---|
| D1 | IA1 H4, IA2 H3 | El prompt dice que la temática "no es ventaja ni desventaja" en tres lugares (PM, Analista turno 1 y 2; desde 47e21c2, 14-12), y no menciona power-law. El brief sí. | Sí | HECHO b41397c: mandato power-law en PM, Analista (método y extracción); borrador propio, triangulable. |
| D2 | IA1 H3 | "Espero el dato" frena cualquier compra: un dato con fecha no alcanza si el precio puede moverse parecido para los dos lados. | Sí (C, F, 29-12) | HECHO b41397c. |
| D3 | IA1 H4 | Decir qué posición puede multiplicar por 5 o más, o que ninguna vale su precio. | — | HECHO b41397c. |

## E. Analista y fichas (aguas arriba)

| # | Origen | Qué | Verificado | Decisión |
|---|---|---|---|---|
| E1 | IA1 H5, IA2 H10 | La cola: el prompt manda que el bull "promedie" los buenos resultados; desaparece el ganador extremo. IA2 muestra que se puede explicitar un 10× sin crear valor esperado. | Sí | HECHO b41397c: campo `desenlace_excepcional` (no suma al E[V]). |
| E2 | IA2 H5 | Financiación mezclada (IREN, CRWV): caja de hoy con crédito condicionado y capital por levantar. | Sí | HECHO b41397c (prompt: cinco fuentes separadas). |
| E3 | IA2 H4 | Instrumentos contados dos veces (RKLB) y denominadores distintos (SMCI). | Sí | HECHO la parte del Analista (b41397c). El aviso automático NO: el barrido (43 fichas con instrumentos ≥1%) no encontró otro caso y el único match (CRWV warrants US$95 = 50M, igual que la colocación) es un instrumento distinto → sería ruido. |
| E4 | IA2 H7 | Dos instrucciones del bear empujan en sentidos opuestos (A598-599 y A625-631). | Sí | HECHO b41397c. |
| E5 | IA2 H12 | El historial de quienes asignan el capital queda en la prosa y no llega al PM. | Sí | HECHO b41397c: campo `historial_capital` (lee 8-K 5.02). |
| E6 | IA2 H6 | La contradicción de AG1.DE no se ve en la primera pantalla. | Sí | HECHO d2f86a3 (el rótulo dice qué claim no coincide y qué dice). |
| E7 | IA1 H6, IA2 H7 | ICHR y MKSI: dossiers de formato viejo (~21 KB vs mediana 55 KB), sin catalizadores; EBITDA normalizado de ICHR por encima del récord; ATM; convertible de MKSI a corto plazo. | Sí | ENCOLADO 30-12 (P1 OPERADOR, goteo agendado goteo_cola_2026-12-30T1704Z). |
| E8 | IA2 H12 | SYM: el deep no leyó el 8-K del cambio de CTO. | Sí | HECHO (nota de datos: 8-K del CTO del 3-12 y cambio de auditor del 22-12, sin desacuerdos). |
| E9 | IA2 H5 | IREN (GPU 2.0 vence 31-12; fuentes mezcladas) y CRWV (62,6M acciones sin explicar; US$27.900M sin cubrir). | Parcial | CRWV: HECHO (nota, cifras sin verificar). IREN: queda para el 10-Q de febrero. |
| E10 | IA2 H4 | SMCI: 62,6M vs 73,8M de convertibles; 661,47M acciones (proxy) vs 659,2M. | — | REVISADO: los 73,8M eran la suma bruta de mi alerta del 28-12 (antes del capped call); la ficha (62,6M) está bien. 661,47M vs 659,2M = 0,3%, inmaterial. Ver F. |
| E11 | IA2 H4 | RKLB cuenta dos veces la preferida Serie A (+41M). | Sí | HECHO: override acciones 681.935.489 (−5,1% → −3,7%, sigue RECORTE). Barrido: sin otro caso. |
| E12 | 29-12 + IA2 H13 | ON: deuda pro forma de Synaptics (US$10.205M vs US$4.505M del 10-Q) → la ciega dio FAIL; EV/EBITDA 13,8× mal calculado (16,7×). | Sí | HECHO a8fd23b: la ciega deshace los ajustes del Analista (deuda 4.463M = 10-Q). |
| E13 | IA2 H11 | SAVE.PA: el ROC se compara con el resultado operativo IFRS. | — | HECHO (nota: ROC H1 €88,1M vs IFRS €74,8M, verificado). |
| E14 | IA1 H10 | AG1.DE: el ABS se renovó en febrero la vez pasada; enero sin anuncio no es falla. | — | HECHO (nota, sin verificar: el PDF anual está cifrado). |
| E15 | IA2 H6 | DLO: caja neta 437 vs 386,9 propia menos préstamo. | — | HECHO (nota: caja corporativa US$536,9M y facility ~US$150M, 10-Q nota 15). |
| E16 | IA1 A | DLO GP/TPV plano secuencial (0,72%); INTR mora temprana 4,5%→4,2%. | — | HECHO (notas, sin verificar). |
| E17 | IA2 H13 | "545 = 30% más que el récord" vs 274 TTM (B2527/2538). | — | HECHO (nota en POWL: US$545M son +99% sobre el TTM de US$274M, no +30%). |
| E18 | IA2 H6 | ITECH.ST: la restricción UE rige desde el 8-jun-2027 y no se extiende sola a Asia; la compra de ECONEA puede cumplir el falsador de penetración sin penetración orgánica. | — | HECHO (nota, sin verificar). |
| E19 | IA2 H10 | 20/50/30 en 32 fichas, 14 sin las anclas citadas. | Sí | NO como regla: el prompt ya exige tasa base o juicio declarado; se mide en el próximo lote de deeps. |

## F. Correcciones a nuestra auditoría interna (anexos E y F)

- **E.9.1** decía "3 de las 5 operaciones": el cupo cuenta sesiones; el 28-12 consumió **una**.
- **F.1** decía que el PM vio las esperas de SAVE.PA y WATR.L: **no las vio** (memoria cortada en 12).
- **E.9.3** (falsadores degradados el 28-12): **no probado**; el umbral podía estar en `que_lo_mataria`, que se
  descartaba. El 29-12, con el campo guardado, 16/16 traen umbral.
- **E.7.1** ("los datos no son el problema"): falso para ICHR, MKSI y la estructura de capital (RKLB, SMCI, ON, IREN).
- **E.4.3** (objeciones repartidas): valía hasta el 24-12; después casi todas van contra comprar o mantener.
- **E.7.2 / E.7.5**: la deriva tiene una causa más directa (B1, B2) que el largo del input; una cola mayor suma IA
  y semis, no nuclear ni espacio.

- **E.10 / alerta del 28-12**: los 73,8M de convertibles de SMCI eran mi suma bruta (sin el capped call); la ficha
  (62,6M) estaba bien.

## Resultados A2 (30-12): el paper del 23 al 29-12 con el reloj de A1

Las 18 operaciones (≈ US$29K, 29% del NAV) llenadas a la apertura de la próxima sesión de su plaza, con costo:

| Efecto | US$ | % NAV |
|---|---:|---:|
| Demora (precio de la decisión vs apertura siguiente; el paper real pagó de más) | −35 | −0,03% |
| Costo no cobrado (10/25 bps) | −62 | −0,06% |
| Selección, apertura → cierre del 29-12 | −97 | −0,10% |
| SPY con el mismo reloj y los mismos montos | −19 | −0,02% |

- Los precios imposibles (WATR.L, ITECH.ST, 0522.HK) no distorsionaron el P&L de forma material; el problema era de
  método, no de magnitud.
- Con A1, 0522.HK no se habría operado: la venta del 27-12 reemplaza la compra del 24-12, que no se había llenado
  (Hong Kong cerró del 25 al 27-12). Lo mismo GNRC, que se compró y vendió en la misma corrida.
- VLX.L (29-12) se habría llenado el 30-12.
- 1-4 ruedas no alcanzan para juzgar la selección. Script: medición aparte, no se guardó en el repo.

## G. Lo que no hacemos (las dos coinciden)

- Presupuesto fijo de pérdida en el bear: sirve como dato (B4, B5), no como tope.
- Cuota temática o prima automática por tema.
- Contar más escenarios de 10× (IA2: se crea un 10× sin un centavo de valor esperado).
- Escalar a 500 fichas antes de A1, A6 y B12.
