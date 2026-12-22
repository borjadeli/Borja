# Auditoría tanda 3 — MEMOS parte A (8 deeps: AG1.DE, TLN, 0522.HK, 3445.T, CRDO, MTZ, S, TGB)

> Memos completos (Turno 1 del Analista, goteo flat, Opus 5.5) tal como se ingirieron. Acompaña a `auditoria_tanda3_16deeps_PM_2026-12-22.md`.

---

## MEMO AG1.DE

### MEMO DE INVERSIÓN — AUTO1 GROUP SE (AG1.DE) · deep goteo-fiel · 2026-12-21

**Empresa extranjera (no-SEC, IFRS, EUR).** Fuentes primarias LEÍDAS COMPLETAS en el sitio de IR del emisor: Q3 2026
Report (4-nov-2026, 20 pp.), Q3 2026 Trading Update (presentación, 35 pp.), Annual Report 2025 (116 pp., auditado por
KPMG), Half-Year Report 2026, Capital Markets Event (17-jun-2026). Prensa para precio/analistas (lynxbroker, boerse.de,
aktiencheck, goldesel, autohaus). Precio de hoy €14,99 (pack). Conversión a USD al fx del pack (1,07078).

**Frescura:** el último reporte periódico es el Q3 2026 (cierre 30-sep-2026, publicado 4-nov-2026, 47 días) → evidencia
central fresca. Próximo dato: trading update Q4/FY2026 + guía 2027 el 24-feb-2027.

**Barrido de eventos materiales posteriores al Q3 (no hay barrido 8-K en el pack por ser extranjera; lo hice a mano):**
- El propio Q3 Report: "No significant events occurred after the end of the reporting period." → sin M&A, emisión ni deuda nueva.
- **Acciones:** la empresa informó 222.071.557 derechos de voto al 15-dic-2026 (pack: 221,2M). Es emisión de planes de
  empleados (2025: +2.990.881 acciones). Uso 222,07M. No hay recompra ni dividendo.
- **Notificaciones de derechos de voto** de Morgan Stanley, BofA, Citi y Goldman (dic-2026). Incluyen instrumentos;
  probablemente préstamo de títulos/cobertura (NO verificado). **Posiciones cortas netas:** 9,94% del capital en 11
  fondos (Bundesanzeiger, 7-dic-2026; la mayor, JPMorgan AM 2,32%). Es una señal de mercado, no un evento de la empresa.
- **Financiación:** en el 3T se hizo la titulización pública FinanceHero-3. La facility de merchant finance se extendió en
  feb-2026 hasta un revolving period de **enero-2027**. **No encontré el anuncio de la próxima extensión (brecha a
  vigilar).** Inventario: facility ampliada a €1,6B con revolving period hasta nov-2027 (EQS, 4-dic-2025).
- **Guía:** FY2026 confirmada el 4-nov. La guía 2027 llega el 24-feb-2027.

**CORRECCIONES DE DATOS DEL PACK (críticas — los datos de 2ª clase engañan acá):**
1. **"revenue" NO es FY2025.** Los $10.011M = €9.349M son el **TTM al 3T26** (Q4-25 €2.134,3M + Q1-26 €2.437,1M +
   Q2-26 €2.432,1M + Q3-26 €2.345,6M). El FY2025 real fue €8.172,6M (AR 2025). Lo mismo pasa con gross_profit
   ($1.213,8M = €1.133,6M TTM) y operating_income ($159,6M = €149,0M = EBIT TTM). El `known_at=2025-12-31` está mal
   rotulado. Por eso **revenue_growth_yoy = 49,1% es FALSO**: compara el TTM-3T26 contra el FY2024 (€6.271,9M). El
   crecimiento real fue **+30,3% en FY2025** y **+19,5% en 9M2026**. En el 3T26 bajó a **+10,4%**.
2. **La "deuda" del pack ($1.810,6M = €1.691M) es en ~97% financiación ABS SIN RECURSO, calzada contra activos.** Al
   30-sep los pasivos financieros eran €1.635,0M, todos de programas ABS (inventario €695M, consumo €683M, merchant
   €260M). El AR auditado dice que "the respective ABS programmes provide recourse only to the assets pledged as
   collateral". El resto (~€56M) son otros pasivos financieros no corrientes, sobre todo leasing. **AUTO1 no tiene
   deuda corporativa.** Contar el ABS como deuda corporativa y además restarle al EBITDA el costo de fondeo de la
   cartera de consumo/merchant (que está DENTRO del costo de materiales) es doble castigo. Además deja afuera los
   €1.991M de activos (inventario €878M + cartera €1.113M) que son el único repago de esos pasivos.
   → Uso la convención de floorplan/captive finance de rating agencies y dealers: **el ABS es pasivo operativo** y
   el EBITDA se mide **después** del interés de floorplan (abajo). El pack/ficha no tiene un tipo de ajuste para
   "deuda sin recurso" → lo declaro como reclasificación en COMPROMISOS (ver ajustes).
3. **cash_runway / fcf_yield / dilución = None** por falta de insumo. Los reconstruyo abajo con los reportes.

---

#### 1. Negocio y posición

AUTO1 es la plataforma digital de autos usados más grande de Europa. Tiene dos segmentos y un brazo financiero cautivo:
- **Merchant (AUTO1.com + C2B "wirkaufendeinauto"):** compra autos a particulares en ~760 sucursales de 9 países (precio
  por IA, pago inmediato) y los subasta a más de 54k dealers de 30+ países. Es mayorista de alto volumen y margen fino:
  9M26 €5.499M de ventas, GPU €974, adj EBITDA €213,0M (3,9%).
- **Retail (Autohero):** compra, reacondiciona en 12 centros propios y vende online a consumidores. 9M26 €1.716M de
  ventas, GPU €2.608, adj EBITDA **−€18,9M** (en el 3T −0,8%, el mejor de su historia, **nunca rentable**).
- **Captive finance:** préstamos a consumidores de Autohero (cartera €783M) y financiación de stock a dealers (€330M),
  fondeados con ABS sin recurso al 87% y 79%.

**Captura de valor — ¿por qué AUTO1 y no un dealer o un portal?** La ventaja es **escala + datos + logística
pan-europea**. Compra donde el auto vale menos y vende donde vale más (arbitraje cross-border). Tiene un dataset de 6M+
transacciones para fijar precio y una red física (sucursales, centros, logística) que tardó 14 años en armarse. Es
tomador de precio en un mercado de €700B muy fragmentado: 250k+ dealers y los 20 mayores tienen <6%. Su cuota europea
es 3,1%. **Su poder de precio es bajo.** Captura un margen de intermediación (GPU) que depende de qué tan bien maneja el
riesgo de inventario en un mercado con ciclo de precios. No hay cuello estructural: es una ventaja de costo/escala.

**Evidencia cuantitativa de posición (serie homogénea del CME, jun-2026, segmentos re-expresados):**
- **Merchant adj EBITDA/unidad:** 2021 €113 · 2022 €58 · 2023 €82 · 2024 €257 · 2025 €323 · 3T26 €378.
- **Margen Merchant:** 1,5% / 0,6% / 1,0% / 3,1% / 3,7% · 3T26 4,5%.
- **GPU Merchant:** 749 / 714 / 801 / 914 / 976 · 3T26 1.005.
- **Retail adj EBITDA/unidad:** −€4.100 / −3.113 / −1.376 / −655 / −410 · 3T26 −137.
- **Grupo adj EBITDA (€M):** 2017 −37 · 2018 −60 · 2019 −91 · 2020 −15 · 2021 −107 · 2022 −166 · 2023 −44 · 2024 +109 ·
  2025 +198 · TTM-3T26 **+239,2**. Fue **negativo en 7 de 9 años.** El récord es el de hoy y no hay "mid-cycle"
  rentable en la historia.

**Diferencial empresa vs sector:** el mercado europeo de usados crece ~+2%/año (CME, 26,9M→27,5M de transacciones). Las
unidades de AUTO1 crecieron +22% en FY2025 y +17,4% en 9M26. Gana cuota, pero en un mercado maduro y fragmentado: el
crecimiento es casi todo cuota y el riesgo es de ejecución/ciclo, no de TAM.

**Respuesta de la oferta / competencia:** los portales dominantes compiten por la misma oferta de particulares.
AutoScout24 tiene "Direkt-Verkauf" vía dealers socios y mobile.de tiene "Ankaufstation" con venta en 24h (páginas de
producto sin fecha, vigencia no comprobada). En retail online, Aramis (FR) y los dealers grandes. Cazoo quebró en 2024.
**No pude determinar si AUTO1 gana o pierde cuota de oferta frente a los portales en 2026.** Señal de presión: en el
3T la empresa reporta "bigger gaps between buyer and seller price expectations". Los autos disponibles en AUTO1.com
cayeron de 47,1k (jun) a 44,2k (sep), aunque +24% YoY, con nafta +€0,53/l vs feb-26.

**Qué paga el mercado sobre normalizado / contrafáctico:** el sector online de usados está lleno de cadáveres (Cazoo,
CarNext, Vroom, Shift). Las ganancias de AUTO1 son recientes (2024+) y coinciden con un período de precios de usados
firmes. **Contrafáctico de la narrativa "apalancamiento operativo estructural":** el salto de €82 a €378/unidad en
Merchant podría ser en parte cíclico (2022-23 fue un período de precios en baja, con pérdidas de inventario). Hoy los
precios de usados vuelven a caer: el AUTO1 Group Price Index está −6,3% YoY en nov-2026 y −4% en el año. **Contra
esa lectura:** el GPU Merchant del 3T26 fue récord (€1.005) *con* precios cayendo y el inventario bajó 17% en el año
mientras las unidades subieron 17%. Más rotación significa menos exposición al precio. Es evidencia a favor del
cambio estructural (el "new trading system"), pero de **un solo trimestre** de deflación.

**Reinversión:** el crecimiento casi no pide capex (9M26 €5,9M). Consume capital de trabajo vía los tramos propios de
los ABS: inventario ~21%, consumo ~13% → objetivo 1-2% a largo plazo con ABS públicos, merchant ~21%. ROE TTM ~12%
(utilidad neta €100,0M / patrimonio €817,4M). **ROIC incremental 2024→TTM:** NOPAT post-floorplan subió ~€81M
(EBIT menos interés de inventario, impuesto 20%) con ~€124-206M de capital incremental → **~39-65%**. El rango depende
de si se cuenta toda la caja como capital. Está medido en una fase de expansión de GPU, no a través de un ciclo.
Recorrido de reinversión: largo si la tesis es cierta. Objetivos de "milestone": Merchant 1,2M unidades a €400+/u y
Retail 300k a €800+/u → ~€720M+ de adj EBITDA (declaración de la empresa, sin fecha).

#### 2. Funding y calidad financiera (POR FLUJO + disponibilidad real)

- **Sin deuda corporativa, sin emisiones de equity desde el IPO, caja €707,4M al 30-sep-2026.** Leasing ~€93M:
  no corriente ~€56M incluido en "otros pasivos" + corriente €36,8M a dic-25. Repo FinanceHero-3 €11M con recurso
  parcial. → **Caja neta corporativa ≈ €603,7M ($646,4M).** Parte de la caja está en las SPV como colateral
  ("bank balances available to the financing and inventory-holding companies"). **El monto no está desglosado →
  desconocido.**
- **Flujo IFRS vs flujo económico:** el OCF IFRS es engañoso en ambas direcciones porque mete el aumento de activos
  financiados (inventario/cartera) en operativo y el ABS en financiación. FY2025: OCF IFRS **−€463,1M**, financiación
  +€476,9M (ABS), variación de caja −€9,4M. 9M26: OCF IFRS +€120,7M. **La vara correcta es el flujo de la empresa
  después de la variación NETA de activos financiados (= variación de caja, porque no hay otras fuentes):** FY2024
  +€65,2M · FY2025 −€9,4M (el crecimiento de activos se comió la generación) · 9M26 +€103,5M · **TTM ≈ +€79M** →
  FCF yield corporativo ~2,4%. **No hubo emisión de acciones para financiarse** (solo planes de empleados).
- **Calidad del EBITDA:** el adj EBITDA excluye SBC (TTM ~€17M) y "otros no operativos" (~€13M): ~€30M TTM o 13%. El
  EBITDA IFRS TTM es €208,9M. El interés del ABS de inventario (2025: €22,4M) está DEBAJO del EBITDA. El de consumo
  y merchant (€22,4M en 2025) está ARRIBA, en costo de materiales. Leasing pagado FY2025 €42,1M (9M26 €39,9M), debajo
  del EBITDA (IFRS 16). Impuestos bajos: €889M de quebrantos (corporate tax) sin activar, sin vencimiento. La tasa
  efectiva es ~20% por las filiales extranjeras.
- **Disponibilidad REAL de financiación (AR 2025 + H1 2026):** inventario: compromisos senior €1.175M + €200M (Italia),
  revolving hasta nov-2027 (ampliación de dic-2025: hasta €1,6B incluyendo €0,3B junior de AUTO1). Usado al 30-sep
  €695M → **~€680M sin usar**. Consumo: senior €325M, usado €197M + notas públicas €486M. Merchant: €400M, usado €260M,
  **revolving hasta ene-2027**. Hay "conventional banking covenants" en las facilities; **los términos no están
  publicados → desconocidos**. El AR dice que el principal riesgo estructural de liquidez es la no-renovación de una
  facility, "in particular the merchant financing facility".
- **Test de estrés de liquidez (cuantificado):** el escenario es un shock tipo 2022 (EBITDA/u Merchant −49%) sobre la
  base 2026. Merchant €287M → ~€146M, Retail −€50M → adj EBITDA ~€96M. Menos interés floorplan €25M, leasing €58M,
  capex €12M y otros €12M → **~−€11M/año**, antes de liberar capital de trabajo (en una baja el inventario se achica
  y libera los tramos propios). Con €707M de caja **no hay riesgo de solvencia**. **El riesgo binario es de ACCESO:**
  si la facility de inventario no se renovara, AUTO1 tendría que fondear €878M de inventario con €707M de caja → se
  achica. Es teórico (13 bancos en el grupo de inventario), pero es el escenario de pérdida permanente no-operativa.

#### 3. Valuación que exige el precio

- Precio **€14,99 ($16,05)** · máx 52s €31,02 → **−51,7%** · mín 52s €13,08. Market cap con 222,07M acciones:
  **€3.329M**. EV **corporativo** (sin ABS) = €3.329M − €603,7M = **€2.725M**. (El EV del pack, $4.604M, cuenta el ABS.)
- **Múltiplos TTM-3T26:** EV/adj EBITDA (€239,2M) **11,4x**. EV/EBITDA post-floorplan (adj EBITDA + resultado
  financiero TTM −€26,0M = €213,2M) **12,8x**. EV/EBITDA IFRS (€208,9M) 13,0x. EV/ventas 0,29x. EV/GP 2,4x.
  **P/E TTM 33x** (utilidad neta TTM €100,0M; EPS ~€0,45).
- **NTM (4T26-3T27, mi base):** adj EBITDA ~€295M → **9,2x**. Post-floorplan ~€268M → 10,2x. P/E NTM ~23x.
- **Explicación del −41% en 6 meses (€25,44 el 17-jun → €14,99):**
  - 29/30-jul, Q2: récord, pero **sin suba de guía** (−16,5% intradía, cierre −3,6%).
  - 2/3-sep, H1: −8,8%/−11,6% intradía. El índice de precios de usados de agosto dio −3,2% YoY.
  - 2-5-oct: llamada pre-cierre. **JPM, GS y UBS bajan targets.** UBS: AUTO1 "müsse zeigen, dass die vorhergesagte
    Beschleunigung im vierten Quartal und hinein ins Jahr 2027 auch eintreffe". Cotización €15,76.
  - 4-nov, Q3: **unidades +11,1%, desaceleración** desde +22% en Q1 y +20% en Q2. Ventas €2,35B vs €2,42B de
    consenso (Reuters vía Capital.com). Guía mantenida, no subida.
  - dic: cortos ~10%. **Morgan Stanley baja su target de €22,40 a €13,50.** Nuevo mínimo €13,08 (fecha exacta no
    verificada).
  - Antes, la caída del máximo (€31,02, fecha no verificada, ~dic-25/ene-26) al mínimo de marzo (€14,46): "KI-Sorgen"
    en internet europeo, cortos y guía FY26 decepcionante (25-feb, −10,6%).
  - **Lectura:** la caída es mayormente **compresión de múltiplo + recorte de expectativas de crecimiento 2027**. El
    EBITDA siguió subiendo (+46% en Q3). Es interpretación, no medí estimaciones fecha a fecha.
- **Qué descuenta el precio (reverse):** a 11x salida y con el FCF del base, rendir **15%/año a 4 años** exige
  **EBITDA post-floorplan 2030 ≈ €441M**. Eso es **CAGR ~17%** desde ~€236M en 2026E (adj €262M − €26M). Mi base da
  €478M (19%). El bear da €89M. **El precio exige casi duplicar el EBITDA en 4 años y no lo regala.**

#### 4. Escenarios — tablas por año × escenario (EUR M; métrica = EBITDA post-floorplan FY2030; EV/EBITDA; horizonte 4 años)

**Métrica:** "EBITDA post-floorplan" = adj EBITDA + resultado financiero. Deduce el interés del ABS de inventario
(floorplan) y del leasing, igual que un dealer. La caja neta es corporativa (ABS = pasivo operativo). Supuestos
comunes:
- **FCF** = adj EBITDA + resultado financiero − leasing − capex − otros no operativos (€12M) − impuesto (20% del EBT) −
  tramos propios para hacer crecer los activos financiados.
- **Acciones:** 222,07M × 1,01/año por SBC → 231,1M en 2030, más los LTIP abajo.
- 2026E: unidades Merchant 845k / Retail 129k, adj EBITDA ~€262M (punto medio de la guía).
- El 4T26 suma ~€40M de FCF.

**BASE (p=0,55)** — Merchant +8%/año (por debajo del objetivo LT de 10-15%, tras el +10% del 3T), €/u Merchant
345→370 (≈ el nivel del 3T26, sin más expansión). Retail +18%/año, €/u −80 → +350 (sigue la mejora de 2023-26 a la
mitad de su ritmo).

| FY | Unid. M / R (k) | Ventas | adj EBITDA | post-FP | FCF | Caja neta | Acciones |
|----|----|----|----|----|----|----|----|
| 2027 | 913 / 152 | 10.573 | 302,7 | 274,7 | 137,9 (incl. 4T26) | 742 | 224,3M |
| 2028 | 986 / 180 | 11.691 | 367,9 | 337,9 | 137,3 | 879 | 226,5M |
| 2029 | 1.064 / 212 | 12.948 | 434,1 | 401,1 | 177,7 | 1.057 | 228,8M |
| 2030 | 1.150 / 250 | 14.364 | 512,9 | **477,9** | 229,1 | **1.286** | 231,1M |

Salida **11x** (≈ el múltiplo de hoy, 12,8x TTM post-FP, con algo de descuento porque en 2030 crece menos).
EV €5.257M + caja neta €1.286M. LTIP in-the-money → **~€27,86 ($29,84)/acción.** FCF acumulado €682M, sin emisión,
sin deuda corporativa. Margen adj EBITDA 2030 3,6%.

**BULL (p=0,20)** — se cumplen los "milestones" de la empresa hacia 2030. Merchant +12%/año a €420/u (1,33M
unidades). Retail +25%/año a €700/u. Adj EBITDA €779M (margen 4,6%).

| FY | Unid. M / R (k) | Ventas | adj EBITDA | post-FP | FCF | Caja neta |
|----|----|----|----|----|----|----|
| 2027 | 946 / 161 | 11.025 | 340,7 | 310,7 | 150,8 (incl. 4T26) | 754 |
| 2028 | 1.060 / 202 | 12.724 | 458,5 | 424,5 | 183,6 | 938 |
| 2029 | 1.187 / 252 | 14.720 | 601,7 | 563,7 | 275,8 | 1.214 |
| 2030 | 1.330 / 315 | 17.072 | 778,9 | **736,9** | 395,3 | **1.609** |

Salida **13x** (más crecimiento y margen; muy por debajo de los ~30x que el mercado pagó en el máximo de 52s sobre el
EBITDA de entonces) → **~€46,86 ($50,17)/acción.** FCF acumulado €1.006M.

**BEAR (p=0,25) — la tesis FALLA:** el salto de margen resulta cíclico. La deflación de usados persiste y los portales
compiten por la oferta. Merchant crece solo +3%/año y su €/u vuelve a **€167, el promedio 2021-2025, que incluye
los valles de 2022 (€58) y 2023 (€82)**. Retail se achica y sigue perdiendo −€410/u (2025, el peor año del modelo ya
reestructurado). Hay deterioro de la retención en ABS de consumo (−€50M).

| FY | Unid. M / R (k) | Ventas | adj EBITDA | post-FP | FCF | Caja neta |
|----|----|----|----|----|----|----|
| 2027 | 870 / 125 | 9.725 | 195,0 | 170,0 | 82,2 (incl. 4T26 y −50 ABS) | 686 |
| 2028 | 896 / 118 | 9.815 | 132,2 | 107,2 | 34,8 | 721 |
| 2029 | 923 / 112 | 9.941 | 111,2 | 86,2 | 6,2 | 727 |
| 2030 | 951 / 110 | 10.139 | 113,9 | **88,9** | 8,9 | **736** |

UNA sola penalidad: métrica con margen mid-cycle **histórico** (no el piso de 2022) y **múltiplo bajo 9x** → EV
€800M + caja €736M → **~€6,65 ($7,12)/acción (−56%).** FCF acumulado €132M: no quema, porque la caja aguanta y el
capital de trabajo se libera. **Cruce contra la peor valuación real:** en el mínimo histórico (€4,68, mediados de
dic-2023) el EV corporativo era ≈ €1,01B − €0,55B de caja + ~€0,08B de leasing (estimado) ≈ €0,54B. Eso es **≈0,10x**
las ventas de 2023 (€5.463M), con adj EBITDA negativo. Mi bear implica **0,079x ventas**, más duro que el peor valle
real. Al 0,099x del valle el bear daría €7,53. **Piso REAL de la serie:** con el €/u Merchant de 2023 (€82), el
EBITDA post-FP 2030 sería ~€18M y el bear €3,89/acción. Lo descarto como valor central porque implicaría ~0,02x
ventas, 5 veces por debajo del peor precio que el mercado pagó. Lo publico como sensibilidad.

**Instrumentos (AR 2025):**
- LTIP 2020: **7.500.000 opciones a €15,76**, ventana hasta 31-dic-2030 con condiciones de performance.
- LTIP 2025 (CEO): 7.500.000 opciones por **hasta 6.245.000 acciones a €25,00**, vesting 2026-2030.
- LTIP 2025/II: 855.625 opciones virtuales a €0,01.

Las modelo como warrants por términos: en base y bull convierten, en el bear no. Además ~1%/año de SBC de planes de
empleados.

**Reconciliación con la métrica obligatoria (compounder → ROIC incremental / valor "normalizado hoy"):** el negocio
de HOY normalizado (€/u Merchant promedio 2024-26 €307 × 845k, Retail −€25M → post-FP ~€208M × 11x + caja €604M)
vale **~€13/acción**. Con el promedio 2021-26 (€196/u) vale **~€8,4**. El E[V] de los escenarios (€26,4) es **2x** eso.
**La diferencia ES el crecimiento + apalancamiento operativo a 2030** (unidades +36%, Retail a rentable), que se
apoya en un ROIC incremental medido de 39-65%, pero **nunca probado a través de un ciclo de precios**. Los escenarios
son bastante más optimistas que una normalización del presente → **bajo la convicción**.

#### 4bis. Retorno — LAS DOS métricas + sensibilidad

- **E[V] = 0,20·€46,86 + 0,55·€27,86 + 0,25·€6,65 = €26,36 ($28,23).** E[V]/precio 1,76x → **CAGR del valor esperado
  15,2%/año a 4 años** vs hurdle satélite 15% → **prácticamente IGUAL al hurdle.**
- **Promedio ponderado de los CAGR por escenario: 11,2%/año** (bull +33,0%, base +16,8%, bear −18,4%).
  **Pérdida permanente del bear: −56%.**
- **Sensibilidad (la zona depende de esto):**

| Cambio | E[V] | CAGR |
|----|----|----|
| P(bear) +10pp (0,35) | €24,24 | 12,8% |
| P(bear) −10pp | €28,48 | 17,4% |
| Múltiplo base 10x | €25,29 | 14,0% |
| Múltiplo base 12x | €27,43 | 16,3% |
| EBITDA base −15% | €24,58 | 13,2% |
| Bear al piso real 2023 (€18M) | €25,67 | 14,4% |

  **Y sobre todo: SIN la reclasificación del ABS (deuda del pack), el E[V] cae a €19,78 → 7,2%.** Bear ≈ €0.
- **Retorno por debajo del hurdle en la segunda métrica (11,2%) y apenas sobre él en la primera.** La asimetría
  depende de que el margen 2024-26 sea estructural.

#### 5. Futuro / invertibilidad

- **Arquetipo:** compounder EN FORMACIÓN (plataforma de escala con apalancamiento operativo) con riesgo cíclico
  (precio de usados). No es una cíclica clásica: no tiene mid-cycle rentable en su historia.
- **Riesgo remanente: escala** (¿crece sin romper el margen?).
- **Inflexión verificable ≤24m:** FY2027 (reporte feb-2028) con Retail ≥ break-even anual y Merchant ≥€350/u con
  unidades +8-10% → adj EBITDA ≥€300M. Antes: la guía 2027 el 24-feb-2027.
- **Tracción 4/4:** revenue recurrente real, €9,3B TTM.
- **Financiación:** autofinanciada (caja neta corporativa €604M, FCF positivo). La única dependencia externa es la
  renovación de las facilities ABS (merchant ene-2027, inventario nov-2027).
- **Referencia externa de trayectoria:**
  - **Guía FY2026:** adj EBITDA €250-275M, GP €1,1-1,2B, 940k-1,0M unidades. Mi base usa el punto medio.
  - **Consenso:** agregadores (StocksGuide ~mar-2026, Chartmill, sin fecha; no pude abrir las páginas, 403 → vigencia
    no comprobada) mostraban adj EBITDA 2027 ~€364-383M. stock3 (feb-2026) estimaba ventas 2027 €10,66B y EPS €1,01.
    Desde entonces GS, UBS, Jefferies y Berenberg recortaron, y MS dice que las expectativas 2027 son altas.
  - **Mi base 2027 (€303M adj, ventas €10,57B) está ~17-21% por DEBAJO del consenso de EBITDA** y en línea en ventas.
    Ver variant.
- **Test de atraso:** si todo sale como el base pero **2 años más tarde** (el EBITDA 2030 = el del base 2028), el E[V]
  baja a €18,49 → **~5,4%/año**. No hay pérdida permanente ni necesidad de capital, pero queda muy por debajo del
  hurdle. El retorno depende de la VELOCIDAD, no solo de la dirección.
- **Supuesto crítico no verificado:** que el salto de EBITDA/unidad de Merchant (€58-82 en 2022-23 → €378 en el 3T26)
  sea estructural (sistema de trading, escala, finanzas, rotación) y no un efecto del ciclo de precios de usados.

#### 6. Riesgos / red flags

- **Ciclo de precios de usados (ALTA):** índice AUTO1 −6,3% YoY en nov-26. La única vez que pasó algo así con
  inventario grande (2022) el €/u Merchant cayó −49% y el grupo perdió €166M.
- **Desaceleración (MEDIA):** unidades +22% → +20% → +11%. La guía implica un 4T26 de 208-268k unidades (−5% a +22%
  YoY). Macro: nafta cara y brecha de precios comprador/vendedor que restringe la oferta.
- **Retail nunca fue rentable (MEDIA):** el base le pide +€350/u en 2030 y el bull +€700/u.
- **Refinanciación ABS (MEDIA):** facility merchant con revolving hasta ene-2027 (renovación no encontrada). Inventario
  hasta nov-2027. Covenants no publicados.
- **Calidad de ganancias (BAJA):** el adj EBITDA excluye ~€30M/año (SBC + otros). Leasing ~€53M/año debajo del EBITDA.
- **Mercado (MEDIA):** cortos ~10% del capital (11 fondos). Morgan Stanley €13,50 (debajo del precio). JPM €33.
  Dispersión enorme de targets.
- **Gobierno/dilución (BAJA-MEDIA):** fundador-CEO con dos LTIP grandes (7,5M opciones a €15,76 + hasta 6,245M
  acciones a €25). Si la acción sube, diluyen ~6% del capital.
- **Moneda:** todo en EUR. El pack convierte a USD → el valor en USD de la ficha se mueve con el EUR/USD.
- **Brechas de DATOS (pack de 2ª clase):** pack TTM rotulado FY2025, crecimiento 49% falso, deuda ABS como corporativa,
  sin serie de acciones (dilución None). Datos anuales/TTM sin point-in-time. El Verificador no puede contrastar
  EBITDA, GPU, unidades ni guía (no son tags del pack).

#### 7. COMPROMISOS

- **Escenarios (FY2030, EBITDA post-floorplan, EV/EBITDA, horizonte 4 años para los tres; USD al fx 1,07078):**
  - **bull:** €736,9M = $789.060.000 × 13,0 · p=0,20.
    - FCF acumulado €1.005,5M = $1.076.670.000. Sin emisión ni deuda nueva. SBC 4% acumulado.
    - LTIP: convierte.
    - Valor ~€46,86 ($50,17).
    - Fundamento de p: la tasa base `margin_expand_5y` (~20% de las empresas sostienen expansión de margen operativo
      5 años) es el ancla, porque el bull es sobre todo expansión de margen (2,7% → 4,6%). Además exige ~15% CAGR de
      ventas, lo que bajaría la probabilidad conjunta. Lo compensa que AUTO1 ya encadenó 3 años de expansión. Neto
      0,20, juicio propio, confianza baja.
  - **base:** €477,9M = $511.730.000 × 11,0 · p=0,55.
    - FCF acumulado €682,0M = $730.270.000. Sin emisión, sin deuda corporativa. SBC 4%. Margen adj 3,6%.
    - Valor ~€27,86 ($29,84).
    - Fundamento de p: juicio propio, confianza media, por residuo de bull y bear. La guía FY26 se viene cumpliendo
      (9M €194M vs guía €250-275M) y el base es más conservador que el consenso 2027.
  - **bear:** €88,9M = $95.190.000 × 9,0 · p=0,25.
    - FCF acumulado €132,1M = $141.450.000 (incluye −€50M de deterioro de retención ABS). Sin emisión. SBC 4%.
    - LTIP: no convierte.
    - Valor ~€6,65 ($7,12), −56%.
    - Fundamento de p: juicio propio, confianza media-baja. En 9 años reportados el adj EBITDA del grupo fue negativo
      en 7. El €/u Merchant colapsó −49% en el único episodio de deflación de usados con inventario grande (2022).
      Hoy el índice ya está −6,3% YoY. Pero el GPU récord del 3T26 en plena deflación es evidencia en contra →
      0,25 y no más.
- **Ajustes del balance de hoy (fuera del FCF):**
  - **Reclasificación (no es caja nueva):** la deuda ABS sin recurso que el pack cuenta como deuda corporativa
    (pasivos financieros €1.635,0M al 30-sep-2026 menos €11M de repo con recurso parcial = €1.624,0M = $1.738.950.000)
    se reclasifica como pasivo operativo respaldado solo por inventario y cartera. Reduce la deuda neta. Fuente: Q3
    2026 Report.
  - **Pasivo tipo deuda:** el leasing corriente (€36,8M = $39.410.000 al 31-dic-2025, AR 2025) no está en la deuda
    del pack y se suma a la deuda neta.
  - Neto: caja neta corporativa €603,7M ($646,4M).
- **Falsador principal (DURO, económico, calibrado, NO disparado):**
  - Condición: "EBIT IFRS (operating_income_loss) FY2027 < €150M (≈ $160.620.000 al fx del pack)". Período FY2027,
    límite 2028-03-31.
  - Calibración: el base exige ~€212M de EBIT en 2027. El bear da ~€104M. El TTM de hoy es €149,0M y el FY2026E
    ~€169M, así que no está disparado. Por debajo de €150M el apalancamiento operativo se terminó con +8-10% de
    unidades.
  - Vara: el EBIT auditado del AR 2027 y el operating income del pack.
  - Consecuencia: SALIDA (despierta al PM).
  - Secundario BLANDO (compuesto): GPU Merchant < €900 en dos trimestres consecutivos **Y** AUTO1 Group Price Index
    YoY < −5% → compresión cíclica confirmada. Límite 2027-12-31.
  - Secundario BLANDO: unidades Merchant YoY < +5% en dos trimestres consecutivos de 2027 → se frenó la toma de cuota.
  - Secundario BLANDO (hito): una facility ABS clave (merchant ene-2027 / inventario nov-2027) no se renueva antes
    del fin de su revolving period.
- **Clasificación: SATÉLITE.** Negocio real, autofinanciado, con revenue recurrente. Pero rentable hace solo 3 años,
  con márgenes finos, exposición al ciclo de precios y Retail todavía en pérdida → no core. Hurdle 15%.
- **Arquetipo: compounder (en formación).** Métrica obligatoria: ROIC incremental, rango 0,39-0,65 (2024→TTM, con/sin
  caja excedente; medido en upswing). Banda:
  - g exigido por el precio: 0,169 (CAGR de EBITDA post-FP 2026→2030 para rendir 15%).
  - g sostenible: 0,08-0,22.
  - Precio de referencia: $16,05 (€14,99).
- **Factores/drivers:**
  - Primario: idiosincrático (ciclo europeo de autos usados y consumo; no lo comparte con el resto del universo).
  - Secundario: costo de capital (fondeo ABS, demanda de crédito al consumo, tasa EURIBOR).
- **Variant perception:**
  - **Consenso:** targets promedio ~€29 (nov), 11 de 13 en compra. El precio (−52%, ~10% de cortos) descuenta
    desaceleración + margen cíclico.
  - **Mi vista:** (a) mi EBITDA 2027 (€303M) está **por debajo del consenso** (€364-383M, viejo) → coincido con MS en
    que 2027 está alto. (b) Pero a ~11x TTM y ~10x NTM, con €604M de caja neta corporativa, el precio exige ~17% de
    CAGR de EBITDA y mi base da ~19% → diferencia **chica**. (c) Hipótesis, NO verificada: los screens que leen el
    EV con ABS (pack: EV/ventas 0,46x, EV ~$4,6B) sobrestiman el apalancamiento.
  - **Se resuelve con:** la guía 2027 (24-feb-2027) y el GPU Merchant del 1S27 con precios de usados en baja.
  - **No tengo una variant fuerte → beta con algo de asimetría, no alpha claro.**
- **Convicción: 0,40.** El negocio y la caja son sólidos. El retorno esperado roza el hurdle (15,2%) pero el promedio
  de CAGRs da 11,2%. El valor depende del supuesto estructural no probado, de la reclasificación del ABS y del ritmo.
  Es un dato de 2ª clase: el Verificador no contrasta EBITDA ni unidades.
- **Zona esperada:** la mecánica de la ficha, con la reclasificación del ABS, daría **COMPRA en el borde**: gatillo
  compra ≈ $16,14 (≈€15,07) vs precio $16,05. Es una COMPRA de margen cero: P(bear)+10pp o múltiplo base 10x la llevan
  a MANTENER, y sin la reclasificación cae a RECORTE.

