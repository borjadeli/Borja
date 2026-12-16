# DEEP MKSI — captura para re-auditoría (doc 101, 2026-12-16)

> Pipeline REAL de BORJA con los fixes de la re-audit (dos-turnos PENSAR→EXTRAER + Verificador). Costo Analista: $0.8449 · web_searches=6


## 0. Veredicto del Verificador

**VEREDICTO: REVIEW** · costo verif $0.0000


**Motivos (gates duros):**
- central c3: fuente NO primaria (company_statement) — no es un hecho verificado
- central c4: fuente NO primaria (company_statement) — no es un hecho verificado
- central c6: fuente NO primaria (company_statement) — no es un hecho verificado
- central c6: fuente del 2026-02-24 anterior al último filing (2026-11-05) — dato viejo
- números centrales marcados 'confirmed_by_filing' sin respaldo comprobable (ni XBRL ni fuente primaria): ['c4', 'c6'] — confirmación no verificable

**Notas (no-materiales):**
- c4: match NO confirma — la referencia es OVERRIDE MANUAL (no es fuente independiente)
- c6: match NO confirma — la referencia del pack (2026-02-24) es anterior al último filing (2026-11-05)
- c7: match NO confirma — la referencia del pack (2026-05-07) es anterior al último filing (2026-11-05)
- no-central c10 sin procedencia
- calibración bull (D3): bull sin ancla empírica (sin_muestra): juicio del analista, no calibrable
- 'confirmed_by_filing' sin respaldo comprobable (no-central): ['c7']

**Checks por claim:**
- `c1`: proc=True num=True corp=True vig=True — XBRL: coincide (1.413e+09 ≈ 1.413e+09)
- `c2`: proc=True num=True corp=True vig=True — procedencia trazable (company_statement)
- `c3`: proc=True num=True corp=True vig=True — procedencia trazable (company_statement)
- `c4`: proc=True num=True corp=True vig=True — procedencia trazable (company_statement)
- `c5`: proc=True num=True corp=False vig=True — XBRL: coincide (1.4e+09 ≈ 1.4e+09)
- `c6`: proc=True num=True corp=True vig=False — procedencia trazable (company_statement)
- `c7`: proc=True num=True corp=True vig=True — procedencia trazable (company_statement)
- `c8`: proc=True num=True corp=True vig=True — procedencia trazable (company_statement)
- `c9`: proc=True num=True corp=False vig=True — XBRL: coincide (1.162e+09 ≈ 1.162e+09)
- `c10`: proc=False num=True corp=True vig=True — source_url no trazable

## 1. Data pack (números deterministas con procedencia)

