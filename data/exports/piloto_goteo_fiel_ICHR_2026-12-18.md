# Auditoría — PILOTO goteo-FIEL (ICHR) · ¿cierra el bar BORJA?

> 2026-12-18. **Contexto:** tras las dos re-auditorías (IA1+IA2) sobre la corrida post-fix, se aplicaron
> 6 fixes de código (C1 clase ausente→EN_REVISION · C2 un solo motor de valuación en el packet · C3
> memo↔puente simétrico · Fix B paridad de citas goteo↔BORJA · A9 Auditor de inacción · dual-class flag)
> y se RE-HIZO el deep de ICHR por **goteo FIEL**: el asistente aplicó el prompt EXACTO del Analista
> (`analista_metodo.md`, PENSAR→EXTRAER) con búsqueda web real, en vez del memo free-handeado anterior.
>
> **Qué evaluar (foco):** ¿este memo ya es calidad-BORJA? ¿Cerró los gaps que marcaron en ICHR
> (funding por flujo · normalización honesta · múltiplo con comparable real · referencia externa + variant ·
> bear cíclico de UNA penalidad · falsador calibrado/no-disparado · clasificación)? ¿Los números cuadran
> con el data pack + fuentes? ¿La zona (COMPRA/MANTENER, ya NO RECORTE) es defendible? ¿Qué falta, si algo,
> antes de escalar a los otros 4 (MKSI/LMND/BELFB/SHMD) al mismo nivel?

## DATA PACK determinista (el ancla que recibió el Analista — verificá los números contra esto)

- **precio** = 32.85
- **max_52s** = 113.58
- **min_52s** = 17.405
- **caida_desde_maximo** = -0.7108  — precio/máximo_52s − 1 (ratio, negativo = por debajo del máximo)
- **market_cap** = 1234381568.0
- **shares_outstanding** = 37576306.0
- **enterprise_value** = 1139951568.0  — market_cap 1,234,381,568 + deuda 119,073,000 (LP no-corriente 112,823,000 + corriente 6,250,000) − liquidez 213,503,000
- **cash** = 213503000.0  — accn=0001652535-26-000078
- **short_term_investments** = 98706000.0  — accn=0001564590-21-053739 tag=MarketableSecuritiesCurrent
- **liquidez** = 213503000.0  — caja + valores negociables (ST + ladder de tesorería) — EXCLUIDOS por rancios (balance viejo): short_term_investments
- **long_term_debt** = 112823000.0  — accn=0001652535-26-000078 tag=LongTermDebtNoncurrent
- **debt_current** = 6250000.0  — accn=0001652535-26-000078 tag=LongTermDebtCurrent
- **deuda_total** = 119073000.0  — LP 112,823,000 + corriente 6,250,000
- **deuda_neta** = -94430000.0  — deuda total 119,073,000 − liquidez 213,503,000 (misma deuda que el EV)
- **revenue_q** = 328699000.0  — accn=0001652535-26-000078
- **revenue** = 947652000.0  — accn=0001652535-26-000012
- **revenue_fy_prev** = 849040000.0  — accn=0001628280-25-006992
- **revenue_record_fy** = 1280069000.0  — récord histórico de revenue: FY2022 1,280M (serie de 8 años)
- **revenue_growth_yoy** = 11.6  — revenue FY 947,652,000 vs FY previo 849,040,000
- **gross_profit_q** = 52048000.0  — accn=0001652535-26-000078
- **operating_income_loss** = -39272000.0  — accn=0001652535-26-000012
- **operating_income_loss_q** = 22810000.0  — accn=0001652535-26-000078
- **cash_used_ops_q** = -2917000.0  — accn=0001652535-26-000031
- **cash_used_ops_ytd** = -47618000.0  — accn=0001652535-26-000078 · acumulado 9 meses (el cash flow en un 10-Q es YTD, NO trimestral)
- **capex_ytd** = 25541000.0  — accn=0001652535-26-000078 · acumulado 9 meses (el cash flow en un 10-Q es YTD, NO trimestral)
- **inventarios** = 330242000.0  — accn=0001652535-26-000078
- **fcf** = -6283000.0  — FCF = flujo operativo − capex (está acá: no lo declares desconocido)
- **dilucion_12m_pct** = 9.28  — ventana 2025-10-28→2026-10-27; dilución REALIZADA, NO incluye conversión de preferidas/warrants
- **ev_revenue** = 1.2  — EV 1,139,951,568 / revenue FY 947,652,000
- **ev_gross_profit** = 12.99  — EV 1,139,951,568 / gross profit FY 87,775,000
- **margenes_historia_fy** = 2.8  — márgenes por FY: FY2025 GM9%/op-4% · FY2024 GM12%/op-1% · FY2023 GM13%/op-1% · FY2022 GM17%/op7% · FY2021 GM16%/op7% · F

