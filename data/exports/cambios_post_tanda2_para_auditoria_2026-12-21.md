# Cambios hechos después de la auditoría tanda 2 — para revisar junto con la tanda 3

Fecha: 2026-12-21 · rama `destete-v2-fase3` · commits 24db96c → (ver git log) (locales).

## A revisar con atención: cambios que mueven NÚMEROS que ve el PM

1. **Conteo de acciones por clase desde la portada** (inline XBRL del último 10-Q/10-K, suma de
   `dei:EntityCommonStockSharesOutstanding` por clase).
   OSCR 310,69M (A 275,51M + B 35,18M) · HIMS 234,41M (A 226,03M + V 8,38M) · IREN 424,36M.
   Guardas: descarta contextos de otra entidad; no suma dos veces el total sin dimensión.
   *Pregunta:* ¿la suma de clases es el conteo económico correcto en todos los casos? (Up-C, clases sin derecho
   económico).

2. **Deuda que el pack no veía.**
   - HIMS: convertibles como toda la deuda LP → deuda 0 → $1.367,4M; EV $2,47B → $3,83B.
   - LMND: deuda con General Catalyst tageada con DebtInstrumentAxis (companyfacts la descarta) → 0 → $231,6M.
   - Regla: primero un total sin dimensión; si solo hay facts dimensionales, la suma mayor, marcada "PUEDE SER
     PARCIAL"; nunca baja una deuda total previa; un valor igual no cambia nada.
   - Cambia el hash del pack en 12 de 77 nombres (APLD, CRWV, GLXY, HIMS, LMND, MU, NRG, NVMI, S, SMCI, TMDX, WULF).
   *Pregunta:* ¿la heurística de dimensionales puede contar deuda de más o de menos en algún caso típico?

3. **Avisos (no entran a la deuda ni al hash):** pasivos en tags propios (HIMS $733,8M de adquisiciones/earn-outs),
   compromisos fuera de balance (IREN $18,9B de capex), liquidez regulada por SIC (OSCR, LMND).

4. **Caja del holding de aseguradoras** (10-K, estados del registrante solo): OSCR caja $335,9M / deuda $430,1M al
   2025-12-31. Ancla, todavía NO entra al puente (el dossier de OSCR ya resta el float dentro de `fcf_cumulative`).

5. **Convertibles por modalidad** (físico vs principal en efectivo, capped call) + convergencia del resolver.

5b. **Extranjeras que presentan 20-F/40-F en XBRL: cifras anuales del filing (IFRS) en vez de Yahoo** (2c4c9e4).
   - ERO usaba Yahoo: `revenue` era TTM ($1.216M) rotulado como anual y el año previo ($670M) no coincide con
     ningún año del 40-F → crecimiento +81% de períodos mezclados. Ahora: revenue FY2025 $786M vs FY2024 $470M
     (+67%), bruto, operativo, flujo operativo, capex del MISMO ejercicio + historia FY2020-25. FCF yield 6,3%
     (antes no existía). EV/ventas 3,2x sobre el anual (como las US sobre su 10-K); el TTM de Yahoo queda aparte
     como `revenue_ttm`.
   - Caja y deuda siguen de Yahoo (más recientes que el cierre anual). Un anual de más de ~16 meses no se usa
     (SHMD: el último 20-F es FY2024 → sigue con Yahoo; solo gana la historia).
   *Preguntas:* ¿valuar a las extranjeras sobre el último anual del filing (consistente y verificable, pero hasta
   ~12 meses viejo) en vez del TTM de Yahoo (más fresco, no verificable) es la elección correcta para un
   crecimiento rápido como ERO? ¿mezclar flujos del filing con balance de Yahoo introduce alguna inconsistencia?