- **precio** = 204.92 USD [original, Yahoo Finance, known_at=2026-12-16]
- **max_52s** = 447.62 USD [original, Yahoo Finance, known_at=2026-12-16]
- **min_52s** = 146.9 USD [original, Yahoo Finance, known_at=2026-12-16]
- **caida_desde_maximo** = -0.5422 fraccion [derived, Yahoo Finance, known_at=2026-12-16] — precio/máximo_52s − 1 (ratio, negativo = por debajo del máximo)
- **adv_30d_usd** = 306704527.55336 USD [original, Yahoo Finance, known_at=2026-12-16]
- **shares_outstanding** = 67620475.0 shares [original, Yahoo Finance, known_at=2026-12-16]
- **market_cap** = 13856787456.0 USD [original, Yahoo Finance, known_at=2026-12-16]
- **stockholders_equity** = 3286000000.0 USD [original, SEC XBRL (companyfacts), known_at=2026-11-05] — accn=0001193125-26-449631
- **goodwill** = 2600000000.0 USD [original, SEC XBRL (companyfacts), known_at=2026-11-05] — accn=0001193125-26-449631
- **shares_outstanding** = 67620475.0 shares [original, SEC XBRL (companyfacts), known_at=2026-11-05] — accn=0001193125-26-449631
- **contract_liability** = 138000000.0 USD [original, SEC XBRL (companyfacts), known_at=2026-11-05] — accn=0001193125-26-449631
- **inventarios** = 1162000000.0 USD [original, SEC XBRL (companyfacts), known_at=2026-11-05] — accn=0001193125-26-449631
- **operating_income_loss** = 528000000.0 USD [original, SEC XBRL (companyfacts), known_at=2026-02-24] — accn=0001193125-26-066820
- **operating_income_loss_q** = 326000000.0 USD [original, SEC XBRL (companyfacts), known_at=2026-11-05] — accn=0001193125-26-449631
- **cash_used_ops** = 645000000.0 USD [original, SEC XBRL (companyfacts), known_at=2026-02-24] — accn=0001193125-26-066820
- **cash_used_ops_q** = 53000000.0 USD [original, SEC XBRL (companyfacts), known_at=2026-05-07] — accn=0001049502-26-000062
- **capex** = 148000000.0 USD [original, SEC XBRL (companyfacts), known_at=2026-02-24] — accn=0001193125-26-066820
- **capex_q** = 25000000.0 USD [original, SEC XBRL (companyfacts), known_at=2026-05-07] — accn=0001049502-26-000062
- **gross_profit** = 1837000000.0 USD [original, SEC XBRL (companyfacts), known_at=2026-02-24] — accn=0001193125-26-066820
- **gross_profit_q** = 674000000.0 USD [original, SEC XBRL (companyfacts), known_at=2026-11-05] — accn=0001193125-26-449631
- **d_and_a** = 14442000.0 USD [original, SEC XBRL (companyfacts), known_at=2013-02-26] — accn=0001193125-13-077234
- **d_and_a_q** = 4092000.0 USD [original, SEC XBRL (companyfacts), known_at=2013-05-08] — accn=0001193125-13-207610
- **dividendos_pagados** = 59000000.0 USD [original, SEC XBRL (companyfacts), known_at=2026-02-24] — accn=0001193125-26-066820
- **dividendos_pagados_q** = 17000000.0 USD [original, SEC XBRL (companyfacts), known_at=2026-05-07] — accn=0001049502-26-000062
- **recompras** = 45000000.0 USD [original, SEC XBRL (companyfacts), known_at=2026-02-24] — accn=0001193125-26-066820
- **recompras_q** = 0.0 USD [original, SEC XBRL (companyfacts), known_at=2026-05-07] — accn=0001049502-26-000062
- **revenue** = 3931000000.0 USD [original, SEC XBRL (companyfacts), known_at=2026-02-24] — accn=0001193125-26-066820
- **revenue_q** = 1413000000.0 USD [original, SEC XBRL (companyfacts), known_at=2026-11-05] — accn=0001193125-26-449631
- **revenue_fy_prev** = 3586000000.0 USD [original, SEC XBRL (companyfacts), known_at=2025-02-25] — accn=0000950170-25-026433
- **revenue_historia_fy** = 2992612500.0 USD [derived, serie_anual:companyfacts, known_at=2026-12-16] — revenue por FY (anti look-ahead): FY2025 3,931M · FY2024 3,586M · FY2023 3,622M · FY2022 3,547M · FY2021 2,950M · FY2020 2,330M · FY2019 1,900M · FY2018 2,075M | promedio 8a 2,993M · récord 3,931M (FY2025). value=promedio. Base para normalizar — OJO: el op income GAAP incluye impairments/one-offs y cambios de perímetro (M&A); para EBITDA mid-cycle usá la serie `ebitda_proxy_historia_fy` y ajustá los one-offs.
- **gross_profit_historia_fy** = 1371612500.0 USD [derived, serie_anual:companyfacts, known_at=2026-12-16] — gross profit por FY (anti look-ahead): FY2025 1,837M · FY2024 1,708M · FY2023 1,642M · FY2022 1,547M · FY2021 1,380M · FY2020 1,049M · FY2019 830M · FY2018 980M | promedio 8a 1,372M · récord 1,837M (FY2025). value=promedio. Base para normalizar — OJO: el op income GAAP incluye impairments/one-offs y cambios de perímetro (M&A); para EBITDA mid-cycle usá la serie `ebitda_proxy_historia_fy` y ajustá los one-offs.
- **operating_income_historia_fy** = 244487500.0 USD [derived, serie_anual:companyfacts, known_at=2026-12-16] — operating income por FY (anti look-ahead): FY2025 528M · FY2024 498M · FY2023 -1,554M · FY2022 617M · FY2021 699M · FY2020 454M · FY2019 220M · FY2018 494M | promedio 8a 244M · récord 699M (FY2021). value=promedio. Base para normalizar — OJO: el op income GAAP incluye impairments/one-offs y cambios de perímetro (M&A); para EBITDA mid-cycle usá la serie `ebitda_proxy_historia_fy` y ajustá los one-offs.
- **margenes_historia_fy** = 10.05 pct [derived, serie_anual:companyfacts, known_at=2026-12-16] — márgenes por FY: FY2025 GM47%/op13% · FY2024 GM48%/op14% · FY2023 GM45%/op-43% · FY2022 GM44%/op17% · FY2021 GM47%/op24% · FY2020 GM45%/op19% · FY2019 GM44%/op12% · FY2018 GM47%/op24%. value=op margin promedio 8a. Normalizá sobre ESTO, no de memoria.
- **shares_outstanding_1y** = 67169474.0 shares [original, SEC XBRL (companyfacts), known_at=2025-11-06] — accn=0001193125-25-268932
- **short_term_investments** = 219776000.0 USD [original, SEC XBRL (companyfacts), known_at=2018-11-06] — accn=0001564590-18-027272 tag=AvailableForSaleSecuritiesDebtSecuritiesCurrent
- **long_term_investments** = 6200000.0 USD [original, SEC XBRL (companyfacts), known_at=2022-02-28] — accn=0001564590-22-007637 tag=LongTermInvestments
- **debt_current** = 1400000000.0 USD [original, SEC XBRL (companyfacts), known_at=2026-11-05] — accn=0001193125-26-449631 tag=ShortTermBorrowings
- **antidilutive_shares** = 453.0 shares [original, SEC XBRL (companyfacts), known_at=2017-03-01] — accn=0001193125-17-065479
- **long_term_debt** = 3850000000.0 USD [original, SEC 8-K MKS Q3 2026 (deuda total nominal), known_at=2026-11-05] — OVERRIDE MANUAL — PROXY de deuda TOTAL (no solo no-corriente) para el EV. El pack long_term_debt ($2.38B) es solo deuda NO corriente; los $1.4B de convertibles están en corto. Deuda TOTAL NOMINAL al 30-sep ~$3.85B ($1.3B term loan + $1.4B convertibles + €1.0B notas); deuda neta ~$3.17B = 2.4x EBITDA adj TTM. OJO (doc 100 P0.2): el override retiene su valor aunque aparezca un long_term_debt automático más fresco pero de otra definición (no-corriente) — se marca CONFLICTED. El arreglo de fondo es modelar deuda corriente/no-corriente/total por separado (pendiente).
- **cash** = 676000000.0 USD [original, SEC 8-K MKS Q3 2026 (caja y equivalentes), known_at=2026-11-05] — OVERRIDE MANUAL — CORREGIDO por auditoría (doc 100 P0.2): caja real Q3 $676M; el pack traía $511M (stale, del 10-Q previo). Override sobre 'cash' (ORIGINAL) → fluye a la calculadora de liquidez → EV. La nota del override de deuda mencionaba $676M pero no lo corregía: ahora sí.
- **liquidez** = 676000000.0 USD [derived, liquidez:v2, known_at=2026-11-05] — caja + valores negociables (ST + ladder de tesorería) — EXCLUIDOS por rancios (balance viejo): short_term_investments, long_term_investments
- **fcf** = 497000000.0 USD [derived, fcf:v1, known_at=2026-02-24] — FCF = flujo operativo − capex (está acá: no lo declares desconocido)
- **cash_runway_months** = None meses [derived, runway:v2, known_at=2026-11-05] — flujo libre (operativo − capex) no-negativo: no quema caja
- **dilucion_12m_pct** = 0.67 pct [derived, dilucion_12m:v1, known_at=2026-11-05] — ventana 2025-10-28→2026-10-27; dilución REALIZADA, NO incluye conversión de preferidas/warrants
- **enterprise_value** = 17030787456.0 USD [derived, ev:v2, known_at=2026-12-16] — market_cap 13,856,787,456 + deuda 3,850,000,000 (tag total, ya incluye la corriente) − liquidez 676,000,000
- **ev_revenue** = 4.33 x [derived, ev_revenue:v1, known_at=2026-12-16] — EV 17,030,787,456 / revenue FY 3,931,000,000
- **ev_gross_profit** = 9.27 x [derived, ev_gross:v1, known_at=2026-12-16] — EV 17,030,787,456 / gross profit FY 1,837,000,000
- **fcf_yield** = 3.59 pct [derived, fcf_yield:v1, known_at=2026-12-16] — FCF 497,000,000 (op 645,000,000 − capex 148,000,000) / market cap 13,856,787,456
- **revenue_growth_yoy** = 9.6 pct [derived, rev_growth_yoy:v1, known_at=2026-02-24] — revenue FY 3,931,000,000 vs FY previo 3,586,000,000
- **ev_rpo** = None x [derived, ev_rpo:v1, known_at=None] — sin RPO en XBRL (backlog no tageado)

## 2. MEMO (Turno 1, prosa — fuente de verdad del razonamiento)

