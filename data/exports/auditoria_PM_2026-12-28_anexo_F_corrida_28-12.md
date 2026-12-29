# Anexo F — Corrida del PM del 28-12-2026 (la primera con el cupo semanal renovado)

Fuentes: `data/ledger_decisiones_v2.jsonl` (decisiones, textual), `data/paper_v2.db` (fills), `data/alertas_pm_v2.json`
(alertas que verá la próxima corrida) y `llm_calls` (costo). Es la corrida que siguió al armado del paquete: el
operador decidió esperarla para que la auditoría incluya una decisión con cupo libre.

## F.1 Contexto

- **Por qué despertó.** Ciclo diario de las 21:50 UTC, con dos motivos:
  1. "034020.KS entró a RECORTE";
  2. "se renovó el cupo semanal de operaciones: tu corrida del 2026-12-27 decidió con el cupo agotado (5 de 5
     sesiones), así que no podía comprar ni aumentar; esta semana sí". Es el motivo nuevo del commit 6cb1f75; esta
     es su primera vez en vivo.
- **Qué leyó.** Un input armado igual que el del anexo B, con tres diferencias:
  - precios del cierre del 28-12 (el anexo B se capturó a las 16:51 UTC);
  - los dos motivos de arriba;
  - nada más: las fichas eran las mismas 92 del anexo D. Los cinco deeps de esa noche (F.4) entraron después.
  
  El input exacto de la corrida no se guarda. El anexo B es la referencia más cercana.
- **Lo que el PM NO tenía a la vista.** La cartera que había dejado escrita el 27-12 (SAVE.PA 4%, DLO a 5%, CSU a
  ~11%, WATR.L ~2%, caja ~61%; anexo C, corrida del 27-12). El input muestra la última decisión por nombre (para
  SAVE.PA y WATR.L, "caja" con su tesis), no la cartera deseada de la corrida anterior.
- **Costo:** PM $3,34 (2 llamadas) + Auditor $0,60 (2 llamadas) = $3,94. API de diciembre: $182,30 de $200.

## F.2 Qué ejecutó el paper (hechos)

| Nombre | Autorizado | Fill | Peso real después |
|---|---|---|---|
| DLO | 3,0% → 5,0% | compra de 164 acciones a $12,82 ($2.102) | 5,0% |
| WATR.L | 0 → 2,0% | compra de 634 acciones a $3,26 ($2.065) | 2,0% |
| CSU.TO | 9,5% → 11,0% | **sin fill** | **9,5%** |

- **CSU.TO no se ejecutó.** Una acción vale ~US$1.963, es decir 1,9% del NAV del paper (US$103.383). Los pesos
  ejecutables son 9,5%, 11,4% y 13,3%; el 11% queda en 9,5%. El paper dejó la alerta "autorizado 11.0%, queda 9.5% por
  acciones enteras (1 acción = 1.9% del NAV) — si querés otro peso, elegí uno que se pueda ejecutar", que el PM verá
  en la próxima corrida. Pasó lo mismo el 24-12 (autorizado 11%, quedó 9,5%; anexo C).
- **El ledger registra lo autorizado, no lo ejecutado.** Para CSU.TO dice `peso_resultante` 11% y `ejecutada=True`, y
  la caja final de la cartera figura en 64,5%. Según el paper, la caja real quedó en ~66,0% (US$68.220 de US$103.383).
- **Cartera real después de la corrida:** CSU.TO 9,5% · DLO 5,0% · INTR 4,5% · AG1.DE 3,0% · ITECH.ST 3,0% · WATR.L
  2,0% · ICHR 2,0% · SMCI 1,9% · IREN 1,6% · MKSI 1,5% · caja ~66,0%.

## F.3 Alertas que quedaron para la próxima corrida

- WATR.L: entrada fuera de zona COMPRA (dato; se mide aparte).
- Auditor, ronda final sin respuesta: WATR.L (media), CSU.TO (media) y SMCI (media). Textos completos en F.5.
- CSU.TO: el redondeo por acciones enteras de F.2.

## F.4 Después de la corrida (el PM no lo vio)

El goteo de deeps corrió esa noche, después de la decisión, y procesó la cola: ELMT y UAMY (las dos que el Discovery
había rechazado por error), ERO y NRG (fichas en revisión por evento) y PRIM (pedido del PM). El Verificador dio PASS
en los cinco.