5c. **El hash del pack de las extranjeras no-USD dejaba de servir a diario** (2c4c9e4): Yahoo convierte a USD con el
   FX del momento y ese valor entraba al hash → 5/5 extranjeras no-USD (SHMD con deep del mismo día) aparecían como
   "datos nuevos" y el comité las re-encolaba al goteo. Ahora el hash usa el monto en moneda de origen. Los hashes de
   las US no cambian (verificado). Efecto único: ERO y las no-USD cambian de hash UNA vez.

## Información nueva para el PM y el Auditor (no cambia números ni autoridad)

6. Traza en el ledger de toda decisión (hash, veredicto, estado de la ficha), también con fichas no VIGENTES; el
   Auditor ve la convicción del PM y la del Analista.
7. NOVEDADES POSTERIORES AL DEEP: filings y titulares publicados después del corte (ERO: 6-K + Tucumã).
8. La CAJA en números: rendimiento del T-bill (^IRX) + costo de oportunidad contra la canasta desde que la caja es
   material + falsador de caja del código de una condición (>5 pp). Al 21-12: canasta −6,86% vs caja +0,55% desde el
   04-11.

8b. **6-K/20-F/40-F de las extranjeras en el poller** (2e22b70): no se pedían a EDGAR → el candado nunca veía un
   filing de ERO/SHMD. 6-K de resultados (por el índice o ≥2 marcas de estados financieros en el exhibit) → EN_REVISION;
   comunicado → aviso. Medido sobre un año de 6-K reales de ERO/SHMD: trimestrales y anual = resultados; ~20
   comunicados y la convocatoria a la asamblea = aviso.
   *Pregunta:* ¿un comunicado material de una extranjera (p.ej. un problema operativo en la mina) debería abrir
   revisión aunque no sea de resultados? Hoy queda como aviso al PM, igual que un 8-K 8.01 de una US.
8c. **Nivel de verificación por ficha** (c60ae07): el packet dice "PASS · 3/8 números vs filing" o "PASS · solo
   documental (0/8)". Los matches contra Yahoo dejan de rotularse "XBRL" (ERO: la liquidez se "verificaba" contra Yahoo).

## Bug encontrado y corregido

9. Los 10 deeps del goteo (ICHR, MKSI, LMND, BELFB, HROW, OSCR, ERO, SHMD, HIMS, IREN) le llegaban al PM marcados
   "contexto sectorial LEGACY / metodología anterior" por una etiqueta de versión mal puesta en la plantilla.
   *Pregunta:* en las decisiones de las tandas 1 y 2, ¿ven señales de que el PM descontó esos análisis por esa marca?
10b. Los deeps de la tanda 1 del goteo (ICHR, MKSI, LMND, BELFB) no traían claims numéricos estructurados → el
   Verificador no contrastó NINGÚN número (PASS/REVIEW "solo documental"). Plantilla corregida + aviso en la ingesta.

## Test de anclaje (punto 10) — primer resultado, n=2 (humo, no prueba)

`ops.medir_anclaje`: escenarios del Analista armados por un agente con contexto limpio y el pack SIN precio, pasados
por el mismo motor de la ficha al precio del día del deep original.

| | E[V] ficha | E[V] sin precio | retorno ficha | retorno sin precio |
|---|---|---|---|---|
| ICHR (P $31,49) | $47,88 | $53,87 (+12%) | 15,0% | 19,6% |
| LMND (P $42,91) | $51,79 | $46,84 (−10%) | 6,5% | 1,8% (a 5 años vs 3 de la ficha) |

