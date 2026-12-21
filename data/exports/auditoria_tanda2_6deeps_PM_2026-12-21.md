# Auditoría del CONJUNTO — tanda 2: 6 deeps fieles (estándar congelado) + PM — 2026-12-21

> **Contexto.** Esta tanda cierra la "doble vara" que marcó el Auditor el 2026-12-18: ERO, HIMS y OSCR eran
> TENENCIAS sin ficha viva, sostenidas con una salida condicional al 2027-01-31, mientras a los candidatos se les
> exigía el hurdle. Ahora las tres tienen deep fiel. Suma HROW e IREN (fuera del ciclo WFE) y SHMD (antes LEAD:
> ambas IAs pedían no rehacerla sin H1 2026; este deep usa H1 2026 + el avance preliminar del Q3 del 21-oct).
>
> **Cómo se corrió.** Los 6 deeps en plan flat (Claude Code de Analista, $0 de API), con el MISMO Verificador,
> backfill, caché y ficha que el deep pago (`ops.ingestar_dossier`, con citas nativas → paridad del chequeo literal
> P1.2). HROW: sesión interactiva 2026-12-18. OSCR, ERO, SHMD: corridas programadas desatendidas del 2026-12-21 en
> effort xhigh (cortadas por el límite de 5h del plan). HIMS: lo empezó la corrida de las 06:00Z y lo completó un
> subagente (revisó citas y números antes de reutilizarlos). IREN: desde cero en effort **high** (19 min; los de
> xhigh tardaron 26-40 min). El PM corrió UNA vez (`ops.correr_semana_v2 --solo-pm`, la API de BORJA).
>
> **Qué evaluar:** (1) ¿la calidad se sostiene en 6 arquetipos nuevos (specialty pharma, aseguradora ACA, minera
> extranjera, industrial extranjero de 2ª clase, telehealth apalancado, infra de IA con capex sin financiar)?
> (2) ¿el PM cerró bien la doble vara (vendió las 3 tenencias bajo el hurdle) o fue un sesgo a caja?
> (3) ¿qué bugs del pack/pipeline arreglar primero (lista abajo, encontrados por los propios deeps)?

## Resultado por nombre (salida REAL del pipeline, ficha viva al 2026-12-21)

| Ticker | Arquetipo | Clase | Verificador | Ficha | Zona | E[V]/precio · retorno anual (bear) | Qué validó |
|---|---|---|---|---|---|---|---|
| **HROW** | specialty pharma oftálmica (licencia productos aprobados) | satélite | pass | VIGENTE | RECORTE | 1.10x · 1.9% (−72%) · 5a | el método en pharma comercial; 4 bugs de pack (abajo) |
| **OSCR** | aseguradora ACA, rentable | satélite | pass | EN_REVISION (conflicted) | RECORTE | 1.11x · 2.1% (−86%) · 5a | trampa del "FCF" de aseguradora (float a CMS); dual-class |
| **ERO** | minera de cobre extranjera (40-F/6-K) | satélite | pass | VIGENTE | RECORTE | 1.00x · −0.2% (−84%) · 3a | Tucumã suspendida desde 26-11 (fresco); pack 2ª clase |
| **SHMD** | industrial extranjero de-SPAC (20-F/6-K) | especulativa | **review** | EN_REVISION (conflicted) | RECORTE* | 0.72x · −10.4% (−100%) · 3a | material weakness real (el cacheado pago no la tenía) |
| **HIMS** | telehealth apalancado (GLP-1 + M&A) | satélite | pass | EN_REVISION (conflicted) | RECORTE | 1.35x · 6.3% (−99%) · 5a | EV real con deuda $1,4B que el pack no ve; factoring |
| **IREN** | infra de IA (GPU cloud) con capex sin financiar | especulativa | pass | EN_REVISION (conflicted) | MANTENER | 1.60x · 17.0% (−83%) · 3a | contratado vs no financiado; ajuste de caja restringida (ver abajo) |

\* SHMD: la zona es INDETERMINADA (puente↔memo: el bear del puente da $0 contra $0,80 del memo por deuda del pack
inflada). El memo da 1,15x; el motor 0,72x.

Por qué EN_REVISION (no es un problema del deep en ninguno):
- **OSCR, HIMS — dual-class:** el feed/XBRL trae una sola clase (OSCR Clase A 275,5M vs 310,7M implícitas por
  market cap/precio; HIMS Clase A 226M vs 234,4M con la Clase V). Diferencia >3% → la regla dual-class (IA1+IA2,
  2026-12-17) marca conflicted hasta reconciliar las clases.
- **IREN:** acciones XBRL viejas (mayo, 357M) frente a un ATM que subió el conteo ~50% en 13 meses.
- **SHMD:** REVIEW por un claim no-central (caja $1,68M vs pack $4,05M = caja de dic-2024, pack viejo) + puente↔memo.

Comparación con el dossier pagado cacheado (`--comparar`): OSCR flat pass vs cache review · ERO pass/pass · SHMD
flat review vs cache pass (el flat encontró la material weakness) · HIMS pass/pass · IREN flat pass vs cache review.

## Qué cazó el Verificador / motor SOLO (determinismo informando, no decidiendo)
- **SHMD:** el contraste XBRL marcó la caja c8 (el pack es el viejo) y el chequeo puente↔memo dejó la zona
  INDETERMINADA en vez de entregar un RECORTE espurio (fix C3 simétrico en vivo). Flag material_weakness al PM.
- **OSCR/HIMS:** la regla dual-class detectó el conteo no reconciliado y usó market cap/precio (total económico) en
  vez de la clase sola → no infla el valor por acción.
- **Las 6:** notas de calibración (ancla del bull no verificada contra la fuente), procedencia company_statement en
  claims centrales (SHMD c2), y en OSCR "mid-cycle EBITDA $500M supera el récord $89M → expansión, no normalización".
- **Lo que el Verificador NO pudo hacer:** en **ERO y SHMD** no contrastó NINGÚN número contra XBRL (extranjeras,
  datos de 2ª clase: ERO 40-F/6-K, SHMD 20-F/6-K en EUR). Su pass/review vale menos que el de las US: la
  verificación descansa en la procedencia y el chequeo literal de citas, no en el contraste numérico.

## Problemas de DATOS / pack / pipeline que encontraron los deeps (para priorizar)
**HROW** (del deep del 2026-12-18):
1. `fcf` del pack (+$43M) es FY2025 y `cash_runway=None` dice "no quema", pero el flujo operativo TTM es −$19M.
2. El EV usa la caja PREVIA al pago de $30M por TYRVAYA.
3. El chequeo mid-cycle > récord compara Adj EBITDA ($78M) con el proxy GAAP ($32M): mezcla definiciones.
4. El tag `long_term_debt` tiene fecha 2026-05-11, más vieja que el último filing.

**HROW, fidelidad:** el agente miró de pasada el dossier cacheado viejo de HROW al revisar el formato (dice que no
copió números) → contaminación parcial. Se declara.

**OSCR:** pack con solo Clase A (275,5M vs 310,7M); `fcf` = float adeudado a CMS (no es FCF del holding); EV/liquidez
con caja regulada (estatutaria) mezclada con la del holding; `dilucion_12m` vacía; el EX-99.1 se clasifica primario
por nombre de archivo.

**ERO:** revenue/op income TTM fechados como FY2025; `revenue_fy_prev` no reconcilia; caja/deuda a sep-26; sin
FCF ni runway; el "último filing" ignora los 6-K; `exh_991.htm` cae como primaria. Quartr traía prompts "Ask AI"
embebidos en la página (ignorados; anotado como intento de inyección benigno).

**SHMD:** `dilucion_12m`=0 (real ~+68%); `revenue_fy_prev`=0; `shares_outstanding` duplicado (mismo id, gana el XBRL
viejo de 43,06M) → un claim sin `ref_metrica`; `long_term_debt` $93,1M = pasivos financieros corrientes dic-25,
incluida una obligación con XJ pagada en acciones → deuda neta inflada (causa del puente bear $0).

**HIMS:** el pack trae deuda $0: faltan convertibles $1.402,5M y pasivos de adquisición $733,9M (EV real $4,53B, no
$2,39B); `fcf` = flujo operativo con capex 0 ($300M vs $57,4M reales) → el FCF yield de 9,66% es falso;
`cash_used_ops` con signo invertido; `operating_income` FY rancio; el barrido de eventos omitió los 8-K 5.02 (7-oct
y 4-nov), el plan 10b5-1 del CEO y los Form 144. Resolver: `en_deuda_xbrl` mira la deuda del pack, no el balance
(se puso false en los convertibles para que el principal se reste); no hay campo para pasivos de adquisición (se
cargaron como FCF neto + emisión). `--comparar` no imprime motivos/notas; producción corta las citas a 80 (hay 115).

**IREN:** `cash_used_ops` es en realidad flujo POSITIVO inflado por prepagos de clientes; `capex` excluye los pagos
por GPUs ($2.693M en el trimestre) → `fcf` y el runway de 47 meses son falsos (FCF TTM real −$6,4B); `liquidez`
excluye $2.256M de caja restringida y la caja del ATM de octubre; `rpo` omite $13,96B de leases (el contrato de
Microsoft); `dilucion_12m` 7,55% vs ~50% real; acciones XBRL de mayo; el EX-99.1 (c8) cae como primaria_regulatoria;
el barrido de 8-K no capta eventos que solo están en el 10-Q (orden a Dell por $6,7B, ATM posterior al cierre).
**Ojo — ajuste de juicio en IREN:** para compensar la liquidez incompleta del pack, el deep sumó R = +$2.565M DENTRO
de `fcf_cumulative` de cada escenario (caja restringida $2.256M —escrow de la deuda USPP y garantías— + caja del
ATM de oct $620M − leasing financiero $311M). Lo del ATM es reconciliación limpia (las acciones ya se cuentan).
Netear el escrow contra la deuda que garantiza es defendible; contar las garantías como caja es discutible. Son
~$6/acción del E[V] de $22,7 → **el MANTENER (marginal: con múltiplo base 5x el retorno baja a 12%) depende en
parte de R.**

**Patrones transversales:** (a) el pack no ve deuda que sí está en el balance (HIMS, SHMD; antes LMND); (b) `fcf`
del pack se arma mal en 4 de 6 (FY viejo, capex 0, float, pagos de GPU fuera); (c) dual-class/conteos de acciones
viejos en 3 de 6; (d) el EX-99.1 de prensa se clasifica como primaria regulatoria; (e) el barrido de eventos no
capta 8-K 5.02/10b5-1/Form 144 ni eventos que solo viven en el 10-Q.

## Decisión del PM (solo-pm 2026-12-21, ~13:49Z)
**operar=True · VENDE ERO, HIMS y OSCR → caja 100%.** (caja previa 91,3%; ERO 3,0% · HIMS 3,2% · OSCR 2,5%)

**Razón (textual):** "Opero ahora para salir de ERO, HIMS y OSCR. Las reducciones nunca se bloquean y validar_ips
confirma que es admisible, sin violaciones. El motivo es de ATRACTIVO, no de implementación: las tres rinden muy por
debajo del hurdle (−0,2%, 6,3% y 2,0%) con bears de −84% a −98%, y en HIMS/OSCR la premisa de entrada se deterioró.
Que la cartera quede en 100% caja tampoco es una restricción del mandato: es que ninguna ficha viva supera el
hurdle. ICHR está a 1% de su gatillo ($31,48) y entraría ~3% ahí; MKSI entra a ≤$183,28. Una ausencia de compras no
es ausencia de búsqueda: pido 5 deeps con hipótesis explícitas, diversificados por supuesto económico (packaging de
semis, tierras raras con contrato del DoD, medtech, banco digital en Brasil, gas/LNG), para reducir la dependencia
del capex de IA. ¿Por qué esta cartera es superior a mantener la actual? Mantener era sostener un 8,7% del NAV con
retorno esperado ponderado de ~3%/año y una pérdida bear combinada de ~−7,8% del NAV (−2,5 −3,2 −2,1). La caja tiene
retorno positivo sin cola y conserva la munición para los gatillos y deeps que sí pueden superar el 15%."

**Por nombre (textual, con su falsador de la decisión):**
- **ERO — vender (conv 0,65):** "La tesis original ('bajo costo + inflexión de FCF a ~4x EBITDA') se deterioró:
  Tucumã, ~50% del cobre, está parada sin fecha, el cobre bajó 22% desde el pico y el 4x era sobre EBITDA de pico.
  Contra mi base de 2027 cotiza a ~6,9x y el E[V] ≈ precio." Falsador: "Vender fue un error si SEMAS autoriza la
  reanudación de Tucumã antes del 2027-03-31 y ERO rinde >15% desde US$20,64 en los 12 meses siguientes sin volver a
  ≤US$13,5."
- **HIMS — vender (conv 0,60):** "La premisa de entrada (FCF fuerte, barata en EV/ventas) quedó refutada por el EV
  real con deuda neta y por un FCF que depende de factoring no comprometido; el retorno esperado es 6% con un bear
  de ~−98%." Falsador: "…si el 10-K FY2026 muestra FCF positivo sin el aporte del factoring y la línea RPA renovada
  en forma comprometida, y HIMS rinde >15% desde $13,31 en 12 meses."
- **OSCR — vender (conv 0,55):** "El ganador relativo del repliegue de la oferta del ACA, pero el margen de 2026 es
  pico; la valuación supone expansión del margen sobre el récord, no normalización. Rinde 2% con un bear de −86%."
  Falsador: "…si la ganancia operativa GAAP del 1S27 anualiza ≥$780M (el base) con MLR del 1S27 ≤82%, y OSCR rinde
  >15% desde $25,09 en 12 meses."
- **CAJA 100% (conv 0,55):** "Ninguna ficha viva supera el hurdle 15% con su downside a la vista; la caja es
  opcionalidad mientras se refrescan candidatos de supuestos económicos diversos." Falsador: "Estar en caja es un
  error si al 2027-03-31 la canasta benchmark sube >10% desde hoy y algún deep solicitado salió con E[V]/precio
  ≥1,5x a 3 años (≥15%/año) sin que yo despliegue, o si ICHR toca ≤$31,48 y no entro."
- **Deeps pedidos:** KLIC, MP, TMDX, INTR, EXE. Fills del paper: ERO 150 @ $20,64 · HIMS 250 @ $13,31 · OSCR 102 @ $25,09.

**Lectura:** el PM cerró la doble vara que le marcó el Auditor el 18-12: aplicó a las tenencias el mismo hurdle
que a los candidatos, con un retorno esperado explícito por tenencia. Justificó la caja como una posición (directiva
del operador), con falsador fechado. Dos observaciones: (1) HIMS y OSCR se decidieron con la ficha EN_REVISION (no
entran a "dossiers considerados"; en el ledger `verif_veredicto`/`dossier_hash` quedan null aunque el texto usa los
números del deep nuevo) → ¿el PM debe poder vender sobre una ficha conflicted cuyo motivo es solo dual-class?
(2) **CORRECCIÓN (2026-12-21, posterior al primer envío):** IREN (MANTENER, 17%) y SHMD **no fueron visibles para el
PM**, y no por el candado: un bug del armado del packet omitía TODA ficha no VIGENTE que no fuera tenencia (el radar
mira solo VIGENTE y la sección de dossiers excluía a todo nombre con ficha). El candado les impedía comprarlas, pero
el PM ni siquiera sabía que existían ni podía pedir su refresco. Mismo caso: NRG, SYM, LMND, BELFB. Bug corregido
(sección nueva "FICHAS NO COMPRABLES HOY", con el motivo de cada bloqueo). **La decisión del PM de abajo se tomó con
ese packet incompleto.**

**Qué más había en el packet del PM (NO son deeps de esta tanda):** el PM decidió sobre las fichas VIGENTES
(ERO, HROW, ICHR, MKSI, POWL) más las 3 tenencias. Fuera de los 6 de arriba, entraron:

| Ticker | Origen del análisis | Ficha | Zona | E[V]/precio · retorno (bear) | ¿Misma vara que el goteo? |
|---|---|---|---|---|---|
| ICHR | deep goteo-fiel tanda 1 (2026-12-18) | VIGENTE | MANTENER | 1.50x · 14.5% (−60%) | **Sí** — auditado en `auditoria_conjunto_4deeps_PM_2026-12-18.md` |
| MKSI | deep goteo-fiel tanda 1 (2026-12-18) | VIGENTE | MANTENER | 1.31x · 9.3% (−43%) | **Sí** — ídem |
| POWL | deep PAGO automático (`ciclo_diario` 2026-12-18, pedido por el PM) | VIGENTE | RECORTE | 0.97x · −1.0% (−73%) | **No** — ver abajo |

POWL NO se suma como par de la tanda: mismo system prompt e input del Turno 1, pero ejecución distinta. El Turno 1
es Opus con web_search topeado en 10 búsquedas, sin leer los filings completos. Es una sola pasada, la extracción
(Turno 2) la hace Sonnet, y no itera contra el Verificador. El goteo, en cambio, usa búsqueda y lectura sin tope de
10-K/10-Q/8-K, citas literales verificadas e itera con `--comparar` hasta validar. Se lista para que se sepa que
estaba en el packet. Memo del Turno 1 de POWL: `data/memos_turno1/POWL_2026-12-18_0f2b1fa0.md`.

**Auditor (independiente) — 1 objeción, severidad baja, el PM no reevaluó:**
> evento_proximo: Predicción falsable: la salida de ERO se hace en el punto de máxima incertidumbre sobre Tucumã, y
> el evento que resuelve esa incertidumbre cae probablemente dentro de los próximos 90 días. Tucumã está suspendida
> desde el 26-nov-2026 por un desborde de agua de contacto tras lluvias fuertes y una intervención del regulador
> ambiental. […] Si el reinicio ocurre en 1–2 trimestres, el EBITDA 2027 sube y el E[V] pasa a ser mayor que el
> precio. Si dura más de 6 meses, la venta queda validada. La venta no es irrazonable, pero el PM debería declarar
> el reinicio de Tucumã como un gatillo de recompra o falsador, en vez de cerrar sin catalizador. Limitación: la
> búsqueda quedó acotada por un límite de uso y no pude verificar el estado regulatorio posterior al 21-dic. Es
> predicción no verificada, no un veto.

(Nota: el falsador de la decisión de ERO YA declara la reanudación de Tucumã antes del 2027-03-31 como condición de
error de la venta; lo que falta es convertirlo en gatillo de RE-COMPRA, que el sistema hoy no tiene.)

## Decisión del PM con el packet COMPLETO (re-corrida solo-pm 2026-12-21, ~14:58Z) — la que vale

Tras corregir el bug del packet, se re-corrió el PM por el entrypoint estándar (`ops.correr_semana_v2 --solo-pm`).
Esta vez vio TODAS las fichas: las 5 VIGENTES (ERO, HROW, ICHR, MKSI, POWL) y las 8 NO COMPRABLES (IREN, SHMD,
HIMS, OSCR, NRG, SYM, LMND, BELFB), cada una con el motivo del bloqueo. Cartera de entrada: 100% caja (las ventas de
ERO/HIMS/OSCR de la corrida anterior ya estaban ejecutadas). Salida completa:
`data/goteo/2026-12-18/_pm_tanda2_rerun_packet_completo.txt`.

**1ª propuesta: COMPRAR ICHR 3% (conv 0,45), caja 97%.** "ICHR, a $30,69, es la única ficha admisible con E[V]/precio
de ~1,56x sobre el hurdle. […] MKSI está fuera de zona (+14% sobre el gatillo de $183) y rinde bajo el hurdle (~10%/a)
[…] HROW (1,9%) y ERO (0,8%) rinden bajo el hurdle con bears de −72%/−84%. POWL está sobrevaluada de verdad
(ret_esp −1,5%, E[V] $162 < precio). […] IREN y el resto de las no comprables quedan bloqueadas por conteo/puente
sin reconciliar → pido deep de IREN."

**Auditor (independiente, Sonnet) — 2 objeciones MEDIA → el PM reevaluó:**
- *verificacion_fallida:* "El PM abre ICHR (3%) con verificación PARCIAL (REVIEW) y con el control 'sin cargas de
  factor – fail-closed' disparado. La justificación no menciona ninguno de los dos y trata el E[V] $47,75 / ret ~16%
  como si fuera un dato firme. […] Si se abre, debe tratarse como opcionalidad sin derecho a crecer hasta resolver
  el REVIEW y clasificar el factor."
- *coherencia:* "Cambio de tesis sobre ICHR 'SIN dato nuevo: cambió de lectura'. El único fundamento nuevo es el
  precio […]. Doble vara: MKSI, también semicap en REVIEW, se descarta con 'el precio ya descuenta el upcycle',
  mientras ICHR […] se compra porque cayó. […] Una caída de precio no es una tesis."

**Decisión FINAL: NO operar, 100% caja (conv 0,55).** Razón (textual): "Acepto las dos objeciones del auditor y retiro
la compra de 3%. […] ICHR, la única en zona, cruzó el gatillo por un movimiento de precio de 7% sin dato nuevo, y con
el mid-cycle corregido rinde ~13%. Mantener la cartera actual (100% caja) es superior a la propuesta anterior, porque
la propuesta sumaba beta WFE en REVIEW con un exceso esperado sobre la caja nulo o negativo y un bear de −58%. Los
próximos disparadores concretos son los deeps de IREN, EXE y MOD, y los resultados del 4T26 de semicap (feb-2027),
con entrada a ICHR si GM ≥17% o precio ≤~$29, y a MKSI a ≤$183."
- ICHR — caja. Falsador: "No entrar es un error si ICHR reporta GM non-GAAP ≥17% en el 4T26 y en el 1T27 con FCF
  trimestral positivo sin emisión nueva, y la acción rinde >15% desde $30,69" (2027-06-30).
- MKSI — caja. Falsador: "…si MKSI rinde >15% en 12 meses desde $209,73 sin tocar $183" (2027-12-21).
- CAJA 100%. Falsador: "…si al 2027-03-31 la canasta benchmark sube >10% desde hoy Y alguna ficha que estaba
  disponible hoy (ICHR/MKSI) rindió >20% en ese lapso."
- Deeps pedidos (decisión final): IREN, EXE, ICHR, MOD (la 1ª propuesta además pidió CARR y MP). Fills: ninguno.

**Lectura:** con el packet completo el resultado de cartera no cambió (100% caja), pero el razonamiento sí: el PM
vio IREN/SHMD/etc. y pidió refrescar IREN en vez de ignorarla. El loop PM↔Auditor funcionó como se diseñó: el
Auditor cazó una compra "de precio" sin dato nuevo y una doble vara ICHR/MKSI, y el PM se bajó. Para las IAs: ¿el
retiro de ICHR es prudencia correcta o el Auditor está empujando al PM hacia la caja por default? (ICHR está en zona
COMPRA con E[V]/precio ~1,5x según su propia ficha.)

**IREN — el bloqueo era espurio (corregido después de esta corrida):** el PM pidió re-hacer el deep de IREN para
"reconciliar el conteo". Pero el deep de hoy ya había confirmado el conteo real en la fuente primaria: 424.357.381
acciones, portada del 10-Q de nov-26. El problema estaba en la capa de datos:
- companyfacts (SEC) solo trae el conteo del 10-Q de may-26 (357,4M), porque los filings posteriores lo reportan
  con un eje por clase de acción, que companyfacts no incluye;
- IREN emitió +50% de acciones por ATM desde entonces;
- el chequeo "market_cap/precio vs conteo" vio una brecha del 16% y marcó la ficha EN_REVISION.

Fix: un conteo XBRL de más de 135 días (superado por filings posteriores) deja de usarse como ancla. Se usa el feed,
que igual se contrasta contra market_cap/precio. **IREN pasa a VIGENTE / MANTENER**; ninguna otra ficha cambió de
estado. Además, un deep de menos de 7 días ya no se repite aunque se lo re-pida (solo el operador lo puede forzar),
y el packet ya no le sugiere al PM pedir un deep para resolver un bloqueo de DATOS.

**Cambios de sistema hechos hoy a raíz de esta tanda** (sin push todavía):
- Deeps pagos truncados (el `emitir_dossier` se cortaba a 16.384 tokens): streaming + piso de 64k + ticker y
  stop_reason en cada llamada registrada.
- El packet del PM ahora incluye TODA ficha: la sección "FICHAS NO COMPRABLES HOY" trae el motivo concreto de
  cada bloqueo.
- **Todos los deeps pasan a ser por goteo** (`deeps_via: goteo` en el IPS):
  - la cola de research la drena Claude Code en el plan flat, con el mismo método y el mismo Verificador;
  - el comité semanal encola en vez de analizar por la API.

## Preguntas para las IAs
1. ¿La calidad de los 6 memos es consistente con la de ICHR/MKSI/LMND/BELFB en arquetipos tan distintos? ¿Algún
   arquetipo (aseguradora, minera extranjera, infra de IA con capex sin financiar) rompe el método?
2. Probabilidades: 4 de 6 salieron 20/50/30 (o 20/45/35); HIMS e IREN 15/50/35 con argumento. ¿Es plantilla
   disfrazada? ¿El Verificador debería exigir la justificación de las probabilidades base/bear, no solo del bull?
3. ¿La venta de las 3 tenencias es una decisión RELATIVA inteligente o un sesgo sistemático a caja (100% caja con
   ICHR a 1% de su gatillo)? ¿El retorno de la caja "positivo sin cola" está bien comparado contra el hurdle?
4. ¿El ajuste R de IREN (caja restringida dentro de `fcf_cumulative`) es correcto? Si no, ¿IREN pasa a RECORTE?
5. De los bugs de pack (deuda faltante, `fcf` mal armado, dual-class, EX-99.1 como primaria, barrido de eventos),
   ¿cuáles cambian DECISIONES y hay que arreglar primero?
6. ERO y SHMD: con el Verificador sin contraste numérico, ¿qué nivel de confianza merecen? ¿Hace falta otra vara
   para extranjeras (p. ej. contraste contra el 6-K/20-F parseado)?
7. ¿Falta un gatillo de RE-COMPRA atado a un evento (Tucumã) para las salidas por incertidumbre temporal?

---
## MEMOS (Turno 1) de los 6 deeps

### HROW

# MEMO DE INVERSIÓN — HARROW (HROW) · deep fiel · 2026-12-18

**Frescura:** 10-Q 3T26 (period 2026-09-30, accn 0001628280-26-072325, LEÍDO: nota de deuda, TYRVAYA, liquidez,
concentración, risk factors), 8-K 2026-11-09 EX-99.1 + Carta a accionistas 3T26 (LEÍDOS), 10-K FY2025 (accn
0001493152-26-008562: revolver, covenant, Melt), EX-99.1 FY2025 (guía original 2026), 8-K 2026-11-16 (leído).
Consenso: solo snapshots viejos (mar-2026) → brecha, ver §3. Data pack 2026-12-18.

**Barrido de eventos materiales (cito o descarto):**
- **8-K 2026-11-09 (2.02/7.01/9.01) — MATERIAL, va al base.** Revenue 3T26 récord $99,3M (+39% a/a); guía de revenue
  FY26 **reafirmada $350–365M** (exige un 4T de **$136–151M, +37–52% secuencial**); **Adj EBITDA FY26 recortado a
  >$40M (4T >$33M) desde $80–100M**. La propia carta admite "reasonable scenarios" de cerrar "modestly below the low
  end" del rango de revenue.
- **8-K 2026-11-16 (7.01/9.01):** presentación corporativa (Reg FD), furnished. Sin emisión, deuda, M&A ni guía nueva
  en el 8-K. **Descartado** como evento (no leí el deck: brecha menor).
- **8-K 2026-08-10 (2.02/7.01/9.01):** resultados 2T26 (Adj EBITDA 2T −$1,2M, confirmado en el EX-99.1 del 3T) con
  la guía $80–100M todavía reafirmada → **SUPERADO** por el recorte de noviembre. Descartado como evento independiente.
- **Hechos del período (10-Q):** TYRVAYA cerrado el 1-oct-2026: **$30M cash de caja + hasta $70M de milestones**
  (ninguno probable en 2027 según la empresa); $50M de notas 8,625% adicionales en mar-2026 (ya en balance); acuerdo
  OSRX: $5M a cobrar en nov-2026. **Sin ATM ni emisión de acciones**: dilución 12m 1,34% = SBC.
- **Correcciones al data pack:** (1) `fcf` $43,0M es **FY2025**; el TTM es negativo (OCF TTM −$19,0M; FCF 9M26
  −$28,4M) → el `cash_runway_months=None` ("no quema caja") es ENGAÑOSO: en 2026 la empresa quema. (2) El EV del pack
  ($1.625M) usa la caja del 30-sep ($75,3M), ANTES de pagar $30M por TYRVAYA → EV pro forma ~$1.651M. (3) El pack
  mide EBITDA proxy GAAP (op income + D&A, récord $31,8M FY25); la empresa guía Adj EBITDA (suma SBC; FY25 $61,9M).
  Uso Adj EBITDA en los escenarios y modelo el SBC como dilución. (4) Puntos rancios irrelevantes: warrants 2014,
  recompras 2014–16, short-term investments 2024, debt_current 2019.

---

## 1. Negocio y posición

Specialty pharma oftálmica de EE.UU. que **compra/licencia productos YA aprobados y los empuja con su fuerza de
ventas** (roll-up comercial), más una farmacia de compounding (ImprimisRx) en declive. Revenue por franquicia (10-Q/
carta 3T26):