## Fuentes primarias usadas por el goteo fiel
- ICHR 8-K EX-99.1 Q3 2026 (accn 000165253526000076): rev $328.7M, GM n-GAAP 16.0%, EPS n-GAAP $0.63, OCF 3T −$28.8M / 9m −$47.6M, guía 4T $345-365M, ATM net $195.4M / 2.5M acc.
- ICHR 8-K 1T/2T26: rev Q1 $256.1M, Q2 $294.8M. Pico $113.58 el 1-jul-2026.
- SEMI (dic-2026): WFE +32.0% 2027, +15.8% 2028.
- UCTT 3T26 (comparable directo): rev $759M (+48.8% YoY), GM 17.3%, EV/EBITDA ~13.2x (dic-4), target 20% GM a $4B run-rate.

## MEMO Turno 1 (goteo FIEL)

# MEMO DE INVERSIÓN — ICHOR HOLDINGS (ICHR) · deep fiel (método doc 101) · 2026-12-18

**Limitaciones de evidencia (frescura):** trabajo sobre el 8-K/EX-99.1 del 3T26 (reportado 2-nov-2026, accession
000165253526000076), los 8-K del 1T y 2T26, el prospecto 424B5 del ATM, el forecast de SEMI de dic-2026 y los
resultados 3T26 de UCTT. El último filing periódico es el 10-Q del 3T26 (accn 0001652535-26-000078). Data pack
al 2026-12-18. Lo que NO verifiqué contra el filing: los términos exactos del revolver y la call del 3T palabra
por palabra; lo marco donde pesa.

**Barrido de eventos materiales (obligatorio, cito o descarto cada uno):**
- **ATM / emisión de acciones (424B5):** SÍ, material. Net proceeds de **$195,4M por 2,5M de ordinary shares** en
  los 9 meses. Es la fuente de la caja, NO la operación (ver Funding). Dilución realizada 12m **+9,28%**.
- **Guía 4T26 (EX-99.1 del 8-K):** SÍ, material. Revenue **$345–365M (mid $355M)**, non-GAAP EPS $0,65–0,75,
  GAAP EPS $0,50–0,60. "Continued sequential growth". La uso en el base.
- **Recompra:** NO hay programa de recompra mencionado en el 3T26. (La línea "recompras" del pack, $1,6M, es un
  accession viejo de 2020-2022, no un buyback vigente → descartado.)
- **Adquisiciones / venta de activos / deuda nueva:** no aparece ninguna en el 3T26. Descartado.
- **Deuda:** LP $112,8M + corriente $6,25M = $119M total; caja $213,5M → **net cash $94,4M**. Términos del
  revolver: no verificados (no material para la tesis; el riesgo es operativo/dilución, no refinanciación).

---

## 1. Negocio y posición

Ichor integra **subsistemas de entrega de fluidos y gases** (módulos de gas/químicos) para los OEM de equipos de
semiconductores (WFE): fundamentalmente Lam Research y Applied Materials, muy concentrado. Es un **integrador de
BAJO margen**, no un dueño de componentes propietarios: captura MENOS renta que sus clientes OEM o que un dueño
de IP de componentes (MKSI, AEIS, con GM 40%+). Su comparable directo es **UCTT (Ultra Clean)**, el otro
integrador del mismo cuello.

**Captura de valor — limitada, y eso define el arquetipo.** El margen bruto histórico va de 9% a 17%: GM FY25 9%,
FY24 12%, FY23 13%, FY22 17% (récord). El poder de negociación está en el cliente: Lam/AMAT pueden repartir
volumen entre ICHR y UCTT o internalizar. **Contrafáctico:** si ICHR no existiera, Lam/AMAT le comprarían el
mismo subsistema a UCTT o lo harían in-house, con costo de cambio moderado (calificación de proveedor).