E[V]/P medio: ficha +0,30 · sin precio +0,31 (log). Uno arriba y otro abajo, ±10-12%: sin desvío sistemático → en
estos dos no hay evidencia de anclaje al precio. Las diferencias son de criterio (ICHR: un bear de valle menos duro con
más probabilidad; LMND: horizonte 5 años y bear con emisión).
Contaminación declarada por los agentes: ICHR vio un precio de emisión de mediados de 2026 deducible del 10-Q y usó
el public float histórico (jun-2025); LMND vio el precio deducible de la tabla de opciones del 10-Q, snippets de
precio objetivo, y el retorno de su ficha en un mensaje de commit (corregido en el brief: no leer git). El ejemplo
"caso LMND 7,8% / 1,3%" de `prompts/analista_metodo.md` también filtra un retorno de LMND a todo deep de LMND.
Hallazgo lateral: el agente de LMND marcó solo que la deuda neta del pack (−$210M) cuenta capital REGULADO como caja
del accionista (≈ $0 económico) → mismo problema del punto 3 (caja regulada), confirma que entra con el punto 1.
*Preguntas:* ¿n=2 alcanza para descartar el anclaje como explicación del 100% caja, o hay que extenderlo a 4-6
nombres? ¿conviene anonimizar el ejemplo de LMND del prompt del Analista?

## Operación del goteo (deeps autónomos) — revisar el diseño Y las primeras corridas reales

11. **Retoma sola al renovarse el cupo del plan** (35792c3 + e70a9ae). Al terminar cada corrida de goteo:
   corte por cupo → re-agenda a la renovación informada (`resetsAt` de la ventana de 5h) + 10'; terminó bien y quedan
   pedidos → siguiente tanda en 10', solo si cerró algún pedido; sin avance o falla que no es de cupo → espera al ciclo
   diario (anti-loop). No duplica si ya hay un goteo agendado o corriendo.
   Bug cazado en la revisión interna: la primera versión NUNCA re-agendaba (decidía antes de cerrar la entrada propia
   y se veía a sí misma como "goteo activo"). Hay un test de circuito completo que falla contra esa versión.
   *Preguntas:* ¿el anti-loop es suficiente? ¿algún caso donde encadene corridas sin fin o se frene sin avisar?
12. **El PM ya no corre al final de cada tanda** (decisión del operador): con la cola encadenando tandas serían ~8 PMs
   por la API sobre una foto a medio cambiar. El ciclo diario (L-V) lo despierta UNA vez con los deeps del goteo
   cerrados después de la última corrida del PM (ficha VIGENTE en COMPRA, o deep de una tenencia). El comité del
   domingo corre el PM igual.
   *Pregunta:* ¿la latencia (un deep del lunes a la mañana lo ve el PM el lunes 16:50 ET) es aceptable para una
   tenencia cuyo deep cambió la tesis?

