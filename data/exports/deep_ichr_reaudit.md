# DEEP ICHR — captura para re-auditoría (doc 101, 2026-12-16)

> Pipeline REAL de BORJA con los fixes de la re-audit (dos-turnos PENSAR→EXTRAER + Verificador). Costo Analista: $0.7960 · web_searches=6


## 0. Veredicto del Verificador

**VEREDICTO: REVIEW** · costo verif $0.0000


**Motivos (gates duros):**
- central C6: fuente NO primaria (company_statement) — no es un hecho verificado
- central C6: fuente del 2026-02-20 anterior al último filing (2026-11-03) — dato viejo
- central C9: fuente NO primaria (company_statement) — no es un hecho verificado
- números centrales marcados 'confirmed_by_filing' sin respaldo comprobable (ni XBRL ni fuente primaria): ['C6'] — confirmación no verificable

**Notas (no-materiales):**
- C6: match NO confirma — la referencia del pack (2026-02-20) es anterior al último filing (2026-11-03)
- no-central C10 sin procedencia
- calibración bull (D3): ancla 'gr_sales_20_3y' no verificada contra la fuente — informa, no gatea

**Checks por claim:**
- `C1`: proc=True num=True corp=False vig=True — XBRL: coincide (2.135e+08 ≈ 2.135e+08)
- `C2`: proc=True num=True corp=False vig=True — XBRL: coincide (3.287e+08 ≈ 3.287e+08)
- `C3`: proc=True num=True corp=False vig=True — XBRL: coincide (2.281e+07 ≈ 2.281e+07)
- `C4`: proc=True num=True corp=False vig=True — XBRL: coincide (3.302e+08 ≈ 3.302e+08)
- `C5`: proc=True num=True corp=False vig=True — procedencia trazable (primaria_regulatoria)
- `C6`: proc=True num=True corp=True vig=False — procedencia trazable (company_statement)
- `C7`: proc=True num=True corp=False vig=True — XBRL: coincide (3.758e+07 ≈ 3.758e+07)
- `C8`: proc=True num=True corp=False vig=True — XBRL: coincide (8.879e+08 ≈ 8.879e+08)
- `C9`: proc=True num=True corp=True vig=True — procedencia trazable (company_statement)
- `C10`: proc=False num=True corp=True vig=True — source_url no trazable
- `C11`: proc=True num=True corp=True vig=True — procedencia trazable (media_o_busqueda)

## 1. Data pack (números deterministas con procedencia)