| Franquicia | 3T26 | 3T25 | 9M26 | 9M25 | Nota |
|---|---|---|---|---|---|
| VEVYE (ciclosporina, ojo seco; licencia Novaliq) | $39,7M | $22,6M | $90,0M | $62,8M | motor; TRx +83% a/a |
| IHEEZO (anestésico gel) | $25,3M | $21,9M | $42,8M | $45,5M | plano; QUELL Ph4 falló el primario |
| TRIESENCE (triamcinolona) | $10,7M | $3,7M | $20,1M | $4,9M | relanzamiento rinde |
| Otros branded (BYOOVIZ, Verkazia, Natacyn…) | $7,6M | ~$3,3M | $16,9M | ~$8,4M | BYOOVIZ "broad but shallow" |
| **Branded** | **$83,5M** | $51,5M | $170,3M | $121,6M | +62% a/a, 84% del total |
| Compounding (ImprimisRx) | $15,8M | $20,1M | $43,9M | $61,6M | −29% en 9M |
| **Total** | **$99,3M** | $71,6M | $214,2M | $183,2M | |

**Captura de valor:** Harrow NO es dueño de la mayor parte de la IP: VEVYE es licencia de Novaliq con regalía
low double-digit; BYOOVIZ/OPUVIZ son de Samsung Bioepis; TYRVAYA vino de Viatris. Captura el **margen de
comercialización** (GM 71–75%), no la renta del inventor. Ventaja real: canal oftálmico (ojo seco, retina,
cirugía) con portafolio ancho, farmacia de especialidad propia (HarrowRx, nov-2026) y programa de acceso (HAFA).
**Contrafáctico/poder de negociación:** lo tienen los payers (gross-to-net: el miss del 1S fue el GTN de VEVYE) y
los licenciantes — la disputa con el licenciante de VEVYE por TYRVAYA lo demuestra (§6). **Reinversión:** R&D 3T
$10,3M (vs $3,3M), milestones capitalizados $18M en 9M, M&A (TYRVAYA, Melt).

**Qué paga el mercado sobre normalizado:** normalizando a la escala ACTUAL (FY26E $345M × margen Adj EBITDA récord
22,7% de FY2025) = **$78M** × 10x = EV $780M − deuda neta $224,7M = equity ~$555M → **~$14,8/acción**. El precio
$37,32 es ~2,5x eso: **~60% del precio es crecimiento futuro**, no el negocio de hoy.

## 2. Funding y calidad financiera (POR FLUJO + disponibilidad real)

- **9M26: OCF −$27,4M (vs +$35,5M en 9M25); capex $1,1M → FCF −$28,4M.** Inversión −$19,1M (milestones
  capitalizados $18M: Santen $7M, Samsung $4M, VEVYE $7M). Financiación +$48,9M (add-on de notas, $48,4M netos).
  **La caja (dic-25 $72,9M → sep-26 $75,3M) quedó plana SOLO por la deuda nueva.**
- **La quema es sobre todo capital de trabajo:** cuentas por cobrar +$39,0M (AR $110,9M → **$155,3M** = ~141 días de
  ventas del 3T vs ~114 al 4T25). **Customer C** (sin ventas en 2025) = **33% del revenue branded del 3T y 49% del
  AR**. Si el AR cobra en el 4T, el OCF rebota; si no, es calidad de revenue (§6).
- **Después del 30-sep:** −$30M TYRVAYA (1-oct, con caja) + $5M OSRX (nov) → **caja pro forma ~$50M** antes del flujo
  operativo del 4T.
- **Deuda:** **$300M de notas 8,625% con vencimiento sep-2030**, tasa fija, sin amortización hasta 2030; cupón cash
  **~$25,9M/año**. Equity contable $28,8M. Cobertura Adj EBITDA 2026E/interés ~1,5x.
- **Fuentes REALMENTE disponibles:** revolver Fifth Third **$40M sin usar** (+$20M no comprometido), SOFR+1,25–1,75%,
  vence sep-2030 (o 91 días antes de las notas), **covenant FCCR ≥ 1,10x medido MENSUAL**. No leí la definición exacta
  del FCCR (está en el exhibit del credit agreement): con Adj EBITDA TTM ~$31,5M contra un cupón de ~$25,9M, un FCCR
  típico estaría cerca de ~1,2x → **el revolver puede NO estar disponible justo en el valle**; es capacidad TEÓRICA.
  No hay ATM/shelf ejecutado.
- **Obligaciones contingentes:** **Melt: $87,2M en efectivo al aprobarse MELT-300** (G-MELT es el candidato de Melt
  — lo identifico por descripción, sublingual no-opioide para sedación en cirugía; el 10-K usa "MELT-300"), más ~1,112M
  acciones al obtener J-code y hasta ~$260M por hitos de ventas. Con la NDA antes de fin de 2026, la decisión de la
  FDA caería ~fin 2027/2028 (calendario estándar: INFERENCIA, no verificado). TYRVAYA: hasta $70M (empresa: ninguno
  probable en 2027).
- **Test de liquidez bajo estrés (cuantificado):** en el bear 2027 (Adj EBITDA ~$47M) − cupón $25,9M − capex/impuestos
  ~$3M − WC/milestones ~$10M → FCF ~+$9M: **no hay insolvencia en 2027–28** (las notas no amortizan). Los dos puntos de
  presión son (a) el pago de **$87,2M de Melt si la FDA aprueba** (buena noticia operativa, pero caja ~$50–70M + un
  revolver de $40M condicionado al FCCR no alcanzan holgado → probable add-on de notas o equity) y (b) el
  **refinanciamiento de $300M en 2030**: en el bear la deuda/Adj EBITDA ronda ~5x → cupón ~11% o emisión de acciones.

## 3. Valuación que exige el precio

- Precio $37,32. **−32% desde el máx 52s $54,85; +45% desde el mín 52s $25,76.** La caída (~−53% máx→mín) coincide con
  el miss del 1S (revenue $114,9M vs guía de 1S de $133–153M, por GTN de VEVYE) y con el recorte de Adj EBITDA del 9-nov.
  Un agregador (Benzinga) ubica un mínimo ~$26 a comienzos de noviembre; **las fechas exactas del máximo y del mínimo NO
  están verificadas.** El **rebote de +45% hasta diciembre no tiene un catalizador primario** que haya encontrado (el
  8-K del 16-nov es solo una presentación) → **brecha informativa**, bajo la convicción.
- Market cap $1.400,7M; deuda $300M; caja pro forma ~$50M → **EV pro forma ~$1.651M**.
- **Múltiplos:** EV/revenue TTM ($303,3M) **5,4x**; EV/2026E ($345M) 4,8x; EV/2027E base ($445M) 3,7x. **EV/Adj EBITDA
  TTM ($31,5M) ~52x**; 2026E (>$40M) ~40x; 2027E base ($76M) ~22x. **P/E: pérdida neta TTM −$28,5M → n/m**; en 2027 el
  base deja un resultado GAAP de ~$5M → P/E >200x. FCF yield TTM negativo (el 3,07% del pack es FY2025).
- **Qué exige el precio:** para rendir 15%/año a 5 años hacen falta **$75,1/acción** a fin de 2031 → equity ~$3.119M
  (41,55M acciones) → EV ~$3.133M → **Adj EBITDA 2031 de ~$313M a 10x o ~$261M a 12x**. Eso es, en la práctica, el
  BULL (revenue ~$860M con margen 32%), no el base.
- **Referencia externa:** guía de la empresa (FY26 $350–365M; Adj EBITDA >$40M) y consenso sell-side: el único que
  encontré es un snapshot de mar-2026 (stockanalysis/Finnhub: revenue 2027 promedio $554M, rango $464–630M; ~7
  analistas, "Strong Buy", PT promedio ~$60–71). **Es previo al recorte**: no tengo consenso fresco (brecha).

## 4. Escenarios — TABLAS por año × escenario (Adj EBITDA USD; horizonte FY2031 = 5 años)

**Horizonte 5 años**: es una specialty pharma de crecimiento en transición a la rentabilidad (lanzamientos VEVYE/
TRIESENCE/biosimilares/G-MELT maduran ~2030); a 3 años el terminal cortaría en plena rampa. Métrica: **Adj EBITDA
(definición de la empresa)**; el SBC (~$15M/año) entra como dilución ~1,5%/año. Punto de partida: deuda neta del 30-sep
$224,7M; el 4T26 (−$30M TYRVAYA, +$5M OSRX, OCF ~+$10M ≈ **−$15M**) está dentro del FCF acumulado. FCF = después de
cupón, impuestos, capex, capital de trabajo y milestones.

**BASE (p=0,50)** — la demanda convierte, pero el SG&A escala con cada lanzamiento; G-MELT aprobada (pago Melt 2028):

| FY | Revenue | Adj EBITDA (margen) | FCF | Deuda neta fin de año | Acciones |
|---|---|---|---|---|---|
| 2026E | $345M | $40M (11,6%) | 4T: −$15M | $240M | 37,6M |
| 2027 | $445M | $76M (17%) | +$16M | $224M | 38,1M |
| 2028 | $515M | $108M (21%) | −$34M (Melt $87,2M) | $258M | 39,8M (+1,11M J-code) |
| 2029 | $575M | $138M (24%) | +$67M | $191M | 40,4M |
| 2030 | $625M | $163M (26%) | +$84M (refi ~9%) | $107M | 41,0M |
| 2031 | $665M | **$180M (27%)** | +$93M | **$14M** | **41,55M** |

Revenue 2027 por franquicia: VEVYE $190M · IHEEZO $82M · TRIESENCE $45M · TYRVAYA $32M · BYOOVIZ+OPUVIZ $30M · otros
branded $16M · compounding $50M. CAGR de revenue 2026→2031 **14,0%**. FCF acumulado (con 4T26) **+$211M**. Salida
**10x** → EV $1.800M − $14M = equity $1.786M / 41,55M → **~$43,0/acción**.

**BULL (p=0,20)** — VEVYE con cobertura amplia y mejor precio neto, OPUVIZ grande, G-MELT exitosa:

| FY | Revenue | Adj EBITDA (margen) | FCF | Deuda neta |
|---|---|---|---|---|
| 2027 | $480M | $96M (20%) | +$31M | $209M |
| 2028 | $590M | $148M (25%) | −$17M (Melt + hito TYRVAYA) | $226M |
| 2029 | $690M | $193M (28%) | +$89M | $137M |
| 2030 | $780M | $234M (30%) | +$120M | $17M |
| 2031 | $860M | **$275M (32%)** | +$161M | **−$144M (caja neta)** |

CAGR de revenue **20,0%**. FCF acumulado **+$369M**. Salida **12x** (todavía crece ~10% en 2031 con 32% de margen) →
EV $3.300M + $144M = $3.444M / 41,55M → **~$82,9/acción**. Ancla: **gr_sales_20_5y (~12%)**; pongo P=0,20 (1,7x la
tasa base, debajo de 2x) por el historial propio de crecimiento (revenue FY2020 $49M → FY2025 $272M, en buena parte por
M&A) y lanzamientos ya aprobados — juicio, confianza media-baja.

**BEAR (p=0,30)** — la tesis FALLA: la disputa con el licenciante de VEVYE fuerza desinvertir TYRVAYA o peores
términos; el GTN de VEVYE no mejora; biosimilares flojos; G-MELT con CRL/atraso (sin pago a Melt); compounding sigue
cayendo; IHEEZO plano:

| FY | Revenue | Adj EBITDA (margen) | FCF | Deuda neta |
|---|---|---|---|---|
| 2027 | $395M | $47M (12%) | +$9M | $231M |
| 2028 | $410M | $49M (12%) | +$12M | $219M |
| 2029 | $420M | $55M (13%) | +$15M | $204M |
| 2030 | $425M | $57M (13,5%) | +$10M (refi a ~11%) | $194M |
| 2031 | $430M | **$60M (14%)** | +$12M | **$182M** |

**Anclado al PISO REAL:** el peor margen Adj EBITDA conocido es el de 2026 (~11,6%, con la estructura de costos de
hoy; FY2024 fue ~20%, FY2025 22,7%; los años GAAP más flojos —EBITDA proxy $1M en FY2023, $10M en FY2024— fueron a
1/3 de la escala). UNA sola penalidad: margen de piso con múltiplo NORMALIZADO **10x** (el mismo del base). FCF
acumulado **+$43M**; acciones 40,4M (SBC, sin J-code). EV $600M − $182M = $418M → **~$10,35/acción (−72%)**.
**Cruce con la PEOR valuación real:** al mínimo de 52s ($25,76, nov-2026) el EV era ~$1.192M; con las métricas TTM de
ESA fecha (4T25+9M26: revenue $303,3M, Adj EBITDA $31,5M) = **~3,9x ventas / ~38x Adj EBITDA**. Mi bear implica 1,4x
ventas y 10x: más bajo que el peor real. Lo sostengo porque ese mínimo todavía descontaba crecimiento (guía 2026
reafirmada, consenso 2027 >$460M) y el bear es "el crecimiento se detiene" (+4,5%/año, 14% de margen); el comparable de
specialty pharma de bajo crecimiento, **ANIP**, cotiza ~1,7x EV/ventas y ~6x EV/EBITDA trailing (multiples.vc,
5-dic-2026; agregador, no verificado) con márgenes ~35% → 1,4x/10x no castiga de más contra el comparable.
Sensibilidad: bear con margen 20% ($86M) → **~$16,8/acción**.

**Comparables y múltiplo:** ANIP (diversificada, Cortrophin + oftalmología ILUVIEN; ~6x EV/EBITDA trailing, guía 2026
Adj EBITDA $290–300M) es el piso; Tarsus (XDEMVY, ojo, ~$700M de ventas 2026 y todavía sin ganancia) cotiza por ventas,
no por EBITDA — no ancla un terminal maduro. 10x Adj EBITDA para el base 2031 (crecimiento ~6%, margen 27%) está por
ENCIMA de ANIP y es juicio; 12x en el bull por mayor crecimiento/margen.

**Reconciliación métrica obligatoria ↔ escenarios:** la métrica del arquetipo (compounder) es el **g sostenible de
ventas a 5 años, rango 8–20% (centro 14% = el base)** → valor ~$43,0 vs **E[V] $41,2 → −4%** (dentro de ±20%). PERO
la normalización a la escala de hoy da ~$14,8: el terminal del base ($180M) es **2,9x el récord real de Adj EBITDA
($61,9M, FY2025)** → es EXPANSIÓN, no normalización. Descomposición del uplift de +$118M: **escala** al margen récord
22,7% × (+$393M de revenue) = +$89M (VEVYE con cobertura/precio neto, TYRVAYA comprada ~+$32M de revenue,
biosimilares, G-MELT desde 2028, TRIESENCE) + **apalancamiento operativo** (+4,3pp de margen × $665M) = +$29M. Hay
evidencia de demanda (TRx de VEVYE +83%, cobertura 10M+ vidas desde 1-ene-2027, TYRVAYA >$30M en 2027 según la
empresa), pero depende de lanzamientos y de que el SG&A deje de escalar 1:1 → **baja la convicción**.

## 4bis. Retorno — LAS DOS métricas (+ sensibilidad)

- **E[V] = 0,20·$82,9 + 0,50·$43,0 + 0,30·$10,35 = ~$41,2/acción.** E[V]/precio 1,10x → **CAGR del valor esperado
  ~2,0%/año** a 5 años.
- **Promedio ponderado de los CAGR por escenario: ~−1,9%/año** (bull +17,3%, base +2,9%, bear −22,6%).
- **Ambas quedan muy por DEBAJO del hurdle 15% (satélite) y del mínimo absoluto 8%.** Pérdida permanente del bear:
  **−72%** (apalancamiento: $300M de notas contra un EV de piso de ~$600M).
- **Sensibilidad:** base a 12x → E[V] $45,5 (4,0%/año); base a 14x → $49,9 (6,0%); bear benigno ($86M) → $43,1 (2,9%);
  probabilidades 25/50/25 → $44,8 (3,7%). **Ninguna variante razonable llega al 8%**: para el 15% hace falta que el bull
  sea el caso central.

## 5. Futuro / invertibilidad

Arquetipo: **compounder en construcción** — specialty pharma de crecimiento, apalancada, que vuelve a la rentabilidad
después de un año de inversión (2026). **Primera inflexión de valor ≤24m:** (1) FY2026 (10-K ~mar-2027): ¿4T ≥ $136M y
Adj EBITDA 4T > $33M? ¿cobra el AR?; (2) VEVYE con la cobertura nueva desde 1-ene-2027 → precio neto por receta; (3)
**validación de un TERCERO: la FDA** (aceptación de la NDA de G-MELT ~1T27; decisión ~fin 2027/2028); (4) resolución con
el licenciante de VEVYE. **Financiación:** las inflexiones comerciales se financian con caja + operación; el pago de
$87,2M a Melt NO tiene financiación comprometida. **Tracción:** branded +62% a/a, TRx de VEVYE +83%, revenue récord.
**Test de atraso** ("todo sale bien pero 2 años tarde"): Adj EBITDA 2027–28 ~$45–55M → FCF ~0 con el cupón de $25,9M;
el pago de Melt y el refinanciamiento de 2030 con deuda ~5x EBITDA se hacen con deuda cara o emisión → valor 2031 ~$30
(el EBITDA del base 2029, $138M, × 10x con deuda neta ~$150M). No hay quiebra (las notas no amortizan antes de 2030), el
costo es dilución/interés. **Supuesto crítico que tumba la tesis:** que el crecimiento del revenue se convierta en
margen operativo (que el SG&A, $53M en el 3T, deje de crecer al ritmo del revenue) y que la licencia de VEVYE no se
degrade por la compra de TYRVAYA.

## 6. Riesgos / red flags

- **Disputa con el licenciante de VEVYE (alta):** la licencia le prohíbe comercializar otros productos de ojo seco con
  receta en EE.UU./Canadá; no hay consentimiento para TYRVAYA y si hubiera incumplimiento material no subsanado, el
  licenciante podría buscar TERMINAR la licencia de VEVYE (~40% del revenue branded). Desenlaces posibles: desinvertir
  TYRVAYA por menos de lo pagado (y seguir debiendo hasta $70M) o peores términos de VEVYE.
- **Credibilidad de la guía (alta):** miss "meaningful" del 1S y Adj EBITDA recortado >50% en 8 meses; el 4T exige
  +37–52% secuencial (histórico 4T vs 3T: +36% en 2024, +24% en 2025).
- **Apalancamiento (alta):** $300M al 8,625%, equity contable $28,8M, OCF TTM negativo, revolver condicionado a un FCCR
  mensual de 1,10x.
- **Calidad del revenue (media):** AR $155,3M (~141 días), Customer C nuevo = 33% del revenue branded y 49% del AR;
  GTN de VEVYE (canal cash-pay) ya pegó una vez.
- **Regulatorio (media):** comunicaciones abiertas con la FDA sobre los planes de compliance y calidad del outsourcing
  facility de New Jersey (compounding).
- **Ejecución de portafolio (media):** QUELL (IHEEZO) falló el primario de no inferioridad; BYOOVIZ arrancó por debajo de
  lo esperado; compounding −29%.
- **Contingentes de caja (media):** Melt $87,2M al aprobarse + hitos de ventas hasta ~$260M; TYRVAYA hasta $70M.
- **Brechas informativas:** rebote de +45% desde el mínimo sin catalizador primario; fechas del máximo/mínimo de 52s
  no verificadas; consenso fresco no disponible; definición del FCCR no leída; identidad de Customer C desconocida.

## 7. COMPROMISOS

- **Escenarios (FY2031, Adj EBITDA USD, EV/Adj EBITDA, horizonte 5 años los tres):**
  - bull: $275.000.000 × 12,0 · p=0,20 · ancla gr_sales_20_5y · FCF acum +$369M · sin emisión · dilución SBC+J-code
    10,7% → ~$82,9/acción
  - base: $180.000.000 × 10,0 · p=0,50 · FCF acum +$211M (incluye Melt $87,2M en 2028) · sin emisión · dilución 10,7%
    → ~$43,0/acción
  - bear: $60.000.000 × 10,0 · p=0,30 · FCF acum +$43M · sin emisión (refi 2030 a ~11%) · dilución SBC 7,7% →
    ~$10,35/acción (piso = margen 2026 ~12%, UNA penalidad)
  - Caja neta terminal del base: −$14M (deuda neta). Probabilidades: bull anclado a tasa base; base/bear = juicio
    propio, confianza media-baja (historial de guía fallida + disputa de licencia).
- **Falsador principal (DURO, vara económica, calibrado, NO disparado):** "operating income GAAP FY2027 (XBRL
  OperatingIncomeLoss, 10-K) < $10M" (base ~$32M, bull ~$51M, bear ~$5M; FY2025 real $30,5M). Vara: con menos de $10M
  de EBIT el negocio no cubre ni el 40% del cupón cash de ~$25,9M de las notas → la tesis de apalancamiento operativo
  queda refutada. Período objetivo FY2027; límite 2028-03-31. Consecuencia: SALIDA.
  - secundario (DURO): revenue FY2027 < $400M (base $445M; bear $395M; el mínimo del consenso de mar-2026 era $464M).
    Límite 2028-03-31. Consecuencia: RECORTE_50.
  - secundario (BLANDO, hito de tercero): el licenciante de VEVYE no acepta TYRVAYA y Harrow desinvierte TYRVAYA o
    acepta peores términos económicos de VEVYE, o la licencia se termina. Límite 2027-12-31. Revisión.
  - secundario (BLANDO, compuesto temporal): cuentas por cobrar > 1,7x el revenue del trimestre en DOS trimestres de 2027
    (hoy 1,56x; dic-25 1,24x) → el crecimiento no se cobra. Revisión.
- **Clasificación: SATÉLITE** (negocio operativo real con $345M de revenue y tracción; no binario; pero apalancado y
  con guía poco confiable). Hurdle 15%.
- **Arquetipo:** compounder (en construcción). Métrica obligatoria: **g sostenible de ventas a 5 años, rango 8–20%**
  (centro 14% = base). **g que exige el precio para el 15%: ~22%** (con margen 30% y 11x) → por encima del rango
  sostenible. Normalizado a escala actual: Adj EBITDA ~$78M (FY26E × margen récord 22,7%) → ~$14,8/acción.
- **Instrumentos:** notas senior 8,625% 2030, $300M (term_debt, ya en la deuda del balance); revolver $40M sin usar.
  Sin convertibles ni warrants materiales. ~1,112M acciones contingentes (J-code de MELT-300) dentro de la dilución.
- **Factores/drivers:** regulatorio_salud (payers/GTN, FDA, licencias, biosimilares) primario; costo_de_capital
  (refinanciamiento de $300M al 8,625% en 2030) secundario.
- **Variant perception:** el mercado (rebote de +45% sin catalizador; sell-side "Strong Buy" con consenso viejo de 2027 en
  ~$554M) trata el recorte de 2026 como un año de inversión y pricea la rampa de 2027. NO difiero en la demanda (VEVYE
  crece fuerte). Difiero en la CONVERSIÓN: (a) precio neto/GTN y un SG&A que escala con cada lanzamiento → el margen
  llega más tarde; (b) la caja: AR, milestones (Melt $87,2M) y el cupón del 8,625% se comen el FCF hasta 2028; (c) la
  disputa con el licenciante de VEVYE es un riesgo binario que el precio no descuenta; (d) a ~40x el Adj EBITDA 2026 y
  ~22x mi 2027E, el precio ya exige ~el bull. Se resuelve con el 10-K FY2026 / guía 2027 (mar-2027) y el FY2027.
- **Checkpoint 12m:** revenue FY2027 **$445M** (cierre 2027-12-31).
- **Convicción: 0,30** (negocio real que crece, pero el E[V] apenas supera el precio, la cola bear es gruesa por el
  apalancamiento, la guía falló dos veces en 2026 y las probabilidades del base/bear son juicio).
- **Zona esperada: RECORTE** (E[V] $41,2 → compra ≤ ~$20,5 = E[V]/1,15^5; recorte ≥ ~$28,0 = E[V]/1,08^5; precio $37,32 por
  encima del umbral de recorte: el retorno esperado ~2%/año no llega ni al mínimo de 8%).

---

### OSCR

# MEMO DE INVERSIÓN — OSCAR HEALTH (OSCR) · deep fiel (aseguradora ACA en su primer año de ganancia grande) · 2026-12-18

**Frescura:** 10-Q 3T26 (period 2026-09-30, accn 0001568651-26-000086, LEÍDO completo: resultados, nota 9 de deuda,
liquidez parent/subsidiarias, capital estatutario, flujo), 8-K/EX-99.1 3T26 (accn 0001568651-26-000082), 10-K FY2025
(accn 0001568651-26-000011, incluye Schedule I parent-only), 8-K de los convertibles 2030 (accn 0001193125-25-207417,
capped call), 8-K del Investor Day (16-sep-2026), 8-K 7.01 del 1-dic-2026 y 8-K 5.02 del 16-nov-2026. Prensa y
transcripts ≤45 días: call 3T26 (5-nov), Piper Sandler (1-dic), Healthcare Dive (15-dic) sobre la inscripción ACA 2027.
Data pack 2026-12-18; fuentes web leídas hasta el 2026-12-20. Evidencia central con <50 días: no aplica el castigo
por frescura.

**Arquetipo distinto (como LMND): aseguradora.** La caja consolidada NO es del accionista y el flujo operativo NO es
owner-FCF. Valúo con un "EV de aseguradora" = market cap + deuda del holding − caja libre del holding (el float
regulado queda afuera, es pasivo operativo) y P/E sobre ganancia con impuestos normalizados.

**Barrido de eventos materiales (cito o descarto cada uno):**
- **8-K 2026-11-05 (2.02/9.01) — CITADO, central.** Resultados 3T26 + suba de guía FY2026 por tercera vez: ingresos
  $19,0-19,3B, MLR 80,5-81,5%, SG&A 15,1-15,6%, **ganancia operativa $850-950M** (antes $600-800M). La guía implica
  un **4T26 con pérdida operativa de −$321M a −$421M** (estacional: 9M = $1.270,7M).
- **8-K 2026-12-01 (7.01) — CITADO.** Fireside en Piper Sandler; **reafirma la guía FY2026**. Sin números nuevos en el
  8-K; en la charla (transcript de terceros) el management dijo apuntar a **>5% de margen operativo en 2027** y cerrar
  2026 con **~2,5M de miembros** tras las bajas por integridad de programa.
- **8-K 2026-11-16 (5.02) — CITADO, no financiero.** Tres directores nuevos (T. Cohen ex-CPO LinkedIn, E. Larsen
  TowerBrook, R. Taneja Visa); el directorio pasa de 8 a 11. Larsen es senior advisor de Thrive Capital, el accionista
  mayoritario (compañía controlada, dual-class): "independiente" con vínculo al controlante. Gobernanza, no tesis.
- **8-K 2026-08-06 (2.02) — DESCARTADO:** resultados 2T26, superados por el 10-Q 3T26.
- **Subsecuente en el 10-Q (4-nov-2026):** aviso de **redención de los $35M de notas 2031 el 31-dic-2026**
  (convierten a $8,32 → hasta **4.206.023 acciones**, liquidación física). Dilución chica y cierta.
- **10b5-1 del CFO** (desde 16-nov-2026): ejercicio y venta de hasta 500.000 + 500.000 acciones Clase A.
- **Recompras / emisión de acciones / deuda nueva / M&A:** ninguna desde el 10-Q. Revolver de $475M sin girar.

**CORRECCIONES DE DATOS DEL PACK (críticas para una aseguradora):**
- **Acciones:** el pack trae 275,51M = solo Clase A (portada al 31-oct-2026). Total = **275,510M A + 35,176M B =
  310,686M**; el market cap del pack ($7.897,6M) ya usa ese total. Diluidas ponderadas 3T26: **346,457M** (incluye
  16,4M de opciones/RSU en el dinero y 20,7M de los convertibles por if-converted).
- **"FCF" $1.094,9M y fcf_yield 13,9%: FALSOS como owner-FCF.** Es el flujo operativo FY2025, año con **pérdida
  operativa de −$396,4M**: la caja vino del float (suba de payables a CMS por ajuste de riesgo + reservas). Igual en
  2026: OCF 9M **$3.510,7M** contra ganancia neta 9M **$1.208,2M**; la diferencia es **+$1.896,0M de payables a CMS
  y +$468,7M de reservas de siniestros** (plata que se le debe a CMS y a prestadores). "cash_used_ops_ttm" $4,18B
  también es float, con el signo/etiqueta confusa ("used" siendo generación).
- **Liquidez $7.488,6M / deuda neta −$7.056,2M / EV $841M / EV/ventas 0,07x: SIN SENTIDO para una aseguradora.** Las
  subsidiarias reguladas tienen **$8,6B** de caja+inversiones; el holding (Parent + no reguladas) solo **$359,9M**
  (vs $414,2M en dic-25). Esa caja respalda **$4.626,1M de payables a CMS + $1.924,1M de reservas** y el capital
  estatutario. La única "caja libre" es la del holding + la parte distribuible del capital excedente.
- **long_term_investments $1.815M** es de feb-2025 (rancio; hoy $1.441,9M); **contract_liability** ($0,6M, 2023) y
  **warrants** (1,2M, 2022) son tags viejos e irrelevantes. Los instrumentos materiales son los **convertibles**.
- **dilucion_12m_pct = None:** con el 10-Q se calcula: acciones básicas ponderadas **309,339M (3T26) vs 259,273M
  (3T25) = +19,3%**, por el canje de $250M de notas 2031 de Dragoneer (nov-dic 2025, $283,3M convertidos según el
  Schedule I) + ejercicio de opciones (13,3M acciones Clase A emitidas por planes de equity en 9M26).