**La ventaja real es operativa + un cambio de mix en marcha.** La apuesta de la gestión es subir **contenido
propietario** (válvulas, controladores de flujo, mecanizado propio) para mejorar el mix. Hay evidencia de avance:
GM non-GAAP pasó a **16,0% en 3T26, +190bps secuencial, por encima del tope de guía**, con margen incremental
33% ("the steady increase in proprietary Ichor content are delivering the operating model improvements we
planned", EX-99.1 3T26). PERO el 16% todavía está POR DEBAJO del récord de FY22 (17%): no hay evidencia de un
cambio ESTRUCTURAL de margen por encima del rango histórico — es recuperación cíclica + mix incipiente, no
normalización por encima del ciclo.

## 2. Funding y calidad financiera (POR FLUJO, no foto de balance)

**Acá está el dato que la foto de balance esconde.** ICHR tiene net cash $94,4M, pero el "net cash" está
**financiado con dilución, no con operación**:
- **OCF 3T26 = −$28,8M; 9 meses 2026 = −$47,6M (NEGATIVO).** La operación QUEMA caja en el upcycle.
- La caja subió por el **ATM: +$195,4M de emisión** (2,5M acciones). Sin esa emisión, la caja neta sería muy
  inferior.
- El working capital se come el flujo: **inventarios $330M** (sube con el ramp). Es el patrón típico de un
  integrador de bajo margen creciendo rápido: cada dólar de venta nueva consume caja en inventario/CxC antes de
  convertir.
- Capex 9m $25,5M; FCF claramente negativo en 2026.

**Lectura honesta:** NO es autofinanciado hoy. Es un negocio de bajo margen que, para crecer, consume capital de
trabajo y se financia con equity (dilución). Eso NO lo mata (hay net cash y acceso a ATM), pero es un costo real
que el bull tiene que superar: la tesis exige que el margen suba lo suficiente para que el crecimiento deje de
ser dilutivo. La dilución 12m +9,3% es material y debe estar en el puente.

## 3. Valuación que exige el precio

- Precio $32,85 (2026-12-18). **Cayó 71% desde el máximo de $113,58 del 1-jul-2026** (mínimo 52s $17,40). La
  caída es **compresión de múltiplo** (el revenue ACELERÓ +37% YoY en el mismo período): el mercado pasó de
  pagar euforia AI-semicap a descontar el riesgo de margen/ciclo. No es deterioro operativo.
- Market cap $1,234B; **EV $1,140B** (net cash $94M). Shares 37,58M (post-ATM).
- **Múltiplos:** FY2026 revenue ~$1,235M → **EV/revenue ~0,92x**. Sobre GP FY (pack) ~13x. Run-rate 4T anualizado
  ~$1,420M. EV/EBITDA: el EBITDA 2026 normalizado es bajo (op income YTD $32M + D&A); el mercado NO paga pico de
  EBITDA, paga ~1x ventas de un integrador de bajo margen.
- **Qué descuenta el precio:** reverse underwriting. Para rendir **15%/año a 3 años** desde $32,85, EV terminal
  ~$1,73B. A un múltiplo de salida de ~11x (en línea con UCTT ~13x reciente, con descuento por menor crecimiento),
  exige **EBITDA terminal ~$157M**. Eso es ~+100% sobre el EBITDA run-rate actual (~$75-80M). Plausible en el
  upcycle SI el margen aguanta, pero NO es un regalo: el precio ya pide una ejecución buena.

## 4. Escenarios (horizonte común FY2029, 3 años; métrica: EBITDA en USD; EV/EBITDA)

Trayectoria anual base (gruesa): FY2026 rev $1,235M (GM 16%, EBITDA ~$80M) → FY2027 con WFE +32% (SEMI) +
contenido, rev ~$1,575M (GM 16,5%, EBITDA ~$145M) → FY2028 WFE +15,8%, rev ~$1,750M (GM 17%, EBITDA ~$178M) →
FY2029 normaliza, rev ~$1,800M (EBITDA ~$185M). FCF acumulado 3a ~$120-150M (positivo recién cuando el WC deja de
crecer). Dilución SBC ~2%/año + el ATM ya realizado.

- **BULL (p=0,25):** el contenido propietario sostiene GM hacia 18% (supera el récord) y el upcycle es más fuerte.
  Rev FY29 ~$2,0B, EBITDA ~$230M, salida **12x** → EV ~$2,76B → ~$73/acción. Ancla de múltiplo: UCTT NTM ~20x /
  reciente 13x. **Sin ancla empírica dura para GM>17% estructural: es juicio, confianza media.**
- **BASE (p=0,50):** upcycle per SEMI, margen se estabiliza ~16-17% (mix ayuda, no transforma). EBITDA FY29
  **~$180M**, salida **11x** → EV ~$1,98B → ~$55/acción. Es ~+5% secuencial/trimestre consistente con la guía 4T
  y la visibilidad "well into 2027".
- **BEAR (p=0,25):** el ciclo WFE gira post-2028 Y el margen revierte a 9-12% (los años malos reales). UNA sola
  penalidad de cíclico: uso el **valle de margen con múltiplo NORMALIZADO 10x** (no valle+múltiplo bajo juntos).
  EBITDA ~$90M, salida 10x → EV ~$900M → equity ~$994M → **~$26/acción** (piso blando: net cash $94M + patrimonio
  tangible). Pérdida permanente moderada: el negocio existe, el cuello sigue; el daño es de múltiplo+margen, no de
  solvencia.

**Retorno — las DOS métricas.** Valor esperado del equity ≈ 0,25·$73 + 0,50·$55 + 0,25·$26 = **~$52/acción** →
E[V]/precio ~1,58x → CAGR del valor esperado **~16%/año a 3a** desde $32,85. (El promedio ponderado de CAGR por
escenario es menor por la asimetría — publico ambas: el bear −8%/a pesa.) Pérdida permanente del bear: −21% a 3a.

## 5. Futuro / invertibilidad

Arquetipo: **cíclico de bajo margen con tendencia secular** (WFE sube con AI/HBM). NO depende de un hito binario:
es un negocio operativo con ingresos de $1,2B. La "inflexión" no es un catalizador sino la **durabilidad del mix**
(contenido propietario → margen). **Test de atraso (cuantificado):** si todo sale bien pero 2 años tarde (el
upcycle se corre a 2028-29), ICHR aguanta — net cash $94M + ATM disponible cubren la quema de WC (−$47M/9m →
~$60M/año) por >1 año sin refinanciación forzada; la dilución sería el costo, no la quiebra. **Supuesto crítico
que tumba la tesis:** que el margen NO sea estructural — que el 16% sea pico de ciclo y revierta a 10-12% en el
próximo downturn, dejando a ICHR como un integrador de ~$1,2B a 0,9x ventas sin re-rating.

## 6. Riesgos / red flags

- **Margen no probado como estructural** (16% < récord 17%; el bull necesita 18%+ sin ancla empírica).
- **Funding por dilución:** OCF negativo + ATM activo → cada ramp diluye hasta que el margen suba.
- **Concentración OEM** (Lam/AMAT): poder de precio en el cliente.
- **Ciclicidad WFE:** el upcycle actual (+32% 2027) es el bull del sector; un giro post-2028 es el bear.
- **Brecha informativa:** no verifiqué los términos del revolver ni la call 3T palabra por palabra (no material
  para la tesis central; la tesis es margen+ciclo, no refinanciación).

## 7. COMPROMISOS

- **Escenarios (horizonte FY2029, 3a, EBITDA USD, EV/EBITDA):**
  - bull: EBITDA $230.000.000 × 12,0 · p=0,25 · dilución SBC ~2%/a; FCF acum ~$180M
  - base: EBITDA $180.000.000 × 11,0 · p=0,50 · FCF acum ~$130M
  - bear: EBITDA $90.000.000 × 10,0 · p=0,25 (valle de margen con múltiplo normalizado — UNA penalidad)
- **Falsador principal (NEGATIVO, vara externa, calibrado a la trayectoria):** "Si el **GM non-GAAP cae por
  DEBAJO de 14% dos trimestres consecutivos** (vs 16% actual y la guía de expansión), la tesis de mix propietario
  falla" — vara pública (lo reporta cada trimestre), captura el quiebre ECONÓMICO (margen, no solo top-line), y
  NO está disparada hoy (16% y subiendo). Límite 2027-11-30. DURO (métrica+operador+umbral únicos).
  - secundario (BLANDO, compuesto): revenue FY2027 < $1.450M **Y** GM < 15% → el upcycle de SEMI no se tradujo a
    ICHR (pérdida de contenido/cuota vs UCTT). Calibrado: $1.450M es ~flat vs el run-rate 4T26 anualizado ($1.420M)
    con WFE +32% = claramente roto si no crece.
  - secundario (BLANDO): OCF sigue NEGATIVO todo 2027 → el crecimiento nunca deja de ser dilutivo.
- **Clasificación: SATÉLITE.** Es un negocio operativo real ($1,2B ingresos, net cash, cíclico con tendencia),
  NO pre-revenue ni binario → no corresponde "especulativa" ni la regla V_bull≥5×P. Hurdle 15%.
- **Arquetipo:** cíclica. Métrica obligatoria: **EV/EBITDA mid-cycle**, rango 8–12x. Mid-cycle EBITDA ~$150M
  (anclado: por encima del promedio histórico pero el uplift se descompone en WFE secular + mix, no en pico puro).
- **Factores/drivers comunes:** WFE capex (Lam/AMAT), ciclo semis, AI/HBM memory capex. Correlaciona con UCTT,
  MKSI, el cuello de semicap.
- **Variant perception:** el mercado de-rateó el nombre −71% por compresión de múltiplo (miedo a margen/ciclo)
  MIENTRAS el revenue aceleraba +37% y el margen expandía +190bps. Mi base (16%/año) está POR DEBAJO del consenso
  de price-targets (~$55-75, varios buys) pero ARRIBA de lo que el precio actual descuenta. La discrepancia real:
  el mercado trata a ICHR como pico de ciclo; la evidencia (guía 4T up, SEMI +32% 2027, mix mejorando) dice que
  el upcycle recién empieza. El riesgo que el mercado SÍ ve bien es el margen: si no es estructural, el de-rating
  tiene razón.
- **Convicción: 0,42.** Media-alta. A favor: upcycle confirmado (SEMI), ejecución de margen, net cash, valuación
  ~1x ventas tras −71%. En contra: margen no probado estructural, funding dilutivo, bajo poder de precio.