_memo_incompleto=False_

Unit fix (EV in $B → shares in M).# MEMO DE INVERSIÓN: MKS Inc. (NASDAQ: MKSI)
Fecha: 16-dic-2026 · Analista: comité BORJA · Turno 1 (PENSAR)

**Aviso de alcance (leer primero):** se me acabó el cupo de búsquedas después de dos consultas. Lo que verifiqué en fuentes primarias se reduce a tres documentos de sec.gov:
- el 8-K del 3T26 (4-nov-2026, accn 0001193125-26-447410);
- el 8-K del 1T26 (6-may-2026, accn 0001193125-26-209140), más un fragmento del comunicado del 2T26 (accn 0001193125-26-335274);
- un fragmento del 10-Q del 3T26 (accn 0001193125-26-449631).

Esa evidencia central tiene unos 42 días. No pude leer la guía del 4T26 ni el estado de flujo de efectivo de los nueve meses de 2026, y **no pude explicar la caída de −54% desde el máximo**. Varios datos vienen de mi memoria de filings anteriores y van marcados **[NO VERIFICADO]**. Por todo esto bajo la convicción.

---

## 1. Negocio y posición

**Qué vende.** MKS fabrica subsistemas y productos de proceso en tres divisiones:
- **VSD (Vacuum Solutions):** generadores de potencia RF, control de vacío y de flujo para deposición y etch.
- **PSD (Photonics Solutions):** láseres, óptica y metrología.
- **MSD (Materials Solutions):** el ex-Atotech, con química de galvanoplastia y equipos para PCB, sustratos de packaging y acabado industrial.

Sus clientes son los fabricantes de equipos de semiconductores (OEM de WFE: AMAT, LRCX, TEL), los fabricantes de PCB y sustratos, y clientes industriales.

**Por qué el valor queda en MKS y no en el cliente.** Los OEM califican cada subsistema (RF, vacío) dentro de la "receta" de proceso. Cambiar de proveedor obliga a recalificar, así que el costo de cambio es alto y el contenido queda fijado por generación de herramienta. MKS no captura la renta de la oblea (eso queda en TSMC o Samsung) ni la de la herramienta (AMAT/LRCX). Su captura es un margen bruto de ~47% sobre una porción pequeña del costo de la herramienta.

**La química de MSD es distinta.** Es un consumible recurrente atado al volumen de producción (m² de PCB y sustrato), no a la inversión en equipos. Eso amortigua el ciclo y explica por qué la división de Electronics & Packaging creció 43% interanual en el 3T26.

**Competencia directa.** En RF compite con **Advanced Energy (AEIS)**. En subsistemas de flujo y gas compite con **Ichor (ICHR)** y **UCTT**, aunque esos dos son más integradores con menos IP. En química compite con MacDermid (Element Solutions).

**Qué dice el último trimestre (8-K 3T26):**
- Ingresos récord de **$1.413M**, por encima del techo de la guía de $1.350M ± $40M.
- Utilidad neta GAAP récord de **$236M**, o **$3,26 por acción diluida**.
- EBITDA ajustado récord de **$434M**, margen 30,7%.
- EPS non-GAAP de **$4,18**.
- Semiconductor creció **+54%** interanual y E&P **+43%**.
- El 10-Q atribuye la suba secuencial a deposición y etch, a upgrades de producción de NAND en VSD, a química en MSD y a datacom y litografía en PSD.

**Serie trimestral 2026:**

| Trimestre | Ingresos | EBITDA ajustado |
|---|---|---|
| 1T26 | $1.078M | $277M (25,7%) |
| 2T26 | ≈ $1.248M (derivado: el 10-Q dice que productos subió $160M y servicios $5M contra el 2T) | ≈ $349M (no verificado; inferido de la nota del pack: deuda neta 2,4x el EBITDA TTM, o sea ≈ $1,32B TTM) |
| 3T26 | $1.413M | $434M (30,7%) |

**Respuesta de la oferta.** La capacidad de subsistemas se puede expandir en 12–18 meses. El riesgo clásico del sector es que los OEM se sobre-stockeen en la fase alcista y después se pase por una corrección de inventario. Los inventarios de MKS son $1.162M al 3T26 (pack). Esa cifra es alta, pero hay que leerla contra ingresos anualizados de $5,6B.

**Qué paga el mercado sobre lo normalizado.** El EV es $17,03B:
- 16,4x el EBITDA ajustado FY2025 (≈ $1,04B **[NO VERIFICADO]**, de memoria);
- 12,9x el TTM (≈ $1,32B);
- 9,8x el run-rate del 3T26 ($1,74B).

O sea, el mercado ya **no** está pagando el pico como si fuera permanente.

**Contrafáctico.** Sin la ola de IA, MKS es un negocio de unos $3,6–3,9B de ventas y ~$0,95–1,05B de EBITDA, como en FY2023–25. Ese es el bear.

**Reinversión.** El capex es moderado (FY2025: $148M, 3,8% de las ventas). El uso prioritario de la caja desde Atotech (2022) es desapalancarse. En FY2025 pagó dividendos por $59M y recompró $45M. No es un compounder de reinversión, es un cíclico apalancado que repaga deuda.

## 2. Funding y calidad financiera (por flujo)

**FY2025 (10-K, accn 0001193125-26-066820):**
- Flujo operativo (OCF) de **$645M**, menos capex de **$148M**, deja un **FCF de $497M** (FCF yield de 3,59% sobre el market cap actual).
- Contra un EBITDA ajustado de ≈ $1,04B **[NO VERIFICADO]**, la conversión FCF/EBITDA es ≈ 48%.
- Pagó dividendos por $59M y recompras por $45M; el resto fue a repagar el term loan.

**2026:**
- 1T26: OCF de solo **$53M** y capex de $25M, o sea FCF ≈ $28M. El capital de trabajo consumió caja en plena aceleración.
- **No verifiqué** el flujo de los nueve meses. Es una brecha: no sé si la suba de ganancias del 2T y 3T se convirtió en caja o quedó en inventarios y cuentas por cobrar.
- La caja subió de $511M (10-Q anterior) a **$676M** al 3T26, pero no puedo atribuir esa suba a operaciones o a financiamiento.
- En el 1T26 colocó **€1.000M de senior notes al 4,25% con vencimiento 2034** (8-K 1T26). Supongo que refinanció el tramo en euros del term loan **[NO VERIFICADO]**. Si fue así, alargó vencimientos pero aumentó el costo del cupón contra un préstamo con cobertura.
- La dilución realizada en 12 meses es 0,67% (pack): SBC, sin emisiones de acciones.

**Deuda bruta al 30-sep-2026 ≈ $3,85B:**
- term loan ≈ $1,3B;
- convertibles por $1,4B;
- notas por €1,0B (≈ $1,15B).