| Nombre | Zona | E[V] / precio | Retorno anual del E[V] vs mínimo |
|---|---|---|---|
| ELMT | RECORTE | $17,52 / $22,55 | −6,1% vs 15% |
| UAMY | SALIDA | $1,62 / $3,12 | −15,1% vs 20% |
| ERO | RECORTE | $20,21 / $19,95 | +0,4% vs 15% |
| NRG | MANTENER | $135,7 / $107,72 | 8,0% (9,9% con dividendos) vs 12% |
| PRIM | RECORTE | $87,2 / $75,35 | ~5% vs 15% |

Los cinco Analistas marcaron problemas del data pack, que corrigieron dentro del deep:
- **Preferidas fuera del EV:** ELMT (preferida de US$450M del Departamento de Guerra) y NRG (Serie A de US$650M).
- **FCF viejo o del perímetro anterior:** ELMT (el pack usa FY2025; el FCF de los últimos 12 meses es ≈ −US$58M), PRIM
  (FY2025; el de los últimos 12 meses es US$37,6M y sin la venta de cuentas por cobrar da negativo), NRG y ERO (incluye
  un adelanto de US$50M de Royal Gold).
- **Otros:** UAMY (la liquidez no cuenta US$20,9M en bonos del Tesoro), ELMT (5,68M penny warrants fuera del conteo),
  ERO (figura "sin SEC" aunque presenta 40-F/6-K).

Hoy hay 95 fichas: 92 VIGENTE y 3 EN_REVISION.

## F.5 La corrida, textual

## Corrida 2026-12-28 22:01 UTC (ciclo 2026-12-28)

**Caja:** previa 70.0% → final 64.5% · operar_ahora=True · clip=none

**Cartera previa:** CSU.TO 9.5%, INTR 4.5%, AG1.DE 3.0%, ITECH.ST 3.0%, DLO 3.0%, ICHR 2.0%, SMCI 1.9%, IREN 1.6%, MKSI 1.5%

**Cartera deseada (PM):** CSU.TO 11.0%, DLO 5.0%, INTR 4.5%, AG1.DE 3.0%, ITECH.ST 3.0%, ICHR 2.0%, WATR.L 2.0%, SMCI 1.9%, IREN 1.6%, MKSI 1.5%

**Cartera autorizada (gate):** CSU.TO 11.0%, DLO 5.0%, INTR 4.5%, AG1.DE 3.0%, ITECH.ST 3.0%, ICHR 2.0%, WATR.L 2.0%, SMCI 1.9%, IREN 1.6%, MKSI 1.5%

### Razón de la decisión de cartera (PM)

RE-DECISIÓN TRAS EL AUDITOR. (1) MTX.DE: acepto la objeción y paso de comprar 3% a caja 0% hasta el desenlace de Melrose (Rule 2.6 hasta el 15-ene). Es la misma vara que aplico a ELIX.L, y la ficha no cuantifica un bear con oferta dilutiva. (2) CSU.TO: acepto en parte. Subo a 11% y no a 13%. El bear en precio (volver al mínimo de 52 semanas, −22%) cuesta 2,4% del NAV, y el dato que más mueve P(bear), el orgánico de mantenimiento del 4T26 en marzo, queda para decidir los últimos 2pp. (3) DLO: refuto y mantengo 5%. El bear ya modela perder un cliente >10%, y la sensibilidad del memo muestra que el caso adverso del dato de marzo (compresión −15%) todavía rinde ~14,5%. El dato no es binario, a diferencia de Melrose o ICG. Ajusté la regla de recorte al refutador del memo (GP/TPV <0,60% Y gross profit <+15%). WATR.L (2%) no tuvo objeción y sigue igual. VENTAS: ninguna. Ninguna tenencia cumplió su condición de venta ni venció su falsador. ATRACTIVO vs IMPLEMENTACIÓN: son 3 operaciones (CSU +1,5pp, DLO +2pp, WATR 2%), dentro del límite, y validar_ips no recorta nada. La caja resultante (~64,5%) responde a atractivo, no a una restricción. RE-JUSTIFICACIÓN DE LA CAJA: rinde 4,31% sin downside. Lo que queda arriba de ella en la mesa es: (a) binarios fechados (MTX.DE al 15-ene, ELIX.L al 8-ene), donde esperar cuesta semanas a ~7pp de diferencia sobre 3% del NAV; (b) nombres con bear de −40% a −100% sobre ai_datacenter_capex/cadena_semis, un supuesto que ya cargo (APLD, VICR, CRDO, AAOI, XFAB, ON); (c) SAVE.PA, con valor que se escapa a partes relacionadas; (d) EXE, con cola de −63%, que compro a ≤$71. Precios o hechos que despliegan más caja: MTX.DE con Rule 2.8 o una oferta no dilutiva, CSU.TO con orgánico ≥4% en marzo, ELIX ≤470p tras una 2.8, ON ≤$62,6, SAVE ≤€46 o ROC FY26 ≥€230M, EXE ≤$71. POR QUÉ ESTA CARTERA LE GANA A LA MEJOR ALTERNATIVA: frente a mantener todo como está (ret ~7,9%), agrega ~5,5pp del NAV en los nombres con mejor relación entre ret_esp y bear de la mesa (CSU 15%/−10%, DLO 20%/−18%, WATR 15%/−23%), sin apilar supuestos de IA/semis. Frente a la propuesta anterior (~59,5% de caja), deja de anticipar binarios y datos fechados donde el costo de esperar es despreciable frente al riesgo de cola que no está modelado.