12b. **Un reinicio del host ya no frena el goteo para siempre.** Reiniciar `borja.service` mata todo lo que lanzó el
   scheduler (systemd corta el cgroup completo), incluido un goteo a mitad de corrida. Su entrada quedaba "lanzado"
   para siempre y, como el goteo no se duplica si hay uno "lanzado", ni la continuación por cupo ni el ciclo diario lo
   volvían a agendar: la cola quedaba frenada sin aviso. Ahora la pasada del scheduler (cada 10') marca "interrumpido"
   lo que figura lanzado sin ninguna corrida en curso (el lock libre) pasados 5 minutos, y si era el goteo lo
   re-agenda; retoma desde las carpetas de cada pedido.
   *Pregunta:* ¿5 minutos de gracia de arranque son seguros? (el lock se toma en milisegundos al arrancar).

**Qué mirar en las primeras corridas reales** (agenda: `.venv/bin/python -m ops.claude_programado --agenda`; logs:
`data/logs/claude_programado/*.lanzador.log`, línea "goteo: …"):
- tras un corte de cupo, aparece UNA entrada `goteo_cola_<fecha>T<HHMM>Z` pendiente a la renovación + 10';
- esa entrada se lanza sola y completa lo que quedó a medias (no rehace deeps ya validados);
- con pedidos pendientes y una tanda que cerró algo, la siguiente arranca a los ~10';
- el PM NO aparece en el log del goteo; aparece en el del ciclo diario, una vez, si algún deep quedó en COMPRA;
- después de un reinicio del host con un goteo corriendo: la entrada pasa a "interrumpido" y aparece una nueva
  `goteo_cola_…` que se lanza en la pasada siguiente.

## Salida del Analista: ajustes de balance fuera del FCF + fundamento de las probabilidades (puntos 1 y 4)

Cambia el FORMATO del dossier (campos nuevos, opcionales: los dossiers viejos siguen igual). Los prompts cambian; la
versión sigue con el prefijo del marco sectorial (no marca nada como legacy, no dispara re-deeps).

13. **Ajustes del balance inicial en un campo propio (`ajustes_balance`)**, no dentro de `fcf_cumulative`.
   - Tres tipos: `caja_no_disponible` (float regulado, restringida, garantías → sube la deuda neta) ·
     `caja_adicional` (emisión posterior al cierre → baja la deuda neta, suma acciones) · `pasivo_tipo_deuda`
     (earn-outs, leasing financiero fuera de la deuda → sube la deuda neta). Monto positivo; el signo lo da el tipo.
   - El código los aplica UNA vez a la deuda neta de hoy, igual en los tres escenarios.
   - No se aplica, y la ficha queda EN_REVISION: monto negativo (error de signo: se rechaza, no se corrige) o caja no
     disponible mayor que la caja del pack (escala).
   - El Verificador revisa cada componente: una `caja_adicional` (sube el valor) se aplica solo con fuente de filing o
     comunicado Y su frase textual en el memo (`ancla_memo`, primera ancla del doc 101). Los que bajan el valor se
     aplican siempre (conservador), con nota si les falta respaldo.
   - El PM ve una línea "⚖ ajustes del balance inicial" con cada componente y si se aplicó.
   - Verificado con los dossiers reales: sacar el ajuste del FCF y declararlo aparte da el MISMO E[V] (OSCR $26,95 y
     HIMS $14,62, misma zona). Cambia lo que se ve, no el número. Las fichas actuales no cambian hasta su próximo deep.
   *Preguntas:* ¿los tres tipos cubren los casos (OSCR/IREN/HIMS/LMND) o falta alguno (p.ej. escrow neteado contra la
   deuda que garantiza, que IA2 consideró defendible)? ¿Es correcto exigir ancla en el memo solo a lo que sube el valor?

14. **Fundamento de las TRES probabilidades (`justificacion_prob`), incluida la del bear.**
   - El método pide tasa base del modo de falla del bear + cómo se traslada la tasa base al caso concreto; para
     cíclicas, contrastar el bear con la peor valuación real del ciclo.
   - El Verificador deja una nota por dossier: cada probabilidad es `tasa base <id>` / `juicio fundamentado` /
     `SIN fundamento`, más una nota aparte si la P(bear) no tiene fundamento. NOTA, no bloquea (como el bull sin ancla).
     Aclara cuando la fila de la tabla de tasas base no está verificada contra su fuente (hoy: ninguna).
   - Sobre los dossiers reales reproduce lo que vio IA2: OSCR y HIMS → bull con tasa base sin traslado explicado,
     base y bear SIN fundamento.
   *Pregunta:* ¿la nota alcanza o el bear sin fundamento debería pasar el dossier a REVIEW?

15. **Sensibilidad a P(bear) en el packet del PM** (se calcula con el precio del día, no queda vieja).
   - Mueve 10 puntos entre base y bear; si la ZONA cambia, el PM ve "⚖ la zona depende de ±10pp de P(bear)…".
   - Calibración sobre las 13 fichas reales: con ±5pp no cambiaba ninguna; con ±10pp marca 2 — HIMS (RECORTE ↔
     MANTENER, el caso de IA1) e ICHR (COMPRA → MANTENER con P(bear) 35%: es el nombre que el PM propuso y el
     Auditor objetó).
   *Pregunta:* ¿10pp es el umbral correcto, o debería depender de si la P(bear) tiene fundamento?

**Qué mirar en los primeros deeps con el formato nuevo:**
- en OSCR/LMND/IREN/HIMS: `fcf_cumulative` ya no incluye el ajuste y aparece en `ajustes_balance` con fuente;
- `valor_accion_memo` del Analista y el E[V] del puente siguen coincidiendo (si no, el ajuste quedó en los dos lados);
- cuántos escenarios traen `justificacion_prob` y si la P(bear) deja de ser 30/35 en todos;
- que ningún ajuste legítimo de caja adicional quede rechazado por un ancla mal copiada del memo.

## Fichas EN_REVISION que se destraban sin deep nuevo (2026-12-22, commits 96d866b + 601b107)

Contexto: 10 de 29 fichas estaban EN_REVISION (el PM no puede comprarlas) por reglas que bloqueaban aunque la
diferencia no cambiara ninguna decisión, o aunque el Analista tuviera razón y el pack estuviera atrasado. La única
salida era un re-deep automático a los 7 días. Directiva del operador: si el motivo es concreto, se arregla sin deep.

16. **puente↔memo ya no bloquea: la ficha valúa cada escenario con el MENOR de los dos** (BELFB, LMND, NRG, SHMD,
    HIMS). Antes: si el valor por acción del puente difería >5% del que escribió el Analista en su memo → EN_REVISION.
    Ahora el valor del memo queda como TOPE del escenario (`valor_memo`, persiste en el recálculo diario) y el PM ve la
    zona según las tres lecturas (conservadora / solo puente / solo memo). Solo bloquea si no son comparables (la base
    difiere >3×: escala o moneda). Ninguna de las 5 cambia de zona con la lectura conservadora (todas RECORTE); NRG
    con la lectura "solo memo" sería MANTENER (10,3%) — la nota lo dice.
    *Pregunta:* ¿el mínimo por escenario es la lectura correcta, o en algún caso el puente tiene razón y el memo no
    (p.ej. el memo omitió un ajuste)? ¿>3× es el umbral correcto para "no comparables"?

17. **Deuda del inventario del Analista citada al filing gana sobre el pack atrasado** (S: convertible $1.437,5M
    citado al 10-Q vs deuda $0 del pack, con long_term_debt de 2022). Se sigue usando la MAYOR (como antes); si
    TODOS los instrumentos citan un filing (sec.gov o accession) ya no bloquea, queda nota. Sin cita a filing sigue
    EN_REVISION. *Pregunta:* ¿alcanza con que la cita sea a sec.gov, o hay que contrastar el monto contra el filing?

18. **Salidas de caja posteriores al balance mayores que la caja** (VST: $4.200M de Cogentrix + redención de
    preferidas vs caja del pack $2.743M). Antes se trataba como error de escala (>1,05× la caja) y bloqueaba. Ahora el
    error de escala es >10× (los errores reales son de órdenes de magnitud); entre 1× y 10× se aplica: la caja queda en
    0 y el excedente ($1.457M) entra como deuda neta (se financió con deuda). VST pasa de 7,5% a 4,9% esperado.
    *Pregunta:* ¿10× es razonable? ¿Puede haber un error de escala de 2-9×?

19. **Balance desactualizado que el deep ya leyó** (MTZ: 8-K del 20-11 —préstamo de $1.250M— y del 07-12 —notas—
    posteriores al último XBRL). No bloquea si el deep es POSTERIOR a cada 8-K duro y los cita (accession en las
    fuentes, o la fecha junto a "8-K" en el memo). Si falta uno, o el deep es anterior, sigue bloqueando. El flag del
    pack ahora trae los 8-K estructurados (fecha|accession).
    *Pregunta:* citarlo ¿alcanza como prueba de que lo incorporó al balance? (en MTZ además hay un ajuste_balance
    por los $1.250M con la URL del 8-K).

20. **Conteo de acciones reconciliado por clase** (SYM: portada A 130,8M + V-1 71,4M + V-3 403,6M = 605,7M vs
    market cap/precio 606,3M). Si la suma de clases de la portada coincide ±3% con el implícito, la divergencia con
    el feed (que reporta una sola clase) y `flag_market_cap_no_reconcilia` no bloquean; se usa la suma. No tapa otros
    flags. Es lo que pedía la re-audit dual-class del 17-12.

21. **Verificador: contraste DOCUMENTAL contra la SEC** (POET: caja $774.372.772 y uso de caja $33.669.803 citados
    a un EX-99.2 de 6-K — el MD&A trimestral de un emisor extranjero, que no tiene XBRL). Un central numérico cuya
    fuente es un reporte financiero archivado en sec.gov (≥2 marcadores de estados/MD&A) y donde el número aparece
    TEXTUAL (con bordes numéricos, ≥5 dígitos) cuenta como contrastado, con nota "contra documento, no contra XBRL".
    Corre en la ingesta del goteo y en el drenaje; el orquestador (deeps pagos) NO se tocó.
    *Pregunta:* ¿un número textual en el documento es contraste suficiente, o hay que verificar también la fila/
    concepto (que 774.372.772 sea la caja y no otra línea)?

22. **Protección del archivo de fichas** (cazado ANTES de desplegar #16): el lector viejo, ante un campo que no
    conocía, cargaba el store VACÍO en silencio y el siguiente guardado del poller pisaba todas las fichas. Ahora: el
    lector ignora campos desconocidos; una ficha sin tope se escribe idéntica al formato previo; y si el archivo no se
    pudo leer, el store se NIEGA a escribir. `/health` expone `arranque_proceso`.

Herramienta: `ops.rehacer_fichas` rehace fichas desde el dossier cacheado con el pack y las reglas de hoy ($0 LLM;
en seco por defecto; backup al escribir; conserva fecha_deep/nivel/historial). Re-verifica con las citas nativas del
goteo si están; si no (deeps pagos viejos: BELFB, LMND, NRG, SYM) reusa el veredicto cacheado. Al rehacer, las fichas
toman también los arreglos del pack posteriores a su deep (NRG: deuda neta $20.710M → $22.904M por el LongTermDebt
inline del 10-Q, 8d433c7).

**Desplegado 2026-12-22 (en este orden):** merge ff a destete-v2-fase3 a las 13:59:44 UTC → reinicio del host a las
14:03:20 (`/health.arranque_proceso`) → el poller de las 14:05, ya con el código nuevo, guardó el store intacto (29
fichas) → `ops.rehacer_fichas --escribir` a las 14:05:14 (backup `data/fichas_v2.json.bak_20261222_140514_rehacer`).
Resultado: las 10 pasan a VIGENTE y todas quedan en zona RECORTE (ninguna se vuelve comprable). 5 llevan tope del memo
(BELFB, HIMS, LMND, NRG, SHMD). En NRG la zona depende de la lectura: RECORTE 0,8% con la conservadora y MANTENER 10,3%
con solo el memo. La ficha lo dice y el PM juzga con las dos cifras.

**Qué mirar en las corridas reales:**
- que ninguna ficha nueva quede EN_REVISION por "puente↔memo" salvo el caso "NO comparables" (y si aparece, ver si
  es escala/moneda de verdad);
- en las fichas con tope: que el tope sobreviva al recálculo diario del ciclo (la zona no salta a la lectura "solo
  puente" al día siguiente);
- que `revalidaciones_a_encolar` no dispare re-deeps sobre estas 10 (ya no están EN_REVISION);
- el primer 6-K/40-F que entre por goteo: ¿el contraste documental lo encuentra o sigue marcando central sin verificar?
- el PM: ¿lee la nota de las tres lecturas de zona y la usa, o la ignora?

## Pendiente (no hecho)

Del doc 101 P0 queda: campos de juicio NULABLES (hoy `metrica_terminal`, `multiplo_salida`, `prob`, clasificación
son obligatorios → la extracción puede inventar) y anclas en el resto de los campos de juicio; y el gate de fidelidad
con memos congelados (necesita crédito + host). Hechos después de la primera versión de este anexo: 7 (nombres
vendidos vuelven a la mesa, 39f256d), 8 (5b/5c/8b/8c), 10 (test de anclaje) y 1+4 (13-15).