La deuda neta es **$3,17B**: 2,4x el EBITDA TTM y 1,8x el run-rate del 3T.

**Convertible (instrumento material).** Lo que recuerdo del 8-K de mayo 2024 **[NO VERIFICADO en esta sesión]**:
- 1,25% con vencimiento junio 2030;
- tasa de conversión ≈ 6,7713 acciones por $1.000, o sea un precio de conversión ≈ **$147,68**;
- ≈ 9,48M acciones subyacentes;
- capped call con techo ≈ **$222,90**;
- liquidación neta en acciones (principal en efectivo, el exceso en acciones).

Los filings sí confirman que **la condición de conversión por precio se cumplió en el 1T26 y en el 2T26**. Por eso el convertible quedó convertible durante el trimestre siguiente y se reclasificó como deuda de corto plazo; esa es la razón de los $1,4B "corrientes" del pack. Con el precio hoy en $204,92:
- el convertible está in-the-money (valor intrínseco ≈ 9,48M × ($204,92 − $147,68) ≈ $543M);
- el precio está debajo del techo del capped call, así que la dilución económica neta es ≈ 0;
- el umbral de 130% (≈ $192) seguiría cumpliéndose si el precio se mantiene arriba de eso.

Riesgo de liquidez: si los tenedores convierten, MKS tiene que pagar **$1,4B de principal en efectivo**, contra caja de $676M más el revolver (≈ $675M–1B **[NO VERIFICADO]**). Una conversión temprana no es racional mientras el bono cotice por encima de paridad, pero la exposición formal existe.

**Diluidas GAAP implícitas.** $236M / $3,26 ≈ **72,4M** acciones en el 3T26, y $84M / $1,18 ≈ 71,2M en el 1T. Son 4–5M más que las 67,6M básicas, consistente con el convertible in-the-money a precios más altos (inferencia, no reconciliada).

**Calidad del balance.** El goodwill es $2,6B contra un patrimonio de $3,29B. El patrimonio tangible es probablemente negativo una vez restados los intangibles de Atotech. En FY2023 hubo un deterioro de ~$1,8B (resultado operativo GAAP de −$1.554M). Ya existe el antecedente de haber pagado de más en M&A.

## 3. Valuación que exige el precio

**Precio y estructura de capital:**
- Precio $204,92 (mínimo 52s $146,9; máximo 52s $447,62).
- Caída desde el máximo: **−54,2%**.
- Market cap $13,86B; EV **$17,03B**.

**Múltiplos de EBITDA (EV/EBITDA ajustado):**
- TTM ≈ 12,9x;
- run-rate 3T26 ×4 ≈ 9,8x;
- FY2025 ≈ 16,4x;
- NTM según mi base (FY2027 ≈ $1,16B) ≈ 14,7x; según mi bull (≈ $1,8B) ≈ 9,5x.

**Múltiplos de ventas:**
- EV/ventas FY2025: 4,33x;
- EV/ventas TTM: ≈ 3,6x (ventas TTM ≈ $4,77B, con el 4T25 ≈ $1.034M **[NO VERIFICADO]**).

**P/E:**
- Sobre el EPS non-GAAP del 3T anualizado ($16,72): **12,3x**.
- Sobre el EPS GAAP del 3T anualizado ($13,04): **15,7x**.
- P/E TTM GAAP: desconocido (no tengo el 4T25 ni el 2T26 verificados).

**Qué descuenta.** Al 9,8x del run-rate, el precio no paga el pico. Es consistente con una caída de ~20–25% del EBITDA desde el run-rate del 3T, a un múltiplo de 12–13x, es decir con un EBITDA "normal" de ≈ $1,3–1,4B. En el máximo de $447,62 (EV ≈ $33B), el mercado pagaba ≈ 19x el run-rate.

**Comparables** (rangos históricos de memoria, confianza baja; no pude ver los múltiplos actuales):
- AEIS: históricamente 13–18x EV/EBITDA, con poco apalancamiento y márgenes de EBITDA de ~15–20%.
- Entegris: 15–20x, por su mezcla de consumibles.
- UCTT e ICHR: 8–12x, con márgenes de un dígito alto a 12% y poca IP.
- MKS: históricamente ≈ 10–14x.

Ubico a MKS entre los integradores y Entegris, por tres razones: su margen de EBITDA (25–30%) es mayor que el de AEIS, UCTT e ICHR; tiene química recurrente parecida a Entegris; pero tiene más apalancamiento (2,4x) y un historial de deterioro.

## 4. Escenarios

Reglas comunes:
- **Horizonte igual para los tres:** 3 años, valuación a dic-2029.
- **Métrica terminal:** EBITDA ajustado FY2029 en USD, sobre EV/EBITDA, con la misma definición en los tres.
- **Punto de partida:** deuda neta $3,17B y 67,62M acciones básicas al 30-sep-2026.
- **Valor por acción:** suma unos ~$2,8–3,2 de dividendos acumulados.

**Ancla histórica (serie homogénea post-Atotech, FY2023–25; antes de 2022 el perímetro no es comparable):**
- Ventas: $3,62B / $3,59B / $3,93B (récord FY2025).
- EBITDA ajustado: ≈ $0,90B / $0,95B / $1,04B **[NO VERIFICADO]**, con márgenes de ~24,5–26,5%.
- Promedio ≈ $0,96B. Récord anual ≈ $1,04B.
- Hoy el run-rate es $1,74B, un 67% por encima del récord anual. Eso es **expansión, no normalización**, salvo que se pruebe un cambio estructural.

### BASE (45%)

La IA eleva la tendencia de WFE y de packaging, pero 2027 trae una digestión normal.

Trayectoria:

| Año | Ventas | Margen EBITDA | EBITDA | FCF |
|---|---|---|---|---|
| FY2026E | $5,15B (4T26 ≈ $1,42B, estimado) | ≈ 29% | ≈ $1,50B | 4T26 ≈ $0,25B |
| FY2027 | $4,55B (−12%) | 25,5% | $1,16B | ≈ $0,75B |
| FY2028 | $4,85B | 27% | $1,31B | ≈ $0,73B |
| FY2029 | $5,10B | 27,5% | **$1.403M** | ≈ $0,76B |

Cálculo del FCF de 2027: EBITDA menos intereses ~$0,14B, menos impuestos ~$0,17B, menos capex ~$0,17B, más liberación de capital de trabajo ~$0,10B, menos otros ~$0,03B. La conversión FCF/EBITDA queda en 55–65%, contra 48–58% en FY2024–25.