- **precio** = 28.5 USD [original, Yahoo Finance, known_at=2026-12-16]
- **max_52s** = 113.58 USD [original, Yahoo Finance, known_at=2026-12-16]
- **min_52s** = 16.605 USD [original, Yahoo Finance, known_at=2026-12-16]
- **caida_desde_maximo** = -0.7491 fraccion [derived, Yahoo Finance, known_at=2026-12-16] — precio/máximo_52s − 1 (ratio, negativo = por debajo del máximo)
- **adv_30d_usd** = 36510427.45706101 USD [original, Yahoo Finance, known_at=2026-12-16]
- **shares_outstanding** = 37576306.0 shares [original, Yahoo Finance, known_at=2026-12-16]
- **market_cap** = 1071864064.0 USD [original, Yahoo Finance, known_at=2026-12-16]
- **cash** = 213503000.0 USD [original, SEC XBRL (companyfacts), known_at=2026-11-03] — accn=0001652535-26-000078
- **stockholders_equity** = 887928000.0 USD [original, SEC XBRL (companyfacts), known_at=2026-11-03] — accn=0001652535-26-000078
- **goodwill** = 335402000.0 USD [original, SEC XBRL (companyfacts), known_at=2026-11-03] — accn=0001652535-26-000078
- **shares_outstanding** = 37576306.0 shares [original, SEC XBRL (companyfacts), known_at=2026-11-03] — accn=0001652535-26-000078
- **inventarios** = 330242000.0 USD [original, SEC XBRL (companyfacts), known_at=2026-11-03] — accn=0001652535-26-000078
- **operating_income_loss** = -39272000.0 USD [original, SEC XBRL (companyfacts), known_at=2026-02-20] — accn=0001652535-26-000012
- **operating_income_loss_q** = 22810000.0 USD [original, SEC XBRL (companyfacts), known_at=2026-11-03] — accn=0001652535-26-000078
- **cash_used_ops** = 29886000.0 USD [original, SEC XBRL (companyfacts), known_at=2026-02-20] — accn=0001652535-26-000012
- **cash_used_ops_q** = -2917000.0 USD [original, SEC XBRL (companyfacts), known_at=2026-05-05] — accn=0001652535-26-000031
- **capex** = 36169000.0 USD [original, SEC XBRL (companyfacts), known_at=2026-02-20] — accn=0001652535-26-000012
- **capex_q** = 7065000.0 USD [original, SEC XBRL (companyfacts), known_at=2026-05-05] — accn=0001652535-26-000031
- **gross_profit** = 87775000.0 USD [original, SEC XBRL (companyfacts), known_at=2026-02-20] — accn=0001652535-26-000012
- **gross_profit_q** = 52048000.0 USD [original, SEC XBRL (companyfacts), known_at=2026-11-03] — accn=0001652535-26-000078
- **recompras** = 1599000.0 USD [original, SEC XBRL (companyfacts), known_at=2022-02-28] — accn=0001564590-22-007613
- **recompras_q** = 1599000.0 USD [original, SEC XBRL (companyfacts), known_at=2020-05-05] — accn=0001564590-20-021023
- **revenue** = 947652000.0 USD [original, SEC XBRL (companyfacts), known_at=2026-02-20] — accn=0001652535-26-000012
- **revenue_q** = 328699000.0 USD [original, SEC XBRL (companyfacts), known_at=2026-11-03] — accn=0001652535-26-000078
- **revenue_fy_prev** = 849040000.0 USD [original, SEC XBRL (companyfacts), known_at=2025-02-21] — accn=0001628280-25-006992
- **revenue_historia_fy** = 917935250.0 USD [derived, serie_anual:companyfacts, known_at=2026-12-16] — revenue por FY (anti look-ahead): FY2025 948M · FY2024 849M · FY2023 811M · FY2022 1,280M · FY2021 1,097M · FY2020 914M · FY2019 621M · FY2018 824M | promedio 8a 918M · récord 1,280M (FY2022). value=promedio. Base para normalizar — OJO: el op income GAAP incluye impairments/one-offs y cambios de perímetro (M&A); para EBITDA mid-cycle usá la serie `ebitda_proxy_historia_fy` y ajustá los one-offs.
- **gross_profit_historia_fy** = 128905250.0 USD [derived, serie_anual:companyfacts, known_at=2026-12-16] — gross profit por FY (anti look-ahead): FY2025 88M · FY2024 103M · FY2023 103M · FY2022 212M · FY2021 177M · FY2020 125M · FY2019 86M · FY2018 136M | promedio 8a 129M · récord 212M (FY2022). value=promedio. Base para normalizar — OJO: el op income GAAP incluye impairments/one-offs y cambios de perímetro (M&A); para EBITDA mid-cycle usá la serie `ebitda_proxy_historia_fy` y ajustá los one-offs.
- **operating_income_historia_fy** = 28690500.0 USD [derived, serie_anual:companyfacts, known_at=2026-12-16] — operating income por FY (anti look-ahead): FY2025 -39M · FY2024 -8M · FY2023 -11M · FY2022 86M · FY2021 81M · FY2020 42M · FY2019 15M · FY2018 64M | promedio 8a 29M · récord 86M (FY2022). value=promedio. Base para normalizar — OJO: el op income GAAP incluye impairments/one-offs y cambios de perímetro (M&A); para EBITDA mid-cycle usá la serie `ebitda_proxy_historia_fy` y ajustá los one-offs.
- **ebitda_proxy_historia_fy** = 57327625.0 USD [derived, serie_anual:companyfacts, known_at=2026-12-16] — EBITDA proxy (op income + D&A) por FY (anti look-ahead): FY2025 -6M · FY2024 23M · FY2023 24M · FY2022 121M · FY2021 107M · FY2020 66M · FY2019 37M · FY2018 87M | promedio 8a 57M · récord 121M (FY2022). value=promedio. Base para normalizar — OJO: el op income GAAP incluye impairments/one-offs y cambios de perímetro (M&A); para EBITDA mid-cycle usá la serie `ebitda_proxy_historia_fy` y ajustá los one-offs.
- **margenes_historia_fy** = 2.8 pct [derived, serie_anual:companyfacts, known_at=2026-12-16] — márgenes por FY: FY2025 GM9%/op-4% · FY2024 GM12%/op-1% · FY2023 GM13%/op-1% · FY2022 GM17%/op7% · FY2021 GM16%/op7% · FY2020 GM14%/op5% · FY2019 GM14%/op2% · FY2018 GM17%/op8%. value=op margin promedio 8a. Normalizá sobre ESTO, no de memoria.
- **shares_outstanding_1y** = 34384231.0 shares [original, SEC XBRL (companyfacts), known_at=2025-11-03] — accn=0001652535-25-000078
- **short_term_investments** = 98706000.0 USD [original, SEC XBRL (companyfacts), known_at=2021-11-03] — accn=0001564590-21-053739 tag=MarketableSecuritiesCurrent
- **long_term_debt** = 112823000.0 USD [original, SEC XBRL (companyfacts), known_at=2026-11-03] — accn=0001652535-26-000078 tag=LongTermDebtNoncurrent
- **debt_current** = 6250000.0 USD [original, SEC XBRL (companyfacts), known_at=2026-11-03] — accn=0001652535-26-000078 tag=LongTermDebtCurrent
- **antidilutive_shares** = 242000.0 shares [original, SEC XBRL (companyfacts), known_at=2026-11-03] — accn=0001652535-26-000078
- **liquidez** = 213503000.0 USD [derived, liquidez:v2, known_at=2026-11-03] — caja + valores negociables (ST + ladder de tesorería) — EXCLUIDOS por rancios (balance viejo): short_term_investments
- **fcf** = -6283000.0 USD [derived, fcf:v1, known_at=2026-02-20] — FCF = flujo operativo − capex (está acá: no lo declares desconocido)
- **cash_runway_months** = 407.8 meses [derived, runway:v2, known_at=2026-11-03] — liquidez 213,503,000 / quema FCF 6,283,000/año (operativo 29,886,000 − capex 36,169,000)
- **dilucion_12m_pct** = 9.28 pct [derived, dilucion_12m:v1, known_at=2026-11-03] — ventana 2025-10-28→2026-10-27; dilución REALIZADA, NO incluye conversión de preferidas/warrants
- **cash_runway_months_stress** = 313.7 meses [derived, runway_stress:v2, known_at=2026-11-03] — estrés 1.3x la quema FCF (operativo − capex)
- **enterprise_value** = 977434064.0 USD [derived, ev:v2, known_at=2026-12-16] — market_cap 1,071,864,064 + deuda 119,073,000 (LP no-corriente 112,823,000 + corriente 6,250,000) − liquidez 213,503,000
- **ev_revenue** = 1.03 x [derived, ev_revenue:v1, known_at=2026-12-16] — EV 977,434,064 / revenue FY 947,652,000
- **ev_gross_profit** = 11.14 x [derived, ev_gross:v1, known_at=2026-12-16] — EV 977,434,064 / gross profit FY 87,775,000
- **fcf_yield** = None pct [derived, fcf_yield:v1, known_at=2026-12-16] — FCF -6,283,000 ≤ 0 (quema caja): sin yield positivo
- **revenue_growth_yoy** = 11.6 pct [derived, rev_growth_yoy:v1, known_at=2026-02-20] — revenue FY 947,652,000 vs FY previo 849,040,000
- **ev_rpo** = None x [derived, ev_rpo:v1, known_at=None] — sin RPO en XBRL (backlog no tageado)

## 2. MEMO (Turno 1, prosa — fuente de verdad del razonamiento)

_memo_incompleto=False_

# MEMO DE INVERSIÓN: ICHOR HOLDINGS (ICHR), 16-dic-2026

**Antes de empezar, las limitaciones de la evidencia.** Llegué al tope de búsquedas a mitad de la investigación. Lo que pude verificar:
- El 8-K/press release del 3T26 (2-nov-2026).
- El 10-Q del 2T26 y el del 3T26 (sec.gov, accn 0001652535-26-000069 y -000078).
- El prospecto 424B5 del ATM (el programa de emisión de acciones a precio de mercado).
- La prensa de precio de nov-dic 2026.

**Lo que NO pude verificar:**
- El guidance del 4T26 y lo que se dijo en la call del 3T.
- Los ingresos trimestrales del 4T25 y del 1T26, así que los números TTM son estimados.
- Los múltiplos actuales de los comparables.
- La fecha exacta del máximo de $113,58 y qué lo provocó.
- Los términos del revolver.

Todo eso baja la convicción y lo marco en cada lugar donde pesa.

---

## 1. Negocio y posición

Ichor diseña y fabrica subsistemas de entrega de fluidos (gas y químicos) y componentes de precisión para fabricantes de equipos de semiconductores (WFE). Desde los 10-K previos se sabe que la base de clientes está muy concentrada en Lam Research y Applied Materials. **No verifiqué el dato de 2026**: el porcentaje viene de memoria de filings anteriores, con confianza media. En la práctica es un fabricante por contrato de alta mezcla para dos OEMs. Sus competidores directos en el mismo cuello son UCTT (Ultra Clean), el comparable más cercano, y en partes de la cadena MKSI y AEIS, que son proveedores de componentes con IP y márgenes mucho mayores.

