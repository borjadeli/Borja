# Devoluciones de la tanda 4 (IA1 + IA2) y cruce verificado — 23-12-2026

Pegadas por el operador el 23-12. Primera tanda (tarde): **IA2** completa y, de **IA1**, solo la pregunta 0. El
"análisis" de esa vez era la devolución de IA2 de la tanda 3 (ya estaba en `devolucion_tanda3_ia2_2026-12-22.md`).
Segunda tanda (noche): **IA1 completa**, en dos partes: un resumen (§0–§9) y el informe largo ("BORJA · Auditoría
independiente de la tanda 4"). Las dos partes son de IA1: coinciden los números de ICHR e INTR. Se cruza en el **§6**.

## 1. Las reglas del §0 — dónde convergen

| Regla | IA1 | IA2 | Convergencia |
|---|---|---|---|
| R1 · hurdle por clase como regla de entrada | Referencia | Información | **Pasar a información** |
| R2 · bull ≥ 5× en especulativas | Sacar | Sale | **Sacar** (no cambia nada hoy) |
| R3 · gatillo obligatorio ("no inventes un número") | Referencia (libertad para discrepar hacia arriba) | Información | **Pasar a información** |
| R4 · mínimo por escenario entre memo y puente | Sacar como valuación central | Sale el "menor de los dos" | **Sacar**. El puente conciliado es el valor y el memo es el control. Antes hay que arreglar los campos que el puente no tiene (APLD: el 15% del común de TopCo 2 que es de MAM; SHMD: deuda vieja) |
| R5 · piso de riesgo | Sacar | Sale | **Sacar** (matemáticamente inactivo) |
| R6 · asimetría del Verificador | Sacar la asimetría | Sale | **Sacar** (CSU.TO 15,4% → ~15,6%) |
| R7 · fail-closed sin factores | Conservar para el IPS | Información | Conservar el control del límite por factor (30%) |
| R8 · tope de supervivencia 4% | Conservar mientras sea mandato | Información | Es mandato del operador: **decide el operador** |
| R9 · demora por objeción ALTA | Sacar el veto por discrepancia de inversión; conservar ante auditoría incompleta | Se parte igual | **Partir**: la ALTA por inversión ya no demora; la auditoría sin web o incompleta sigue demorando |
| R10 · deuda rancia | Sacar | Arreglar el dato | **Arreglar el dato** (EXE hecho, ver §3) + un tipo de ajuste "deuda del pack ya pagada" |
| R11 · datos en conflicto → no comprable | Conservar para hechos | Queda | **Queda**; arreglar los extractores |

**Reglas que no estaban en el inventario:**
- **IA2 · P(bull) ≤ 2× la tasa base** (`prompts/analista_v1.md` l.290, verificado). Contradice el §0: es determinismo
  sobre las probabilidades. En OKLO, LEU, WULF, ASPI, TE, WOLF y MP el tope queda debajo de la P(bull) que implica el
  precio. → **Sacar** la frase (es un cambio del prompt del Analista).
- **IA2 · TTL de 30 días para las extranjeras** (`ficha._tope_duro`, verificado: CSU.TO vence el 21-01-2027). El
  segundo tramo de CSU.TO quedaría bloqueado antes del 4T (≈10-mar). Además, una tenencia VENCIDA no entra en
  `revalidaciones_por_tiempo`, que excluye las tenencias. → atar el vencimiento a la publicación de resultados.
- **IA2 · etiqueta RECORTE debajo de 8%**: 16 nombres que rinden 4% o más figuran como RECORTE, por encima de la caja
  (4,33%). → renombrar la zona o bajarla a "debajo del hurdle mínimo".
- **IA2 · clase del Analista como tope duro**: watchlist = 0% y especulativa = 10% (`config/ips.yaml` l.109-110,
  verificado), sobre una etiqueta que es juicio.
- **IA1 · el packet ordena el radar por cercanía al gatillo** (`packet_pm.py`, verificado). Condiciona qué ideas
  reciben atención antes de que el PM las juzgue.
- **IA2 · frase del PM** "el futuro solo cuenta si tiene fecha, financiación y evidencia" (`prompts/pm_v1.md` l.55,
  verificado) y la guía "el bear de un nombre no cueste más de ~2% del NAV" (l.110). Según IA2, la guía no fue la que
  frenó a CSU.TO: permitía 20% y el peso real es 8%.

## 2. Lo demás de IA2, verificado

| Afirmación | Verificación | Estado |
|---|---|---|
| La re-decisión tras el Auditor decía "EL GATE DEL IPS RECHAZÓ TU PROPUESTA ANTERIOR" y arrancaba sin la propuesta previa | **Cierto** (`pm.py` l.240; `_fmt_objeciones` solo pasaba las objeciones) | **ARREGLADO** (241a3b5) |
| H8: la memoria pierde los rechazos | Cierto | **ARREGLADO** (e17c64f) |
| ICHR también debía aparecer en "VENDIDAS — ¿REABRIR?" | **Cierto**: con el ledger hasta el 23-12 a las 14:00Z, `vendidas()` la incluye con su condición del 17-12. El PM tenía esa información y compró igual | No es bug: H8 no lo explica todo |
| Caja falsa en la ficha (AAOI $8M, TMDX $204M, IESC $0) | **Cierto en el campo `caja`**, pero no toca la valuación: la deuda neta sí incluye la corrección. La causa es que el pack usa tags de caja viejos (2015/2022/2023). Contar toda `caja_adicional` como caja sería un error: CENX y WULF tienen caja restringida, MOD ya la usó para pagar deuda y UEC tiene inversiones | Nota falsa de IESC **ARREGLADA** (código + ficha). El tag viejo va al guard general del pack |
| EXE arrastra $875M de deuda ya pagada; 7,1% → 8,3% | **Cierto** (citas literales del 10-Q 3T26: "redeemed the $847 million… for approximately $875 million"; "Total long-term debt, net $4,632") | **ARREGLADO** en la ficha: deuda neta $5.475M → $4.600M, **RECORTE 7,1% → MANTENER 8,3%** |
| SHMD: deuda neta vieja de $89M (memo ~$40M; la obligación con XJ se pagó en acciones); E[V] +4,8% en vez de −9,5% | Ficha: deuda neta $89,2M, −9,5% (coincide). No hay carpeta de goteo de SHMD para ver las citas | **A verificar en la fuente** (protocolo); la zona sigue RECORTE |
| INTR: Inter Seguros se resta dos veces (16,7% → 17,6%) | Plausible: el memo baja el patrimonio inicial, resta $72,5M en el terminal **y** no suma las ganancias de la participación comprada | Sin cambio de zona (COMPRA); a corregir en el ajuste |
| APLD: el puente no tiene el 15% del común de TopCo 2 que es de MAM (su 19% está mal; hoy R4 elige el 15,4% del memo) | Cierto: no existe ese tipo de ajuste | Condición previa para sacar R4 |
| CSU.TO: el memo dice que Leonard "sigue como director"; dejó el directorio (aviso 27-03, asamblea 15-05) | Sin verificar (externo) | A verificar: es un riesgo central de la mayor posición |
| Runway falso en OKLO y USAR (P2'), H10, H11, Auditor sin memo | Ya estaban en el paquete | Pendientes |

## 3. Hecho hoy (sin preguntar, por protocolo: bugs y datos)
- **e17c64f**: política de re-deeps, mantenimiento de fichas sin deep y H8 (anexo 10).
- **241a3b5**: la re-decisión del PM con el título correcto y su propuesta previa; la nota de caja de IESC.
- **Fichas** (backup `fichas_v2.json.bak_20261223_exe_deuda_iesc_nota`): EXE deuda neta corregida (→ MANTENER 8,3%) y
  la nota falsa de IESC quitada.

## 4. Riesgo detectado al hacer esto
`ops.rehacer_fichas` reconstruye las fichas desde el dossier y el pack, así que **pisaría los arreglos manuales de
datos** (INTR clases, TE acciones, ZETA, EXE deuda). Hasta que esos arreglos vivan en una capa de "overrides" que el
backfill respete, o en el extractor, **no correr `rehacer_fichas` sin re-aplicarlos**. IA2 lo plantea así: "conviene
resolverlo en el extractor, no a mano".

## 5. Pendiente de decisión del operador
El paquete de reglas del §1 (sacar R2/R4/R5/R6/la frase del 2×; R1/R3 a información; partir R9; TTL de extranjeras;
etiqueta RECORTE; orden del radar; frase del PM) y R8 (mandato).

## 6. IA1 completa (23-12 noche) — verificación y lo hecho

**Veredicto de IA1:** "Seguiría con el proyecto. Todavía no escalaría la confianza en las decisiones de cartera." Su
preocupación principal es la **pérdida de información entre Analista → ficha → PM → Auditor**:
- ICHR pierde su decisión anterior;
- INTR pierde el supuesto cambiario que el memo ya tenía;
- KLIC pierde dividendos;
- EXE conserva deuda que ya pagó;
- APLD pierde los derechos económicos del socio.

Su consigna: arreglar eso, devolverle el juicio al PM y no agregar más reglas de inversión. **Reglas:** coincide con
IA2 en todo (R9: "limitar a fallas técnicas y factuales").

**Una corrección a nuestro propio diagnóstico (§5.1 del principal).** La "P(bull) necesaria" que calculamos, con el
base fijo, es **inviable en 9 de los 10** nombres de futuro con retorno negativo: exige un bear negativo (en SHMD,
66,4% de bull con 45% de base da −11,4% de bear). En OKLO, WOLF, LEU, MP y LYC.AX **ni con 100% de bull** se llega al
hurdle (OKLO 2,43× contra 2,49× necesario). → El debate no está en las probabilidades sino en la **magnitud económica de
los escenarios** (qué mecanismo cambia el beneficio por acción y cuándo). Las cifras del 47%–98% de IA2 tienen el mismo
defecto.

| Hallazgo de IA1 | Verificación de la consola | Estado |
|---|---|---|
| Una ficha con **solo el base** (p=1) queda en COMPRA | Cierto: `validar_escenarios` no controlaba qué escenarios había | **ARREGLADO** (d34ebec). Exige bull/base/bear; las 59 fichas ya los tienen |
| `recalcular` con precio y acciones en 0 deja la ficha VIGENTE con el precio viejo | Cierto, y además **guardaba acciones=0**: ningún recálculo posterior volvía a dar número | **ARREGLADO** (d34ebec) |
| ZETA: el parser suma A + B + el miembro combinado A+B (510,9M) | Cierto (`edgar.py`: solo descartaba el total sin dimensión) | **ARREGLADO** (d34ebec), con un control de VICR |
| Convertible cash-settled fuera de la deuda: 19,09 vs 18,18 | Cierto. Ninguna ficha actual tiene esa combinación | **ARREGLADO** (commit siguiente) |
| La nota "el excedente se financió con deuda" (VST) afirma algo no documentado | Cierto | **ARREGLADO**: texto neutral en código y en la ficha VST |
| **EXE** acredita el dividendo del 4T ($0,575, pagado el 3-dic) a un comprador de hoy | Cierto: memo "4T26 $133M" dentro de los $1.726M | **ARREGLADO** en la ficha: dividendos $1.593M (bear $1.061M) → **8,1%, sigue MANTENER** (IA1: 8,06%) |
| **BWXT** acredita el dividendo pagado el 10-dic ($24,7M) | Cierto | **ARREGLADO**: 4,54% → 4,48% (= IA1) |
| **KLIC** pierde $130M de dividendos (~$2,4/acción) | Cierto: falta el campo `dividends` y, como hay recompras, la regla conservadora lo deja en 0 | **ARREGLADO**: 0,6% → 2,0% (= IA1), sigue RECORTE |
| **CIEN**: las "distribuciones" son retenciones de impuestos sobre compensación en acciones, y la regla legacy las cuenta como cobro | Cierto (memo: "retenciones (distribuciones) $1.200M") | **ARREGLADO**: 2,4% → 1,7%, sigue RECORTE |
| **El 10% del ADV no se aplica** (`pct_adv_max` del IPS) | **Cierto y grave**: `pct_adv_max: 0.10` no aparece en ningún archivo `.py`. El piso de market cap se bajó a $50M el 23-12 suponiendo que la liquidez la cubría ese límite | **Decisión del operador** (toca el gate) |
| El ledger marca `ejecutada` por cambio de peso, no por fill (el paper puede redondear a 0) | Cierto (`orquestador_decision._registrar`). Sin daño observado: los 4 fills se informaron | Propuesta: que salga del fill (toca la operación autónoma) |
| R4 "nunca más optimista que el memo" es falso (ASPI: diferencia de bull 3,93% < 5% → queda el puente) | Cierto en el código (`valor_memo` solo se fija con una diferencia >5%) | Se resuelve con la decisión sobre R4 |
| TE: 413.388.132 es un conteo **pro forma** del 424B5 | Cierto. No hay doble conteo: reemplaza el total; la caja entra una sola vez | Nota agregada en la ficha |
| CSU.TO: Leonard no "sigue como director" | **Verificado**: anunció su salida el 27-mar-2026 y salió en la asamblea del 15-may-2026; queda como asesor | Nota agregada en la ficha (la valuación no cambia) |
| INTR: Inter Seguros restada dos veces (≈17,65%) | Coincide con IA2; misma zona | Pendiente: conciliar con los importes sin redondear |
| NRG: venta a LS Power por $4.000M, cierre en el 2T27; los $3.800M netos no están explicados; posible doble conteo si sigue el EBITDA vendido | Sin verificar | Pendiente (falta el campo "producto de desinversión") |
| SHMD: el residual entre el memo y la ficha no se explica solo por el precio | Coincide con IA2 (deuda vieja) | Pendiente: conciliar XJ, notas, caja y acciones |
| Runner: la verificación ciega corre sobre las compras de la PRIMERA vuelta; la consola imprime la decisión inicial (H9) | Sin verificar a fondo | Pendiente |
| LMND: la carga "idiosincrática" la exime del 30% por factor | Coincide con IA2 | Anotado |

**Juicio de IA1 sobre las decisiones (no se toca nada, decide el PM):**
- CSU.TO es la mejor defendida.
- INTR es defendible con cautela. Su recálculo cambiario: 16,7% → 14,0% con 5% anual de depreciación → 10,8% con 8%.
- ICHR es defendible como posición táctica, pero el fundamento registrado no vale: el 11,5% del PM "mezclaba
  conceptos" (15,4–15,7% con la caja terminal; 12,4% con la de hoy). No hay que venderla automáticamente.
- APLD: avala el rechazo.
- GNRC es "la primera exclusión que reconsideraría".
- El 87% de caja es defendible por una noche, insuficiente como política: el PM tiene que comparar la caja contra las
  alternativas que rechazó (GNRC, MKSI, IREN).

**Sugerencias de IA1 que cambian prompts o el packet (decide el operador):**
- (a) Mostrarle al PM el resultado de esperar contra las alternativas que rechazó.
- (b) Que el Analista reconstruya el historial de cada equipo: qué prometió, qué logró por acción y cuánto capital
  necesitó.
- (c) Que el Analista separe los dividendos que salen desde la fecha del balance de los que cobra el comprador (con
  fecha de pago), y que siempre extraiga `dividends` cuando hay distribuciones.
- (d) Que el Auditor vea el mejor argumento omitido, a favor y en contra.
- (e) Una prueba controlada: CSU.TO a un precio 20% menor, con réplicas ciegas, para ver si el PM sigue atribuyendo el
  rechazo al precio.

---
## 7. Paquete de reglas APLICADO (23-12 noche, OK del operador: "avancemos con todo")

### 7.1 Qué cambió
| Regla | Antes | Ahora | Dónde |
|---|---|---|---|
| R2 | especulativa exigía bull ≥5× | sin requisito (opt-in en `ips.yaml`) | `ficha.py`, `config/ips.yaml` |
| R4 | min(memo, puente) por escenario | valúa con el PUENTE; memo = contraste en nota (zona con cada lectura) | `ficha.py::_reconciliar_puente_memo` |
| R5 | piso de pérdida por clase | sin piso (opt-in) | `PISOS_DEFAULT`, `ips.yaml` |
| R6 | favorable exigía fuente primaria; adverso pasaba | MISMO estándar: rechaza solo si el memo lo contradice (ancla) | `verificador.py::revisar_ajustes_balance` |
| R1/R3 | hurdle/gatillo como regla | REFERENCIA: el PM puede discrepar diciendo qué supuesto cambia | `prompts/pm_v1.md` |
| R9 | toda ALTA demoraba | demora solo `verificacion_fallida` o falla de PROCESO (`proceso=True`: truncada / sin web) | `auditor.py`, `schemas.py`, `orquestador_decision.py::tickers_demorados` |
| R10 | deuda pagada se metía como "caja" | tipo `deuda_ya_cancelada` | `schemas.py`, `ficha.py`, prompt del Analista |
| ADV | `pct_adv_max` no se aplicaba | tope = 10% del ADV / NAV; sin ADV: micro no abre, resto alerta | `orquestador_decision.py::_gate` |
| TTL ext. | 30 días | 100 días (hasta los resultados siguientes); tenencias se revalidan PRIMERO | `ficha.py`, `poller.py::revalidaciones_por_tiempo` |
| Radar | por cercanía al gatillo; "RECORTE" | por retorno esperado; "bajo 8%" en no tenencias | `packet_pm.py` |
| Analista | "P(bull) ≤ 2× tasa base" | la tasa base es un punto de partida, no un techo; `dividends` SIEMPRE (sugerencia (c) de IA1) | `prompts/analista_v1.md` |
| PM | "el futuro solo cuenta si tiene fecha, financiación y evidencia" | "el futuro cuenta aunque no esté en los números: juzgá tamaño, probabilidad, quién lo captura y cuándo" | `prompts/pm_v1.md` |

Se quedan R7, R8 y R11.

### 7.2 Además (sin preguntar, por protocolo)
- **Overrides de datos** (`backend/agentes/overrides_fichas.py`, `data/overrides_fichas.json`): un dato corregido
  queda atado a (ticker, fecha_deep); `escribir_ficha_desde_dossier` lo re-aplica → `ops.rehacer_fichas` ya no pisa
  los arreglos. Un deep nuevo no lo arrastra. `mantenimiento_fichas.liberar` lo escribe solo.
- **Bug MTZ:** liberar un EVENTO no dejaba constancia → el poller volvía a marcar la ficha por el MISMO 8-K. Ahora
  `conocido_hasta` avanza a la fecha del filing revisado (funciona también con el poller del host sin reiniciar).
- **Migración de las 60 fichas** (backup `fichas_v2.json.bak_20261223_reglas_tanda4`): APLD con la participación de
  MAM en TopCo 2 (memo: $3.823M / $2.319M / 0) → concilia; CSU.TO (−$769M) y 034020.KS (−$2.159M) con los ajustes
  favorables aplicados (R6); tope de las extranjeras a 100 días; notas puente↔memo reescritas; el valor del memo ya
  no se persiste en el escenario (el host sin reiniciar lo usaría como tope).
- **Efecto:** ninguna ficha cambia de zona (5 COMPRA · 13 MANTENER · 41 RECORTE · 1 SALIDA; 60/60 VIGENTE).

### 7.3 Anexo de auditoría — preguntas y qué mirar en las próximas corridas reales
1. **R9:** en la próxima corrida con objeciones ALTA de inversión, ¿la compra se ejecuta y el PM responde la objeción
   por escrito? Una auditoría truncada o sin web, ¿sigue demorando TODO? (mirar `ledger.ultima_cartera().demoradas`)
2. **ADV:** ¿alguna propuesta se recortó por "límite de LIQUIDEZ"? ¿El NAV que usa el gate es el del ledger?
3. **R6:** en los deeps nuevos, ¿aparecen ajustes favorables aplicados con "respaldo a ponderar"? ¿Alguno es
   claramente inflado? (el ancla del memo es la única guarda: si falla, endurecer la fidelidad, no la clase de fuente)
4. **R4:** ¿el PM lee la nota "no conciliado" (LMND, BELFB) y la usa? Si una compra depende de esa brecha, ¿la marca?
5. **Overrides:** un `rehacer_fichas` en seco sobre EXE/INTR/TE ¿deja los datos corregidos? (`--dry-run`)
6. **MTZ:** en el próximo poll horario, ¿sigue VIGENTE?
7. **TTL:** CSU.TO vence el 2027-04-01; ¿el re-deep entra antes, ya con los resultados del 4T?
8. **Hipótesis del operador:** si con los límites fuera el PM sigue 87% caja, el cuello está aguas arriba (escenarios
   y cola del Analista, discovery) → consulta forward-looking (`consulta_auditores_forward_looking_alpha_2026-12-23.md`).

## Anexo A — IA1, texto recibido (solo la pregunta 0)

Le devolvería al PM la autoridad sobre el precio de entrada, el valor y la selección. Mantendría los controles sobre
hechos verificables y los límites que fijaste expresamente en el IPS. La distinción importa en esta tanda. APLD
superaba el retorno exigido por 0,4 puntos y el PM la rechazó igual. ICHR entró al 2% pese a que el PM había decidido
esperar menos de 17 horas antes.

| Regla | Dictamen | Qué habría cambiado en esta tanda |
|---|---|---|
| R1 · Retorno mínimo por clase | Referencia | IREN al 19,5% y AG1.DE al 14,1% podían competir con la caja. APLD ya superaba el 15%. No se puede inferir una compra adicional. |
| R2 · Bull mínimo de 5× | Sacar | Cero nuevas COMPRAS con los valores actuales. IREN pasa el 5× y queda debajo del 20%. Las otras siete especulativas tampoco alcanzan el retorno exigido. |
| R3 · Gatillo obligatorio | Referencia | El PM ya se apartó del cálculo de ICHR al proponer US$25. Le daría la misma libertad para discrepar hacia arriba. |
| R4 · Mínimo entre memo y puente | Sacar como valuación central | Afecta a 6 de 29. En APLD hay una razón económica para preferir el memo. |
| R5 · Piso de riesgo | Sacar | No restringe a ninguna de las 58 fichas. |
| R6 · Verificación asimétrica | Sacar la asimetría | En CSU.TO se rechazaron US$769 millones de activos. Si corresponden íntegramente, agregan US$36,3 por acción y unos 0,21 puntos anuales. Sigue en COMPRA. |
| R7 · Factores ausentes | Conservar para comprobar el IPS | El límite conjunto por factor es 30%. El 23 ya estaban clasificadas las cuatro fichas, incluida ICHR. Sacarlo ese día no cambiaba la cartera. |
| R8 · Tope de supervivencia del 4% | Conservar mientras sea mandato expreso | No se aplicó en estas dos corridas. Si querés delegar ese juicio, retiraría el 4% del IPS y dejaría la advertencia. |
| R9 · Demora por objeción alta | Sacar el veto por discrepancia de inversión | Conservar la protección ante una auditoría técnicamente incompleta. Hubo cero objeciones altas finales en ambas corridas. |
| R10 · Arrastrar deuda vieja | Sacar | En EXE quedaron US$875 millones presuntamente cancelados. La corrección puede cambiar la zona. |
| R11 · Datos en conflicto | Conservar para conflictos de hechos | INTR necesitó reconciliar 441,54 millones de acciones. Un desacuerdo de valuación entre dos analistas merece otro tratamiento. |

Hay otra restricción menos visible. El prompt del PM permite entrar fuera de zona, pero le indica qué precio usar. El
paquete que recibe además ordena las alternativas por cercanía a ese precio. BORJA condiciona qué ideas reciben
atención antes de que el PM las juzgue. Eso puede pesar más que R2 y R5, que juntas explican cero compras perdidas en
esta foto.

## Anexo B — IA2, puntos principales (resumen fiel del texto recibido)

- **Veredicto:** las cuatro reglas que más limitan el juicio son R1, R3, R4 y el tope de P(bull) a 2× la tasa base. En
  los nombres de "futuro" el cuello está sobre todo en los escenarios, no en el PM. Pero el PM decide con un circuito
  roto, y el caso SHMD tiene un error de datos.
- **Alcance:** leyó el principal, el anexo de cambios, el código del gate, la ficha y el packet, y los memos de INTR,
  CSU.TO y APLD. De GNRC, VICR, TMDX, AAOI, OKLO, LEU, WOLF, USAR, ASPI, MP, LYC.AX, WULF y SHMD leyó valuación y
  escenarios. De los otros 13 deeps, TE incluido, solo recalculó E[V] y retorno: los 29 cierran. Sin ledger, store ni
  logs, y sin contrastar filings.
- **Reglas:** R1 información; R2 sale; R3 información; R4 sale el "menor de los dos" (USAR −7,6% → −6,6%; SHMD abajo;
  en APLD el memo tiene razón); R5 sale; R6 sale la asimetría (CSU.TO 15,4% → 15,6%); R7 información; R8 información;
  R9 se parte (la ALTA sale; queda la auditoría incompleta o sin web); R10 arreglar el dato (EXE 7,1% → 8,3%,
  MANTENER); R11 queda.
- **Reglas fuera del inventario:**
  - P(bull) ≤ 2× la tasa base (OKLO lo escribe: "10% (2x, el tope)"; también APLD, CSU.TO, TMDX, GLXY, USAR, LEU, MP,
    WULF y TE).
  - TTL de 30 días de las extranjeras: CSU.TO vence el 21-1-2027.
  - Etiqueta RECORTE debajo de 8%: 16 nombres que rinden 4% o más.
  - Clase del Analista como tope duro: watchlist 0%, especulativa 10%.
- **Alpha futuro:** con supuestos generosos, los memos tampoco le ganan a la caja: OKLO +1,9%, WOLF +0,8%, USAR
  −0,8%, WULF −1,8%, MP −2%, LYC.AX −2,1%, LEU −2,2%. Para llegar al hurdle hace falta una P(bull) de 47% a 98%. El
  sesgo no es general: VICR y AAOI tienen un E[V] 106% y 68% sobre su mitad de ciclo. Falta la cola (el 5% mejor).
  SHMD: el memo da bull $6,01, base $2,62 y bear $0,80 (E[V] $2,66, +4,8% anual a $2,31). La ficha muestra −9,5% por
  una deuda neta vieja de $89M (memo ~$40M; incluye una obligación con XJ ya pagada en acciones), y R4 elige el puente
  equivocado. Aflojar: la línea del 2×, R1, R2, R4 y la frase del PM "el futuro solo cuenta si tiene fecha,
  financiación y evidencia".
- **Pruebas que propone:**
  - Repetir OKLO, LEU, WULF y SHMD sin tabla de tasas ni línea del 2× (VICR de control).
  - Checkpoint a 12 meses contra el consenso y el dato real: sesgo conservador si el real supera la base en 11 o más
    de los 14 "futuro".
- **¿PM conservador?** En CSU.TO sí; en los otros, no.
  - La guía "bear ≤ ~2% del NAV" permite: CSU.TO 20% (6,7% con cola −30%) contra 8% real; INTR 4,5% contra 3%; ICHR
    3,6% contra 2%; APLD 2% contra 0%.
  - CSU.TO con orgánico base de 2% rinde 14,8%; con 0%, 13,7%.
  - La cartera rinde ~5,6% esperado; CSU.TO al 15% la sube a 6,4%. El 87% de caja viene de la falta de candidatos.
  - APLD: buen rechazo, malas razones. La razón buena: el precio implica P(bear) 31% y el memo usa 30%.
  - Circuito: el título falso "EL GATE DEL IPS RECHAZÓ…", la re-decisión sin la propuesta previa, e INTR que bajó de
    4% a 3% sin objeción.
- **ICHR:** defendible como opción chica; no revertir; que el PM la re-decida viendo su rechazo. A $28,35: ficha 19%;
  base $150M × 10x con la caja de 2029 → 15,9%; P(bear) 33% → 16,7%; las dos → 13,7%. Por código ICHR también debía
  aparecer en VENDIDAS.
- **INTR:**
  - La objeción de FX está mal formulada, con algo de razón: el memo trae FX por escenario (5,60/6,20/7,50, ~4,6%
    anual). Con ROE 15,8% rinde 14,7%; con el real cayendo por el diferencial (~9%), 13,3%.
  - Neutralizar los $2.503M es correcto.
  - Inter Seguros se resta dos veces (16,7% → 17,6%).
- **Calidad de los deeps:**
  - CSU.TO: Leonard no "sigue como director" (dejó el directorio: aviso 27-03, asamblea 15-05).
  - USAR: el bear es $0,70 (deuda sin recurso contra la matriz).
  - GNRC, VICR, TMDX y AAOI: MANTENER bien fundado.
  - OKLO, LEU, WOLF, ASPI, MP, LYC.AX y WULF: sin errores que cambien la zona.
- **APLD:** el puente no tiene el 15% del común de TopCo 2 de MAM (su 19,0% está mal). Ficha 15,4%; P(bear) 40% →
  11,9%; base solo con lo contratado → 10,1%-13,6% (el base incluye 300 MW sin firmar).
- **Paquete mecánico:**
  - Dividendos, demora por nombre y auditoría inicial quedaron bien.
  - Bugs: caja falsa (AAOI $8M, TMDX $204M, IESC $0); nota falsa de IESC; R4 sigue eligiendo el error cuando el puente
    es el equivocado.
- **Prioridades:**
  1. Re-decisión.
  2. H8 (`ultima_cartera()` existe y no se usa).
  3. H2 + R4 (un tipo de ajuste "deuda del pack ya pagada").
  4. Vencimiento de CSU.TO + H3.
  5. Línea del 2×.
  6. Auditor sin memo + H11.
  7. H10 + P2'.
  8. P1', H4, H1 y P5' (guard general, marcando el dato faltante sin bloquear).
  9. El resto.
  Corrige H4: la segunda participación rechazada es Sabre, no Topicus.
- **Intervenciones manuales:**
  - INTR correcta (resolver en el extractor).
  - NRG correcta (falta el campo de venta de activos).
  - Cargas razonables (revisar LMND: "idiosincrático" queda exento del tope por factor).
  - SHMD tenía el mismo problema desde la tanda 2 y no se corrigió.