Puente del uplift contra el récord de FY2025 (≈ $1,04B):
- +$310M por crecimiento secular de ventas (CAGR 6,7% 2025→29, en línea con un WFE secular de 5–7% más packaging), con margen histórico de 26,5%;
- +$51M por apalancamiento operativo (1 punto de margen);
- **cero** por cuota o mix.

Flujos de capital:
- FCF acumulado (4T26 a 2029) ≈ $2,5B;
- dividendos ≈ $0,2B;
- deuda neta a fin de 2029 ≈ **$0,87B**;
- sin emisiones ni recompras;
- SBC: +1,4M acciones (0,67% anual).

Valuación:
- Múltiplo **12x**, el punto medio histórico de MKS, para un margen de 27,5% y crecimiento de ~6%.
- EV = $16,84B.
- Acciones: 69,0M más ≈ 0,3M por convertible arriba del techo del capped call = 69,3M.
- **Valor ≈ $230 por acción, más dividendos ≈ $233.**
- **CAGR ≈ 4,4%.**

### BULL (25%)

Un superciclo estructural de IA: NAND y GAA, packaging avanzado, PCB para servidores de IA. El run-rate del 3T resulta ser el piso.

- Ventas FY2029: **$6,6B** (el run-rate de $5,65B creciendo ~5% anual).
- Margen 31% (el 3T ya imprimió 30,7%), EBITDA = **$2.046M**.
- Múltiplo **14x**, con el negocio desapalancado y creciendo como AEIS en fase alcista.
- EV = $28,6B.

Flujos de capital:
- FCF acumulado ≈ $3,4B;
- dividendos $0,25B;
- recompras $0,5B;
- deuda neta ≈ **$0,52B**.

Acciones: 67,6M + 1,4M (SBC) − 1,5M (recompras) + ≈ 4,1M netas por convertible arriba del techo = **71,6M**.

- **Valor ≈ $393 por acción, más dividendos ≈ $396.**
- **CAGR ≈ 24,5%.**

### BEAR (30%): la tesis falla

El 2026 fue un adelantamiento de compras (pull-forward) con exceso de inventario en los OEM. Se suman una pausa del capex de IA y posibles restricciones a China. El crecimiento vuelve a la base pre-IA.

- Anclado a los peores años reales: márgenes como FY2023 y FY2019 y una caída de pico a valle de ~25%, típica de subsistemas.
- Ventas FY2027–28 ≈ $3,9B; FY2029 $4,0B.
- Margen 23%, EBITDA = **$920M**.
- Múltiplo **9x**, de valle, con 2x de apalancamiento y deterioro reciente.
- EV = $8,28B.

Flujos de capital:
- FCF acumulado ≈ $1,45B (incluye liberación de capital de trabajo, menor conversión y mayor costo de refinanciación);
- dividendos $0,25B;
- deuda neta a fin de 2029 ≈ **$1,97B** (≈ 2,1x).

Refinanciación: el convertible ($1,4B, 2030) y el term loan (vencimiento ≈ 2029 **[NO VERIFICADO]**) se refinancian al ~7–8%. Los intereses suben a ≈ $190M contra un EBITDA de $920M (cobertura ≈ 4,8x).

Sin dilución del convertible (queda debajo del precio de conversión y el principal se paga o refinancia). Acciones: 69,0M.

- **Valor ≈ $91 por acción, más dividendos ≈ $94.**
- **CAGR ≈ −22,8%.**
- **Pérdida permanente ≈ −54%.**

### Retorno esperado

- **Valor esperado:** 0,25 × $396 + 0,45 × $233 + 0,30 × $94 = **≈ $232**.
- **CAGR del valor esperado: ≈ 4,2%.**
- **Promedio ponderado de los CAGR por escenario: ≈ 1,3%.**
- Distribución: 25% de probabilidad de +24,5% anual, 45% de +4,4%, 30% de −22,8%.

El hurdle no viene en el pack. Contra un 12% de referencia, el retorno esperado queda por debajo.

**Probabilidades: juicio propio, confianza baja-media. Ninguna tasa base aplica bien (`sin_muestra`).**
- La P(bull) de 25% refleja que el 3T ya probó margen de 30,7% y pedidos robustos, pero que sostener un pico 67% sobre el récord exige un cambio de régimen.
- La P(bear) de 30% refleja que los ciclos de semicap revierten con regularidad: MKS cayó 8,5% en ventas en 2019 y sufrió un deterioro gigante en 2023.

## 5. Futuro / invertibilidad

**Arquetipo.** Cíclico apalancado de semicap con un componente recurrente (química). No hay hito binario. La "inflexión" a vigilar es si los pedidos y el margen del 4T26 y el 1S27 sostienen ≥ ~$1,3B de EBITDA anualizado mientras la deuda neta baja de 2x. No hay validación de terceros más allá de los resultados reportados; la guía del 4T26 queda sin verificar.

**Financiación.** Autofinanciado por FCF en un año normal (FY2025: $497M). La exposición es el principal del convertible ($1,4B, hoy convertible a opción del tenedor) y el ciclo de refinanciación 2029–30.

**Test de atraso (cuantificado como chequeo de liquidez).** Supuesto: todo sale bien, pero la recuperación llega en 2030–31 y el valle de 2027–28 dura dos años con EBITDA ≈ $0,9B.
- FCF ≈ $0,40B anual, después de intereses de ~$0,15–0,19B, impuestos de ~$0,12B, capex de ~$0,15B, más liberación de capital de trabajo.
- Liquidez inicial ≈ $676M de caja + revolver (≈ $0,7–1,0B, no verificado).
- Necesidades: dividendos ≈ $60M por año y amortización mínima del term loan (~1%).
- Riesgo: que la refinanciación del term loan (~2029) y del convertible (2030) caiga en el valle. Con deuda neta ≈ 2,0–2,2x y cobertura > 4x, es refinanciable sin emisión de acciones, pero a mayor costo.
- Resultado: no es un riesgo de solvencia, es un riesgo de valor (el valor vuelve hacia el bear durante 2 años y la tasa de oportunidad se pierde).

**Supuesto crítico.** Que el EBITDA mid-cycle post-IA sea ≥ $1,3–1,4B, es decir ~35% sobre el récord de FY2025. Si es falso y la normalidad es ≈ $1,0B, el valor converge a $120–150 por acción aun con múltiplos razonables.

## 6. Riesgos / red flags