**Captura de valor: limitada, y eso define el arquetipo.** El margen bruto histórico va de 9% a 17%:
- FY25 GM 9%, FY24 12%, FY23 13%, FY22 17% (récord), FY18 17%.
- Para comparar, los proveedores con componentes propietarios (MKSI, AEIS) operan con margen bruto de 40% o más (de memoria, no verificado hoy).

Ese margen dice que el poder de negociación está en el cliente. Lam y AMAT pueden dividir volumen con UCTT o hacer el trabajo internamente.

**Contrafáctico:** si Ichor no existiera, Lam y AMAT seguirían comprando el mismo subsistema, a UCTT o hecho en casa, con un costo de cambio moderado (calificación de proveedor y riesgo de transición).

**La ventaja real** es operativa: escala, calificación en las plataformas de grabado (etch) y deposición de los OEMs, y presencia en Asia (Malasia, Singapur, México). La apuesta estratégica de la gestión de Phil Barros, que el CEO resume como las prioridades "que trazamos hace un año", es subir el contenido propietario (válvulas, controladores de flujo, mecanizado propio) para mejorar el mix. Hay evidencia de avance: el margen bruto no-GAAP pasó de 5,1% en el 3T25 a 14,1% en el 2T26 y a 16,0% en el 3T26. La prensa lo describe como la tercera expansión consecutiva. Pero el 16% todavía está **por debajo** del récord de FY22/FY18 (17%). No hay evidencia de un cambio estructural de margen por encima del rango histórico.

**Respuesta de la oferta:** el negocio es de capacidad fungible. UCTT y la internalización de los OEMs le ponen techo al margen en las subidas del ciclo.

**Qué paga el mercado sobre lo normalizado.**
- El EBITDA proxy histórico, con la misma definición (op income GAAP + D&A, sin ajustar), da un promedio de 8 años de **$57M** y un récord de **$121M** (FY22).
- En margen sobre ventas, el promedio es 6,2% (57/918) y los récords son 10,6% (FY18, 87/824) y 9,5% (FY22, 121/1.280).
- La serie **no es homogénea**: incluye adquisiciones (la compra de IMG a fines de 2021, de memoria) y one-offs/impairments en FY23-25.

**Mi mid-cycle a escala actual** es ingresos de ~$1.200M × margen EBITDA de 8% = **~$96M**. El 8% está entre el promedio y el récord. El EV de $977M equivale a **~10,2x** ese mid-cycle y a **~8,1x** el récord de $121M.

**Reinversión:** el capex corre a $30-43M por año (FY25 $36,2M). La reinversión dominante hoy es **capital de trabajo**: inventarios de $330,2M al 3T26.

## 2. Funding y calidad financiera (por flujo)

**FY2025 (10-K, accn -26-000012):** flujo operativo +$29,9M, capex $36,2M, **FCF = −$6,3M**. Op income GAAP −$39,3M.

**2026 hasta el 3T (10-Qs y press releases):**

| | Flujo operativo | Capex | FCF |
|---|---|---|---|
| 1T26 | −$2,9M | $7,1M | −$10,0M |
| 2T26 | −$15,9M | ~$7,7M | −$23,6M |
| 3T26 | −$28,8M | $10,7M | −$39,5M |
| **9M acumulado** | **−$47,6M** | **~$25,5M** | **≈ −$73M** |

La quema se acelera mientras las ventas crecen. Es consumo de capital de trabajo (inventario), típico de este modelo en la subida del ciclo.

**Cómo se financió:** con **emisión, no con flujo**. En el 2T26 Ichor completó un ATM de $200M (S-3ASR vigente desde el 18-may-2026): vendió **2.478.275 acciones a un promedio de $80,70** y recibió **$195,4M netos** (10-Q del 2T y del 3T). Eso explica toda la suba de caja del año: la empresa la calcula en +$115,2M contra el cierre de FY25. En el 3T la caja bajó $43,0M (operativo −$28,8M, capex −$10,7M, neto de SBC −$1,9M, pagos de deuda −$1,6M).

**Lectura:** el negocio **no está autofinanciado**. Tiene caja neta porque emitió cerca del pico de precio. Vendió a $80,70, casi 3x el precio actual, lo que en retrospectiva fue una buena asignación de capital para los accionistas que quedaron. Pero la dilución realizada en 12 meses fue de **9,28%** (34,38M → 37,58M acciones).

**Balance al 26-sep-2026 (10-Q):**
- Caja $213,5M.
- Term loan $119,1M ($6,25M corriente; amortiza ~$1,6M por trimestre).
- **Caja neta ~$94,4M.**
- Patrimonio neto $887,9M, del cual goodwill $335,4M. El patrimonio tangible ronda **~$500M** (también resto intangibles, cuyo saldo no verifiqué), unos ~$13 por acción.

**Liquidez bajo estrés:** con la quema del ritmo del 3T (~$40M por trimestre), la caja dura ~5 trimestres si el inventario no se libera. En una baja del ciclo el capital de trabajo **se libera**: es un contra-cíclico que protege la caja. El runway de 407 meses del data pack usa el FCF de FY25 y **subestima** la quema actual. Los términos del revolver no están verificados. El shelf S-3ASR sigue disponible, así que hay capacidad de emitir de nuevo.

## 3. Valuación que exige el precio

**Precio y tamaño:** $28,50; market cap $1.072M; **EV $977M**. Caída desde el máximo de 52 semanas: **−74,9%** ($113,58). Mínimo de 52 semanas: $16,61. YTD aproximado: +47% (la prensa del 4-dic lo da a $27,13). Por lo tanto el año arrancó cerca de $18,4, subió a ~$113 y volvió a ~$28.

**Múltiplos:**
- **P/E TTM GAAP:** el EPS TTM es de ~$0,04 (GuruFocus), lo que da un P/E de ~700x, sin sentido.
- **P/E por run-rate del 3T:** el EPS no-GAAP del 3T fue $0,63, anualizado $2,52 → **11,3x**. El GAAP fue $0,55, anualizado $2,20 → **13,0x**.
- **EBITDA GAAP del 3T:** op income $22,8M + D&A de ~$8M por trimestre (estimado de FY25) = ~$31M. Anualizado $124M, o sea **igual al récord histórico** → EV/run-rate **7,9x**.
- **EBITDA ajustado del 3T:** ~$34M (op no-GAAP de 8,6% sobre $328,7M = $28,3M + depreciación ~$6M) → anualizado $136M → **7,2x**.
- **EV/EBITDA TTM ajustado:** ~$74M **estimado** (4T25 y 1T26 no verificados) → **~13x**. EV/ventas TTM: ingresos TTM estimados en ~$1.100M → ~0,9x. Contra FY25 da 1,03x.
- **NTM, en mi escenario base** (FY27 de digestión: ventas $1.250M, EBITDA $112,5M): EV/EBITDA **8,7x**; EPS GAAP de ~$1,57 → P/E **~18x**; no-GAAP de ~$1,9 → **~15x**. En el bull FY27 (EBITDA $147M) el EV/EBITDA es 6,6x. **El consenso NTM está "desconocido"**. La prensa (Kalkine) menciona "un múltiplo bajo sobre las estimaciones de 2027", lo que sugiere un consenso por encima de mi base.