- **revenue_growth_yoy 27,5%** es FY2025; 2026 crece **~+64%** (guía $19,15B mid vs $11,70B).
- **Impuestos:** 9M26 pagó **$49,0M sobre $1.257,2M antes de impuestos (3,9%)** porque tiene NOLs federales de
  **$2,6B** (estatales $1,4B) con valuation allowance total a dic-25. La ganancia 2026 está casi libre de impuestos;
  la normalizada no.

---

## 1. Negocio y posición

Oscar es la aseguradora "pure play" más grande del mercado individual ACA: vende planes en los exchanges federal y
estatales, cobra una prima fija por miembro (en su mayoría subsidiada por APTC federales) y gana el spread entre prima
(neta del ajuste de riesgo) y siniestros + gastos, más la renta del float invertido. **2,69M miembros efectuados al
30-sep-2026 (+27% a/a)** [10-Q 3T26], récord de **~3,4M** tras la inscripción 2026 [EX-99.1 FY25, feb-2026] y
**~2,5M esperados al cierre de 2026** [management, call 3T26]. Sobre un mercado individual que cayó de 25,2M a 20,0M
de inscriptos entre sep-25 y sep-26 [KFF vía Healthcare Dive, 15-dic-2026], Oscar tiene ~13-15% del mercado
(estimación propia, vigencia no comprobada).

**Dónde se captura el valor y por qué Oscar.** El producto ACA es regulado y comoditizado (beneficios esenciales fijos,
rating limitado a edad/tabaco, precio aprobado por el estado, **MLR mínimo regulatorio de 80%** en el individual —
82% en NY — con rebates si no se cumple [10-K FY25]). La captura viene de (a) **precio y red** (Oscar suele tener el
plan más barato en sus condados: el 10-K cuenta que en Georgia tenía "the next-lowest priced plans"), (b) **costo
administrativo**: SG&A/ingresos **19,1% (2024) → 17,5% (2025) → 14,4% (9M26)** [10-K, 10-Q], ~470pb de
apalancamiento fijo y tecnología (canal propio, EDE Lucie, CHOICE/ICHRA), y (c) **disciplina de pricing**: MLR 9M26
**78,1% vs 84,8%** en 9M25. La ventaja de costo es real pero **replicable** por Centene (Ambetter, el mayor jugador
ACA) o UnitedHealth/Elevance cuando vuelven: el poder de precio lo tienen el regulador (techo de MLR) y CMS (ajuste
de riesgo de suma cero).

**Respuesta de la oferta.** Hoy la oferta se retira (CVS/Aetna salió en 2026, Cigna se repliega en 2027 [Piper
Sandler, 1-dic]) y Oscar amplió 24% su huella (713 condados, ~10M de consumidores en 21 estados, entrada a Carolina
del Sur [call 3T26]). Es exactamente el patrón del ciclo ACA: tras las pérdidas de 2016-17 los incumbentes salieron,
los que quedaron subieron precios y ganaron márgenes récord en 2018-19, y la oferta volvió. **El contrafáctico de la
narrativa "Oscar líder del individual":** el mercado se achica (eAPTC vencidos, verificación de ingresos/ID proofing,
CBO espera −3,1M en 2027) → la morbilidad del pool sube (se van primero los sanos de prima $0) → el ajuste de riesgo
y el MLR se mueven contra el que más creció. Es lo que pasó en 2025 (MLR 87,4%, pérdida operativa −$396M, por
"ACA average market risk scores ... significantly higher than the overall market expectation" [10-K FY25]).

**Qué paga el mercado sobre normalizado.** A $25,42 el mercado paga ~9,9x P/E 2026E (consenso EPS 2026 $2,57) y
~3,6x libro, es decir, trata el margen de 2026 (4,7%) como aproximadamente normal. La serie propia dice otra cosa:
margen operativo FY2019-25 −53%, −87%, −30%, −15%, −4%, **+0,6%**, −3,4%; el promedio de la era "a escala"
(2023-2026E) es **~0%**. 2026 es el **primer año de ganancia material** de la historia.

**Reinversión.** El crecimiento consume capital regulado (~5% de la prima como mínimo RBC con el reaseguro actual,
~7% con colchón); el holding tuvo que **aportar $760,5M** a las subsidiarias en 9M26 (incluidos $500M para la nueva
HMO de Florida) y recibió $500M de distribuciones. La reinversión rinde mientras el margen se sostenga; no hay
historia de ROIC incremental a través del ciclo.

## 2. Funding y calidad financiera (POR FLUJO, a nivel HOLDING)

- **Owner earnings ≠ OCF.** Ganancia neta 9M26 $1.208,2M (con impuestos ~4% por NOLs); el 4T26 restará ~$0,3-0,4B
  (pérdida estacional guiada). La ganancia FY2026 ronda **~$0,84B** (estimación propia; EPS diluido ~$2,5). El OCF
  de $3,51B incluye $2,36B de float que se paga en 2027 (el ajuste de riesgo del año se liquida a CMS a mitad del año
  siguiente). Capex chico ($31,9M en 9M26).
- **La caja está atrapada en las subsidiarias.** Capital estatutario combinado **~$2,3B** (vs $1,0B dic-25), con
  **~$1,4B de exceso** sobre el mínimo RBC al 30-sep-2026 [10-Q]. Holding: **$359,9M**. Sin el reaseguro cuota-parte
  (cede ~50% de las primas, contabilizado como depósito) las subsidiarias necesitarían **$1,2B más de capital**
  [10-Q] → dependencia del reaseguro. Dividendos a la matriz requieren excedente estatutario y a veces aprobación
  regulatoria; en FY2025 la matriz recibió solo $25,0M [10-K, Schedule I].
- **Caja libre distribuible hoy (mi estimación):** exceso $1,4B − pérdida 4T26 ~$0,37B = ~$1,03B; dejo un colchón de
  ~50% del mínimo (~$0,45B) → **~$0,55B distribuible**; + holding $359,9M − deuda $432,4M (valor libros) =
  **caja libre neta del holding D₀ ≈ +$477,5M**. Este es el número que uso en el puente, NO los −$7.056M del pack.
- **Deuda y liquidez disponible:** notas convertibles 2030 **$410M al 2,25%** (vencen 1-sep-2030) y 2031 $35M (se
  redimen/convierten el 31-dic-2026); **revolver de $475M sin girar** (SOFR+4,50%, vence 6-feb-2029, con covenants
  financieros sobre Total Net Leverage Ratio [10-Q nota 9]). No hay ATM ni shelf en uso.
- **Test de atraso (cuantificado):** si 2027-28 repiten años malos (−$0,35B y −$0,51B operativos, como 2025), se
  consumen ~$0,86B de los ~$1,03B de exceso: las subsidiarias quedan apenas sobre el mínimo, sin emisión forzada
  **siempre que el reaseguro cuota-parte siga** (si los reaseguradores se retiran, aparece una necesidad de hasta
  $1,2B → emisión). El revolver es capacidad TEÓRICA: con EBITDA negativo el covenant de apalancamiento probablemente
  no permite girarlo, y vence antes que las notas 2030. Capacidad de cobertura, no supervivencia garantizada.

## 3. Valuación que exige el precio

- **Precio $25,42** (pack; cierre 18-dic $25,09). **−34% desde el máximo de $38,50** (intradía del 5-nov-2026, día del
  3T26; ese día cerró $33,18) y **+138% desde el mínimo de $10,69** (intradía 30-mar-2026).
- **Movimientos >30% en 6 meses, explicados:** (a) mar→nov +190%: cuatro subas de guía de ganancia operativa en el
  año ($250-450M en feb → $500-700M → $600-800M en el Investor Day del 16-sep → $850-950M en nov) y MLR −640pb;
  (b) nov→dic −41% de máximo a mínimo ($38,50 → $22,78 el 15-dic): reversión el mismo día del 3T (el beat dependió de
  **$250M de true-up de ajuste de riesgo**, en parte del 1S), downgrade del 6-nov (−8,8%), propuesta de CMS de una
  regla antifraude amplia para Marketplace (18-nov, −7,6% [Quiver, nota con IA]), inicio de ventas del CFO, y en
  diciembre **señales de caída de la inscripción 2027** (California −10% nuevos/−14% renovaciones al 5-dic, Maryland
  −13%, algunos estados −20%; CMS no publicó su snapshot [Healthcare Dive, 15-dic]). La atribución día a día es
  parcialmente inferencia (fuentes secundarias).
- **Múltiplos:** market cap $7.897,6M (310,686M acc.). **EV de aseguradora = $7.897,6M + $432,4M − $359,9M =
  $7.970M.** EBITDA 2026E = op $900M (guía mid) + D&A ~$26M = **$926M → 8,6x**; EBITDA TTM ($937M op TTM del pack +
  $27,5M D&A = $964,5M) → **8,3x**. **P/E 2026E ~9,9x** (consenso $2,57); P/E TTM ~9,6x; P/E 2027 ~9,1x sobre un
  consenso de $2,78 (WallStreetZen, 15 analistas, página internamente inconsistente: vigencia no comprobada) y
  **~11,7x sobre MI base 2027** (EPS $2,17). **P/libro 3,55x** (libro $2.222,6M a sep-26; ~4,2x sobre el libro de
  cierre 2026 tras el 4T). Comparables [stockanalysis, 18-dic-2026]: **Centene** (el comparable directo en ACA)
  P/E fwd 11,8x, P/libro 1,39x, margen op. TTM 1,9%; **Molina** P/E fwd 26,5x (ganancia deprimida), P/libro 2,73x,
  margen 0,6%. Oscar cotiza con descuento en P/E y prima en P/libro porque su ROE 2026 (~50%) es un pico.
- **Qué descuenta el precio:** a ~8x EBITDA estable, $7,97B de EV piden **~$1,0B de EBITDA sostenido = ~4,8-5% de
  margen sobre ~$20B para siempre**, o sea, que 2026 sea el nivel normal. **Para rendir el hurdle de 15%/año a 5 años**
  hace falta ~**$51/acción en 2031** → equity ~$18B sobre ~355M acciones → con ~$3-4B de caja acumulada en el holding,
  EV operativo ~$14,5B → a 9x, **EBITDA 2031 ~$1,6B = ~5% de margen sobre ~$32B de ingresos**: es el plan del Investor
  Day (20%+ CAGR de ingresos 2026-29, margen 5-7%, EPS $4+ en 2029, según resúmenes de terceros) cumplido y sostenido.
  Tasa base: "expansión de margen operativo sostenida 5 años" ~20% [Mauboussin & Callahan].

## 4. Escenarios — TABLAS por año × escenario (EBITDA = op. income + D&A, USD; horizonte FY2031 = 5 años)

**Horizonte:** 5 años (arquetipo "aseguradora escalando que recién llega a rentabilidad"). **Métrica:** EBITDA
GAAP-reconciliable; múltiplo EV/EBITDA sobre el "EV de aseguradora" (EV operativo sin el float). Equivalencia: con
impuestos de 23% (los NOLs se agotan en 2028-29), **8,0x EBITDA ≈ 11x P/E** y **9,5x ≈ 13x P/E**. Capital retenido
para crecer = 7% del aumento de ingresos (mínimo RBC + colchón). FCF distribuible = op. income − intereses (~$10M/año)
− impuestos de caja − capital retenido. D = caja libre neta del holding acumulada (parte de D₀ = $477,5M).
Acciones = 310,686M × (1 + SBC) + 4,206M de las notas 2031.

**BASE (p=0,50)** — el mercado se achica en 2027 y la morbilidad sube; Oscar gana cuota pero el margen revierte
hacia mi mid-cycle (~2,5-3%) a medida que vuelve la competencia y opera el techo de MLR:
| FY | Ventas | Margen op. | Op. income | EBITDA | Imp. caja | Capital retenido | FCF distribuible | D acumulada | Acciones |
|----|--------|-----------|-----------|--------|-----------|------------------|------------------|-------------|----------|
| 2026E | $19,15B | 4,7% | $900M | $926M | ~$50M | — | — | $477,5M (post 4T) | 310,7M |
| 2027 | $19,5B | 4,0% | $780M | $810M | $23M | $24,5M | $722,5M | $1,20B | 319,7M |
| 2028 | $20,7B | 3,5% | $724,5M | $757M | $21M | $84M | $609,5M | $1,81B | 324,6M |
| 2029 | $22,0B | 3,0% | $660M | $695M | $90M | $91M | $469M | $2,28B | 329,5M |
| 2030 | $23,4B | 2,5% | $585M | $622M | $130M | $98M | $347M | $2,62B | 334,6M |
| 2031 | $24,9B | 3,0% | $747M | **$787M** | $167M | $105M | $465M | **$3,09B** | 339,7M |

FCF distribuible acumulado **$2.613M** (sin recompras ni dividendos: queda como caja del holding). Salida **8,0x**
(≈11,1x P/E sobre ganancia 2031 de ~$567M) → EV operativo $6.296M + D $3.090M + $35M de las notas 2031 convertidas =
equity $9.421M / 339,7M acciones (SBC 8%) → **$27,73/acción**. Las notas 2030 convierten (valor > $24,82) pero con el
capped call hasta $37,46 el canje es neutro en valor (principal por acciones a valor de mercado).

**BULL (p=0,20)** — Oscar se consolida como líder estructural del individual + CHOICE/ICHRA amplía el TAM; margen
sostenido en el piso del rango del Investor Day (por debajo del plan de la empresa, que pide 20%+ de CAGR):
| FY | Ventas | Margen op. | Op. income | EBITDA | Imp. caja | Capital retenido | FCF distribuible | D acumulada |
|----|--------|-----------|-----------|--------|-----------|------------------|------------------|-------------|
| 2027 | $20,5B | 5,0% | $1.025M | $1.055M | $31M | $94,5M | $889,5M | $1,37B |
| 2028 | $23,2B | 5,2% | $1.206M | $1.239M | $140M | $189M | $867M | $2,23B |
| 2029 | $26,2B | 5,2% | $1.362M | $1.397M | $311M | $210M | $831M | $3,07B |
| 2030 | $29,6B | 5,0% | $1.480M | $1.517M | $338M | $238M | $894M | $3,96B |
| 2031 | $33,0B | 5,0% | $1.650M | **$1.700M** | $377M | $238M | $1.025M | **$4,98B** |

FCF distribuible acumulado **$4.507M**. Salida **9,5x** (≈12,8x P/E; prima por crecimiento demostrado y menor
dependencia de un solo producto) → EV $16.150M + D $4.980M + $35M → con las notas 2030 por encima del cap (dilución
residual progresiva ~13M acciones netas, principal extinguido) y SBC 10% → ~359M acciones → **$60,11/acción**.
Ancla de probabilidad: tasa base "margin_expand_5y" (~20%) → p=0,20 (no la supero).

**BEAR (p=0,30)** — LA TESIS FALLA: el pool se achica y empeora, el ajuste de riesgo se da vuelta como en 2025 y Oscar
vuelve a su piso real: dos años de pérdidas con márgenes de los peores años efectivos (2023 −4,0%, 2025 −3,4%) y
terminal al margen de su único año rentable previo (2024: op. +0,6%, EBITDA 0,97% de ventas):
| FY | Ventas | Margen op. | Op. income | EBITDA | Capital liberado | FCF distribuible | D acumulada |
|----|--------|-----------|-----------|--------|------------------|------------------|-------------|
| 2027 | $17,5B | −2,0% | −$350M | −$320M | +$115,5M | −$244,5M | $0,23B |
| 2028 | $15,0B | −3,4% | −$510M | −$478M | +$175M | −$345M | −$0,11B |
| 2029 | $15,0B | −0,5% | −$75M | −$42M | $0 | −$85M | −$0,20B |
| 2030 | $15,5B | +0,6% | $93M | $128M | −$35M | +$48M | −$0,15B |
| 2031 | $16,0B | +0,75% | $120M | **$155M** | −$35M | +$75M | **−$0,07B** |

FCF distribuible acumulado **−$552M** (las pérdidas se absorben con el exceso de capital; sin emisión si el reaseguro
cuota-parte sigue). Las notas 2030 NO convierten y se **refinancian** a tasa más alta en 2030 (deuda nueva $410M /
repago $410M). UNA sola penalidad: métrica de piso con múltiplo NORMALIZADO **8,0x** → EV $1.240M − $75M = equity
$1.165M + $35M (las notas 2031 convierten igual el 31-dic-2026) = $1.200M / 333,5M acciones (SBC 6%) →
**$3,60/acción (−86%)**. Equivale a ~0,8x el libro terminal (~$1,4B) para una aseguradora con ROE ~5%.
**Cruce con la peor valuación real:** en el mínimo de 52 semanas (30-mar-2026, $10,69) con la métrica DE ESA FECHA
(TTM FY2025: ventas $11,70B, op. income −$396M, libro $978M, ~298M acciones) el mercado pagó **~3,3x libro y ~0,27x
ventas TTM**, pero con una guía 2026 de ganancia ($250-450M): era un piso de "recuperación descontada", no de tesis
fallida. Mi bear (0,8x libro, ~0,07x ventas) queda POR DEBAJO → riesgo de castigar de más; no verifiqué la valuación
del piso de 2022 (el antecedente de tesis fallida). Sensibilidad abajo.

**Reconciliación métrica obligatoria ↔ escenarios.** Mid-cycle (normalización propia): margen op. **2,5%** = promedio
de la era a escala (~0%) + ~250pb de mejora estructural de SG&A ya demostrada (sacando la parte que es solo
denominador por subas de tarifa). **A escala terminal** (ventas base 2031 $24,9B): EBITDA mid-cycle $662,5M × 8,0x
+ D $3.090M + $35M = $8.427M / 339,7M = **$24,80/acción** vs E[V] **$26,97** (+8,7%) y base $27,73 (+11,8%): dentro de
±20%; el base 2031 (3,0%) queda apenas por encima de mi mid-cycle (2,5%) por apalancamiento de SG&A continuo. **A
escala de hoy** (ventas ~$19,5B): EBITDA mid-cycle **~$500M** × 8x + D₀ $477,5M + $35M = $4.512M / ~330M acciones =
**~$13,7/acción**: el precio de hoy ($25,42) incorpora un margen muy por encima del mid-cycle. OJO: $500M SUPERA el
récord de la serie del pack (EBITDA FY2024 $89M) porque esa serie es de una empresa de la mitad de tamaño; en margen,
2,5% está entre el promedio (~0%) y el récord (4,8% de 2026E). Es expansión respecto de la historia, ganada solo por
la baja de SG&A (19,1% → 14,4%).

## 4bis. Retorno — LAS DOS métricas (+ sensibilidad)

- **E[V] = 0,20·$60,11 + 0,50·$27,73 + 0,30·$3,60 = $26,97/acción.** E[V]/precio = 1,061x → **CAGR del valor
  esperado ~1,2%/año** a 5 años.
- **Promedio ponderado de los CAGR por escenario: ~−5,1%/año** (bull +18,8%, base +1,8%, bear −32,4%).
- **Ambas MUY por debajo del hurdle 15% (satélite)** y del mínimo absoluto de 8%. Pérdida permanente del bear: **−86%**.
- **Probabilidades:** bull 0,20 anclada a "margin_expand_5y" (~20%); el ~80% complementario es reversión de margen,
  repartido en base (reversión parcial, 0,50) y bear (reversión al piso, 0,30) por **juicio propio, confianza
  media-baja**: Oscar perdió plata operativa en 6 de los 8 años 2019-2026E, el mercado ACA cambió de piso dos veces en 3 años y
  la inscripción 2027 viene en baja en los estados que reportan.
- **Sensibilidad (E[V] / CAGR):** base con margen terminal 4,0% (EBITDA $1.036M, FCF +$0,8B) → $31,06 / 4,1%;
  múltiplo base 10x → $29,27 / 2,9%; EBITDA del bear ×2 ($310M) → $28,08 / 2,0%; bear a 1,5x libro (~$6,5) → ~$27,9 /
  ~1,9%; todo favorable junto (base 4% y 10x, bear ×2) → $35,13 / 6,7%. **Ninguna combinación razonable llega al 15%**:
  hace falta que el plan de la empresa sea el caso CENTRAL, no el bull.
- **Gatillos equivalentes (T=5):** compra ≤ $13,41 (E[V]/1,15⁵) · recorte > $18,36 (E[V]/1,08⁵) · salida > $40,91
  (bull/1,08⁵). Precio $25,42 → zona RECORTE.

## 5. Futuro / invertibilidad