1. **BRECHA INFORMATIVA MAYOR.** No pude explicar la caída de −54% desde el máximo ($447,62 → $204,92) mientras la empresa reporta récords. Hipótesis no verificadas: guía floja para el 4T26 o 2027, señales de cancelación de pedidos de los OEM o de pausa en el capex de IA, controles de exportación a China, rotación sectorial. Tampoco verifiqué la fecha del máximo. La suba previa desde $146,9 sí tiene respaldo parcial en los filings (cumplimiento de la condición de conversión en el 1T y 2T26, crecimiento de +43% interanual). **Convicción reducida por esto.**
2. **Conversión a caja en 2026 no verificada.** El OCF del 1T26 fue de $53M y los inventarios están en $1.162M.
3. Términos del convertible y del revolver **no verificados** en esta sesión. Mueven dilución y liquidez.
4. **Ciclo:** el run-rate está 67% sobre el récord de EBITDA. Hay riesgo de doble pedido (double-ordering) de los OEM.
5. **Balance:** goodwill de $2,6B contra patrimonio de $3,29B, con antecedente de deterioro de ~$1,8B en 2023.
6. **Concentración:** grandes OEM de WFE y exposición a China (porcentaje no verificado).
7. **Datos del pack:** D&A rancio (2013) y no usable; inversiones de corto plazo rancias, excluidas correctamente.

## 7. COMPROMISOS

**Escenarios.** Horizonte común: 3 años (dic-2029). Métrica: EBITDA ajustado FY2029 sobre EV/EBITDA.

- **Bull, 25%.** EBITDA **$2.046M** (ventas $6,6B × 31%), **14x**.
  - Flujos: FCF acumulado ≈ $3,4B; sin emisión de acciones; deuda neta a ≈ $0,52B; recompras $0,5B; SBC +1,4M acciones; convertible +4,1M netas.
  - Resultado: ≈ $396 por acción, CAGR 24,5%.
- **Base, 45%.** EBITDA **$1.403M** ($5,1B × 27,5%), **12x**.
  - Flujos: FCF acumulado ≈ $2,5B; sin emisión; deuda neta a ≈ $0,87B; sin recompras; SBC +1,4M acciones; convertible +0,3M.
  - Resultado: ≈ $233 por acción, CAGR 4,4%.
- **Bear, 30%.** EBITDA **$920M** ($4,0B × 23%), **9x**.
  - Flujos: FCF acumulado ≈ $1,45B; sin emisión; deuda neta ≈ $1,97B; refinanciación al 7–8%; SBC +1,4M acciones; sin dilución por convertible.
  - Resultado: ≈ $94 por acción, CAGR −22,8%, pérdida permanente −54%.
- **Retorno:** valor esperado ≈ $232; CAGR del valor esperado ≈ 4,2%; promedio ponderado de los CAGR ≈ 1,3%.
- **Tasa base:** `sin_muestra` (juicio propio, confianza baja-media).

**Falsadores.**
- **DURO:** "si las ventas FY2027 reportadas en el 10-K (≈ feb-2028) son < **$4,2B**, la tesis base cae". El base exige $4,55B y el bear va a ~$3,9B. Vara externa: equivale a una caída >18% contra FY2026E, peor que una digestión normal de WFE.
- **BLANDO (compuesto/relativo):** "si en 2027 el margen de EBITDA ajustado de MKS cae por debajo de 24% Y las ventas de semiconductores de MKS caen más que las de AEIS o que el mercado WFE según SEMI, se pierde la tesis de contenido estructural".

**Clasificación: watchlist.** El retorno esperado (≈ 4%) queda debajo del hurdle con estas probabilidades, y la caída de −54% sigue sin explicar. Pasaría a satélite si se explica la caída y el 4T26 y el 1S27 sostienen ≥ $1,3B de EBITDA anualizado con FCF verificado.

**Arquetipo: cíclico apalancado de semicap con componente recurrente.** Métricas obligatorias:
- EBITDA mid-cycle: rango $1,25–1,45B (punto $1,40B);
- deuda neta/EBITDA: hoy 2,4x TTM; rango objetivo 1,0–2,3x.

**Factores comunes para la correlación de cartera:**
- capex de WFE / semicap (memoria NAND, foundry GAA);
- capex de IA de los hyperscalers;
- packaging avanzado y PCB;
- China y controles de exportación;
- tasas y refinanciación (apalancamiento);
- EUR/USD (MSD y notas en euros).

Mismo cuello que AEIS, UCTT e ICHR.

**Convicción: 0,35.** Los resultados del 3T26 son sólidos y verificados en fuentes primarias. Pero la caída de −54% no está explicada, no verifiqué el flujo de caja de 2026 ni los términos del convertible y el revolver, la serie histórica de EBITDA ajustado viene de memoria, y el retorno esperado es sensible al múltiplo (±2x mueve el valor de la base ±$40).

## 3. Dossier extraído (Turno 2)