**Qué descuenta el precio:** a $977M de EV el mercado paga ~8x el EBITDA actual, que está en el récord. Es decir, **descuenta que el run-rate del 3T es un pico cíclico** y que el próximo tramo es digestión: un EBITDA sostenible cerca de $100-120M y no $136M creciendo. Pagar 10,2x mi mid-cycle de $96M es una valuación normal para el ciclo, no de estrés.

**Movimientos de precio >30% en 6 meses.** Hubo dos:
1. **Suba ~$18 → $113:** la explico solo en parte. Coincide con una recuperación operativa fuerte (ventas del 3T +37% interanual, margen bruto de 5% a 16%) y con un ATM ejecutado a un promedio de $80,70 en may-jun. El motivo de un pico de $113, unas 45x el EPS run-rate, **no está verificado**. Seeking Alpha menciona un riesgo de "timing de lanzamientos espaciales comerciales", lo que sugiere alguna exposición o narrativa espacial que no pude confirmar. Es una **brecha informativa**.
2. **Caída ~$113 → $28:** según la prensa, la acción pasó de ~$59 a ~$28 en semanas. Hechos verificados:
   - el sector semicap cayó ~25% desde octubre;
   - el 20-nov la acción bajó −12,6% a $28,11, con Argus recortando el precio objetivo a $32 y nuevos controles de exportación;
   - el 21-nov bajó −15,4%;
   - el 24-nov bajó −16,4% a $26,45, junto con LRCX, AMAT y KLAC (−7% a −10%);
   - en diciembre siguió bajando por reportes de que OpenAI no llega a sus objetivos internos de ingresos, y con una probable suba de la Fed.

   El 3T superó en EPS pero quedó levemente corto en ventas, y la quema de capital de trabajo fue notoria. **La magnitud (−75%) contra el sector (−25%) no queda explicada del todo.** Puede ser beta alta más el desarme de una narrativa, pero no lo verifiqué. Baja la convicción.

## 4. Escenarios (horizonte común: dic-2029, 3 años; métrica: EBITDA FY2029 en USD, EV/EBITDA)

Supuestos comunes:
- Caja de partida $213,5M y deuda $119,1M al 3T26. Ignoro el 4T26 (guidance desconocido).
- Base de ventas FY26E ~$1.206M (estimado).
- Amortización de deuda $6,25M por año; interés 7,5%.
- D&A ~$33M por año; impuesto 15% (Ichor está domiciliada en Caimán con operaciones en Asia; tasa no verificada).
- Capital de trabajo del 15% de las ventas incrementales; el inventario actual sugiere que podría ser de 20-25%, lo que restaría ~$0,3-0,6 por acción al base.
- SBC: +0,5M acciones netas por año, de 37,58M a **39,08M** en 2029. Sin recompras.

### BULL (probabilidad 20%): ola de fabs de IA/HBM/GAA con ganancia de contenido

**Supuestos:**
- Ventas FY27/28/29: $1.400M / $1.650M / $1.900M (~16% CAGR desde FY26E).
- Margen EBITDA: 10,5% / 11,5% / 12,5%. El 12,5% supera el récord de 10,6% y es **expansión**, no normalización. Exige que los componentes propietarios lleven el margen bruto a ~19-20%.
- **EBITDA FY29: $237,5M.**

**Flujos:**

| | 2027 | 2028 | 2029 |
|---|---|---|---|
| FCF | $51,2M | $72,0M | $105,5M |

- FCF acumulado: **$228,8M**. Caja neta en 2029: **$323M**.
- Sin emisión nueva y sin deuda nueva (solo la amortización programada).

**Valuación:** múltiplo 11x, prima porque el margen y el crecimiento se acercan al rango de los proveedores de componentes. EV $2.612M → equity $2.936M → **$75,1 por acción** (+164%, CAGR 38%).

**Ancla de probabilidad:** la tasa base gr_sales_20_3y (~22%) es para ≥20% de crecimiento. El 16% es una vara algo más baja, pero se combina con expansión de margen sostenida (margin_expand_5y ~20%). El 20% es juicio propio, con confianza media-baja.

### BASE (probabilidad 50%): digestión en 2027 y luego crecimiento con WFE a margen mid-cycle alto

**Supuestos:**
- Ventas: $1.250M / $1.350M / $1.450M.
- Margen: 9,0% / 9,5% / 10,0%.
- **EBITDA FY29: $145,0M.**

**Puente contra el récord** ($121M de FY22 sobre $1.280M de ventas):
- +$15,8M por volumen. Las ventas suben 13%, atribuible al crecimiento secular de WFE por la mayor intensidad de capital de los nodos avanzados. El dato macro de WFE no lo verifiqué; es de memoria.
- +$7,2M por margen: 10,0% contra 9,5%, dentro del máximo histórico de 10,6% de FY18. Lo justifica el mix propietario ya visible en el margen bruto del 3T (16%), aunque no esté probado como estructural.
- Ni cuota ni apalancamiento extraordinario.

**Flujos:**

| | 2027 | 2028 | 2029 |
|---|---|---|---|
| FCF | $48,9M | $51,3M | $62,9M |

- FCF acumulado: **$163,1M**. Caja neta en 2029: **$257,5M**.
- Sin emisión nueva.

**Valuación:** múltiplo **9x**, en el medio del rango histórico de Ichor y UCTT. No pude verificar los múltiplos actuales de los comparables; uso rangos de memoria de ~7-12x para UCTT y ~13-18x para MKSI/AEIS. La diferencia con estos últimos se explica porque su margen bruto (~45%) y su ROIC son mucho mayores. EV $1.305M → equity $1.562M → **$40,0 por acción** (+40%, CAGR 11,9%).

### BEAR (probabilidad 30%): la tesis falla, con un bajón de WFE como 2023-24, pérdida de contenido o internalización

**Supuestos:**
- Ventas: $950M / $820M / $850M (anclado a FY23 $811M y FY24 $849M).
- Margen: 3,5% / 2,0% / 3,0% (FY24 2,7%; FY25 negativo).
- **EBITDA FY29: $25,5M** (los peores años reales: FY23 $24M, FY24 $23M).