### Auditor — ronda inicial

- [media] MTX.DE · coherencia: Se abre MTX.DE al 3% 8-18 días antes de un binario que el propio PM define como su falsador, con verificación REVIEW y datos de 2ª clase. A ELIX.L, con el mismo tipo de binario (Rule 2.6 el 8-ene), lo deja en 0% con el argumento 'el evento decide antes que el negocio'. Es otra vara para el mismo riesgo, y esperar cuesta ~3 semanas a 4,3%. Evidencia: MTU confirmó el 18-dic que evalúa una oferta por Melrose (https://www.mtu.de/newsroom/press/latest-press-releases/press-release-detail/mtu-aero-engines-evaluates-possible-offer-for-melrose-industries/). Cayó 8,8% ese día y ~16% en la semana (https://aktiencheck.de/en/artikel/mtu-aktie-griff-nach-melrose-und-gkn-befreiungsschlag-oder-ueberdehnung). Bloomberg dice que MTU evalúa superar los £8,8bn de Advent/Bain y que podría sumar un socio PE (https://felixtrace.com/narratives/mtu-weighs-rival-bid-for-melrose-above-gbp8-8bn-advent-bain-offer/). Ninety One pide ≥900p, contra los 705,4p de Advent/Bain. Un ofertante por encima de ese nivel con acciones MTU es un escenario de bear más probable de lo que supone la ficha ('sin dilución forzada', −22%). Además, el plazo del 15-ene es prorrogable con consentimiento del Panel (https://migflug.com/afterburner/mtu-aero-engines-bid-for-melrose-gkn-aerospace-2026/), así que el falsador con límite 15-ene puede no resolverse a tiempo. Predicción: si antes del 15-ene MTU anuncia Rule 2.7 con >€3bn en acciones, o prorroga el plazo, el 3% pasa por la condición de salida del PM. La consecuencia es una pérdida de ≥1% del NAV en 3 semanas frente a esperar sin costo material. Pedir que MTX.DE quede en 0-1,5% hasta el 15-ene, o que la ficha cuantifique un bear con oferta dilutiva.
- [media] CSU.TO · coherencia: Sube CSU.TO de 9,5% a 13% (+3,5pp, la mayor posición por lejos) con 'SIN dato nuevo: cambió de lectura'. La justificación es el costo de la caja, no evidencia. El propio PM dice que el tamaño lo fija el orgánico de mantenimiento del 4T26 (marzo-2027): ≥4% sube a 15%, ≤1% baja a 9-10%. Compra 3,5pp antes de ese dato, mientras en EXE/ELIX/SAVE/ON/VLX espera 'el hecho fechado'. El bear de −10% (1,3% del NAV) está medido sobre valor de EBITDA, no sobre la trayectoria del precio. Con IA como red flag alta, el mercado ya mostró otro comportamiento: la acción cayó de C$5.060 (jun-25) a C$2.196 (https://www.levelheadedinvesting.com/p/constellation-software-csu-q1-2026-results-the-market-feared-ai-constellation-deployed-1-6-billion). Hoy cotiza ~C$2.818 (24-dic, https://www.investing.com/equities/constellation-software-inc-historical-data), con rango de 52 semanas C$2.196-3.565 (https://www.morningstar.com/stocks/xtse/csu/quote). Retornar al mínimo del año (−22%) costaría ~2,9% del NAV con 13% de peso, más del doble del bear que cita el PM. Predicción: un 4T26 con orgánico de mantenimiento <3% (resultados ~marzo-2027) llevaría al PM a recortar a 9-10% según su propia regla, lo que implica comprar 3,5pp para venderlos. Pedir mantener ≤11% hasta el 4T26 o explicitar el bear en precio (drawdown) y no solo en valor.
- [media] DLO · omision_material: Sube DLO de 3% a 5% con dos señales débiles que el PM reconoce. (1) La ficha pasó con solo 2/8 números contrastados contra el filing, así que 6/8 del valor (E[V] ~$22, ret 19,9%) siguen sin verificarse. (2) 'La tesis depende de un dato que llega en marzo' (GP/TPV del 4T26 y la guía 2027), y el PM dice que GP/TPV <0,62% lo devuelve a 3%. Es otra vez entrar antes del hecho fechado, a diferencia de los nombres que deja esperando. Las red flags compresion_take_rate[alta] y concentracion_clientes[alta] (dos clientes >10%) no son un bear de −18%: la pérdida de un cliente >10% más control de cambio golpea a la vez gross profit y la caja corporativa ($437M). El 3T26 muestra TPV +77% con gross profit +28% (https://www.sec.gov/Archives/edgar/data/0001846832/000184683226000037/ex_991-dlocalxearningsxres.htm). El gross profit crece a un tercio del ritmo del volumen, y esa brecha es la compresión de tasa que la tesis dice que se moderaría. Predicción: si el GP/TPV del 4T26 (marzo-2027) es <0,65% o la guía de gross profit queda <+18%, la posición vuelve a 3% (regla del PM), y el +2pp habría sido churn sin tesis nueva. Pedir completar la verificación de la ficha (más de 2/8 cifras) o mantener 3% hasta marzo. Junto con INTR, el bloque Brasil/EM queda en ~9,5% del NAV.

### Auditor — ronda final

- [media] WATR.L · coherencia: El PM aplica dos varas distintas a nombres con el mismo problema. SAVE.PA (ret 14,7%, bear −29%) queda en caja porque 'no acepto el retorno hasta ver el ROC FY2026', con partes relacionadas como flag alta. WATR.L tiene calidad_de_ganancias[alta], gobierno_control[alta], liquidez[alta] y conflicto_de_interes. Su propio memo admite que hay desarrollo capitalizado sin amortizar y que el pivote a suscripción no tiene KPI. Se abre antes de los dos datos que lo resuelven: trading update del 17-mar-2027 y cuentas auditadas del 18-jun-2027. El código marca además entrada fuera de zona COMPRA. La entrada original decía 'Espero: la calidad de las ganancias no está resuelta', y no hay dato nuevo que cambie eso. Predicción falsable: para el 18-jun-2027 las cuentas auditadas mostrarán desarrollo capitalizado creciente, sin inicio de amortización o con amortización que baja el EBITDA ajustado. Con el desarrollo tratado como costo recurrente, el retorno esperado del 15% cae por debajo de ~10% y el bear de −23% queda corto. Esperar a marzo o junio cuesta ~0,02% del NAV sobre 2%, el mismo cálculo con que el PM justificó esperar en MTX.DE. Pido que aplique a WATR.L la misma regla que a SAVE.PA, o que explique por qué no. Evidencia: dossier del propio PM (catalizadores 2027-03-17 y 2027-06-18) y el control determinista de zona. No hice búsqueda web propia sobre WATR.
- [media] CSU.TO · coherencia: El PM sube CSU de 9,5% a 11% (la mayor posición de la cartera, con disrupcion_ia[alta]) y el sistema marca 'SIN dato nuevo: cambió de lectura'. Los titulares del 24-12 son perfiles y opinión. El PM reconoce que el dato que mueve P(bear) es el orgánico de mantenimiento del 4T26 (marzo 2027), y que con P(bear) ≥0,40 el E[V] baja a 11,9%, debajo del hurdle. Aun así agrega 1,5pp antes del dato. Usa la misma cuenta de espera que aceptó para MTX.DE y ELIX.L: el diferencial de 15,2% contra 4,3% sobre 1,5pp del NAV son ~0,16% del NAV al año, unos 0,03% por 10 semanas. Eso es poco frente a una cola de −22% a −30% sobre 11% del NAV (2,4% a 3,3%). Predicción falsable: si el orgánico de mantenimiento del 4T26 sale <3% o las licencias siguen cayendo, el precio vuelve a ≤C$2.300 y se pierde el margen de 1,5pp. Entrar después del dato, con 13-14% como el propio PM describe, no pierde casi nada. Consecuencia: el tamaño de 11% debería ser 9,5% hasta marzo. La objeción es de coherencia entre nombres; no tengo evidencia web nueva sobre CSU.
- [media] SMCI · clausula_filing: El PM trata la caída del 28-12 como si fuera solo precio, pero tiene un componente de filing. El DEF 14A del 23-dic pide subir las acciones autorizadas de 1.000M a 1.750M (+750M, +113%), con voto el 4-feb-2027. Hay 661M en circulación y queda <5% de margen para emitir (https://www.sec.gov/Archives/edgar/data/0001375365/000137536526000029/smci-20261223.htm). Benzinga del 28-12 suma el endurecimiento de los controles de exportación, y la acción cotiza ~US$26 (https://www.benzinga.com/markets/tech/26/12/64445676/why-is-super-micro-computer-stock-falling-monday-2). A US$26, 750M de acciones son ~US$19.500M de capacidad, más que la capitalización actual (~US$17.000M). El E[V] de ~$44,5 'con el ATM' no dice qué tamaño de emisión supone ni a qué precio. Predicción: tras aprobarse el 4-feb se anuncia un ATM o una emisión nueva en el 1S 2027 a precios cercanos a US$26. Si se emite el 30-50% de lo autorizado a ~US$26-30, el E[V] por acción cae por debajo de ~US$40, y la ficha de 19,3% pierde buena parte de su margen frente al bear de −61%. Pido que el PM diga qué emisión incluye el E[V], y que el falsador 'emisión por encima del umbral' se defina en acciones o dólares antes del 4-feb. Con 1,9% de peso el impacto en NAV es chico, así que la objeción es de falsador y de número, no de tamaño.

### Decisiones por nombre

- **CSU.TO** · aumentar · objetivo 11.0% · resultante 11.0% · ejecutada=True · convicción 0.55 · zona al decidir COMPRA · verif pass
  - tesis: Compounder de VMS por asignación de capital. El precio descuenta ~10%/año de EBITDA contra un historial de orgánico de mantenimiento que nunca fue negativo y una reinversión al ~16-19% pre-impuestos (dossier 22-12). Sin novedades materiales posteriores: los titulares del 24-12 son perfiles y opinión.
  - falsador: El orgánico de mantenimiento y recurrente ajustado por FX deja de componer: la base instalada se erosiona por IA. (límite 2027-12-31)
- **DLO** · aumentar · objetivo 5.0% · resultante 5.0% · ejecutada=True · convicción 0.5 · zona al decidir COMPRA · verif pass
  - tesis: Infraestructura de cobros, pagos y FX en emergentes (TPV +77%). El precio (~11x EBITDA, valle de 2024-25) exige ~6,5%/año de owner-FCF. Alcanza con que la compresión de la tasa neta se modere. Novedad posterior: un titular del 28-12 sobre stablecoins, que no mueve ningún supuesto.
  - falsador: La compresión de la tasa neta no se modera y se come el crecimiento del volumen. (límite 2027-08-31)
- **WATR.L** · comprar · objetivo 2.0% · resultante 2.0% · ejecutada=True · convicción 0.35 · zona al decidir MANTENER · verif pass
  - tesis: Red nacional de detección de pérdidas de agua con canal en 23 aseguradoras, a 6,3x EBITDA estatutario. Rinde ~15% si el capex de desarrollo baja o el núcleo de EE.UU. retoma el crecimiento.
  - falsador: El núcleo de EE.UU. se achica y el desarrollo capitalizado resulta ser un costo recurrente. (límite 2027-06-30)
  - justificación fuera de zona: El Auditor no objetó esta compra; se mantiene como estaba. 1) Admisión: ficha VIGENTE, PASS, deep del 25-12. 2) Techo: satélite con red flags altas de liquidez y gobierno (AIM, grupo de concierto). Bear −23%: con 2% de peso cuesta ~0,5% del NAV. 3) Prioridad: ret_esp 15% contra 4,3% de la caja. El gatillo coincide con el precio, es un dato y no frena nada. 4) Tamaño chico por liquidez y porque el pivote a suscripción todavía no tiene un KPI. Es una opción sobre un supuesto nuevo para la cartera (reparación de pérdidas de agua vía aseguradoras en EE.UU.), no core. ¿Por qué no 4%? La liquidez AIM, el desarrollo capitalizado sin amortizar y la ausencia de prueba del pivote. ¿Por qué no 0%? Le gana a la caja por 10pp con un bear moderado y no correlaciona con el resto. 5) Cartera: idiosincrático. Qué lo cambia: KPIs de dispositivos/suscriptores en el trading update de marzo 2027 y el inicio de amortización del desarrollo → 3-4%. Ventas FY26 debajo de $96M → recorte.