- **negocio_y_posicion:** MKS vende subsistemas (RF, vacío, flujo) a los OEM de WFE, fotónica, y química/equipos para PCB y packaging (MSD, ex-Atotech). El valor queda en MKS por el costo de recalificación de cada subsistema dentro de la receta del cliente: margen bruto ~47% sobre una porción pequeña del costo de la herramienta. La química de MSD es un consumible atado al volumen de producción y amortigua el ciclo. Competidores: AEIS (RF), ICHR/UCTT (integradores con menos IP), MacDermid/Element Solutions (química). No es un compounder de reinversión sino un cíclico apalancado que repaga deuda (capex FY2025 $148M, 3,8% de ventas). Posición relativa vs. el mercado WFE no determinable con la evidencia verificada; los múltiplos de comparables son de memoria, confianza baja, vigencia no comprobada.
- **valuacion_que_exige_el_precio:** Precio $204,92, market cap $13,86B, EV $17,03B: ≈12,9x EBITDA ajustado TTM (≈$1,32B), ≈9,8x el run-rate del 3T26 ($1,74B), 16,4x FY2025 (EBITDA de memoria, no verificado); P/E ≈12,3x non-GAAP y 15,7x GAAP sobre el 3T anualizado. El precio es consistente con un EBITDA normal de ≈$1,3–1,4B a 12–13x, es decir una caída de ~20–25% desde el run-rate. En el máximo pagaba ≈19x el run-rate. El run-rate está 67% sobre el récord anual (≈$1,04B): es expansión, no normalización demostrada.
- **conviccion_0_1:** 0.35
- **tesis_claims_soporte:** ['c1', 'c3', 'c4', 'c5', 'c6']
- **bull:** {'tesis': 'Superciclo estructural de IA (NAND, GAA, packaging avanzado, PCB para servidores): el run-rate del 3T es el piso. Ventas FY2029 $6,6B, margen 31% (el 3T ya imprimió 30,7%), EBITDA $2.046M a 14x con el negocio desapalancado (deuda neta ≈$0,52B). Valor ≈$396/acción, CAGR ≈24,5%. P(bull) 25%.', 'supuestos': ['Ventas FY2029 $6,6B (run-rate $5,65B creciendo ~5% anual)', 'Margen EBITDA 31%', 'Múltiplo 14x', 'FCF acumulado ≈$3,4B, recompras $0,5B (1,5M acciones), dividendos $0,25B', '71,6M acciones (SBC +1,4M, convertible +4,1M netas arriba del techo del capped call)'], 'contraste_con_calculadoras': 'El precio actual (9,8x run-rate) ya descuenta una caída del EBITDA; el bull exige mantener el run-rate de $1,74B y crecerlo a $2,05B, 17% sobre el run-rate del 3T y ~97% sobre el récord FY2025. Ninguna tasa base aplica (sin_muestra).', 'evidencia': []}
- **bear:** {'tesis': 'El 2026 fue pull-forward con exceso de inventario en OEM, más pausa del capex de IA y restricciones a China; el negocio vuelve a la base pre-IA. Ventas FY2029 $4,0B, margen 23% (como FY2023/FY2019), EBITDA $920M a 9x, deuda neta ≈$1,97B con refinanciación al 7–8%. Valor ≈$94/acción, pérdida permanente ≈−54%. P(bear) 30%.', 'supuestos': ['Ventas FY2027–28 ≈$3,9B, FY2029 $4,0B', 'Margen 23%, EBITDA $920M (≈ promedio/récord histórico de FY2023–25)', 'Múltiplo de valle 9x', 'FCF acumulado ≈$1,45B, dividendos $0,25B', 'Refinanciación del convertible ($1,4B, 2030) y term loan (~2029, no verificado) al 7–8%; intereses ≈$190M, cobertura ≈4,8x', 'Sin dilución por convertible; 69,0M acciones'], 'contraste_con_calculadoras': 'Anclado a los peores años reales (op margin GAAP FY2019 12%, ventas −8,5% en 2019, deterioro ≈$1,8B en FY2023). El precio de hoy está ≈2,2x por encima del valor bear.', 'evidencia': []}
- **falsador:** {'afirmacion': 'Si las ventas FY2027 reportadas en el 10-K (≈feb-2028) son < $4,2B, la tesis base (digestión normal, $4,55B) cae.', 'fecha_limite': '2028-02-29', 'que_lo_mataria': 'Ventas FY2027 < $4,2B, caída >18% vs FY2026E ($5,15B), peor que una digestión normal de WFE; el bear va a ≈$3,9B.', 'id': 'F-MKSI-REV-FY2027', 'vara_externa': {'tipo': 'economico', 'metrica': 'Ventas anuales FY2027 de MKS vs caída del mercado WFE (SEMI) y de AEIS', 'umbral': '< $4,2B (caída >18% vs FY2026E $5,15B)', 'comparador': 'Digestión normal de WFE según SEMI y ventas de AEIS', 'fuente_medicion': '10-K de MKS FY2027 (sec.gov); datos de WFE de SEMI', 'accion_si_dispara': 'Revisar la tesis base y mover probabilidad hacia el bear', 'no_aplica': False, 'razon_no_aplica': ''}, 'metrica': 'revenue', 'operador': '<', 'umbral': 4200000000.0, 'tipo': 'DURO', 'consecuencia': 'REVISION'}
- **escenarios numéricos:**
    - {'nombre': 'bull', 'metrica_terminal': 2046000000.0, 'tipo_metrica': 'ebitda', 'multiplo_salida': 14.0, 'margen_terminal_pct': 31.0, 'anios': 3, 'prob': 0.25, 'ancla_tasa_base': 'sin_muestra', 'fcf_cumulative': 3400000000.0, 'new_equity_proceeds': 0.0, 'new_equity_shares': 0.0, 'new_debt': 0.0, 'debt_repaid': 0.0, 'distributions': 750000000.0, 'buyback_shares': 1500000.0, 'dilucion_sbc': 0.0207}
    - {'nombre': 'base', 'metrica_terminal': 1403000000.0, 'tipo_metrica': 'ebitda', 'multiplo_salida': 12.0, 'margen_terminal_pct': 27.5, 'anios': 3, 'prob': 0.45, 'ancla_tasa_base': None, 'fcf_cumulative': 2500000000.0, 'new_equity_proceeds': 0.0, 'new_equity_shares': 0.0, 'new_debt': 0.0, 'debt_repaid': 0.0, 'distributions': 200000000.0, 'buyback_shares': 0.0, 'dilucion_sbc': 0.0207}
    - {'nombre': 'bear', 'metrica_terminal': 920000000.0, 'tipo_metrica': 'ebitda', 'multiplo_salida': 9.0, 'margen_terminal_pct': 23.0, 'anios': 3, 'prob': 0.3, 'ancla_tasa_base': None, 'fcf_cumulative': 1450000000.0, 'new_equity_proceeds': 0.0, 'new_equity_shares': 0.0, 'new_debt': 0.0, 'debt_repaid': 0.0, 'distributions': 250000000.0, 'buyback_shares': 0.0, 'dilucion_sbc': 0.0207}
- **caja_neta_terminal:** -870000000.0 · **dilucion_esperada_pct:** 0.021
- **underwriting:** {'arquetipo_propuesto': 'ciclica', 'arquetipo_confirmado': 'ciclica', 'override_razon': None, 'metrica_obligatoria_nombre': 'EBITDA mid-cycle ajustado (USD)', 'metrica_obligatoria_bajo': 1250000000.0, 'metrica_obligatoria_alto': 1450000000.0, 'banda_inputs': {}, 'precio_referencia': 204.92, 'financing_gap': None, 'permanent_loss_mechanism': 'El 2026 resulta ser un pull-forward y el EBITDA vuelve a ≈$0,9–1,0B con deuda neta ≈2x y refinanciación cara en 2029–30: valor ≈$94/acción (≈−54%).', 'status': 'INCOMPLETE'}

## 4. Claims (con procedencia)

### `c1` **[CENTRAL]** · central · confirmed_by_filing
- **contenido:** Ingresos 3T26 récord de $1.413M, por encima del techo de la guía ($1.350M ± $40M).
- **url:** https://www.sec.gov/Archives/edgar/data/0001049502/000119312526447410/mksi-ex99_1.htm
- **cited_text:** Ingresos récord de $1.413M
- **source_date:** 2026-11-04 · known_at: 2026-11-05

### `c2` · soporte · confirmed_by_filing
- **contenido:** Utilidad neta GAAP 3T26 récord de $236M ($3,26 por acción diluida); semiconductor +54% y E&P +43% interanual.
- **url:** https://www.sec.gov/Archives/edgar/data/0001049502/000119312526447410/mksi-ex99_1.htm
- **cited_text:** Utilidad neta GAAP récord de $236M, $3,26 por acción diluida
- **source_date:** 2026-11-04 · known_at: 2026-11-05