**Flujos:**

| | 2027 | 2028 | 2029 |
|---|---|---|---|
| FCF | +$34,2M | +$2,4M | −$12,5M |

- En 2027 el FCF es positivo por la liberación de ~$38M de capital de trabajo.
- FCF acumulado: **+$24M**. Caja neta en 2029: **$119M**.
- No requiere emisión, salvo que haya M&A.
- Refinanciación: si el term loan se refinancia al 10%, son ~$3M más por año. No cambia la solvencia.

**Valuación:** múltiplo 15x, porque el EBITDA de piso se valúa alto. Equivale a ~0,45x ventas, en línea con la valuación de piso observada históricamente, no verificada. Descompresión incluida. EV $383M → equity $501M → **$12,8 por acción** (−55%, CAGR −23%). Es consistente con el patrimonio tangible de ~$13 por acción.

**Estrés operativo y financiero combinado (test de liquidez):** caída de ventas del 30%, EBITDA de ~$16M, refinanciación al 10%, sin acceso a capital. La caja mínima proyectada se mantiene **por encima de ~$200M** porque el inventario se libera. El riesgo del bear es **pérdida de valor**, no de solvencia.

**Ancla de probabilidad del bear:** Ichor tuvo dos caídas de ventas de 25% o más en 8 años (FY19 −25%, FY23 −37%). El sector ya cae ~25% por dudas sobre el capex de IA, y hay controles de exportación. Tasa base: **sin_muestra**; juicio propio, confianza baja-media.

### Retorno

- **Valor esperado por acción:** 0,2×75,1 + 0,5×40,0 + 0,3×12,8 = **$38,9** → **CAGR del valor esperado: 10,9%**.
- **Promedio ponderado de los CAGR por escenario: 6,6%.**
- **Distribución:** +164% / +40% / −55%.
- **Pérdida permanente en el bear: −55%.**
- **Contra el hurdle de 15%** (asumido; ajustar si el IPS usa otro): el CAGR del valor esperado queda **por debajo** del hurdle. La asimetría es aproximadamente 1:1 en dólares (bull +$46,6 contra bear −$15,7, pero ponderados +$9,3 contra −$4,7).

## 5. Futuro / invertibilidad

**Arquetipo:** cíclico (proveedor semicap de bajo margen), no un compounder. La "inflexión" ya ocurrió en 2026 (margen bruto 5% → 16%, ventas +37%). Lo que importa ahora es la **durabilidad del margen en la próxima digestión** y la conversión a caja.

**Primer hito verificable (≤12m):**
1. Que el margen bruto no-GAAP se sostenga en 15% o más con ventas planas.
2. Que el flujo operativo vuelva a ser positivo (liberación de inventario) en el 1S27.

La validación de un tercero la dan las órdenes y el guidance de Lam y AMAT, y el WFE 2027 (consenso no verificado).

**Financiamiento:** caja propia de $213,5M. No depende de una nueva emisión en el base. El shelf sigue activo, con riesgo de emisión oportunista si el precio rebota.

**Test de atraso:** si todo sale bien pero dos años más tarde (la digestión dura hasta 2028 y el base llega en 2031), el valor de 2029 se acerca al bear-base. Con EBITDA FY29 de ~$110M × 9x + $200M de caja neta → ~$30,5 por acción, un **CAGR de ~2%** a 3 años. El capital no se pierde, pero el costo de oportunidad es total.

**Supuesto crítico:** que el margen bruto de ~16% sea en parte **estructural** (mix propietario) y no solo absorción de costos fijos en el pico. Si en la próxima baja el margen bruto vuelve a 9-12% como en FY24-25, el mid-cycle cae a ~$70M y el base no se sostiene.

## 6. Riesgos / red flags

- **Concentración de clientes** (Lam/AMAT). El dato de 2026 no está verificado.
- **Quema de capital de trabajo** de −$73M en 9M26 en plena subida, y FCF negativo tres años seguidos (FY25 −$6M y FY26 negativo). La calidad de la ganancia es baja hasta que el inventario se convierta en caja.
- **Dilución:** 9,3% en 12 meses por el ATM, con un shelf S-3ASR abierto.
- **Controles de exportación** a China y sensibilidad al capex de IA (reportes sobre OpenAI). Tasas: probable suba de la Fed.
- **Brechas informativas:**
  - guidance del 4T26 desconocido;
  - causa del pico de $113 y de la caída del −75% contra el sector −25% no explicadas del todo;
  - posible exposición espacial mencionada en la prensa, no verificada;
  - TTM de EBITDA y de ventas estimados;
  - múltiplos de comparables de memoria;
  - términos del revolver desconocidos.
- **Serie histórica no homogénea:** M&A e impairments en FY23-25.
- **Volatilidad:** el movimiento diario típico es de ~3,4% y hubo tres caídas de 12-16% en noviembre. El ADV de $36,5M da liquidez suficiente para un tamaño satélite.

## 7. COMPROMISOS

**Escenarios** (horizonte común dic-2029; métrica EBITDA FY2029 en USD; EV/EBITDA):
- **Bull:** EBITDA **$237.500.000**, múltiplo **11x**, probabilidad **20%**, **$75,1 por acción**. Flujos: FCF acumulado +$228,8M; emisión futura 0; deuda solo la amortización ($18,75M); recompras 0; SBC +1,5M acciones (39,08M finales).
- **Base:** EBITDA **$145.000.000**, múltiplo **9x**, probabilidad **50%**, **$40,0 por acción**. Flujos: FCF acumulado +$163,1M; emisión 0; amortización $18,75M; SBC +1,5M acciones.
- **Bear:** EBITDA **$25.500.000**, múltiplo **15x**, probabilidad **30%**, **$12,8 por acción**. Flujos: FCF acumulado +$24M (con liberación de capital de trabajo); emisión 0; refinanciación a mayor tasa absorbible; SBC +1,5M acciones.
- **Retorno:** valor esperado **$38,9** → CAGR del valor esperado **10,9%**; promedio ponderado de los CAGR **6,6%**; pérdida permanente del bear **−55%**; hurdle asumido 15%.
- **Tasa base de P(bull):** gr_sales_20_3y como referencia, ajustada por criterio propio (confianza media-baja). Bear: sin_muestra.

**Falsadores:**
- **DURO:** ingresos FY2027 (10-K, ~feb-2028) **< $1.050M**. Mi base exige $1.250M y mi bear asume $950M, así que por debajo de $1.050M el base ya está descartado.
- **DURO secundario:** margen bruto no-GAAP FY2027 **< 13%** (3T26 = 16,0%; la vara externa es el récord histórico de 17%).
- **BLANDO:** que el crecimiento de ingresos de Ichor en 2027 quede más de 15 puntos por debajo del de los ingresos de sistemas de Lam Research AND que el margen de Ichor caiga mientras el de UCTT se mantiene. Esta condición indicaría pérdida de contenido o cuota.

