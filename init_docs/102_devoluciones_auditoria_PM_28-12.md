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
| A1 | IA2 H1 | El paper llena con precios que no se podían operar: WATR.L el 28-12 al cierre del 24-12 (Londres cerrado), ITECH.ST el 25-12 (Estocolmo cerrado), venta de 0522.HK el domingo 27-12, DLO y VLX.L al cierre del mismo día con la decisión posterior al cierre. Comisión y slippage en 0. | Sí (`nx_fill`) | AHORA: orden pendiente al decidir; fill a la apertura de la siguiente sesión de su plaza, con costo. El ledger guarda intención y fill. |
| A2 | IA2 H1 | Reconstruir 23-29 con el mismo reloj para la cartera y las sombras; separar P&L de selección, demora y costos. | — | AHORA, después de A1, como medición aparte (no se reescribe el ledger). |
| A3 | IA2 H2 | El ledger da por ejecutado lo autorizado antes de que el paper redondee (CSU.TO). | Sí | HECHO 42846cb (el gate redondea a acciones enteras). |
| A4 | IA2 H2 | Cupo semanal: una sesión sin fill real podría consumir cupo. | Sí (código) | HECHO en lo principal (42846cb: un aumento que redondea a 0 ya no se marca ejecutado). Con A1, el ciclo cuenta si mandó órdenes. |
| A5 | IA2 H2 | Rotación: el código mide min(Σ↑, Σ↓) por ciclo; el IPS dice "suma semanal". No acumula la semana. | Sí | AHORA: acumular la rotación de la semana, como dice el IPS. |
| A6 | IA2 §2 | El input exacto de cada corrida del PM no se guarda: no se puede reproducir ni comparar. | Sí (F.1) | AHORA: guardar por corrida el input, las respuestas de las tools y la salida (comprimido). Habilita los replays de enero. |
| A7 | IA1 F, IA2 §2 | Corridas aisladas, una mejora por vez (~US$12-18). | — | ENERO (presupuesto de diciembre casi agotado). Con A6 se puede hacer sobre inputs congelados. |
| A8 | IA1, IA2 | Medir comprados, esperados y rechazados a 3, 6 y 12 meses, y cada objeción del Auditor (aceptar vs mantener). | — | ENERO, sobre A1/A2. |

## B. Lo que ve el PM

| # | Origen | Qué | Verificado | Decisión |
|---|---|---|---|---|
| B1 | IA1 H1 | El ledger descartaba `que_lo_mataria`, `que_me_haria_vender` y `por_que_ese_tamano`. | Sí | HECHO 42846cb los dos primeros (16/16 con umbral el 29-12). AHORA `por_que_ese_tamano`. |
| B2 | IA1 H2, IA2 H8 | La memoria corta en 12 nombres (`packet_pm.py:521`): el 28-12 el PM no vio las esperas de SAVE.PA y WATR.L. Falta la última cartera deseada. | Sí | AHORA: sin tope para tenencias y esperas vigentes; línea con la cartera deseada anterior y qué la frenó. |
| B3 | IA2 H8 | Comparar la cartera con la mejor versión que invierte algo más y con la que arriesga algo menos. | — | AHORA (prompt, cierre). |
| B4 | IA1 H9 | `validar_ips` debería devolver peso, retorno, bear y costo del bear por nombre, para comparar tamaños entre sí. | — | AHORA (información, no tope). |
| B5 | IA1 H8, IA2 H8 | Riesgo por supuesto: "idiosincrático" se suma como si fallara en bloque (−5,6%); INTR y DLO no aparecen juntos por Brasil/FX; capex de IA y semis se solapan. | Sí | AHORA: lo idiosincrático por nombre, sin suma; factor LatAm/BRL para INTR y DLO; aviso de solapamiento. |
| B6 | IA2 H13 | 034020.KS figura como "no comprable" por estar en zona SALIDA; la zona no es candado. | Sí | AHORA. |
| B7 | IA2 H13 | "Tus pedidos de deep" muestra DLO e INTR EN_REVISION cuando están VIGENTE (estado viejo). | Sí | AHORA. |
| B8 | IA2 H13 | Precios con cortes distintos en el mismo input (0522, EXE, OKLO); el precio del memo parece cotización actual. | Sí | AHORA: rotular la fecha del precio del memo. |
| B9 | IA2 H6 | "verif PASS · 0 números vs filing" transmite más confianza que su cobertura. | Sí | AHORA: separar admisión técnica de cobertura numérica en el rótulo. |
| B10 | IA2 H10 | La mesa ordena por una sola métrica. Falta el promedio de CAGR por escenario y cuánto del E[V] aporta el bull. | Sí (A600 ya las pide) | AHORA: dos columnas más (información; no reemplaza la actual). |
| B11 | IA1 H8, IA2 H12 | Noticias: titulares de otras empresas (Micron en HBM, una aerolínea en S), duplicados, subas de precio como noticia; una de esas puso USAR EN_REVISION. | Sí | AHORA: exigir el emisor en el titular, deduplicar, y un titular de solo precio no reabre una ficha. |
| B12 | IA1 H8, IA2 H13 | Input en capas con índice para 300-500 fichas. | — | ENERO (diseño de escala pendiente; medir con A6/A7). |
| B13 | IA2 H13 | El prompt dice que el gatillo está "abajo del precio" (no siempre: DLO) y prohíbe llamar caro a algo con retorno positivo. | Sí | AHORA (prompt). |
| B14 | IA2 H13 / E8 | La clase funciona como tope verbal además del cap del IPS. | Sí | AHORA (prompt): la clase informa; el tope es el del IPS. |
| B15 | IA2 H11 | Falsadores: reutilizar el anterior por ID y reescribir solo lo que cambia; separar fecha económica, gracia y primera publicación; resultado no publicado = pendiente. CAJA y EXE vencidos sin resolver. | Sí | HECHO en parte (42846cb: la memoria muestra el último con umbral). AHORA resolver CAJA y EXE. El resto, ENERO. |