- **MTX.DE** · caja · objetivo 0.0% · resultante 0.0% · ejecutada=False · convicción 0.45 · zona al decidir MANTENER · verif review
  - tesis: Socio RRSP del GTF y MRO independiente: ret_esp 11,6% con bear −22%. Lo que espero es un hecho fechado, el desenlace de Melrose (Rule 2.7 o 2.8, hasta el 15-ene-2027). Si MTU se retira o hace una oferta sin dilución relevante, compro 3-5%.
  - falsador: Esperar fue un error. (límite 2027-01-31)
- **INTR** · mantener · objetivo 4.5% · resultante 4.5% · ejecutada=False · convicción 0.42 · zona al decidir COMPRA · verif pass
  - tesis: Banco digital con fondeo a 70% del CDI y P/B ~0,9x. Alcanza con sostener un ROE de ~17%.
  - falsador: El banco deja de ganar su costo de capital. (límite 2028-02-28)
- **AG1.DE** · mantener · objetivo 3.0% · resultante 3.0% · ejecutada=False · convicción 0.38 · zona al decidir MANTENER · verif review
  - tesis: Plataforma líder de autos usados en Europa con caja neta corporativa; el ABS es sin recurso.
  - falsador: El margen Merchant era cíclico. (límite 2028-03-31)