**Clasificación:** **watchlist**. Es un cíclico de bajo margen, con FCF negativo y dependiente de emisiones para su caja neta, con brechas informativas materiales y un CAGR del valor esperado de 10,9%, por debajo del hurdle asumido. Pasaría a satélite si el falsador se aleja (flujo operativo positivo con margen bruto ≥15% en el 1S27).

**Arquetipo:** cíclico (proveedor semicap/WFE). La métrica obligatoria es EV/EBITDA mid-cycle: **~10,2x** sobre un mid-cycle de $96M, con un rango de **8,1x** (sobre el récord de $121M) a **~17x** (sobre el promedio de 8 años de $57M).

**Factores comunes:** capex WFE/semicap (Lam y AMAT); capex de IA/hyperscalers y memoria HBM; controles de exportación a China; beta alta al Nasdaq y SOX; tasas. Correlación alta con UCTT, MKSI, AEIS, LRCX y AMAT.

**Convicción: 0,35.** La recuperación operativa está verificada en primarios (3T26: ventas $328,7M, +37%; margen bruto 16%). Pero:
- falta el guidance del 4T26;
- la caída del −75% no está explicada del todo;
- la caja neta proviene de emisión y no de flujo;
- el EBITDA run-rate ya está en el récord histórico, así que el base depende de que el margen sea estructural, algo que todavía no está demostrado.

## 3. Dossier extraído (Turno 2)

- **negocio_y_posicion:** Ichor fabrica subsistemas de entrega de fluidos y componentes de precisión para fabricantes de equipos de semiconductores (WFE). Es en la práctica un fabricante por contrato para Lam y AMAT; el dato de concentración de 2026 NO está verificado y viene de 10-K previos. El poder de negociación está en el cliente: el margen bruto fue 9–17% en 8 años (FY25 9%, FY22 17% récord), contra ~40%+ de MKSI/AEIS (de memoria, no verificado). El margen bruto no-GAAP subió de 5,1% (3T25) a 16,0% (3T26) por mix propietario, pero sigue bajo el récord de 17%: no hay evidencia de cambio estructural. Comparable directo: UCTT. Reinversión dominante: capital de trabajo (inventario $330,2M).
- **valuacion_que_exige_el_precio:** A $28,50 (EV $977M) el mercado paga ~7,9x el EBITDA GAAP run-rate del 3T (~$124M, igual al récord histórico) y ~10,2x mi mid-cycle de ~$96M (ventas ~$1.200M × 8%). Descuenta que el 3T es un pico cíclico y que sigue una digestión. P/E run-rate ~11–13x; NTM base ~18x GAAP; EV/EBITDA TTM ajustado ~13x (estimado, 4T25 y 1T26 no verificados). El precio está −74,9% del máximo de 52s ($113,58). El consenso NTM es desconocido.
- **conviccion_0_1:** 0.35
- **tesis_claims_soporte:** ['C1', 'C2', 'C3', 'C5', 'C6', 'C9']
- **bull:** {'tesis': 'Ola de fabs de IA/HBM/GAA con ganancia de contenido: ventas $1.900M en FY29 (~16% CAGR) y margen EBITDA 12,5%, por encima del récord de 10,6% (expansión, no normalización). Exige que los componentes propietarios lleven el margen bruto a ~19-20%. EBITDA FY29 $237,5M a 11x → ~$75,1/acción (+164%).', 'supuestos': ['Ventas FY27/28/29: $1.400M / $1.650M / $1.900M', 'Margen EBITDA 10,5% / 11,5% / 12,5%', 'FCF acumulado $228,8M; caja neta 2029 $323M; sin emisión', 'Múltiplo 11x por convergencia parcial a proveedores de componentes', 'SBC +1,5M acciones (39,08M finales)'], 'contraste_con_calculadoras': 'El precio de $28,50 implica ~7,9x el EBITDA run-rate; el bull exige un EBITDA ~1,9x el run-rate actual, con margen sobre el récord. Ancla de P(bull): gr_sales_20_3y (~22%) para ≥20% de crecimiento; el 16% es una vara más baja pero con expansión de margen. P=20% es juicio propio, confianza media-baja.', 'evidencia': []}
- **bear:** {'tesis': 'Un bajón de WFE como 2023-24, pérdida de contenido o internalización por Lam/AMAT devuelve el margen bruto a 9-12% y el EBITDA a los peores años reales ($23-24M). El 16% de margen bruto sería absorción de costos fijos en el pico, no mix estructural. El riesgo es pérdida de valor, no solvencia.', 'supuestos': ['Ventas $950M / $820M / $850M (ancladas a FY23 $811M y FY24 $849M)', 'Margen EBITDA 3,5% / 2,0% / 3,0% → EBITDA FY29 $25,5M', 'Múltiplo 15x sobre EBITDA de piso (~0,45x ventas) → ~$12,8/acción (−55%)', 'FCF acumulado +$24M (liberación de ~$38M de capital de trabajo en 2027)', 'Sin emisión; refinanciación al 10% absorbible; estrés −30% de ventas mantiene caja >~$200M'], 'contraste_con_calculadoras': 'El valor del bear (~$13) coincide con el patrimonio tangible de ~$13/acción (aprox., intangibles no verificados). La pérdida permanente estimada es −55% desde $28,50. La tasa base del bear es sin_muestra: dos caídas de ventas ≥25% en 8 años (FY19 −25%, FY23 −37%).', 'evidencia': []}
- **falsador:** {'afirmacion': 'Si los ingresos FY2027 (10-K, ~feb-2028) quedan por debajo de $1.050M, el escenario base ($1.250M) queda descartado: el bear asume $950M.', 'fecha_limite': '2028-02-29', 'que_lo_mataria': 'Ingresos FY2027 < $1.050M, o pérdida de contenido frente a Lam/UCTT (crecimiento de Ichor >15 pts por debajo de los sistemas de Lam y margen cayendo mientras el de UCTT se sostiene).', 'id': 'F-ICHR-REV-2027', 'vara_externa': {'tipo': 'competitivo', 'metrica': 'Crecimiento de ingresos 2027 de ICHR vs ingresos de sistemas de Lam Research, y margen vs UCTT', 'umbral': 'Brecha de más de 15 puntos por debajo de Lam, con margen de ICHR cayendo mientras el de UCTT se mantiene', 'comparador': 'Lam Research (cliente) y Ultra Clean (UCTT, comparable directo)', 'fuente_medicion': '10-K FY2027 de Ichor, Lam y UCTT en sec.gov', 'accion_si_dispara': 'Despertar al PM: revisar hacia el bear (pérdida de contenido/cuota)', 'no_aplica': False, 'razon_no_aplica': ''}, 'metrica': 'revenue', 'operador': '<', 'umbral': 1050000000.0, 'tipo': 'DURO', 'consecuencia': 'REVISION'}
- **escenarios numéricos:**
    - {'nombre': 'bull', 'metrica_terminal': 237500000.0, 'tipo_metrica': 'ebitda', 'multiplo_salida': 11.0, 'margen_terminal_pct': 12.5, 'anios': 3, 'prob': 0.2, 'ancla_tasa_base': 'gr_sales_20_3y', 'fcf_cumulative': 228800000.0, 'new_equity_proceeds': 0.0, 'new_equity_shares': 0.0, 'new_debt': 0.0, 'debt_repaid': 18750000.0, 'distributions': 0.0, 'buyback_shares': 0.0, 'dilucion_sbc': 0.04}
    - {'nombre': 'base', 'metrica_terminal': 145000000.0, 'tipo_metrica': 'ebitda', 'multiplo_salida': 9.0, 'margen_terminal_pct': 10.0, 'anios': 3, 'prob': 0.5, 'ancla_tasa_base': None, 'fcf_cumulative': 163100000.0, 'new_equity_proceeds': 0.0, 'new_equity_shares': 0.0, 'new_debt': 0.0, 'debt_repaid': 18750000.0, 'distributions': 0.0, 'buyback_shares': 0.0, 'dilucion_sbc': 0.04}
    - {'nombre': 'bear', 'metrica_terminal': 25500000.0, 'tipo_metrica': 'ebitda', 'multiplo_salida': 15.0, 'margen_terminal_pct': 3.0, 'anios': 3, 'prob': 0.3, 'ancla_tasa_base': 'sin_muestra', 'fcf_cumulative': 24000000.0, 'new_equity_proceeds': 0.0, 'new_equity_shares': 0.0, 'new_debt': 0.0, 'debt_repaid': 18750000.0, 'distributions': 0.0, 'buyback_shares': 0.0, 'dilucion_sbc': 0.04}