## C. Auditor

| # | Origen | Qué | Verificado | Decisión |
|---|---|---|---|---|
| C1 | IA1 H7, IA2 H4/H9 | No recibe la línea ⚖ (instrumentos ya incluidos, ajustes del balance) ni `que_lo_mataria`: trató el autorizado de SMCI como emisión. | Sí (`auditor.py`) | AHORA. |
| C2 | IA2 H9 | Sugiere tamaños (F90-92) aunque su prompt lo prohíbe; el PM puede anclarse. | Sí | AHORA (prompt). |
| C3 | IA2 H9 | Si el PM no opera, solo una objeción ALTA le vuelve; si opera, alcanza con MEDIA. | Sí (código) | AHORA: el mismo umbral en los dos caminos. |
| C4 | IA1 H3, IA2 H9 | Pedir espera sin los dos números; comparar el costo de esperar contra el riesgo de toda la posición en vez del incremento (CSU, F97). | Sí | AHORA (prompt). |
| C5 | IA1 H7 | Si la búsqueda web falla, que lo diga y no complete con objeciones de coherencia. | Sí (25-12) | AHORA (prompt). |
| C6 | IA2 H9 | La verificación ciega no corre sobre un nombre que aparece recién en la re-decisión; `validar_ips` corre sin ella (el 29-12 el PM escribió "validadas sin recortes" y ON quedó bloqueada). El ledger no registra la causa. | Sí | AHORA: ciega sobre nombres nuevos de la re-decisión; el resultado de la ciega se le devuelve al PM; el ledger guarda el motivo por nombre. |
| C7 | IA2 H9 | Los 5 ausentes excluyen tenencias que se venden. | Sí | NO por ahora: el Auditor ya ve la cartera completa y las ventas; bajo impacto. |
| C8 | IA2 H9 | Dos convenciones para la réplica (marca vs severidad). | Sí | AHORA (prompt): una sola, la severidad. |
| C9 | IA1 H7, IA2 §2 | Pruebas adversas (omitir el mejor nombre; crítica falsa vs verdadera). | — | ENERO (A7). |

## D. Mandato y decisión del PM

| # | Origen | Qué | Verificado | Decisión |
|---|---|---|---|---|
| D1 | IA1 H4, IA2 H3 | El prompt dice que la temática "no es ventaja ni desventaja" en tres lugares (PM, Analista turno 1 y 2; desde 47e21c2, 14-12), y no menciona power-law. El brief sí. | Sí | AHORA: texto único en los tres lugares (borrador propio con lo de IA1 e IA2; triangular si el operador quiere). Sin cuota ni prima automática. |
| D2 | IA1 H3 | "Espero el dato" frena cualquier compra: un dato con fecha no alcanza si el precio puede moverse parecido para los dos lados. | Sí (C, F, 29-12) | AHORA (prompt del PM y del Auditor): esperar pide los dos números. |
| D3 | IA1 H4 | Decir qué posición puede multiplicar por 5 o más, o que ninguna vale su precio. | — | AHORA, dentro de D1. |