Arquetipo: **cíclica de suscripción con riesgo regulatorio** (ciclo de pricing ACA + política federal de subsidios).
Riesgo remanente: **escala** (¿crece sin romper el margen ni el capital?). Tracción 4/4 (ingreso recurrente en el
mercado de la tesis). No depende de un hito binario; la "inflexión" verificable en ≤6-8 meses es triple: (1) **guía
FY2027** con el 4T26 (~9-feb-2027) y membresía efectuada post-inscripción 2027 (10-Q 1T27, may-2027) — management
dice mercado "stable compared with year-end 2026" y tarifas **+14%** ("elevated trend", tendencia de costo médico
"high single digits" [call 3T26]); (2) el **Summary Report de ajuste de riesgo de CMS del año 2026** (~30-jun-2027):
el payable de ajuste de riesgo es **~17% de la prima directa** [10-Q], un error de 1pp de prima es ~$0,2B;
(3) el fallo de fondo en **Columbus II** (las reglas de verificación de ingresos y "1-year FTR" de la NBPP 2027 están
suspendidas desde el 16-jul-2026 [10-Q]). Financiamiento: autofinanciado (exceso de capital + holding + revolver).
**Supuesto crítico que tumba la tesis alcista:** que el margen 2026 (4,7%) sea estructural (SG&A + disciplina) y no el
pico del repricing posterior a 2025 (el 2026 se ayudó con **$237,4M de desarrollo favorable de reservas de años
previos** en 9M y el true-up de $250M de ajuste de riesgo del 3T). **Test de atraso:** si la mejora llega 2 años más
tarde (2027-28 flojos, base recién en 2029-31), el FCF distribuible acumulado cae ~$1,0B → valor base ~$24,8 (CAGR
~−0,5%), sin emisión salvo que se retire el reaseguro cuota-parte (necesidad de hasta $1,2B). Dependencia de política
pública: **alta** (APTC por ley; eAPTC vencidos a fin de 2025 — Bertolini: "not holding out a whole lot in 2027
toward 2028"; OBBBA y reglas de integridad de CMS; ajuste de riesgo administrado por CMS).

## 6. Riesgos / red flags

- **Calidad de la ganancia 2026:** true-up de ajuste de riesgo de $250M en el 3T (parte del 1S), $237M de reservas
  liberadas de años previos, impuestos ~4% por NOLs. La ganancia normalizada con impuestos es ~25-35% menor.
- **Ajuste de riesgo (estimación de suma cero, ~17% de la prima):** en 2025 se dio vuelta y causó la pérdida.
- **Contracción del mercado ACA:** −5,2M inscriptos en un año (KFF), CBO −3,1M en 2027, ID proofing desde el
  12-oct-2026, inscripción 2027 en baja en CA/MD; Oscar espera cerrar 2026 con ~2,5M vs 3,4M de pico.
- **Caja atrapada / dependencia del reaseguro:** holding $359,9M vs $8,6B en subsidiarias; cuota-parte ~50% de la
  prima; sin ella, +$1,2B de capital.
- **Dilución:** acciones básicas +19% a/a; 16,4M equivalentes en el dinero; notas 2031 → 4,2M acciones (dic-26);
  notas 2030 → 16,5M (cubiertas por capped call hasta $37,46); 10b5-1 del CFO hasta 1,0M.
- **Monolínea y controlada:** 100% individual ACA; Thrive mayoritario (dual-class).
- **Techo de margen:** MLR mínimo 80% (rebates) limita el upside del bull a ~5-7%.
- **Brechas:** atribución de la caída de nov-dic con fuentes secundarias; consenso 2027 sin fuente limpia; metas del
  Investor Day leídas en resúmenes de terceros (el 8-K del 16-sep solo trae la guía 2026). El 10-K FY2025 fecha "December
  15, 2026" la orden de Kaiser en Georgia (probable errata de 2025): no cambia nada.

## 7. COMPROMISOS

- **Escenarios (FY2031, 5 años, EBITDA USD, EV/EBITDA sobre EV de aseguradora; el float NO es caja):**
  - bull: **$1.700.000.000 × 9,5** · p=0,20 (ancla margin_expand_5y) · FCF distribuible acumulado +$4.507M · sin
    emisión · sin deuda nueva · SBC 10% · **$60,11/acción**.
  - base: **$787.000.000 × 8,0** · p=0,50 · FCF distribuible acumulado +$2.613M · sin emisión · sin deuda nueva ·
    SBC 8% · **$27,73/acción**.
  - bear: **$155.000.000 × 8,0** · p=0,30 · FCF distribuible acumulado −$552M · sin emisión (si sigue el reaseguro) ·
    refinanciación de las notas 2030 (deuda nueva $410M / repago $410M) · SBC 6% · **$3,60/acción**.
  - **Ajuste de caja para el puente del sistema:** el pack usa deuda neta −$7.056,2M (toda la liquidez consolidada).
    La caja libre neta correcta del holding es **+$477,5M** (deuda neta −$477,5M). Diferencia **$6.578,69M** de caja
    regulada/float que NO es del accionista → en el cash bridge la neutralizo restándola del FCF acumulado de cada
    escenario (fcf_cumulative = FCF distribuible − $6.578,69M: bull −$2.071,69M, base −$3.965,69M, bear −$7.130,69M).
- **Falsador principal (DURO, vara externa económica, calibrado, NO disparado al nacer):** "**operating_income_loss
  FY2027 < $300.000.000**" (margen < ~1,5%; mi base pide $780M, el bull $1.025M, la guía >5%). **periodo_objetivo =
  2027**: sin período se confirmaría HOY sobre FY2025 (−$396M). Fuente: 10-K FY2027 (XBRL OperatingIncomeLoss),
  límite **2028-03-15**. Consecuencia: SALIDA (la tesis de rentabilidad estructural queda descartada). Vara externa:
  guía del management (>5% de margen 2027) y margen de Centene.
  - secundario (BLANDO, compuesto): membresía efectuada al 31-mar-2027 < 2,2M **Y** MLR 1T27 > 80% → el mercado se
    achicó y empeoró a la vez (límite 2027-05-15, REVISION).
  - secundario (BLANDO): desarrollo desfavorable > $200M del ajuste de riesgo del año 2026 al recibir el Summary
    Report de CMS (~30-jun-2027; visible en el 10-Q 2T27) → la ganancia 2026 estaba sobreestimada (límite
    2027-08-15, RECORTE_50).
- **Clasificación: SATÉLITE** (negocio operativo real y autofinanciado, pero monolínea, cíclico, con dependencia de
  política federal y sin rentabilidad demostrada a través del ciclo). Hurdle 15%.
- **Arquetipo: cíclica.** Métrica obligatoria: **EV/EBITDA mid-cycle** (EV de aseguradora), rango **7-9x**; EBITDA
  mid-cycle **$500M** a la escala actual (2,5% de margen). Valor por acción a mitad de ciclo hoy: **$8,4-$17,9**
  (EBITDA $400M×7x con D₀ sin exceso distribuible ↔ $600M×9x con D₀ completo, ~330M acciones).
- **Instrumentos:** notas convertibles 2030 $410M, conversión $24,82 (40,2946 acc./$1.000), 16.520.786 acciones,
  capped call con cap **$37,46**, en deuda XBRL, liquidación a elección de la empresa; notas 2031 $35M, conversión
  $8,32, 4.206.023 acciones, en deuda XBRL, redención 31-dic-2026. Revolver $475M sin girar.
- **Factores/drivers:** regulatorio_salud (primario, 1,0: subsidios APTC, reglas de CMS, ajuste de riesgo);
  costo_de_capital (0,5: la renta del float, ~$320M/año ≈ un tercio de la ganancia operativa 2026; −100pb ≈ −$90M).
- **Variant perception:** el consenso y el management tratan 2026 como la nueva base (margen >5% en 2027, EPS 2027
  ~$2,8, plan 2029 de 5-7% y EPS $4+), y el precio (~9-10x P/E, 3,6x libro) lo convalida. NO difiero en que Oscar es
  el ganador relativo del repliegue de la oferta. Difiero en (a) la DURABILIDAD del margen: 2026 es el pico del
  repricing post-2025 (reservas liberadas + true-up de ajuste de riesgo + impuestos ~0), con un techo regulatorio de
  MLR y competencia que vuelve; (b) la MORBILIDAD 2027: un mercado 10-20% más chico por verificación/ID proofing deja
  un pool más enfermo; (c) la CAJA: el pack y los screeners ven $7,5B de caja neta, el accionista tiene ~$0,5B.
  Se resuelve con la guía FY2027 (feb-2027), la membresía 1T27 (may-2027) y el Summary Report de ajuste de riesgo
  (jun-2027).
- **Checkpoint 12m:** ingresos FY2027 **$19.500.000.000** (al 2027-12-31).
- **Convicción: 0,35** (datos primarios sólidos y frescos, pero la tesis depende de política federal, de una
  estimación de ajuste de riesgo opaca y de una inscripción 2027 que todavía no se publicó; serie rentable de 2 años).
- **Zona esperada: RECORTE** (E[V] $26,97 ≈ precio; CAGR esperado ~1,2% contra un hurdle de 15%; el precio ya
  incorpora el margen de 2026 como normal y la cola bear es gorda).

---

### ERO

# MEMO DE INVERSIÓN — ERO COPPER (ERO) · deep goteo-fiel · input 2026-12-18 (redactado 2026-12-21)

**Frescura.** Base primaria: 6-K del 3T26 (accn 0001628280-26-068971, presentado 2026-11-02: estados financieros
intermedios + MD&A + press release, período al 30-9-2026, LEÍDOS completos); 6-K del 27-11, 30-11 (Material Change
Report 51-102F3) y 1-12-2026 sobre Tucumã; 6-K del 5-2-2026 (guía 2026 + perspectiva a tres años); 6-K del 5-3-2026
(estados financieros, MD&A y press release FY2025); press releases anuales FY2021-FY2024 (6-K de marzo de cada año)
para la serie histórica. Contexto de mercado y de la interdicción en Pará: prensa de dic-2026 (The National,
NC News/Folha, Portal Canaã), stockanalysis (precios y consenso, 17/18-dic-2026). La evidencia central tiene ≤50 días.
No hay 6-K posterior al 1-12-2026 en EDGAR (solo un 13G/A del 7-12, sin contenido operativo).

**Barrido de eventos materiales (cito o descarto cada uno):**
- **6-K 2026-11-27 — SUSPENSIÓN TOTAL DE TUCUMÃ (MATERIAL, central).** Lluvias extremas (El Niño) desbordaron un sump
  de agua de contacto → dos derrames; SEMAS (Secretaría de Ambiente de Pará) midió pH anómalo, ordenó primero frenar
  la mina y después se detuvo todo (mina + planta). Multas de SEMAS ~US$2,9M (R$16,8M) y una municipal (São Félix do
  Xingu, mortandad de peces) ~US$1,9M (R$10,9M) que Ero disputa. Reanudación sujeta a revisión técnica y aprobación del
  plan de remediación. **Sin fecha.** Tucumã fue el 49,8% del cobre de 9M26 (26.383 t de 52.947 t).
- **6-K 2026-11-30 — Material Change Report (51-102F3).** Formaliza ante reguladores canadienses la misma suspensión
  (cambio material fechado 26-11-2026). Es el documento primario que uso para el hecho central.
- **6-K 2026-12-01 — Plan de remediación.** Ero iba a presentar el plan a SEMAS "on or before December 3rd"; Caraíba y
  Xavantina siguen operando según plan. Prensa local (Portal Canaã, 20-12) confirma la entrega el 3-12 y que **"A
  retomada da produção ainda não tem data."** Sigue parado al 20-12.
- **6-K 2026-11-02 — Resultados 3T26 (es el reporte periódico; ver abajo).** Récord: ingresos $348,0M, Adj. EBITDA
  $200,6M, OCF $191,2M; repagó $70M de la revolving; reafirmó 67,5-77,5 kt de cobre 2026; SUBIÓ la guía de C1
  consolidado a $2,25-2,45/lb (desde $2,15-2,35) y RECORTÓ el oro minado a 30-35 koz (desde 40-50 koz). Capex 2026
  $285-330M reafirmado.
- **6-K 2026-10-01** — solo anuncia la fecha de resultados del 3T. Descartado (sin contenido económico).
- **6-K 2026-09-24** — Reporte de Sostenibilidad 2025. Descartado como dato financiero (irónico a la luz de Tucumã,
  pero sin cifras que muevan la tesis).
- **6-K 2026-09-01** — anuncia el Capital Markets Day del 14-9-2026 en São Paulo. La presentación NO se presentó como
  6-K; el resumen de terceros (Quartr) da 2026-2028: Caraíba 35-50 kt, Tucumã 32,5-40 kt, Xavantina 40-60 koz, PFS de
  Furnas en 2027 y FID objetivo 2029. No verificado contra documento primario; consistente con la guía del 5-2-2026.
- **6-K 2026-08-05 — Resultados 2T26.** Superado por el 3T; único dato nuevo relevante: subió el capex 2026 a
  $285-330M (~$10M de línea eléctrica en Xavantina).
- **Emisiones / recompras / M&A / deuda nueva:** ninguna en 2026 más allá de ejercicio de opciones ($2,9M) y $6,1M de
  préstamos de equipos; la deuda BAJÓ ($607,1M → $467,5M). Descartadas.

**CONTRASTE DEL PACK CONTRA EL FILING (pack de 2ª clase: Yahoo quoteSummary, sin XBRL, NO point-in-time).** Varias
cifras del pack NO cuadran con su propia etiqueta:

| Métrica del pack | Valor pack | Etiqueta pack | Lo que dice el filing | Diagnóstico |
|---|---|---|---|---|
| revenue | $1.215,67M | "known_at 2025-12-31", FY | FY2025 = **$785,8M** (FS FY2025); TTM a 3T26 = 320,2 + 895,5 = **$1.215,7M** | Valor = **TTM a sep-2026**, mal fechado como FY2025 |
| revenue_fy_prev | $670,19M | FY previo | FY2024 = $470,3M; TTM a 3T25 = 122,5 + 465,7 = $588,2M | **No reconcilia con ningún período** → dato erróneo |
| revenue_growth_yoy | 81,4% | FY/FY | FY25/FY24 = +67,1%; TTM/TTM = +106,7% | Derivado de dos cifras incompatibles |
| operating_income_loss | $483,6M | FY2025 | FY2025 = $270,6M; TTM a 3T26 = 141,6 + 345,3 = $486,9M | ≈ TTM (−0,7%), mal fechado |
| gross_profit | $561,3M | FY2025 | TTM a 3T26 = 164,4 + 396,9 = $561,3M (FY2025 = $344,6M) | TTM exacto, mal fechado |
| liquidez | $114,053M | 2025-12-31 | Caja al **30-9-2026** = $114.053K (al 31-12-25 era $105,4M) | Valor correcto, fecha errónea; excluye $150M de revolving sin usar |
| long_term_debt | $488,23M | 2025-12-31 | Préstamos totales $467,5M (incl. corriente $18,0M) + arrendamientos $20,7M al 30-9-2026 | Es deuda TOTAL + leases a sep-26, no "LP" a dic-25 (a dic-25 los préstamos eran $607,1M) |
| deuda_neta / EV | $374,2M / $2.548,7M | — | Consistente con sep-26 incl. leases; la empresa reporta deuda neta sin leases $353,5M | OK en valor |
| shares_outstanding (XBRL) | 104.192.288 | 2026-03-30 | Es el conteo al 31-12-2025; al 2-11-2026 hay **104.419.206** (= Yahoo) | Stale |
| dilucion_12m_pct | 0,0% | ventana 2025-12-31→2025-12-31 | +0,2% en 2026; +0,6% en 12m a sep-26 (103,79M → 104,41M) | Ventana degenerada |
| fcf_yield / runway | None | "falta insumo" | FCF TTM (OCF − capex) ≈ $253,6M; tras intereses y leases ≈ $191,6M (8,8% s/ market cap) | El pack no tiene flujo de caja |
| "último filing periódico" | 2026-03-30 | 40-F | Para un emisor 40-F los trimestrales llegan como 6-K: el último periódico es el 6-K del **2026-11-02** | El pack trata el 3T26 como "evento" |

Ninguna cifra del pack se pudo contrastar contra XBRL (no hay companyfacts de los trimestres); todas las cifras
centrales de este memo salen de los estados financieros/MD&A del 6-K, no del pack.

---

## 1. Negocio y posición

Ero es un productor de cobre en concentrado (más oro como subproducto y en Xavantina) 100% en Brasil: **Caraíba**
(Bahía; minas subterráneas Pilar/Vermelhos + rajo Surubim; 35-40 kt guía 2026), **Tucumã** (Pará; rajo con planta de
filtrado de relaves; comercial desde jul-2025; 32,5-37,5 kt guía 2026, el activo de MENOR costo: C1 $2,12/lb en 3T26) y
**Xavantina** (oro subterráneo, Mato Grosso; con un stream de Royal Gold: 25% del oro a 40% del spot hasta 160 koz,
67.749 oz entregadas al 30-9-26). Opción de crecimiento: **Furnas** (Carajás, Pará; earn-in del 60% con Vale Base
Metals; PEA de mar-2026: VAN8 después de impuestos $2,0B y TIR 27% a cobre $4,60/lb y oro $3.300/oz, base 100%; PFS en
2027; incluye recursos inferidos).

**Captura de valor.** Un minero de cobre es tomador de precio: captura renta SOLO por posición en la curva de costos y
por volumen. Ero no tiene poder de precio (vende concentrado; TC/RC casi nulos hoy). La "ventaja" es geológica/
operativa y se está ERODANDO en Caraíba: la ley procesada cayó de 2,08% (2021) a 1,76% (2022), 1,49% (2023), 1,14%
(2024), 1,09% (2025) y **0,90% (9M26)**; el C1 de Caraíba pasó de $0,77/lb (2021, consolidado de entonces) a **$2,81/lb
en 9M26** (guía 2026 $2,55-2,75). Tucumã es la pieza de bajo costo que bajó el promedio (C1 consolidado 9M26 $2,43).
Sin Tucumã, Ero es un productor de ~37-40 kt de costo medio-alto con ~US$170M/año de capex de sostenimiento.

**Respuesta de la oferta / qué paga el mercado.** El cobre hizo récord de **$14.694/t en septiembre de 2026** y tocó
**$11.490,50/t el 15-12** (mínimo de un año; noviembre fue la peor caída mensual desde 2011, ligada al derrumbe de
tecnológicas, subas de tasas de la Fed y dólar fuerte) [The National, 15-dic-2026]. Hoy ~$11.866/t ≈ $5,38/lb. El
realizado de Ero fue $3,87 (2024), $4,46 (2025), $5,84 (9M26) y $6,21/lb (3T26). Los pares cotizan: **Hudbay (HBM)
EV/EBITDA TTM 6,3x** (margen EBITDA ~50%, diversificado Perú/Canadá/EE.UU.) y **Taseko (TGB) 9,9x** (margen ~32%, en
rampa de Florence) [stockanalysis, 18-dic-2026]; **Ero 3,9-4,1x TTM**. Crecimiento y ROIC de los pares: no verificados
en esta corrida. El descuento de Ero se explica por EBITDA TTM de precio pico + ventas de concentrado histórico de oro
que terminan a mediados de 2027 + la mitad del cobre parada por el regulador + historial de incumplir guía + Brasil.

**Contrafáctico de la narrativa.** La narrativa "electrificación/IA = déficit estructural de cobre" ya está en precio a
través de un deck de largo plazo alto; el cobre acaba de mostrar que cae 20% en un trimestre cuando la tesis IA se
enfría. Del lado de Ero, el contrafáctico relevante es regulatorio: un activo en la cuenca del Xingu con un incidente
clasificado como "doloso" por SEMAS.

**Reinversión.** Ero reinvierte todo (sin dividendos asumidos): eje Pilar (Caraíba, operativo 2027), filtros modulares
en Tucumã (4T26) y Furnas (FID 2029). El retorno incremental de Caraíba es bajo por la caída de leyes; el de Furnas es
alto en papel (TIR 27% PEA) pero lejano, con capex de construcción posterior al horizonte cuyos términos de fondeo para
Ero no verifiqué en filing (prensa: inversión inicial ~US$1,3B a 100%, no verificado).

## 2. Funding y calidad financiera (POR FLUJO + disponibilidad real)

- **9M26 (precio récord):** OCF **$421,9M** (incluye $14,2M de liquidación de derivados FX; capital de trabajo −$27,6M;
  impuestos pagados $21,2M) − capex **$222,3M** ($203,1M PP&E + $19,2M exploración) = **FCF $199,6M**; menos intereses
  $36,7M, leases $16,4M y otros financieros $10,1M = $136,4M, de los que $132,0M fueron a repagar deuda. **Sin emisión de
  acciones.** Capex 9M acumulado (devengado) $236,7M: sostenimiento **$132,6M**, crecimiento $61,7M, exploración $34,4M.
- **FY2025:** OCF $395,1M **incluye $50,0M de adelanto de Royal Gold por la extensión del stream** (financiamiento, no
  operación) − capex $282,5M ($262,8M + $19,7M) = FCF $112,6M; **sin el adelanto, $62,6M**; tras intereses ($42,7M) y
  leases ($18,0M) ≈ **$2M**. Es decir: a cobre $4,46 y con Tucumã en rampa, Ero fue break-even de caja.
- **FY2024:** deuda neta $551,8M (desde $314,5M en 2023 y $100,7M en 2022) → la construcción de Tucumã se financió con
  deuda. El desapalancamiento 2025-26 es hijo del precio récord + oro de concentrado histórico (ventas de concentrado
  de oro 9M26 $120,1M), no de una mejora estructural de costos.
- **Balance al 30-9-2026:** préstamos **$467,5M** = Senior Notes **$400M al 6,5%, vencen 15-2-2030** (no garantizadas,
  rescatables 100-103,25%) + revolving $50M dispuesto (límite $200M, **vence dic-2028**, SOFR+2,00-4,25%) + prepago de
  cobre $9,1M (termina ~dic-26) + equipos $8,4M; leases $20,7M; caja **$114,1M** → deuda neta $353,5M (empresa, sin
  leases) / **$374,2M con leases** (la del pack); apalancamiento 0,5x sobre Adj. EBITDA TTM $656,6M. Pasivo adicional
  tipo deuda: diferido del stream de Royal Gold $95,3M (se cancela entregando oro a 40% del spot).
- **Disponibilidad REAL:** caja $114,1M + **revolving sin usar $150,0M = $264,1M**. No hay ATM/shelf en uso. Covenants
  del revolving: apalancamiento neto, apalancamiento senior neto y cobertura de intereses sobre EBITDA móvil 4T,
  testeados trimestralmente; **los umbrales NO están divulgados** en los estados intermedios (cumplimiento al 30-9-26).
  Vencimientos contractuales (con intereses): $44,2M ≤12m, $110,5M a 1-2 años, $413,0M a 3-5 años (las notas).
- **Sensibilidades del filing:** BRL +10% → −$62,5M de resultado antes de impuestos (préstamos intercompañía; contable);
  coberturas USD/BRL $390M con piso 5,33 / techo 6,27 hasta dic-2027. Cobre/oro ±10% → ±$9,4M sobre ventas
  provisionales abiertas (no es la sensibilidad anual).
- **Test de atraso / estrés (cuantificado, capacidad TEÓRICA de cobertura):** con Tucumã parado TODO 2027 y 2028
  (reanuda 2T29) y cobre del base ($5,10 → $4,90): EBITDA ~$225M (2027) y ~$204M (2028), FCF ~−$101M y ~−$91M →
  acumulado 4T26-2028 ~−$147M, cubierto por caja+revolving ($264M) **sin emisión**, pero con deuda neta ~$521M
  (~2,5x EBITDA) justo cuando vence el revolving (dic-2028) y se acerca la refinanciación de las notas (feb-2030). En el
  bear (cobre a $4,00 + Tucumã ~11 meses) el FCF acumulado es ~−$275M > liquidez → hace falta **equity (~$150M) +
  revolving (~$100M)**, y el covenant de apalancamiento queda en riesgo justo en el valle (umbral no divulgado).

## 3. Valuación que exige el precio

- Precio $20,825 (cierre 18-12: $20,64). **−49% desde el máximo de 52s $40,83**; mínimo de 52s $18,89 (intradía; cierre
  mínimo $19,15 el 15-12-2026, el mismo día del mínimo anual del cobre). Market cap $2.174,5M (104,42M acciones);
  diluidas ~106,0M (opciones 1,12M a US$16,31 + PSU 0,86M + RSU 0,25M). EV **$2.548,7M**.
- **Múltiplos:** EV/EBITDA TTM (Adj. $656,6M) **3,9x**; FY2026E (~$615M, con 4T26 estimado ~$145M) 4,1x; **NTM (2027,
  mi base $371M) 6,9x**. P/E TTM 5,6x (EPS diluido TTM $3,71); P/E 2027 con consenso ($4,57) 4,6x pero **con mi base
  (~$1,4) ~15x**. EV/ventas TTM 2,1x.
- **Explicación de la caída (>30% en 6 meses):** (a) cobre −22% del récord de septiembre al 15-12 (noviembre peor mes
  desde 2011; el 18-11 el LME cayó 5,5% y ERO −11,5% ese día); (b) 5-11: −8,9% tras el 3T (suba de guía de C1, recorte
  de oro minado); (c) 23/26-11: interdicción y suspensión total de Tucumã (−7% intradía el 27-11); (d) septiembre:
  rebajas de BTG, Bradesco BBI y Freedom y −8,5% el 10-9 por reversión del cobre (prensa, no verificado). **Brecha
  informativa menor:** la caída del 9-10 al 30-10 (−23%) y la del 20-11 (−8%, máximo volumen) no las pude atribuir a un
  hecho específico verificado.
- **Qué exige el precio.** Para rendir 15%/año a 3 años hay que llegar a ~$31,7/acción en 2029: con deuda neta ~0 y
  108,1M de acciones eso es EV ~$3,4B → **EBITDA 2029 ~US$600-620M a 5,5x ≈ el récord TTM ($656,6M)** → cobre ~$5,40
  sostenido + ~85 kt (cumplir la propia perspectiva de Ero) + Tucumã de vuelta rápido. Con mis escenarios, la
  probabilidad de bull que el precio actual implica es ~21%; para el hurdle haría falta ~67%.

## 4. Escenarios — tablas por año × escenario (EBITDA "caja" USD; horizonte FY2029, 3 años, igual para los tres)

Puente: EBITDA = libras de cobre × (precio − costo "todo-en-caja") + margen de oro (spot × 0,85 por el stream − C1) −
costos de Tucumã parado. El costo todo-en-caja (C1 + regalías/venta/G&A) lo calibré con datos reales: ~$2,28/lb en FY2025
(C1 $2,06) y ~$2,75/lb en 3T26 (C1 $2,51). FCF = EBITDA − impuestos (~16%, tasa efectiva 9M26 16,5%) − intereses −
leases ($16M) − capex − remediación. Excluyo la amortización no-caja del diferido del stream (~$20M/año) que sí entra en
el Adj. EBITDA reportado. Deuda neta de partida $374,2M (30-9-26, con leases). 4T26 estimado: FCF +$45M en el base.

**BASE (p=0,50)** — Tucumã reanuda ~2T27 (≈4-5 meses de parada) con rampa; Caraíba algo por debajo de la guía (Ero
incumplió 3 de 3 años); cobre se normaliza hacia $4,75 (sobre el LT del PEA $4,60, bajo el spot $5,38):
| FY | Cu (kt) | Cu $/lb | Costo $/lb | EBITDA | Ingresos | Capex | FCF | Deuda neta | Acciones |
|----|---------|---------|-----------|--------|----------|-------|-----|-----------|----------|
| 2027 | 61 (Car 39 + Tuc 22) | 5,10 | 2,85 | $371M | ~$880M | $260M | +$15M (remediación −$15M) | $315M | 105,6M |
| 2028 | 77 (43 + 34) | 4,90 | 2,65 | $441M | ~$990M | $240M | +$114M | $201M | 106,8M |
| 2029 | 79 (44 + 35) | 4,75 | 2,60 | **$429.500.000** | ~$975M | $230M | +$119M | **$82M** | 108,1M |
Salida **5,5x** → EV $2.362M − deuda neta $82M = equity $2.280M / 108,1M → **~$21,10/acción**. FCF acumulado 4T26-2029
**+$292M**. Sin emisión, sin distribuciones; dilución SBC + premios vigentes 3,5%.

**BULL (p=0,20)** — Tucumã reanuda ~feb-2027, filtros y eje Pilar entregan, Ero CUMPLE su perspectiva (88 kt en 2029),
cobre $5,50 (bajo el realizado 9M26 de $5,84):
| FY | Cu (kt) | Cu $/lb | Costo $/lb | EBITDA | Capex | FCF | Deuda neta |
|----|---------|---------|-----------|--------|-------|-----|-----------|
| 2027 | 71 | 5,50 | 2,70 | $538M | $280M | +$145M | $179M |
| 2028 | 84 | 5,50 | 2,50 | $656M | $280M | +$261M | −$82M (caja neta) |
| 2029 | 88 | 5,50 | 2,45 | **$691.700.000** | $300M (Furnas temprano) | +$275M | **−$356M** |
Salida **6,5x** (≈ Hudbay 6,3x TTM; re-rating con Tucumã des-riesgado y PFS de Furnas) → EV $4.496M + caja neta $356M =
$4.852M / 108,1M → **~$44,90/acción**. FCF acumulado **+$731M**. El EBITDA 2029 SUPERA el récord TTM ($656,6M): es
EXPANSIÓN (volumen +27% vs 2026 a precio por debajo del de 2026), no normalización.

**BEAR (p=0,30)** — "la tesis falla": la interdicción se estira ~11 meses (precedente Alunorte), Tucumã vuelve
restringido (25-28 kt), Caraíba sin crecimiento (38 kt; Pilar sin mejora de leyes), cobre vuelve a los peores años
reales (realizado 2024 $3,87 → $4,00 en 2029):
| FY | Cu (kt) | Cu $/lb | Costo $/lb | EBITDA | Capex | FCF | Financiamiento | Deuda neta |
|----|---------|---------|-----------|--------|-------|-----|----------------|-----------|
| 2027 | 41 (37 + 4) | 4,60 | 3,10 | $156M (incl. −$30M Tucumã parado) | $210M | −$145M (remediación/multas −$25M) | equity $150M a ~$11 (13,6M acc.) + revolving | $340M |
| 2028 | 63 (38 + 25) | 4,25 | 2,95 | $201M | $200M | −$75M | revolving | $415M |
| 2029 | 66 (38 + 28) | 4,00 | 2,90 | **$177.100.000** | $185M | −$84M | revolving (total ~$100M nuevo) | **$499M** |
UNA sola penalidad: EBITDA de valle con múltiplo **5,0x** (casi normalizado; el −0,5x refleja la sobrecarga de licencia
de Tucumã, no un segundo castigo cíclico) → EV $885M − deuda neta $499M = $386M / 120,1M acciones → **~$3,22/acción**.
FCF acumulado **−$275M**. Ancla al piso real: el peor EBITDA de la serie fue $183,5M (2023, 43,9 kt a C1 $1,80); el bear
queda apenas debajo ($177M) porque el costo estructural subió con la ley (C1 Caraíba $2,81 vs $1,80). Cruce con la
peor valuación real: en el mínimo de 52s ($18,89, 15-12-2026) el EV/EBITDA TTM de ESA fecha fue ~3,6x (Adj. $656,6M) y
EV/ventas TTM ~1,9x; el bear usa 5,0x sobre EBITDA de valle (EV/ventas ~1,3x, porque las ventas de valle son las de un
cobre a $4,00) → en EBITDA no castiga por debajo del piso de mercado. Las notas de $400M vencen en feb-2030: en el bear
la refinanciación sería cara o requeriría más equity (no modelado más allá de los $150M).

**Normalización (serie homogénea, Adj. EBITDA reportado):** 2020 $207,1M · 2021 $331,9M · 2022 $208,6M (presentado
luego como $198,3M en la comparativa de 2023) · 2023 $183,5M · 2024 $216,2M · 2025 $409,7M · TTM 3T26 **$656,6M
(récord)**. Promedio 2020-2025 **$257,8M**; récord anual $409,7M. Cobre producido: 45,5 kt (2021), 46,4 (2022), 43,9
(2023), 40,6 (2024), 64,3 (2025), ~69,4 kt 2026E (estimación: guía en el piso por Tucumã). **Mid-cycle: ~$375M**
(75 kt × ($4,60 LT − $2,65) + oro ~$53M), entre el promedio y el récord anual. Descomposición del uplift vs el promedio
2021-24 (~$232M): **volumen** +~$133M (75 kt vs 44 kt; Tucumã es capacidad nueva REAL, en operación desde 2025), **precio**
+~$99M (LT $4,60 vs ~$4,0 histórico; solo 2024 $3,87 verificado en filing), **costo** −~$124M (todo-en-caja $2,65 vs
~$1,9 histórico por caída de leyes); oro ~neutro.

**Reconciliación métrica obligatoria ↔ escenarios.** EV/EBITDA mid-cycle: $352-403M × 5,0-6,0x con la deuda neta de
HOY → **$13,05-19,30/acción (centro ~$16)**. El E[V] de escenarios es **$20,49**: +26% sobre el centro (>20%). Explicación:
(i) el base usa cobre 2029 $4,75 > LT $4,60; (ii) el base des-apalanca ~$292M (~$2,7/acción) que la valuación mid-cycle
con deuda de hoy no acredita; (iii) el bull a $5,50. Sin el des-apalancamiento la brecha baja a ~+10%. Los escenarios
son algo más optimistas que mi propia normalización → **baja la convicción**. El precio ($20,83) está POR ENCIMA de la
banda mid-cycle.

## 4bis. Retorno — las DOS métricas (+ sensibilidad)

- **E[V] = 0,20·$44,90 + 0,50·$21,10 + 0,30·$3,22 = $20,49/acción.** E[V]/precio **0,98x** → **CAGR del valor esperado
  −0,5%/año** a 3 años.
- **Promedio ponderado de los CAGR por escenario: −7,9%/año** (bull +29,2%, base +0,4%, bear −46,4%).
- **Pérdida permanente del bear: −85%** (dilución al ~50% del precio actual + deuda neta ~2,8x EBITDA).
- Ambas métricas quedan **muy por debajo del hurdle de satélite (15%)** y del mínimo absoluto (8%).
- **Sensibilidad:** bear con cobre $4,50 en 2029 (EBITDA ~$250M) → bear ~$7,35 → E[V] $21,73 (CAGR +1,4%). Base a 6,5x
  → base $25,07 → E[V] $22,48 (+2,6%). Base con cobre PLANO al spot $5,38 → base $28,52 → E[V] $24,20 (+5,2%). Base a
  spot y 6,5x → base $33,51 → E[V] $26,70 (+8,6%). **Ninguna palanca individual razonable lleva el retorno al hurdle;**
  la zona depende sobre todo de la probabilidad del bull (Tucumã rápido + cobre alto + cumplir guía).
- **Probabilidades (juicio propio, confianza media-baja, con anclas):** P(bull)=0,20 anclada en la tasa base
  `mega_proc_minerales` (~15%: planta de procesamiento en tiempo y presupuesto; el bull exige que los filtros de Tucumã y
  el eje Pilar entreguen a tiempo) y en el hit-rate de guía de Ero: **0 de 3** (2023: guía 44-47 kt vs 43,9 kt; 2024:
  59-72 kt vs 40,6 kt; 2025: 75-85 kt vs 64,3 kt). P(bear)=0,30 anclada en el precedente **Alunorte (Pará, 2018-19)**:
  tras lluvias extremas, SEMAS y la justicia federal embargaron el 50% de la refinería ~14-15 meses (SEMAS levantó su
  embargo antes, "as the embargo of the Federal Court remains in force" [hydro.com]; fechas exactas no verificadas en
  esta corrida), más la calificación de "dolosa" y los 8 tanques sin autorización informados por la prensa.

## 5. Futuro / invertibilidad

- **Arquetipo:** cíclica (productor de commodity establecido) con un evento binario regulatorio encima. No es un
  pre-revenue: tiene ingresos recurrentes del mercado de la tesis (tracción 4).
- **Inflexión de valor verificable (≤24m):** autorización de SEMAS para reanudar Tucumã y vuelta a ≥8 kt/trimestre;
  mi base la ubica en ~2T27 (~4 meses). Evidencia externa: Tucumã produjo 8.958 t en 3T26 a C1 $2,12/lb (opera cuando
  lo dejan); el regulador ya recibió el plan (3-12).
- **Financiación:** la parada en el base se cubre con caja + revolving ($264,1M) sin emisión. Capital posterior:
  refinanciar las notas de $400M (feb-2030), renovar el revolving (dic-2028) y fondear la parte de Ero en Furnas
  (FID 2029) — esto último no está financiado ni cuantificado en filing.
- **Test de atraso ("todo sale bien pero dos años más tarde"):** Tucumã reanuda 2T29: EBITDA 2027/2028 ~$225M/$204M,
  FCF acumulado 4T26-2029 ~−$158M, deuda neta 2029 ~$532M, sin emisión forzada en el base de cobre → valor 2029
  **~$10/acción (−52%)**. El atraso por sí solo destruye la mitad del valor porque el negocio sin Tucumã no cubre
  sostenimiento + intereses con holgura.
- **Supuesto crítico que, si es falso, tumba la tesis:** que Tucumã reanude ~2T27 SIN pérdida de licencia ni embargo
  judicial (Ministério Público/justicia federal) y vuelva a ≥33 kt/año en 2028, con cobre ≥$4,75/lb.
- **Dependencia de política pública:** regulatoria, no de subsidios — licencia/autorización ambiental estatal de Pará;
  Furnas también está en Pará (inferencia: el incidente puede endurecer su permisología; no verificado).

## 6. Riesgos / red flags

- **Regulatorio (ALTA):** Tucumã parada desde el 23-11 (interdicción estatal) sin fecha de reanudación al 20-12. La
  prensa (NC News/Folha, 17-12, citando informes de SEMAS) reporta **8 tanques excavados sin autorización ambiental,
  conectados por canales**, conducta **calificada de "dolosa"**, acidez del río Jatobá ~65 veces el límite (25-11), un
  **nuevo auto de infracción el 2-12** por no entregar documentación en plazo, y multas estatales de R$16.932.250 +
  R$10,9M municipales. **Los 6-K de Ero NO mencionan los tanques ni la calificación dolosa** (hablan de lluvias y
  "overflow events") → brecha de divulgación (dato de prensa, no verificado contra el informe primario de SEMAS).
- **Ejecución / guía (MEDIA-ALTA):** 0/3 años dentro de la guía de cobre 2023-2025; C1 por encima de guía 2023 y 2024;
  2026: suba de C1 y recorte de oro minado en el 3T.
- **Geología (MEDIA):** ley de Caraíba 2,08% → 0,90% en cinco años; el costo sube estructuralmente.
- **Precio del cobre (ALTA):** el TTM refleja $5,84-6,21/lb; spot $5,38 y bajando; el consenso parece no haberse
  actualizado.
- **Oro no recurrente (MEDIA):** las ventas de concentrado histórico ($120,1M en 9M26) terminan a mediados de 2027;
  el oro minado tiene AISC guiado $3.300-3.600/oz contra spot ~$3.658/oz (prensa, 18-12) → margen casi nulo.
- **Refinanciación (MEDIA):** revolving vence dic-2028, notas feb-2030; umbrales de covenants no divulgados.
- **FX (BAJA-MEDIA):** BRL fuerte encarece costos; coberturas hasta dic-2027.
- **Crédito (BAJA):** cuenta a cobrar de Paranapanema (en default) $27,0M bruto, deteriorada.
- **Datos (MEDIA):** pack de 2ª clase con valores TTM fechados como FY2025, revenue_fy_prev erróneo y dilución
  degenerada; nada contrastable contra XBRL.

## 7. COMPROMISOS

- **Escenarios (FY2029, EBITDA caja en USD, EV/EBITDA, horizonte 3 años para los tres):**
  - bull: **$691.700.000 × 6,5** · p=0,20 · ancla `mega_proc_minerales` · FCF acumulado +$731.000.000 · sin emisión ·
    deuda repagada $67M (revolving + prepago + equipos) · dilución SBC 3,5% · valor ~$44,90.
  - base: **$429.500.000 × 5,5** · p=0,50 · FCF acumulado +$292.000.000 · sin emisión ni deuda nueva · deuda repagada
    $67M · dilución SBC 3,5% · valor ~$21,10.
  - bear: **$177.100.000 × 5,0** · p=0,30 · FCF acumulado −$275.000.000 · **emisión $150.000.000 (13,6M acciones a
    ~$11)** + revolving nuevo $100.000.000 · deuda repagada $9M (prepago) · dilución SBC 2% · valor ~$3,22.
  - Caja neta terminal del base: −$82.000.000 (deuda neta). Dilución esperada (base): 3,5%.
- **Falsador principal (DURO, vara externa económica, calibrado, NO disparado hoy):** **ingresos FY2027 < US$700M**
  (`revenue`, periodo 2027; fecha límite 2028-03-31, cuando salen los estados FY2027). Calibración: base 2027 ~$880M,
  bull ~$1.108M, bear ~$574M; por debajo de $700M Tucumã no volvió antes del 4T27 o el cobre cayó a ~$4,3 → el camino
  base está descartado. Comparador externo: consenso FY2027 ~US$1.400M (stockanalysis/S&P Global, 17-12-2026) y la
  guía de Ero de 75-85 kt para 2027. Consecuencia: SALIDA (despierta al PM). Advertencia de pipeline: el tag `revenue`
  del pack viene de Yahoo y hoy está mal fechado (TTM etiquetado como FY) → el evaluador debe usar el FY2027 del filing.
  - secundario (BLANDO, hito de tercero): **SEMAS no autorizó la reanudación de Tucumã al 2027-06-30** → el base
    (reanudación ~2T27) queda descartado; consecuencia RECORTE_50 / revisión.
  - secundario (BLANDO, compuesto): **liquidez disponible < US$150M en algún cierre trimestral de 2027 Y revolving
    dispuesto > US$100M** → stress de fondeo, emisión probable; fecha 2027-12-31; REVISION.
  - secundario (BLANDO, compuesto económico): **cobre LME promedio trimestral < US$9.500/t ($4,31/lb) Y C1 consolidado
    > $2,60/lb** en algún trimestre de 2027 → el margen del base ($2,15/lb) se destruye aunque haya volumen; REVISION.
- **Clasificación: SATÉLITE** — productor establecido con ingresos recurrentes y la parada financiada en el base, pero
  con riesgo de ingeniería/regulatorio abierto (sistema de aguas de Tucumã bajo lluvias de El Niño) y un hito de
  tercero sin fecha. Hurdle 15%.
- **Arquetipo: cíclica.** Métrica obligatoria: EV/EBITDA mid-cycle (cobre LT $4,60/lb), rango **5,0-6,5x**; mid-cycle
  EBITDA **$375.000.000**; valor mid-cycle por acción $13,05-19,30 (con deuda neta de hoy); precio de referencia $20,825.
- **Factores/drivers:** precio_commodity (cobre ~77% y oro ~23% de los ingresos 9M26) 1,0 · ai_datacenter_capex 0,5
  (la demanda marginal de cobre descontada es datacenters/redes/electrificación; la caída de noviembre vino con el
  derrumbe de tecnológicas) · costo_de_capital 0,5 (deuda de $467,5M con refinanciación 2028-2030 y Fed subiendo tasas).
  Correlaciona con HBM, TECK, TGB (mismo cuello cobre).
- **Variant perception:** el consenso de analistas (FY2027 ingresos ~$1.400M, EPS $4,57, precio objetivo promedio $36,3,
  18 analistas) parece armado antes de la suspensión de Tucumã y de la caída del cobre: un EPS de $4,57 implica ~$785M de
  EBITDA (cobre ~$6 + ~80 kt). Mi base 2027 es ~$880M de ingresos y EPS ~$1,4. **Con el PRECIO no tengo diferencia
  material** (el precio implica ~21% de bull vs mi 20%): el P/E de 4,6x es óptico. Se resuelve con la decisión de SEMAS
  (1T-2T27), la guía 2027 de Ero (~feb-2027) y los resultados FY2026 (~mar-2027).
- **Checkpoint 12m:** ingresos FY2027 ~US$880.000.000 (period_end 2027-12-31).
- **Convicción: 0,30** — E[V] ≈ precio, evento binario regulatorio sin fecha, historial de incumplir guía, datos de pack
  de 2ª clase, y escenarios algo más optimistas que la propia normalización.
- **Zona esperada (información, no orden): RECORTE** — con E[V] $20,49 la compra estaría en ≤ ~$13,5 (E[V]/1,15³) y el
  recorte en ≥ ~$16,3 (E[V]/1,08³); el precio $20,83 está por encima. El valor esperado no compensa el riesgo de cola.

---

### SHMD

# MEMO DE INVERSIÓN — SCHMID GROUP N.V. (SHMD) · deep fiel (equipos para PCB/sustratos, emisor 20-F/6-K) · 2026-12-18

**Frescura (lo digo de entrada porque baja la convicción):** los **últimos estados financieros completos son los de
H1 2026** (cierre 30-jun, 6-K/EX-99.1 del 25-ago-2026, accn 0001104659-26-100518): la evidencia de P&L y flujo tiene
**171 días** desde el cierre (>120). Encima hay una **actualización operativa PRELIMINAR del Q3** (6-K + EX-99.1/99.2 del
21-oct-2026, accn 0001213900-26-111170: revenue, pedidos y backlog, sin balance ni flujo) y un dato de caja más fresco en
el prospecto 424B3 del 1-oct (accn 0001104659-26-112578: caja €18,3M al 31-ago). **No salió ningún período posterior**
(no hay 9M ni Q3 completo; EDGAR no muestra 6-K después del 21-oct). La actualización del Q4 se espera a mediados de
enero-2027 y el 20-F FY2026 antes del 30-abr-2027. Histórico: 20-F FY2025 (accn 0001104659-26-062643) y 20-F FY2023.
Data pack 2026-12-18. Todo en euros salvo aclaración; conversión a USD a EURUSD 1,07.

**Corrección de DATOS del pack (crítico, cambia la valuación):**
- **Acciones:** los 62.805.666 de Yahoo coinciden EXACTO con el 6-K del 21-oct ("As of October 21, 2026, the Company
  had 62,805,666 ordinary shares outstanding (excluding 5,000,000 earn-out shares"). Los 43.062.427 del XBRL son la
  portada del 20-F al **31-dic-2025** (vencidos; por mi reconciliación incluyen las 5M de earn-out, mismo criterio que
  el 13D/A). El dato más nuevo: **68.818.760 al 11-nov-2026 incluyendo earn-out** (13D/A No. 6, accn
  0001213900-26-120162) → **63,82M sin earn-out**, la base que uso. Serie sin earn-out: 38,06M (dic-25) → 57,8M en la
  fecha del 20-F incl. earn-out → 60,68M (26-may) → 60,96M (21-ago) → 62,81M (21-oct) → 63,82M (11-nov).
  **Dilución realizada ~+68% en 10,5 meses: el `dilucion_12m_pct = 0` del pack está mal** (ventana dic→dic, mismo dato).
- **`liquidez` $4,05M es la caja al 31-dic-2024 (€3.791K), no la de 2025:** el 20-F dice "As of December 31, 2025, and
  2024, cash and cash equivalents were €1.6 million and €3.8 million, respectively." Hoy la caja es otra (€18,3M al 31-ago).
- **`long_term_debt`/`deuda_total` $93,1M ≈ los pasivos financieros CORRIENTES de dic-2025 (€87,1M)**, que incluían la
  obligación con XJ Harbour liquidada EN ACCIONES el 16-ene-2026 y warrants a valor razonable; omite los no corrientes
  (€71,5M). → **la deuda neta $89M y el EV $234M del pack no representan la estructura de hoy.** Mi estimación: deuda
  neta ~$40M (con convertibles y arrendamientos), EV ~$188M. **El puente determinista de la ficha, alimentado con los $89M
  del pack, va a dar un valor/acción ~$0,9 MÁS BAJO que el de este memo.**
- `operating_income_loss` −$4,74M no reconcilia con el 20-F (resultado operativo reportado +€1,4M, que incluye €12,2M
  de otros ingresos —FX €6,3M y condonación de préstamo €5,0M—; sin ellos ~−€10,8M). `revenue_fy_prev` = 0 (FY2024 fue
  €60,8M) → `revenue_growth_yoy` vacío (el real fue +10%). Runway vacío. El pack trae **dos `shares_outstanding` con el
  mismo id** (feed y XBRL). Todas las cifras en EUR son de 2ª clase (Yahoo, anuales, no point-in-time, sin XBRL).

**Barrido de eventos materiales (cito o descarto CADA UNO):**
- **6-K 21-oct-2026 (Q3):** "In the third quarter of 2026, the Company recorded order intake of €67.8 million and revenues
  of €24.0 million, and the order backlog stood at €96.8 million as of September 30, 2026." Revenue 9M €70,0M; pedidos 9M
  €111,7M; backlog solo de equipos (excluye servicios/repuestos). Guía de pedidos subida a **>€150M** (antes €125-150M);
  confirma revenue >€100M y margen EBITDA ajustado 6-9%. EX-99.2: pedido >€25M de HDI en Malasia (>€7M en el Q3, resto en
  el Q4). También: conversión de $4M de las notas 2028 en 1.167.712 acciones; quedaban $5M. **Material, va al base.**
- **6-K 25-ago-2026 (H1):** revenue €46,0M (Q1 €18,2M / Q2 €27,7M; más de la mitad desde China), margen bruto 21,2%,
  EBITDA ajustado −€0,6M (definición NUEVA: excluye SBC, FX, reestructuración y costos de recapitalización), resultado
  neto −€47,8M (no caja: XJ y warrants), OCF −€29,3M. **Guía de margen EBITDA ajustado "lowered to 6 to 9% (previously
  more than 12%)".** Material: es el dato que explica la caída de agosto.
- **424B3 2026-07-24 (333-297530):** prospecto de REVENTA de hasta 10.362.693 acciones por conversión de las notas 2029
  ($20M, 14-jul). No es emisión de caja; es overhang. Citado.
- **424B3 2026-08-25 ×4:** Suplementos No. 1 de los prospectos 333-293511 (de-SPAC/warrants), 333-296006 (SEPA, 5M
  acciones), 333-296859 (4.958.481 acciones de la familia Schmid, capitalización de €30,75M de deuda del 23-may) y
  333-297530 (notas 2029). Adjuntan el 6-K de H1; sin información adicional. Descartados como evento nuevo.
- **424B3 2026-10-01 ×4:** prospectos actualizados de los mismos registros: 333-293511 (hasta 46.611.659 acciones,
  warrants públicos/privados y planes), 333-296859 (familia), 333-297530 (notas 2029) y **el del SEPA (tm2626510)**, que
  trae datos nuevos: caja **€18,3M al 31-ago**, SEPA ya usado por ~$9,0M (1.490.000 acciones) con **solo 3.510.000
  acciones registradas remanentes**, "the Company does not currently anticipate further drawdowns under the SEPA in 2026",
  deuda sin convertibles €23,4M al 30-jun y la **protección de precio a XJ Harbour** (acciones compensatorias si su precio
  promedio de venta queda bajo $2,15, con tope no cuantificado, hasta nov-2027). Única fuente primaria de caja: SEPA.
- **Fuera de la lista del pack:** 13D/A No. 6 (16-nov; familia con 30.888.004 acciones + 4M warrants, ~48% sin earn-out, sin ventas;
  +3.095.034 acciones por conversiones de la nota de $30M desde mayo); **Form 4: compras del CEO (63.689 a $1,81, 25-nov)
  y del CFO (60.000, 24-nov; precio ilegible en el XML)**; comunicados GlobeNewswire del 9-nov (pedido de equipo
  wet-process para una planta de sustrato de vidrio de un pionero de EE.UU. en el sur de Asia, monto no informado) y del
  23-nov (lanzamiento de QuantumLine P+), ninguno presentado como 6-K; iniciación de William Blair (2-dic). Sin recompras
  ni M&A.

**Movimientos de precio >30% (explico o declaro brecha):** máximo $10,65 (6-feb-2026) → $2,31 (−78%). Mediados de junio
~$6,3 → 8-jul ~$5,0 (convertible 2029 a 97% del VWAP con piso $1,93 = overhang) → 26-ago $3,17 (H1 flojo + guía de margen
a la mitad) → pico 1-oct ~$4,8 (**sin explicación verificada**) → ~$2,8 tras el Q3 pese a pedidos récord → **19/20-nov
$1,82/$1,55 sin noticia: BRECHA INFORMATIVA.** Hipótesis no verificada: venta por conversiones de las notas 2028 (95% del
VWAP) + ventas de XJ + overhang del SEPA; por debajo de $1,93 se frenan las conversiones de las 2029. Las compras de
insiders de fines de noviembre son la única señal posterior. La suba previa ($2,6 en Q4-25 → $10,65 en feb-26) tampoco la
puedo atribuir con filings (probable narrativa de sustratos de vidrio/IA; no verificado).

---

## 1. Negocio y posición

SCHMID (Freudenstadt, fundada en 1864, >800 empleados, plantas en Alemania y China) fabrica **líneas de proceso húmedo y
equipos para PCB (HDI, mSAP), sustratos de IC y sustratos de vidrio** para empaquetado avanzado, más repuestos y servicios
(segmento SPS, €6,4M en H1 contra €39,4M de equipos). El motor de demanda hoy es el **capex de placas para servidores de IA**
(pedido repetido >€37M de mSAP para placas de servidores IA y módulos ópticos, jul-26; HDI Malasia >€25M, oct-26) y la
opción de los **sustratos de vidrio** (pedido de nov-26). Clientes asiáticos concentrados: el mayor ~19% y los diez mayores
~60% del revenue (20-F). **Captura de valor baja:** margen bruto 20-24% (FY24 19,8%, FY25 24,0%, H1-26 21,2%) contra 35,2%
en el récord de 2022, y muy por debajo de un dueño de química+equipos como Atotech (hoy dentro de MKSI) o de Süss (~40%).
El poder de precio lo tiene el cliente (fabricantes de PCB/sustratos con capex cíclico), y la oferta responde rápido
(fabricantes chinos locales; SCHMID contesta con su campus en China, ~€11M con financiación local). Contrafáctico: el
cliente le compra a Atotech/MKSI o a un local chino. La ventaja real es know-how de proceso horizontal y la base instalada
(repuestos/servicios); no hay cuello ni IP que fije precio. Lo que paga el mercado sobre normalizado: hoy ~11,7x el EBITDA
FY27 de mi base. Control: la familia Schmid tiene ~48% de las acciones sin earn-out (y las 5M de earn-out) y es a la vez acreedora (€17,5M de los €23,4M de deuda sin
convertibles se le deben a accionistas y partes relacionadas).

## 2. Funding y calidad financiera (POR FLUJO + disponibilidad real)

- **2025, al límite:** la caja cayó €2,2M a **€1,6M** y el 20-F admite que sin medidas mitigantes la empresa "may have been
  unable to meet certain near-term obligations, including a €23.5 million payment to XJ Harbour related to the de‑SPAC
  transaction." Patrimonio neto contable de **−€132,2M** al 31-dic-2025. La gerencia concluyó que no hay incertidumbre
  material sobre la continuidad y el auditor no incluyó un párrafo de duda sustancial. **Dos debilidades materiales de
  control interno otra vez en FY2025** (también en 2023 y 2024).
- **H1-2026, recapitalización por dilución:** OCF **−€29,3M**, explicado por capital de trabajo (+€26,1M, "from an unusually
  low negative working capital as of December 31, 2025 to a more normalized level of approximately €14 million"); capex
  €2,5M → **FCF ≈ −€31,8M**. Financiación +€32,6M, de la cual €33,1M vino de la nota convertible 2028 y del SEPA. La XJ se
  liquidó en acciones (16-ene) y la familia capitalizó €30,75M (23-may). En julio entraron $20M de notas 2029 → caja
  €14,3M al 31-jul y **€18,3M al 31-ago**. **La caja de hoy existe GRACIAS a emisiones, no a la operación.**
- **Fuentes REALMENTE disponibles:** caja ~€18M; SEPA con solo **3,51M acciones registradas** (~$8M a $2,31; los "$21M
  disponibles" que menciona la empresa son nominales del compromiso de $30M, y dice que no prevé usarlo en 2026);
  préstamos de bancos chinos permitidos hasta €20M (atados al campus); préstamos familiares con prórroga. **No hay
  revolver comprometido.** En la indenture de las notas 2029 no encontré covenants de mantenimiento (sí rescate obligatorio
  de $1,5M ante incumplimiento del registro, garantía de Gebr. Schmid GmbH y subordinación); lectura no exhaustiva.
- **Vencimientos y contingentes:** préstamo convertible 2025 (€2,5M a $2,15 fijo, ~1,6M acciones) vence el 16-mar-2027;
  notas 2028 (7% PIK, 95% del VWAP, piso $1,93; ~$2,5M remanentes estimados a nov, no verificado); **notas 2029 ($20M, 5%
  PIK, menor entre $10,50 y 97% del VWAP, piso $1,93; ~$22,6M al 14-ene-2029)**, convertibles solo después de agotar las
  2028; protección de precio a XJ hasta nov-2027 (10.162.575 acciones cubiertas al 30-jun; XJ vendió 2.377.964 en H1);
  arrendamientos €8,3M.
- **Test de liquidez bajo estrés (capacidad teórica, no supervivencia garantizada):** en el bear la quema acumulada es
  ~$14M en 3 años; caja ~$20M + SEPA ~$8M la cubren ~2 años. El problema es el **muro de las notas 2029** si el precio queda
  bajo el piso de $1,93 (no convierten → ~$11-22M a pagar en ene-2029): ahí hace falta refinanciar con la familia o emitir
  (+15-25% de dilución).

## 3. Valuación que exige el precio

- Precio **$2,31**; **−78,3% desde el máximo de $10,65**; mínimo 52s $1,55 (20-nov). ADV ~$1,7M (iliquidez relevante).
- Market cap $147,4M (63,82M acciones sin earn-out). Deuda neta estimada ~$40M (deuda sin convertibles €23,4M ≈ $25,0M +
  convertibles ~$26,3M + arrendamientos $8,9M − caja ~$20M; mezcla de fechas jun/ago/nov, aproximación) → **EV ~$188M**
  (~$179M sin arrendamientos).
- Múltiplos: **EV/ventas ~1,75x** sobre FY26e (€100M) y ~1,7-1,8x TTM; **EV/EBITDA ~23x** sobre la guía FY26 (punto
  medio €7,5M), **~11,7x** sobre mi EBITDA FY27 base (€15M) y ~6,4x sobre el de Edison (€27,3M). **P/E: no significativo**
  (pérdida neta, dominada por efectos no caja de XJ y warrants).
- Comparables (Yahoo, TTM, no primario): Süss MicroTec 26,2x EBITDA / 1,96x ventas / margen EBITDA 7,5%; Ultra Clean 14,2x
  / 1,06x / 7,5%; MKSI 14,2x / 3,7x / 26%; Aixtron 23,9x / 5,6x; LPKF con EBITDA negativo. Comparable directo de proceso
  húmedo para PCB/sustratos: Atotech dentro de MKSI (no cotiza separado). A margen terminal ~13%, 8-10x EBITDA (≈1,2x
  ventas) es coherente con Ultra Clean; 10x+ exige márgenes tipo Süss/MKSI que SCHMID nunca sostuvo salvo 2022-23.
- **Qué exige el precio:** para rendir **20%/año a 3 años** (hurdle especulativa) el valor por acción en FY29 tendría que ser
  $3,99 → EV ~$305M → **EBITDA FY29 ~€31,7M a 9x**, o sea margen ~20% sobre €155M: el margen récord de 2022 (21%) sobre un
  revenue 63% mayor que el récord. **Para rendir 0%** alcanza con ~€18M de EBITDA FY29 (≈ el récord de €19,9M y ≈ mi base).
  Tasa base: sostener ≥20% CAGR de ventas por 3 años lo logra ~22% de las empresas (Mauboussin & Callahan).

## 4. Bull y Bear — TABLAS por año × escenario (revenue en EUR; FCF/deuda en USD; horizonte FY2029; EV/ventas)

**Historia (IFRS, misma empresa; ojo con los cambios de definición del EBITDA ajustado):**
| FY | Revenue | Margen bruto | EBITDA ajustado | Margen |
|----|---------|--------------|-----------------|--------|
| 2021 | €39,5M | — | −€2,5M (segmentos) | — |
| 2022 (récord) | €95,1M | 35,2% | €19,9M | 21% |
| 2023 | €90,2M | 29,3% | €17,2M (sin extraordinarios) | 19% |
| 2024 | €60,8M | 19,8% | ~−€2,9M (normalizado) | neg. |
| 2025 | €66,9M | 24,0% | €1,3M (def. vieja, sin la condonación de €5M) / ~−€4,2M (normalizado) | ~2% / neg. |
| H1-2026 | €46,0M | 21,2% | −€0,6M (def. nueva) | neg. |
| 2026 guía | >€100M | — | €6-9M | 6-9% |
Promedio 2022-25 ~€7,5-9M según definición; **récord €19,9M (2022)**; piso real: 2024-25 con EBITDA ≈ 0 o negativo.

**BASE (p=0,45)** — la ola de capex de placas para IA convierte el backlog, el margen escala pero NO vuelve al récord:
| FY | Revenue | MB | EBITDA aj. | FCF (USD) | Deuda neta (USD) | Acciones (M) |
|----|---------|----|-----------|-----------|------------------|--------------|
| 2026e | €100M | ~22% | €7,5M (7,5%) | punto de partida (caja ~$20M) | $40M | 63,8 |
| 2027 | €135M | 25% | €15,0M (11,1%) | −$4,0M (capex €12M incl. campus €9M con deuda local $9,6M; WC €4M) | $23M | 73,7 |
| 2028 | €150M | 26% | €19,3M (12,9%) | +$9,2M | $9M | 76,7 |
| 2029 | €155M | 27% | **€20,9M (13,5%)** | +$12,3M | −$3,6M (caja neta) | 77,3 |
Las convertibles convierten (préstamo 2025: 1,6M acciones; notas 2028: ~1,0M; notas 2029: ~9,0M a ~97% de un VWAP de
~$2,3, máximo 10,36M al piso) + SBC 3%. FCF acumulado +$17,6M. Salida **1,2x ventas** (≈8,9x EBITDA, en línea con Ultra
Clean a margen parecido) sobre $165,9M → EV $199,0M + caja neta $3,6M = equity $202,6M / 77,3M → **~$2,62/acción**.

**BULL (p=0,20)** — SCHMID se vuelve proveedor clave de la ola de sustratos IA/vidrio, Sprint II da margen, el precio
sube y las 2029 convierten caro:
| FY | Revenue | EBITDA aj. | FCF (USD) |
|----|---------|-----------|-----------|
| 2027 | €170M | €22,0M (12,9%) | −$1,7M |
| 2028 | €200M | €32,0M (16%) | +$17,4M |
| 2029 | €215M | **€38,7M (18%)** | +$24,6M |
FCF acumulado +$40,3M; deuda local nueva $9,6M; opciones de 2025 ejercidas (+1,25M acciones, +$5,2M); notas 2029 a ~$4,3
→ ~5,0M acciones; acciones 74,2M. Salida **1,8x ventas** (10x EBITDA, a margen 18% por debajo del récord de 21%) sobre
$230,1M → EV $414,1M + caja neta $31,7M → **~$6,01/acción**. (Margen 18% estructural SIN ancla empírica más que 2022-23:
juicio, confianza media.)

**BEAR (p=0,35)** — "la tesis FALLA": el capex de placas IA entra en digestión en 2028, competencia china y concentración
de clientes; vuelve al PISO REAL de 2024-25:
| FY | Revenue | EBITDA aj. | FCF (USD) |
|----|---------|-----------|-----------|
| 2027 | €115M | €8,0M (7%) | −$8,9M |
| 2028 | €80M | €0 | −$1,6M (libera WC) |
| 2029 | €75M | **€2,0M (2,7%)** | −$3,5M |
FCF acumulado −$14,0M. Estrés financiero junto: SEPA $10M (~6,7M acciones a ~$1,5), compensación a XJ ~3,0M acciones
(supuesto: el tope no está cuantificado), la mitad de las notas 2029 convierte cerca del piso (~5,0M acciones) y el resto
(~$10,8M + PIK) se refinancia al vencimiento con garantía familiar (si no, más dilución); acciones 83,0M; deuda neta
terminal $29,9M. UNA sola penalidad (el ciclo: volumen + margen al piso real) con múltiplo NORMALIZADO = **la peor
valuación real**: en el mínimo de $1,55 (20-nov-2026) el EV era ~$130-139M contra ventas TTM de ESA fecha de ~$105-110M
(Q4-25 + 9M-26) → **~1,2-1,3x**. Salida **1,2x** sobre $80,25M → EV $96,3M − $29,9M = equity $66,4M / 83,0M → **~$0,80/acción
(−65%)**. (Con 1,0x, que sería doble castigo, daría $0,61.)

**Probabilidades:** P(bull) 0,20 anclada a `gr_sales_20_3y` (~22%): el bull exige ~29% CAGR FY26→FY29, lo sostienen el
backlog récord y la guía de pedidos >€150M, pero la base para ≥30% es menor → no la subo. P(bear) 0,35 = **juicio propio,
confianza media**: 2 de los últimos 4 años tuvieron caída de ventas (2023 −5%, 2024 −33%), la guía de margen 2026 falló a
la mitad a los cuatro meses y la dilución es mecánica. Base 0,45 residual.

**Reconciliación métrica obligatoria ↔ escenarios:** EBITDA mid-cycle **€13M (~$13,9M)** —entre el promedio 2022-25 y el
récord— × 8,5x = EV $118M − deuda neta sin convertibles ~$13,9M = $104M / 75,4M acciones diluidas → **~$1,38/acción**
(banda $0,80-1,80 con €10-14M × 7-10x). El E[V] de los escenarios es **~$2,66: diferencia +93%, fuera del ±20%.**
Explicación: (a) el base asume margen 13,5% contra un promedio histórico de ~8-9% (el mid-cycle €13M equivale a €155M ×
8,4%): es EXPANSIÓN por mix hacia equipos de sustratos IA, no normalización probada; (b) el bull (p=0,20) aporta $1,20 del
E[V]. **Los escenarios son más optimistas que mi propia normalización → bajo la convicción.** El precio ($2,31) está por
ENCIMA de toda la banda de mitad de ciclo.

## 4bis. Retorno — LAS DOS métricas (+ sensibilidad)

- **E[V] = 0,20·$6,01 + 0,45·$2,62 + 0,35·$0,80 = ~$2,66/acción.** E[V]/precio 1,15x → **CAGR del valor esperado ~4,8%/año**
  a 3 años.
- **Promedio ponderado de CAGR por escenario: ~−1,0%/año** (bull +37,5%, base +4,3%, bear −29,8%). Pérdida permanente del
  bear: **−65%**.
- **Ambas quedan muy por debajo del hurdle de la clase (especulativa 20%)** y también del de satélite (15%).
- **Sensibilidad:** bear a 1,0x → $2,59 / 3,9%; base a 1,5x → $2,95 / 8,5%; base a 1,0x → $2,47 / 2,2%; probabilidades
  30/45/25 → $3,18 / 11,3%; 15/45/40 → $2,40 / 1,3%; base con el margen de Edison (EBITDA FY29 ~€31M a 9x) → $3,24 / 11,9%.
  **Ningún supuesto razonable llega al 20%**; la zona depende sobre todo del margen terminal y de la probabilidad del bear.
- Equivalentes de precio (especulativa: hurdle 20% y V_bull ≥ 5×P): compra ≤ min($2,66/1,728 = $1,54; $6,01/5 = $1,20) =
  **$1,20**; recorte > $2,66/1,08³ = **$2,11**; salida > $6,01/1,08³ = **$4,77**.

## 5. Futuro / invertibilidad

Arquetipo: **cíclica de bienes de capital (PCB/sustratos), small cap controlada por la familia y apalancada con
convertibles a VWAP.** Riesgo remanente: **escala** (¿crece a €135-155M sin romper márgenes ni volver a diluir?). Primera
inflexión verificable: el **margen EBITDA ajustado de H2-2026 en el 20-F FY26 (≤30-abr-2027, ~4 meses)** y la conversión
del backlog (€96,8M + Q4) en revenue FY27 ≥€120M sin emisión nueva. Evidencia independiente: pedidos de terceros
(mSAP >€37M, HDI Malasia >€25M, sustrato de vidrio en nov), guía de pedidos >€150M, iniciación de William Blair; Edison es
research PATROCINADO ("SCHMID is a research client of Edison"). Tracción 4 (revenue real en el mercado de la tesis).
Financiación al hito: la caja (~€18M) + préstamos locales para el campus cubren el base (FCF FY27 ≈ −$4M), sin colchón para
el bear. **Test de atraso:** si todo sale bien pero 2 años tarde, el EBITDA FY29 queda en ~€13M → ~$1,44/acción (−38%), y el
muro de las notas 2029 (ene-2029, ~$22,6M) llega antes de la caja → dilución adicional +15-25%. **Supuesto crítico no
verificado:** que el margen EBITDA ajustado escale a 11-13% con €135-155M de revenue (la guía 2026 ya se recortó de >12% a
6-9% y el margen bruto de H1 fue 21,2%).

## 6. Riesgos / red flags

- **Dilución masiva y mecánica:** +68% en 2026; convertibles a 95-97% del VWAP con piso $1,93 (el emisor vende acciones
  justo cuando el precio cae), SEPA, compensación a XJ con tope no cuantificado, SBC.
- **Margen no probado:** la guía 2026 se recortó a la mitad en agosto; margen bruto 20-24% (bajo para el sector).
- **Controles:** dos debilidades materiales en FY2023, FY2024 y FY2025.
- **Partes relacionadas y control familiar:** la familia (~48%) es acreedora principal y garante; los intereses pueden
  divergir de los minoritarios.
- **Concentración:** cliente principal ~19%, diez mayores ~60%; más de la mitad del revenue de H1 en China (aranceles/
  controles de exportación).
- **Liquidez histórica tensa:** caja €1,6M a dic-2025 y patrimonio neto negativo.
- **Brecha informativa:** la caída a $1,55 en noviembre sin 6-K ni comunicado; no la puedo explicar con filings.
- **Frescura:** estados completos de 171 días; el Q3 es preliminar y sin balance.
- **Datos:** los números en EUR del pack son de 2ª clase y varios están mal mapeados (ver arriba).

## 7. COMPROMISOS

- **Escenarios (FY2029, revenue USD a 1,07, EV/ventas, 3 años):**
  - bull: $230.050.000 × 1,8 (margen EBITDA 18%) · p=0,20 (ancla `gr_sales_20_3y`) · FCF acum +$40,3M · deuda local
    +$9,6M · sin emisión primaria (opciones de 2025 ejercidas) · SBC 3% → ~$6,01
  - base: $165.850.000 × 1,2 (margen 13,5%) · p=0,45 · FCF acum +$17,6M · deuda local +$9,6M · convertibles convierten · SBC
    3% → ~$2,62
  - bear: $80.250.000 × 1,2 (margen 2,7%; múltiplo = peor valuación real) · p=0,35 (juicio propio) · FCF acum −$14,0M · SEPA
    $10M + XJ ≈ 9,7M acciones nuevas · deuda local +$9,6M · SBC 3% → ~$0,80
- **Falsador principal (DURO, vara externa, calibrado, NO disparado al nacer):** "revenue FY2027 < $128M (≈€120M a 1,07)"
  → la ola de pedidos no se convirtió en ventas. Está en el piso que exige el base (€135M) y por encima del bear (€115M);
  vara externa: Edison €136,8M y William Blair €195M para 2027. Fuente: 20-F FY2027. Límite 2028-04-30. **Período objetivo
  2027: NO evaluarlo contra el revenue FY2025 del pack ($71,5M)**, que lo dispararía falsamente. Si el EURUSD se mueve >10%,
  re-expresar en euros (€120M). Consecuencia: SALIDA.
  - secundario (BLANDO, compuesto): margen EBITDA ajustado FY2027 < 8% aunque el revenue supere €120M → crece sin ganar
    plata (la vara: Edison 19,9%; comparables ~7,5%).
  - secundario (DURO, saldo): acciones en circulación (sin earn-out) > 82.000.000 antes del 2027-12-31 → dilución NUEVA
    más allá de lo ya contratado (máximo contratado ≈ 79M con todas las convertibles al piso + SBC). Hoy 62,8-63,8M.
  - secundario (BLANDO): emisión primaria nueva > $15M o compensación a XJ en acciones antes del 2027-11-30.
- **Clasificación: ESPECULATIVA** (camino plausible pero financiado con convertibles a VWAP/SEPA, debilidades materiales
  repetidas, guía incumplida, control familiar con deuda de partes relacionadas). Hurdle 20%.
- **Arquetipo:** cíclica. Métrica obligatoria: EV/EBITDA mid-cycle, rango 7-10x. Mid-cycle EBITDA €13M (~$13,9M), por
  debajo del récord de €19,9M. Banda de mitad de ciclo $0,80-1,80 por acción.
- **Factores/drivers:** capex de IA en datacenters (placas para servidores, mSAP/HDI) 1,0; cadena de semis (sustratos/
  empaquetado avanzado) 0,5; costo de capital (depende de convertibles/SEPA) 0,5. Correlaciona con el capex de PCB/sustratos
  asiático y con MKSI (Atotech).
- **Variant perception:** el sell-side es mucho más alcista (Edison: margen 8,0% FY26 → 19,9% FY27; William Blair: revenue
  €195M en 2027). Mi base (€135M y 11% en FY27) es más bajista, pero **el precio a $2,31 ya descuenta aproximadamente mi base**
  (E[V]/P 1,15). No difiero en la demanda (los pedidos son reales); difiero en (a) margen —la guía ya falló una vez—, y (b)
  dilución —las convertibles a VWAP con piso $1,93, XJ y SEPA reparten el upside—. Se resuelve con la actualización del Q4
  (mediados de ene-2027) y el 20-F FY2026 (margen de H2, caja, conteo de acciones).
- **Checkpoint 12m:** revenue FY2027 ~$144,5M (€135M), period_end 2027-12-31.
- **Convicción: 0,25** (evidencia central de >120 días, Q3 preliminar, mid-cycle vs escenarios fuera del ±20%, caída de
  noviembre sin explicar, guía incumplida y dilución mecánica).
- **Zona esperada: RECORTE** (E[V] $2,66 → compra ≤$1,20 / recorte >$2,11 / salida >$4,77; precio $2,31 apenas por encima
  del umbral de recorte). El retorno esperado (~4,8%) queda muy por debajo del hurdle de 20% de la clase.

---

### HIMS

# MEMO DE INVERSIÓN — HIMS & HERS HEALTH (HIMS) · deep fiel · 2026-12-18

**Frescura:** 10-Q 3T26 (período 2026-09-30, accn 0001773751-26-000246, LEÍDO: estados, Notas 2/3/12/13/14/15,
MD&A, risk factors, Item 5); 8-K/EX-99.1 3T26 (9-nov-2026); 8-K/EX-99.1 2T26 (10-ago-2026); EX-99.1 4T25/FY2025
(23-feb-2026); 8-K 1-jul-2026 (RPA + enmienda del revolver); 8-K 9-nov-2026 ítem 5.02 (Huberman); 8-K 7-oct-2026
ítem 5.02 (CAO); EX-99.1 9-mar-2026 (acuerdo Novo); índice de filings de EDGAR posterior al 10-Q. Prensa ≤45 días:
Barclays (14-dic), consenso TIKR (30-nov), PR Lilly (6-nov), múltiplos de Teladoc (dic-2026). Serie de precios
Yahoo. La evidencia central tiene 39 días (10-Q del 9-nov): fresca. Data pack 2026-12-18.

**CORRECCIÓN DE DATOS (el pack está materialmente mal en deuda, FCF y acciones):**
- **Deuda: el pack dice $0** (usa un tag `DebtCurrent` de 2022 y "sin deuda LP en XBRL"). En el balance del 10-Q
  3T26 hay **convertibles por $1.402,5M de principal** (notas 0% 2030 por $1.000M + notas 0% 2032 por $402,5M;
  neto contable $1.367,4M) y **pasivos de adquisición por $733,9M** (pago diferido $563,1M, de los cuales $478,6M
  corrientes, + earn-outs $170,8M). La "caja neta" de −$712M del pack es falsa: la **deuda neta real es +$690M solo
  con convertibles, +$1.424M con los pasivos de adquisición**.
- **EV: el pack da $2.394M; el real es ~$4.530M** (market cap $3.106M + convertibles $1.402,5M + pasivos de
  adquisición $733,9M − liquidez $712,2M). EV/ventas real 1,58x, no 1,02x.
- **FCF: el pack pone fcf = $300M = flujo operativo FY2025 con capex 0.** El FCF FY2025 reportado fue **$57,4M**
  (capex + software ~$243M). El fcf_yield de 9,66% es falso: el FCF TTM reportado es ~$8,2M (~0,3%), y negativo si
  se saca el factoring (sección 2). El runway "no quema caja" es engañoso.
- Las métricas `cash_used_ops*` del pack son flujos PROVISTOS (positivos): la etiqueta tiene el signo invertido.
- **Acciones: el pack usa 226,03M (solo Clase A).** Hay **8.377.623 acciones Clase V** con los mismos derechos
  económicos (más votos, del fundador) → **234,41M totales**, que es justo lo que implica market_cap/precio del
  propio pack. Valuar con 226M infla el valor por acción ~3,7%.
- `operating_income_loss` del pack ($105,6M) es FY2025 y está rancio: el TTM es −$232,5M.

**Barrido de eventos materiales (cito o descarto):**
- **8-K 9-nov-2026 (2.02/8.01/9.01) — CITADO:** resultados del 3T26 + guía. 4T26: ventas $875-895M, adj EBITDA
  $70-90M; FY2026: ventas $3.130-3.150M, **adj EBITDA $257-277M (recortada desde $275-325M en agosto y $300-375M en
  febrero)**. El 8.01 es solo una lista de canales de difusión: no aplica.
- **8-K 10-ago-2026 (2.02/9.01) — CITADO:** resultados del 2T26; guía FY26 previa ($3,1-3,3B / $275-325M) y metas
  2030 de la empresa (ventas ≥$6.500M, adj EBITDA $1.300M). Sirve como vara de lo que el management prometía.
- **8-K 9-nov-2026 ítem 5.02 (evento del 4-nov) — NO figura en el barrido del pack — CITADO:** entra al directorio
  Andrew Huberman (NO independiente) con un contrato de asesoría de marketing de **$3,5M/año en efectivo** por dos
  años, hasta $1M/año extra por videos, más un contrato de podcast con su empresa (su interés: $2,1M/año). Es un
  dato de gobernanza (parte relacionada), no material en dólares.
- **8-K 7-oct-2026 ítem 5.02:** cambia el jefe de contabilidad (sale Irene Becklund, entra Jonathan Franklin, ex
  Rivian). Rotación en la función contable en medio de la integración de Eucalyptus: lo anoto y lo descarto como
  driver de la tesis.
- **8-K 1-jul-2026 (1.01/2.03) — CITADO, material:** acuerdo de venta de receivables (RPA) con JPMorgan por hasta
  $400M "en cualquier momento", **plazo inicial de 364 días, y el comprador puede negarse a comprar a su sola
  discreción**. Más una enmienda al revolver que habilita esa operatoria.
- **Plan 10b5-1 del CEO (10-Q, Item 5) — CITADO:** Andrew Dudum adoptó el 1-sep-2026 un plan de venta por hasta
  **2.836.791 acciones**, vigente del 15-dic-2026 al 8-sep-2027. Después del 10-Q hubo 19 Form 4 y 7 Form 144
  (ventas propuestas de insiders, 17-nov a 15-dic) y un 13G/A de tenencia; **no los leí uno por uno** (no
  verificado cuántas son del CEO). Es señal de gobernanza, no cambia el puente. No hay 8-K, 424B ni S-3
  posteriores al 9-nov.
- **Emisiones:** convertibles 2032 por $402,5M en mayo-2026 (anteriores al 10-Q, incluidas abajo). **Recompras:**
  cero en 9M26 (quedan $225M autorizados). A la fecha no veo que se hayan emitido acciones para pagar las cuotas de
  Eucalyptus.

---

## 1. Negocio y posición

Plataforma de telemedicina directa al consumidor por suscripción. La consulta la hacen grupos médicos afiliados
(VIEs). La dispensa sale de farmacias propias (compounding 503A) y de socias. Especialidades: salud sexual,
caída de cabello, peso, dermatología, salud mental, hormonas y laboratorios. La mayoría de los ingresos son
recurrentes (suscripciones). Lo que Hims captura es la **relación con el cliente** (marca, marketing, embudo,
datos), no la molécula. Hers ya es ~45% de las ventas de EE.UU. en el 3T26, y la mayoría de las ventas de EE.UU.
siguen viniendo de ofertas que NO son GLP-1 [10-Q 3T26].

**Dónde se captura el valor y por qué importa ahora:**
- **Peso (GLP-1 de marca):** el valor lo capturan **Novo y Lilly, que fijan el precio de autopago**. Lilly arranca
  en $149/mes por Foundayo y $299/mes por Zepbound, y los pacientes de Hims acceden a los mismos precios de
  autopago que cualquier paciente [PR Lilly, 6-nov-2026]. Hims es un canal que compite con los canales propios de
  los fabricantes (LillyDirect, NovoCare): "Both get paid whichever platform signs up the patient" [Barron's vía
  Yahoo, 14-dic-2026].
- **Núcleo (salud sexual / cabello):** son genéricos baratos. La ventaja es conveniencia y marca, con switching
  cost bajo; compiten Ro, Amazon y otros. Barclays bajó la recomendación (14-dic) diciendo que la competencia
  pega más de lo que esperaba.
- **Evidencia cuantitativa (cálculo mío con datos del 10-Q):** el **GP por suscriptor promedio fue $59,8/mes en
  el 3T26 contra $60,0/mes en el 3T25**, mientras el ARPU subió 30% ($81 → $105). Ese ARPU incluye ~$10 de compras
  únicas, según el 10-Q. Conclusión: el ARPU incremental es pass-through del medicamento de marca y la ganancia
  bruta por cliente no creció.
- **Crecimiento comprado:** las ventas Resto del Mundo fueron $233,3M (+321%) por Zava (jul-2025), Medici
  (nov-2025), YourBio (ene-2026, $153M) y **Eucalyptus (jun-2026, $968,5M)**. EE.UU. creció +21% en el 3T26 pero
  +9% en 9M26. Los suscriptores **cayeron de 2,891M (2T26) a 2,788M (3T26)**, la primera baja secuencial, aun
  con Eucalyptus consolidado el trimestre completo. El crecimiento orgánico de suscriptores no se puede determinar
  con lo publicado (no verificado); con esto no se puede sostener que Hims "gane cuota".

**Respuesta de la oferta:**
- Los fabricantes venden directo y ahora también a través de Hims (Novo desde mar-2026, Lilly desde nov-2026).
- El compounding masivo está acotado. La FDA anunció en feb-2026, nombrando a Hims, que va a restringir las APIs
  de GLP-1 para compuestos comercializados masivamente. Hims hoy solo usa farmacias 503A, dejó de publicitar
  compuestos de GLP-1 (mar-2026) y se comprometió a no ofrecer copias compuestas de los GLP-1 de Lilly. Según
  prensa (no verificado), un panel de la FDA (jul-2026) no recomendó sumar un péptido a la lista 503A.

**Qué paga el mercado por el sector:** Teladoc cotiza a 0,7x EV/ventas y 5,9x EV/EBITDA ajustado (dic-2026), con
crecimiento ~0 y margen EBITDA ~12%. HIMS cotiza a **1,58x EV/ventas TTM y 17,9x adj EBITDA TTM**: todavía le
pagan una prima por crecimiento.

**Contrafáctico:** el decepcionar ya está en curso (suscriptores, guía, márgenes). Para que el accionista gane
desde acá, la membresía de peso + el surtido de marca + la escala internacional tienen que volver a hacer crecer
el GP por suscriptor y dar apalancamiento en G&A (hoy 10,3% de las ventas en términos ajustados, inflado por
litigios e integraciones).

**Reinversión:** muy intensa. Goodwill de $278M a $1.111M, capex en farmacias, laboratorio y planta de péptidos, y
marketing de ~$1.000M/año. El ROIC incremental es **negativo en la foto**: el resultado operativo pasó de +$105,6M
(FY2025) a −$232,5M TTM mientras el capital invertido subió ~$1.400M. La reinversión rentable no está demostrada.

## 2. Funding y calidad financiera (por flujo + disponibilidad real)

**El flujo operativo de 9M26 está sostenido por factoring:**

| 9M26 (USD M) | Reportado | Sin RPA (cota, línea llena) |
|---|---|---|
| Flujo operativo | +$118,8 | ~−$281,2 |
| Capex (+ software) | −$108,0 | −$108,0 |
| **FCF** | **+$10,8** | **~−$389,2** |

- En el 3T26 Hims vendió receivables por **$434,5M a JPMorgan bajo la RPA, con $433,3M de cobro neto**. La
  contabilidad lo trata como venta (ASC 860) y lo registra en el flujo **operativo**.
- El efecto que infla el flujo es el **saldo vendido y todavía no cobrado al 30-sep**, que el 10-Q NO publica. Como
  la línea tiene un límite de $400M "en cualquier momento", ese saldo es ≤ $400M; la columna de la derecha es la
  cota con la línea llena. Con cualquier saldo mayor a ~$119M, el flujo operativo de 9M26 sin RPA ya es negativo.
- Por trimestre: FCF 3T26 +$26,0M, 2T26 −$68,2M, 4T25 −$2,6M. FY2025: $57,4M. TTM: ~$8,2M reportado.
- Capital de trabajo: los receivables subieron $323,9M (rebates y descuentos de fabricantes: $345,3M pendientes,
  contra un saldo inmaterial a dic-2025) y las cuentas por pagar subieron $351,2M.
- **El modelo de GLP-1 de marca consume capital de trabajo**: Hims compra a precio de lista y cobra el rebate
  después. Ese float hoy lo financia una línea **no comprometida de 364 días**.

**La caja subió $377M en 9M26, pero no por operación.** Entraron $390,4M de las convertibles 2032 (menos $36,7M de
capped call) y se liquidaron $591,3M de inversiones. Salieron $318,1M en Eucalyptus/YourBio, $130,3M en la primera
cuota diferida de Eucalyptus, $81,2M en impuestos por net-settlement de acciones y $43,7M en earn-outs de Zava.
Recompras: cero.

**Fuentes realmente disponibles (10-Q):**
- Liquidez $712,2M (caja $605,6M + inversiones de corto plazo $106,6M; las de largo plazo ya no existen).
- **Revolver $175M, garantizado; $161M disponibles** (hay $14M de cartas de crédito). Vence el **18-feb-2028**.
  Covenants: **apalancamiento total ≤3,50x** y cobertura de intereses ≥3,00x. Estaba en cumplimiento al 3T26.
- **RPA $400M no comprometida.** JPMorgan puede no comprar y el plazo inicial vence ~jul-2027. No la cuento como
  financiación firme.
- Las convertibles son **0% cupón, sin covenants financieros**. Vencen el **15-may-2030 ($1.000M)** y el
  **1-jun-2032 ($402,5M)**.

**Usos ya comprometidos:**
- Cuotas diferidas de Eucalyptus por $563,1M (quedan ~5 cuotas, hasta ~dic-2027). La empresa puede pagar "una
  mayoría significativa" en acciones Clase A, con tope de 19,9% de las acciones Clase A.
- Earn-outs por $170,8M (Zava ya son montos fijos, pagaderos en 2027-28).
- Previsión FTC de $60M.
- Obligaciones contractuales de $1.077,3M, de las cuales **$607,0M vencen en 12 meses**. Déficit de capital de
  trabajo: −$114,8M.

**Test de covenant (capacidad TEÓRICA; las definiciones del crédito NO están verificadas):**
- Supuestos: que las convertibles cuenten como deuda y que el "EBITDA consolidado" se parezca al adj EBITDA. La
  enmienda N.º 5 al revolver (ago-2026) dice que cierta deuda se valúa "at the full stated principal amount" con
  referencia a ASC 470-20 (la norma de convertibles): es un indicio de que las convertibles cuentan al nominal, no
  una confirmación. Hoy la palanca neta sería (1.402,5 − 712,2) / 253,3 = **2,7x**, contra un máximo de 3,5x.
- En mi base, la liquidez toca un valle de **~$316M a fin de 2027** (pago 50% en caja de los pasivos de
  adquisición) con adj EBITDA de $315M → **~3,45x**, en el límite.
- **El revolver podría no estar disponible justo cuando haría falta.** Si los $734M de pasivos de adquisición se
  pagan todo en caja y la RPA no se renueva, la liquidez cae a ~$0-100M a fin de 2027 sin mejora del FCF. El
  camino realista es pagar en acciones (dilución) o tomar deuda nueva.

**Refinanciación de 2030:** la nota 2030 convierte a $70,67 (5,3x el precio). Hay que pagarla en caja: $1.000M en
may-2030. En la base harían falta ~$300M de deuda nueva; en el bear, ~$600M a tasa alta.

## 3. Valuación que exige el precio

**Precio y estructura de capital:**
- Precio $13,25. **−66,1% desde el máximo de $39,05** (intradía, 6-jul-2026); mínimo de 52 semanas $11,62
  (15-dic).
- Market cap $3.106M (234,41M acciones Clase A + Clase V). **EV real ~$4.530M.**

**Múltiplos:**

| Métrica | TTM | Forward |
|---|---|---|
| EV/ventas | 1,58x (sobre $2.869,5M) | 1,18x (consenso FY27 $3.850M) |
| EV/adj EBITDA | 17,9x (sobre $253,3M) | 17,0x (guía FY26 punto medio $267M) · 14,1x (consenso FY27 $321M) |
| EV/EBITDA GAAP (op. income + D&A) | n/m (−$124,8M) | — |
| EV/EBITDA post-SBC | ~60x (sobre $75,4M = adj $253,3M − SBC $177,9M) | — |
| EV/GP | 2,47x | — |
| P/E | n/m (pérdida neta TTM −$190,8M) | 44x (EPS normalizado consenso 2027 $0,30) · 19x (2028 $0,69) |

Consenso de EPS GAAP 2027: −$0,10.

**Qué exige el precio:** para rendir 15%/año a 5 años desde $13,25, el valor por acción en 2031 tiene que ser
~$26,65.
- Con mi puente (283,7M acciones; deuda neta terminal de la base), eso equivale a un EV terminal de ~$7.800M.
- A 13x, hacen falta **~$600M de EBITDA post-SBC en FY2031**.
- Con margen post-SBC de 8% → **ventas de ~$7.500M (CAGR ~19% 2026-31)**. La tasa base de sostener ≥20% por 5
  años es ~12% (gr_sales_20_5y).
- Con mis ventas base ($5.510M) → **margen post-SBC de ~10,9% (adj ~15%)**, por encima del récord de FY2025
  (13,5% adj).

**Movimientos de precio >30% en 6 meses (explicados):**

| Fecha | Precio | Qué pasó |
|---|---|---|
| 6-jul | $38,28 | Pico, tras el cierre de Eucalyptus |
| 24-jul | $28,09 (−14%) | Según prensa: panel de la FDA sobre péptidos/503A + presión de Amazon (no verificado contra primaria) |
| 29-jul | $25,00 (−15%) | Demanda de la FTC (primaria) |
| Ago-oct | $28-30 | Lateral |
| 9-nov | $22,94 | Ya −11% antes del reporte |
| 10-nov | $19,13 | 3T26: suscriptores abajo, recorte de guía de EBITDA, guía de ventas 4T bajo el consenso de ~$953M |
| Fines de nov | ~$15 | Recortes de target de Truist ($32 → $18), BofA, JPMorgan y Morgan Stanley; consenso de EPS 2027 de $0,74 a $0,30 |
| 14-dic | ~$12 | Barclays a Equal Weight, target $14 (desde $35) |

La caída de febrero a $14,52 (demanda de Novo, FDA/HHS) y el +40% del 9-mar (acuerdo con Novo) son anteriores a
la ventana, pero muestran la sensibilidad regulatoria.

## 4. Escenarios — tablas por año × escenario (EBITDA post-SBC en USD; horizonte FY2031 = 5 años)

**Métrica terminal:** EBITDA post-SBC = adj EBITDA − compensación en acciones (≈ resultado operativo GAAP + D&A
sin one-offs), con EV/EBITDA sobre esa misma base en los tres escenarios.
- La SBC es real: $177,9M TTM, 6,2% de las ventas; hay RSUs sin devengar por $486,7M.
- Uso 5 años porque es un negocio de crecimiento que salió de rentabilidad en 2026: a 3 años el terminal corta
  antes de que se vea si el margen se recupera.
- El FCF usa adj EBITDA (la SBC no es caja); la dilución por SBC va en las acciones.

**Estructura de capital común a los tres escenarios:**
- Arranque: liquidez $712,2M, convertibles $1.402,5M, pasivos de adquisición $733,9M, 234,41M acciones.
- Los $563,1M de cuotas de Eucalyptus se pagan **50% en caja / 50% en acciones** (base y bull). En el bear, en
  acciones hasta el tope de 19,9% (~45M a ~$9) y el resto en caja.
- Los earn-outs ($170,8M) se pagan en caja.

**Serie histórica para anclar:**

| | FY2024 | FY2025 | FY2026E |
|---|---|---|---|
| Ventas | $1.476,5M | $2.347,6M (récord) | ~$3.137M |
| Adj EBITDA | $176,9M (12,0%) | $318,0M (13,5%) | ~$267M (8,5%) |
| SBC | $92,3M | $135,2M | ~$205M |
| **Post-SBC** | **$84,6M (5,7%)** | **$182,7M (7,8%, récord)** | **~$62M (2,0%, peor año del negocio a escala)** |

El EBITDA proxy GAAP del pack es: FY23 −$20M, FY24 $79M, FY25 $160M; el TTM es −$124,8M. Promedio del margen adj
de los tres años a escala (FY24-FY26E): ~11,3%.

**Probabilidades (ancladas):**
- **Bull p=0,15.** Ancla gr_sales_20_5y (~12%). El bull exige ~17% de CAGR de ventas (menos que 20%, lo que sube
  la chance) PERO además un margen adj de 17%, por encima del récord de 13,5%, y es en la práctica el plan 2030
  del management — que en 2026 recortó la guía de EBITDA en cada actualización (feb → ago → nov: 0 de 3
  cumplidas). Las dos condiciones juntas y ese historial dejan la P(bull) en 1,25x la tasa base, no más.
- **Base p=0,50.** Juicio propio, confianza media. La base solo pide que el margen adj vuelva a ~12%, que es el
  promedio de los tres años a escala y está por debajo del récord: es reversión a la media desde un año deprimido
  por decisiones (pass-through de marca, integraciones, litigios), no expansión por encima de la historia. La tasa
  margin_expand_5y (~20%) mide expansión sostenida, no esta vuelta.
- **Bear p=0,35.** Juicio propio, confianza media. Hay evidencia de quiebre estructural, no solo de demora:
  suscriptores −3,6% secuencial, GP por suscriptor plano con ARPU +30%, canales directos de los fabricantes al
  mismo precio, guía 0 de 3 y demanda de la FTC contra el modelo de suscripción. Que la mayoría de las empresas no
  sostengan expansiones de margen (margin_expand_5y) respalda darle un peso alto.

**BASE (p=0,50)** — la membresía y el surtido de marca estabilizan suscriptores. El GM se asienta en ~57,5%. El
G&A se apalanca cuando terminan litigios e integraciones. Sin M&A nuevo.

| FY | Ventas | Adj EBITDA | SBC | Post-SBC | FCF | Liquidez fin | Deuda (conv.+nueva) | Acciones |
|---|---|---|---|---|---|---|---|---|
| 2026E | $3.137M | $267M | $205M | $62M | +$20M (4T) | ~$676M | $1.402,5M | ~240M |
| 2027 | $3.700M | $315M (8,5%) | $200M | $115M | −$25M | ~$316M | $1.402,5M | ~261M |
| 2028 | $4.140M | $393M (9,5%) | $205M | $188M | +$118M | ~$373M | $1.402,5M | ~267M |
| 2029 | $4.600M | $483M (10,5%) | $210M | $273M | +$213M | ~$586M | $1.402,5M | ~273M |
| 2030 | $5.060M | $572M (11,3%) | $215M | $357M | +$260M | ~$146M | $702,5M | ~278M |
| 2031 | $5.510M | $661M (12,0%) | $220M | **$441M (8,0%)** | +$308M | ~$454M | $702,5M | 283,7M |

- FCF = adj EBITDA − one-offs de caja ($80M en 2027 por FTC/compensación de adquisiciones, $30M en 2028) − capex
  ($150→190M) − impuestos de caja ($10→70M; hay quebrantos y crédito fiscal) − capital de trabajo (−$50M/−$20M)
  − impuestos por net-settlement de acciones (~$50M/año) − intereses de la refinanciación de 2030.
- **FCF acumulado: $894M** (incluye el 4T26).
- En 2030 la nota 2030 se paga con caja + **$300M de deuda nueva**.
- Acciones: SBC neta +13% acumulada + 18,8M por Eucalyptus ($281,6M a ~$15) = **283,66M (+21%)**.
- Valor: salida **13x** → EV $5.733M. Menos deuda neta terminal $248,6M (caja $453,9M − nota 2032 $402,5M −
  deuda nueva $300M) = equity $5.484M → **$19,33/acción**.
- El 13x post-SBC equivale a 8,7x adj EBITDA, 1,04x EV/ventas y ~18x el FCF de 2031. Está entre Teladoc (5,9x adj,
  sin crecimiento) y lo que hoy se le paga a HIMS (17,9x adj), para un negocio que crece ~9% con margen adj de 12%.

**BULL (p=0,15)** — trayectoria cerca de las metas del management (ventas 2030 ≥$6.500M, adj EBITDA $1.300M):
la internacionalización escala, nuevas categorías (testosterona, menopausia, labs) y el GM se estabiliza ~59%.

| FY | Ventas | Adj EBITDA | SBC | Post-SBC | FCF |
|---|---|---|---|---|---|
| 2027 | $3.850M | $347M (9,0%) | $210M | $137M | −$18M |
| 2028 | $4.600M | $529M (11,5%) | $215M | $314M | +$189M |
| 2029 | $5.400M | $729M (13,5%) | $225M | $504M | +$349M |
| 2030 | $6.200M | $961M (15,5%) | $235M | $726M | +$501M |
| 2031 | $7.000M | $1.190M (17,0%) | $240M | **$950M (13,6%)** | +$650M |

- FCF acumulado $1.691M (con el 4T26). La nota 2030 se paga con caja ($1.000M) sin deuda nueva. Cuotas de
  Eucalyptus 50% en acciones a ~$25 (11,3M acciones). SBC +12%.
- Valor: salida **15x** (12x adj, 2,0x EV/ventas) → EV $14.250M. Caja neta terminal ~+$951M (la nota 2032
  convierte y sale de la deuda).
- La nota 2032 convierte (valor > $29,53). Con el capped call hasta $50,15, la dilución neta es ~8,4M acciones si
  se liquida en acciones; es económicamente equivalente a pagar el principal en caja y entregar ~0,9M acciones por
  el exceso sobre el cap. La nota 2030 no convierte ($53,86 < $70,67).
- → **$53,86/acción** (282,2M acciones).
- Requisito contra la tasa base: ~17% de CAGR de ventas 5 años (ancla gr_sales_20_5y, ~12%) + margen por encima
  del récord (ver probabilidades).

**BEAR (p=0,35)** — la tesis FALLA: el pass-through de marca y la competencia de los canales directos de los
fabricantes dejan el margen en el nivel de 2026. El núcleo se erosiona, la FTC impone remedios sobre
suscripción/cancelación y suben la rotación y el CAC.

| FY | Ventas | Adj EBITDA | SBC | Post-SBC | FCF |
|---|---|---|---|---|---|
| 2027 | $3.450M (solo la anualización de Eucalyptus) | $224M (6,5%) | $160M | $64M | −$141M (litigios $120M, capital de trabajo −$100M) |
| 2028 | $3.400M | $221M | $155M | $66M | +$46M |
| 2029 | $3.350M | $218M | $150M | $68M | +$73M |
| 2030 | $3.300M | $215M | $150M | $65M | +$35M (intereses) |
| 2031 | $3.300M | $230M (7,0%) | $150M | **$80M (2,4%)** | +$25M |

- Anclado al **piso real**: FY2026E post-SBC ex one-offs ~$62M (2,0%), el peor año del negocio a escala.
- FCF acumulado $38M. Cuotas de Eucalyptus: 45M acciones (tope 19,9%) por $405M; el resto, $328,9M, en caja.
- La nota 2030 se refinancia con **$600M de deuda nueva** a tasa alta (palanca bruta ~4,7x adj EBITDA). Caja
  terminal ~$21M.
- UNA sola penalidad: valle de métrica con múltiplo normalizado (**13x, el mismo de la base**) → EV $1.040M.
- Equity: $1.040M − deuda neta ~$981M = **$59M → $0,20/acción (~−99%)** (298,2M acciones).
- La pérdida es casi total por la estructura de capital: convertibles + pasivos de adquisición − liquidez =
  $1.424M de deuda neta real.

**Bear contra la peor valuación real:** el bear implica 0,32x EV/ventas y 4,5x adj EBITDA. Eso está muy por debajo
de dos varas:
- el peor múltiplo que el mercado le puso a HIMS: ~1,45x EV/ventas TTM en el mínimo del 15-dic-2026, con las
  ventas TTM de esa fecha ($2.869,5M; el 4T26 todavía no se reportó);
- el piso del sector: Teladoc, 0,7x EV/ventas y 5,9x EBITDA ajustado, con margen ~12%.

En ventas probablemente castigo de más, pero la distancia es de MARGEN, no de múltiplo: el margen del bear (6,5-7%
adj, 2,4% post-SBC) es la mitad del de Teladoc. Sobre la misma base post-SBC, Teladoc (EBITDA ajustado $289M menos
una SBC del orden de $140M, no verificada) cotizaría ~11x, por debajo del 13x del bear: el múltiplo no es una
segunda penalidad. Sensibilidad publicada:
- **a 5,9x adj EBITDA el bear vale ~$1,26;**
- **a 0,7x EV/ventas valdría ~$4,46 (−66%).**

Lo dejo en $0,20 (anclado al piso real del margen) y publico la sensibilidad.

**Reconciliación métrica obligatoria ↔ escenarios:** la métrica obligatoria del arquetipo es el crecimiento
sostenible de ventas a 5 años, en un rango de 6-14%. En el centro (~12%), con margen post-SBC de 8% y 13x, da
~$19,3 (es la base). El E[V] es $17,81: diferencia −8%, dentro de ±20%. La suba del bull (+$34,5 × 0,15 = +$5,2)
no compensa la pérdida del bear (−$19,1 × 0,35 = −$6,7).

**Normalización honesta:**
- El margen terminal de la base (8,0% post-SBC, 12% adj) ≈ el récord de FY2025 (7,8% / 13,5%) y ≈ el promedio de
  tres años a escala (11,3% adj).
- En dólares es 2,4x ese récord. El uplift es de escala: las ventas pasan de $2.348M a $5.510M (Eucalyptus/M&A
  ~+$0,8B ya en 2026, el resto orgánico al ~12% anual). A margen constante de FY2025 serían $430M; el margen
  agrega +$11M.
- **En conversión de GP la base SÍ supera el récord:** post-SBC/GP pasa de 10,6% (FY25) a 13,9% (FY31), por el
  apalancamiento del G&A ajustado (10,3% de las ventas en el 3T26 → ~6%). Eso NO está demostrado → baja la
  convicción.

## 4bis. Retorno — las DOS métricas + sensibilidad

**Las dos métricas:**
- **E[V] = 0,15·$53,86 + 0,50·$19,33 + 0,35·$0,20 = $17,81/acción.** E[V]/precio 1,34x → **CAGR del valor
  esperado ~6,1%/año** a 5 años.
- **Promedio ponderado de CAGR por escenario: ~−11,1%/año** (bull +32,4%, base +7,9%, bear −56,8%). La cola
  izquierda domina.
- Distribución: 65% de probabilidad de ganar algo (base/bull), pero la base rinde 7,9%/año, bajo el hurdle; 35% de
  pérdida casi total.
- **Pérdida permanente del bear: ~−99%.** Contra el hurdle de satélite (15%), el CAGR del valor esperado queda
  ~9 puntos abajo, y también debajo del mínimo absoluto de 8%.

**Sensibilidad:**

| Supuesto que cambia | E[V] | CAGR |
|---|---|---|
| Múltiplo de la base 11x | $16,26 | 4,2% |
| Múltiplo de la base 15x | $19,37 | 7,9% |
| Bear a 5,9x adj EBITDA (piso Teladoc) | $18,19 | 6,5% |
| Bear a 0,7x EV/ventas (piso Teladoc) | $19,31 | 7,8% |
| Probabilidades 20/45/35 | $19,54 | 8,1% |
| Probabilidades 20/55/25 | $21,45 | 10,1% |
| Base al nivel del management (post-SBC $600M, FCF +$300M) | $21,99 | 10,7% |

Para llegar al 15% hace falta un E[V] de ~$26,65, que con estas piezas solo aparece si el bull pesa ~30% y el bear
~15%. **Ningún ajuste razonable de un solo supuesto lleva el retorno al hurdle.** La frontera entre MANTENER y
RECORTE (8%) sí depende de la P(bull): con 0,20 el precio queda justo en el gatillo; con 0,15 queda arriba.

## 5. Futuro / invertibilidad

**Arquetipo:** plataforma de consumo en crecimiento con un reset de márgenes. Lo trato como "compounder" no
demostrado. El riesgo remanente es de **escala**: ¿se puede crecer sin romper la economía por cliente? No es de
demanda: la gente paga, hay 2,79M de suscriptores.

**Primera inflexión verificable (≤12 meses):** 2S27 con adj EBITDA ≥10% de las ventas y suscriptores creciendo
secuencialmente otra vez, con GP por suscriptor por arriba de $60/mes. Medible en los 10-Q del 2T/3T27.
- Validación de terceros: Novo (mar-2026) y Lilly (nov-2026) eligieron vender en la plataforma.
- Camino financiado al hito: liquidez + revolver alcanzan en la base, con un valle de ~$316M.
- Después del hito hace falta capital: la refinanciación de $1.000M de 2030.

**Test de atraso (cuantificado):** si todo sale bien pero 2 años tarde, el EBITDA post-SBC de 2031 queda en el
nivel base de 2029 ($273M). La nota 2030 se refinancia con el EBITDA todavía bajo (~$650M de deuda nueva).
→ **V ≈ $9,2 (−30% vs $13,25).** El atraso no es neutro: choca con el vencimiento de 2030.

**Supuesto crítico que tumba la tesis:** que el GP por suscriptor vuelva a crecer. Hoy está plano en ~$60/mes
pese al ARPU +30%. Si el modelo de marca + membresía no lo mueve, la base no existe y la estructura de capital
convierte el bear en pérdida casi total.

## 6. Riesgos / red flags

- **Calidad del flujo:** FCF 9M26 +$10,8M reportado contra ~−$389M sin la RPA (cota con la línea llena; el saldo
  vendido vigente no se publica). La línea no está comprometida y renueva cada 364 días.
- **Apalancamiento que el pack no ve:** convertibles $1.402,5M + pasivos de adquisición $733,9M. Deuda neta real
  +$1.424M, no caja neta.
- **Regulatorio/litigios:**
  - Demanda de la FTC + Utah + condado de LA (29-jul-2026; ROSCA/privacidad: el corazón del modelo de
    suscripción), con previsión de $60M. La moción de desestimación se audiciona el 14-ene-2027.
  - Class action por privacidad (Doe) y acción de valores Velanki (1-sep-2026).
  - Investigación de la SEC (feb-2026) sobre declaraciones acerca de semaglutida compuesta.
  - Derivación de HHS al DOJ (feb-2026). Advertencias de la FDA (sep-2025) y restricción anunciada de APIs de
    GLP-1 para compuestos (feb-2026).
  - Investigación de la TGA a Eucalyptus (con indemnidad de los vendedores).
  - Novo desistió de su demanda de patente "sin perjuicio": puede volver a presentarla.
- **Dilución:** SBC 6,2% de las ventas, 19,18M RSUs + 4,06M opciones. Eucalyptus pagable en acciones hasta 19,9%
  de la Clase A (~45M acciones = ~19% de dilución a precios de hoy).
- **Competencia de los proveedores:** LillyDirect y NovoCare cobran lo mismo en su canal y ganan igual. Hims no
  tiene poder de precio en peso.
- **Gobernanza:** control de voto del fundador vía Clase V; plan 10b5-1 del CEO para vender hasta 2,84M acciones
  desde el 15-dic-2026; un director no independiente cobra $3,5M/año en un contrato de marketing; rotación del
  jefe de contabilidad en plena integración.
- **Brechas informativas:**
  - crecimiento orgánico de suscriptores (sin Eucalyptus) no publicado;
  - saldo de receivables vendidos bajo la RPA y no cobrados al 30-sep, no publicado;
  - definiciones del covenant de palanca no verificadas (¿cuentan las convertibles y los pagos diferidos?);
  - modo de pago de las cuotas de Eucalyptus no anunciado;
  - la caída del 24-jul la explico solo con prensa.

## 7. COMPROMISOS

- **Escenarios (FY2031, EBITDA post-SBC en USD, EV/EBITDA, horizonte 5 años en los tres):**
  - **bull:** $950.000.000 × 15,0 · p=0,15 (ancla gr_sales_20_5y).
    - FCF operativo acumulado +$1.691M; cuotas de Eucalyptus $281,6M en acciones (11,3M) + resto en caja.
    - Paga la nota 2030 en caja ($1.000M) sin deuda nueva; SBC +12%.
    - Valor $53,86/acción.
  - **base:** $441.000.000 × 13,0 · p=0,50.
    - FCF operativo acumulado +$894M; $281,6M en acciones (18,8M) + $452,4M de pasivos de adquisición en caja.
    - Deuda nueva $300M en 2030 y repago de $1.000M de la nota 2030; SBC +13%.
    - Caja neta terminal −$248,6M; dilución total +21%.
    - Valor $19,33/acción.
  - **bear:** $80.000.000 × 13,0 · p=0,35.
    - FCF operativo acumulado +$38M; $405M en acciones (45M, tope 19,9%) + $328,9M en caja.
    - Deuda nueva $600M en 2030 y repago de $1.000M; SBC +8%.
    - Valor $0,20/acción (anclado al margen de 2026, UNA penalidad).
- **Flujos para el puente desde el pack (el pack arranca con caja neta de $712,2M porque no ve ni las convertibles
  ni los pasivos de adquisición):** las dos convertibles van como instrumentos NO contados en la deuda del pack
  (cuando no convierten, su principal se resta como deuda). Los $733,9M de pasivos de adquisición se restan del
  FCF del puente y la parte pagada en acciones entra como emisión (valor + acciones), así:
  - bull: FCF del puente $957,1M (= $1.691M − $733,9M) · emisión $281,6M / 11,26M acciones · deuda nueva $0 ·
    repago $1.000M · SBC 0,12 · valor $53,86.
  - base: FCF del puente $160,1M (= $894M − $733,9M) · emisión $281,6M / 18,77M acciones · deuda nueva $300M ·
    repago $1.000M · SBC 0,13 · valor $19,33.
  - bear: FCF del puente −$695,9M (= $38M − $733,9M) · emisión $405M / 45M acciones · deuda nueva $600M ·
    repago $1.000M · SBC 0,08 · valor $0,20.
  - Caja terminal resultante: bull ~$951M, base ~$454M, bear ~$21M. Sin recompras ni dividendos en ningún escenario.
- **Retorno:** E[V] $17,81; CAGR del valor esperado ~6,1%/año contra el hurdle de 15% (satélite); promedio
  ponderado de CAGR −11,1%; pérdida del bear ~−99%.
- **Falsador principal (DURO, vara externa económica, calibrado, NO disparado):** "gross profit GAAP FY2027 <
  $2.000M" (XBRL GrossProfit del 10-K FY2027, ~feb-2028; límite 2028-03-15; período objetivo FY2027).
  - Calibración: mi base implica ~$2.128M ($3.700M × 57,5%), el bull ~$2.250M y el bear ~$1.900M.
  - Vara externa: el consenso de ventas FY2027 ($3.850M, TIKR nov-2026) al GM del 3T26 (57%) implica ~$2.190M; el
    GP pre-giro de FY2025 fue $1.733M.
  - Si el GP no llega a $2.000M, el crecimiento era pass-through y la recuperación de margen de la base queda
    descartada → SALIDA (revisión del PM). Ojo: un M&A grande en 2027 lo inflaría sin probar nada.
  - Hoy no está disparado: el período es FY2027.
  - **Secundario (BLANDO, compuesto):** suscriptores al 30-jun-2027 < 2,65M **Y** ARPU mensual interanual < +10%.
    Erosión de la base de clientes por la competencia de los canales directos. Límite 2027-08-15. REVISIÓN.
  - **Secundario (BLANDO, cualitativo):** resolución de FTC/DOJ/FDA con remedio que restrinja el modelo de
    suscripción/cancelación o el compounding de GLP-1/péptidos, **O** pagos totales por litigios > $200M (contra
    la previsión de $60M). Límite 2027-12-31. REVISIÓN.
  - **Secundario (BLANDO, compuesto):** liquidez < $250M **Y** revolver dispuesto > $100M, **O** RPA no renovada
    en jul-2027. El funding de la transición se rompe. Límite 2027-12-31. REVISIÓN.
- **Clasificación: SATÉLITE.** Negocio real con ingresos recurrentes de $2.870M TTM y camino financiado hasta 2029,
  pero con riesgo de escala, regulatorio y de estructura de capital. No es core (FCF ~0 subyacente negativo,
  apalancado) ni especulativa (no hay riesgo científico; el bull da 4,1x, no 5x). Hurdle 15%.
- **Arquetipo:** compounder (no demostrado). Métrica obligatoria: crecimiento sostenible de ventas a 5 años
  (CAGR FY2026→FY2031), rango **6%-14%** (base ~12%). **El precio exige ~19%** a margen post-SBC de 8% y 13x.
  Insumos de banda: g_exigido 0,19 · g_sost_bajo 0,06 · g_sost_alto 0,14 · precio de referencia $13,25. No uso
  mid-cycle (no es cíclica).
- **Instrumentos:**
  - notas 2030: $1.000M, conversión $70,67, 14.149.300 acciones potenciales, capped call con cap $89,95;
  - notas 2032: $402,5M, conversión $29,53, 13.628.248 acciones potenciales, cap $50,15.
  - Ambas están en el balance como deuda. **El pack no las tiene** (deuda total $0, sin deuda LP en XBRL).
  - Liquidación a elección de la empresa (caja, acciones o combinación).
  - Pasivos de adquisición tipo deuda: pago diferido de Eucalyptus $563,1M y earn-outs $170,8M.
- **Dilución esperada (base):** SBC +13% al terminal; con las acciones de Eucalyptus, +21% total.
- **Factores/drivers:** regulatorio_salud (primario, 1,0: FDA/HHS/FTC/compounding/precios de GLP-1);
  costo_de_capital (0,5: refinanciación de las notas 2030 y RPA no comprometida). Correlaciona con OSCR/aseguradoras
  vía el mismo factor regulatorio, y con Novo/Lilly como proveedores-competidores.
- **Variant perception:**
  - Lo que ve el mercado: el consenso (ventas 2027 $3.850M, adj EBITDA $321M, target promedio ~$26) y los screens
    (como nuestro pack) ven "caja neta $712M, EV $2,4B, FCF yield 9,7%".
  - Dónde no difiero: en 2027 (mi base, $3.700M / $315M, está pegada al consenso).
  - Dónde difiero:
    - (a) **no hay caja neta**: el EV real es ~$4,5B y la deuda neta real +$1,4B;
    - (b) **el FCF reportado se sostiene en factoring**: $433M de receivables vendidos en el 3T a una línea no
      comprometida de 364 días (saldo vigente ≤ $400M, no publicado);
    - (c) **el crecimiento es pass-through** (GP por suscriptor plano), así que la base exige un apalancamiento de
      G&A no demostrado;
    - (d) por (a) el **downside no está acotado por "caja"**: el bear vale ~0.
  - Se resuelve con el 10-K FY2026 (~feb-2027: suscriptores del 4T, GM, uso y renovación de la RPA, modo de pago
    de las cuotas de Eucalyptus) y con el GP de FY2027 contra $2.000M (feb-2028).
- **Checkpoint 12 meses:** ventas FY2027 $3.700.000.000 (período al 2027-12-31).
- **Convicción: 0,30.** Visibilidad baja sobre la economía del modelo de marca; tres frentes regulatorios abiertos;
  la guía de EBITDA se recortó en cada actualización de 2026 (feb → ago → nov); datos de pack rotos; E[V] bajo el
  hurdle y bajo el mínimo absoluto.
- **Zona esperada: RECORTE.**
  - Con E[V] $17,81: compra ≤ ~$8,86 (15% a 5 años) · recorte > ~$12,12 (8% a 5 años) · salida > ~$36,66. El
    precio de $13,25 queda ~9% por encima del gatillo de recorte.
  - El retorno esperado (~6%) no llega ni al mínimo absoluto de 8% una vez que la deuda y los pasivos de
    adquisición entran al puente y el bear se ancla al margen real de 2026. Con P(bull) 0,20 el precio quedaría
    justo en el borde MANTENER/RECORTE.

---

### IREN

# MEMO DE INVERSIÓN — IREN LIMITED (IREN) · deep fiel (método doc 101 + estándar post-ICHR/MKSI) · 2026-12-18

**Frescura:** 10-Q 1T FY27 (period 2026-09-30, accn 0001878848-26-000066, LEÍDO: estados, notas 4/11/13/16/19/20/24/25 y
MD&A), 8-K/EX-99.1 1T FY27 (5-nov-2026), 10-K FY26 (accn 0001878848-26-000052: notas de convertibles, capped calls,
GPU Financing, contrato Microsoft, NVIDIA), 8-K/EX-99.1 FY26 (27-ago-2026), 8-K 1-dic-2026 (AGM), 8-K de la
convertible 2033 (mayo-2026), prensa de dic-2026 (Crypto Briefing 15-dic, Unusual Whales 7-dic) y consenso (Yahoo
Finance, 18-dic-2026). Evidencia central con 44 días: fresca. Data pack 2026-12-18. IREN cierra el FY el 30-jun.

**Barrido de eventos materiales posteriores al último periódico (cito o descarto CADA UNO):**
- **8-K 2026-11-05 (2.02, 9.01) — resultados 1T FY27. CENTRAL, se usa en todo el memo.** Revenue $228M (AI Cloud $200M,
  minería $28M), Adj EBITDA $66M, backlog $20,3B (~2/3 con contrapartes IG), el objetivo de **ARR >$4B se corre de
  fin-2026 a enero-2027 "y puede extenderse a febrero"** (cambio de diseño pedido por el cliente + timing de
  proveedores) y **capex remanente FY27 $15B: $9B con caja/financiación comprometida/prepagos y $6B "objetivo"
  sujeto a condiciones de mercado** (NO comprometido).
- **8-K 2026-12-01 (5.07, 9.01) — AGM del 24-nov-2026.** Aprobó la recompra de acciones bajo los Prepaid Forward y los
  Capped Calls (formalidad australiana para clasificar esos derivados en patrimonio), re-eligió un director, say-on-pay
  aprobado (271M a favor / 40M en contra). **Sin emisión, deuda, M&A ni guía nueva → descartado para el puente**;
  queda como dato de gobierno (ver red flags: compensación).
- **8-K 2026-08-27 (2.02, 9.01) — resultados FY26.** Ya incorporado al 10-K; se usa para la serie FY26 (revenue $707,0M,
  Adj EBITDA $245,7M) y para el "~2 year payback" de los contratos de 3 años a >$20M/MW.
- **Eventos dentro del 10-Q que el barrido de 8-K no captura (materiales):** (a) **ATM post-cierre: 17.374.990
  acciones por ~$630M brutos** después del 30-sep; acumulado del programa de $6B: **76.806.302 acciones / ~$3,7B al
  30-oct** → queda ~$2,3B de cupo; (b) **orden a Dell por ~$6,7B de GPUs (28-sep-2026)**, entregas desde 2S CY2027,
  pago a 30 días del embarque, garantizada por la matriz; (c) compromisos de capital totales **$18.947M** al 30-sep
  (vs $13.810M en junio); (d) **GPU Financing 2.0 ($2,45B, Blue Owl/PIMCO, 9,0%, amortiza en 30 meses): $1,5B sin
  girar, disponible SOLO hasta el 31-dic-2026.**

**Movimiento de precio (>30% en 6 meses — explicado):** $13,70 hoy vs **$40,88 al 30-sep-2026** (precio de cierre que
usa el propio 10-Q para valuar los capped calls) y vs máximo de 52s $70,71 (fecha exacta del máximo NO verificada; el
precio de referencia de la convertible 2033 era $55,15 el 11-may-2026). La caída de −66% desde septiembre tiene causas
documentadas: (1) el 5-nov la empresa corrió el hito de $4B de ARR y reveló un hueco de $6B sin comprometer en el capex
FY27 ("Capital markets have become more selective in the last few weeks", co-CEO, citado por Unusual Whales 7-dic);
(2) venta sectorial de neoclouds en dic-2026 (WSJ: OpenAI "falling short of its internal fourth-quarter revenue
targets"; NVIDIA informó en su 10-Q del 9-dic demoras de neoclouds para levantar capital — esto último vía TIKR, NO
leído en el 10-Q de NVIDIA); (3) dilución continua vía ATM (+50% de acciones en 13 meses). Lo que NO puedo explicar
con documentos: el tramo $70,71 → $40,88 (jun-sep), que atribuyo a la venta sectorial de agosto-septiembre (CoreWeave
pasó de $88B a $41B de market cap según prensa) — **hipótesis, no verificada fecha a fecha.**

---

## 1. Negocio y posición

IREN es un ex-minero de bitcoin (Australia, listado en Nasdaq) reconvertido en **AI Cloud verticalmente integrado**:
es dueño del terreno, de la conexión eléctrica (~5GW asegurados), de los data centers **Y de las GPUs**, y alquila
cómputo (bare metal + servicios gestionados, sumó software con Mirantis en ago-2026). La minería se apaga: $28M de
revenue en el 1T FY27 y "transición sustancialmente completa" para el 31-dic-2026. Capacidad AI Cloud operativa: ~93MW
al 30-sep; programa 2026 = **0,3GW IT que soporta el ARR >$4B**; objetivo 0,8GW IT acumulado para fin de 2027.

**Contratos (la tesis entera):** Microsoft (nov-2025): **~$9,7B a 5 años, 4 tramos de 50MW IT en Childress (Horizon
1-4), 20% del valor prepagado antes de cada entrega y acreditado contra las facturas después del mes 24**; Horizon 1
entregado y aceptado en ago-2026; Horizon 2-4 previstos para 4T CY2026 con períodos de gracia que llegan "al comienzo
del 2T de 2027". NVIDIA (may-2026): ~$3,4B a 5 años. Jul-2026: $2,8B con Prometheus/Perplexity/Together AI; ago-2026:
un "leading frontier AI lab" (no identificado), ampliado post-cierre. Post-cierre también: un contrato a 5 años a
~$22M/MW con **prepago del 90% del capex de GPU** y uno corto a $40M/MW (declaraciones de la empresa en el EX-99.1).
**Backlog $20,3B = RPO (ASC 606) $6.347M + leases (ASC 842) $13.957M** — el contrato de Microsoft se contabiliza como
lease, por eso el RPO del pack ($6,35B) subestima el contratado en ~3x. Mínimos fijos de lease ya comenzados: $1.841M
(≈$363M/año, Horizon 1); el resto del canon de Microsoft depende de disponibilidad (SLA).

**Captura de valor — ¿por qué IREN y no otro?** IREN cobra **$10-22M por MW-año** (Microsoft ≈ $9,7M/MW-año implícito:
$9,7B/5 años/200MW; contratos nuevos de 3 años >$20M/MW según el FY26) contra un modelo de colocation/"shell" (lo que
hacen CIFR, WULF, HUT y CORZ, sus vecinos del cuello) que cobra solo el data center. La diferencia NO es renta
estructural: es **riesgo de GPU** (capex ~$30-35M/MW IT que se deprecia en 5 años — la vida útil contable de "HPC
hardware" es 5 años) y **riesgo de recontratación** al vencer contratos de 3-5 años. Lo que sí es escaso y propio:
potencia conectada a red + terrenos (>5GW asegurados; la "pipeline de >35GW" es especulativa por la propia nota 9 del
EX-99.1). Comparable directo: **CoreWeave** (GPU cloud con backlog IG; Adj EBITDA ~58% de margen según prensa,
Invezz sep-2026, **no verificado contra filing**); también Nebius. Ventaja vs CoreWeave: IREN es dueña de la energía y
los edificios (menor costo de lease, 20 años de vida útil); desventaja: escala, costo de capital (GPU Financing 2.0
al 9,0% y 3.0 al 9,51% vs 5,96% del USPP IG de Microsoft) y concentración (3 clientes = 28%/24%/18% del revenue 1T).

**Respuesta de la oferta / contrafáctico:** la oferta de cómputo IA responde rápido (cada neocloud y cada minero
reconvertido agrega GW; NVIDIA financia demanda — le dio a IREN derechos sobre 30M de acciones a $70 atados a entregas
de GPU). El contrafáctico de la narrativa: si el gasto de los laboratorios de IA se modera (el reporte de OpenAI de dic),
los contratos no-IG (1/3 del backlog: startups de IA) son los primeros en fallar y las GPUs Blackwell compradas en
2026-27 se recontratan a precios menores en 2029-31. **Qué paga el mercado:** el sector neocloud cotiza deprimido
(CoreWeave ~1,1x ventas forward vs 3,3x promedio de un año; IREN ~1,7x vs 5,3x de 3 años — TIKR, 15-dic). **No hay
"normalizado" histórico**: la serie del pack es de un negocio distinto (minería: revenue récord $707M FY26, EBITDA
proxy récord $198M FY25, op income FY26 −$1.047M con $639M de impairments de mineros).

**Reinversión:** recorrido de reinversión enorme (5GW de potencia vs 0,3GW operando) a un retorno unitario que la
empresa dice de "~2 años de payback" sobre capex de GPU a >$20M/MW; Microsoft (a ~$9,7M/MW) rinde mucho menos pero
está financiado al 96% (USPP+DDTL 6,0% + prepago). El límite NO es la demanda declarada sino el **costo y acceso al
capital**.

## 2. Funding y calidad financiera (POR FLUJO + disponibilidad real)

**El flujo operativo positivo es prepago de clientes, no generación.** 10-Q 1T FY27: OCF **+$529M**, de los cuales
**+$645M es variación de deferred revenue** (prepagos) → OCF sin prepagos ≈ −$116M. Capex: PP&E **$2.131M + GPUs
("Payments for computer hardware") $2.693M** = $4.824M (más $337M de depósitos y $65M de intangibles) → **FCF del
trimestre ≈ −$4,3B**. FY26: OCF +$2.100M con **+$1.842M de deferred revenue**; capex PP&E $2.998M + GPUs $1.335M →
FCF FY26 ≈ −$2,23B. **TTM (oct-25→sep-26): OCF $2.487M (prepagos +$2.465M → OCF ex-prepagos ≈ +$22M), capex PP&E
$4.949M + GPUs $3.928M = $8.877M → FCF TTM ≈ −$6,39B.** La caja se fondeó con: acciones $4.743M (FY26) + $498M (1T),
convertibles $6.300M netos (FY26), GPU financing $938M (FY26) + $2.360M (1T). Revenue TTM $695M; Adj EBITDA TTM ≈
$220M ($245,7M − $92M + $66M); SBC $106M en el trimestre (excluido del Adj EBITDA).

**Balance al 30-sep-2026:** caja $3.522M + **caja restringida $2.256M** (escrow del USPP y garantías; el pack NO la
cuenta) ; deuda principal **$10.041M** (convertibles $6.746M + GPU Financing 2.0 $947M + 3.0 $355M + DDTL $409M + USPP
$1.571M + otros $14M) + leasing financiero $311M; deferred revenue $2.544M (de los cuales $2.096M son prepagos de
leases — Microsoft — que se acreditan contra facturas desde el mes 25: es una obligación de servicio "debt-like" que
reduce caja futura). Deuda neta de la empresa (con restringida, sin leases): $4.430M. **Vencimientos de principal:
resto FY27 $723M, FY28 $1.059M, FY29 $821M, FY30 $733M**; la GPU Financing 2.0 amortiza en 30 meses por tramo (cada
giro nuevo suma ~$40M/mes de amortización por cada $1,2B).

**Disponibilidad REAL de fuentes (no la foto):**
- Comprometidas sin girar: DDTL $1.132M (giró $388M el 1-oct) + USPP $525M (T4) + **GPU 2.0 $1.500M que vence como
  disponibilidad el 31-dic-2026** — todas sujetas a condiciones precedentes (aceptación de tramos de Microsoft para el
  GPU 1.0; aceptación de GPUs en Mackenzie para el 2.0).
- ATM: ~$2,3B de cupo remanente del suplemento de $6B, pero **a $13,70 eso son ~170M de acciones (+40%)** — es una
  fuente "disponible" solo al costo de una dilución masiva; no la cuento como financiación sana.
- Prepagos de clientes: reales y crecientes (45-55% del capex de GPU en contratos recientes, 90% en el nuevo de 5 años)
  — es la mejor fuente y la más incierta en monto.
- Covenants: las garantías de GPU 2.0/3.0 **no tienen covenants financieros de mantenimiento sobre IREN**; el GPU 1.0
  (SPV non-recourse) exige DSCR mínimo; GPU 3.0 tiene cross-acceleration si se acelera deuda de IREN >$500M; la matriz
  garantiza la deuda de un tramo si Microsoft lo termina y no se recoloca ("Remarketing Right guarantee").
- Usos comprometidos: **$18.947M de compromisos** (con flexibilidad parcial de cancelación con cargos) incluida la orden
  Dell de $6,7B pagadera al embarque desde 2S CY2027.

**Test de atraso (CUANTIFICADO, "todo sale bien pero 2 años tarde"):** si el ARR se queda ~2 años cerca del nivel
operativo actual (~$1B de ARR operativo según el EX-99.1), el EBITDA ajustado ronda $0,3-0,5B/año contra intereses
~$0,4-0,6B/año + amortizaciones ~$1,0B/año + compromisos de capex ~$15B en 24 meses. Fuentes: caja+restringida $5,8B
+ comprometido sin girar $3,2B (con CPs, y $1,5B que vence el 31-dic) + ATM ~$2,3B = **~$11,3B teóricos contra
~$17-18B de usos → hueco ~$6-7B** que solo se cierra con cancelación de órdenes (cargos), deuda nueva cara o equity
a precios deprimidos (dilución >50%), o una reestructuración de las convertibles no garantizadas ($6,75B, 2029-2033).
**El test de atraso FALLA**: el atraso no mata la empresa automáticamente (sin covenants de mantenimiento en la
matriz), pero transfiere el valor del accionista a nuevos financistas. Precedente del propio cuello: Core Scientific
(CORZ) entró en Chapter 11 en dic-2022 por financiación de equipos en un valle.

## 3. Valuación que exige el precio

- Precio $13,70; **−80,6% desde el máximo de 52s ($70,71)**, −66% desde $40,88 (30-sep); mín 52s $11,07.
- Acciones 424.357.381 (30-oct-2026; las ventas ATM de nov-dic no están publicadas → brecha). Market cap ~$5,81B.
- **EV corregido ~$9,76B** = mcap $5,81B + deuda $9,90B (contable) + leases $0,31B − caja $3,52B − restringida $2,26B
  − ATM de oct $0,62B (acciones ya en el conteo, caja no). **El EV del pack ($12,19B) sobreestima ~$2,4B** (excluye la
  restringida y la caja del ATM de oct, que corresponden a deuda y acciones que sí cuenta). Con el deferred revenue de
  leases como obligación: EV "cargado" ~$11,9B.
- Múltiplos: EV/revenue TTM ~14x; EV/Adj EBITDA TTM ~44x (sin sentido en plena rampa); P/E GAAP negativo (consenso EPS
  FY27 −$3,45, FY28 +$0,45 → ~30x FY28). Forward: consenso revenue FY27 (jun-27) **$2,32B** y FY28 **$7,24B** (Yahoo,
  20/19 analistas, 18-dic); EV/revenue NTM ~2,7x; EV/mi Adj EBITDA NTM base (dic-26→sep-27 ≈ $1,53B) ~6,4x; EV/ARR
  objetivo ($4B) ~2,4x.
- **Qué exige el precio:** para rendir 20%/año a 3 años (hurdle especulativa) el valor por acción en dic-2029 debe ser
  ~$23,7; con mi conteo base (706,5M de acciones) y deuda neta base ($13,6B), eso exige un EV ~$29,9B → **Adj EBITDA
  ~$5,0B a 6x** en CY2029 (≈ 0,6GW IT operando a ~$13M/MW y 62% de margen). Exige ejecutar el doble de la capacidad
  hoy financiada sin dilución adicional mayor a la del base. Tasa base: megaproyectos on-time Y on-budget ~8%
  (Flyvbjerg) — y esto es una cadena de megaproyectos.
- **"Funded-only" (lo que vale lo que ya está financiado):** solo el programa de 0,3GW (Microsoft + resto del ARR de
  $4B), ~$3,74B de revenue × 62% = $2,32B de EBITDA × 6x = EV $13,9B; deuda neta terminal ~$8,05B tras completar el
  programa (incluye ~$1,8B de equity para cubrir amortizaciones); ~642M de acciones → **~$9/acción**. El precio de hoy
  ($13,70) paga ~$4,7/acción (~$2B) por la expansión + la cartera de potencia. El mercado NO está pagando cero por el
  crecimiento; está pagando un crecimiento muy descontado por el riesgo de financiación.

## 4. Escenarios — TABLAS por período × escenario (Adj EBITDA definición de la empresa, ex-SBC; horizonte 3 años, terminal = run-rate CY2029; EV/EBITDA)

**Convenciones del puente (todas en USD, misma fecha 30-sep-2026):** deuda neta inicial del pack $6,375B (deuda contable
$9,897B − caja $3,522B). **Ajuste de reconciliación R = +$2,565B** que va DENTRO del FCF acumulado de cada escenario:
+$2,256B caja restringida + $0,62B caja del ATM de octubre − $0,311B leasing financiero (deuda real neta inicial =
$3,81B). El FCF incluye TODO el capex (PP&E + GPUs), intereses en caja, prepagos nuevos y el **crédito de prepagos ya
cobrados** ($2,4B en el horizonte, incluye el residual de Microsoft a 2029 tratado como obligación). La dilución SBC se
modela aparte (RSUs vigentes 40,2M = 9,5% del conteo + grants futuros).

**BASE (p=0,50)** — el ARR de $4B llega en 1T CY2027 (tarde vs. enero); la expansión se hace a medias: **0,55GW IT
operando en 2028** (vs 0,8GW objetivo para fin de 2027), precio mixto ~$13M/MW realizado, margen Adj EBITDA 62%
(el segmento AI Cloud ya tiene 86% de margen bruto antes de costos de sitio; el gasto operativo en caja es $118M/trim).
| Período | Ventas | Adj EBITDA | Intereses | Prepagos nuevos / crédito | Capex | FCF | Emisión | Deuda neta real (fin) |
|----|----|----|----|----|----|----|----|----|
| 2T-4T FY27 | $1.750M | $910M | −$550M | +$1.500M / −$150M | −$10.000M | −$8.390M | $1.800M | $10.400M |
| FY28 | $5.000M | $2.900M | −$850M | +$800M / −$550M | −$6.500M | −$4.300M | $1.200M | $13.500M |
| FY29 | $6.800M | $4.000M | −$850M | +$200M / −$700M | −$2.500M | +$50M | 0 | $13.450M |
| 2S CY29 | $3.600M | **$2.232M (run-rate $4.464M)** | −$350M | 0 / −$1.000M | −$1.000M | −$120M | 0 | $13.570M |
(capital de trabajo/impuestos −$300M en total). FY27 completo = $1.978M de ventas (vs consenso $2,32B). **FCF acumulado
−$12,76B** (+R → −$10,195B en el campo estructurado); emisión **$3,0B a ~$14 = 214,3M acciones**; deuda nueva $10,16B
(sin girar comprometida $3,16B + GPU financing nueva ~$7,0B) y repago $5,5B; caja mínima terminal ~$1,0B. SBC 16%.
Terminal: **$4.464M × 6,0x = EV $26,78B** − deuda neta $13,57B + $0,445B de las convertibles 2029/2030 que convierten
(capped calls a $20,98/$25,86 neutralizan las acciones) = equity $13,66B / 706,5M acciones → **~$19,3/acción**.
Múltiplo 6x: el D&A de GPUs (vida 5 años) se come ~70% del EBITDA → 6x EBITDA ≈ 20x EBIT; por encima del ~4-5x en que
estimo que cotiza hoy el grupo neocloud deprimido (derivado de ~1,1x ventas forward de CoreWeave con su deuda —
**estimación propia, no verificada**) y debajo de los 10x+ de la euforia 2025-26.

**BULL (p=0,15)** — 0,8GW IT a mediados de 2028 (6-9 meses tarde), precios ~$19M/MW en lo nuevo, prepagos cubren
~50% del capex de GPU, revenue run-rate CY2029 $12,4B, margen 66%:
| Período | Ventas | Adj EBITDA | Capex | FCF | Emisión | Deuda neta real (fin) |
|----|----|----|----|----|----|----|
| 2T-4T FY27 | $2.050M | $1.100M | −$12.000M | −$9.300M | $2.000M | $11.110M |
| FY28 | $7.400M | $4.600M | −$13.000M | −$7.850M | $1.000M | $17.960M |
| FY29 | $11.000M | $7.100M | −$5.000M | +$950M | 0 | $17.010M |
| 2S CY29 | $6.200M | **$4.092M (run-rate $8.184M)** | −$1.500M | +$990M | 0 | $16.020M |
FCF acumulado −$15,21B (+R → −$12,645B); prepagos nuevos +$6,0B; intereses −$3,4B; emisión $3,0B a ~$25 = 120M
acciones; deuda nueva $19,16B / repago $7,47B; SBC 14%. Terminal **$8.184M × 7,5x = EV $61,4B**; convierten las 2029,
2030, 2032, 2033(jun) y 2033(dic) (los capped calls neutralizan casi toda la dilución hasta $82,24/$110,30) y NVIDIA
ejerce 30M a $70 (+$2,1B) → **~$81/acción**. Ancla: `mega_ontime_onbudget` (~8%); el bull ya admite 6-9 meses de
atraso, por eso P=0,15 (<2x la tasa base).

**BEAR (p=0,35)** — la tesis FALLA por financiación + demanda: el ARR de $4B llega recién a mitad de 2027 (créditos
por el cambio de diseño de Microsoft, proveedores), el sector se enfría (clientes no-IG recortan), la expansión se
cancela casi entera (cargos por la orden Dell) y la empresa queda con **0,4GW** a ~$11M/MW realizado ($4,4B de revenue
run-rate) y 59% de margen. Equity forzado a precios de valle.
| Período | Ventas | Adj EBITDA | Capex | FCF | Emisión | Deuda neta real (fin) |
|----|----|----|----|----|----|----|
| 2T-4T FY27 | $1.200M | $500M | −$8.000M | −$7.500M | $2.000M | $9.310M |
| FY28 | $3.200M | $1.750M | −$3.300M | −$2.850M | $1.600M | $10.560M |
| FY29 | $4.100M | $2.350M | −$500M | +$300M | 0 | $10.260M |
| 2S CY29 | $2.200M | **$1.300M (run-rate $2.600M)** | −$200M | −$250M | 0 | $10.510M |
FCF acumulado −$10,30B (+R → −$7,735B); prepagos nuevos solo +$1,0B; intereses −$2,6B; **emisión $3,6B a ~$6,5 =
553,8M acciones** (más que duplica el conteo); deuda nueva $6,16B / repago $5,0B; SBC 20%. Terminal **$2.600M × 5,0x
= EV $13,0B** − deuda neta $10,51B = $2,49B / 1.063M acciones → **~$2,3/acción (−83%)**. Las convertibles no
convierten (quedan como deuda). Múltiplo 5x (no 6x) porque en dic-2029 al contrato de Microsoft le quedan ~1,5 años y
la flota Blackwell tiene 3 años: es la misma métrica con menor duración contratada remanente; con 6x el bear sube a
~$4,8. Anclaje del bear: no hay "peor año" comparable de este negocio; el ancla es el peor episodio real del cuello
(CORZ, Chapter 11 dic-2022, financiación de equipos en el valle) y el piso de valuación actual del grupo.

**Reconciliación métrica obligatoria ↔ escenarios (infra):** la métrica del arquetipo es la **cobertura del EV con
contratos IG**: backlog IG ≈ 2/3 × $20,3B ≈ $13,5B de revenue → margen de sitio ~75% → ~$10,1B → valor presente al
8% ~$8,2B; neto del capex pendiente para entregar esos contratos (~$2,7B: GPUs de Horizon 2-4 y obra) → ~$5,5B.
**Cobertura = $5,5B / EV $9,76B ≈ 0,56 (0,45 contra el EV del pack; 0,85 sin netear capex) → rango 0,45-0,85.** En
valor por acción, lo contratado-y-financiado ("funded-only") vale ~$9 vs **E[V] de escenarios ~$22,7: diferencia
+150% (>20%)**. Explicación: los escenarios suman (a) el 1/3 no-IG del backlog y (b) la expansión de 0,3→0,55GW
(base) / 0,8GW (bull), que NO está contratada ni financiada. Ese uplift es EXPANSIÓN, no normalización: el EBITDA
terminal base ($4,46B) es 22x el récord histórico del pack ($198M) y solo ~$2,3B de él está respaldado por contratos.
**Mis escenarios son más optimistas que mi propia métrica obligatoria → baja la convicción.**

## 4bis. Retorno — LAS DOS métricas (+ sensibilidad)

- **E[V] = 0,15·$81,3 + 0,50·$19,3 + 0,35·$2,3 = ~$22,7/acción** (puente determinista: bull $81,31, base $19,33, bear
  $2,34). E[V]/precio 1,66x → **CAGR del valor esperado ~18,3%/año** a 3 años.
- **Promedio ponderado de los CAGR por escenario: ~2,7%/año** (bull +81%, base +12%, bear −44%). La brecha entre ambas
  métricas es la firma power-law: el valor esperado lo sostiene el 15% de bull.
- **Hurdle especulativa 20% → el CAGR del valor esperado (18,3%) queda APENAS por DEBAJO.** Pérdida permanente del bear:
  −83% (p=0,35).
- **Sensibilidad:** múltiplo base 5x → E[V] ~$19,2 (11,9%/año); múltiplo base 7x → ~$25,9 (23,6%); P(bear) 0,25 /
  base 0,60 → ~$24,4 (21,2%); P(bull) 0,10 con P(bear) 0,40 → ~$18,7 (11,0%); bear a 6x → +$0,9 de E[V]. **La zona pivota sobre el
  múltiplo terminal del base y sobre P(bear)**: con inputs razonables oscila entre 11% y 24%.

## 5. Futuro / invertibilidad

- **Primera inflexión verificable (≤24m):** ARR operativo >$4B (Horizon 2-4 aceptados por Microsoft + B300 refrigerados
  por aire comisionados) en ene-feb 2027 → revenue del 4T FY27 (abr-jun 2027) de ~$0,85-1,0B. Validación de terceros:
  aceptación de Microsoft (dentro del período de gracia que vence al comienzo del 2T CY2027) y NVIDIA Exemplar Cloud
  (ya obtenido en Horizon 1). **Financiado** (los $9B comprometidos cubren el programa de 0,3GW, sujeto a CPs).
- **Segunda inflexión (la que da el upside):** contratar y FINANCIAR la expansión a 0,8GW — hoy con $6B sin comprometer
  en FY27 y más en FY28; depende de prepagos (90% en el último contrato) y GPU financing nuevo a ~9%.
- **Tracción 3/4:** contratos vinculantes take-or-pay con prepagos, 2/3 del backlog IG, $200M/trimestre de revenue AI
  Cloud recurrente ya facturado.
- **Supuesto crítico no verificado:** que IREN pueda financiar la expansión sin emitir equity masivo por debajo de ~$12,
  y que los precios por MW se sostengan al recontratar (2028-31) con GPUs de una generación anterior.
- **Test de atraso:** FALLA (ver §2): 2 años de atraso = hueco de ~$6-7B → dilución >50% o reestructuración.
- **Dependencia de política pública:** baja-media (proceso de interconexión de cargas grandes de ERCOT para Sweetwater
  2GW — "conditional inclusion in Batch Zero"; no afecta el programa de 0,3GW).

## 6. Riesgos / red flags

- **Financiación (el riesgo #1):** FCF TTM −$6,4B, compromisos $18,9B, $6B sin comprometer en FY27, mercados "más
  selectivos"; GPU 2.0 ($1,5B) vence como disponibilidad el 31-dic-2026; dependencia del ATM a precios de valle.
- **Dilución:** acciones +50% en 13 meses (282,9M al 30-sep-2025 → 424,4M al 30-oct-2026); 193,99M de acciones
  antidilutivas excluidas del EPS (convertibles 127,2M, RSUs 31,7M, NVIDIA 30M, opciones 5,1M). Convertibles 2029/2030
  ($445M) ya cumplieron el gatillo de precio (conversión a $13,64/$16,81, cerca del precio actual).
- **Compensación / gobierno:** 9.099.328 RSUs a CADA co-CEO el 1-jul-2026 ($276M de valor justo cada uno); SBC $106M en
  el trimestre; los hermanos Roberts tienen acciones Clase B con 15 votos por acción ordinaria que poseen (control).
- **Concentración:** 3 clientes = 70% del revenue 1T; Microsoft + NVIDIA = "mayoría sustancial" del contratado.
- **Ejecución / contrato Microsoft:** cambio de diseño de red pedido por Microsoft "en paralelo con discusiones sobre
  fechas de entrega y la aplicación y pago de fees, créditos y reembolsos" — riesgo de créditos; garantía de la matriz
  si Microsoft termina un tramo financiado.
- **Riesgo de activo:** GPUs depreciadas a 5 años; recontratación 2029-31 contra generaciones nuevas (Rubin).
- **Calidad del dato del pack (para auditoría):** ver COMPROMISOS/brechas — FCF, capex, liquidez, RPO y dilución del pack
  están mal para este nombre.
- **Brechas informativas:** conteo de acciones posterior al 30-oct (ATM de nov-dic no publicado); identidad del
  "frontier AI lab"; términos del contrato a $22M/MW con 90% de prepago (monto); múltiplos de CoreWeave/Nebius no
  verificados contra filings; fecha del máximo de 52s; no hay consenso de EBITDA disponible. Ninguna página web leída
  contenía instrucciones dirigidas al analista.

## 7. COMPROMISOS

- **Escenarios (horizonte 3 años, terminal = run-rate Adj EBITDA CY2029, EV/EBITDA, USD):**
  - bull: $8.184.000.000 × 7,5 · p=0,15 · ancla `mega_ontime_onbudget` · FCF acum (incl. R) −$12.645.000.000 · emisión
    $3.000.000.000 / 120.000.000 acciones · deuda nueva $19.160.000.000 · repago $7.470.000.000 · SBC 14% · valor
    ~$81,3/acción.
  - base: $4.464.000.000 × 6,0 · p=0,50 · FCF acum (incl. R) −$10.195.000.000 · emisión $3.000.000.000 / 214.300.000
    acciones · deuda nueva $10.160.000.000 · repago $5.500.000.000 · SBC 16% · valor ~$19,3/acción.
  - bear: $2.600.000.000 × 5,0 · p=0,35 (juicio propio, confianza baja-media: precedente CORZ 2022 + hueco de $6B en un
    mercado de crédito cerrado) · FCF acum (incl. R) −$7.735.000.000 · emisión $3.600.000.000 / 553.800.000 acciones ·
    deuda nueva $6.157.000.000 · repago $5.000.000.000 · SBC 20% · valor ~$2,3/acción.
  - "R" = +$2.565.000.000 de reconciliación con el pack (caja restringida + caja del ATM de octubre − leasing
    financiero), explicitado arriba.
  - Caja neta terminal base: −$13.570.000.000. Dilución SBC baseline 16%.
- **E[V] ~$22,7; E[V]/precio 1,66x; CAGR del valor esperado ~18,3% vs hurdle 20% (especulativa); promedio ponderado de
  CAGR ~2,7%; pérdida bear −83%.**
- **Falsador principal (DURO, vara externa económica, calibrado, NO disparado):** "revenue FY2027 (jul-26→jun-27, XBRL
  Revenues del 10-K) < $1.600.000.000". Calibración: base $1.978M, consenso $2,32B, bear ~$1.430M; el 1T ya aportó $228M
  → hacen falta $1.372M en 2T-4T (el base pone $1.750M). Debajo de $1,6B el ARR de $4B se corrió más de un trimestre y
  el camino base queda descartado. Vara: consenso FY27 $2,32B (Yahoo, 20 analistas, 18-dic-2026) y el propio objetivo de
  ARR >$4B a ene-feb 2027. Fecha límite 2027-09-15. Consecuencia: RECORTE_50 (despierta al PM).
  - secundario (BLANDO, hito de tercero): Microsoft NO acepta los tres Horizon 2-4 antes del 2027-04-30 (fin de los
    períodos de gracia "al comienzo del 2T CY2027"), o ejerce créditos/terminación sobre un tramo → REVISION.
  - secundario (BLANDO, compuesto de financiación): antes del 2027-06-30 IREN emite más de $2.500M de equity a un precio
    promedio < $12 **O** el conteo de acciones supera 600M **O** deja vencer el cupo de GPU Financing 2.0 sin reemplazo
    con > $1.000M sin girar → REVISION (la expansión pasó a financiarse con dilución de valle).
  - secundario (BLANDO, económico): margen bruto del segmento AI Cloud (definición de la empresa) < 75% en DOS
    trimestres consecutivos (86% hoy) → el precio por MW no se sostiene → REVISION.
- **Clasificación: ESPECULATIVA** — la primera inflexión (0,3GW / $4B ARR) está financiada y contratada, pero el valor
  del accionista por encima de ~$9 depende de una expansión SIN financiar en un mercado de capital cerrado, con
  apalancamiento alto y 35% de probabilidad de pérdida ~−83%. Hurdle 20%. Carril chico.
- **Arquetipo: infra** (FCFE/revenue contratado). Métrica obligatoria: cobertura del EV con contratos IG (valor presente
  del margen contratado IG neto de capex pendiente / EV), **rango 0,45-0,85**; extremo bajo 0,45.
- **Instrumentos:** convertibles (todas en la deuda del pack, settlement a elección de IREN): 2029 $233M conv $13,64
  (17,08M acc., cap $20,98); 2030 $212M conv $16,81 (12,61M acc., cap $25,86); 2031 $1.000M conv $85,63 (11,68M, cap
  $120,18); 2032 $1.150M conv $51,40 (22,37M, cap $82,24); 2033(jun) $1.150M conv $51,40 (22,37M, cap $82,24);
  2033(dic) $3.000M conv $73,07 (41,06M, cap $110,30). Total 127,2M acciones potenciales. NVIDIA Investment Rights:
  30M acciones a $70 (vencen may-2031, se habilitan con entregas de GPU). Prepaid forwards (~8,9M acciones a recibir
  al vencimiento 2029/2030): favorables, no modelados.
- **Factores/drivers:** ai_datacenter_capex (primario), costo_de_capital (secundario). Correlaciona con CoreWeave,
  Nebius y el cuello de mineros reconvertidos (CIFR, WULF, HUT, CORZ, GLXY) y con los proveedores de capex IA.
- **Checkpoint 12m:** revenue CY2027 (ene-dic 2027) ~$3.600.000.000 (base).
- **Variant perception:** el consenso (FY27 $2,32B / FY28 $7,24B) es MÁS alcista que mi base en la rampa ($1,98B /
  $5,0B): espero más atrasos (diseño de Microsoft, proveedores, financiación). Donde difiero del PRECIO: los screens ven
  un EV de ~$12B y un FCF de −$0,9B (pack) cuando el EV real es ~$9,8B pero el FCF real TTM es −$6,4B — la empresa está
  más líquida y a la vez quema mucho más de lo que muestran los datos agregados. Mi E[V] queda algo por encima del
  precio (1,66x) pero **sin diferencia suficiente con lo que el mercado ya descuenta para superar el hurdle**: el
  mercado descuenta el backlog hasta que IREN demuestre que puede financiar la obra, y yo coincido en que ese es el
  riesgo central. Se resuelve con: aceptación de Horizon 2-4 (abr-2027), revenue del 3T/4T FY27, y el cierre (o no) de
  los $6B de financiación sin dilución de valle (10-Q de feb y may 2027).
- **Convicción: 0,28** (contratos reales y potencia escasa, pero el upside depende de capital no comprometido, los
  escenarios superan a la métrica obligatoria en +150%, y el retorno esperado queda justo bajo el hurdle).
- **Zona esperada: MANTENER** (E[V] ~$22,7 → compra ≤ ~$13,1 a 20%/3a; recorte ~$18,0; precio $13,70 apenas por encima
  del gatillo de compra).
- **Problemas de DATOS del pack (para auditoría):** (1) `cash_used_ops` es en realidad flujo operativo POSITIVO (+$2.100M
  FY, +$529M trim.) y está inflado por prepagos (deferred revenue +$1.842M FY26); (2) `capex` excluye "Payments for
  computer hardware" (GPUs: $1.335M FY26, $2.693M 1T FY27) → `fcf` −$898M vs real −$2,23B (FY26) y −$6,39B TTM;
  `cash_runway_months` 47 es irreal; (3) `liquidez` excluye caja restringida $2.256M (escrow de deuda que SÍ está en
  `deuda_total`) → deuda neta y EV sobreestimados ~$2,3B (más $0,62B de caja del ATM de octubre cuyas acciones ya están
  en el conteo de Yahoo); (4) leasing financiero $311M fuera de la deuda; (5) `rpo` $6,35B omite $13,96B de leases
  contratados (Microsoft) → `ev_rpo`/`backlog_coverage` engañosos; (6) `dilucion_12m_pct` 7,55% (ventana ene-abr) vs
  dilución real ~+50% en 13 meses; (7) `shares_outstanding` duplicado (Yahoo 424,4M vs XBRL may-2026 357,4M); (8)
  `operating_income_loss` FY incluye $639M de impairments de mineros (no es base de normalización); (9) la serie
  histórica (minería) no sirve para normalizar el negocio de AI Cloud.

---