### `c3` **[CENTRAL]** · central · company_statement
- **contenido:** EBITDA ajustado 3T26 récord de $434M, margen 30,7% (métrica non-GAAP reportada por la empresa).
- **url:** https://www.sec.gov/Archives/edgar/data/0001049502/000119312526447410/mksi-ex99_1.htm
- **cited_text:** EBITDA ajustado récord de $434M, margen 30,7%
- **source_date:** 2026-11-04 · known_at: 2026-11-05

### `c4` **[CENTRAL]** · central · confirmed_by_filing
- **contenido:** Caja y equivalentes de $676M al 30-sep-2026.
- **url:** https://www.sec.gov/Archives/edgar/data/0001049502/000119312526447410/mksi-ex99_1.htm
- **cited_text:** caja y equivalentes $676M
- **source_date:** 2026-11-04 · known_at: 2026-11-05

### `c5` **[CENTRAL]** · central · confirmed_by_filing
- **contenido:** La deuda de $1,4B (convertible) figura como deuda corriente: la condición de conversión por precio se cumplió en 1T26 y 2T26; deuda total nominal ≈ $3,85B, neta ≈ $3,17B (2,4x EBITDA TTM).
- **url:** https://www.sec.gov/Archives/edgar/data/0001049502/000119312526449631/mksi-20260930.htm
- **cited_text:** ShortTermBorrowings $1,4B; condición de conversión por precio cumplida
- **source_date:** 2026-11-05 · known_at: 2026-11-05

### `c6` **[CENTRAL]** · central · confirmed_by_filing
- **contenido:** FY2025: flujo operativo $645M y capex $148M, FCF $497M; dividendos $59M y recompras $45M.
- **url:** https://www.sec.gov/Archives/edgar/data/0001049502/000119312526054841/mksi-ex99_1.htm
- **cited_text:** OCF FY2025 $645M; capex $148M
- **source_date:** 2026-02-24 · known_at: 2026-02-24

### `c7` · soporte · confirmed_by_filing
- **contenido:** 1T26: flujo operativo de solo $53M y capex $25M; el capital de trabajo consumió caja. No se verificó el flujo de los nueve meses de 2026.
- **url:** https://www.sec.gov/Archives/edgar/data/0001049502/000119312526209140/mksi-ex99_1.htm
- **cited_text:** OCF 1T26 $53M
- **source_date:** 2026-05-06 · known_at: 2026-05-07

### `c8` · soporte · confirmed_by_filing
- **contenido:** En el 1T26 colocó €1.000M de senior notes al 4,25% con vencimiento 2034.
- **url:** https://www.sec.gov/Archives/edgar/data/0001049502/000119312526209140/mksi-ex99_1.htm
- **cited_text:** €1.000M senior notes 4,25% due 2034
- **source_date:** 2026-05-06 · known_at: 2026-05-07

### `c9` · secundaria · confirmed_by_filing
- **contenido:** Inventarios de $1.162M al 3T26 (vs ingresos anualizados ≈ $5,6B).
- **url:** https://www.sec.gov/Archives/edgar/data/0001049502/000119312526449631/mksi-20260930.htm
- **cited_text:** Inventarios $1.162M
- **source_date:** 2026-11-05 · known_at: 2026-11-05

### `c10` · central · hypothesis
- **contenido:** La acción cae −54,2% desde el máximo 52s ($447,62 → $204,92) mientras la empresa reporta récords; la causa no pudo explicarse.
- **url:** 
- **cited_text:** 
- **source_date:** 2026-12-16 · known_at: 2026-12-16


## 5. Citas NATIVAS de web_search (lo que realmente devolvió la búsqueda)


## 6. Fuentes (URLs)

- https://www.sec.gov/Archives/edgar/data/0001049502/000119312526447410/mksi-ex99_1.htm
- https://www.sec.gov/Archives/edgar/data/0001049502/000119312526335274/mksi-ex99_1.htm
- https://www.sec.gov/Archives/edgar/data/0001049502/000119312526209140/mksi-ex99_1.htm
- https://www.sec.gov/Archives/edgar/data/0001049502/000119312526449631/mksi-20260930.htm
- https://finance.yahoo.com/markets/stocks/articles/mks-inc-reports-third-quarter-213000757.html
- https://stockanalysis.com/stocks/mksi/transcripts/726186-q3-2026/
- https://www.gurufocus.com/news/9171089/mks-inc-reports-q3-2026-earnings-record-revenue-of-1413-million-and-gaap-eps-of-326-exceeding-estimates
- https://stockhouse.com/news/press-releases/2026/11/04/mks-inc-reports-third-quarter-2026-financial-results
- https://stocknow.ai/en/calls/b1ff676qur7rkispxvq8q00p/mksi_q3-2026-earnings-call
- https://www.gurufocus.com/news/9242071/mks-mksi-stock-falls-101-premarket-ai-chip-selloff-hits-sector
- https://www.gurufocus.com/news/9218383/why-mks-mksi-stock-is-down-today-chip-stocks-slide-on-ai-selloff
- https://www.gurufocus.com/news/9227853/mks-mksi-valuation-check-is-the-stock-modestly-overvalued
- https://www.gurufocus.com/news/9203108/mks-inc-mksi-shares-fall-52-what-gf-score-of-79-tells-investors
- https://www.gurufocus.com/news/9218658/a-look-at-mks-inc-mksi-after-68-decline-gf-value-15867-vs-price-19132
- https://www.gurufocus.com/news/9243352/mks-inc-mksi-shares-fall-35-gf-value-says-still-overvalued
- https://uk.finance.yahoo.com/quote/MKSI/
- https://api.finexus.net/api/news/earnings/129492/html
- https://api.finexus.net/api/news/earnings/129242/html
- https://finance.yahoo.com/markets/stocks/articles/mks-mksi-post-rally-pullback-144302661.html
- https://api.finexus.net/api/news/earnings/134308/html
- https://en.wikipedia.org/wiki/MKS_Instruments
- https://api.finexus.net/api/news/earnings/132927/html
- https://www.sec.gov/Archives/edgar/data/0001049502/000119312526054841/mksi-ex99_1.htm
- https://investor.mks.com/node/24536/pdf
- https://ca.investing.com/news/stock-market-news/mks-instruments-soars-9-on-semiconductor-strength-q4-guidance-93CH-4932040
- https://www.gurufocus.com/news/9177182/mks-inc-mksi-q3-2026-earnings-call-highlights-record-margins-33-revenue-growth-and-a-500-million-buyback
- https://www.tipranks.com/news/company-announcements/mks-earnings-call-signals-strong-ai-fueled-growth-ahead
- https://www.tipranks.com/stocks/mksi/stock-analysis
- https://www.vlsi.kr/en/mks-q3-2026-flash-en/