## E. Analista y fichas (aguas arriba)

| # | Origen | Qué | Verificado | Decisión |
|---|---|---|---|---|
| E1 | IA1 H5, IA2 H10 | La cola: el prompt manda que el bull "promedie" los buenos resultados; desaparece el ganador extremo. IA2 muestra que se puede explicitar un 10× sin crear valor esperado. | Sí | AHORA: el Analista responde si hay un desenlace excepcional distinto (valor, financiación, acciones finales, primer hecho, cuánto ya está en el bull), y el PM lo ve junto al puente. Sin premiar más escenarios. |
| E2 | IA2 H5 | Financiación mezclada (IREN, CRWV): caja de hoy con crédito condicionado y capital por levantar. | Sí | AHORA (prompt): separar disponible, restringida, crédito condicionado, flujo futuro y capital por levantar; cada brecha con una sola fuente. |
| E3 | IA2 H4 | Instrumentos contados dos veces (RKLB) y denominadores distintos (SMCI). | Sí | AHORA: el Analista dice si cada instrumento ya está en el conteo; la ficha avisa si un instrumento obligatorio parece estar en el conteo base. |
| E4 | IA2 H7 | Dos instrucciones del bear empujan en sentidos opuestos (A598-599 y A625-631). | Sí | AHORA: una sola instrucción (régimen económico y perímetro comparable). |
| E5 | IA2 H12 | El historial de quienes asignan el capital queda en la prosa y no llega al PM. | Sí | AHORA: una línea en la ficha (decisión comparable y resultado por acción, o "sin verificar"). |
| E6 | IA2 H6 | La contradicción de AG1.DE no se ve en la primera pantalla. | Sí | AHORA (dato). |
| E7 | IA1 H6, IA2 H7 | ICHR y MKSI: dossiers de formato viejo (~21 KB vs mediana 55 KB), sin catalizadores; EBITDA normalizado de ICHR por encima del récord; ATM; convertible de MKSI a corto plazo. | Sí | AHORA: re-deep por goteo, después de E1-E5. |
| E8 | IA2 H12 | SYM: el deep no leyó el 8-K del cambio de CTO. | Sí | AHORA (nota en la ficha). |
| E9 | IA2 H5 | IREN (GPU 2.0 vence 31-12; fuentes mezcladas) y CRWV (62,6M acciones sin explicar; US$27.900M sin cubrir). | Parcial | IREN: el PM ya tiene la regla de salida; re-deep con el 10-Q de febrero. CRWV: nota en la ficha. |
| E10 | IA2 H4 | SMCI: 62,6M vs 73,8M de convertibles; 661,47M acciones (proxy) vs 659,2M. | — | AHORA (revisar y corregir). |
| E11 | IA2 H4 | RKLB cuenta dos veces la preferida Serie A (+41M). | Sí | AHORA + barrido de otras fichas. |
| E12 | 29-12 + IA2 H13 | ON: deuda pro forma de Synaptics (US$10.205M vs US$4.505M del 10-Q) → la ciega dio FAIL; EV/EBITDA 13,8× mal calculado (16,7×). | Sí | AHORA: deuda reportada en la foto y Synaptics como ajuste del balance. |
| E13 | IA2 H11 | SAVE.PA: el ROC se compara con el resultado operativo IFRS. | — | AHORA (revisar). |
| E14 | IA1 H10 | AG1.DE: el ABS se renovó en febrero la vez pasada; enero sin anuncio no es falla. | — | AHORA (nota). |
| E15 | IA2 H6 | DLO: caja neta 437 vs 386,9 propia menos préstamo. | — | AHORA (revisar). |
| E16 | IA1 A | DLO GP/TPV plano secuencial (0,72%); INTR mora temprana 4,5%→4,2%. | — | AHORA (nota de datos). |
| E17 | IA2 H13 | "545 = 30% más que el récord" vs 274 TTM (B2527/2538). | — | AHORA (revisar). |
| E18 | IA2 H6 | ITECH.ST: la restricción UE rige desde el 8-jun-2027 y no se extiende sola a Asia; la compra de ECONEA puede cumplir el falsador de penetración sin penetración orgánica. | — | AHORA (nota en el falsador). |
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

## G. Lo que no hacemos (las dos coinciden)

- Presupuesto fijo de pérdida en el bear: sirve como dato (B4, B5), no como tope.
- Cuota temática o prima automática por tema.
- Contar más escenarios de 10× (IA2: se crea un 10× sin un centavo de valor esperado).
- Escalar a 500 fichas antes de A1, A6 y B12.