- **ITECH.ST** · mantener · objetivo 3.0% · resultante 3.0% · ejecutada=False · convicción 0.45 · zona al decidir COMPRA · verif pass
  - tesis: Monopolio de facto de un biocida antiincrustante con cuello regulatorio y caja neta.
  - falsador: La penetración se frena o el contagio regulatorio llega a Asia. (límite 2028-02-29)
- **ICHR** · mantener · objetivo 2.0% · resultante 2.0% · ejecutada=False · convicción 0.35 · zona al decidir COMPRA · verif review
  - tesis: Integrador WFE con caja neta, debajo del gatillo.
  - falsador: El margen vuelve al valle. (límite 2027-11-30)
- **SMCI** · mantener · objetivo 1.9% · resultante 1.9% · ejecutada=False · convicción 0.27 · zona al decidir COMPRA · verif pass
  - tesis: Integrador de IA a ~4x P/E forward. El precio descuenta una caída de ~2/3 del EBITDA.
  - falsador: La conversión del pico a caja no ocurre o se financia con dilución. (límite 2027-09-30)
- **IREN** · mantener · objetivo 1.6% · resultante 1.6% · ejecutada=False · convicción 0.25 · zona al decidir MANTENER · verif pass
  - tesis: Neocloud integrado con backlog de $20,3B (2/3 IG).
  - falsador: La rampa o la financiación fallan. (límite 2027-09-15)
- **MKSI** · mantener · objetivo 1.5% · resultante 1.5% · ejecutada=False · convicción 0.36 · zona al decidir MANTENER · verif review
  - tesis: Subsistemas con IP en el upcycle WFE, desapalancando.
  - falsador: El margen o el desapalancamiento fallan. (límite 2027-12-31)
- **ELIX.L** · caja · objetivo 0.0% · resultante 0.0% · ejecutada=False · convicción 0.3 · zona al decidir MANTENER · verif pass
  - tesis: Espero la Rule 2.7 o 2.8 de ICG. Si hay retiro y el precio vuelve a ≤470p, compro con 14%+ de retorno.
  - falsador: Esperar fue un error. (límite 2027-01-08)
- **SAVE.PA** · caja · objetivo 0.0% · resultante 0.0% · ejecutada=False · convicción 0.3 · zona al decidir MANTENER · verif pass
  - tesis: Espero el ROC FY2026 (10-mar-2027) o un precio ≤€46.
  - falsador: Esperar fue un error. (límite 2027-03-31)