---

## MEMO TLN

### MEMO DE INVERSIÓN — TALEN ENERGY (TLN) · deep goteo-fiel · 2026-12-22

**Frescura:** 10-Q 3T26 (período al 30-sep-2026, accn 0001622536-26-000086, LEÍDO completo), 8-K/EX-99.1 de resultados
3T26 (3-nov-2026, con guía 2026-27), 8-K del 29-sep-2026 (sucesión de CEO + monetización de capacidad + ASR, con su
EX-99.1), 8-K del 12-nov-2026 (ventas de capacidad bilaterales), 10-K FY2025 (accn 0001622536-26-000017), S-3ASR del
18-jun-2026, transcripción de la llamada 3T26 (Motley Fool), informe PJM de la BRA 2028/29, carta OPSI al Board de PJM
(14-dic-2026), precios Yahoo al 21/22-dic-2026. Toda la evidencia central tiene ≤90 días. Data pack 2026-12-22.

**Barrido de eventos materiales (cito o descarto cada uno):**
- **8-K 2026-11-12 (ítem 8.01): ventas de capacidad bilaterales con una contraparte investment grade.** Guernsey vende
  750 MW UCAP para los años PJM 2029/30 a 2035/36 ("expected to generate approximately $100 million per year in
  revenue" ≈ $365/MW-día, por ENCIMA del techo del collar), más 588 MW de Guernsey solo para 2029/30 y toda la UCAP
  de Waterford para 2029/30 a 2031/32. Sin condiciones de cierre. MATERIAL: es validación de un tercero de que el precio
  de capacidad de escasez se puede contratar a 7 años, y sube la porción contratada del margen bruto al 40% hasta 2036
  (declaración de la empresa, comunicado del 11-nov). Va al bull y al bear (piso de ingresos).
- **8-K 2026-11-03 (ítems 2.02/9.01): resultados 3T26 + guía.** Adj EBITDA 3T $669M, Adj FCF $433M; reafirma 2026
  (Adj EBITDA $2.050-2.200M, Adj FCF $1.225-1.325M) e introduce 2027 (Adj EBITDA $2.500-2.850M, Adj FCF $1.500-1.750M).
  MATERIAL: es la referencia externa del base.
- **8-K 2026-08-05 (ítems 2.02/9.01): resultados 2T26.** Superado por el 10-Q 3T y la guía de noviembre; lo descarto
  como fuente de números (rancio), sin contenido que cambie la tesis más allá de lo que recoge el 3T.
- **Fuera del barrido determinista pero MATERIAL (el pack no lo trae porque es anterior al 10-Q 3T y el balance del
  10-Q es del 30-sep):** 8-K del 29-sep-2026 → (a) **monetización de capacidad**: el 1-oct-2026 Talen vendió a Citi los
  flujos de ~$1.500M de ingresos de capacidad PJM ya adjudicados (años 2027/28 y 2028/29), recibió $1.343M netos
  (descuento $157M, SOFR+200) y la registra como PASIVO; PJM le repaga a Citi $432M en 2027, $757M en 2028 y $311M en
  2029; (b) **ASR de $1.500M** fondeado con esa plata + caja: el 1-oct recibió y retiró 3.811.460 acciones (80%), el resto
  se liquida a más tardar en el 1T27; (c) **sucesión**: Terry Nutt (hoy President, ex-CFO) es CEO desde el 1-ene-2027;
  Mac McFarland se retira. También: Form 144/Form 4 de ventas de insiders casi semanales entre nov y dic-2026 (montos no
  leídos uno por uno; GuruFocus reporta $35,9M vendidos en 12 meses — fuente de medios); el S-3ASR (18-jun-2026)
  registra para reventa las 2.399.998 acciones que recibió Energy Capital Partners por Cornerstone (~5,5% del capital,
  overhang). Recompra fuera del ASR: 600.000 acciones en el 3T a $339,48 promedio.
- **Hoy (22-dic-2026, después de las 16 h ET) PJM publica la BRA 2029/30**, corrida bajo un collar con techo ~$337,83 y
  piso ~$181,91 (según medios; el techo/piso exacto no lo leí en un documento de PJM). Al escribir este memo el
  resultado NO está publicado; el mercado y el monitor esperan que liquide en el techo. Lo trato como catalizador.

---

#### 1. Negocio y posición

Talen es un **productor independiente de energía (IPP) mercante** con ~15,5 GW en EE.UU., ~13 GW en PJM: 90% de
Susquehanna (2,2 GW netos nucleares, costo all-in ~$27/MWh en 2025 según el 10-K), ciclos combinados H-class nuevos
(Freedom y Guernsey, 2,8 GW, comprados en nov-2025 por $3.800M), Cornerstone (Waterford, Lawrenceburg y el peaker Darby,
~2,6 GW, cerrado el 15-jun-2026 por $3.544M: $2.617M cash + 2.399.998 acciones), peakers/intermedias (Brunner Island y
Montour a gas) y Brandon Shores/H.A. Wagner bajo contratos RMR. Gana plata por tres vías: (i) **capacidad PJM**
(subastas BRA, precio por MW-día disponible), (ii) **energía** (spark spread de los ciclos combinados y margen de la
nuclear sobre el precio PJM, con cobertura) y (iii) **contratos**: el PPA con AWS (hasta 1.920 MW nucleares a precio fijo
hasta 2042, con compromisos mínimos que suben a 840 MW en 2029 y volumen pleno a más tardar en 2032), los RMR
($145M/año Brandon Shores + $35M/año Wagner, extendidos a mayo-2031 por FERC en ago-2026, con pedido de rehearing) y
las ventas bilaterales de capacidad de nov-2026.

**Dónde se captura el valor y por qué Talen:** hoy el cuello de la cadena "datacenter → electricidad" en PJM es la
**capacidad firme existente**: el informe de PJM de la BRA 2028/29 muestra que el sistema procuró 149.181,6 MW UCAP,
**6.831,3 MW por debajo del Reliability Requirement**, con reserva de 14,7% contra 20% objetivo, y que sin el collar la
misma subasta habría liquidado en **$554,72/MW-día** (contra $325 con techo). El que controla MW firmes ya construidos
e interconectados captura la escasez; el que tiene que construir enfrenta colas de interconexión y turbinas. Talen no
tiene un activo único: tiene **MW existentes en la zona correcta** (PPL/AEP/BGE) y compró más (5,4 GW en 12 meses). La
ventaja es de posición/escala y de asignación de capital (recompra: un tercio de las acciones de la emergencia), NO un
moat tecnológico. El contrafáctico relevante es regulatorio, no competitivo: **el precio lo topa la política** (los
gobernadores forzaron el collar $175-325 para 2026/27-2027/28; FERC lo extendió a 2028/29 y 2029/30 en abr-2026; la
carta de OPSI del 14-dic-2026 pide correr la BRA de mayo-2027 CON el collar o demorarla a mayo-2028 para rediseñar el
mercado). Es decir: la escasez existe, pero quien la cobra la reparte la regulación.

**Respuesta de la oferta:** en la BRA 2028/29 entraron solo 524,7 MW UCAP de generación nueva/uprates; la Reliability
Backstop Procurement (contratos de 15 años, nueva capacidad en servicio hacia 2032) arranca en 2027 con un techo de
oferta de **$555/MW-día** = costo nivelado de lo nuevo. Lectura: la oferta nueva llega recién 2030-32 y cuesta más que
el techo actual del collar, lo que da soporte al precio de capacidad DENTRO del horizonte; el riesgo es que la RBP y el
rediseño de 2027 bajen el precio para los MW existentes después de 2030.

**Qué paga el mercado sobre normalizado:** comparables (Yahoo quoteSummary, 22-dic-2026; base EBITDA de Yahoo, no
homogénea con el Adj EBITDA de Talen): **VST** EV $72.200M, EV/EBITDA TTM 9,2x, P/E fwd 15,1x; **NRG** 11,3x / 11,4x;
**CEG** (nuclear pura, mayor calidad de contrato) 12,9x / 21,0x. Talen, con mi EV económico (ver §3), cotiza a 13,7x el
Adj EBITDA 2026E y **10,9x el 2027E**: en línea con el grupo sobre el año guiado, pero ese año guiado es el pico de un
régimen de capacidad topado. La diferencia de ciclo entre TLN y VST/NRG (que comparten el motor PJM) se explica por
mezcla: TLN es casi 100% PJM y mercante + nuclear con PPA; VST/NRG tienen retail y ERCOT. Mismo motor de demanda,
distinta sensibilidad.

**Evidencia cuantitativa de posición (por origen):** capacidad liquidada 10.180 MW a $325/MW-día en la BRA 2028/29
[10-Q 3T26, hecho]; contratado 40% del margen bruto hasta 2036 [comunicado 11-nov-2026, declaración de la empresa];
costo nuclear ~$27/MWh [10-K FY2025, declaración de la empresa]. No hay datos públicos homogéneos para afirmar que Talen
gane cuota frente a VST/CEG: **posición relativa no determinable** más allá de "MW existentes en zona escasa".

**Reinversión:** el recorrido de reinversión orgánica es chico (nuevo gas solo con contrato de 15 años/RBP, según el
CEO); el capital vuelve vía **recompras** (SRP de $3.000M hasta 2028, incluido el ASR de $1.500M; ~70% del Adj FCF anual
a recompras según la llamada) y vía M&A apalancado de activos existentes. Es un "compounder de recompras" sobre un flujo
cíclico/regulado, no un reinversor.

#### 2. Funding y calidad financiera (POR FLUJO + disponibilidad real)

**Flujo 9 meses 2026 (10-Q/EX-99.1, GAAP):** OCF **$490M**, después de una salida única de **$500M** por liquidación
en efectivo de premios de acciones de la emergencia (pasivo de SBC de $501M al 31-dic-2025) — ex esa partida, OCF
~$990M. Capex de PP&E **$348M** + combustible nuclear **$101M** → **FCF GAAP 9m = $41M** (≈ $541M ex la salida
única). Contra eso, el **Adj FCF de la empresa fue $995M**: la brecha (~$450M en 9 meses) es la salida única de SBC,
**~$249M de capex de desarrollo/crecimiento/conversión que el Adj FCF excluye por definición** (capex PP&E+nuclear $449M
vs capex ajustado $200M; el segmento "Other" —Colstrip + "development activities"— gastó $273M en 9m sin que el 10-Q
explique en qué: brecha informativa), colateral (−$68M) y capital de trabajo. Además el Adj EBITDA suma de vuelta
**SBC de $127M en 9m** (~$170M/año): es costo real que se paga con dilución o con caja (impuestos de net-settlement:
$141M en 9m, en financiamiento). **El "Adj FCF por acción" que guía la empresa NO es caja libre para el accionista.**

**El pack trae fcf = $606M (FY2025, OCF $704M − capex $98M) y "no quema": ojo, ese capex no incluye el combustible
nuclear ni el capex de crecimiento, y es pre-adquisiciones.** El negocio sí genera caja positiva de forma recurrente
(no quema), pero la conversión GAAP del Adj FCF en 2026 fue ~55%.

**Cómo se financió 2026:** las compras de Cornerstone ($2.569M cash netos) y de Freedom/Guernsey ($3.800M, 2025) se
pagaron con **deuda**: en 2026 emitió $4.000M de notas no garantizadas (2031 6,125% $1.500M; 2033 6,375% $2.500M) y
rescató $1.200M de notas garantizadas al 8,625%. Las recompras ($502M en 9m + ASR $1.500M en oct) se financiaron con
caja y con la **monetización de capacidad**, que es deuda de corto plazo con otro nombre (el CFO: "a lot of folks are
going to treat the capacity monetization as short-term debt").

**Balance y disponibilidad REAL (al 30-sep, con eventos posteriores):** deuda principal **$9.689M** (carrying $9.569M,
la del pack), caja **$335M** al 30-sep → **$220M al 30-oct** (después del ASR). Liquidez disponible **~$1.600M** al
30-oct (caja $220M + RCF de $1.350M SIN usar, vence dic-2029); LCF $1.500M solo para cartas de crédito ($482M usados).
Hedging con gravamen de primer grado (secured ISDAs ~$1.100M) → poco colateral en efectivo. Vencimientos: solo
amortización de ~$29M/año hasta 2030 (TLB-1 extendido a nov-2032; TLB-2 dic-2031; notas 2031-2036). **No hay muralla de
vencimientos dentro del horizonte; el RCF vence dic-2029 y hay que renovarlo.** Covenants: las restricciones de pagos
(10-K) permiten recompras ilimitadas con apalancamiento neto ≤2,5x, y por "builder basket" con ≤3,75x o cobertura de
cargos fijos ≥2,0x; el covenant financiero del RCF NO lo verifiqué (no leído). Al 30-sep "TES was not in default".

**Ajustes del balance de HOY (fuera del FCF — el pack los omite):**
1. **Pasivo tipo deuda: obligación por la monetización de capacidad, $1.500.000.000** (nominal a repagar por PJM a Citi
   en 2027-29: $432M/$757M/$311M; fecha 1-oct-2026; fuente 10-Q 3T26 nota 3). Lo cargo al nominal porque mis
   escenarios proyectan el FCF CON los ingresos de capacidad que en realidad van a Citi (igual que el Adj FCF de la
   empresa, que según el comunicado del 29-sep es ~$4.000M 2S26-2028 "antes" y ~$2.800M "después" de la monetización).
2. **Caja no disponible: $115.000.000 de caja usada en el ASR después del cierre** (caja $335M al 30-sep → $220M al
   30-oct; el ASR costó $1.500M contra $1.343M netos de la monetización; fuente EX-99.1 del 3-nov-2026). El pack ya
   descuenta las 3,81M acciones retiradas (43.505.312 en la portada del 10-Q) pero no la caja que salió para pagarlas.
Con eso la **deuda neta económica de hoy = $9.234M (pack) + $1.500M + $115M = $10.849M** (vs $9.234M del pack).
No hay convertibles, preferidas ni warrants (no hay instrumentos de capital que inventariar).

**Test de atraso (cuantificado):** "todo sale bien pero 2 años más tarde" en TLN significa (a) los contratos nuevos de
datacenter/aceleración de AWS llegan 2 años tarde y (b) el desapalancamiento a 3,5x se corre de 2S27 a 2S29. Ninguno
amenaza la solvencia: el FCF (mi definición, después de capex de crecimiento y SBC en caja) sigue positivo aun en el bear
($1.290M → $710M/año), la nuclear tiene el PTC como piso y no vence deuda antes de 2030. El costo del atraso es de
VALOR (menos recompras a precio bajo, ~$2/acción/año de Adj FCF por año de atraso de AWS según la empresa, y más tiempo
a 4x de deuda/EBITDA), no de financiamiento. Capacidad TEÓRICA de cobertura: con EBITDA −40% (~$1.600M) el interés
(~$600M) se cubre 2,7x; la liquidez de $1.600M cubre >2 años de FCF cero. No es garantía: el RCF y su covenant (no
leído) se renegocian en 2029, justo donde caería el bear.

#### 3. Valuación que exige el precio

- **Precio $422,12** (cierre 21-dic). Máximo 52s **$449,84** (18-jun-2026, cierre de Cornerstone) → **−6,2%**; mínimo
  **$279,77** (15-sep-2026). Market cap $18.364M con 43.505.312 acciones.
- **EV del pack $27.598M** (usa la caja del 30-sep y no la monetización) vs **EV económico $29.213M** ($18.364M +
  deuda neta económica $10.849M).
- **Múltiplos sobre Adj EBITDA (EV económico):** TTM ($382M del 4T25 + $1.516M de 9m26 = $1.898M) **15,4x**; 2026E (guía
  media $2.125M) **13,7x**; **2027E (guía media $2.675M) 10,9x**. Deuda neta económica / Adj EBITDA 2027E = **4,1x**
  (objetivo de la empresa 3,5x en 2S27). Los múltiplos GAAP no sirven: el resultado operativo GAAP TTM del pack ($80M) y
  el "EBITDA proxy" ($506M) están deformados por pérdidas no realizadas de derivados ($555M en 9m26).
- **P/E** sobre consenso (Yahoo, 20 analistas): 2026E EPS $22,86 → 18,5x; **2027E $32,34 → 13,1x** (el consenso está en
  el TOPE de la guía de resultado neto 2027, $1.105-1.405M). Precio objetivo medio $464.
- **P/Adj FCF:** con la guía (42,9M acciones post-ASR): 2027 $38/acción → 11,1x (9,0%); 2028 $48 → 8,8x (11,4%). **Neto
  de la monetización** que va a Citi: 2027 ~$27,8/acción (15,2x), 2028 ~$30,3 (13,9x), 2029 ~$40,7; y restando SBC
  (~$4/acción) y capex de desarrollo, menos todavía.
- **Qué descuenta el precio:** a $422 el mercado paga ~10x una EBITDA de ~$2.900M **en forma permanente** (EV económico
  $29.213M / 10x ≈ $2.921M) — es decir, el EBITDA 2028-29 que implica la guía (precio de capacidad en el techo del
  collar + curvas forward de sep-2026) tratado como nivel estable, sin crecimiento. Equivalente: el Adj FCF/acción 2028
  de $48 capitalizado a ~11% sin crecer. Para rendir el hurdle de 15%/año a 3 años, el valor a fin de 2029 tendría que ser
  ~$642/acción: con mi base de flujo y recompras (deuda neta ~$9.614M, 36,8M acciones) exige EV ~$33.300M → **EBITDA
  2029 ~$3.330M a 10x** (+13% sobre lo que implica la guía) **o 11,3x sobre mi base de $2.950M**. Exigente: pide que el
  régimen de escasez no solo dure sino que se re-pague más caro.
- **Movimientos >30% en 6 meses:** (a) **−35% entre el 18-jun ($436) y el 15-sep ($282)**, contra −14% de VST, −22% NRG,
  −5% CEG: una parte es sector; el resto (−15 a −20 pp idiosincráticos) NO lo pude atribuir con evidencia —hipótesis no
  verificadas: apalancamiento post-Cornerstone, overhang de las 2,4M acciones de ECP registradas para reventa, propuesta
  IRAS de PJM de ago-2026 (rechazada por FERC el 9-oct)—: **brecha informativa**. (b) **+50% desde el 15-sep** contra +3% a
  +8% de los pares: explicado por el ASR por >10% del capital + monetización (29-sep, la semana siguiente +18%), la guía
  2027 y los contratos de capacidad (3 y 9-12 nov) y un rally SECTORIAL del 11 al 21-dic (TLN +17%, VST +19%, CEG +24%,
  NRG +13%) cuyo disparador no verifiqué (hipótesis: cierre de la BRA 2029/30 el 15-dic, carta OPSI pro-collar del
  14-dic, agenda FERC del 17-dic).

#### 4. Escenarios — tablas por año × escenario (Adj EBITDA USD; horizonte FY2029 = 3 años; EV/Adj EBITDA)

Supuestos comunes: deuda neta inicial **$10.849M** (pack + ajustes), 43.505.312 acciones; el ASR remanente (20%) se
liquida en el 1T27 sin caja adicional (~0,15M acciones más, estimado con un VWAP ~$385; si el promedio supera ~$394 la
empresa podría deber acciones/caja); SBC ≈ 2,4% de dilución acumulada (≈0,35M acciones/año); capex de mantenimiento +
combustible nuclear $370M/año (guía 2027 $355-385M); interés en caja según guía 2027 ($585-615M) y bajando con la
deuda; FCF = Adj EBITDA − capex de mantenimiento − capex de crecimiento − interés − impuestos − pensiones − SBC en caja.
**El FCF de mi tabla es BRUTO de la monetización** (porque la obligación de $1.500M ya está en el balance inicial).

**Referencia externa:** guía 2027 Adj EBITDA $2.500-2.850M / Adj FCF $1.500-1.750M; outlook de Adj FCF/acción $48
(2028) y $46-50 (2029) con 42,9M acciones, "$56-60" en 2029 con recompras, "~$6.000M de Adj FCF acumulado hasta 2029";
curvas forward al 30-sep, "backwardated"; sin contratos nuevos de gran carga. Eso implica Adj EBITDA ~$3.100M en
2028-29. Cobertura: 70% de 2027, 35% de 2028, 2029 abierto salvo AWS.

**BASE (p = 0,55)** — la guía se cumple con un descuento chico en los años abiertos; el régimen de capacidad del collar
dura hasta 2030 y el mercado lo sigue pagando a fin de 2029; sin contratos nuevos:
| FY | Adj EBITDA | Capex mant.+crec. | Interés | Imp. | FCF | Recompras | Deuda neta | Deuda/EBITDA | Acciones |
|----|-----------|------------------|---------|------|-----|-----------|-----------|--------------|----------|
| 2027 | $2.650M | $520M | $600M | $60M | $1.400M | $1.000M (@$430) | $10.449M | 3,9x | 41,4M |
| 2028 | $3.000M | $520M | $585M | $120M | $1.705M | $1.000M (@$460) | $9.744M | 3,2x | 39,6M |
| 2029 | **$2.950M** | $520M | $570M | $160M | $1.630M | $1.500M (@$490) | $9.614M | 3,3x | 36,8M |
FCF acumulado **$4.735M**, distribuciones $3.500M (7,71M acciones recompradas incl. ASR). Salida **10,0x** (entre VST
9,2x y NRG 11,3x; ~40% del margen contratado hasta 2036 justifica no estar en el piso del grupo; crecimiento terminal
~0 → no merece prima) → EV $29.500M − deuda neta $9.614M = equity $19.886M / 36,84M = **$539,8/acción**.

**BULL (p = 0,25)** — el collar cae o se sube (simulación sin tope: $554,72), Talen firma ~1 GW de contrato de gran carga
(la empresa estima ~$5/acción de Adj FCF) y AWS se acelera (~$2/acción por año), curvas planas (+$2-3/acción):
| FY | Adj EBITDA | FCF | Recompras | Deuda neta | Deuda/EBITDA | Acciones |
|----|-----------|-----|-----------|-----------|--------------|----------|
| 2027 | $2.800M | $1.430M | $1.200M (@$480) | $10.619M | 3,8x | 41,2M |
| 2028 | $3.300M | $1.870M | $1.400M (@$530) | $10.149M | 3,1x | 38,9M |
| 2029 | **$3.550M** | $2.050M | $1.600M (@$580) | $9.699M | 2,7x | 36,5M |
Capex de crecimiento $250M/año (el contrato nuevo lo pide). FCF acumulado **$5.350M**, distribuciones $4.200M (8,05M
acciones). Salida **11,5x** (debajo de CEG 12,9x: más contrato y más crecimiento que hoy, pero sigue siendo PJM mercante)
→ EV $40.825M − $9.699M = $31.126M / 36,50M = **$852,8/acción**.

**BEAR (p = 0,20)** — la tesis FALLA: el rediseño de mercado de 2027 (o un collar más bajo) y la oferta de la RBP le
sacan la renta de escasez a los MW existentes después de 2030, las curvas de energía vuelven a niveles de 2024-25 y la
narrativa IA se desinfla. ANCLADO AL PISO REAL: el peor año real de la serie es **2024, Adj EBITDA $770M** con capacidad
a $28,92-49,49/MW-día y ~10,3 GW (~$75/kW-año); a 15,5 GW eso son ~$1.160M. Pero hasta mayo-2030 la capacidad YA está
liquidada (2027/28 $333,44; 2028/29 $325; 2029/30 con piso ~$182): sumando ese piso contractual de capacidad (~+$700M
vs 2024) el valle REAL alcanzable en 2029 es **~$1.850M**:
| FY | Adj EBITDA | FCF | Recompras | Deuda neta | Deuda/EBITDA | Acciones |
|----|-----------|-----|-----------|-----------|--------------|----------|
| 2027 | $2.450M | $1.290M | $1.000M (@$380) | $10.559M | 4,3x | 41,1M |
| 2028 | $2.150M | $1.000M | $0 | $9.559M | 4,4x | 41,4M |
| 2029 | **$1.850M** | $710M | $0 | $8.849M | 4,8x | 41,8M |
Capex de crecimiento $100M/año, impuestos mínimos (PTC nuclear), interés fijo (notas a tasa fija, sin refinanciación
antes de 2031). FCF acumulado **$3.000M**, distribuciones $1.000M (2,78M acciones; permitidas por el test de cobertura
≥2,0x aunque el apalancamiento pase 3,75x). UNA sola penalidad: **valle de métrica con múltiplo normalizado 9,0x** (=
VST hoy, el comparable más cercano) → EV $16.650M − $8.849M = $7.801M / 41,77M = **$186,8/acción (−55,8%)**. No es
quiebra: el FCF sigue positivo y no hay vencimientos; es pérdida de renta de escasez + de-rating con 4,8x de deuda.
**Contraste con la peor valuación real:** en el mínimo de 52 semanas ($279,77, 15-sep-2026) TLN cotizó a ~10,6x el Adj
EBITDA 2026E de la guía (EV ~$22.500M con ~47,5M acciones y la deuda neta del 30-sep) y ~14x el TTM de esa fecha
($1.592M); el 9x de mi bear queda POR DEBAJO de ese peor múltiplo observado de 2026 → puede castigar de más si el
mercado mantiene la prima post-IA (sensibilidad abajo). El valle pre-IA (2023, acción ~$53-57) habría sido bastante más
bajo, pero no pude reconstruir su EV/EBITDA con datos verificados.

**Reconciliación métrica obligatoria ↔ escenarios:** la métrica del arquetipo es EV/EBITDA a mitad de ciclo. Mi
**EBITDA mid-cycle = $2.250M** (rango $2.050-2.450M), construido así: promedio real 2023-25 ~$975M (2023 $1.121M
pred+suc, 2024 $770M, 2025 $1.035M) + flota adquirida (+5,4 GW ≈ +$400-510M a la economía unitaria de 2024-25) + precio
de capacidad normalizado a **$250/MW-día** (entre el promedio de la era de excedente 2018/19-2024/25, $84,9, y el techo
del collar $325-338, porque el sistema está 6,8 GW corto y el costo de lo nuevo es ~$555) (+~$780M vs 2024) + contratos
AWS/RMR (+$150-250M). Es **expansión** respecto del récord histórico de la serie (pack: EBITDA proxy récord $761M; Adj
EBITDA récord $1.121M), explicada casi toda por M&A pagado con deuda y por el cambio de régimen de capacidad — NO es
crecimiento orgánico. A 9,0-10,0x (rango 9-10x) da **$175-314/acción con la deuda neta de hoy (central $242)**; sumando
el exceso ya contratado de 2027-30 sobre el mid-cycle (~+$31/acción), ~$273. El E[V] de los escenarios (**$547**) está
**~+100% por encima**: la diferencia es que los tres escenarios capitalizan a fin de 2029 un EBITDA 2029 que tiene la
capacidad trabada en el techo del collar, y el base/bull lo multiplican como si fuera permanente. **Mis escenarios son
bastante más optimistas que mi propia normalización** — el precio de hoy ($422) también lo es. Esto baja la convicción.

#### 4bis. Retorno — LAS DOS métricas (+ sensibilidad)

- **E[V] = 0,25·$852,8 + 0,55·$539,8 + 0,20·$186,8 = $547,4/acción.** E[V]/precio **1,297x** → **CAGR del valor
  esperado 9,05%/año** a 3 años.
- **Promedio ponderado de los CAGR por escenario: 6,5%/año** (bull +26,4%, base +8,5%, bear −23,8%).
- **Ambas por DEBAJO del hurdle de 15%** (satélite). Pérdida permanente del bear: **−55,8%** a 3 años.
- **Zona implícita:** compra ≲$360 (E[V]/1,15³), recorte ≳$435 (E[V]/1,08³); precio $422 entre ambos.
- **Sensibilidad:** P(bear) +10 pp (bear 0,30 / base 0,45) → E[V] $512, 6,7%/año; −10 pp (0,10/0,65) → $583, 11,4%/año.
  Múltiplo del base 9x → E[V] $504 (6,1%); 11x → $592 (11,9%). Bear a 10,5x (≈ peor múltiplo forward verificado de
  2026) → E[V] $561 (10,0%); bear a 8x → $539 (8,5%). EBITDA del bear $1.550M → E[V] $534 (8,1%). **En ningún caso
  razonable llega al 15%**: hace falta base a ≥12x o EBITDA 2029 ≥$3.330M.

#### 5. Futuro / invertibilidad

Arquetipo: **cíclica regulada con apalancamiento** (IPP mercante en PJM con ~40% del margen contratado). No depende de
un hito binario. El riesgo remanente es de **escala/régimen**: ¿la renta de escasez de PJM sobrevive al rediseño de
mercado de 2027 y a la oferta nueva de 2030-32? La primera inflexión de valor verificable es la **BRA 2030/31** (hoy
programada para mayo-2027; OPSI pide correrla con collar o moverla a mayo-2028): primer precio de capacidad posterior al
collar vigente. Validación de terceros ya existente: AWS (PPA firmado, compromisos mínimos), la contraparte IG que pagó
~$365/MW-día a 7 años por Guernsey, y la propia escasez medida por PJM. Funding: autofinanciado (FCF positivo; liquidez
$1.600M; sin vencimientos antes de 2030). Dependencia de política pública: **ALTA** — el collar, el diseño de la
subasta, la RBP, las reglas de co-location/grandes cargas (FERC) y los RMR son decisiones regulatorias; el PTC nuclear
(IRA) es un piso de ingresos de Susquehanna.

**Supuesto crítico que tumba la tesis:** que el precio de capacidad para los MW existentes después de mayo-2030 se
mantenga cerca de los niveles actuales (≥$250/MW-día). Si el rediseño/collar lo baja hacia la era de excedente, el
EBITDA vuelve hacia ~$1.850-2.050M y, con 4x de deuda, el equity se reduce a la mitad.

#### 6. Riesgos / red flags

- **Apalancamiento económico subestimado por el pack y por el Adj FCF:** deuda neta económica $10.849M (4,1x 2027E,
  5,1x 2026E) vs $9.234M del pack; la monetización ($1.500M) es deuda de corto plazo que el Adj FCF/acción no resta.
- **Calidad del Adj FCF:** excluye capex de crecimiento (~$249M en 9m), suma de vuelta SBC (~$170M/año) y no resta la
  monetización. Conversión GAAP 2026 ~55%.
- **Riesgo regulatorio/político del precio de capacidad** (collar, rediseño 2027, RBP, retraso de la BRA 2030/31,
  rehearing del RMR, reglas FERC de grandes cargas).
- **Concentración**: ~13 de 15,5 GW en PJM; Susquehanna es la mitad de la generación histórica y el activo del PPA con AWS
  (riesgo de parada no planificada + penalidades de Capacity Performance).
- **Integración** de 5,4 GW comprados en 12 meses; asignación de precio de Cornerstone provisoria.
- **Transición de CEO** (1-ene-2027) y ventas de insiders recurrentes (Form 144 nov-dic); overhang de 2,4M acciones de ECP.
- **ASR sin collar**: si el VWAP promedio del período supera ~$394, la liquidación final puede costar acciones o caja.
- **Brechas informativas:** caída idiosincrática de jun-sep 2026 no explicada; capex del segmento "Other" ($273M en 9m,
  "development activities") sin detalle; covenant del RCF no leído; precio del PPA de AWS no publicado; resultado de la
  BRA 2029/30 pendiente (se publica hoy).
- **Problemas del pack:** EV sin monetización ni caja del ASR; RPO ($3.993M) y ev_rpo incluyen ~$1.500M de ingresos ya
  cedidos a Citi; series GAAP (op income, EBITDA proxy, márgenes, revenue) deformadas por MTM de derivados y por M&A/
  fresh-start (FY2022 es la Talen pre-quiebra; FY2023 falta por la partición predecesora/sucesora); goodwill,
  intangibles y long_term_investments de 2016 (rancios); fcf $606M FY2025 sin combustible nuclear; RPO del 5-ago.

#### 7. COMPROMISOS

- **Escenarios (FY2029, Adj EBITDA USD, EV/Adj EBITDA, horizonte 3 años los tres):**
  - **bull:** $3.550.000.000 × 11,5 · **p = 0,25** · FCF acumulado +$5.350M · distribuciones $4.200M (8,05M acciones
    recompradas) · sin emisión ni deuda nueva · SBC 2,4% · valor $852,8/acción. *Fundamento de la probabilidad:* juicio
    propio, confianza baja-media, sin cohorte aplicable (sin_muestra): exige a la vez que el collar caiga o suba (la
    simulación sin tope de PJM da $554,72 y una contraparte IG ya pagó ~$365/MW-día a 7 años), un contrato nuevo de ~1 GW
    que todavía no existe (según un resumen de prensa de S&P de feb-2026 que no leí en la fuente, el rezoning de un datacenter junto a Montour fracasó) y curvas planas; la conjunción de tres condiciones
    la deja en 0,25.
  - **base:** $2.950.000.000 × 10,0 · **p = 0,55** · FCF acumulado +$4.735M · distribuciones $3.500M (7,71M acciones
    incl. el remanente del ASR) · sin emisión ni deuda nueva · SBC 2,4% · valor $539,8/acción. *Fundamento:* residual de
    bull y bear, apoyado en que el 70% de 2027 y el 35% de 2028 están cubiertos, la capacidad hasta mayo-2030 está
    liquidada y el 40% del margen bruto está contratado hasta 2036; la guía 2026 se viene cumpliendo (reafirmada en
    nov-2026). Juicio, confianza media.
  - **bear:** $1.850.000.000 × 9,0 · **p = 0,20** · FCF acumulado +$3.000M · distribuciones $1.000M (2,78M acciones) · sin
    emisión · SBC 2,4% · valor $186,8/acción (−55,8%). *Fundamento:* tasa base = caídas del precio RTO de capacidad
    entre subastas consecutivas en la tabla de PJM 2018/19-2028/29: 3 de 10 transiciones cayeron ≥30% y 1 de 10 más de
    50% (2021/22 $140 → 2022/23 $50); trasladada al caso, la escasez actual (6,8 GW por debajo del requerimiento) la
    baja, pero el riesgo político explícito (collar impuesto por los estados, OPSI pidiendo collar o demora y rediseño en
    2027) la sube → 0,20, juicio con confianza media-baja.
- **Ajustes del balance de hoy (fuera del FCF):**
  - pasivo_tipo_deuda — obligación por la monetización de ingresos de capacidad PJM 2027/28-2028/29 con Citi, **$1.500.000.000**
    nominal, 2026-10-01, 10-Q 3T26 (nota 3).
  - caja_no_disponible — caja usada en el ASR después del cierre (caja $335M al 30-sep → $220M al 30-oct),
    **$115.000.000**, 2026-10-30, EX-99.1 del 3-nov-2026.
- **Instrumentos de capital:** ninguno material (sin convertibles/preferidas/warrants). ASR remanente: ~0,15M acciones a
  recibir sin caja adicional (estimado).
- **Falsador principal (BLANDO — vara externa, hito de terceros; no reduce a un tag XBRL):** "El precio RTO de capacidad
  que fije PJM para 2030/31 (BRA hoy programada para mayo-2027, quizás demorada a mayo-2028) o un diseño de mercado
  aprobado por FERC que aplique a 2030/31 queda **por debajo de $250/MW-día**" → el base (que capitaliza el régimen de
  escasez) queda descartado; consecuencia RECORTE_50 + revisión. Umbral calibrado: $250 es mi precio mid-cycle; el base
  necesita ≥ ~$300 y el bear asume la vuelta hacia la era de excedente. NO está disparado hoy (últimas 4 subastas en el
  techo, $325-333). Fecha límite 2028-07-31. Fuente: informe de resultados de la BRA de PJM.
  - secundario (BLANDO): Adj EBITDA FY2027 reportado **< $2.500M** (piso de la guía; mi base $2.650M, mi bear $2.450M) →
    el base 2027 falla pese al 70% cubierto; fecha 2028-03-15; fuente: 8-K de resultados 4T27. REVISION.
  - secundario (BLANDO, compuesto): apalancamiento neto de la empresa > 4,0x a fin de 2027 **Y** recompras financiadas con
    deuda/monetizaciones nuevas → la asignación de capital sacrifica el balance; fecha 2028-03-15. REVISION.
- **Clasificación: SATÉLITE** — negocio operativo grande y autofinanciado, pero cíclico, regulado y apalancado (4x): no es
  core (sin reinversión rentable propia y con riesgo de régimen) ni especulativa. Hurdle 15%.
- **Arquetipo:** cíclica. Métrica obligatoria: EV/EBITDA a mitad de ciclo, **rango 9,0-10,0x** sobre EBITDA mid-cycle
  **$2.250M** (rango $2.050-2.450M) → valor a mitad de ciclo **$175-314/acción** con la deuda neta de hoy.
- **Factores/drivers:** primario ai_datacenter_capex (la escasez de capacidad PJM y el PPA de AWS vienen de la carga de
  datacenters); secundarios precio_commodity (spark spreads/precio de energía PJM, 2029 abierto) y costo_de_capital (4x de
  deuda, recompras apalancadas). Correlaciona con VST, NRG, CEG y el cuello thermal_gen.
- **Variant perception:** el consenso (precio a −6% del máximo, objetivo medio $464, EPS 2027 en el tope de la guía) compra
  la trayectoria de Adj FCF/acción $38 → $48 → $56-60. NO difiero en el corto plazo (2027 está 70% cubierto y la guía es
  creíble). Difiero en (a) **la vara**: el Adj FCF/acción no es caja del accionista — no resta la monetización
  (~$10/acción en 2027 y ~$18 en 2028), el SBC (~$4) ni el capex de desarrollo, y el EV real es $29.213M, no $27.598M; y
  (b) **la durabilidad**: el precio capitaliza como permanente una renta de escasez topada por la política, que se
  renegocia en 2027 (rediseño, collar, BRA 2030/31). Se resuelve con la BRA 2029/30 (hoy), la decisión sobre la BRA de
  mayo-2027 y el rediseño de mercado de 2027.
- **Checkpoint 12m:** ingresos operativos GAAP FY2027 ~$5.000.000.000 (consenso Yahoo $5.074M; incluye MTM de derivados,
  ruidoso); Adj EBITDA FY2027 $2.650M.
- **Convicción: 0,35** — negocio real con caja y contratos, pero el retorno esperado (9,1%/año; 6,5% ponderado) no llega
  al hurdle, la normalización queda muy por debajo del precio y el resultado depende de decisiones regulatorias de 2027.
- **Zona esperada: MANTENER** (E[V] $547 → compra ~$360 / recorte ~$435; precio $422 entre ambos, cerca del recorte).

---

## MEMO 0522.HK

### MEMO DE INVERSIÓN — ASMPT LIMITED (0522.HK) · deep goteo-fiel · 2026-12-22

**Moneda:** reporta en HK$. Conversión a USD con el fx del pack (0,127655 USD/HK$ ≈ 7,83 HK$/US$; la empresa usa ~7,84).
Valores por acción en **HK$** (el precio del pack es HK$79,5); montos estructurales en USD.

**Frescura (crítico):** último periódico = **anuncio de resultados 3T26** (27/28-oct-2026, 55 días): P&L, segmentos y guía,
**SIN balance ni flujo de caja**. El último balance + estado de flujos es el **Interim Report 1S26 (30-jun-2026, publicado
en HKEX 28-ago-2026, 175 días > 120)** → la foto de caja/deuda es vieja: **baja la convicción**. Leídos COMPLETOS: anuncio
3T26, anuncio 1S26, Interim Report 2026 (HKEX), Annual Report 2025 (estados + notas + resumen de 5 años), anuncio 4T25,
comunicado del 5-nov-2026 (SMT). Externos: 8-K 4T FY26 de Kulicke & Soffa (sec.gov), nota DBS 6-nov-2026, transcript del
call 3T26, Yahoo (historial de precios semanal/mensual 10 años).

**Barrido de eventos materiales (el pack NO trae barrido para extranjeras; lo hice a mano):**
- **Resultados 3T26 (27-oct):** revenue HK$5.247,0M (US$669,2M, +48,7% a/a), bookings récord HK$8.845,1M (+137,9%),
  book-to-bill 1,69 "the highest since Q1 2021", pero con "one-off bulk orders and demand pull-in due to extended lead
  times". **Guía 4T26: US$670-730M** (mid US$700M); bookings 4T por DEBAJO del récord del 3T. En HBM, "larger
  capability-driven investments have been pushed-out". → va al base.
- **SMT retenido (5-nov-2026):** cerró la revisión estratégica (venta/spin-off/listing) y se queda con SMT. Metas 2027 de
  SMT: revenue ~US$1,6B (el doble de 2025), GM ~40%, margen de segmento 20%; cuota de bookings 24%→31%. → declaración de la
  empresa, va al bull como meta, no al base.
- **Venta de NEXX cerrada 3-jun-2026** (operación discontinuada; entrada neta de caja HK$492,3M en el 1S26). **SWAT**
  (subsidiaria china) desinvertida 26-jun-2026: pérdida contable HK$152,5M, no caja. Incorporados.
- **Dividendo interino HK$0,97/acción** (HK$406,8M en la reserva de dividendos al 30-jun), pagado ~31-ago-2026 → sale caja
  DESPUÉS del balance → **ajuste de balance** (abajo).
- **Emisiones / convertibles / recompras / M&A nuevos:** no encontré ninguno posterior al 3T (búsqueda manual; no pude
  usar el buscador de títulos de HKEX). El AR 2025 dice que no hay "equity-linked agreements" fuera del Employee Share
  Incentive Scheme. Vesting programado de acciones del scheme el 15-dic-2026 (dilución menor). Cambio de CEO (Bassel
  Haddad desde agosto-2026). Descartados como no-materiales para el puente, salvo la dilución SBC (incluida).

**PROBLEMAS DEL DATA PACK (2ª clase, Yahoo, sin XBRL):**
1. `revenue` = $2.294,6M rotulado "known_at 2025-12-31 ANUAL" es en realidad **≈TTM a sep-2026** (mi TTM 4T25+1T-3T26 =
   HK$18.108,6M = $2.311,7M; el pack da HK$17.975M, −0,7%). `revenue_fy_prev` = HK$13.229M = **FY2024 tal como se reportó
   originalmente (con NEXX)**. El "+35,9% YoY" mezcla bases (TTM vs FY2024 con NEXX). Serie homogénea (continuing): FY2025
   HK$13.736M vs FY2024 HK$12.483M = **+10,0%**; TTM vs FY2025 = +31,8%.
2. `liquidez` ($750,1M = HK$5.876M) y `long_term_debt` ($506,5M = HK$3.968M) son del **30-jun-2026**, no de 2025-12-31.
   La "deuda" del pack **incluye leasing** (HK$1.706M: 191,0 corriente + 1.515,5 no corriente) + préstamos HK$2.250M (+
   derivados) y dice "corriente 0" aunque incluye la porción corriente. Por eso la caja neta del pack (HK$1.908M) ≠ la de la
   empresa (HK$3.630M, sin leasing). Uso la del pack (consistente con un EBITDA que suma la depreciación de derecho de uso).
3. `operating_income_loss` ($279,9M = HK$2.193M) ≈ TTM (mi TTM HKFRS: HK$2.131,3M). `gross_profit` también ≈ TTM.
4. `cash_runway_months` dice "falta insumo: liquidez" aunque `liquidez` existe (bug del pack; irrelevante, la empresa genera
   caja). `dilucion_12m` None: real = 417,78M (dic-25) → 419,41M (jun-26) acciones, **+0,39% en 6 meses** (scheme).
   `fcf_yield` None (el pack no trae flujo operativo). El pack no ve la **participación en asociada** (HK$2.151M) ni el
   dividendo pagado post-cierre.

---

#### 1. Negocio y posición

ASMPT vende **equipos de back-end** en dos segmentos: **SEMI** (wire/die bonders, flip chip, **TCB — thermo-compression
bonding —**, hybrid bonding, fotónica/ópticos; 3T26: HK$2.934M de revenue, GM ajustado 46,6%, margen de segmento ajustado
20,3%) y **SMT** (pick-and-place SIPLACE para placas; 3T26: HK$2.313M, GM 38,2%, margen 17,7%). Gana dinero vendiendo
máquinas (capex de OSAT/IDM/EMS) → **ingreso transaccional y cíclico**, no recurrente. Clientes dispersos: **top-5 ≈19% del
revenue 1S26** (concentración baja, a diferencia de un ICHR). **China = 42,2% del revenue 1S26** (riesgo geopolítico).

**Dónde se captura el valor / cuello (TSV-hybrid bonding-TC bonders, estado "promesa"):** ASMPT es PARTICIPANTE del cuello,
no su dueño. En TCB chip-to-substrate para lógica de IA dice tener liderazgo (pedidos récord de OSATs del "leading advanced
logic customer"; >50 herramientas C2S en julio) [declaración de la empresa, 1S26/3T26]; en TCB para HBM la decisión de compra
depende del calendario HBM4 y las inversiones grandes se **postergaron** [3T26]; en hybrid bonding el líder es Besi (Applied
Materials sube su participación en Besi a ~20% [The Inference, nov-2026]) y ASMPT está "at various stages of sampling,
evaluation and qualification" con su 2ª generación. La empresa estima el **TAM de TCB >US$1,6B para 2028** [1S26] → aun con
cuota alta, el cuello es una FRACCIÓN de un grupo que facturará ~US$2,5B en 2026. Advanced Packaging total = US$339,0M en el
1S26 (30% del revenue, incluye TCB + SMT de alta precisión + fotónica). **Conclusión: la tesis es más "back-end + SMT
cíclicos con viento de IA" que "dueño de un cuello".**

**Ventaja:** escala y amplitud de portafolio (el único que cubre wire bond + die bond + TCB + HB + fotónica + SMT), base
instalada, I+D sostenida (~HK$1,93B/año en 2025, ~14% del revenue) a través del ciclo. Durabilidad media: en SMT compite con
Fuji/Yamaha/Panasonic/Hanwha; en TCB-HBM con Hanmi/Hanwha/Shinkawa; en HB con Besi/AMAT (cuotas NO verificadas por mí).
**Diferencial empresa vs sector:** SMT ganó cuota de bookings (24%→31%, declaración de la empresa, vigencia no comprobada por
tercero); el resto del crecimiento es el sector (bookings +138% a/a con pull-ins). **Respuesta de la oferta:** lead times
de 6-9 meses en AP → los clientes adelantan pedidos (pull-in), lo que infla bookings hoy y los deprime después; los
competidores (KLIC, Hanmi, Besi) también ampliaron capacidad. **Qué paga el mercado sobre normalizado:** a HK$79,5 el precio
(ver §3) descuenta, a retorno 0%, un EBITDA 2029 ~HK$2,9B ≈ el PROMEDIO histórico; el mercado ya trata 2026-27 como pico.
**Contrafáctico:** el sector que todos amaron (AI packaging) ya decepcionó en precio: **KLIC −55% desde su máximo de 52s,
Besi −58%, Hanmi −61%, ASMPT −67%** [Yahoo, 22-dic-2026] — mismo motor de demanda, misma caída → la caída de ASMPT es
sectorial, no idiosincrática. **Reinversión:** capex chico (HK$0,45-0,48B/año), negocio asset-light; devuelve caja vía
dividendo (~50% del beneficio, interino+final+especial); ROIC incremental no calculado (desconocido).

#### 2. Funding y calidad financiera (POR FLUJO)

**FCF = OCF − capex (PP&E + intangibles) − pago de leasing (HK$M):**
| Período | OCF | Capex PP&E | Intangibles | Leasing | **FCF** | Nota |
|---|---|---|---|---|---|---|
| FY2024 (valle) | 1.020,1 | (343,9) | (100,6) | (205,4) | **+370,2** | capital de trabajo LIBERA en el valle |
| FY2025 (recuperación) | 242,5 | (381,6) | (100,2) | (219,3) | **−458,6** | WC: cuentas a cobrar −1.047,7, inventario −432,8 |
| 1S2026 | 727,3 | (131,2)+(5,5) dep. | n/d (capital additions HK$138,6M) | (109,1) | **≈+481,5** | anticipos de clientes +860,9 |

- **Autofinanciada, pero el flujo del 1S26 lo sostienen los ANTICIPOS de clientes** (HK$1.092M → HK$1.953M), que
  financiaron el armado de inventario (+HK$947,9M) y cuentas a cobrar (+HK$1.194,6M). Si los bookings caen, los anticipos se
  revierten → el FCF de un año de transición puede ser negativo (como 2025: −HK$458,6M) aunque haya beneficio.
- **Dividendos 1S26 HK$472,2M** (final+especial 2025) + interino HK$406,8M en agosto → la caja NO crece por emisiones (no
  hubo); crece por operación + venta de NEXX (HK$492,3M).
- **Balance 30-jun-2026:** caja y depósitos HK$5.876M; préstamos HK$2.250M (sindicado a tasa variable, HK$0,75B swappeado
  a fija, **amortiza en cuotas hasta feb-2029**); leasing HK$1.706M; caja neta empresa HK$3.630M / caja neta pack (con
  leasing) HK$1.908M. Facilidades bancarias "available" HK$3,02B, de las cuales HK$1,56B comprometidas — **no verifiqué
  cuánto está sin usar ni los covenants** (el AR solo menciona cumplimiento de covenants de forma genérica). Sin
  convertibles, warrants ni preferidas.
- **Test de atraso cuantificado:** si el ciclo de AI packaging se corre 2 años y la empresa repite el peor año de flujo real
  (2025: −HK$0,46B) dos veces, más la amortización total del sindicado (HK$2,25B) y sin dividendos: HK$5,47B (caja post-
  interino) − 0,92 − 2,25 = **~HK$2,3B de caja remanente sin emitir ni refinanciar**. Capacidad teórica holgada; el costo
  del atraso es retorno (dividendo recortado, múltiplo), no solvencia.
- **Ajustes del balance de hoy (fuera del FCF):** (a) dividendo interino 2026 HK$406,8M (US$51,9M) pagado ~31-ago-2026,
  posterior al balance del 30-jun → caja que ya no está; (b) participación de 18,99% en Shenzhen Original Advanced
  Compounds / Leading Semiconductor (603991.SH), recibida por la venta de AAMI: valor libros HK$2.151,0M al 30-jun-2026
  (US$274,6M), valor razonable HK$2.365M al 31-dic-2025 [AR 2025]; su resultado ("share of result of an associate") está
  DEBAJO del operating profit → no está en el EBITDA y hay que sumarla aparte. Es una acción cotizada, no caja (posible
  lock-up NO verificado); la tomo a valor libros (por debajo de mi estimación de mercado de hoy, ~HK$3,7B = 29M acciones ×
  CNY115,6, FX y lock-up no verificados).

#### 3. Valuación que exige el precio

- **Precio HK$79,5. Máximo 52s HK$244,4 (intradía, semana del 29-jun-2026) → −67,5%.** Mínimo 52s HK$74,4 (dic-2025).
- Acciones 419,39M (capital social HK$41,941M a HK$0,10 par, 30-jun-2026). **Market cap HK$33,34B (US$4.256M).**
- **EV pack HK$31,43B (US$4.013M)**; EV ajustado (− asociada + dividendo pagado) **HK$29,69B (US$3.790M)**.
- **EBITDA** (operating profit HKFRS, con SBC como costo, + D&A ~HK$0,67B/año; 1S26 D&A = 173,4+114,2+3,3+45,7):
  TTM (4T25-3T26) HK$2.131,3M + ~0,68B = **HK$2,81B (US$358,9M)**; FY2026E **HK$3,42B** (1T-3T reales HK$1.970M de
  operating profit + 4T estimado HK$0,78B con la guía de US$700M); 3T26 anualizado ~HK$3,87B; NTM ~HK$4,3B.
- **EV/EBITDA:** TTM 11,2x (pack) / 10,6x (ajustado); FY26E 9,2x / 8,7x; NTM ~7,3x / 6,9x. **EV/ventas TTM 1,74x.**
- **P/E:** TTM HKFRS ex-ganancia de AAMI (HK$1,27B) **26,2x**; TTM ajustado por la empresa (HK$1,78B) **18,7x**; 2027E
  consenso (DBS HK$2,914B / Everbright HK$3,011B) **~11,1-11,4x**; 2028E Everbright (HK$4,075B) **8,2x**.
- **Qué exige el precio:** para rendir el hurdle de satélite (15%/año a 3 años) desde HK$79,5 hace falta equity terminal
  HK$51,5B (425,7M acciones) → con la caja neta + ajustes + FCF del base − dividendos del base (HK$7,55B netos), EV HK$43,9B
  → **EBITDA FY2029 ≈ HK$4,88B a 9x (o HK$4,39B a 10x)**: es decir, que el PICO de 2027 se vuelva el NUEVO mid-cycle (≥ el
  récord histórico ~HK$4,7B de 2021). **A retorno 0% el precio descuenta un EBITDA 2029 de ~HK$2,9B a 9x** ≈ el promedio
  2021-2026E (~HK$2,75B). (En retorno total, sumando los dividendos, alcanzaría con HK$4,47B a 9x y descuenta ~HK$2,5B.)
- **Caída −67% explicada (parcialmente):** suba dic-25→jun-26 de HK$77 a HK$244 (+217%) por la euforia de AI packaging
  (récord histórico el 22-abr tras 1T26; bookings récord). Bajada en tres tramos: (i) jul-26: el 29-jul cayó hasta −9,6%
  intradía tras el 1S26 "pese a" beneficios +169% (cerró HK$136,9) [The Standard]; (ii) ago-oct lateral HK$155-180; (iii)
  **oct-nov HK$173→HK$80 (−54%)**: semis de HK −6% el 26-oct, call del 3T con postergación de TCB-HBM, Citi baja el múltiplo
  de 40x a 30x P/E 2027 (TP HK$250→190), DBS TP HK$207→175 (6-nov), MS HK$248→215, SMT retenido (sin catalizador de
  separación), 16-nov −6,5% "the AI-chip theme sold off as a group". Las estimaciones de beneficio SUBIERON (Everbright +4/
  +5/+2% para 2026-28) mientras el precio caía → **compresión de múltiplo sectorial**, no deterioro de estimaciones.
  **Hipótesis, no probada:** no tengo el consenso fecha-a-fecha; la secuencia es coherente con KLIC/Besi/Hanmi.

#### 4. Escenarios — tablas por año × escenario (EBITDA HKFRS, HK$B; horizonte FY2029, 3 años; arquetipo cíclica)

**Historia homogénea (serie de 5 años del AR; 2021-23 incluyen NEXX, no reexpresado):** revenue 2021 HK$21,95B (RÉCORD),
2022 19,36B, 2023 14,70B, 2024 12,48B, 2025 13,74B, 2026E ~19,6B. Beneficio antes de impuestos 2021 4,09B, 2022 3,41B,
2023 1,04B, 2024 0,46B, 2025 1,22B (incluye la ganancia de AAMI de HK$1,11B → ~0,10B sin ella). EBITDA aproximado: 2021
~4,7B (D&A 2021 no leída, estimada) · 2022 ~4,0B · 2023 ~1,75B · **2024 ~1,23B** · **2025 ~1,18B** (PISO real: PBT + costo
financiero − intereses ganados + D&A, sin la ganancia de AAMI ni deterioros) · 2026E 3,42B. **Promedio ~HK$2,75B; récord
~HK$4,7B; piso ~HK$1,2B.** Peak-to-trough 2021→2024: revenue −43%, PBT −89%.

**Mid-cycle normalizado: HK$3,2B (US$408,5M)** = +16% sobre el promedio, −32% bajo el récord. Uplift descompuesto (no
probado del todo): (a) mix AP (30% del revenue, SEMI GM a mediados de los 40s vs ~41% en 2025), (b) SMT expuesto a servidores
de IA (>50% de sus bookings 2026 vs 12% en 2024, declaración de la empresa) y ganancia de cuota, (c) TAM secular de
packaging. Sin esa evidencia sería expansión; por eso el mid-cycle queda por debajo del base terminal y del récord.

**BASE (p=0,50)** — 2027 ≈ consenso; normalización cíclica 2028-29 (pull-ins revierten, HBM sigue lento):
| FY | Ventas | EBITDA (margen) | FCF | Dividendos pagados | Caja neta fin (pack, con leasing) | Acciones |
|---|---|---|---|---|---|---|
| 2026E | 19,6 | 3,42 (17,4%) | +0,7 (2S26) | 0 (interino ya en ajuste) | 2,2 | 420,5M |
| 2027 | 23,0 | 4,60 (20,0%) | +2,1 | −1,15 | 3,15 | 422,6M |
| 2028 | 21,5 | 3,95 (18,4%) | +2,6 | −1,35 | 4,4 | 424,1M |
| 2029 | 20,5 | **3,50 (17,1%) = US$446,8M** | +2,2 | −1,2 | **5,4** | 425,7M |
FCF = EBITDA − impuestos (~28% del PBT) − capex 0,4-0,5 − leasing 0,28 ± capital de trabajo (−0,6 en 2027, +0,3/+0,2 al
normalizar). **FCF acumulado 2S26-2029 = HK$7,6B (US$970,2M).** Dividendos ~50% del beneficio: **HK$3,7B (US$472,3M)**
pagados en la ventana. Sin emisiones; sindicado repagado con caja (neutro en deuda neta); dilución SBC +1,5% a 3 años.
Salida **9x** (comparables: KLIC ~10-11x TTM y ~7x run-rate; ASMPT pagó ~7x el EBITDA pico de 2021 y ~12-13x el EBITDA
valle de 2024; 9x = mitad de ciclo) → EV HK$31,5B + caja neta HK$1,908B + ajustes +HK$1,744B + FCF HK$7,6B − dividendos
HK$3,7B = equity HK$39,05B / 425,7M = **HK$91,7/acción** (+4,9%/año; +8,1%/año sumando los dividendos cobrados).

**BULL (p=0,20)** — super-ciclo de AI packaging: SMT cumple su meta (US$1,6B, 20% de margen) y sigue creciendo, TCB gana HBM4/
4E + C2S, fotónica/CPO escalan, hybrid bonding califica:
| FY | Ventas | EBITDA (margen) | FCF |
|---|---|---|---|
| 2027 | 25,5 | 5,40 (21,2%) | +2,4 |
| 2028 | 29,0 | 6,40 (22,1%) | +3,4 |
| 2029 | 31,0 | **7,00 (22,6%) = US$893,6M** | +4,0 |
FCF acum. (con 2S26 +0,7) **HK$10,5B (US$1.340,4M)**; dividendos **HK$4,5B (US$574,4M)**; caja neta 2029 ~HK$7,5B. EBITDA
POR ENCIMA del récord → es EXPANSIÓN (bull), no normalización. Salida **10x** (más calidad/crecimiento; sigue siendo
cíclica) → EV HK$70,0B → equity HK$79,65B → **HK$187,1/acción** (+33,0%/año).

**BEAR (p=0,30)** — "la tesis falla": el ciclo gira en 2027-28 (pull-ins y anticipos se revierten), TCB-HBM se pierde frente
a hybrid bonding/competidores coreanos, SMT vuelve a su margen de valle. **Anclado al PISO REAL 2024-25** (revenue HK$12,5-
13,7B, EBITDA HK$1,18-1,23B):
| FY | Ventas | EBITDA (margen) | FCF |
|---|---|---|---|
| 2027 | 18,0 | 2,60 (14,4%) | +1,4 (libera WC) |
| 2028 | 14,0 | 1,40 (10,0%) | +0,6 (reestructuración) |
| 2029 | 13,0 | **1,25 (9,6%) = US$159,6M** | +0,2 |
FCF acum. **HK$2,9B (US$370,2M)**; dividendos recortados **HK$2,0B (US$255,3M)**; caja neta 2029 ~HK$2,4B; sin emisión ni
deuda nueva (la caja alcanza). **UNA penalidad:** métrica de valle con el múltiplo que el mercado REALMENTE pagó sobre el valle: **12x** (abr-2025,
mínimo HK$42,8 con EBITDA 2024 ~HK$1,23B ≈ ~12-13x y EV/ventas ~1,24x — cálculo aproximado, leasing de dic-2024 no leído).
EV HK$15,0B (EV/ventas 1,15x, apenas debajo del 1,24x del valle real; el peor EV/ventas del historial, ~0,75x en oct-2022, fue
sobre ventas de PICO) → equity HK$19,55B → **HK$45,9/acción (−42%, −16,7%/año)**. No es quiebra: caja neta positiva.

**Reconciliación métrica obligatoria ↔ escenarios:** mid-cycle HK$3,2B × 9x + caja neta + ajustes, HOY = **HK$77,4/acción**
(≈ el precio). El E[V] (HK$97,1) es +25% → la diferencia es sobre todo TIEMPO: valuado a 2029 con el FCF y los dividendos del
base, el mid-cycle da **HK$85,4** vs E[V] HK$97,1 = **+13,7% (dentro de ±20%)**; el resto lo aporta el bull (expansión sobre
el récord).

#### 4bis. Retorno — las DOS métricas + sensibilidad

Convención del sistema: el valor terminal por acción NO suma los dividendos cobrados (se restan como `distributions`).
- **E[V] = 0,20×187,1 + 0,50×91,7 + 0,30×45,9 = HK$97,1/acción.** E[V]/precio 1,22x → **CAGR del valor esperado 6,9%/año**.
- **Promedio ponderado de los CAGR por escenario: 4,0%/año** (bull +33,0%, base +4,9%, bear −16,7%).
- **Ambas por DEBAJO del hurdle de satélite (15%).** Pérdida permanente del bear: −42% a 3 años (−36% sumando dividendos).
- **Retorno total (sumando los dividendos cobrados, sin reinvertir):** E[V] equivalente HK$104,9 → **9,7%/año**; promedio de
  CAGR 7,0%. La convención castiga a una pagadora de dividendos (~2-3% de rendimiento): el PM debería mirar las dos.
- **Sensibilidad (convención del sistema):** P(bear) 20% (base 60%) → HK$101,7 / 8,5%; P(bear) 40% (base 40%) → HK$92,5 /
  5,2%; EBITDA bear HK$1,8B → HK$101,7 / 8,6%; múltiplo base 11x → HK$105,3 / 9,8%; 8x → HK$93,0 / 5,4%. **Ninguna
  combinación razonable llega al 15%** (ni en retorno total): la zona depende de que el EBITDA 2029 del base sea ≥HK$4,4-4,9B
  (que el pico 2027 sea el nuevo normal).

#### 5. Futuro / invertibilidad

Arquetipo: **cíclica establecida** (equipos de back-end + SMT), autofinanciada, caja neta. No depende de un hito binario;
la "inflexión" verificable (≤12 meses) es **si los bookings se sostienen tras el récord del 3T26** (resultados 4T26 ~feb/mar-
2027 y 1T27 ~abr-2027; guía: bookings 4T por debajo del 3T) y si llegan las órdenes de TCB para HBM4/4E. Validación externa:
consenso (DBS 2027: revenue HK$23,9B, beneficio HK$2,9B; MS +20% de revenue 2027, +12% 2028), outlook de AI capex; KLIC
(mismo cuello) facturó US$1.182,9M en FY26 con GM 48,4% y guía de 1T FY27 plana en ~US$410M. Tracción: 4 (revenue recurrente
en el mercado de la tesis: AP 30% del revenue). **Test de atraso:** si todo sale bien pero 2 años más tarde, la caja aguanta
(§2, ~HK$2,3B remanente en el peor caso) y el costo es retorno: con el ciclo corrido, FY2029 se parece al bear/base y el CAGR
cae a ~0-5%. **Supuesto crítico que tumba la tesis:** que el mix AP/IA haya elevado ESTRUCTURALMENTE el margen y el tamaño
mid-cycle (EBITDA ≥HK$3,2B en un año "normal"); si 2026-27 es un pico de ciclo inflado por pull-ins, el valle vuelve a
~HK$1,2B.

#### 6. Riesgos / red flags

- **Ciclicidad + pull-ins:** book-to-bill 1,69 = el más alto desde 1T21, que precedió a la baja 2022-24; la propia empresa
  atribuye parte a "one-off bulk orders and demand pull-in"; los anticipos de clientes sostienen el flujo.
- **TCB-HBM postergado y sustitución por hybrid bonding** (Besi líder; AMAT sube a ~20% de Besi); el HB de ASMPT no está
  calificado.
- **China 42% del revenue** (controles de exportación/aranceles); **ASM International tiene 24,55%** (103,0M acciones) —
  posible overhang si vende (intención no verificada).
- **Management nuevo** (CEO Bassel Haddad desde ago-2026; CFO Katie Xu directora ejecutiva); metas SMT 2027 = declaración.
- **Calidad de beneficio:** muchos ajustes no-HKFRS (SBC HK$92,4M en el 3T, reestructuración, deterioros) y tasa
  impositiva alta (~31% en el 3T, Pillar Two).
- **Brechas informativas:** balance/flujo con 175 días (no hay balance al 30-sep); cuotas de TCB/HBM/SMT no verificadas por
  terceros; la atribución de la caída −54% oct-nov es hipótesis (sectorial); covenants/disponibilidad exacta de las líneas no
  leídas; valor de mercado y lock-up de la asociada no verificados.
- **Pack de 2ª clase:** Yahoo sin point-in-time ni XBRL, etiquetas de período erróneas (§pack); el Verificador no puede
  contrastar nada por XBRL.

#### 7. COMPROMISOS

- **Escenarios (FY2029, EBITDA HKFRS en USD, EV/EBITDA, horizonte 3 años los tres; acciones de hoy 419,39M; SBC +1,5%):**
  - **bull:** EBITDA US$893.585.000 (HK$7,0B) × 10,0 · **p=0,20** · fundamento: ancla `gr_sales_20_3y` (~22%) — el bull exige
    ~16,5%/año de ventas 2026E→2029 desde una base ya inflada SIN valle de ciclo, más margen récord; la conjunta es menor que la
    tasa base, compensada en parte por bookings récord y metas de SMT → 0,20, juicio con ancla, confianza baja · FCF acumulado
    US$1.340.377.500 · dividendos US$574.447.500 · sin emisión ni deuda nueva · valor HK$187,1/acción.
  - **base:** EBITDA US$446.792.500 (HK$3,5B) × 9,0 · **p=0,50** · fundamento: juicio propio, confianza media — 2027 en línea
    con el consenso (DBS/Everbright) y normalización 2028-29 al estilo de los ciclos previos; es el residuo entre las otras
    dos · FCF acumulado US$970.178.000 · dividendos US$472.323.500 · sin emisión · valor HK$91,7/acción.
  - **bear:** EBITDA US$159.568.750 (HK$1,25B) × 12,0 · **p=0,30** · fundamento: tasa base propia de n=1 — el único ciclo
    completo verificado de ASMPT (2021→2024) llegó al piso (revenue −43%, PBT −89%) dentro de 3 años desde el pico; con
    ~60% de probabilidad de que 2026-27 sea pico (book-to-bill 1,69 como en 1T21, pull-ins, HBM postergado) × ~50% de que la
    baja sea profunda y además se pierda TCB-HBM → ~0,30, juicio, confianza baja · FCF acumulado US$370.199.500 ·
    dividendos US$255.310.000 · sin emisión ni deuda nueva (caja neta positiva) · valor HK$45,9/acción.
  - **E[V] HK$97,1 · CAGR del valor esperado 6,9%/año (9,7% en retorno total con dividendos) · promedio ponderado de CAGR
    4,0%/año (7,0%) · hurdle satélite 15% → NO llega en ninguna de las dos lecturas.**
  - Caja neta terminal del base (pack, con leasing, sin la asociada): HK$5,4B = US$689.490.186.
  - **Equivalentes en USD por acción** (el puente del sistema trabaja en USD; precio del pack = market cap/acciones =
    US$10,149 ≈ HK$79,5): bull **US$23,887** · base **US$11,711** · bear **US$5,863** · E[V] US$12,391 (US$13,396 en retorno
    total) · compra ≤ US$8,144 / recorte ≥ US$9,842.
- **Ajustes del balance de hoy (fuera del FCF):**
  - caja_no_disponible: dividendo interino 2026 de HK$0,97/acción, HK$406,8M = **US$51.930.054**, pagado ~31-ago-2026,
    posterior al balance del 30-jun-2026 (Interim Report 2026, reserva de dividendos HK$406.826 mil).
  - caja_adicional (activo no operativo cotizado, NO es caja): participación de 18,99% en 603991.SH (asociada recibida por la
    venta de AAMI), valor libros HK$2.150.958 mil = **US$274.580.543** al 30-jun-2026 (Interim Report 2026); su resultado no
    está en el EBITDA.
- **Falsador principal (DURO, vara externa económica, calibrado, NO disparado por diseño de período):** "operating profit
  HKFRS (operating_income_loss) FY2027 < HK$2,8B (US$357.434.000)". El base exige ~HK$3,9B de operating profit en 2027, el
  bull ~HK$4,7B y el bear ~HK$1,9B; por debajo de HK$2,8B en el año que el consenso ve como el mejor del ciclo, el pico ya pasó
  y el camino base/bull queda descartado. Vara externa: consenso 2027 (DBS beneficio HK$2,914B / Everbright HK$3,011B ≈
  operating profit >HK$4,0B). Fuente: anuncio de resultados FY2027 (~feb/mar-2028). Fecha límite 2028-03-31. Consecuencia:
  SALIDA. **OJO:** el TTM de hoy (HK$2,13B) está POR DEBAJO del umbral — el falsador SOLO vale contra el FY2027 auditado
  (periodo_objetivo 2027); si el chequeo no puede distinguir el período del dato de Yahoo, tratarlo como BLANDO.
  - secundario (BLANDO, compuesto): book-to-bill del grupo < 1,0 en DOS trimestres consecutivos de 2027 **Y** margen de
    segmento ajustado de SEMI < 15% → el ciclo giró antes de lo que exige el base. Límite 2027-12-31.
  - secundario (BLANDO, relativo/competitivo): al 2027-12-31 ASMPT no anunció una orden de volumen de TCB para HBM de un gran
    fabricante de memoria **NI** una calificación de hybrid bonding, mientras el HB de Besi/AMAT avanza en HBM → la pata AP se
    debilita estructuralmente.
  - secundario (BLANDO, meta de la empresa): revenue de SMT 2027 < US$1,3B **O** margen de segmento SMT 2027 < 15% (meta:
    US$1,6B y 20%).
- **Clasificación: SATÉLITE** (cíclica establecida, autofinanciada, caja neta; el riesgo remanente es comercial/de ciclo —
  que la demanda de AI packaging sea durable —, no de supervivencia). Hurdle 15%.
- **Arquetipo: cíclica.** Métrica obligatoria: **EV/EBITDA mid-cycle, rango 8-10x**; EBITDA mid-cycle HK$3,2B
  (US$408.496.000). Valor por acción a mitad de ciclo HOY: **HK$61,2 (HK$2,75B × 8x) a HK$92,2 (HK$3,5B × 10x)** =
  **US$7,81 a US$11,77**, contra un precio de referencia de US$10,149 (HK$79,5).
- **Factores/drivers:** cadena_semis (primario: capex de back-end de OSAT/IDM) · ai_datacenter_capex (secundario: TCB/
  fotónica/SMT de servidores) · politica_industrial_us (secundario: China 42% del revenue, controles de exportación).
  Correlaciona con KLIC (mismo cuello) y con cualquier nombre de semicap/AI hardware de la cartera.
- **Variant perception:** los analistas (TP HK$175-215; beneficio 2027 HK$2,6-3,0B; MS +12% de revenue en 2028) extrapolan
  el upcycle a 2028; el PRECIO (~11x el beneficio 2027E, EV/EBITDA NTM ~7x) ya descuenta un pico y una vuelta al promedio
  histórico. Mi base queda ENTRE los dos: coincido con el consenso en 2027 pero veo normalización en 2028-29 (EBITDA 2029
  HK$3,5B, no >HK$5B); y soy más alcista que el precio en el mid-cycle (HK$3,2B vs ~HK$2,9B que descuenta a retorno 0%). Diferencia
  chica y no suficiente para el hurdle → casi beta del ciclo de AI packaging. Se resuelve con los bookings del 4T26/1T27
  (feb/abr-2027) y el operating profit FY2027 (mar-2028).
- **checkpoint 12m:** revenue FY2027 (base) HK$23,0B = US$2.936.065.000, period_end 2027-12-31.
- **Convicción: 0,40** (balance de 175 días, bear de n=1, múltiplo terminal = palanca principal, atribución de la caída no
  probada; a favor: caja neta, autofinanciada, clientes dispersos).
- **Zona esperada (convención del sistema): RECORTE marginal** (E[V] HK$97,1 → compra ≤ ~HK$63,8 [E[V]/1,15³] / recorte ≥
  ~HK$77,1 [E[V]/1,08³]; precio HK$79,5 apenas 3% sobre el umbral de recorte). En retorno total (E[V] HK$104,9: compra ≤
  HK$69,0 / recorte ≥ HK$83,3) quedaría en MANTENER. En ambas lecturas **NO COMPRA**: el retorno esperado (6,9-9,7%) queda por
  debajo del hurdle 15% porque el precio ya incorpora 2027 y el bear de piso real pesa.

---

## MEMO 3445.T

### MEMO DE INVERSIÓN — RS TECHNOLOGIES (3445.T) · deep goteo-fiel · 2026-12-22

**Frescura:** 決算短信 3T26 (9M a 2026-09-30, TDnet 2026-11-13, LEÍDO completo), presentación de resultados 3T26 (EN,
incluye plan a medio plazo 2026-28 y series 2016-25), Q&A 3T26, 決算短信 FY2025 (con estado de flujos y D&A por
segmento), 有価証券報告書 FY2025 (accionistas), extracto del reporte FY2025 de GRITEK (688432.SS), avisos de
reorganización de GRITEK (31-ago, 11-sep, 3-dic-2026), venta del 1% de GRITEK (feb-2026), disolución de RSPDH
(9-oct-2026), batería de red (18-dic-2026), transcripción 2T26. Evidencia central ≤40 días. Data pack 2026-12-22.
Todos los montos en JPY salvo aclaración; conversión a USD al fx del pack (0,00618204 USD/JPY, ¥161,8/USD).
JPY/RMB ≈ 23,5 (el que usa la empresa en el Q&A 3T26).

**Barrido de eventos materiales (cito o descarto cada uno):**
- **Reorganización de GRITEK (acuerdos firmados 2-dic-2026, cierre previsto 2027, requiere SSE+CSRC):** GRITEK compra
  el 71,89% de SGRS (12", pérdida operativa ~¥4,7B en FY2025) y el 14,98% de Shandong GRITEK (8") por RMB 3.416M,
  casi todo en acciones nuevas a RMB 26,59 + una colocación de hasta RMB 3.200M. **RST se diluye en GRITEK: directo
  25,13%→22,92%; control conjunto 56,12%→51,20%.** Material: cambia la tenencia, mete las pérdidas de SGRS al 100% en el
  operating income consolidado desde 2027 y casi elimina el margen para vender más GRITEK sin perder el control.
- **Q3 (13-nov):** 9M ventas ¥65.021M (+11,0%), OI ¥12.599M (+13,9%), NP atribuible ¥7.917M (+18,7%; incluye
  ¥1.585M de ganancia por compra ventajosa de la epi house de Anhui, que es 100% de GRITEK). Guía FY26 sin cambios
  (ventas ¥84.000M, OI ¥15.400M, NP ¥10.000M, EPS ¥376,54), **por debajo del consenso QUICK previo (OI ¥16,7B, NP
  ¥10,7B)**. Va al base.
- **Adquisición de Anhui Jinglong (epi wafers, 60%, jul-2026):** pagada en efectivo ¥10.758M por GRITEK. En pérdida
  operativa (arranque). Incluida en prime.
- **Disolución de RSPDH (9-oct-2026, efectiva ~may-2027):** el negocio de pickups ópticos comprado a Sony en dic-2024
  (>¥10B/año de ventas de bajo margen) se cierra; pérdida especial "en análisis". Material para las ventas 2027
  (caen ~¥10B mecánicamente) y para juzgar el M&A del management (fallido en <2 años).
- **Batería de red (Tochigi, 99,8 MW/400 MWh):** RST pone ~¥8,04B (49% vía TK) entre dic-2026 y ago-2029; opera
  recién oct-2029 → es salida de caja dentro del horizonte sin EBITDA dentro del horizonte. En los usos de caja.
- **Venta del 1% de GRITEK (12-feb-2026):** 12,5M acciones por ¥3.466M (RMB 156M, ~RMB 12,48/acción; hoy cotiza
  ~RMB 37). Material como precedente de monetización (y de mal timing).
- **DG Technologies:** RST vendió el 70% a GRITEK (ene-2026) → parte del segmento equipos/materiales ahora es 57%
  económico. Afecta el cálculo atribuible.
- **Acciones restringidas (abr-2026):** SBC chico (acciones +0,15% en 9M). Sin convertibles, warrants ni preferidas
  (el balance solo tiene ¥51M de 新株予約権). **Inventario de instrumentos: ninguno material.**
- **Fin de la conversión a holding (19-dic-2025), fin de la negociación con Jiangxi Shinetech (24-jul-2026),
  cambios de personal (18-dic):** descartados (sin impacto económico).
- Ninguna página web leída contenía instrucciones; nada que ignorar.

---

#### 1. Negocio y posición

RST es un **holding operativo con tres negocios de economía y propiedad MUY distintas** — y eso es lo que el data
pack no ve:

1. **Wafer reclaim (100% propio; Sanbongi-Japón y Tainan-Taiwán):** reciclan test/monitor wafers de las fabs (las
   decapan, pulen y devuelven; ~7:3 entre reclaim por servicio y venta de test wafers). **#1 mundial con ~31% de cuota
   [estimación de la empresa sobre datos SEMI, 2026, vigencia no comprobada externamente].** Economía excelente y
   poco cíclica: ventas 2016-25 ¥7,1B→¥27,5B, **solo un año de caída (2019, −1,8%)**, margen operativo 34-40,6%
   (2025: 36,9%, OI ¥10.167M), **ROA pre-impuesto del segmento ~31%** (OI ¥10,2B / activos ¥32,7B en 2025). En el
   valle 2023 del ciclo de semis el OI de reclaim CRECIÓ (+11%). Captura de valor: el cliente (TSMC, fabs coreanas,
   japonesas, europeas) usa reclaim para AHORRAR — cuando aprieta el costo, usa más reclaim. El poder de precio es
   limitado ("reclaimed wafers are used by customers primarily as a cost-saving solution"), pero la escala, la calidad
   (descontaminación de Cu, ≥10 reciclos) y la cercanía a fabs avanzadas sostienen el margen. ASP 3T26 +"varios %"
   QoQ. Incremental: 2022→2025 activos del segmento +¥14,2B, OI +¥2,9B → **ROIC incremental pre-impuesto ~20%**
   (después de impuestos ~14%), en baja vs el histórico.
2. **Prime wafers en China vía GRITEK (STAR 688432; RST tiene 39,1% económico / 57,1% de voto):** 5-8" para
   potencia (alto voltaje, IGBT), partes de silicio para equipos de etching, FZ, y ahora epi (Anhui) e integración de
   12" (SGRS). Cíclico y con presión de precio en China (ASP 8" −~10% en 2025): OI del segmento 2018-25: 2,05 / 1,50 /
   1,04 / 2,54 / **6,00 (récord 2022)** / 3,74 / 4,74 / 4,16 (¥B) — cayó 4 de 7 años. **RST se queda con ~35% del
   resultado** (39,1% de GRITEK; 33,3% de Shandong GRITEK; 23,5% de Anhui). Beneficiario de política industrial china
   (subsidios ¥2,1B en FY2025, ¥0,88B en 9M26, todos en GRITEK).
3. **Equipos/materiales/energía (~90% de las ventas no-wafer; RSPDH 100% hasta su cierre, DG 57% económico):**
   trading de equipos, consumibles de cuarzo/silicio (DG), electrolito VRFB (LE System, planta Panzhihua desde
   oct-2026). Bajo margen (5,4% en 9M26).

**Comparables:** el directo en reclaim es **Kinik (1560.TW)**: margen operativo 21,9%, **EV/EBITDA ~33x, P/E ~47x**
[stockanalysis, 21-dic-2026, agregador]. Prime/ciclo: **SUMCO (3436.T)** EV/EBITDA ~7,6x con OI negativo [ídem].
GRITEK en el STAR market: RMB 35,58 el 2-dic (cap. RMB 44.549M) → **P/E ~213x sobre el NP 2025 (RMB 209M), P/B ~10x**.
La diferencia de valuación entre RST y su propia subsidiaria y su par de reclaim es el dato central (ver §3).

**Respuesta de la oferta:** la propia empresa dice que "a number of Chinese reclaimed wafer manufacturers are already
undertaking large-scale capacity expansion projects" y Kinik/Taiwán también expanden. RST suma **+70% de capacidad
(690K→1,19M wafers/mes a 2028)**. El contrafáctico de "reclaim crece con las fabs de IA": si la oferta total crece más
que el consumo de test wafers, el precio (contratos de corto plazo) cae y la nueva capacidad entra con depreciación
llena y utilización baja.

**Reinversión:** el plan 2026-28 invierte **¥57B en capex** (¥40,5B reclaim; además ¥8,04B en la batería de red) +
¥36,5B de "inversión estratégica"/M&A — con un récord de M&A mixto (GRITEK bien; RSPDH cerrado en <2 años). El ROIC
reportado bajó de 19,2% (2022) a **10,8% (2025)** vs un **WACC de 9,0%** que la propia empresa calcula: spread fino a
nivel grupo (el segmento prime tiene ¥123B de activos que ganan ¥4,2B de OI; mucho es caja).

**Gobierno:** controlada por el fundador Nagayoshi Ho (**35,85% vía R.S. Tech Hong Kong + 8,04% directo = ~43,9%**),
que además es beneficiario de BGRS (accionista del 30,7% de GRITEK, 45% de RST). Alineado pero con estructuras
relacionadas complejas.

#### 2. Funding y calidad financiera (POR FLUJO + disponibilidad real)

**La caja consolidada NO es de RST en su mayor parte:**
- Caja consolidada 30-sep-2026: **¥98.931M** (= la `liquidez` del pack, $611,6M; el pack la rotula FY2025 pero es la
  del 3T26). De eso, el **grupo GRITEK tenía RMB 2.577M de caja + activos financieros de corto plazo al 31-dic-2025**
  (RMB 666,9M + RMB 1.910,3M, reporte FY2025 de GRITEK) ≈ ¥57,6B al ¥22,36 — ~60% de la caja consolidada —, y ~RMB
  2.734M (deuda RMB 191M) al 3T26 [stockanalysis, agregador, no verificado contra filing]. **El 60,9% de esa caja es
  de los minoritarios de GRITEK.**
- **Deuda real:** el pack toma ¥10.440M (solo 借入金); la empresa reporta **deuda con intereses ¥19.869M** (corriente
  ¥3.518M + no corriente ¥16.351M) → faltan **¥9.429M** (en "otros pasivos", sin desglose; probablemente leasing/
  préstamos de subsidiarias — no verificado).
- **Interés minoritario (非支配株主持分) ¥93.026M** vs patrimonio de RST ¥91.703M: los minoritarios tienen más de la
  mitad del patrimonio consolidado.
- **Caja neta ATRIBUIBLE a RST hoy ≈ ¥44,0B ($272M)** = caja neta del pack ¥88,5B ($547,0M) − deuda faltante ¥9,43B
  − porción minoritaria de la caja neta de GRITEK ¥35,0B (60,9% × RMB 2.571,6M × ¥22,36). De esa caja atribuible,
  ~¥23B está ATRAPADA dentro de GRITEK (39,1% de su caja; llega a RST solo vía dividendos chicos o venta de
  acciones) y ~¥19B es caja neta propia del nivel RST.

**Flujo:**
- FY2025: **OCF ¥14.836M − capex ¥7.406M = FCF ¥7,43B** consolidado; de eso GRITEK aportó ~¥1,2B (OCF RMB 274M −
  capex RMB 219M). Además se pagaron ¥8.143M por participaciones en afiliadas (aumento de capital de SGRS).
  **RST tomó ¥16.395M de deuda de largo plazo en 2025 teniendo ¥96,8B de caja consolidada** — prueba de que la caja
  de GRITEK no está disponible para la matriz.
- 9M26: no hay estado de flujos trimestral. El activo fijo tangible subió ¥22,3B (¥49,5B→¥71,8B), de los cuales ~¥9,8B
  es Anhui; con D&A ¥4,7B y efecto FX → **capex orgánico 9M estimado ~¥15B** (estimación, no verificado). 2026 es
  año de FCF ~negativo a nivel grupo, más la compra de Anhui (¥10,8B, con caja de GRITEK).
- **Plan 2026-28 (de la empresa):** caja neta ¥73,3B (2025) + OCF acumulado ¥53B + venta de acciones ¥3,4B − capex
  ¥57B − inversión estratégica ¥36,5B − retorno al accionista ¥7,5B → **queda ~¥28,7B**. Es decir, el plan consume
  ~¥45B de caja neta consolidada.
- **Disponibilidad real para el test de atraso:** caja neta propia del nivel RST ~¥19B + capacidad de préstamo bancario
  japonés (deuda/EBITDA ex-GRITEK <1x; RST ya pidió prestado en 2025) + venta de acciones de GRITEK (limitada: tras la
  reorganización el control queda en 51,20%; venderse "several percentage points" — dicho en 2T26 antes de la
  dilución — hoy casi no tiene margen sin perder la mayoría). Sin covenants publicados relevantes; sin ATM/shelf.
- **Dividendo:** ¥45 (FY25) → ¥55 (FY26 plan), payout ~14,6%; recompras "se considerarán" (ninguna ejecutada).

#### 3. Valuación que exige el precio

- Precio **¥4.340**, market cap **¥115,4B ($713,6M)**, 26,60M acciones. **−49,8% desde el máximo de 52s ¥8.650
  (8-jul-2026)**; mínimo ¥3.415 (17-feb-2026).
- **Movimiento >30% explicado (co-movimiento = hecho; causalidad = hipótesis):** RST subió de ~¥3.600 (mar-2026) a
  ¥8.650 (8-jul) mientras GRITEK subía de ~RMB 15 a su máximo histórico **RMB 60,78 (10-jul)**; luego ambas cayeron
  (GRITEK ~RMB 37 hoy, −39%; RST −50%), con el empujón extra de una guía 2026 por debajo del consenso en mayo y
  noviembre. El mínimo ¥3.415 coincide con la semana de la venta del 1% de GRITEK con descuento. **Brecha
  informativa:** el salto de RST de fines de abril-2026 (+37% en una semana, antes del rally de GRITEK) no lo pude
  explicar con fuente.
- **El data pack ENGAÑA en la valuación:** EV $166,5M y **EV/ventas 0,32x** ignoran el interés minoritario
  (¥93,0B = $575M) y ¥9,4B de deuda. **EV consolidado correcto ≈ ¥129,4B ($800M) → 1,56x ventas TTM (¥83,1B),
  5,9x EBITDA consolidado TTM (¥21,97B = OI ¥15,82B + D&A ¥6,15B).** Además el `revenue_growth_yoy` 40,4% compara
  ventas TTM-sep-26 contra FY2024 (períodos mezclados): el crecimiento real fue +29,6% en FY2025 (casi todo por la
  compra de RSPDH; orgánico ~+6%) y **+11,0% en 9M26**.
- **Métrica atribuible (la correcta para el accionista de RST):** EBITDA atribuible TTM ≈ **¥16,0B ($98,9M)** =
  reclaim ¥13,1B (OI TTM ¥10,4B + D&A est. ¥2,7B) + 35% del prime (EBITDA ¥8,3B → ¥2,9B) + 75% de equipos/materiales
  (¥2,3B → ¥1,7B) − corporativo ¥1,8B. **EV atribuible = ¥115,4B − ¥44,0B = ¥71,4B ($441M) → 4,5x EBITDA atribuible.**
- **P/E:** NP atribuible TTM ¥10.545M → **10,9x**; sobre la guía FY26 (EPS ¥376,5) **11,5x**; NTM (mi base 2027 ~¥10,0B,
  con la carga de SGRS) ~11,5x. P/B 1,26x.
- **Historia de valuación de RST (piso real):** en el mínimo de abr-2025 (¥2.354) con el EBITDA atribuible FY2024
  (~¥13,1B) y la caja neta atribuible de entonces (~¥35B), el EV atribuible fue ~¥27B → **~2,1x (P/E 6,6x)**; en el
  pico de jul-2026 ~11,6x; hoy 4,5x. El mercado le pone a RST un múltiplo persistentemente bajo.
- **Suma de partes (el dato que un screen no ve):** a precio de mercado, el 39,1% de GRITEK vale ~RMB 17,4B ≈
  **¥409B ($2,5B) = 3,5x el market cap entero de RST**. A valor libro vale ~¥41,5B. El precio de RST implica: GRITEK
  al libro y el negocio ex-GRITEK (reclaim + equipos + energía, EBITDA ~¥13B) a **~4,2x EV/EBITDA** (EV ex-GRITEK
  ¥54,6B = ¥115,4B − ¥41,5B − caja neta propia ¥19,3B), contra ~33x de Kinik. O al revés: el mercado descuenta
  ~90% el valor de mercado de la participación en GRITEK. No es irracional: la participación no es monetizable a
  ese precio (control a 51,2% post-reorganización, límites de venta de accionistas controlantes en China, ~10% de
  retención sobre ganancias de capital, repatriación, y un P/E de 213x que no es un valor de transacción).
- **Qué exige el precio:** para rendir 15%/año a 3 años (¥6.600 en 2029) con caja neta atribuible terminal ~¥27B y
  26,76M acciones, a 5,0x hace falta **EBITDA atribuible 2029 ≈ ¥30B (+88% sobre TTM, ~23%/año)** — más que mi bull;
  a 6x, ¥25B. Exige o un re-rating fuerte o la monetización de GRITEK.

#### 4. Escenarios — TABLAS por año × escenario (EBITDA ATRIBUIBLE, ¥B; horizonte FY2029, 3 años; múltiplo EV/EBITDA atribuible)

Definición única en los tres: EBITDA atribuible = 100% reclaim + ~35,5% prime (post-reorganización, incluye la
carga de SGRS consolidada desde 2027) + 75% equipos/materiales/energía − corporativo. Caja neta atribuible inicial
**¥44,0B** (30-sep-2026). FCF atribuible = EBITDA − impuestos (25% del EBIT) − capex atribuible − capital de trabajo.
Capex: reclaim según el plan (2026 ¥14,7B; 2027 ¥17,8B; 2028 ¥19,5B; 2029 ~¥8B), 35% del capex de GRITEK, energía/solar
~¥3,3B/año (incluye la batería de red). La compra de SGRS y la colocación de GRITEK se tratan como neutras para la
caja atribuible de RST (hipótesis: la colocación de hasta RMB 3.200M a precio STAR financia el capex de 12"). Acciones:
26,60M → 26,76M (SBC ~0,2%/año). Sin emisión de RST, sin deuda neta nueva (la matriz probablemente tome deuda
bancaria que se compensa con caja de nivel grupo; a nivel atribuible la caja neta sigue positiva).

**BASE (p=0,55)** — reclaim llena gradualmente la capacidad (ventas 2025 ¥27,5B → 2029 ¥45B, ~13%/año, por debajo
del +50% de capacidad 2026→2029), margen EBITDA reclaim 44% (2025: 45%); prime estable con SGRS en pérdida:
| FY | Ventas reclaim | EBITDA atrib. | Impuestos | Capex atrib. | ΔWC | FCF atrib. | Dividendos pagados | Caja neta atrib. fin | Acciones |
|----|----|----|----|----|----|----|----|----|----|
| 4T2026 | (¥29,7B FY) | (¥16,8B FY) | | | | −2,0 | — | 42,0 | 26,60M |
| 2027 | 34,0 | 18,0 | 3,0 | 22,4 | 1,0 | −8,4 | 1,46 | 32,1 | 26,65M |
| 2028 | 40,0 | 20,5 | 3,4 | 24,1 | 1,0 | −8,0 | 1,73 | 22,4 | 26,70M |
| 2029 | 45,0 | **22,9** | 3,8 | 11,5 | 1,0 | +6,6 | 2,00 | **27,0** | 26,76M |
FCF acumulado −¥11,8B ($−72,9M); dividendos ¥5,2B ($32,1M). Salida **5,0x** (apenas sobre el 4,5x de hoy; la mitad
del rango histórico propio 2,1-11,6x; muy por debajo de Kinik ~33x porque el descuento holding/China/gobierno es
persistente y no tengo catalizador que lo cierre) → EV ¥114,5B + caja ¥27,0B = ¥141,5B / 26,76M = **~¥5.288/acción
($32,7)**. EBITDA 2029 = **¥22,9B = $141.570.000**. Implica P/E 2029 ~12x sobre un NP atribuible ~¥11,6B.

**BULL (p=0,20)** — reclaim llena rápido (Corea, fabs de IA; ASP sube), GRITEK capitaliza epi/FZ:
| FY | Ventas reclaim | EBITDA atrib. | Impuestos | Capex atrib. | ΔWC | FCF atrib. | Dividendos | Caja neta atrib. fin |
|----|----|----|----|----|----|----|----|----|
| 4T2026 | | | | | | −1,5 | — | 42,5 |
| 2027 | 36,0 | 19,5 | 3,3 | 22,4 | 1,5 | −7,7 | 1,46 | 33,3 |
| 2028 | 43,0 | 23,0 | 4,0 | 24,1 | 1,5 | −6,6 | 1,87 | 24,9 |
| 2029 | 50,0 | **28,5** | 5,0 | 11,5 | 1,5 | +10,5 | 2,27 | **33,1** |
FCF acumulado −¥5,3B ($−32,8M); dividendos ¥5,6B ($34,6M). Reclaim EBITDA ¥23,0B (margen 46%), prime atrib. ¥4,3B,
equipos ¥3,0B. Salida **7,0x** (re-rating hacia SUMCO, aún muy por debajo de Kinik) → EV ¥199,5B + ¥33,1B = ¥232,6B →
**~¥8.692/acción ($53,7)**. EBITDA 2029 = **¥28,5B = $176.190.000**. (No incluye monetizar GRITEK: es opción aparte.)

**BEAR (p=0,25)** — LA TESIS FALLA: la capacidad +70% choca con la expansión china/taiwanesa en reclaim (precio de
contratos cortos cae, utilización baja, depreciación llena), guerra de precios en 8" chino y SGRS sigue perdiendo:
| FY | Ventas reclaim | EBITDA atrib. | Impuestos | Capex atrib. | FCF atrib. | Dividendos | Caja neta atrib. fin |
|----|----|----|----|----|----|----|----|
| 4T2026 | | | | | −2,5 | — | 41,5 |
| 2027 | 31,0 | 15,0 | 2,5 | 22,4 | −9,9 | 1,46 | 30,1 |
| 2028 | 32,0 | 13,5 | 2,0 | 18,0 (difiere China) | −6,5 | 1,47 | 22,2 |
| 2029 | 33,0 | **12,6** | 1,8 | 8,0 | +2,8 | 1,47 | **23,5** |
FCF acumulado −¥16,1B ($−99,5M); dividendos ¥4,4B ($27,2M). Reclaim EBITDA ¥12,0B (margen EBITDA 36% — por DEBAJO del
peor margen real del segmento, 34% operativo ≈ 44% EBITDA en 2015-16, porque la capacidad nueva entra sin demanda),
prime al margen del valle 2020 (OI 11,9% → EBITDA atrib. ¥1,4B), equipos ¥1,0B. UNA sola penalidad: EBITDA de valle
con múltiplo NORMALIZADO **3,5x** (el promedio propio de 2025, no el valle de 2,1x) → EV ¥44,1B + ¥23,5B = ¥67,6B →
**~¥2.526/acción ($15,6), −42%**. EBITDA 2029 = **¥12,6B = $77.890.000**. Contraste con la peor valuación real:
3,5x > 2,1x del mínimo de abr-2025 (calculado con el EBITDA atribuible FY2024 de esa fecha) → el bear no castiga más
que el piso que el mercado ya pagó. No hay riesgo de solvencia (caja neta atribuible positiva en todo el camino).

**Reconciliación métrica obligatoria ↔ escenarios:** EBITDA atribuible mid-cycle **¥15,0B** (promedio 2022-TTM ≈
¥13,7B; récord = TTM ¥16,0B) × 4,5x + caja neta atribuible ¥44,0B = ¥111,5B → **~¥4.190/acción hoy**. El E[V] de los
escenarios (¥5.278, a 3 años) queda **+26% por encima** (>20%): la diferencia es que el base 2029 (¥22,9B) está 53%
sobre el mid-cycle porque suma la capacidad nueva de reclaim (+70%, con capex comprometido y plantas en marcha: Tainan
+30K/mes ya completo, Sanbongi P7 arrancó en nov-2026). Es EXPANSIÓN, no normalización probada — la demanda que la llene
no está demostrada → **bajo la convicción**.

#### 4bis. Retorno — LAS DOS métricas (+ sensibilidad)

- **E[V] = 0,20·¥8.692 + 0,55·¥5.288 + 0,25·¥2.526 = ~¥5.278/acción ($32,6).** E[V]/precio 1,216x → **CAGR del valor
  esperado ~6,7%/año** a 3 años (sin contar el dividendo, ~1,3-1,7%/año; con dividendo ~8%).
- **Promedio ponderado de CAGR por escenario: ~4,8%/año** (bull +26,0%, base +6,8%, bear −16,5%).
- **Ambas quedan MUY por debajo del hurdle 15% (satélite).** Pérdida permanente del bear: −42%.
- **Sensibilidad:** múltiplo base 6,0x (en vez de 5,0x) → E[V] ~¥5.749, CAGR ~9,8%; EBITDA bear +¥3B → +0,6 pp;
  P(bear) ±10pp → CAGR ~4,9% / ~8,5%; horizonte 5 años (capacidad llena en 2031, EBITDA atrib. ~¥28,9B a 5x) → ~9,5%/año.
  **Ningún supuesto razonable del negocio lleva el retorno al hurdle; solo lo hace monetizar GRITEK a precio de
  mercado** (vender el 3% de GRITEK a RMB 30 ≈ ¥26B ≈ 23% del market cap) — opción real pero restringida por el
  control post-reorganización, no modelada.
- **Zona esperada:** compra ≤ ~¥3.470 (E[V]/1,15³); recorte ≥ ~¥4.190 (E[V]/1,08³). **Precio ¥4.340 → zona RECORTE
  (borde)**: el retorno esperado (6,7%) queda bajo el mínimo absoluto de 8% sin dividendo.

#### 5. Futuro / invertibilidad

Arquetipo: **cíclica** (semis materiales; el reclaim es poco cíclico pero el prime y los equipos sí, y el grupo está en
fase de capex pesado). Riesgo remanente: **escala** (¿llenan +70% de capacidad sin romper precio?). Inflexión verificable
≤24m: **la utilización y el margen de reclaim con Sanbongi P7 + Tainan P2 en rampa (FY2027, segmento publicado
trimestralmente)**, y el **plan a 3 años que la empresa publicará en feb-2027** (incluirá SGRS consolidado y el cierre
de RSPDH). Validación externa: pedidos de capacidad de clientes (dos fabricantes coreanos), ASP +varios % QoQ, consenso
FY26 OI ¥16,7B (QUICK). Tracción 4 (ingreso recurrente). Financiación: capex comprometido cubierto por caja neta +
deuda bancaria; no depende de emitir. **Dependencia de política pública:** subsidios chinos a GRITEK (~13% del
ordinary income FY2025), fondo del gobierno de Dezhou como socio, y riesgo de controles de exportación EE.UU.-China
(hoy GRITEK no está sancionado).
**Test de atraso (cuantificado):** si la demanda llena la capacidad 2 años más tarde (2030-31), el OI de reclaim queda
plano (~¥10B) con la depreciación llena; el FCF atribuible sigue −¥8B/año hasta 2028 y la caja neta atribuible baja de
¥44B a ~¥15-20B; la caja propia del nivel RST (~¥19B) se agota → la matriz necesita ~¥15-25B de deuda bancaria o vender
GRITEK. No es solvencia; el costo es un valor estancado (~¥3.500-4.000/acción) y apalancamiento en la matriz.
**Supuesto crítico:** que la nueva capacidad de reclaim se llene a márgenes EBITDA ≥40% pese a la expansión china.

#### 6. Riesgos / red flags

- **Estructura y gobierno:** ~44% del fundador; GRITEK controlado vía BGRS (vehículo donde Ho es beneficiario);
  transacciones entre partes relacionadas (venta de DG a GRITEK, compra de SGRS con acciones de GRITEK). El minoritario
  de RST no controla el destino de la caja de GRITEK.
- **Capital allocation:** ¥36,5B de "inversión estratégica" sin destino + historial (RSPDH comprado dic-2024, cerrado
  oct-2026). ROIC 10,8% vs WACC 9,0%.
- **La guía 2027 (OI ¥17,5B) NO incluye la consolidación de SGRS** (pérdida operativa ~¥4,7B en 2025, break-even
  ~2029 con 300K/mes) ni el cierre de RSPDH → el OI consolidado 2027 probablemente caiga vs 2026 aunque el negocio
  mejore.
- **China:** guerra de precios en 8", sustitución por SiC/GaN a largo plazo, subsidios, controles de exportación.
- **Calidad del resultado:** ¥3,5B de ingresos no operativos en FY2025 (subsidios ¥2,1B + intereses ¥1,4B), casi todo
  en GRITEK; ganancias por compra ventajosa (¥1,6B en 9M26) no recurrentes.
- **FX:** valor en JPY; los números en USD del pack se mueven con el yen (el falsador DURO en USD hay que leerlo en JPY).
- **Brechas:** el salto de abr-2026 sin explicar; la caja de GRITEK al 3T26 es de un agregador; ¥9,4B de deuda sin
  desglose; D&A por segmento 2026 estimada (se publica solo anual); el reparto atribuible de equipos (75%) es estimación.
- **Datos del pack (problemas):** revenue/OI son TTM a sep-26 rotulados FY2025; `revenue_growth_yoy` 40,4% mezcla
  períodos; EV sin interés minoritario (EV/ventas 0,32x es un artefacto); deuda subcontada ¥9,4B; la `liquidez` es del
  3T26 e incluye la caja de los minoritarios; no hay contraste XBRL (2ª clase: Yahoo anual, no point-in-time).

#### 7. COMPROMISOS

- **Escenarios (FY2029, EBITDA ATRIBUIBLE en USD al fx del pack, EV/EBITDA atribuible, 3 años los tres):**
  - bull: $176.190.000 (¥28,5B) × 7,0 · p=0,20 · FCF acumulado −$32.760.000 (−¥5,3B) · dividendos $34.620.000
    (¥5,6B) · sin emisión ni deuda nueva · SBC ~0,6% acumulado. Valor ~¥8.692/acción.
    Fundamento de la p: tasa base gr_sales_20_3y (~22%): el bull exige reclaim ~19%/año 2026-29 (cerca del umbral de
    20%), MÁS margen EBITDA 46% (sobre el récord 45%) MÁS re-rating a 7x que el mercado solo dio durante el pico de
    GRITEK; la conjunción baja la probabilidad → 0,20.
  - base: $141.570.000 (¥22,9B) × 5,0 · p=0,55 · FCF acumulado −$72.950.000 (−¥11,8B) · dividendos $32.150.000
    (¥5,2B) · sin emisión ni deuda nueva · SBC ~0,6%. Valor ~¥5.288/acción.
    Fundamento de la p: juicio propio, confianza media: capacidad ya en construcción, clientes pidiendo capacidad, ASP
    subiendo, y en 2015-2025 las ventas de reclaim cayeron un solo año (2019, −1,8%); el base crece ventas más lento
    que la capacidad.
  - bear: $77.890.000 (¥12,6B) × 3,5 · p=0,25 · FCF acumulado −$99.530.000 (−¥16,1B) · dividendos $27.200.000
    (¥4,4B) · sin emisión ni deuda nueva · SBC ~0,6%. Valor ~¥2.526/acción (−42%).
    Fundamento de la p: juicio propio, confianza baja-media, sin cohorte: el modo de falla (capacidad +70% contra la
    expansión china de reclaim + guerra de precios en 8" + SGRS en pérdida) requiere que falle el reclaim, que en 10
    años cayó una sola vez, y el prime, cuyo OI cayó 4 de 7 años; la conjunción pesa 0,25.
- **Ajustes del balance de hoy (fuera del FCF):**
  - caja no disponible: porción de los minoritarios (60,9%) de la caja neta de GRITEK, RMB 1.566M ≈ ¥35,0B =
    **$216.480.000**, fecha 2025-12-31, fuente: reporte FY2025 de GRITEK (cash RMB 666,9M + activos financieros de corto
    plazo RMB 1.910,3M) publicado por RST en TDnet el 10-abr-2026.
  - pasivo tipo deuda: deuda con intereses que el pack no cuenta, ¥19.869M reportados por la empresa − ¥10.440M de
    借入金 en el pack = ¥9.429M = **$58.290.000**, fecha 2026-09-30, fuente: presentación 3T26 p.7.
- **Falsador principal (DURO, vara externa económica, calibrado, NO disparado):** "operating income consolidado
  (operating_income_loss) FY2027 < ¥10.000M (≈ $61.820.000 al fx del pack)". Hoy TTM ¥15,8B; mi base 2027 ~¥11,6B con
  SGRS consolidado todo el año (~¥14B si consolida desde el 2S); bear ~¥5,4B; el plan de la empresa ¥17,5B (sin SGRS).
  Por debajo de ¥10B el reclaim no sostiene el margen y/o el prime chino se rompió: el camino base/bull queda
  descartado. Fuente: 決算短信 FY2027 (TDnet, ~feb-2028). Límite 2028-02-29. Consecuencia: SALIDA (despierta al PM).
  OJO: se mide en JPY; un movimiento del yen mueve el umbral en USD.
  - secundario (BLANDO): OI del segmento wafer reclaim FY2027 < ¥10.000M (TTM ¥10,4B; base ¥11,0B; bear ~¥8,0B) — la
    capacidad nueva entra sin demanda. Fuente: segmento del 決算短信. Límite 2028-02-29. RECORTE_50.
  - secundario (BLANDO, compuesto): el control conjunto de RST en GRITEK cae bajo 50% **O** RST cede caja/activos a
    partes relacionadas de BGRS/Ho sin contraprestación de mercado. Límite 2027-12-31. REVISION.
- **Clasificación: SATÉLITE** (negocio operativo real, rentable y con caja neta, pero holding complejo con 61% de la
  caja/prime en manos de minoritarios, capex pesado y gobierno concentrado). Hurdle 15%.
- **Arquetipo:** cíclica. Métrica obligatoria: **EV/EBITDA atribuible mid-cycle, rango 3,5-5,5x** (el propio de RST
  fuera del pico). Mid-cycle EBITDA atribuible **¥15,0B = $92.730.000** (entre el promedio 2022-TTM ¥13,7B y el
  récord TTM ¥16,0B). Valor por acción a mitad de ciclo hoy: **¥3.760 (¥14B × 4,0x + ¥44B caja) a ¥4.660 (¥16B ×
  5,0x + ¥44B)** = **$23,24 a $28,81** al fx del pack, contra un precio de referencia de ¥4.340 = **$26,83**.
  Valor por acción por escenario en USD: bull $53,75 · base $32,70 · bear $15,63 (E[V] $32,63).
- **Factores/drivers:** cadena_semis (primario: consumo de test wafers de las fabs, ciclo del 8" chino) ·
  ai_datacenter_capex (secundario: la demanda de reclaim avanzado y Corea viene de fabs de IA/HBM). Correlaciona con
  SUMCO/Kinik/proveedores de materiales de fab.
- **Variant perception:** el mercado precia a RST como un holding barato de semis materiales (P/E ~11x, 4,5x EBITDA
  atribuible) cuyo precio sigue el ánimo de GRITEK en el STAR market. Mi diferencia es con la LECTURA "barata" del
  screen, no con el mercado: (a) el EV/ventas 0,32x es un artefacto — 35% de la caja consolidada es de minoritarios y
  falta deuda; (b) el reclaim es un gran negocio pero 2026-28 consume la caja en capex y el plan 2027 no incluye la
  pérdida de SGRS; (c) el valor de mercado de GRITEK (3,5x el market cap) es una opción restringida, no un piso. Sin
  diferencia material a favor; la vista se resuelve con el plan a 3 años de feb-2027 y el margen de reclaim FY2027.
- **Checkpoint 12m:** ventas consolidadas FY2027 ~¥90B ($556.400.000) — por debajo del plan de ¥105B porque sale
  RSPDH (>¥10B) y SGRS consolida solo parte del año.
- **Instrumentos de capital:** ninguno material (sin convertibles/warrants/preferidas; opciones ¥51M).
- **Convicción: 0,35** (buen negocio núcleo, pero el retorno esperado ~6,7% no llega al hurdle; la mayor fuente de
  valor —GRITEK a precio de mercado— no es capturable por el minoritario de RST; datos de 2ª clase sin XBRL).
- **Zona esperada: RECORTE (borde)** — E[V] ¥5.278 → compra ≤ ¥3.470 / recorte ≥ ¥4.190; precio ¥4.340.

---

## MEMO CRDO

### MEMO DE INVERSIÓN — CREDO TECHNOLOGY GROUP (CRDO) · deep goteo-fiel · 2026-12-22

**Frescura:** 10-Q 2T FY2027 (trimestre cerrado el 31-oct-2026, accn 0001628280-26-076748, presentado 2026-12-02,
LEÍDO completo: estados, notas 1-13, MD&A de liquidez, Parte II); 8-K 2026-12-01 + EX-99.1 (resultados 2T27 y guía
3T27, LEÍDO); 10-K FY2026 (ejercicio cerrado el 2-may-2026, accn 0001628280-26-043303, LEÍDO: flujo de caja de 3
años, concentración, competencia, hechos posteriores DustPhotonics + PSU especial del CEO); transcripción de la
llamada 2T27 (stockanalysis/fool, 1-2 dic-2026); prensa de ≤60 días sobre competencia (MaxLinear, Marvell, Edgewater
vía Yahoo, oct-dic 2026) y consenso (24/7 Wall St 15-dic-2026, TIKR 6-dic-2026). Precio y data pack al 2026-12-22.
La evidencia central tiene ≤20 días.

**Barrido de eventos materiales (cito o descarto cada uno):**
- **8-K 2026-12-01 (ítems 2.02, 9.01) — MATERIAL, va al análisis.** Resultados 2T27: revenue $540,2M (+12,8% t/t,
  +101,5% a/a), margen bruto GAAP 63,9% / non-GAAP 67,6%, net income GAAP $157,0M. **Guía 3T27: revenue $645-655M,
  margen bruto GAAP 62-64% (non-GAAP 65-67%), opex GAAP $204-209M.** En la llamada, el CFO dijo esperar crecimiento
  de revenue FY2027 de "more than 85%" (≥ ~$2.470M ⇒ 4T27 implícito ≈ $800M). Va al base.
- **8-K 2026-09-01 (ítems 2.02, 9.01) — DESCARTADO como evento nuevo:** son los resultados del 1T27, superados por el
  10-Q del 2T (que los incluye en el acumulado de 6 meses). Lo uso solo para explicar la caída del precio (sección 3).
- **Fuera del barrido pero material (lo agrego):** (a) la **adquisición de DustPhotonics (28-may-2026, $1.251M de
  contraprestación total: $769,6M cash + $169,1M en acciones + $310M de contingente)**, anterior al último 10-Q pero que
  explica la caída de caja de $1.165M a $549M y el goodwill de $987M; (b) el **acuerdo de patentes con Marvell
  (17-nov-2026, términos confidenciales, según prensa)**; (c) la **entrada de MaxLinear al mercado de AEC** (oct-2026,
  según prensa). No hay emisión, deuda nueva ni recompra en el período: **no hay deuda financiera, no hay revolver, y
  el ATM de $750M quedó ejecutado completo en FY2026** (no es financiación disponible).

---

#### 1. Negocio y posición

**Modelo.** Credo es un fabless de conectividad de alta velocidad para centros de datos de IA. Su producto dominante
es el **AEC (Active Electrical Cable)**: un cable de cobre con un DSP/retimer propio (SerDes de Credo) en cada punta,
que conecta servidores/aceleradores con switches a 400G/800G (y 1.6T desde fines de FY27). Credo vende el **cable
completo** (lo arman contract manufacturers), no solo el chip: captura así el margen del chip y parte del de la
cadena del cable. Además vende retimers PCIe/Ethernet, chiplets SerDes, licencias de IP, y desde FY27 ópticos
(transceptores "ZeroFlap", y PICs de silicon photonics de DustPhotonics). El 10-Q dice que el aumento de revenue del
2T27 se explicó "primarily due to a significant increase in the volume of unit shipments of AEC products which
contributed over 90% of the increase in revenue" [10-Q 2T27]. El management describe la AEC como ~50-60% del
negocio a futuro [llamada 2T27, declaración de la empresa].

**Dónde se captura el valor y por qué ESTA empresa.** La ventaja declarada es de COSTO + confiabilidad: "Our
proprietary SerDes and DSP technologies enable us to achieve similar performance to leading competitors' products
but at a lower cost and more highly available legacy node (n-1 advantage)" [10-Q 2T27, declaración de la empresa].
Sobre eso, integración de sistema (cable completo + software de diagnóstico PILOT) y la marca "purple cable". La
evidencia cuantitativa de posición: margen bruto GAAP FY2026 68% (non-GAAP 2T27 67,6%), margen operativo non-GAAP
48,6% en el 2T27 [EX-99.1] — márgenes de dueño de IP, no de armador de cables. Cuota: el CEO de MaxLinear estimó en
oct-2026 que Credo tiene **93-99% del mercado de AEC** [prensa vía Yahoo, 23-oct-2026; estimación de un competidor,
vigencia no comprobada]. Es decir: **ya es casi monopolio en AEC; no queda cuota para ganar, solo para perder.**

**Clientes (concentración extrema).** Por cliente final, el 2T27: Customer A 51%, D 12%, E 12% [10-Q]. El CEO
identificó en la llamada a xAI como "the customer that you saw surge this quarter" (~50% del revenue). FY2026: top-10
= ~90% del revenue; el mayor cliente contractual fue 49% (FY25 67%, FY24 39%) [10-K]. Customer A es además el 55% de
las cuentas por cobrar al 31-oct-2026. La identidad del cliente dominante ROTA (Amazon en FY25, xAI ahora): eso es a
la vez diversificación de clientes en el tiempo y fragilidad trimestre a trimestre.

**Respuesta de la oferta (anti-manada).** La renta de 67% de margen bruto en un cable atrae entrantes: (a) **MaxLinear**
anunció en oct-2026 que vende DSPs para AEC a fabricantes de cables y apunta a 20-30% del mercado de AEC 1.6T en uno o
dos grandes data centers [prensa]; (b) **Marvell** tiene DSPs AEC 800G/1.6T (Alaska A) y en nov-2026 acordó comprar
Lumentum (all-stock, EV ~$115B, cierre esperado 1S-2028) para integrar eléctrico + óptico — un rival con escala
mucho mayor en el mismo "full-stack" que Credo vende; (c) Edgewater Research reportó un programa propietario de AEC
1.6T de Cisco "seeking quotes for 100,000 cables per month", con DSPs de Broadcom o MaxLinear y cables de
Amphenol/TE [prensa vía Yahoo]; (d) el 10-K nombra a Broadcom, Marvell y Astera Labs como competidores principales.
El modelo desagregado (chip de terceros + cablero grande) es exactamente el camino por el que el precio del AEC puede
comprimirse. El **acuerdo de patentes con Marvell** (17-nov-2026, confidencial) quitó un litigio pero también puede
haber despejado el camino de Marvell en AEC — no sé sus términos (brecha informativa).

**Qué paga el mercado sobre normalizado.** El precio ya NO paga un múltiplo de crecimiento: ~11,6x el EPS non-GAAP
de los próximos 12 meses y ~10x el consenso FY2028 ($9,92), ~14x contando el SBC [TIKR]. Comparables: Astera Labs
~28-43x forward P/E y Marvell ~17-23x forward P/E (GuruFocus/tgmcharts, dic-2026; dispersión alta entre fuentes,
márgenes/ROIC de los pares no verificados). El descuento de CRDO vs ALAB/MRVL es la prima de riesgo que el mercado le
cobra a la concentración + entrada de competidores + duración del ciclo de capex de IA.

**Contrafáctico.** ¿Cómo decepciona el sector que todos aman? (1) Digestión del capex de IA (el WSJ sobre ingresos
de OpenAI movió todo el complejo de conectividad el 27-nov); (2) el cobre pierde frente a óptica/CPO a 1.6T-3.2T
dentro del rack — Credo cubre esto con ópticos (DustPhotonics, ZF optics) pero a menor margen (el CFO lo dijo: el mix
óptico "weigh on gross margin"); (3) el cliente dominante digiere (precedente propio: en feb-2023 el mayor cliente
—según Cowen, Microsoft— recortó pronósticos, la guía del trimestre cayó a $30-32M vs $58M esperado, la acción cayó
43% y FY2024 quedó plano en $193M vs $184M).

**Diferencial empresa vs sector.** El crecimiento FY2026 (+206%) y 2T27 (+101%) superó holgadamente al del capex de
IA: hubo ganancia de adopción (cobre activo reemplazando óptica en tramos cortos — el CEO mencionó a xAI como
"wholesale change from optics to AECs"). Pero desde ~95% de cuota, el crecimiento futuro de CRDO es el del mercado de
AEC menos la erosión de cuota, más lo que logre en ópticos/OmniConnect/retimers, donde NO es líder.

**Reinversión.** Fabless: capex FY2026 $57,3M (4% del revenue), el capital va a working capital (inventario +$178M y
cuentas por cobrar +$152M en 6 meses) y a M&A (Hyperlume $92M, Comira $35M, DustPhotonics $1.251M en 9 meses). ROIC
operativo TTM grosso modo ~26% incluyendo goodwill (NOPAT ≈ $542M sobre capital operativo ≈ $2,1B = patrimonio
$2.980M − liquidez $873M; cálculo propio). No devuelve capital (sin recompra ni dividendo); la reinversión
incremental hoy es en M&A óptico de retorno no demostrado.

#### 2. Funding y calidad financiera (POR FLUJO + disponibilidad real)

**Genera caja, pero el balance de hoy lo financió una emisión.**
- **FY2026:** OCF $464,3M − capex $57,3M = **FCF $407,0M**. Pero la caja terminó en $1.165M porque el ATM aportó
  **$736,3M netos** (4,8M acciones a ~$156 promedio: $384,6M en el 2T26 + $351,7M en el resto de FY26). Ese ATM de
  hasta $750M quedó **ejecutado completo**: no es financiación disponible.
- **6 meses FY2027 (may-oct 2026):** OCF $243,0M − capex $38,2M = **FCF $204,8M** (2T27 solo: OCF $152,7M − capex
  $30,9M = $121,8M; el `cash_used_ops_q`/`capex_q` del pack son del 1T27, no del 2T). Net income $286,4M + SBC $190,0M
  + D&A/amortización $46,0M + write-downs de inventario $36,1M, **menos $315,6M de working capital** (cuentas por
  cobrar +$151,6M, inventario +$178,0M "to support unfulfilled backlog", depósitos de capacidad).
- **TTM:** OCF $591,4M − capex $69,5M = **FCF $521,9M**; SBC TTM $291,8M ⇒ **owner-FCF (FCF − SBC) ≈ $230M** (1,2%
  del market cap). El FCF "bonito" incluye el add-back de un SBC que hoy corre a ~$102M por trimestre (19% del revenue
  del 2T27) y se paga con dilución.
- **Uso de la caja:** DustPhotonics se pagó con **$735,6M de caja neta** — o sea, con el ATM. La caja cayó de
  $1.164,95M a $548,9M; liquidez total (caja + certificados de depósito) **$872,6M** al 31-oct-2026.
- **Deuda:** ninguna financiera. Pasivos tipo deuda menores: contingente en caja de DustPhotonics (valor razonable
  $10,0M; máximo $31,6M) y obligaciones de licencias de tecnología $30,4M (pagos en financing). Compromisos de compra
  no cancelables a fundiciones/ensambladores **$302,2M** en el resto de FY27 y depósitos reembolsables de capacidad
  $113,7M ya pagados.
- **Fuentes realmente disponibles para el test de atraso:** liquidez $872,6M + FCF operativo positivo. **No hay
  revolver ni ATM vigente**; una emisión nueva requeriría un programa nuevo. No hay covenants (no hay deuda).
- **Test de atraso cuantificado (liquidez bajo estrés):** aun en mi bear (revenue FY30 $1.700M, EBITDA GAAP $250M)
  el FCF acumulado es positivo (~$2.680M en 3 años) porque el grueso del costo fijo es SBC no-caja y el capex es chico;
  el peor uso de caja es working capital + los $302M de compras comprometidas si la demanda se corta de golpe (cubiertos
  ~2,9x por la liquidez). **No hay riesgo de solvencia; el riesgo es de valor y de dilución** (el SBC a precio bajo
  emite más acciones).

#### 3. Valuación que exige el precio

- Precio **$100,83**; máximo 52s $308,67 (22-jun-2026) ⇒ **caída −67,3%**; mínimo 52s $83,52.
- Acciones 189.091.968 (portada 10-Q, 24-nov-2026); diluidas ~200M (guía del CFO para el 3T27). Market cap
  **$19.066M**; liquidez $872,6M; deuda 0 ⇒ **EV $18.194M** (pack) / **$18.234M** sumando los $40,4M de pasivos tipo
  deuda (ajustes abajo).
- **Múltiplos TTM:** revenue TTM $1.863,2M ⇒ EV/ventas 9,8x. EBITDA GAAP TTM (op. income $570,2M + D&A $42,5M +
  amortización de intangibles $26,6M) = **$639,3M ⇒ EV/EBITDA 28,5x**. Net income GAAP TTM $612,7M ⇒ EPS diluido
  ~$3,14 ⇒ **P/E GAAP TTM ~32x**; EPS non-GAAP TTM ~$4,81 ⇒ ~21x.
- **Múltiplos NTM (mi estimación sobre la guía):** revenue NTM ~$3.260M (3T27 $650M + 4T27 ~$810M + 1T28 ~$880M +
  2T28 ~$920M) ⇒ EV/ventas ~5,6x; EBITDA GAAP NTM ~$1.245M ⇒ **EV/EBITDA ~14,6x**; EPS non-GAAP NTM ~$8,7 ⇒ **P/E
  ~11,6x**; P/E sobre consenso FY2028 ($9,92) ~10x, ~14x neto de SBC [TIKR].
- **Por qué cayó −67% en 6 meses (todo con el revenue SUBIENDO: es compresión de múltiplo, no de ganancias):**
  (1) 2-sep: −20% tras el 1T27 pese a superar estimaciones (venía "priced for perfection", ~59x trailing; top-3
  clientes = 74%; reiteró —no subió— la meta de ópticos); (2) 22-23-oct: −10,7% en un selloff de chips de IA/óptica y
  −7,5% al día siguiente por la entrada de MaxLinear a AEC y el reporte de Edgewater de "limited evidence of meaningful
  near-term 1.6T AEC deployments among the largest AI programs"; (3) 17-nov: rebote por el acuerdo con Marvell;
  (4) 27-nov: caída del complejo por la nota del WSJ sobre ingresos de OpenAI; (5) 2-4-dic: −3% y −10% tras el 2T27
  (guía de margen bruto a la baja por el mix óptico, xAI ~50% del revenue, selloff tech con XLK −4%); (6) 8-14-dic
  más baja hasta ~$88. Fuente: prensa secundaria (Fool, Yahoo/GuruFocus, TIKR); **los porcentajes por día no los
  contrasté contra una serie de precios** — la secuencia es consistente pero es explicación de prensa, no prueba.
- **Qué exige el precio (reverse, horizonte 3 años, EV/EBITDA GAAP 14x, ~206M acciones):** para rendir **0%/año**
  alcanza un EBITDA GAAP FY2030 de **~$1,1-1,2B** (≈ revenue ~$2,9-3,1B a ~37%: el negocio se queda en el run-rate
  implícito del 4T27 por tres años). Para rendir el **hurdle satélite 15%/año** hace falta valor $153,4/acción ⇒ EV
  ~$26,1B ⇒ **EBITDA GAAP FY2030 ~$1.865M** (≈ revenue ~$4,8B a 39%, ~25%/año de CAGR de ventas desde FY27, cuando solo ~22% de las empresas sostiene
  ≥20% por tres años según `gr_sales_20_3y`), un 9% por encima de mi base. **El precio
  descuenta, en promedio, que el negocio no crece después de FY2027**; el sell-side (consenso FY28 ~$4,0B, precio
  objetivo $202,86, 19 de 20 Buy) cree lo contrario.

#### 4. Escenarios — TABLAS por año × escenario (EBITDA GAAP = op. income + D&A + amortización de intangibles, NETO
de SBC; horizonte 3 años: valuación a ~dic-2029 sobre el EBITDA FY2030 [may-2029→abr-2030]; mismo para los tres)

Puente común: liquidez de hoy $872,6M − pasivos tipo deuda $40,4M = **caja neta inicial $832,2M**. FCF acumulado =
nov-2026 → oct-2029 (2S FY27 + FY28 + FY29 + 1S FY30), incluye intereses cobrados, impuestos (tasa efectiva hoy 5%,
la llevo a 10-15% por el mínimo global) y working capital (~25% del revenue incremental). El SBC está restado en el
EBITDA (costo real) y además modelo la dilución por las acciones existentes + nuevas (conservador: castigo parcial
doble). Acciones base 189,1M.

**BASE (p=0,50)** — FY28 por DEBAJO del consenso (+49% vs +59%), después desaceleración fuerte (capex de IA madura,
erosión de cuota AEC compensada por ópticos):
| FY | Ventas | MB GAAP | EBITDA GAAP | FCF | Caja neta (fin) | Acciones |
|----|--------|---------|-------------|-----|-----------------|----------|
| 2027 (2S: $1.460M) | $2.480M | 63,5% | ~$865M | 2S: +$511M | $1.343M | 195M |
| 2028 | $3.700M | 62,5% | $1.433M | +$1.380M | $2.723M | 199M |
| 2029 | $4.200M | 62,0% | $1.634M | +$1.785M | $4.508M | 203M |
| 2030 | $4.400M | 62,0% | **$1.718.000.000** | 1S: +$984M | **$5.492M (oct-2029)** | **206,1M** |

FCF acumulado **$4.660M**. Opex GAAP $1.000M → $1.150M (incl. SBC $450-500M); margen EBITDA 39%. Salida **14x** ⇒
EV $24.052M + caja neta $5.492M = equity $29.544M / 206,1M ⇒ **$143,35/acción**. Dilución ~9% (vesting de RSU 7,3M +
PSU 3,0M + opciones 1,6M netos de retención, earn-out de DustPhotonics ~2,8M acciones, nuevas concesiones). Sin
emisión, sin deuda, sin recompras (no hay programa; "no mencionado" lo dejo en cero porque no está autorizado).

**BULL (p=0,15)** — 1.6T AEC + ZF optics "second billion-dollar franchise" + OmniConnect a $1B anualizado durante
FY28 (metas del management) se cumplen todas:
| FY | Ventas | EBITDA GAAP | FCF | Caja neta (fin) | Acciones |
|----|--------|-------------|-----|-----------------|----------|
| 2027 | $2.520M | ~$890M | 2S: +$520M | $1.352M | 195M |
| 2028 | $4.300M | $1.686M | +$1.500M | $2.852M | 198M |
| 2029 | $5.600M | $2.244M | +$2.200M | $5.052M | 201M |
| 2030 | $6.800M | **$2.842.000.000** | 1S: +$1.400M | **$6.452M** | **204,2M** |

FCF acumulado **$5.620M**; MB GAAP 61,5% (mix óptico), margen EBITDA 41,8%. Salida **16x** (sigue creciendo ~20%;
debajo de ALAB, en línea con MRVL) ⇒ EV $45.472M + $6.452M = $51.924M / 204,2M ⇒ **$254,30/acción**. Dilución ~8%
(precio alto ⇒ menos acciones por dólar de SBC; vesting de 2 tramos de la PSU especial del CEO, ~0,48M acciones).

**BEAR (p=0,35)** — la tesis FALLA: el cliente dominante digiere (precedente propio feb-2023), MaxLinear/Marvell/
Broadcom-Cisco toman el 1.6T en AEC desagregados y el precio del cable se comprime, el ciclo de capex de IA gira
dentro del horizonte. ANCLA: el piso real de la serie son márgenes operativos −12%/−19% (FY23/FY24) y margen bruto 58%
(FY23); a una escala 9x mayor, con opex GAAP rígido de ~$850M (la mitad SBC), uso MB 58% y margen operativo ~8%:
| FY | Ventas | MB GAAP | EBITDA GAAP | FCF | Caja neta (fin) | Acciones |
|----|--------|---------|-------------|-----|-----------------|----------|
| 2027 (4T $680M) | $2.350M | 62% | ~$780M | 2S: +$480M | $1.312M | 196M |
| 2028 | $2.400M | 61% | $699M | +$1.000M | $2.312M | 203M |
| 2029 | $1.900M | 59% | $376M | +$850M (libera WC) | $3.162M | 210M |
| 2030 | $1.700M | 58% | **$250.000.000** | 1S: +$350M | **$3.512M** | **217,5M** |

FCF acumulado **$2.680M** (positivo porque el SBC no es caja; NO modelo que gaste esa caja en M&A, que es un riesgo
real dado el historial). UNA sola penalidad: EBITDA de valle con múltiplo NORMALIZADO de semis **15x** ⇒ EV $3.750M +
$3.512M = $7.262M / 217,5M ⇒ **$33,39/acción (−67%)**. Dilución ~15% (el SBC de ~$380M/año a precio de ~$35-50 emite
8-10M acciones/año). **Cruce contra la peor valuación real:** en el mínimo de feb-2023 ($11,07 × ~148,7M acciones ≈
$1,65B de market cap sobre revenue FY23 $184M) el mercado pagó ~9x ventas; mi bear implica EV/ventas ~2,2x. Lo
sostengo igual: aquel valle valuaba una empresa pre-escala con recuperación esperada; este bear es un pico que se
comprime con competencia. Pero es un castigo por debajo del peor valle real ⇒ ver sensibilidad (bear a 4x ventas).

**Reconciliación métrica obligatoria ↔ escenarios.** Métrica del arquetipo: EV/EBITDA GAAP mid-cycle **$1.100M** ×
**14x** = EV $15.400M; con la caja neta terminal ponderada ($4.943M) y acciones ponderadas (209,8M) ⇒ **$97,0/acción**.
El E[V] de los escenarios es **$121,51**: **+25% (>20%)**. Explicación: el base ($1.718M) y el bull ($2.842M) tienen un
EBITDA terminal POR ENCIMA del mid-cycle por crecimiento (1.6T, ópticos, OmniConnect) que todavía no está demostrado
como durable — los escenarios son más optimistas que mi propia normalización ⇒ **bajo la convicción**. Sobre la
normalización: el EBITDA proxy histórico es FY20 $4M · FY21 −$23M · FY22 −$17M · FY23 −$12M · FY24 −$23M · FY25 $59M ·
FY26 $480M (promedio 7a $67M, récord $480M); TTM $639M. El mid-cycle de $1.100M es 2,3x el récord: **no es
normalización demostrada, es expansión** que solo puedo justificar parcialmente. Descomposición del uplift vs FY26
(revenue $1.335M → ~$3.000M normalizado): ~todo es VOLUMEN — adopción secular de AEC en 3-5 hyperscalers + neoclouds
(>90% del aumento fue AEC), un poco de contenido/unidad (800G→1.6T, ASP no verificado), CERO de cuota (ya ~95%), mix
NEGATIVO (ópticos a menor margen) y apalancamiento operativo ~nulo (el margen EBITDA GAAP se queda ~36-37% porque el
SBC crece con la escala). El cambio estructural (AEC como estándar de cobre activo en el rack) es real, pero no
atravesó un ciclo.

#### 4bis. Retorno — LAS DOS métricas (+ sensibilidad)

- **E[V] = 0,15·$254,30 + 0,50·$143,35 + 0,35·$33,39 = $121,51/acción.** E[V]/precio = **1,205x ⇒ CAGR del valor
  esperado ~6,4%/año** a 3 años.
- **Promedio ponderado de los CAGR por escenario: ~+0,8%/año** (bull +36,1%, base +12,4%, bear −30,8%). La
  distribución es muy ancha: el bear y el bull pesan casi lo mismo en el E[V].
- **Ambas por DEBAJO del hurdle satélite 15%**, y el E[V] también debajo del mínimo absoluto 8%. **Pérdida permanente
  del bear: −67%** (sin riesgo de solvencia: es de-rating + margen + dilución).
- **Sensibilidad:** P(bear) −10pp (a base) ⇒ E[V] $132,5, **9,5%/año**; P(bear) +10pp ⇒ $110,5, **3,1%/año**. Múltiplo
  base 17x ⇒ $134,0, **9,9%**; 11x ⇒ $109,0, **2,6%**. EBITDA del bear $500M (o bear a ~4x ventas) ⇒ $127,5,
  **8,1%**; EBITDA del bear $0 (solo caja) ⇒ $115,5, **4,6%**. Para llegar al 15% hace falta a la vez más
  probabilidad de bull/base (p.ej. 0,25/0,55/0,20) Y múltiplo base 17x (⇒ ~$163, 17%). **La zona depende sobre todo
  de P(bear) y del múltiplo del base; ninguna variante individual razonable cruza el hurdle.**

#### 5. Futuro / invertibilidad

Arquetipo: **cíclica** (semis fabless atada al ciclo de capex de IA y al ciclo de producto 800G→1.6T), con tendencia
secular. No depende de un hito binario: ya tiene revenue recurrente masivo en el mercado de la tesis (tracción 4). La
**próxima inflexión verificable (6-9 meses)** es el arranque del 1.6T AEC ("to begin late in fiscal 2027, with a
meaningful ramp in fiscal 2028", CEO) y la escala de ZF optics/SiPho en los resultados del 4T27 (~jun-2027) y 1T28
(~sep-2027); evidencia independiente: los programas 1.6T de los hyperscalers y la cuota que logre MaxLinear. El
camino está **financiado** (liquidez $872,6M + FCF positivo, sin deuda). Riesgo remanente: **comercial** (¿se
sostiene la demanda y el precio del AEC con competencia y con el cliente dominante rotando?). Supuesto crítico que
tumba la tesis: que la AEC mantenga ~su cuota y su margen bruto (~63-65% non-GAAP, el modelo de largo plazo del CFO)
en la transición a 1.6T, y que la demanda de xAI/hyperscalers no digiera dentro de 2027-2028. **Test de atraso (todo
sale bien pero 2 años tarde):** el EBITDA FY2030 queda en el nivel base de FY2028 (~$1.433M) y la caja crece más
lento (~$3,8B) ⇒ valor ~$115/acción ⇒ **~4,6%/año**: no hay riesgo de financiación (sin deuda, FCF positivo), el costo
es de retorno y de dilución. Dependencia de política pública: ninguna de subsidios; sí exposición a controles de
exportación/aranceles (ventas a Hong Kong $46M y a Malasia $31,5M en el 2T27; subsidiarias en China continental).

#### 6. Riesgos / red flags

- **Concentración extrema:** un cliente final ~50% del revenue del 2T27 (xAI, según el CEO), 55% de las cuentas por
  cobrar; precedente propio de recorte del mayor cliente (feb-2023: −43% en un día, FY24 plano).
- **Entrada de competidores en el producto que da >50% del revenue** (MaxLinear apuntando a 20-30% del 1.6T AEC;
  Marvell+Lumentum; programa Cisco con DSPs de terceros). Desde ~95% de cuota, el sesgo de cuota es a la baja.
- **Margen bruto en descenso:** GAAP 68,2% (4T26) → 63,9% (2T27) → guía 62-64% (3T27); write-downs de inventario
  $36,1M en 6 meses vs $15,1M en todo FY26; inventario +58% en 6 meses ($250,8M → $397,2M) + $302M de compras
  comprometidas. Riesgo de exceso de inventario si la demanda gira.
- **SBC muy alto (~$102M/trimestre, 19% del revenue)** y dilución realizada 4,7% en 12 meses; la PSU especial del CEO
  (6 tramos de 239.500 acciones, metas de revenue $2,5-7,5B y precio $244,70-489,40) alinea con crecimiento agresivo.
- **M&A caro y no probado:** DustPhotonics $1.251M (goodwill $895,8M), pagado con la caja del ATM; earn-out de hasta
  ~2,8M acciones + $31,6M.
- **Ventas de insiders:** plan 10b5-1 del CTO por hasta 1.000.000 acciones entre ene y dic-2027; la prensa citó ventas
  de insiders como presión en oct-2026.
- **Brechas informativas:** términos del acuerdo con Marvell (confidencial); cuota real de AEC de los entrantes;
  explicación día a día de la caída −67% contrastada solo con prensa secundaria; condiciones exactas del earn-out.
- **Problemas del data pack:** (a) `cash_used_ops_q` y `capex_q` son del 1T27 (known_at 2026-09-02), no del 2T (OCF
  2T27 real $152,7M, capex $30,9M); (b) `d_and_a` excluye la amortización de intangibles adquiridos ($26,2M en 6
  meses) ⇒ `ebitda_proxy` subestima el EBITDA ~$27M TTM; (c) `fcf` y `fcf_yield` usan el FY2026 rancio ($407M) en vez
  del TTM ($522M); (d) `contract_liability` es de sep-2025 (rancio); (e) `deuda_total` 0 es correcto (no hay deuda
  financiera) pero omite $40,4M de pasivos tipo deuda (earn-out en caja + licencias); (f) los promedios de 7 años de
  revenue/EBITDA no sirven para normalizar una empresa que multiplicó revenue 7x en 3 años.

#### 7. COMPROMISOS

- **Escenarios (horizonte 3 años, EBITDA GAAP FY2030 en USD, EV/EBITDA):**
  - **bull:** EBITDA $2.842.000.000 × 16,0 · p=0,15 · FCF acumulado +$5.620M · sin emisión, sin deuda, sin
    recompras · dilución SBC/earn-out ~8% · valor $254,30/acción. **Fundamento de p:** tasa base `gr_sales_20_3y`
    (~22% de las empresas sostiene ≥20% de CAGR de ventas 3 años); el bull exige ~40%/año desde FY27 (2,7x), mucho
    más que el umbral de la fila ⇒ la fila es un techo; lo bajo a 0,15 y no más porque es el líder del cuello en una
    ola activa con guía visible (cruce: `tech_leader_captura` ~25%). Confianza baja.
  - **base:** EBITDA $1.718.000.000 × 14,0 · p=0,50 · FCF acumulado +$4.660M · sin emisión, sin deuda · dilución ~9% ·
    valor $143,35/acción. **Fundamento de p:** juicio propio, confianza media: el base exige FY28 $3.700M (debajo del
    consenso ~$4.000M) que es solo ~+4%/trimestre sobre el run-rate implícito del 4T27 (~$3,2B anualizado), y después
    +13%/+5%; contra ese run-rate es ~11%/año, no el ≥20% de la tasa base.
  - **bear:** EBITDA $250.000.000 × 15,0 · p=0,35 · FCF acumulado +$2.680M · sin emisión, sin deuda · dilución ~15% ·
    valor $33,39/acción. **Fundamento de p:** juicio propio, confianza baja-media, con tres frecuencias: (i) historia
    propia: 1 recorte del mayor cliente (feb-2023) en ~4,5 años cotizando; (ii) los semis tuvieron caídas de ciclo
    cada ~3-5 años (juicio, sin muestra verificada); (iii) entrada de competidores ya anunciada (MaxLinear 20-30% del
    1.6T) con un cliente al 50%. La probabilidad conjunta de que el revenue FY30 vuelva a ~1,3x FY26 la pongo en 0,35.
- **Ajustes del balance de hoy (fuera del FCF):**
  - Contingente en caja de la adquisición de DustPhotonics: pasivo tipo deuda, $10.000.000 al 2026-10-31 (10-Q 2T27).
  - Obligaciones por licencias de tecnología: pasivo tipo deuda, $30.391.000 al 2026-10-31 (10-Q 2T27, nota 9).
  - (No ajusto: los $113,7M de depósitos de capacidad son un activo operativo; los $302,2M de compras comprometidas
    son operativos; no hay caja restringida.)
- **Falsador principal (DURO, vara económica externa, calibrado, NO disparado hoy):** "revenue FY2028 (XBRL Revenues
  del 10-K FY2028) < $3.000.000.000" — el base exige $3.700M, el bull $4.300M, el bear $2.400M; el consenso FY28 es
  ~$4.000M. Si se cumple, el camino base/bull queda descartado y el valor converge al bear. Fecha límite 2028-06-30.
  Consecuencia: REVISION (despierta al PM).
  - secundario (BLANDO, compuesto temporal): margen bruto GAAP < 58% en DOS trimestres consecutivos (63,9% hoy, guía
    62-64%; 58% = el peor año real FY23) ⇒ el precio del AEC/ópticos se comoditizó aunque las ventas aguanten. Límite
    2028-04-30. REVISION.
  - secundario (BLANDO, compuesto): revenue trimestral cae t/t DOS trimestres seguidos Y el cliente final mayor sigue
    >40% del revenue ⇒ digestión del cliente dominante. Límite 2027-12-31. REVISION.
- **Clasificación: SATÉLITE** — negocio operativo real, rentable, autofinanciado y sin deuda (no especulativa), pero
  con concentración extrema, ciclo de producto y competencia entrando: no es un compounder durable (no core). Hurdle 15%.
- **Arquetipo: cíclica.** Métrica obligatoria: EV/EBITDA GAAP mid-cycle, rango **13-15x**; EBITDA mid-cycle
  **$1.100.000.000** (rango $900M-$1.300M) ⇒ valor mitad de ciclo **$62,7-$101,7/acción** (con la caja neta de hoy
  $832,2M y ~200M acciones diluidas). Está 2,3x por encima del récord histórico: expansión no demostrada a través de un
  ciclo (reconciliado arriba: E[V] +25% sobre la métrica ⇒ menor convicción).
- **Factores/drivers comunes:** capex de IA de hyperscalers/neoclouds (primario: `ai_datacenter_capex`); cadena de
  semis/ciclo de producto (secundario: `cadena_semis`). Correlaciona con ALAB, SMTC, MRVL, CIEN, LITE/COHR y todo el
  cuello de conectividad.
- **Variant perception:** el sell-side (consenso FY28 ~$4,0B de revenue y EPS $9,92, precio objetivo $202,86, 19 de 20
  Buy) es MÁS alcista que mi base ($3,7B). El precio ($100,83, ~10x EPS FY28) es MÁS bajista que mi base y descuenta
  algo parecido a "no crece después de FY27". Con mis probabilidades el E[V] ($121,51) queda 20% arriba del precio en 3
  años: **sin diferencia material con el precio** — el mercado ya cobra el riesgo de concentración y competencia que yo
  veo. Difiero del sell-side en la durabilidad (cuota desde ~95% solo puede bajar; margen bruto en descenso; un cliente
  al 50%). Se resuelve con: resultados 4T27/1T28 (jun/sep-2027: arranque 1.6T, mix de clientes, margen bruto) y la
  cuota que reporten MaxLinear/Marvell en AEC 1.6T (2027).
- **Checkpoint 12m:** revenue de los 4 trimestres que cierran el 2027-10-30 (3T27 → 2T28) = **$3.260.000.000** (base).
- **Convicción: 0,35** — buen negocio con una posición real, pero el retorno esperado (6,4%/año) queda bajo el hurdle
  con un bear plausible de −67%; el E[V] depende de un terminal por encima de mi propia normalización.
- **Zona esperada: RECORTE (marginal)** — E[V] $121,51 ⇒ precio de compra para el hurdle 15% ~$79,9; umbral de
  recorte (8%/año) ~$96,5; el precio $100,83 está apenas por encima del umbral de recorte. Es información que abre
  revisión, no una orden.

---

## MEMO MTZ

### MEMO DE INVERSIÓN — MASTEC (MTZ) · deep goteo-fiel · 2026-12-21

**Frescura:** 10-Q 3T26 (period 2026-09-30, accn 0000015615-26-000125, LEÍDO: notas de adquisiciones, earn-outs,
deuda, liquidez, MD&A), 8-K/EX-99.1 3T26 (2026-10-29) y 2T26 (2026-07-30), EX-99.1 4T25/FY25, 8-K 2026-11-20
(préstamo 364 días/Murphy), 424B5 2026-11-30 (Recent Developments + tabla de capitalización), 8-K 2026-12-01 y
2026-12-07 (notas 2030/2034), serie anual XBRL companyfacts (revenue, D&A, OCF, capex, leasing financiero), precio
Yahoo (máx 52s $441,43 el 2026-05-06; mín $142,37 el 2026-11-25). Secundarias (marcadas): transcripción 3T26
(stockanalysis), Zacks/Yahoo (consenso), Investor Day (Quartr), prensa (Murphy, JPM, Quanta). Evidencia central
≤90 días. Data pack 2026-12-21.

**Barrido de eventos materiales (cito o descarto CADA UNO):**
- **8-K 2026-11-20 (1.01/2.03) — Murphy + préstamo 364 días: MATERIAL.** Compró Murphy Corporation (contratista
  mecánico: HVAC/plomería/proceso, ~1.200 operarios sindicalizados) por **~$1.250M en efectivo + earn-out a 3 años
  sobre desempeño acumulado** (monto del earn-out NO divulgado → desconocido). Lo financió tomando el **100% del
  préstamo de $1.250M** (SOFR+1,00-1,50%). Covenant: **Consolidated Leverage Ratio ≤ 3,50x** (hasta 4,00x por cinco
  trimestres tras una adquisición >$200M). Esta deuda NO está en el pack (XBRL al 30-sep) → va como ajuste de balance.
  Murphy proyecta (comunicado de la empresa vía prensa, no leído en primario) **~$775M de revenue y ~$140M de Adj
  EBITDA 2026** (margen ~18%) → precio ≈ 8,9x EBITDA antes del earn-out.
- **424B5 2026-11-30 + 8-K 2026-12-01 (1.01/8.01) — colocación de notas: MATERIAL (refinancia, no agrega).** $750M
  5,875% vto. mar-2030 + $750M 6,250% vto. mar-2034; fondos para **repagar todo el préstamo de $1.250M** y el resto
  (~$240M) a uso general/repago del revolver. Neutro en deuda neta; alarga plazo y fija tasa (~6,06% promedio vs
  ~5,31% del puente) → **más costo de interés**. NO es emisión de acciones.
- **8-K 2026-12-07 (1.01/2.03) — cierre de las notas: MATERIAL, idem anterior.** Notas senior no garantizadas,
  estructuralmente subordinadas a pasivos de subsidiarias.
- **8-K 2026-10-29 (2.02/7.01) — resultados 3T26 + guía FY26: MATERIAL, va al base.** Revenue $5.152M (+30%), Adj
  EBITDA $486,4M (9,4%), backlog 18 meses $24.546M (+46% a/a). Guía FY26: revenue $18.300M, **Adj EBITDA
  $1.565-1.600M**, EPS ajustado $8,92-9,30, GAAP $5,69-6,01, intereses $214M. "Más de $1.000M de flujo operativo en
  2026".
- **8-K 2026-07-30 (2.02/5.02/7.01) — resultados 2T26: MATERIAL (explica el primer tramo de la caída).** Subió la guía
  de EPS ajustado a $9,30 pero bajó Communications; la acción cayó ~18% al día siguiente (prensa).
- **Recompra (NO es 8-K, comunicado de hoy 2026-12-21): MATERIAL.** La empresa "completó" el programa de $250M de
  mayo-2025, que al 30-sep estaba **íntegro sin usar** (10-Q) → **~$250M recomprados en el 4T26** (precio promedio y
  acciones NO divulgados; estimo ~$180 → ~1,39M acciones, NO verificado) y autorizó **otros $250M**. Lo trato como
  FLUJO posterior al balance (distribución), no como ajuste.
- **Superior (jul-2026, dentro del 10-Q) — contexto material:** $1.200M cash + 1.219.498 acciones (valor $410,5M) +
  earn-out a 3 años **sin tope** valuado $179,4M. Fondeado con revolver + term loan 2026 de $700M.

---

#### 1. Negocio y posición

MasTec es un contratista de **ingeniería y construcción de infraestructura** (EPC/servicios) en EE.UU.: cuatro
segmentos 3T26 — **Power Delivery** (T&D de utilities + "large load"/data centers vía Superior; rev 3T $1.835M, EBITDA
13,2%), **Clean Energy & Infrastructure** (renovables, civil, industrial; $1.826M, 8,2%), **Pipeline** (gasoductos;
$724M, 10,4%, −500 pb por demoras de permisos) y **Communications** (fibra/wireless; $807M, 6,7%, −460 pb por
diferimientos de clientes). 1.685 clientes, ninguno >10% (AT&T fue ~10% en 2025).

**Captura de valor:** el contratista vende HORAS-HOMBRE calificadas, equipos y ejecución; el poder de precio lo tiene
el dueño del proyecto (utility, hyperscaler, midstream). MasTec captura un margen de servicio (EBITDA ajustado 8-9%
consolidado), no una renta. La ventaja es **escala + mano de obra calificada escasa + precalificaciones + balance para
avalar (surety)**, no IP. El cuello real del sector es la **mano de obra** (Mas: la construcción de data centers "is
going to be about availability of people to build them" — transcripción, secundaria). Comparable directo:
**Quanta (PWR)**, el líder de T&D, que cotiza con fuerte premio (P/E forward ~31-37x según prensa, no verificado);
**Primoris (PRIM)** y **MYR Group (MYRG)** en el mismo cuello; **Dycom (DY)** en comunicaciones. Mismo motor de
demanda que PWR (capex de utilities + large load), pero MTZ tiene **mix de menor calidad** (renovables, pipeline y
telecom cíclicos) → su margen y su múltiplo están estructuralmente debajo de PWR; no hay contradicción de ciclo.

**Respuesta de la oferta:** la oferta responde vía M&A de contratistas (MTZ compró McKee, Superior, Murphy en 2026 a
~6-9x EBITDA) y vía salarios; el sector entero (PWR, PRIM, MYRG, EME) compite por los mismos oficios. **Qué paga el
mercado sobre normalizado:** a $191 MTZ cotiza ~11x EBITDA ajustado de perímetro completo 2026 (ver §3), por encima
de su propio múltiplo de valle (2023 ≈ 0,5x ventas / ~7x EBITDA) y debajo de PWR. **Contrafáctico:** el sector "que
todos aman" (grid + AI) puede decepcionar por (a) freno político/regulatorio a data centers (la caída de nov-2026 tras
las midterms), (b) permisos que demoran pipelines, (c) reversión de subsidios a renovables (OBBBA), (d) ejecución en
contratos de precio fijo (2022-23 MTZ perdió margen en clean energy).

**Reinversión:** el crecimiento 2026 es mayormente **inorgánico financiado con deuda** (~$3.300M de M&A en 2026:
McKee $237M, Superior $1.828M de contraprestación, otros $143,5M, Murphy $1.250M+earn-out). El ROIC incremental de
ese M&A no está demostrado todavía (goodwill + intangibles pasaron de $2.905M a $4.770M en 9 meses, sin Murphy).

#### 2. Funding y calidad financiera (POR FLUJO + disponibilidad real)

**Flujo, no foto.** La caja ($481,8M) y la deuda ($4.168,5M al 30-sep) se movieron por M&A, no por generación:
- **9M26:** OCF $387,8M; capex $275,7M (neto de ventas de activos $229M) → FCF de la empresa $158,5M. Pero además
  **$213M de equipos entraron por leasing financiero** (fuera del capex) y se pagaron **$112,3M de principal de
  leasing** en financiamiento. FCF "dueño" (OCF − capex neto − principal de leasing) 9M26 ≈ **$46M**.
- **Inversión 9M26: $1.634M en adquisiciones**, financiadas con $1.554M de financiamiento neto (term loan $700M,
  notas 2036 $650M, revolver). Sin recompras en 9M26; **$250M de recompras en el 4T26** con revolver/caja.
- **Serie anual (XBRL, OCF − capex + venta de activos − principal de leasing):** 2018 $317M · 2019 $371M · 2020 $634M ·
  2021 $529M · 2022 **−$11M** · 2023 $411M · 2024 $885M · 2025 $181M. Promedio 8 años ~$390M; **conversión ~48% del
  EBITDA GAAP**, con swings enormes de working capital (DSO 75 al 30-sep vs 65 a dic-25). En una baja el working
  capital SE LIBERA (2020: OCF $937M con ventas −12%) — característica contracíclica del flujo de un contratista.
- **2026E:** guía OCF >$1.000M → 4T26 OCF ≥ ~$610M; capex neto FY ~$250M (9M $229M) y leasing ~$40M → FCF 4T
  potencial ~$550M. **Uso en el base $450M** (descuento por ejecución de la guía).

**Balance pro forma (hoy):** deuda neta 30-sep $3.686,6M + Murphy $1.250M = **$4.936,6M**; + earn-outs $259,1M
(estimados, sin tope; rango no descontado $18-383M) + interés minoritario $147,2M (libro) + recompra 4T $250M →
**reclamos senior al común ≈ $5.593M**. Deuda bruta pro forma ~$5.441M (tabla de capitalización del 424B5) + ~$250M
de notas por encima del préstamo que repagan revolver.

**Disponibilidad REAL:** revolver $2.250M (vto. jun-2030) con **$1.126M disponibles** al 30-sep (después de $81,7M de
cartas de crédito); el remanente de las notas (~$240M) repaga revolver. **No hay ATM**; la shelf S-3 se usó para deuda.
**Covenants:** leverage consolidado ≤3,50x (≤4,00x temporal post-adquisición), cumplido al 30-sep. Leverage neto
pro forma: deuda neta ~$5,19B (con recompra) / EBITDA ajustado de perímetro completo ~$1.850M ≈ **2,8x** hoy;
~2,6x a fin de 2026 con el flujo del 4T. El CFO había dicho "below two times by year-end" ANTES de Murphy y de la
recompra → **esa meta quedó superada por los hechos**.

**Vencimientos:** TL 2025 $150M (jun-2028), notas 4,5% $600M (ago-2028), notas 5,9% $550M (jun-2029), TL 2026 $400M
(jul-2029) + $300M amortizable (jul-2030), notas 5,875% $750M (mar-2030), revolver (jun-2030). **Muro de ~$1,7B en
2028-29 y ~$1,8B+revolver en 2030** — refinanciable con grado de inversión, pero a tasas mayores.

**Test de atraso / estrés (cuantificado, capacidad TEÓRICA):** si la tesis se corre 2 años y el EBITDA cae a la senda
bear ($1.650M 2027 → $1.350M 2028 → $1.190M 2029), con FCF bear de ~$550M/$450M/$400M (incluye liberación de working
capital), la deuda neta baja a ~$3,9B en 2028 → **leverage ~2,9x** (debajo del covenant de 3,5x pero con ~0,6x de
margen). **Si el EBITDA tocara ~$1.000M (≈ margen 2023 sobre la base actual) con deuda neta ~$3,5B, el covenant se
rompe (3,5x)** justo en el valle — ahí el revolver disponible deja de ser confiable. Sin quiebra (el FCF sigue
positivo en el bear por working capital), pero sin margen para recompras/M&A y con refinanciación 2028-30 cara.

#### 3. Valuación que exige el precio

- Precio **$191,40**; **−56,6% desde $441,43** (máx 6-may-2026); mín 52s $142,37 (25-nov-2026, +34% desde ahí).
  Acciones 80.300.833 (26-oct) − recompra 4T (~1,39M est.) ≈ ~78,9M. Market cap pack $15.370M.
- **EV pro forma** = $15.370M + deuda neta PF $4.937M + earn-outs $259M + minoritario $147M ≈ **$20.713M** (la recompra
  del 4T baja el market cap y sube la deuda en lo mismo: neutra en EV).
- **Múltiplos:** EV/ventas TTM ($17.295M) **1,20x**. EV/Adj EBITDA TTM ($1.492,5M) **13,9x**; EV/Adj EBITDA 2026E
  reportado ($1.583M) **13,1x**; sobre perímetro completo 2026 (con Superior y Murphy año entero, ~$1.850M) **~11,2x**;
  sobre mi base 2027 ($1.890M) **~11,0x**. EV/EBITDA GAAP TTM ($1.402M) 14,8x. **P/E:** GAAP 2026E (EPS $5,85 medio)
  **32,7x**; ajustado 2026E ($9,11) **21,0x**; sobre consenso EPS ajustado 2027 **$12,41** (Zacks) **15,4x**. FCF
  "dueño" TTM ~$318M → **rendimiento FCF ~2,1%** (no el 3,08% del pack; ver §6).
- **Qué descuenta el precio:** con 10x EV/EBITDA al año 3 y el desapalancamiento del base, el precio de hoy equivale a
  un EBITDA 2029 de ~**$1,8B — casi plano sobre el perímetro completo 2026**. Para rendir el **hurdle 15%/año a 3
  años** ($291/acción en 2029) hace falta **EBITDA 2029 ≈ $2,58B a 10x** — esa es MI BULL. El precio no descuenta
  crecimiento, pero el hurdle exige el escenario optimista.
- **Explicación del −57% en 7 meses (protocolo >30%):** (1) **31-jul:** −17,7% el día posterior al 2T, por recorte de
  Communications (diferimientos de clientes; prensa); (2) **3T26/oct:** demoras de permisos en Pipeline (margen
  −500 pb) y Communications −47,6% EBITDA; (3) **nov:** venta del complejo "AI infrastructure" tras las midterms
  (temor a restricciones a data centers; Quanta −25% desde máximos según CNBC), y Murphy financiado 100% con deuda
  (mín. $142,37 el 25-nov); (4) **dic:** downgrades de JPMorgan (Neutral, PT $230, 10-dic) y Barclays (17-dic) en una
  venta amplia por inflación/suba de tasas. **Brechas:** la caída de ~$191 a ~$172 la semana del 19-26 de octubre
  (antes del 3T) y el rebote de ~$166 a $191 de la última semana (solo +2,9% explicado por la recompra de hoy) no los
  explico con un hecho específico → no verificado; atribuyo el grueso a compresión de múltiplo del grupo (hipótesis,
  no contrastada con múltiplos fecha a fecha).

#### 4. Escenarios — tablas por año × escenario (Adj EBITDA USD, definición de la empresa; horizonte FY2029, 3 años)

**Normalización (serie homogénea).** EBITDA GAAP (XBRL: resultado + intereses + impuestos + D&A) y margen:
2018 $661M (9,6%) · 2019 $823M (11,5%) · 2020 $783M (12,4%) · 2021 $906M (11,4%) · 2022 $663M (6,8%) · 2023 $755M
(6,3%) · 2024 $951M (7,7%) · 2025 $1.116M (7,8%). Promedio 8 años $832M / 9,2%; récord de margen 12,4% (2020, con
otro mix: antes de la compra de IEA, renovables de bajo margen). Era homogénea post-IEA (2022-25): margen GAAP
promedio 7,15%; ajustado 2024 8,2%, 2025 8,0%, 2026E 8,6-8,7% (récord de la era). **Mid-cycle que uso: Adj EBITDA
~$1.700M** = revenue de perímetro completo ~$19,8B × margen 8,6% (promedio de era ~8,0% + ~0,6 pp de mix adquirido:
Superior ~14-15%, Murphy ~18%). Está POR ENCIMA del récord histórico en dólares ($1.150M ajustado 2025) — el uplift
es casi todo **TAMAÑO por M&A** (Superior ~$240M + Murphy ~$140M de EBITDA anual) + crecimiento orgánico 2026
(backlog +46%), NO expansión de margen orgánica. Normalizo el margen, no el tamaño.

**Referencia externa:** Investor Day (may-2026): 2028 ~$22B revenue / ~$2,2B Adj EBITDA / ~$15 EPS ajustado /
ROIC 16%+, con CAGR orgánico de ventas "mid-teens" (Quartr; Cantor dice que excluyen Superior y Murphy → implícito
con adquisiciones ~$25B / ~$2,6B). Consenso Zacks EPS 2027 $12,41 (+~36%) con revenue +17,8% (~$21,6B). Mas: "we remain
very comfortable with current consensus expectations for 2027" (transcripción 3T).

**BASE (p=0,55)** — backlog se ejecuta, Communications plana con +~200 pb de margen por reestructuración, Pipeline
~$3B en 2027 recupera lo diferido, Power Delivery crece por T&D/large load; margen sube solo por mix adquirido:

| FY | Ventas | Margen Adj | Adj EBITDA | Intereses | FCF dueño* | Deuda neta (fin) | Acciones |
|----|--------|-----------|-----------|-----------|-----------|------------------|----------|
| 2026E | $18,3B | 8,65% | $1.583M | $214M | 4T: +$450M (−$250M recompra) | ~$4.737M | ~78,9M |
| 2027 | $21,0B | 9,0% | $1.890M | ~$310M | +$770M | ~$3.967M | ~79,2M |
| 2028 | $22,7B | 9,2% | $2.088M | ~$290M | +$803M | ~$3.164M | ~79,5M |
| 2029 | $24,0B | 9,2% | **$2.208M** | ~$270M | +$943M | ~$2.221M | ~79,7M |

*FCF dueño = Adj EBITDA − intereses − impuestos cash (~20-24%, goodwill deducible $676M) − capex neto ($300-340M) −
principal de leasing ($180-200M) − working capital (~13-15% del crecimiento orgánico) − distribuciones a minoritarios
(~$40-50M). **FCF acumulado 4T26-2029 ≈ $2.950M** (excluye pagos de los earn-outs ya existentes, que van como pasivo
en el ajuste de balance para no contarlos dos veces). Recompra 4T26 $250M (≈1,39M acciones, est.). SBC ~0,3%/año
(~0,8M acciones a 3 años, ~1%). Sin emisiones; sin deuda nueva neta; sin más recompras en el base (desapalancar).
Puente: deuda neta terminal = $4.936,6M + earn-outs $259,1M + minoritario $147,2M + recompra $250M − FCF $2.950M =
**$2.643M**. Salida **10,0x** (mitad del rango histórico propio ~9-12x; PWR cotiza muy por encima con mejor mix,
PRIM/DY ~9-12x según fuentes secundarias no verificadas) → EV $22.080M − $2.643M = equity $19.437M / 79,7M →
**~$243,9/acción**.

**BULL (p=0,20)** — trayectoria de management (Investor Day + adquisiciones), AI/large load acelera, Pipeline récord
2028, margen sube por mix y apalancamiento operativo:

| FY | Ventas | Margen | Adj EBITDA | FCF dueño |
|----|--------|--------|-----------|-----------|
| 2027 | $21,8B | 9,4% | $2.050M | +$800M |
| 2028 | $24,3B | 9,6% | $2.330M | +$900M |
| 2029 | $26,5B | 9,8% | **$2.597M** | +$1.100M |

FCF acumulado (con 4T26 $500M y earn-outs mayores por sobre-desempeño, sin tope) **≈ $3.300M**. Deuda neta terminal
$4.936,6M + $259,1M + $147,2M + $250M − $3.300M = $2.293M. Salida **12,0x** (crecimiento ~9%/año y mix hacia
large load justifican acercarse a pares de mayor calidad, sin llegar a PWR) → EV $31.164M − $2.293M = $28.871M /
79,7M → **~$362,2/acción**. Margen 9,8% > récord de la era (8,7%): es EXPANSIÓN, no normalización (juicio, confianza
media).

**BEAR (p=0,25)** — la tesis FALLA: el capex de data centers se frena (regulación/política/financiamiento de
hyperscalers), el ciclo de gasoductos gira, renovables pierden subsidios y Communications sigue débil; MasTec vuelve
al margen de sus PEORES años reales (2022-23: EBITDA GAAP 6,3-6,8%; ajustado ~6,8%) sobre un perímetro que ya
incluye las adquisiciones:

| FY | Ventas | Margen | Adj EBITDA | FCF dueño | Leverage |
|----|--------|--------|-----------|-----------|----------|
| 2027 | $19,0B | 8,7% | $1.650M | +$550M | ~2,6x |
| 2028 | $18,0B | 7,5% | $1.350M | +$450M | ~2,9x |
| 2029 | $17,5B | 6,8% | **$1.190M** | +$400M | ~2,9x |

(FCF positivo por liberación de working capital, como en 2020; 4T26 solo $300M.) FCF acumulado **≈ $1.700M**; sin
emisiones (grado de inversión + revolver; el riesgo es el covenant, ver §2). UNA sola penalidad: **métrica de valle
con múltiplo dentro del rango normal (9,0x, el piso del rango histórico propio 9-12x, NO un múltiplo de pánico)** →
EV $10.710M − deuda neta $3.893M ($4.936,6M + $259,1M + $147,2M + $250M − $1.700M) = $6.817M / 79,7M → **~$85,5/acción
(−55%)**. **Cruce contra la peor valuación real:** en el piso de 2023 ($44,65) MTZ valió ~0,5x ventas TTM y ~7x
EBITDA ajustado TTM de ESA fecha (aprox.; deuda neta de esa fecha no re-leída); en marzo-2020 ($22,51) ~0,4x ventas
y ~4x EBITDA. Mi bear implica **0,61x ventas y 9,0x** → más caro que ambos valles: no castigo de más; si algo, el bear
es benigno en múltiplo.

**Reconciliación métrica obligatoria ↔ escenarios:** mid-cycle $1.700M × 10x = EV $17.000M. Con la deuda neta y
ajustes de HOY ($5.593M) → ~$11.407M / 78,9M = **~$144,6/acción**; con la deuda neta terminal del base ($2.643M) →
**~$180,1/acción**. El E[V] de los escenarios (**~$228**) queda **+27% sobre la métrica desapalancada** (fuera de
±20%). Explicación: el EBITDA terminal base ($2.208M) está ~30% sobre el mid-cycle — el uplift es crecimiento
secular de T&D/large load (backlog Power Delivery +74% a/a) + recuperación de Pipeline/Communications, que NO está
probado como estructural. **Los escenarios son más optimistas que mi normalización → bajo la convicción.** Leído al
revés: a $191 el precio ya está en el TECHO de la banda mid-cycle ($145-193).

#### 4bis. Retorno — LAS DOS métricas (+ sensibilidad)

- **E[V] = 0,20·$362,2 + 0,55·$243,9 + 0,25·$85,5 ≈ $228,0/acción.** E[V]/precio **1,19x** → **CAGR del valor esperado
  ~6,0%/año** a 3 años (sin dividendos: MTZ no paga).
- **Promedio ponderado de los CAGR por escenario: ~3,5%/año** (bull +23,7%, base +8,4%, bear −23,5%).
- **Ambas quedan muy POR DEBAJO del hurdle 15% (satélite).** Pérdida permanente del bear: **−55%** a 3 años.
- **Sensibilidad:** bear EBITDA $1.400M (en vez de $1.190M) → E[V] ~$234 / **6,9%**; múltiplo base 12x (en vez de 10x) →
  E[V] ~$258,5 / **10,5%**; ambos a la vez → ~**11,4%**. P(bear) ±10 pp contra el base: 15% → **8,4%**; 35% → **3,5%**.
  **Ninguna combinación razonable llega al 15%**; el precio que da el hurdle con este E[V] es **~$150** (≈ mín. 52s).

#### 5. Futuro / invertibilidad

**Arquetipo:** cíclica (contratista E&C) con tendencia secular en T&D/large load, apalancada por M&A. No depende de un
hito binario: la "inflexión" verificable (≤12m) es el **10-K FY2026 + guía 2027 (≈ fin de feb-2027)**: confirmar que
Pipeline arrancó a run-rate, que Communications mejora ~200 pb, que Superior/Murphy entregan su EBITDA y que el
leverage baja hacia ~2,5x sin más deuda. Tracción alta (backlog 18m $24,5B, RPO contractual $19,1B, revenue
recurrente en el mercado de la tesis) → 4. Funding: autofinanciado en operación, pero el M&A y la recompra se
financian con deuda.

**Test de atraso:** si todo sale bien pero 2 años tarde (la recuperación de Pipeline/Comms y el ramp de large load se
corren a 2028-29), el EBITDA 2029 quedaría ~$1,9B, el leverage tarda más en bajar (~2,5x en 2028) y el
refinanciamiento del muro 2028-30 se hace a 6-6,5% → valor ~$195-205/acción en 2029 → retorno ~1-2%/año: **no rompe el
balance, pero destruye el retorno.** **Supuesto crítico no verificado:** que el margen 9,0-9,2% (mix adquirido +
reestructuración de Communications) se sostenga mientras el crecimiento orgánico se desacelera; si el margen vuelve a
~7-8% de la era 2022-25, el base colapsa hacia el mid-cycle (~$180).

#### 6. Riesgos / red flags

- **Apalancamiento por M&A:** ~$3,3B de adquisiciones en 2026 casi todo con deuda; leverage ~2,8x PF vs la meta "<2x"
  dicha antes de Murphy; y aun así recompró $250M y autorizó $250M más (asignación de capital agresiva en pico de
  deuda). Covenant 3,5x con ~0,6x de margen en el bear.
- **Earn-outs sin tope** ($259,1M estimados; rango $18-383M, más el de Murphy, NO divulgado): si las adquisiciones
  sobre-desempeñan, el pago sube; ajustes de valor razonable ya cuestan ($26M en 2026E, "ajustados" fuera del EBITDA).
- **Calidad del EBITDA ajustado:** excluye SBC, cambios de earn-outs, reestructuración, integración; amortización de
  intangibles creciente ($236M 2026E) → EPS GAAP $5,85 vs ajustado $9,11.
- **Capex escondido en leasing financiero:** ~$255M/año de equipos vía leasing → el FCF "de la empresa" sobreestima el
  flujo del accionista en ~$150-190M/año.
- **Working capital:** DSO 65→75; AR $5,3B; cambios no aprobados y reclamos (consideración variable) — un contratista
  puede mostrar EBITDA sin caja.
- **Ejecución/precio fijo:** 2022-23 mostraron márgenes de 6-7% con revenue creciendo (el top-line no protege).
- **Sentimiento/beta AI-infra:** el grupo cae en bloque con noticias de data centers (midterms, reporte de ingresos de
  OpenAI) aunque los data centers sean una fracción del revenue.
- **Brechas informativas:** precio/acciones de la recompra del 4T no divulgados; earn-out de Murphy no divulgado; EBITDA
  de Murphy/Superior solo vía comunicado/prensa (no auditado); caída de la semana 19-26 oct y rebote de la última
  semana sin explicación específica.
- **Problemas del DATA PACK:** (a) `capex`/`capex_ttm` vienen de 2012 (tag viejo PaymentsToAcquirePropertyPlantAndEquipment;
  el actual es PaymentsToAcquireProductiveAssets: FY2025 **$260,0M**, no $71,7M) → `fcf` $474M y `fcf_yield` 3,08% están
  MAL (FY2025 OCF−capex = $285,7M; con venta de activos $342,0M; sin leasing $181M); (b) `gross_profit` es de 2011; (c) no
  hay op income anual; (d) la deuda de Murphy ($1.250M), los earn-outs, el minoritario y la recompra 4T no están (el
  flag `flag_balance_desactualizado` lo detectó bien); (e) `rpo` $19,1B ≠ backlog 18m $24,5B (definiciones distintas).

#### 7. COMPROMISOS

- **Escenarios (FY2029, Adj EBITDA USD, EV/EBITDA, horizonte 3 años los tres):**
  - **bull:** $2.597.000.000 × 12,0 · p=0,20 · FCF acumulado +$3.300M · sin emisiones · sin deuda nueva neta ·
    recompra 4T26 $250M (~1,39M acciones, est.) · SBC ~1% · valor ~$362,2/acción. **Fundamento de p:** ancla
    `margin_expand_5y` (~20%: expansión de margen operativo sostenida, domina la reversión) — el bull exige margen
    +115 pb sostenido Y ventas ~13%/año; pongo p igual a la tasa base, sin premio, porque la reestructuración de
    Communications y el mix adquirido ayudan pero el crecimiento simultáneo baja la probabilidad conjunta.
  - **base:** $2.208.000.000 × 10,0 · p=0,55 · FCF acumulado +$2.950M · sin emisiones · sin deuda nueva neta ·
    recompra 4T26 $250M (~1,39M acciones) · SBC ~1% · valor ~$243,9/acción. **Fundamento de p:** juicio propio,
    confianza media: el backlog de 18 meses ($24,5B, +46% a/a) cubre buena parte de 2027 y el base queda DEBAJO del
    consenso/management (2027 $21,0B vs ~$21,6B; 2028 $2,09B vs ~$2,6B implícito), así que es el camino con más
    evidencia contratada.
  - **bear:** $1.190.000.000 × 9,0 · p=0,25 · FCF acumulado +$1.700M (liberación de working capital) · sin emisiones ·
    recompra 4T26 $250M · SBC ~1% · valor ~$85,5/acción (−55%). **Fundamento de p:** frecuencia de la propia serie
    (n chica, confianza baja-media): en 2017-2025 MTZ tuvo un episodio severo de margen (2022-23, EBITDA GAAP
    6,3-6,8%, acción −64% hasta $44,65) y un shock de ventas (2020, −12%) — ~2 episodios en 9 años, o sea ~40-50% de
    chance de que una ventana de 3 años toque un año malo; la bajo a 0,25 porque el bear exige además que el año
    terminal quede en el valle y que falle la tesis secular de T&D, y la mantengo alta por el leverage (2,8x) y la
    sensibilidad política de data centers.
- **Ajustes del balance de hoy (fuera del FCF):**
  - Deuda del préstamo de 364 días para Murphy (refinanciada con las notas 2030/2034), **pasivo tipo deuda,
    $1.250.000.000, 2026-11-20**, 8-K 2026-11-20: "Murphy $1.250M de deuda posterior al XBRL" — la deuda de Murphy no
    está en el pack.
  - Earn-outs estimados de adquisiciones, **pasivo tipo deuda, $259.100.000, 2026-09-30**, 10-Q 3T26: "earn-outs
    $259,1M (estimados, sin tope; rango no descontado $18-383M)".
  - Interés minoritario (libro), **pasivo tipo deuda, $147.171.000, 2026-09-30**, 10-Q 3T26: "interés minoritario
    $147,2M (libro)". (Su valor económico es mayor: ~$47M de utilidad 2026E del minoritario; sensibilidad ~−$4/acción.)
  - La recompra del 4T26 ($250M) NO es ajuste: es flujo posterior al cierre (distribución en los tres escenarios).
- **Falsador principal (DURO, vara económica, calibrado, NO disparado):** **operating_income_loss FY2027 (10-K, XBRL) <
  $950M.** Mi base exige ~$1.135M (Adj EBITDA $1.890M − SBC − D&A ~$690M), el bull ~$1.290M, el bear ~$885M; FY2026E
  ronda ~$870M (aún no reportado). Con EBIT < $950M y deuda neta ~$4,0B el leverage queda >2,5x y el camino base/bull
  queda descartado. Vara externa: la economía de la deuda (covenant 3,5x) + el consenso EPS 2027 $12,41. Fecha límite
  2028-03-15. Consecuencia: SALIDA.
  - secundario (BLANDO, compuesto): backlog de 18 meses < $22.000M en DOS trimestres consecutivos **Y** margen Adj
    EBITDA trimestral < 8,0% (hoy $24,5B y 9,4%) → la demanda contratada y la ejecución se rompen a la vez. Límite
    2027-12-31. REVISION.
  - secundario (BLANDO): leverage neto reportado > 3,0x al cierre de 2027 o pedido de enmienda del covenant. Límite
    2028-03-15. RECORTE.
- **Clasificación: SATÉLITE** — negocio operativo real, autofinanciado en operación, tracción 4, pero cíclico,
  apalancado por M&A y con supuesto de margen no probado; no es un compounder core autofinanciado. Hurdle 15%.
- **Arquetipo:** cíclica. **Métrica obligatoria: EV/EBITDA mid-cycle, rango 8-11x**; mid-cycle Adj EBITDA ~$1.700M →
  valor mid-cycle **$145-193/acción** (con deuda de hoy vs desapalancada; $193 = mid-cycle $1.800M a 10x con la deuda
  terminal del base). Reconciliado arriba: E[V] +27% sobre la métrica → convicción más baja.
- **Factores/drivers:** capex de data centers/large load (primario), política industrial/energética de EE.UU. y
  permisos (renovables, pipelines), costo de capital (leverage y capex de utilities). Correlaciona con PWR, PRIM, MYRG,
  DY, EME (mismo cuello de mano de obra eléctrica).
- **Variant perception:** el consenso (EPS 2027 $12,41, ~15x) y management ("very comfortable" con 2027; 2028 ~$2,2B
  orgánico + adquisiciones) tratan 2026 como un año de demoras que se recuperan; el precio, en cambio, ya descuenta
  EBITDA casi plano. Mi diferencia NO es la demanda: es (a) el **costo de crecer con deuda** (intereses ~$300M/año,
  earn-outs sin tope, recompra en pico de deuda) que separa el EPS ajustado del flujo del accionista, (b) la
  **durabilidad del margen** 9%+ fuera del mix adquirido, y (c) la **severidad del bear** con leverage ~2,8x. Se
  resuelve con el 10-K FY2026 y la guía 2027 (feb-2027) y el op income FY2027 (feb-2028).
- **Checkpoint 12m:** revenue FY2027 **$21.000.000.000** (period_end 2027-12-31).
- **Convicción: 0,35** — buen operador en un sector con viento de cola, pero a $191 el E[V] da ~6%/año, el precio
  está en el techo de la banda mid-cycle y el balance quedó cargado justo cuando el grupo se des-ratea.
- **Zona esperada:** con E[V] ~$228 los gatillos dan compra ~$150 (hurdle 15%) y recorte ~$181; a $191,40 el precio
  queda por ENCIMA del recorte → **RECORTE** (con P(bear) 15% pasaría a MANTENER, ~8,4%/año): no hay margen de
  seguridad para una satélite; el PM concluye.

---

## MEMO S

### MEMO DE INVERSIÓN — SENTINELONE (S) · deep goteo-fiel · 2026-12-22

**Frescura:** 10-Q 3T FY27 (period 2026-10-31, accn 0001583708-26-000064, presentado 2026-12-04, LEÍDO completo en
las notas 6/7/8/10/12/13 y MD&A de liquidez), 8-K/EX-99.1 + EX-99.2 3T FY27 (2026-12-03), 8-K 2026-12-08 y 2026-12-18
(5.02), 8-K 2026-11-12 (revolver, 1.01/2.03), EX-99.1 4T FY26 (2026-03-12), 8-K 1T FY27 (2026-05-28, 2.05), EX-99.1 2T
FY27 (2026-08-27); XBRL companyfacts (RPO / deferred revenue / SBC / recompras); consenso Yahoo/StockAnalysis y
múltiplos de comparables (StockAnalysis, datos al 2026-12-21). Evidencia central de ≤20 días. Ejercicio fiscal
cierra el 31-ene (FY27 = feb-2026→ene-2027).

**Barrido de eventos materiales (cito o descarto CADA UNO):**
- **8-K 2026-12-03 (2.02/7.01/9.01) — RESULTADOS 3T FY27 + GUÍA + RECOMPRA: MATERIAL, va al base.** Revenue 3T $314,7M
  (+22%), ARR $1.276,1M (+21%), non-GAAP op margin 14,4% (GAAP −13,1%). Guía 4T FY27: revenue $326M, non-GAAP op
  income $46M, **acciones diluidas ~412M** (sube desde 376,5M del 3T: entra el if-converted de la convertible 2031
  todo el trimestre). Guía FY27: revenue $1.209M, non-GAAP op income $132M, EPS non-GAAP $0,34. Nuevo programa de
  recompra **$300M** (autorizado 2-dic-2026; al 10-Q no se había recomprado nada bajo él). El precio saltó ~16% al
  día siguiente (a ~$30,84).
- **8-K 2026-12-08 (5.02):** renuncia del director Teddie Wardi "not due to a disagreement"; entra Brian Besanceney
  (perfil comunicación corporativa, ex-Boeing/Walmart). Gobernanza, no cambia flujos. Descartado para el puente.
- **8-K 2026-12-18 (5.02): renuncia de Charlene Begley, directora y PRESIDENTA DEL COMITÉ DE AUDITORÍA**, efectiva
  1-ene-2027; Mark Peek pasa a presidir Auditoría. A diferencia del 8-K del 8-dic, **este 8-K NO incluye la frase
  de "no desacuerdo"**. Es la 2ª salida de directorio en dos semanas. No cambia flujos; lo registro como red flag
  BLANDA de gobernanza (no es evidencia de problema contable; es ausencia de la aclaración habitual).
- **8-K 2026-08-27 (2.02):** resultados 2T FY27 — superado por el 3T; uso solo la guía de entonces para medir que la
  empresa subió la guía de revenue FY27 de $1.202-1.207B a $1.209B (suba chica) y la de op income de $124-128M a $132M.
- **Anteriores al último periódico pero materiales (cubiertos por el 10-Q):** 8-K 2026-10-16 = emisión de la
  **convertible 0% 2031 por $1.437,5M** + capped calls + recompra concurrente; 8-K 2026-11-12 = **revolver garantizado
  $400M** sin usar. Ambos entran abajo.

---

#### 1. Negocio y posición

SentinelOne vende suscripciones a su plataforma Singularity (endpoint/XDR con IA, cloud/CNAPP, SIEM/datos, Purple AI,
seguridad de IA vía Prompt Security), por agente/endpoint y por consumo de datos, contratos de 1-3 años, reconocidos
ratablemente; "substantially all of our sales are fulfilled through our channel partners" (10-Q). ARR $1.276,1M
(+21%), 1.754 clientes con ARR ≥$100K (+12%) [10-Q 3T FY27]. El 1T FY27 la empresa declaró que las "emerging
solutions" llegaron a la mitad del ARR (declaración de la empresa).

**Captura de valor y ventaja.** La renta en endpoint security la capturan los dueños de la plataforma que el SOC
estandariza; S es un jugador #2-#4 detrás de CrowdStrike (comparable directo) y Microsoft (bundling), con Palo Alto
consolidando. Su ventaja es tecnológica (agente autónomo, data lake) y de canal (MSSP/OEM/estratégicos), no de escala.
Evidencia cuantitativa de posición, por origen:
- **Crecimiento**: revenue +22% / ARR +21% (hecho, 10-Q). CrowdStrike, el líder, tiene un pronóstico de crecimiento
  de revenue a 3 años de 24,8% vs 18,7% para S [StockAnalysis, consenso, dic-2026 — estimación]: S crece MENOS que el
  líder en el mismo mercado → no hay evidencia de ganancia de cuota frente al líder; sí frente a los de abajo (Rapid7
  pronóstico −1%, Tenable 7,8%).
- **Economía unitaria**: margen bruto GAAP 72,6% (vs 73,8%) y non-GAAP 77,3% (vs 78,5%) — **bajando 120 pb** (mix
  hacia datos/cloud con costo de infraestructura de terceros). CrowdStrike GM 75,4%, Zscaler 77,0% (StockAnalysis TTM).
- **Retención**: la empresa **ya no publica el NRR en número**; el 10-Q dice solo que "remained in expansionary
  territory". Es una regresión de transparencia en la métrica que más distingue a un software excelente.
- **Rentabilidad para el accionista**: SBC TTM $318,1M = **27,6% del revenue** (FY26 $297,6M = 30%). El "margen
  non-GAAP 14%" excluye ese costo. Comparables escalados también tienen margen operativo GAAP ~0 (CrowdStrike −1,3%,
  Zscaler −2,9% TTM, StockAnalysis), pero con márgenes FCF de 31% y 24% — S está en 6,4% (ajustado).

**Respuesta de la oferta / contrafáctico.** El mercado de endpoint es maduro y consolidándose (plataformas grandes
bundlean); la oferta de "seguridad para IA" está entrando de todos lados (startups + incumbentes). Contrafáctico de la
narrativa "AI-native security": la IA también abarata construir detección y presiona precio; una parte del rally de
2026 vino de la recuperación tras una venta sectorial de software por "la IA mata al software" (abril-2026), no de
un cambio de posición competitiva demostrado.

**Qué paga el mercado sobre normalizado.** No hay "normalizado" cíclico: es un grower que todavía no tiene ganancia
GAAP. La mediana de P/S desde la IPO es 9,53x (247wallst, dic-2026); hoy EV/revenue TTM ~9,9x (con la deuda bien
contada). Peor valuación real reciente: **cierre de $11,94 el 10-abr-2026** → market cap ~$4,0B, caja neta ~$0,77B
(31-ene-2026), revenue TTM de esa fecha (FY26) $1.001M → **EV/ventas ~3,3-3,4x** en el piso.

**Reinversión.** Recorrido largo (TAM declarado $200B+, IDC/Gartner vía la empresa — declaración), pero el retorno
incremental hoy es pobre: la empresa gasta en S&M y SBC y el owner-FCF es negativo. Además, en 2026 desplegó
capital FUERA del negocio: **$100M en equity de una empresa privada + $200M comprometidos en notas convertibles de una
privada ($160M fondeados, Level 3, 0%, vto. 2036)**, $151,4M en capped calls y $150M en recompra. Asignación de
capital activa, no probada.

#### 2. Funding y calidad financiera (POR FLUJO — y acá está la trampa del "FCF positivo")

- **Flujo 9m FY27:** OCF $65,3M; capex PP&E $0,8M + **software capitalizado $19,1M** → FCF (def. empresa) **$45,4M**;
  ajustado por el pago del acuerdo fiscal israelí (ITA, $30,7M) → $76,0M. TTM: FCF $43,1M, ajustado ~$73,7M
  (margen ~6,4%). (El pack calcula FCF = OCF − PP&E y omite el software capitalizado: sobreestima ~$20-25M/año.)
- **Working capital en contra:** deferred revenue cayó $75,2M en 9m; el saldo total de contract liability es $557,8M
  vs $569,5M hace un año (−2%) mientras el revenue crece 22%. Billings 9m (revenue + Δdeferred) ≈ $808M vs ≈$726M →
  **+11%, la mitad del crecimiento del revenue.** En paralelo el **RPO saltó a $2,2B (vs $1,3B hace un año, +69%; $1,7B
  hace un trimestre)**, 67% a reconocer en 24 meses: hay compromisos plurianuales grandes (la empresa menciona "strategic
  partners" con "multi-year purchasing commitments") que se facturan en el tiempo, no por adelantado. Interpretación:
  la caja va a llegar más tarde que el revenue; no verifiqué el contrato que explica los +$500M de RPO del 3T.
- **SBC = el costo real:** owner-FCF TTM (FCF ajustado − SBC) ≈ $73,7M − $318,1M = **−$244M**. Las recompras ($200M
  FY26 = 12,2M acciones; $150M en oct-2026 = ~6,2M a $24,01) apenas compensan la emisión: las acciones básicas
  ponderadas del 3T subieron +3,9% interanual (345,8M vs 332,7M) **aun con ~$250M de recompras TTM** → emisión bruta
  ~8%/año a los precios de 2025-26. Overhang al 31-oct: 43,4M RSU/PSU + 7,6M opciones (strike promedio $7,38) + 2,0M
  restringidas; en 9m se otorgaron 25,4M RSU a $14,27 promedio; costo no reconocido de RSU $590,7M a 2,9 años.
- **La caja de hoy es PRESTADA:** liquidez $1.637,2M (caja $1.266,0M + inversiones CP $371,2M) vs $628,7M al 31-ene.
  La suba sale de la **convertible 2031 ($1.437,5M brutos, $1.408,0M netos)** menos capped calls $151,4M menos
  recompra $150M. No es generación operativa.
- **Fuentes REALMENTE disponibles:** caja+CP $1.637,2M + **revolver $400M sin usar** (garantizado, vto. 12-nov-2031,
  covenants: Secured Leverage ≤3,00x y Consolidated Interest Coverage ≥3,00x sobre "Consolidated EBITDA" — no leí la
  definición de EBITDA del crédito: si suma o no el SBC está **no verificado**). El programa de recompra $300M es un
  USO, no una fuente. Las inversiones LP ($317,7M en el pack como "liquidez") son **estratégicas e ilíquidas**: $160M
  notas convertibles Level 3 + $155,2M equity no cotizado + $2,5M cotizado — NO son tesorería.
- **Compromisos / pasivos tipo deuda:** convertible $1.437,5M (vto. 1-oct-2031); **pasivo fiscal ITA $160,3M** a 7%
  anual, cuotas hasta FY2031 (si hay cambio de control se acelera hasta $252,3M menos pagos); compromiso mínimo de
  subcontratación de servicios **$425,2M** ($41,0M en 12 meses; reemplaza costo operativo propio con empleados
  transferidos en dic-2026 — es costo operativo, no deuda; el socio probable es LevelBlue según comunicados de 2026,
  no verificado en el filing); $40M de notas privadas a fondear en FY28.
- **Test de atraso cuantificado (liquidez bajo estrés):** si el negocio se estanca (bear), la caja aguanta: $1.637M +
  FCF acumulado bear ~$525M − recompras $300M − ITA $160M − $40M compromiso ≈ $1.660M disponible en oct-2031 para
  repagar $1.437,5M si la convertible no convierte (precio < $31,21) → sobra ~$220M + revolver $400M (si cumple
  covenants) + inversiones estratégicas. Capacidad TEÓRICA de cobertura sin emisión forzada; el costo del bear es
  valuación + dilución por SBC, no solvencia.

**AJUSTES DEL BALANCE DE HOY (fuera del FCF):**
- **Pasivo fiscal ITA: $160,3M al 31-oct-2026, pasivo tipo deuda** (devenga 7%; 10-Q nota 10: "the remaining
  liability associated with the Agreement was $160.3 million"). Se suma a la deuda neta una sola vez; por eso el FCF
  de los escenarios es el FCF AJUSTADO (sin los pagos al ITA), para no contarlo dos veces.
- **La convertible 2031 ($1.437,5M) NO está en la deuda del pack** (el pack usa un tag de deuda LP = 0 de 2022): la
  inventarío como instrumento contabilizado como deuda (`en_deuda_xbrl` = sí, está en el balance como "Convertible
  senior notes, net" $1.408,2M). No es un ajuste adicional: es el inventario.
- **Inversiones estratégicas ($317,7M) quedan a valor libro** dentro de la liquidez del pack (no las descuento ni las
  subo). NO sumo la plusvalía del investee que salió a bolsa en nov-2026 (valor estimado $106,7M vs libro $4,0M): es
  un activo cotizado con valor volátil y probable lock-up, no caja.
- Ningún otro ajuste.

Deuda neta económica resultante: caja+CP $1.637,2M + estratégicas $317,7M − convertible $1.437,5M − ITA $160,3M =
**caja neta ~$357M** (excluyendo las estratégicas: ~$39M).

#### 3. Valuación que exige el precio

- Precio **$34,05**, máx 52s $34,95 (**−2,6%** desde el máximo), mín 52s $11,81 (intradía; cierre mínimo $11,94 el
  10-abr-2026). **+185% desde el mínimo de abril.** Explicación del movimiento (>30% en 6 meses): (1) abril fue el piso
  de una venta sectorial de software por miedo a la disrupción por IA (contexto de prensa; causa exacta no verificada
  contra datos); (2) cuatro trimestres de "beat & raise": 1T FY27 (28-may, + reestructuración de ~8% de la plantilla),
  2T (27-ago), 3T (3-dic: +16% al día siguiente a ~$30,84); el margen non-GAAP pasó de 4% (1T) a 10% (2T) y 14,4% (3T);
  (3) la convertible + recompra de oct-2026 ($24,01 al pricing); (4) especulación recurrente de toma de control
  (TipRanks, may-2026: "no formal bid has emerged") — no verificada, no la modelo. **Brecha:** el +10% del 4 al 21 de
  dic-2026 (de ~$30,8 a $34,05) no tiene un evento identificado.
- Market cap $11.812M (346,9M acciones: 341,1M Clase A + 5,8M Clase B al 27-nov-2026). **EV operativo ~$11.455M**
  (market cap − caja neta económica $357M). El EV del pack ($9.858M) está SUBESTIMADO en ~$1,6B: omite la convertible y
  el pasivo ITA.
- Múltiplos: EV/revenue TTM ($1.154,5M) **9,9x**; EV/revenue FY27 guía ($1.209M) 9,5x; EV/revenue FY28 consenso
  ($1,43B, 33 analistas, Yahoo) **8,0x**. EV/EBITDA non-GAAP TTM (non-GAAP op income $101,8M + D&A sin intangibles
  ~$29M ≈ $130M) **~88x**; sobre FY28 consenso (EBITDA non-GAAP ~$215M, derivado del EPS) **~53x**. P/E non-GAAP FY27
  ($0,34) **100x**, FY28 ($0,48) **71x**. P/E y EV/EBITDA GAAP: **n/m** (pérdida neta TTM −$320,6M; EBITDA GAAP TTM
  ~−$220M). FCF yield 0,6%; owner-FCF yield (después de SBC) negativo.
- Comparables (StockAnalysis, 21-dic-2026, TTM): CrowdStrike EV/ventas 45,2x (crec. pronosticado 24,8%, FCF 31,3%) ·
  Zscaler 12,8x (16,9%, FCF 24,4%) · Tenable 5,8x (7,8%, FCF 26,3%) · Rapid7 1,9x (−1,0%, FCF 16,5%). Interpolando por
  "crecimiento + margen FCF" entre Tenable (34 → 5,8x) y Zscaler (41 → 12,8x) sale ~1x de múltiplo por punto.
- **Qué exige el precio (reverse):** con mis flujos base (FCF acumulado, recompras, dilución) y una salida a 7,3x
  ventas (el múltiplo que corresponde a ~11% de crecimiento + ~24,5% de margen FCF en el año terminal), **para rendir el
  hurdle 15%/año a 5 años el revenue FY2032 tiene que ser ~$3.675M → CAGR 24,9%** desde la guía FY27. Para rendir
  apenas 8%/año: revenue FY2032 ~$2.552M → **CAGR 16,1%**, por encima de mi base (14,2%) y en línea con el consenso
  (18,7% a 3 años). Si el múltiplo terminal se mantiene en la mediana histórica 9,5x, el CAGR exigido para 15% baja a
  ~18,5%. El precio hoy descuenta crecimiento cercano al consenso Y que el múltiplo no comprima.

#### 4. Escenarios — horizonte 5 años (dic-2031 ≈ FY2032), métrica terminal = REVENUE FY2032, múltiplo EV/ventas

Horizonte de 5 años porque es un grower que recién llega a rentabilidad (a 3 años el terminal cortaría antes de la
madurez de márgenes). La métrica es revenue con margen FCF terminal explícito (EBITDA GAAP es negativo hoy; EV/EBITDA
non-GAAP ignora el SBC). El SBC se descuenta como DILUCIÓN explícita (no como costo en el EBITDA) para no contarlo dos
veces. FCF = FCF ajustado (sin pagos ITA; el ITA ya está en la deuda neta). Acciones de partida 346,9M; caja neta
económica +$357M (misma fecha). Convertible: convierte si el valor/acción ≥ $31,21; el capped call neutraliza la
dilución hasta $48,02.

**BASE (p=0,50)** — crecimiento decae por debajo del consenso, margen converge a pares:
| FY (ene) | Revenue | Crec. | Margen op non-GAAP | SBC % rev | Op income GAAP (aprox) | FCF ajustado | Acciones (fin) |
|---|---|---|---|---|---|---|---|
| 2027E | $1.209M (guía) | 21% | 10,9% | 26% | −$255M | ~$90M | ~350M |
| 2028 | $1.427M | 18% | 13,5% | 22% | −$160M | $186M | ~362M |
| 2029 | $1.655M | 16% | 17% | 20% | −$77M | $273M | ~375M |
| 2030 | $1.887M | 14% | 20% | 18% | +$12M | $368M | ~386M |
| 2031 | $2.113M | 12% | 22,5% | 16% | +$114M | $465M | ~394M |
| 2032 | **$2.346M** | 11% | 25% | 15% | +$213M | $575M | 398,4M + conv. |
FCF acumulado en la ventana de 5 años (4T FY27 + FY28-FY31 + ~85% de FY32) **$1.790M**; recompras **$750M** (el
programa $300M en FY28 + ~$110M/año después) ≈ 17,9M acciones retiradas a ~$42; dilución bruta por SBC **+20%** sobre
346,9M (overhang existente de 43,4M RSU/PSU con ~20% de forfeiture + opciones netas ~6M + grants nuevos ~9M/año a
precios de $34-40). Deuda: la convertible convierte (valor > $31,21): sale de la deuda $1.437,5M y entran ~30,9M
acciones netas del capped call. Sin emisión nueva ni deuda nueva.
Salida **7,3x** ventas (interpolación Tenable↔Zscaler para 11% + 24,5%) → EV $17.126M + caja neta $357M + FCF $1.790M
− recompras $750M + convertible que vuelve al equity $1.437,5M = equity ~$19.961M / 429,3M acciones → **~$46,5/acción**.
Caja neta terminal ~$2.835M (tras la conversión). Cruce GAAP: EBITDA GAAP FY32 ~$281M → el EV implica ~61x EBITDA GAAP
(~27x EBITDA non-GAAP) — un múltiplo de salida NO barato, por eso no lo subo.

**BULL (p=0,20)** — líder en seguridad de IA + consolidación sobre Singularity, margen tipo CrowdStrike:
| FY | Revenue | Crec. | Margen op non-GAAP | FCF ajustado |
|---|---|---|---|---|
| 2028 | $1.463M | 21% | 14% | $219M |
| 2029 | $1.755M | 20% | 19% | $351M |
| 2030 | $2.071M | 18% | 23% | $497M |
| 2031 | $2.403M | 16% | 26% | $649M |
| 2032 | **$2.763M** | 15% | 29% | $829M |
FCF acumulado ventana **$2.430M**; recompras **$900M** (~15,0M acciones a ~$60); dilución SBC **+17%** (precio más alto →
menos acciones por dólar de SBC). Convertible convierte con valor por encima del cap $48,02 → ~37,6M acciones netas.
Salida **13,0x** (≈ Zscaler hoy con 12,8x; el bull suma 15% de crecimiento + 30% de FCF = "45", por encima de Zscaler,
y la interpolación lineal daría ~16-17x, pero no le doy la prima de escasez de CrowdStrike, que es del líder; elijo el
múltiplo observado del par más parecido) → EV $35.919M → **~$91,6/acción**.

**BEAR (p=0,30)** — la tesis FALLA: S queda como proveedor de endpoint de segunda línea; la consolidación de
plataformas (CrowdStrike, Microsoft, Palo Alto) le quita crecimiento y precio:
| FY | Revenue | Crec. | Margen FCF |
|---|---|---|---|
| 2028 | $1.366M | 13% | 6% ($82M) |
| 2029 | $1.503M | 10% | 6% ($90M) |
| 2030 | $1.623M | 8% | 7% ($114M) |
| 2031 | $1.720M | 6% | 7% ($120M) |
| 2032 | **$1.806M** | 5% | 8% ($144M) |
El margen FCF queda bajo porque con la acción abajo el SBC tiene que reemplazarse en parte con sueldo en efectivo (y el
software capitalizado + costo cloud no bajan). FCF acumulado **$525M**; recompras **$300M** (el programa, ~13,6M
acciones a ~$22) y después se frena para preservar caja; dilución SBC **+25%** (más acciones por dólar a precio bajo).
**La convertible NO convierte** (valor < $31,21) → se repaga $1.437,5M con caja en oct-2031 (ver test de liquidez:
alcanza sin emisión). Salida **2,5x** ventas: por debajo del piso real de S (~3,3-3,4x en abr-2026) porque aquel piso
fue con 22% de crecimiento y acá el crecimiento es 5%; por encima de Rapid7 (1,9x con −1%). UNA sola penalidad (no es
cíclica: el bajo múltiplo ES la consecuencia del bajo crecimiento, el margen no está en un valle) → EV $4.515M + caja
neta $357M + FCF $525M − recompras $300M = equity $5.097M / 420,1M acciones → **~$12,1/acción** (≈ el mínimo de
abril-2026). Pérdida permanente −64%.

**Reconciliación métrica obligatoria ↔ escenarios:** la métrica del arquetipo (crecimiento sostenible, rango 8,4%-18%
CAGR de revenue FY27→FY32; punto medio 13,3% → revenue FY32 $2.257M a 7,3x con los flujos base) da **~$44,9/acción**;
el E[V] de los escenarios es **~$45,2** → diferencia −0,7% (dentro de ±20%). Los escenarios no son más optimistas que
la normalización.

**Probabilidades (fundamento):**
- **Bull 0,20** — ancla `gr_sales_20_5y` (~12% sostienen ≥20% de CAGR de ventas 5 años). El bull exige 18,0% de CAGR
  5 años (algo por debajo de ese umbral) + margen FCF 30% + 13x a la vez. Lo subo a 0,20 (< 2x el ancla) porque los dos
  primeros años están parcialmente asegurados: ARR +21% y RPO $2,2B (+69%, 67% en 24 meses). No más: requiere además
  margen y múltiplo, y S crece menos que el líder.
- **Base 0,50** — juicio propio, confianza media: trayectoria por DEBAJO del consenso (16,0% de CAGR a 3 años vs 18,7%
  del consenso) porque billings 9m crecen ~11%, el deferred revenue cae 2% interanual y el net new ARR TTM creció 13%
  ($221M vs $196M); la expansión de margen a 25% sigue lo que ya muestran los pares (márgenes FCF de 24-26%).
- **Bear 0,30** — juicio propio, confianza baja-media (no hay fila de tasa base para "desaceleración a un dígito"): la
  tabla `gr_sales_20_3y` dice que solo ~22% sostiene ≥20% tres años, o sea que la desaceleración es la norma; el bear
  pide más (CAGR 8,4%). Lo sostienen: billings +11%, margen bruto bajando 120 pb, NRR que dejó de publicarse, y que dos
  pares de tamaño similar (Tenable, Rapid7) ya cayeron a 8% y −1%. Lo limita: el RPO récord.

#### 4bis. Retorno — LAS DOS métricas (+ sensibilidad)

- **E[V] = 0,20·$91,6 + 0,50·$46,5 + 0,30·$12,1 = ~$45,2/acción.** E[V]/precio **1,33x** → **CAGR del valor esperado
  ~5,8%/año** a 5 años.
- **Promedio ponderado de los CAGR por escenario: ~2,0%/año** (bull +21,9%, base +6,4%, bear −18,7%). Distribución muy
  asimétrica: el bull triplica, el bear pierde dos tercios.
- **Ambas quedan muy por DEBAJO del hurdle** satélite 15% (y del mínimo absoluto 8%). Pérdida permanente del bear:
  **−64%**.
- **Sensibilidad:** P(bear) −10 pp (0,20/0,60/0,20) → E[V] $48,6, CAGR 7,4%; P(bear) +10 pp → E[V] $41,8, 4,2%. Múltiplo
  base 9,5x (mediana histórica) en vez de 7,3x → base $58,3, E[V] $51,1, **8,5%**. Bear a 3,4x (el piso real de abril)
  → bear $16,0, E[V] $46,4, 6,4%. Base con el crecimiento del consenso (revenue FY32 $2.472M) → base $48,7, E[V] $46,3,
  6,3%. **Ninguna combinación razonable llega a 15%**; la zona depende sobre todo del múltiplo de salida, no del bear.
- Opcionalidad NO modelada: una toma de control (rumores recurrentes, sin oferta). OJO que un cambio de control
  acelera el pasivo ITA (hasta $252,3M) y activa el make-whole de la convertible (hasta 41,6493 acciones por $1.000) →
  parte de la prima se la llevan esos claims.

#### 5. Futuro / invertibilidad

Arquetipo: **grower de software que recién llega a rentabilidad non-GAAP, con SBC alto** (lo trato como compounder en
formación, no establecido). Riesgo remanente: **escala** (¿convierte crecimiento en ganancia para el accionista sin
diluir?). Tracción 4 (revenue recurrente en el mercado de la tesis). Inflexión verificable ≤24 meses: **FY2028 (10-K
~mar-2028) con revenue ≥ ~$1,43B Y margen FCF ajustado ≥ 13% Y crecimiento de acciones básicas < 3%** — la primera vez
que el crecimiento + margen compensaría la dilución. Financiación: autosuficiente operativamente (FCF > 0) + caja
prestada; no necesita capital para llegar. **Test de atraso:** si el bull llega 2 años tarde (en dic-2031 tiene el
revenue de FY2030 del bull, $2.071M, a 12x), el valor/acción ~$63 → ~13%/año; no hay riesgo de financiación en el
atraso (caja + revolver cubren la convertible). Supuesto crítico que tumba la tesis: que el crecimiento de billings
(~11%) sea la señal adelantada correcta y el revenue converja a ella en 2027-28.

#### 6. Riesgos / red flags

- **SBC 27,6% del revenue / owner-FCF −$244M TTM**; las recompras solo compensan la emisión (acciones +3,9% interanual
  con ~$250M recomprados).
- **Billings ~+11% vs revenue +22%; deferred revenue −2% interanual**; NRR ya no se publica en número; margen bruto
  −120 pb. Señales adelantadas de desaceleración (o de cambio a facturación plurianual diferida — no verificado cuál).
- **Liquidez prestada** (convertible $1.437,5M) usada en parte para recompras, capped calls e inversiones en
  privadas ($100M equity + $200M notas Level 3) — asignación de capital fuera del core.
- **Pasivo ITA $160,3M** al 7% + aceleración en cambio de control; compromiso de subcontratación $425,2M.
- **Gobernanza:** salida de la presidenta del Comité de Auditoría (efectiva 1-ene-2027) sin la frase de "no
  desacuerdo" + otra renuncia de director el 3-dic. Brecha informativa, severidad media-baja.
- **Competencia:** S crece menos que CrowdStrike en el mismo mercado; consolidación de plataformas.
- **Brecha informativa de precio:** +10% del 4 al 21-dic sin evento identificado; causa exacta del mínimo de abril
  no verificada contra datos.
- Litigio de valores 2023 desestimado con prejuicio, apelación pendiente (bajo).
- **Datos del pack:** EV sin la convertible ni el ITA (subestimado ~$1,6B); "liquidez" incluye $317,7M de inversiones
  estratégicas ilíquidas; FCF sin software capitalizado; D&A/EBITDA proxy congelados en FY2022; dilución 12m sin serie.

#### 7. COMPROMISOS

- **Escenarios (horizonte 5 años, métrica = revenue FY2032 en USD, múltiplo EV/ventas):**
  - bull: $2.763.000.000 × 13,0 · margen FCF terminal 30% · p=0,20 · FCF acumulado +$2.430M · recompras $900M (~15,0M
    acciones) · dilución SBC +17% · sin emisión ni deuda nueva · convertible convierte · ~$91,6/acción.
    Fundamento: ancla gr_sales_20_5y (~12%), subida a 0,20 porque el bull pide 18% (bajo el umbral de 20%) y ARR +21% /
    RPO $2,2B aseguran parte de los dos primeros años; sin pasar 2x el ancla porque exige además margen y múltiplo.
  - base: $2.346.000.000 × 7,3 · margen FCF terminal 24,5% · p=0,50 · FCF acumulado +$1.790M · recompras $750M (~17,9M
    acciones) · dilución SBC +20% · sin emisión ni deuda nueva · convertible convierte · ~$46,5/acción.
    Fundamento: juicio propio, confianza media — crecimiento por debajo del consenso por billings +11%, deferred
    revenue −2% y net new ARR +13%; margen hacia el de los pares.
  - bear: $1.806.000.000 × 2,5 · margen FCF terminal 8% · p=0,30 · FCF acumulado +$525M · recompras $300M (~13,6M
    acciones) · dilución SBC +25% · la convertible NO convierte y se repaga con caja ($1.437,5M) · ~$12,1/acción.
    Fundamento: juicio propio, confianza baja-media — sin fila de tasa base para el modo de falla; la desaceleración es
    la norma (gr_sales_20_3y ~22%) y lo sostienen billings, margen bruto en baja, NRR no publicado y Tenable/Rapid7.
  - E[V] ~$45,2 · CAGR del valor esperado ~5,8%/año · promedio ponderado de CAGR ~2,0%/año · pérdida bear −64%.
- **Ajustes del balance de hoy (fuera del FCF):** pasivo fiscal ITA — pasivo tipo deuda — $160.300.000 al 2026-10-31 —
  10-Q 3T FY27 nota 10. Ningún otro (la convertible va como instrumento; las estratégicas a libro).
- **Falsador principal (DURO, vara externa, calibrado, NO disparado):** revenue FY2028 (ejercicio que cierra
  2028-01-31) **< $1.380.000.000** (+14%) → el camino base ($1.427M) queda descartado; el bear ($1.366M) lo viola; la
  vara externa es el consenso FY28 $1,43B (Yahoo, 33 analistas) y el crecimiento de Zscaler (~17%). Fecha límite
  2028-03-31 (10-K). Consecuencia: RECORTE_50.
  - secundario (DURO, economía de la tesis): pérdida operativa GAAP FY2028 peor que −$170.000.000 (base −$160M, bear
    ~−$180M) → el apalancamiento operativo no llega al accionista (el SBC se come la mejora). Fecha 2028-03-31. REVISION.
  - secundario (BLANDO, compuesto): ARR crece < 15% interanual **Y** billings (revenue + Δdeferred revenue) crecen < 10%
    en dos trimestres de FY2028 → desaceleración confirmada por las señales adelantadas. Fecha 2027-12-31. REVISION.
- **Clasificación: SATÉLITE** — negocio real con $1,28B de ARR y caja, pero no autofinanciado después del SBC, sin
  ganancia GAAP, con la liquidez tomada prestada y posición #2-#4 en su mercado. Hurdle 15%. (Aun como core, 12%, no llega.)
- **Arquetipo:** compounder (en formación). Métrica obligatoria: **crecimiento sostenible de revenue (CAGR FY27→FY32),
  rango 8,4%-18,0%**, contra un **g exigido de 24,9%** (para 15%/año con salida 7,3x). Revenue terminal al punto medio del
  rango: $2.257M ("mid-cycle" del arquetipo, en revenue).
- **Instrumentos:** convertible senior 0% 2031 — principal $1.437.500.000, precio de conversión ~$31,21 (32,0379 acciones
  por $1.000), 46.054.481 acciones (hasta 59.870.868 con make-whole), capped call con cap $48,02, contabilizada como
  deuda en el balance (el pack no la cuenta), liquidación a elección de la empresa (cash/acciones/combinación), no
  mandatory; condición de conversión: 150% del precio de conversión 20 de 30 días a partir de feb-2027; rescatable desde
  9-oct-2029 si la acción ≥130%. Opciones/RSU van en la dilución SBC (no se inventarían aparte para no duplicar).
- **Factores/drivers:** costo_de_capital (1,0) — equity de larga duración cuyo valor depende del múltiplo de salida (el
  P/S fue de ~3,4x a ~10x en 8 meses). Gasto en ciberseguridad empresarial no comparte driver con el resto del universo.
- **Variant perception:** el consenso proyecta ~18-19% de crecimiento a 3 años y EPS FY28 +40%, y el precio (9,9x ventas
  TTM, 71x P/E non-GAAP FY28) supone además que el múltiplo no comprime. Difiero en: (a) el crecimiento converge más
  rápido hacia lo que muestran los billings (+11%); (b) la dilución por SBC (~20% en 5 años) se come buena parte de la
  expansión de margen; (c) el múltiplo de salida de un grower de 11% con 25% de FCF está en ~7x, no en 10x. Se resuelve
  con el 4T FY27 (mar-2027: billings, deferred revenue, guía FY28) y el revenue FY28 vs $1,38B (mar-2028).
- **Checkpoint 12m:** revenue FY2028 (cierra 2028-01-31) **$1.427.000.000**.
- **Convicción: 0,35** — buen producto y caja, pero el retorno esperado (~5,8%) queda muy por debajo del hurdle, las
  señales adelantadas (billings, NRR, margen bruto) contradicen al consenso, y hay brechas de gobernanza y de precio.
- **Zona esperada: RECORTE** — E[V] $45,2 → compra ~$22,5 (E[V]/1,15⁵) / recorte ~$30,8 (E[V]/1,08⁵); el precio $34,05
  está por encima del umbral de recorte: el precio ya incorpora la recuperación de 2026 y el crecimiento del consenso.

---

## MEMO TGB

### MEMO DE INVERSIÓN — TREKOR METALS (ex Taseko Mines; NYSE American: TGB / TSX: TKO) · deep fiel · 2026-12-22

**Identidad:** el 25-jun-2026 Taseko Mines Limited cambió su nombre legal a **Trekor Metals Limited** (nota 1 de los
estados intermedios 3T26). Mismo emisor (CIK 878518, file 001-31965), mismas acciones. Emisor canadiense que reporta en
**CAD bajo IFRS** con 40-F anual (con XBRL) y 6-K trimestrales (sin XBRL). Todo monto en CAD se indica "C$"; en USD,
"US$". Para la foto de balance uso el FX del pack (0,6959 US$/C$).

**Frescura:** estados financieros intermedios + MD&A del 3T26 (6-K 2026-11-05, accn 0001062993-26-005753, LEÍDOS
completos en sus partes de resultados, flujo, balance, deuda, compromisos y coberturas), comunicado de resultados 3T26
(6-K accn 0001171843-26-007126), comunicado de producción 3T26 (6-K 2026-10-08), 40-F FY2025 (accn
0001062993-26-001708: MD&A, AIF y estados) y la serie anual IFRS de companyfacts. Evidencia central de ≤50 días. El
precio del cobre y los pronósticos de bancos son de prensa de mediados de diciembre 2026.

**Barrido de eventos materiales posteriores al último filing periódico (cito o descarto cada uno):**
- **6-K 2026-11-05 (accn 0001062993-26-005753) — estados 3T26 + MD&A:** CENTRAL. Fuente de balance, deuda, flujo y
  compromisos de este memo.
- **6-K 2026-11-05 (accn 0001171843-26-007126) — comunicado 3T26:** CENTRAL. Adj. EBITDA 3T C$164,2M, OCF C$122,1M,
  revenue C$342,2M; guía Gibraltar 2026 subida a 115-120 Mlb; Florence 2026 25-28 Mlb, nameplate "early 2027",
  wellfield ~3 meses atrasado; coberturas con puts US$5,00/lb para 45 Mlb del 1S27.
- **Revolver (informado en el MD&A 3T26):** en oct-2026 se extendió a oct-2029 y se amplió a US$130M (+US$50M de
  acordeón no comprometido). Material para el test de liquidez; incorporado.
- **6-K 2026-11-02 y 6-K 2026-07-30:** solo anuncian la fecha de publicación de resultados 3T y 2T. Descartados (sin
  contenido económico).
- **6-K 2026-10-08 — producción 3T26:** 41 Mlb consolidadas (Gibraltar 34, Florence 7); inicio formal de producción
  comercial en Florence (evento con el Administrador de la EPA). Citado; ya contenido en el 3T.
- **6-K 2026-08-19 — Aley (niobio):** actualización técnica + contratación de un director. Opcionalidad sin camino
  financiado ni fecha; **no le asigno valor en los escenarios** (solo dentro de la prima de opcionalidad, ver §3).
- **6-K 2026-08-06 (estados 2T26) y 6-K 2026-08-05 (comunicado 2T26):** superados por el 3T26. Del 2T retengo que el
  collar con techo US$5,40/lb venció en junio (desde el 3T la compañía captura el precio pleno). Descartados como fuente
  de saldos.
- **Emisiones / recompras / M&A:** ninguna emisión en 2026 (las acciones pasaron de 361,1M a 366,8M solo por ejercicio de
  opciones/planes). La última emisión relevante fue el bought deal de **oct-2025: 42,7M acciones a US$4,05 (US$172,8M
  brutos)**. Harmony (oro) volvió a Trekor en ago-2026 con nueva opción a JDS: inmaterial.

---

#### 1. Negocio y posición

Productor de cobre (con molibdeno y plata como subproductos) con **dos activos operativos 100% propios**:
**Gibraltar** (BC, Canadá; open pit de baja ley ~0,25% Cu, concentrado; reservas probadas+probables de 587 Mt al
0,25% → **≥19 años de vida**, producción media de vida ~130 Mlb/año según el AIF FY2025) y **Florence Copper** (Arizona,
EE.UU.; **recuperación in-situ (ISR) que produce cátodo LME grado A**, capacidad **85 Mlb/año** por 22 años, en ramp-up:
7,0 Mlb en el 3T26, guía 2026 25-28 Mlb, nameplate "early 2027"). Pipeline: **Yellowhead** (BC; 25 años, 178 Mlb/año a C1
US$1,90/lb; NPV8 después de impuestos C$2,0B y capex inicial C$2,0B al cobre US$4,25/lb; en evaluación ambiental),
New Prosperity (77,5% de los derechos pero comprometida a NO ser operadora), Aley (niobio), Harmony (oro).

**Modelo y captura de valor.** Es un tomador de precio: gana el diferencial entre el precio del cobre y su costo de caja
(C1). No hay cuello que capture: el cobre es commodity y Trekor es un productor chico (~200 Mlb/año a nameplate vs. ~50
mil millones de lb de oferta global). La ventaja relativa viene de **(a) la curva de costos**: Gibraltar es un activo de
costo medio-alto (C1 FY2025 US$2,66/lb; 3T26 US$2,72/lb con diésel caro), y **Florence es, en teoría, de primer cuartil**
(C1 de vida US$1,11/lb en el informe técnico de 2023, con precios de ácido y mano de obra de entonces) pero **hoy corre a
C1 US$3,54/lb** (3T26) porque opera a ~1/3 de capacidad con costos fijos; **(b) jurisdicción** (Canadá/EE.UU.) y la
producción de **cátodo en EE.UU.** (sin fundición; la EPA presentó a Florence como la primera fuente nueva de cobre de
EE.UU. en casi dos décadas); **(c) vida larga** (19 y 22 años). El diferencial de la tesis depende casi todo del
**SECTOR (precio del cobre)** y, en segundo término, de la EJECUCIÓN de Florence (llegar a 85 Mlb a C1 ~US$2,0).

**Respuesta de la oferta.** El ICSG (oct-2026) proyecta producción refinada +3,4% en 2027 contra uso +2,5%, ampliando el
superávit refinado de 104 kt (2026) a **368 kt (2027)**; Kamoa-Kakula y Grasberg en recuperación, más capacidad de
procesamiento y chatarra. La oferta de mina sigue siendo lenta (años), pero el balance de corto plazo ya no es de déficit.

**Qué paga el mercado sobre normalizado.** Comparables directos del mismo cuello: **Hudbay (HBM)** ~4,5x EV/EBITDA 2027E
(MarketScreener) y ~5,9x (Value Research, sep-2026); **Ero Copper (ERO)** ~7,0x (sep-2026). Fuentes agregadoras con
fechas inconsistentes: **vigencia no comprobada**. El rango de referencia para un productor mediano de cobre apalancado
es ~5-7x EBITDA de mitad de ciclo. HBM y ERO comparten el MISMO motor (precio del cobre); no hay razón para un ciclo
distinto — la diferencia es de calidad de activo (ERO crece en Brasil con más ley; HBM es más diversificado y más
grande) y de balance (Trekor tiene calificación B3).

**Contrafáctico (¿cómo decepciona el sector que todos aman?).** El cobre cayó **>20% desde su récord de US$14.694/t en
septiembre** a US$11.546,50/t el 15-dic-2026 (LME 3 meses; mínimo de un año), con la venta de acciones tecnológicas
(posicionamiento ligado a IA), un Fed que endurece y el dólar en máximos desde abr-2025. El stockbuilding en EE.UU. por
aranceles puede devolverse al resto del mundo (Goldman lo cita como riesgo a su propio pronóstico). Un productor de costo
medio con deuda es la forma más apalancada de perder si el cobre vuelve a la curva de costo incentivo.

**Reinversión.** Recorrido real: completar el wellfield de Florence (capex de expansión ya en su tramo final: 9m26
US$65M de wellfield) y, después, Yellowhead (C$2,0B, no financiado; elegible a un crédito fiscal federal del 30%,
~C$540M). La compañía declara que el exceso de caja post-ramp va a **repago de deuda** antes que a recompras.

#### 2. Funding y calidad financiera (POR FLUJO, con disponibilidad real)

**Historia reciente: el crecimiento se financió con equity, deuda y venta de activos, no con caja propia.**
- **FY2025:** OCF C$219,6M − capex Gibraltar C$149,9M − capex Florence C$269,5M = **FCF ≈ −C$199,8M (≈ −US$139M)**.
  Cubierto con **C$258,6M de emisiones netas** (bought deal oct-2025 de 42,7M acciones a US$4,05 + ATM), **C$71,8M** de la
  Provincia de BC por el acuerdo de New Prosperity y el revolver. **El pack dice FCF FY2025 = +US$152,8M con capex 0:
  ES UN ERROR** (toma el OCF como FCF); el fcf_yield 6,86% del pack no vale.
- **9m 2026 (por primera vez FCF positivo):** OCF C$399,4M − capex Gibraltar C$123,1M (incluye C$53,2M de stripping
  capitalizado) − capex Florence C$112,2M − otros proyectos C$19,1M (Yellowhead) = **FCF ≈ C$145,0M**; menos C$44,0M de
  liquidación de collars vencidos = **C$101,0M** después de coberturas. 3T26 solo: OCF C$122,1M − capex C$56,4M − otros
  C$12,6M − collars C$12,0M = ~C$41M. Uso: intereses C$35,4M, equipos C$30,3M, Cariboo C$22,5M.
- **Liquidez REALMENTE disponible (30-sep-2026):** caja C$214,2M + revolver **sin usar** (US$110M; ampliado a US$130M y
  extendido a oct-2029 en oct-2026) = **C$370,3M**. El ATM de 2023 se completó en el 1T25: **no hay ATM disponible**; una
  emisión nueva requeriría prospecto. El revolver tiene **covenants financieros** (deuda senior/EBITDA máximo, cobertura
  de intereses mínima, patrimonio tangible mínimo y liquidez mínima; niveles NO verificados) → en un valle el revolver
  puede NO estar disponible justo cuando hace falta.
- **Deuda:** **notas senior garantizadas US$500M al 8,25%, vencen el 1-may-2030** (sin covenants financieros; garantizadas
  por las acciones de Gibraltar Mines, Curis, Florence Holdings y Cariboo; ranquean detrás del revolver), Moody's **B3**.
  Financiamientos de equipos C$55,2M (incl. leasing; tasas 7,2-9,4%). Interés anual de las notas ~US$41M.
- **Pasivos que NO están en la deuda del pack (lectura del balance 30-sep-2026):**
  - **Cariboo consideration payable C$98,9M** (pagos mínimos y contingentes a Sojitz/Dowa/Furukawa por la compra del 25%
    de Gibraltar; cronograma sin descontar C$25,3M 2027, C$25,3M 2028, C$15,3M 2029, C$15,3M 2030, C$48,5M después).
    Es **deuda en sustancia** → lo declaro como ajuste del balance (ver COMPROMISOS) y NO lo resto del FCF futuro.
  - **Florence royalty obligation C$124,1M** (regalía bruta 2,05% de Florence a Taurus, de por vida) y **Florence copper
    stream C$112,5M** (Mitsui recibe 2,67% del cobre de Florence pagando 25% del LME): los trato como **costo operativo**
    (los resto del EBITDA de Florence, ~4% de su revenue); sumarlos a la deuda contaría dos veces.
  - **Deferred revenue C$85,6M** (stream de plata de Gibraltar con OR Royalties): ya está en el crédito de subproducto.
  - **Provisión de rehabilitación C$161,4M**: de largo plazo (al cierre de la mina, 2045+), no la ajusto.
- **Opción de Mitsui:** puede invertir **US$50M por el 10% de Florence** hasta el **15-oct-2028**. Si Florence funciona,
  la ejerce (a nameplate, 10% de Florence vale ~US$120-130M a 5,5x) → cesión neta de ~US$75M de valor (~US$0,20/acción).
  La modelo en base y bull (−10% del EBITDA de Florence desde 2029 + entrada de US$50M en 2028); no en el bear.

**Test de atraso (cuantificado, con covenants).** Si Florence llega a nameplate en 2029 en vez de 2027, se pierden ~US$200M
de EBITDA acumulado (~US$150M de FCF ≈ US$0,40/acción): la liquidez (C$370M) lo absorbe sin emisión. **El riesgo real es la
COINCIDENCIA del atraso con un valle de cobre y la PARED DE REFINANCIACIÓN** (revolver oct-2029, notas may-2030, justo al
cierre del horizonte): con EBITDA ~US$140M y deuda neta ~US$430M (~3,1x), el covenant de deuda senior/EBITDA del revolver
probablemente se tensa y refinanciar US$500M de B3 exige cupón mayor y/o equity. Capacidad TEÓRICA de cobertura, no
supervivencia garantizada.

#### 3. Valuación que exige el precio

- **Precio US$6,07; −38,2% desde el máximo de 52s (US$9,82)**; mínimo 52s US$5,14. Market cap US$2.226M (366,8M acciones).
- **EV corregido = US$2.226M + deuda US$525,6M − caja US$150,1M + Cariboo US$68,8M = US$2.671M.**
- **Múltiplos:** Adj. EBITDA TTM (4T25+1T26+2T26+3T26) = C$116,5+93,5+125,1+164,2 = **C$499,3M ≈ US$347,5M → EV/EBITDA
  TTM 7,7x**. NTM (mi base 2027, US$446M) **6,0x**; a cobre spot (US$5,24/lb) ~US$486M → **5,5x**. EV/ventas TTM 3,3x
  (revenue TTM US$803M, que coincide con el pack). **P/E:** adj. net income TTM C$164,1M (≈US$114M) → **~19,5x**; GAAP TTM
  C$77,1M → ~41x; P/E NTM de mi base ~12-13x.
- **Movimiento de precio >30% en 6 meses:** la caída de US$9,82 a US$6,07 coincide con la caída del cobre >20% desde el
  récord de septiembre, la venta tecnológica/IA y el endurecimiento del Fed (beta ~2,6). **La fecha exacta del máximo no
  la verifiqué**: la atribución al cobre es una hipótesis consistente, no probada contra el precio diario.
- **Qué exige el precio:** para rendir **15%/año a 3 años** hace falta ~US$9,23 a fines de 2029 → equity ~US$3.490M con
  ~378M acciones; con el FCF del base, EV terminal ~US$3.390M → a 6,5x, **EBITDA atribuible ~US$505-520M en 2029** ≈
  **cobre sostenido ~US$5,05/lb (~US$11.100/t)** con Florence a 85 Mlb y Gibraltar a 125 Mlb. Es decir: **el precio pide
  ~el cobre spot de hoy sostenido tres años + Florence en nameplate**. No es absurdo, pero no deja colchón para el ciclo.

#### 4. Escenarios — tablas por año × escenario (EBITDA atribuible en US$; horizonte FY2029, 3 años; EV/EBITDA)

Construcción del EBITDA: Σ libras × (precio − C1) − corporativo/otros (~US$20M) − costos financieros de Florence ligados
al revenue (regalía Taurus 2,05% + pérdida del stream de Mitsui ≈ 4% del revenue de Florence). Calibración: con el 3T26
real (37,3 Mlb vendidas a US$6,40, C1 2,72/3,54) esta fórmula da ~US$118M vs. Adj. EBITDA reportado C$164,2M ≈ US$117M.
A US$5,50/lb y nameplate da ~US$650M (≈C$930M), en línea con el EBITDA pro-forma ~C$900M a US$5,50 que circula de la
presentación corporativa (resumen de Quartr, no verificado en el documento).
Capex sostenido: Gibraltar ~US$110M/año (incluye stripping; 2026 anualiza C$165M), Florence wellfield ~US$45M/año,
Yellowhead/otros (evaluación ambiental) ~US$30M/año. Intereses ~US$44M. Impuestos en caja crecientes (pools de stripping
diferidos). Acciones: 366,8M + SBC/opciones ~1%/año.

**BASE (p=0,50)** — cobre US$5,00 (2027) → US$4,85 → **US$4,75/lb (2029)**; Florence a nameplate en 2028; Gibraltar
115→125 Mlb; C1 Gibraltar ~US$2,60-2,65, Florence ~US$1,85-2,00 (ácido caro):
| FY | Cu US$/lb | Gibraltar Mlb | Florence Mlb | EBITDA | Capex+YH | Int. | Impuestos/WC/otros | FCF | Deuda neta (incl. Cariboo) | Acciones |
|----|----|----|----|----|----|----|----|----|----|----|
| 2027 | 5,00 | 115 | 70 | US$446M | 185 | 44 | 65 | +US$152M | US$292M | 370,4M |
| 2028 | 4,85 | 120 | 82 | US$480M | 185 | 44 | 70 | +US$181M (+US$50M Mitsui) | US$61M | 374,1M |
| 2029 | 4,75 | 125 | 85 | **US$456M** (atrib.; consolidado 479) | 185 | 44 | 75 + 18 minoritario | +US$157M | **−US$96M (caja neta)** | 377,8M |

FCF acumulado US$490M + US$50M de Mitsui = **US$540M**. Sin emisiones, sin recompras. Salida **6,5x** (6,0x operativo +
~0,5x ≈ US$230M por la opción Yellowhead/Aley, ~15% del NPV8 publicado de Yellowhead, descontado por EA no concluida y
C$2,0B de capex sin financiar) → EV US$2.958M + caja neta US$96M = equity US$3.053M / 377,8M → **~US$8,08/acción**.

**BULL (p=0,20)** — cobre **US$6,00/lb** sostenido (debajo del pronóstico 2027 de Goldman de US$15.400/t ≈ US$6,99/lb; cerca
del Banco Mundial US$13.000/t ≈ US$5,90), Gibraltar 128-130 Mlb, Florence 85 Mlb a C1 ~US$2,00 (regalías más altas):
| FY | Cu | EBITDA | FCF |
|----|----|----|----|
| 2027 | 5,75 | US$600M | +US$256M |
| 2028 | 6,00 | US$722M | +US$353M (+US$50M Mitsui) |
| 2029 | 6,00 | **US$695M** (atrib.) | +US$229M (incluye ~US$100M de obras tempranas de Yellowhead) |

FCF acumulado **~US$880M**; caja neta terminal ~US$436M. Salida **6,5x** (no subo el múltiplo: en el pico el mercado paga
menos por EBITDA de precio alto) → EV US$4.518M + 436 = US$4.953M / 377,8M → **~US$13,11/acción**.

**BEAR (p=0,30)** — "la tesis falla": cobre **US$4,50 → US$4,00 → US$3,75/lb** (por debajo del promedio de 2023) y
Florence se queda en **60 Mlb (~70% de nameplate)** a C1 ~US$2,50-2,65 (ácido caro, caída de ley de PLS); Gibraltar 110 Mlb
a C1 ~US$2,85 (diésel, menos stripping). Margen por libra de Gibraltar ~US$0,90, equivalente al de los peores años de la
serie (2019: Cu ~US$2,72 con costos de entonces):
| FY | Cu | Gibraltar | Florence | EBITDA | FCF |
|----|----|----|----|----|----|
| 2027 | 4,50 | 112 | 60 | US$281M | +US$59M (incluye ~US$22M de los puts a US$5,00 del 1S27) |
| 2028 | 4,00 | 110 | 60 | US$197M | −US$4M |
| 2029 | 3,75 | 110 | 60 | **US$140M** | −US$45M |

FCF acumulado **~+US$10M**; refinanciación de la pared 2029-30 con **US$100M de equity a ~US$2,00 (50M acciones)**; deuda neta
terminal ~US$334M; acciones ~427,8M. **UNA sola penalidad:** EBITDA de valle con múltiplo normalizado **7,0x** (en los valles
el mercado capitaliza EBITDA deprimido a múltiplos altos) → EV US$980M − 334 = US$646M / 427,8M → **~US$1,51/acción (−75%)**.
**Contraste con la peor valuación real:** el EV del bear equivale a ~1,45x ventas del bear (~US$670M). En los valles reales
el mercado pagó ~1,8-1,9x EV/ventas TTM (jul-2022: TGB mínimo ~US$0,89, ~286M acciones, deuda neta ~US$345M, ventas TTM
~US$310M) y ~1,6x en 2020 — **aproximaciones NO verificadas fecha a fecha** (precio del mínimo de un agregador; ventas y deuda
de la serie anual). El bear queda algo por DEBAJO del peor valle observado, coherente con que acá además falla Florence y
hay dilución; si le pusiera el piso de 1,8x ventas, el bear subiría a ~US$2,0.

**Reconciliación métrica obligatoria ↔ escenarios.** Mid-cycle EBITDA atribuible **US$456M** (= base 2029, cobre US$4,75) ×
6,5x → valor terminal ~US$8,08 (con la deuda de hoy y sin FCF: ~US$6,87). El E[V] es **US$7,12 (−12% vs. el valor de mitad
de ciclo terminal)**: dentro de ±20%; la diferencia es la cola bear apalancada. **Ese mid-cycle supera el récord histórico
(EBITDA proxy récord FY2021 C$196,8M ≈ US$137M; promedio 8 años C$129,5M ≈ US$90M; Adj. EBITDA FY2024 C$224,0M y FY2025
C$230,4M) y lo justifico con cambios ESTRUCTURALES, no con normalización:** puente desde el récord US$137M (Gibraltar al 75%
en 2021): +~US$65M por precio de referencia US$4,75 vs. ~US$4,23 de 2021 y algo más de volumen, neto de la inflación de C1
(~US$1,9 → ~US$2,6) → Gibraltar al 75% ≈ US$202M; **+US$67M por pasar de 75% a 100% de Gibraltar** (compras de Cariboo 2023-24);
**+US$207M por Florence** (capacidad nueva de 85 Mlb, neto del 10% de Mitsui y de regalías); −US$20M corporativo. Sin
Florence a nameplate el mid-cycle sería ~US$250M. La serie de márgenes del pack (op. income IFRS) está contaminada por
cambios de valor razonable de derivados/streams y por el perímetro 75→87,5→100%: no es homogénea.

#### 4bis. Retorno — LAS DOS métricas (+ sensibilidad)

- **E[V] = 0,20·13,11 + 0,50·8,08 + 0,30·1,51 = ~US$7,12/acción.** E[V]/precio **1,17x** → **CAGR del valor esperado
  ~5,4%/año** a 3 años.
- **Promedio ponderado de los CAGR por escenario: ~−0,3%/año** (bull +29,3%, base +10,0%, bear −37,1%).
- **Ambas por debajo del hurdle de satélite (15%)**. Pérdida permanente del bear: **−75%**.
- **Sensibilidad:** cobre terminal del base +US$0,50/lb (US$5,25 ≈ spot) → base ~US$10,3 (+19%/año) y E[V] ~US$8,25
  (CAGR ~10,8%); P(bear) −10pp (a base) → E[V] US$7,77 (8,6%/año); P(bear) +10pp → US$6,46 (2,1%/año); EBITDA bear
  US$200M → E[V] US$7,41 (6,9%); múltiplo base 5,5x / 7,5x → E[V] US$6,51 (2,4%) / US$7,72 (8,3%). **Ninguna variación
  razonable de un solo supuesto lleva el E[V] al hurdle** (haría falta E[V] ≥ US$9,23): el retorno depende de que el cobre
  se quede en ~spot o más Y de que la cola bear sea chica.

#### 5. Futuro / invertibilidad

**Arquetipo:** cíclica (productor de commodity apalancado) con un activo nuevo en ramp-up. Riesgo remanente: **escala**
(Florence a nameplate a costo razonable), no científico ni comercial (ya vende cátodo; el SX/EW operó días a capacidad de
diseño). **Inflexión ≤24m:** Florence a ~7 Mlb/mes en el 1S27 (+~US$150-200M/año de EBITDA a US$5/lb vs. el ritmo de 2026)
y la guía 2027 con el 4T26 (~19-feb-2027). **Financiación:** el ramp-up está pagado (capex de expansión en su tramo final,
FCF positivo en 2026, liquidez C$370M). **Evidencia de terceros:** 141 pozos, flujo ~5.100 gpm a fines del 3T (+40% vs 2T),
offtake de Mitsui por el 81% del cátodo, evento de producción comercial con la EPA. **Supuesto crítico no verificado:**
que Florence a nameplate tenga C1 ≤ ~US$2,0/lb (vs. US$1,11 del informe 2023 y US$3,54 hoy a 1/3 de capacidad, con ácido
2027 más caro) **y** que el cobre se sostenga ≥ ~US$4,75. **Test de atraso:** ver §2 — el atraso solo no mata; combinado con
valle de cobre y la pared 2029-30 lleva a dilución. Capital posterior: Yellowhead C$2,0B (fuera del horizonte; JV/stream/
equity probables). Dependencia política: permisos de Florence ya emitidos (UIC de la EPA, APP de Arizona); Yellowhead
depende de la EA de BC/Canadá y del proceso de consentimiento Simpcw (DRIPA); aranceles de EE.UU. al cobre.

#### 6. Riesgos / red flags

- **Apalancamiento + pared de refinanciación al cierre del horizonte** (revolver oct-2029; notas US$500M may-2030; B3).
- **Beta al cobre extrema** (cada US$0,50/lb ≈ US$2,3/acción en el base) y el cobre está en mínimo de un año con
  momentum negativo (superávit ICSG 2027, Fed, dólar).
- **Florence**: ISR greenfield de escala comercial, primero en su tipo; wellfield 3 meses atrasado; ley de PLS bajando
  (1,6 → 1,5 g/L); ácido 2027 sin contrato y más caro.
- **Inflación de costos en Gibraltar** (diésel +~US$0,20/lb por el conflicto en Medio Oriente; explosivos); contrato
  sindical de Gibraltar vence en **mayo-2027**; leyes más bajas al volver a los bancos superiores del pit Connector.
- **Dilución histórica**: +42,7M acciones (+13%) en oct-2025 a US$4,05; el crecimiento se pagó con equity.
- **Opción de Mitsui** sobre el 10% de Florence a US$50M (barata si Florence funciona).
- **Pasivos fuera de la deuda del pack**: Cariboo C$98,9M (ajustado), regalía/stream de Florence C$236,6M (en el EBITDA),
  rehabilitación C$161,4M.
- **Brechas:** fecha del máximo de 52s no verificada; consenso de EBITDA 2027 no conseguido (solo price targets de
  agregadores, C$12-14, no verificados); niveles de covenants del revolver no publicados; múltiplos de comparables de
  agregadores con fechas inconsistentes.
- **Datos del pack con errores** (ver COMPROMISOS): FCF y fcf_yield, dilución 12m, etiquetas de procedencia.

#### 7. COMPROMISOS

- **Escenarios (FY2029, EBITDA atribuible US$, EV/EBITDA, horizonte 3 años para los tres):**
  - **bull:** US$695.000.000 × 6,5 · **p=0,20** · FCF acumulado +US$880M (incluye US$50M de Mitsui y ~US$100M de obras de
    Yellowhead) · sin emisión · sin deuda nueva · SBC ~3% acumulado · ~US$13,11/acción. Fundamento de p: juicio propio,
    confianza baja — exige cobre ≥US$6,00/lb sostenido (dentro del rango de pronósticos 2027 de los bancos, US$11.750-15.400/t,
    pero con el ICSG proyectando superávit de 368 kt en 2027 y JPM recortando a US$11.750) Y Florence a nameplate a C1 ~US$2,0;
    sin tasa base aplicable (sin_muestra).
  - **base:** US$456.000.000 × 6,5 · **p=0,50** · FCF acumulado +US$540M (incluye US$50M de Mitsui) · sin emisión · caja neta
    terminal ~US$96M · SBC ~3% · ~US$8,08/acción. Fundamento de p: juicio propio — cobre US$4,75-5,00 (entre el superávit ICSG
    y el pronóstico más bajo de bancos, JPM US$5,33/lb) con Florence a nameplate en 2028 es el camino central; concentra la
    masa de resultados entre US$4,50 y US$5,50/lb.
  - **bear:** US$140.000.000 × 7,0 · **p=0,30** · FCF acumulado ~+US$10M · **emisión US$100M a ~US$2,00 (50M acciones)** para la
    refinanciación 2029-30 · deuda neta terminal ~US$334M · ~US$1,51/acción. Fundamento de p: juicio propio, confianza baja-media
    — episodios de caída del cobre ≥25% en ventanas de 3 años (2008, 2011-15, 2018-20, 2022; sin muestra formal) + riesgo de que
    un ISR greenfield primero en su tipo no llegue al 70% de nameplate (referencia laxa: mega_proc_minerales ~15% en tiempo y
    presupuesto) + la pared de refinanciación B3 en 2029-30; los modos de falla no son independientes.
- **Retorno:** E[V] ~US$7,12 vs precio US$6,07 (1,17x) → **CAGR del valor esperado ~5,4%/año**; promedio ponderado de CAGR
  ~−0,3%/año. Hurdle satélite 15% → **NO lo alcanza**. Zona implícita: compra ≤ ~US$4,68; recorte ~US$5,65; precio por encima.
- **Ajustes del balance de hoy (fuera del FCF):**
  - Cariboo consideration payable: pasivo tipo deuda, US$68.800.000 (C$98,9M al FX 0,6959) al 2026-09-30, estados intermedios
    3T26 (6-K accn 0001062993-26-005753, balance y nota 13).
  - Ninguno más: la regalía de Florence (C$124,1M), el stream de Mitsui (C$112,5M) y el stream de plata (C$85,6M) se tratan
    dentro del EBITDA; la provisión de rehabilitación (C$161,4M) es de largo plazo.
- **Falsador principal (DURO, vara económica externa, calibrado, NO disparado):** **revenue FY2027 (XBRL `revenue` del 40-F
  FY2027, convertido a USD) < US$830M** → el camino base (necesita ~US$970M: ~185 Mlb a ~US$5,00 + molibdeno) queda
  descartado y el valor converge al bear (~US$810M a US$4,50/lb y Florence en 60 Mlb). Hoy no aplica (FY2027 no reportado;
  TTM US$803M sin Florence a capacidad). Límite **2028-03-31**. Consecuencia: RECORTE_50 (despierta al PM). Ojo: el umbral
  en USD depende del FX CAD/USD del día de la medición.
  - secundario (BLANDO, compuesto): producción de Florence < 15 Mlb en el 2T27 **O** C1 de Florence > US$2,50/lb en dos
    trimestres consecutivos de 2027 → la ejecución que sostiene el mid-cycle falla. Límite 2027-11-15. REVISION.
  - secundario (BLANDO, económico): LME cobre promedio 2027 < US$4,50/lb (~US$9.900/t) → el base queda descartado por precio.
    Límite 2028-01-31. REVISION.
- **Clasificación: SATÉLITE** — negocio operativo real con revenue recurrente y ramp financiado, pero cíclico, apalancado (B3)
  y con un activo en riesgo de escala; no es especulativa ni core. Hurdle 15%.
- **Arquetipo:** cíclica. **Métrica obligatoria: EV/EBITDA de mitad de ciclo, rango 5,5x-6,5x**, sobre EBITDA mid-cycle
  atribuible US$456M (cobre US$4,75; rango US$420-456M) → valor de mitad de ciclo **~US$6,1-8,1/acción**.
- **Instrumentos:** notas senior garantizadas US$500M 8,25% vto. 1-may-2030 (term_debt, ya en la deuda del pack). Sin
  convertibles ni warrants. Opciones 5.877.946. Opción de Mitsui sobre el 10% de Florence (a nivel subsidiaria, no
  acciones de Trekor).
- **Factores/drivers:** precio del cobre (primario); posicionamiento/demanda ligada al capex de IA/datacenters (el cobre
  cayó junto con la venta tecnológica); costo de capital (B3, refinanciación 2029-30). Correlaciona con HBM/ERO/TECK (mismo
  cuello) y con cualquier nombre de cobre o de capex de IA de la cartera.
- **Variant perception:** el sell-side y los bancos son más alcistas (cobre 2027 US$11.750-15.400/t; price targets C$12-14
  según agregadores, no verificados). El precio de hoy (US$6,07, ~5,5x EBITDA NTM a cobre spot) descuenta aproximadamente
  cobre ~spot + Florence a nameplate. **NO difiero en Florence** (el ramp avanza: flujos por encima de lo esperado, SX/EW a
  capacidad). **Difiero en el precio de referencia del cobre** (uso US$4,75-5,00, por debajo de todos los bancos, por el
  superávit ICSG 2027, el recorte de JPM y la devolución del stockbuilding arancelario en EE.UU.) y en la **gordura de la cola
  bear** (apalancamiento B3 + pared de refinanciación 2029-30 → dilución en el valle). Se resuelve con: LME promedio 1S27,
  producción y C1 de Florence en 1T-2T27, guía 2027 (feb-2027) y el contrato de ácido. Cuándo: feb-2027 a ago-2027.
- **Checkpoint 12m:** revenue FY2027 ~US$970M (cierre 2027-12-31), misma base que el escenario base.
- **Convicción: 0,35** — negocio real con un activo nuevo bien encaminado, pero el retorno esperado (~5%) depende del precio
  del cobre y no compensa una cola bear de −75% con la deuda actual.
- **Problemas de DATOS del pack:** (1) `fcf` = OCF con capex 0 (FCF FY2025 real ≈ −C$199,8M); `fcf_yield` 6,86% inválido.
  (2) `dilucion_12m_pct` = 0% mide 2025-12-31→2026-03-31; la dilución vs. un año antes es ~+15,8% (promedio ponderado 3T25 316,8M → 366,8M
  hoy, por el bought deal de oct-2025 de 42,7M acciones). (3) `long_term_debt`/`liquidez` dicen "sin verificación XBRL (ticker extranjero sin SEC)": falso — TGB
  presenta 40-F con XBRL; además los montos coinciden con el 30-sep-2026, no con el known_at 2025-12-31. (4) La deuda omite
  Cariboo (C$98,9M). (5) `operating_income_loss`/`margenes_historia_fy` (IFRS "income before financing costs") incluyen
  cambios de valor razonable de derivados y streams: FY2025 C$19,9M vs Adj. EBITDA C$230,4M — no sirve para normalizar.
  (6) El pack lo llama "Taseko Mines": hoy es Trekor Metals.