- **caja_neta_terminal:** 257500000.0 · **dilucion_esperada_pct:** 0.04
- **underwriting:** {'arquetipo_propuesto': 'ciclica', 'arquetipo_confirmado': 'ciclica', 'override_razon': None, 'metrica_obligatoria_nombre': 'EV/EBITDA mid-cycle (mid-cycle ~$96M = ventas ~$1.200M × 8%)', 'metrica_obligatoria_bajo': 8.1, 'metrica_obligatoria_alto': 17.0, 'banda_inputs': {}, 'precio_referencia': 28.5, 'financing_gap': None, 'permanent_loss_mechanism': 'Una digestión de WFE tipo 2023-24 con el margen bruto volviendo a 9-12% (el 16% sería absorción de costos fijos en el pico) llevaría el EBITDA a ~$25M; con múltiplo de piso el valor queda en ~$13/acción (−55%), más una posible re-emisión del shelf a precios bajos.', 'status': 'INCOMPLETE'}

## 4. Claims (con procedencia)

### `C1` **[CENTRAL]** · central · confirmed_by_filing
- **contenido:** Caja y equivalentes de $213,5M al 26-sep-2026.
- **url:** https://www.sec.gov/Archives/edgar/data/1652535/000165253526000078/ichr-20260925.htm
- **cited_text:** Cash and cash equivalents 213,503
- **source_date:** 2026-11-03 · known_at: 2026-11-03

### `C2` **[CENTRAL]** · central · confirmed_by_filing
- **contenido:** Ingresos del 3T26 de $328,7M (+37% interanual según el memo).
- **url:** https://www.sec.gov/Archives/edgar/data/1652535/000165253526000078/ichr-20260925.htm
- **cited_text:** Net sales 328,699
- **source_date:** 2026-11-03 · known_at: 2026-11-03

### `C3` **[CENTRAL]** · central · confirmed_by_filing
- **contenido:** Resultado operativo GAAP del 3T26 de +$22,8M.
- **url:** https://www.sec.gov/Archives/edgar/data/1652535/000165253526000078/ichr-20260925.htm
- **cited_text:** Operating income 22,810
- **source_date:** 2026-11-03 · known_at: 2026-11-03

### `C4` · soporte · confirmed_by_filing
- **contenido:** Inventarios de $330,2M al 3T26; la reinversión dominante es capital de trabajo.
- **url:** https://www.sec.gov/Archives/edgar/data/1652535/000165253526000078/ichr-20260925.htm
- **cited_text:** Inventories, net 330,242
- **source_date:** 2026-11-03 · known_at: 2026-11-03

### `C5` **[CENTRAL]** · central · confirmed_by_filing
- **contenido:** Ichor completó un ATM de $200M en el 2T26: vendió 2.478.275 acciones a un promedio de $80,70 y recibió $195,4M netos. La suba de caja del año proviene de emisión, no de flujo.
- **url:** https://www.sec.gov/Archives/edgar/data/1652535/000165253526000069/ichr-20260626.htm
- **cited_text:** sold 2,478,275 shares ... average price of $80.70 ... net proceeds $195.4 million
- **source_date:** 2026-08-04 · known_at: 2026-08-04

### `C6` **[CENTRAL]** · central · confirmed_by_filing
- **contenido:** FY2025: flujo operativo +$29,9M y capex $36,2M, FCF −$6,3M; en 9M26 el FCF acumulado es ≈ −$73M (cálculo del memo sobre 10-Qs).
- **url:** https://www.sec.gov/Archives/edgar/data/1652535/000165253526000004/ex-991_25q4xearningsprerel.htm
- **cited_text:** Net cash provided by operating activities 29,886; purchases of property and equipment 36,169
- **source_date:** 2026-02-20 · known_at: 2026-02-20

### `C7` · soporte · confirmed_by_filing
- **contenido:** Acciones en circulación 37,58M al 3T26 vs 34,38M un año antes (dilución realizada 9,28%).
- **url:** https://www.sec.gov/Archives/edgar/data/1652535/000165253526000078/ichr-20260925.htm
- **cited_text:** 37,576,306 shares outstanding
- **source_date:** 2026-11-03 · known_at: 2026-11-03

### `C8` · soporte · confirmed_by_filing
- **contenido:** Patrimonio neto $887,9M, del cual goodwill $335,4M.
- **url:** https://www.sec.gov/Archives/edgar/data/1652535/000165253526000078/ichr-20260925.htm
- **cited_text:** Total shareholders' equity 887,928; Goodwill 335,402
- **source_date:** 2026-11-03 · known_at: 2026-11-03

### `C9` **[CENTRAL]** · central · company_statement
- **contenido:** El margen bruto no-GAAP del 3T26 fue 16,0% (14,1% en 2T26, 5,1% en 3T25), según la empresa; todavía bajo el récord histórico de ~17%.
- **url:** https://www.businesswire.com/news/home/20261102404580/en/Ichor-Holdings-Ltd.-Announces-Third-Quarter-2026-Financial-Results
- **cited_text:** Non-GAAP gross margin 16.0%
- **source_date:** 2026-11-02 · known_at: 2026-11-02

### `C10` · soporte · analyst_prior
- **contenido:** EBITDA proxy (op income + D&A) histórico: promedio 8 años $57M, récord $121M (FY22), peores años FY23 $24M y FY24 $23M; serie no homogénea por M&A e impairments.
- **url:** 
- **cited_text:** 
- **source_date:** 2026-12-16 · known_at: 2026-12-16

### `C11` · soporte · media_report
- **contenido:** La acción cayó 16% el 24-nov junto al sector semicap (LRCX, AMAT, KLAC −7% a −10%) por dudas sobre el gasto en IA; el sector cayó ~25% desde octubre.
- **url:** https://www.gurufocus.com/news/9217579/ichor-holdings-ichr-shares-drop-16-amid-semiconductor-equipment-sector-selloff
- **cited_text:** Ichor Holdings shares drop 16% amid semiconductor equipment sector selloff
- **source_date:** 2026-11-24 · known_at: 2026-11-24


## 5. Citas NATIVAS de web_search (lo que realmente devolvió la búsqueda)


## 6. Fuentes (URLs)

- https://finance.yahoo.com/markets/stocks/articles/ichor-holdings-ltd-announces-third-210500095.html
- https://www.businesswire.com/news/home/20261102404580/en/Ichor-Holdings-Ltd.-Announces-Third-Quarter-2026-Financial-Results
- https://www.nasdaq.com/press-release/ichor-holdings-ltd-announces-third-quarter-2026-financial-results-2026-11-02
- https://www.gurufocus.com/news/9163125/ichor-holdings-ltd-reports-q3-2026-earnings-gaap-eps-of-055-exceeds-estimates-revenue-of-3287m-slightly-misses-expectations
- https://www.investing.com/news/transcripts/earnings-call-transcript-ichor-tops-profit-views-in-q3-2026-as-stock-steadies-93CH-4993054
- https://www.earningswhispers.com/epsdetails/ICHR
- https://stocksavvy.ai/filings/ichor-holdings-ltd-nasdaq/ichor-holdings-reports-strong-q3-2026-growth
- https://stocksavvy.ai/filings/ichor-holdings-ltd-nasdaq/ichor-holdings-reports-strong-q3-growth-and-profitability
- https://tickeron.com/blogs/ichor-holdings-ichr-delivers-strong-q3-turnaround-with-revenue-up-37-26704/
- https://www.chartmill.com/news/ICHR/Chartmill-57507-Ichor-Holdings-NASDAQICHR-Q3-Earnings-Beat-and-Margin-Expansion-Drive-43-After-Hours-Surge
- https://www.gurufocus.com/news/9217579/ichor-holdings-ichr-shares-drop-16-amid-semiconductor-equipment-sector-selloff
- https://seekingalpha.com/news/4675310-tech-plunge-pushes-ichor-holdings-down-15
- https://finance.yahoo.com/markets/stocks/articles/why-ichor-holdings-ichr-stock-203123402.html
- https://www.gurufocus.com/news/9241091/ichor-holdings-ltd-ichr-stock-down-66-now-undervalued-gf-score-83100
- https://kalkine.com/news/technology/ichor-holdings-nasdaqichr-stock-falls-55-pre-market-today-as-chip-equipment-shares-slide-on-ai-spending-worries
- https://kalkine.com.au/news/technology/why-is-ichor-holdings-nasdaqichr-stock-down-13-in-us-trading-after-an-eps-beat-and-cut-price-targets
- https://tickeron.com/blogs/ichor-holdings-ichr-shares-drop-41-4-in-30-days-amid-semiconductor-equipment-selloff-48230/
- https://tickeron.com/blogs/ichor-holdings-ichr-shares-decline-48-over-30-days-despite-solid-q3-results-31739/
- https://tickeron.com/blogs/ichor-holdings-ichr-stock-slides-38-over-30-days-amid-semiconductor-equipment-weakness-24569/
- https://www.businesswire.com/news/home/20260803990655/en/Ichor-Holdings-Ltd.-Announces-Second-Quarter-2026-Financial-Results
- https://www.sec.gov/Archives/edgar/data/1652535/000165253526000046/ichor-prosupp424b5xatm.htm
- https://www.sec.gov/Archives/edgar/data/1652535/000165253526000069/ichr-20260626.htm
- https://www.sec.gov/Archives/edgar/data/1652535/000165253526000078/ichr-20260925.htm
- https://simplywall.st/stocks/us/semiconductors/nasdaq-ichr/ichor-holdings/news/ichor-holdings-ichr-taps-new-atm-equity-program-is-its-capit/amp
- https://www.minichart.com.sg/2026/05/19/ichor-holdings-ltd-enters-200-million-at-the-market-offering-sales-agreement-with-td-securities-stifel-needham-and-craig-hallum-7/
- https://www.stocktitan.net/sec-filings/ICHR/s-3asr-ichor-holdings-ltd-sec-filing-4946dac6618f.html
- https://www.stocktitan.net/sec-filings/ICHR/424b5-ichor-holdings-ltd-prospectus-supplement-debt-securities-97a128001dd5.html
- https://www.stocktitan.net/sec-filings/ICHR/8-k-ichor-holdings-ltd-reports-material-event-2159c5239cc3.html
- https://www.sec.gov/Archives/edgar/data/1652535/000165253526000004/ex-991_25q4xearningsprerel.htm
- https://in.investing.com/news/stock-market-news/earnings-call-transcript-ichor-tops-profit-views-in-q3-2026-as-stock-steadies-93CH-5673140
- https://www.theglobeandmail.com/investing/markets/markets-news/Tipranks/170312/ichor-holdings-charts-post-trough-recovery-in-2026/
- https://www.sec.gov/Archives/edgar/data/1652535/000156459021000986/ichr-ex991_6.htm
- https://www.investing.com/news/earnings/ichor-stock-gains-on-strong-q4-guidance-despite-revenue-miss-93CH-4992909
- https://www.tipranks.com/news/company-announcements/ichor-holdings-earnings-call-signals-stronger-growth-ahead
- https://kalkine.com/news/technology/ichor-holdings-nasdaqichr-stock-in-play-today-a-look-at-third-quarter-results-gross-margin-and-fourth-quarter-guidance
- https://www.marketbeat.com/instant-alerts/guidance-ichor-nasdaq-ichr-issues-q4-2026-earnings-guidance-2026-11-03/
- https://earningscalls.dev/transcripts/ichor-holdings-ltd_ichr_earnings_call_transcript_2026-11-02
