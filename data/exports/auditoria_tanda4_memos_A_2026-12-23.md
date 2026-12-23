# Auditoría tanda 4 — memos completos (A): INTR, CSU.TO, APLD, GNRC, VICR, TMDX, AAOI, ENS — 2026-12-23
> Memo del Turno 1 (PENSAR) de cada deep del goteo, tal cual quedó persistido. La ficha (números que ve el PM) sale del dossier del Turno 2 + el Verificador + el puente; ver el documento principal §2.


---

<!-- INTR: data/goteo/cola/INTR-ac5fcb3f8fb3/memo.md -->

# MEMO DE INVERSIÓN — INTER&CO (INTR) · deep fiel (banco digital brasileño, dual-class) · 2026-12-22

**Frescura:** 6-K 3T26 del 12-nov-2026 (EX-99.1 earnings release, accn 0001864163-26-000089, LEÍDO) + estados
financieros intermedios IFRS al 30-sep-2026 (6-K accn 0002070979-26-000296, LEÍDOS: balance, resultados, flujo,
patrimonio, nota 23 de acciones) + 20-F FY2025 (accn 0002070979-26-000185, estados auditados 2023-2025) + Owners' Day
2026 (6-K mayo) + 2T26 + barrido completo de los 16 6-K posteriores. Evidencia central: 40 días. Data pack 2026-12-22.

**Arquetipo: BANCO. El "FCF" de un banco NO es owner-FCF** (misma trampa que LMND, más fuerte): el flujo operativo
mezcla depósitos y préstamos (9M26 OCF −R$147,5M vs +R$7.894,8M en 9M25, sin que el negocio haya cambiado). Se valúa
a nivel EQUITY: utilidad neta atribuible × P/E, cruzado con P/B justificado por ROE. Moneda funcional BRL; el valor
para el accionista en USD depende del tipo de cambio (supuesto explícito por escenario).

**Correcciones al DATA PACK (críticas — el pack de INTR es de 2ª clase y en parte inaplicable a un banco):**
- **Acciones: el total económico es 441.543.223** = Clase A 325.822.548 + Clase B 115.720.675 (nota 23.a de los
  intermedios al 30-sep-2026; ambas clases con los mismos derechos económicos). El pack trae 325,8M (Yahoo = SOLO la
  Clase A) y 228,5M (XBRL de 2022, vencido). market_cap/precio = 441,5M **reconcilia exacto con el total** → no hay
  dilución oculta; el flag_shares_divergentes y el flag_market_cap_no_reconcilia son artefactos del dual-class.
- **"Último filing periódico 2022-05-02" es falso:** INTR presenta 20-F (FY2025 el 30-abr-2026) y estados intermedios
  IFRS por 6-K cada trimestre (3T26 el 12-nov-2026). El pack no los lee → flag_datos_viejos espurio, dilución 12m
  "0,0%" calculada sobre una ventana de 2021 (sin sentido).
- **Deuda neta / EV / EV-ventas del pack NO aplican a un banco:** "long_term_debt" $3.807M y "liquidez" $1.304M de
  Yahoo no reconcilian con el balance IFRS (depósitos R$59.431M, letras emitidas R$17.788M, caja R$4.186M). Los
  depósitos y las letras son la MATERIA PRIMA del banco: su costo ya está restado en la utilidad neta. Por eso la deuda
  neta del pack se neutraliza: **reclasificación de la deuda neta del pack: $2.503.201.480 (funding bancario cuyo costo ya está en la utilidad neta; el puente es a nivel equity)**.
- **Revenue/operating income del pack no son IFRS:** revenue FY2025 del pack $1.232M vs "Revenues" IFRS R$8.401M
  (implicaría un tipo de cambio de ~6,8, absurdo); gross_profit = 0 (no existe en un banco). No uso esos números.

**Barrido de eventos materiales (los 16 del pack + anteriores relevantes; cito o descarto cada uno):**
- **6-K 12-nov (x2): resultados 3T26 + estados intermedios** → base de este memo (abajo).
- **6-K 19/20-oct y 1-dic: compra del 39,75% de Inter Seguros a Wiz por R$409.487.500 (+CDI), cerrada el
  1-dic-2026** → Banco Inter queda con el 100%. Salida de caja POSTERIOR al balance de sep: la declaro como ajuste del
  balance (abajo); a cambio, la utilidad atribuible deja de ceder la porción minoritaria (el interés minoritario total
  restó R$67,1M en 9M26; el desglose de Inter Seguros no está publicado → mejora de utilidad atribuible no cuantificada
  con precisión, del orden de R$50-80M/año, **inferencia**).
- **6-K 3-dic: emisión de letras subordinadas R$350,1M** (Tier I perpetua R$150M + Tier II R$200,1M), +0,7pp de
  Basilea. Y **6-K 17-jul: Tier II R$300M**, +0,6pp. Capital NO común (deuda subordinada computable): no diluye al
  común; su costo va en la utilidad. Términos de absorción de pérdidas no detallados en los 6-K (no verificado).
- **6-K 2/8/16-sep, 19-oct, 10 y 16-nov: discontinuación del programa de BDR Nivel II (INBR32)** por decisión de la
  CVM: los tenedores que no eligieron fueron a una "Sales Facility" → **12.281.668 acciones Clase A vendidas en
  Nasdaq entre el 21-oct y el 9-nov a US$5,0201 promedio**. Flujo vendedor TÉCNICO (2,8% del total) en plena caída;
  terminado. No cambia fundamentos.
- **6-K 9-sep (y 22-may, 16-jul): Squadra** (gestora brasileña de valor) pasó de 32.806.391 títulos (10,07% de la
  Clase A, mayo) a 9,80% (julio) y a **16.056.009 (4,93%, sep)** → vendió ~16,8M de acciones. Señal de un inversor
  informado saliendo ANTES de la elección; no conozco su motivo (no inventado).
- **6-K 13-oct: cambio de estructura gerencial** (Alexandre Riccio COO + vicepresidente ejecutivo del directorio;
  Francisco Santos, ex CEO de Midway, Chief Growth Officer). Sin impacto cuantificable.
- **6-K 20-ago: sesión sobre consignado privado con JPM** (TAM; el producto que hoy empuja la mora). Contexto, abajo.
- **6-K 5-ago (x2): resultados 2T26** ("superamos la neutralidad de capital": el crecimiento se financia con
  utilidades). Contexto.
- Anteriores: 5-jun licencia de la sucursal en Florida (5,5M clientes globales a migrar); Owners' Day (mayo);
  dividendo de R$259,6M pagado el 2-mar-2026. **Recompras: ninguna en 2026** (R$27,1M en 2025). **Forms 4 dic:** el
  CFO compró 37.939 acciones a $3,9753 (14-dic); el CIO vendió 10.000 (7 y 10-dic). Inmateriales.

---

## 1. Negocio y posición

Banco digital full-service (cuenta, Pix, tarjetas, crédito, inversiones, seguros, marketplace) con **46,8M de clientes,
27,1M activos** (3T26), controlado por la familia Menin (Clase B = ~78% de los votos, 20-F). Gana por (a) **spread** —
fondeo barato y estable: **costo de fondeo 70% del CDI** gracias a depósitos a la vista/ahorro de una base masiva —
contra una cartera ampliada de **R$58,1B (+25% a/a)**, sesgada a crédito garantizado (inmobiliario/home equity +37%,
consignado público, consignado privado R$3,1B +147%, PYME/Pronampe) más tarjeta (+18%, desacelerada a propósito); y
(b) **fees** (intercambio, seguros, inversiones; 22% del ingreso neto). Captura de valor: en el crédito brasileño el
cuello es el FONDEO y el CANAL; los 5 grandes bancos perdieron 7-14pp de cuota en 2019-2026 (sesión con JPM ago-2026, datos
BCB; declaración de la empresa) y Inter compite con costo de servir R$13,3/mes por activo (estable) y ARPAC neto récord
R$35,6 (+7%). Ventaja: escala de fondeo + costo de servir digital; NO es un moat exclusivo — Nubank (comparable
directo, mucho mayor, ROE ~28%, P/B ~4,3x vía Morningstar, vigencia no comprobada), Mercado Pago, PicPay, C6 y los
incumbentes compiten en lo mismo. **Respuesta de la oferta:** el crédito garantizado digital (consignado privado desde
mar-2025 vía plataforma del gobierno) es un mercado nuevo donde entran todos → la renta se compite.

**Lo que distingue a Inter de un banco mediocre se ve en la serie:** índice de eficiencia de 62,4% (1T23) a **41,9%
(3T26)**; ROE de 0,7% (1T23) a **15,8% (3T26)**; utilidad atribuible R$302M (2023) → R$907M (2024) → R$1.312M (2025)
→ R$1.241M en 9M26 (+32%). **Lo que lo distingue de uno excelente (todavía): el ROE 15,8% apenas supera la Selic
(13,75%)** — un ROE ~16% no crea valor con un costo del equity en BRL de ~17-18%; los bancos que el mercado premia
(Itaú ~21-22% de ROE a P/B ~2,1x; Nubank ~28% a ~4,3x; ambos vía agregadores, vigencia no comprobada) ganan bastante
más que su costo de capital. **Contrafáctico:** el crecimiento de clientes no es la tesis; la tesis es si el ROE puede
pasar de ~16% a 20%+ (la dirección apunta a 26-30% a mediano plazo en el Owners' Day) SIN que el costo del riesgo se
coma el apalancamiento operativo. **Reinversión:** retiene ~80% de la utilidad (dividendo ~20%: R$203,6M sobre 2024,
R$259,6M sobre 2025) y la despliega en cartera creciendo 20-25%/año (guía del call 3T26) a un ROE incremental que hoy
es ~16%; el 20-F dice que la intención es retener la mayor parte de las utilidades para crecer.

## 2. Funding y calidad financiera (por FLUJO de capital, que es lo que importa en un banco)

- **Generación de capital:** utilidad atribuible TTM R$1.615,5M (4T25 R$374,4M + 9M26 R$1.241,1M). Patrimonio
  atribuible R$11.045,3M al 30-sep (BVPS R$25,02; tangible ~R$20,1 tras intangibles de R$2.177M). Basilea **15,6%**
  (Banco Inter S.A., sep-26; core ~12,2%) + **exceso de capital de R$2,6B en la holding**. Mínimo regulatorio total
  ~10,5% (8% + colchón de conservación; no leído en el filing, no verificado) → ~5pp de holgura.
- **¿Se autofinancia?** Con utilidad TTM ~R$1,6B y patrimonio ~R$11B, el patrimonio crece ~12-15%/año reteniendo el
  80%; la cartera crece 20-25% → el apalancamiento sube (la empresa lo planea: de 9,6x a ~11x, Owners' Day) y se
  complementa con capital subordinado: **R$650M de Tier I/II emitidos en 2026** (jul R$300M + dic R$350,1M). La
  "neutralidad de capital" que declara la empresa (2T26) es real en el sentido de que NO emite acciones comunes; pero
  el crecimiento consume la holgura y requiere deuda subordinada. **No hay emisiones de acciones comunes desde 2023
  salvo planes de incentivo** (221.560 acciones en 2026).
- **Disponibilidad real / liquidez:** caja R$4.186M + depósitos en el BCB R$8.825M + títulos R$30.340M sobre activos
  de R$107.234M → balance muy líquido (el riesgo no es de liquidez sino de crédito y de capital). Fondeo: depósitos de
  clientes R$59.431M + letras emitidas R$17.788M + depósitos de bancos R$14.842M.
- **Calidad del crédito (el punto débil):** mora >90 días **5,3%** (sube desde 4,4% en 3T25), costo del riesgo all-in
  **5,9%** (vs 4,6-5,4% en 2024-25), cobertura 135% (bajó de 146%). Impulsores: consignado privado (operativa: el
  empleado cambia de empleador; re-vinculación automática desde sep; formación de mora del consignado privado bajó a
  3,2% desde 4,9% en el trimestre, según el CFO en el call) y tarjeta. Mora temprana 15-90 días bajó 4,5%→4,2% (señal
  de pico, declaración de la empresa). La dirección señala costo del riesgo ~6% hacia adelante.
- **Owner-FCF de un banco = utilidad − capital retenido para crecer los activos ponderados por riesgo.** Hoy lo
  efectivamente distribuido es el dividendo (~20% de la utilidad). Ese es el FCF que uso en los escenarios (sale como
  dividendo cobrado), no el OCF contable.
- **Tasa efectiva de impuestos baja (13% en 3T26: R$68,5M sobre R$513,6M)** por intereses sobre capital propio y
  estructura de holding; la LC 224/2025 subió impuestos a financieras/fintechs (detalle de su efecto en Inter no
  verificado) → riesgo fiscal adicional en el bear.

## 3. Valuación que exige el precio

- **Precio $4,045; −61% desde el máximo 52s de $10,36; mínimo $3,58.** USD/BRL ~5,65 (5,68 el 9-dic según Rio Times;
  ~5,64 el 21-dic según Trading Economics vía buscador) → **R$22,85 por acción**. Market cap $1.786M (441,5M acciones).
- **Múltiplos:** P/B **0,91x** (BVPS R$25,02) · P/TBV ~1,14x · **P/E TTM 6,2x** (utilidad TTM R$1.615,5M = R$3,66 por
  acción) · P/E sobre el run-rate del 3T (R$425M×4) 5,9x · **P/E 2027 consenso ~5,1x** (Yahoo: EPS 2027 $0,79, 9
  analistas; revenue 2027 R$12,75B). EV/EBITDA no aplica (banco). Dividend yield ~2,5%.
- **Explicación del −61% (movimiento >30% en 6 meses):** (1) el rally previo de ~150% llevó a la acción a ~$10
  (Citi lo cita al bajar a Neutral, 18-may-2026, precio objetivo $12→$6,50, por costo del riesgo y gastos); (2)
  **7-may-2026: resultados 1T26 con mora en alza → −14,5% a $7,50** (Rio Times); (3) jul-sep: Squadra vende la mitad de
  su posición; (4) **25/26-oct-2026: Lula gana la segunda vuelta (51,8%) contra lo que el mercado esperaba → el
  Ibovespa llegó a caer 17% con circuit breaker y el real tuvo su peor caída en más de dos décadas; INTR cayó ~36% al
  día siguiente** (Tickeron, sin fuente primaria del día; $6,99 a mediados de octubre → ~$4,20); (5) oct-nov: la venta
  forzada de 12,3M acciones de la Sales Facility de BDR a $5,02 promedio. **El 3T26 (12-nov) fue récord y la acción
  subió ~2,5%** → la caída de oct-dic es macro/país + flujo, no un deterioro del trimestre. Brecha menor: no tengo el
  tipo de cambio exacto en la fecha del máximo de $10,36 (fecha del máximo: fuentes discrepan, oct-2025 a ene-2026).
- **Qué descuenta el precio:** para rendir 15%/año a 3 años desde $4,045 el valor total a fin de 2029 tiene que ser
  ≥$6,15/acción. Un escenario de **estancamiento** — utilidad 2029 R$2,3B (ROE ~15%), P/E 5x, USD/BRL 6,5 — vale ~$4,2
  incluyendo dividendos (≈ +1%/año): **el precio de hoy ≈ "ROE estancado por debajo del costo de capital + Brasil
  caro para siempre"**. Sobre la métrica del arquetipo (P/B justificado = (ROE−g)/(Ke−g) con ROE 16%, g 8%, Ke 17%
  en BRL = 0,89x) el valor HOY es ~R$22,3 ≈ $3,94: **a mitad de ciclo, el precio está en valor justo** — el retorno
  esperado sale de componer patrimonio a ~17% en BRL menos la depreciación del real, no de una gran sub-valuación.

## 4. Escenarios — por año × escenario (métrica terminal: UTILIDAD NETA ATRIBUIBLE FY2029 en USD; múltiplo P/E; horizonte 3 años, fin de 2029)

Punto de partida común: patrimonio atribuible estimado dic-2026 **R$11,10B** (R$11,045B sep + utilidad 4T ~R$0,44B −
compra de Inter Seguros ~R$0,4B neta de minoritario); utilidad 2026E **R$1,68B** (consenso ~R$1,72B); acciones
441.543.223 + dilución por planes 1,5% → **448,2M a 2029**. Dividendo = 20% de la utilidad del año anterior (historia
2024-25: 20-22%). Sin emisiones de acciones comunes ni recompras en ningún escenario (bear incluido: la utilidad nunca
se vuelve negativa — ver abajo).

**BASE (p=0,50)** — cartera +20%/año, costo del riesgo ~6% estable, eficiencia mejora ~1pp/año, ROE ~17%:
| FY | Utilidad atrib. | Dividendo pagado (sobre año previo) | Patrimonio fin | ROE | USD/BRL |
|----|------|------|------|------|------|
| 2027 | R$2,00B | R$0,336B | R$12,76B | 16,8% | 5,80 |
| 2028 | R$2,35B | R$0,400B | R$14,71B | 17,1% | 5,95 |
| 2029 | **R$2,70B** | R$0,470B | R$16,94B | 17,1% | **6,20** |
Utilidad 2029 = R$2,70B / 6,20 = **$435.483.871** × **P/E 6,5** = $2.830,6M (P/B 2029 1,04x) − Inter Seguros $72,5M
= $2.758,1M / 448,2M = $6,154 + dividendos cobrados $202,2M ($0,451/acción) → **~$6,61/acción**. FCF del accionista
(dividendos) acumulado: R$1.206M = $202,2M.

**BULL (p=0,20)** — el ROE sube hacia la trayectoria de la empresa (sin llegar al 26-30%): consignado privado y tarjeta
maduran con mora controlada, Selic baja (Focus: 13% a fin de 2027), apalancamiento 11x, BRL estable:
| FY | Utilidad atrib. | Dividendo | Patrimonio fin | ROE | USD/BRL |
|----|------|------|------|------|------|
| 2027 | R$2,25B | R$0,336B | R$13,01B | 18,7% | 5,60 |
| 2028 | R$2,85B | R$0,450B | R$15,41B | 20,1% | 5,60 |
| 2029 | **R$3,50B** | R$0,570B | R$18,34B | 20,7% | **5,60** |
Utilidad 2029 $625.000.000 × **P/E 8,5** = $5.312,5M (P/B 1,62x, todavía debajo del ~2,1x de Itaú) − $72,5M → $11,691
+ dividendos $242,1M ($0,540) → **~$12,23/acción**.

**BEAR (p=0,30)** — la tesis FALLA: crisis fiscal/cambiaria post-elección (Selic arriba, desempleo) + el crédito nuevo
(consignado privado, tarjeta) se deteriora → costo del riesgo ~7,5-8% (vs 5,9% hoy), NIM comprimido; dividendo baja a
15%; sin emisión (la utilidad antes de provisiones ~R$5,5B/año cubre un costo del riesgo de hasta ~9% de la cartera
antes de dar pérdida):
| FY | Utilidad atrib. | Dividendo | Patrimonio fin | ROE | USD/BRL |
|----|------|------|------|------|------|
| 2027 | R$1,25B | R$0,252B | R$12,10B | 10,8% | 6,20 |
| 2028 | R$0,85B | R$0,188B | R$12,76B | 6,8% | 6,90 |
| 2029 | **R$1,00B** | R$0,128B | R$13,63B | 7,6% | **7,50** |
Utilidad 2029 $133.333.333 × **P/E 7,5** (= P/B 0,55x sobre utilidad de valle) = $1.000M − $72,5M → $2,069 +
dividendos $85,0M ($0,190) → **~$2,26/acción (−44%)**. Anclado al PISO REAL: en 2023 la utilidad fue R$302M (ROE ~4%)
y en marzo-2023 la acción tocó $1,37 (TradingView, vía buscador) ≈ P/B ~0,4x (BVPS ~R$18 con 403M acciones promedio
de 2023, a ~5,2 BRL; aproximación). Mi bear usa ROE ~7,6% y P/B 0,55x — por encima del valle de 2023 porque la
estructura cambió de forma documentada (eficiencia 62%→42%, ingreso neto 4,5x mayor); UNA sola penalidad (utilidad de
valle con un P/B coherente con ese ROE, no además un múltiplo de pánico). El tipo de cambio 7,5 (+33%) es el MECANISMO
del bear (crisis país), no un segundo castigo de múltiplo.

**Reconciliación métrica obligatoria ↔ escenarios:** P/B justificado 0,89x (ROE normalizado 16%) sobre el BVPS 2029
del base (R$37,80) = R$33,6 → $5,43 + dividendos $0,45 − Seguros $0,16 = **$5,72** vs **E[V] $6,43** → los escenarios
están **+12%** por encima (dentro de ±20%). El uplift = el bull (ROE 21%) y el base con ROE 17,1% > 16% normalizado
(+1pp por apalancamiento 9,6x→11x planificado y eficiencia). **Normalización:** mi ROE "normal" de 16% ES el récord
reciente (15,5-16,3% en los últimos 4 trimestres); el promedio 2023-2025 (~10%) no es homogéneo — refleja una empresa
sub-escala (eficiencia 50-62%). El cambio estructural (escala/eficiencia) está demostrado; lo que NO está demostrado
es el ROE a escala A TRAVÉS de un ciclo de crédito malo — eso es exactamente el bear.

## 4bis. Retorno — LAS DOS métricas (+ sensibilidad)

- **E[V] = 0,20·$12,23 + 0,50·$6,61 + 0,30·$2,26 = ~$6,43/acción.** E[V]/precio 1,59x → **CAGR del valor esperado
  ~16,7%/año** a 3 años (hurdle satélite 15%).
- **Promedio ponderado de los CAGR por escenario: ~12,5%/año** (bull +44,6%, base +17,8%, bear −17,7%). Distribución:
  20% de chance de ~3x, 50% de ~1,6x, 30% de perder ~44% (pérdida permanente del bear en USD).
- **Sensibilidad (la zona depende de esto):** P(bear) 0,40 / P(bull) 0,15 → E[V] $5,71 → **12,2%**; P/E base 5,5x →
  $5,94 → **13,7%**; bear al valle real de 2023 (ROE ~4%, P/B 0,40x) → $6,23 → **15,5%**; USD/BRL base 6,6 → $6,23 →
  **15,5%**. **El exceso sobre el hurdle es chico (~1,7pp) y se pierde con P(bear) ≥ ~0,33 o con P/E base < ~6x.**

## 5. Futuro / invertibilidad

Arquetipo: **banco en escalamiento, cíclico por crédito y por país**; no depende de un hito binario. La "inflexión" es
que el ROE cruce de forma durable el costo del capital (≥18-20%) mientras la cartera crece 20%+: primera vara
verificable en los resultados 4T26 (feb-2027) y 1T-2T27 (mora >90 días bajando desde 5,3%, costo del riesgo ≤6%, ROE
≥16%). Financiación: no necesita capital externo común; usa retención + deuda subordinada + exceso de la holding.
**Test de atraso** ("todo sale bien pero 2 años tarde"): el base YA asume ROE estancado ~17% (no el 26-30% de la
dirección); si la mejora llega 2 años tarde el bull pierde peso y el retorno esperado baja ~1-2pp (a ~15%); sin riesgo
de solvencia (Basilea 15,6%, utilidad positiva hasta un costo del riesgo de ~9%). **Supuesto crítico:** que el
crecimiento en crédito nuevo (consignado privado +147%, tarjeta) no esconda una cosecha mala que aparezca con el ciclo
— si el costo del riesgo pasa a 7,5%+ sostenido, el ROE cae a un dígito y el P/B a ~0,5x.

## 6. Riesgos / red flags

- **Riesgo país / tipo de cambio (alto):** déficit nominal ~9% del PIB; reelección de Lula con mercado posicionado al
  revés; Copom elevó la inflación 2027 a 5,1% y mantiene Selic 13,75% "por más tiempo". Todo el valor está en BRL.
- **Crédito (alto):** mora >90 días 5,3% y subiendo cuatro trimestres seguidos; costo del riesgo 5,9%; cobertura bajando
  (146%→135%); producto nuevo (consignado privado) con problemas operativos de cobranza.
- **Gobierno corporativo (medio):** familia Menin controla ~78% de los votos con la Clase B; préstamos a partes
  relacionadas reportados en el 20-F; holding en Cayman.
- **Fiscal/regulatorio (medio):** LC 224/2025 (más impuestos a financieras); tope de intereses en tarjeta; posible
  pérdida del beneficio de intereses sobre capital propio (no verificado el efecto en Inter).
- **Flujo técnico (bajo, terminado):** venta forzada de 12,3M acciones por la discontinuación del BDR; salida de
  Squadra de 10% a 4,9% de la Clase A.
- **Datos (pipeline):** pack de 2ª clase e inaplicable a un banco (ver correcciones arriba).
- **Brecha informativa (baja):** fecha/tipo de cambio exacto del máximo de 52 semanas no verificados; el −36% del
  26-oct viene de un agregador (Tickeron), no de una fuente primaria.
- **Página web con instrucciones embebidas (TipRanks) — ignoradas, anotado.**

## 7. COMPROMISOS

- **Escenarios (FY2029, UTILIDAD NETA ATRIBUIBLE en USD, múltiplo P/E, horizonte 3 años para los tres):**
  - bull: $625.000.000 × 8,5 · p=0,20 · USD/BRL 5,60 · dividendos acumulados $242.100.000 · sin emisión · dilución
    planes 1,5% · ~$12,23/acción. **Fundamento de la prob.:** tasa base margin_expand_5y (~20%: expansión sostenida
    de margen/rentabilidad 5 años); el bull exige +5pp de ROE (16%→21%) en 3 años + re-rating a 8,5x + BRL estable →
    lo dejo EN la tasa base (no arriba) porque la empresa ya demostró apalancamiento operativo (eficiencia 62%→42% en
    3 años) pero el combo con macro es exigente; juicio, confianza media-baja.
  - base: $435.483.871 × 6,5 · p=0,50 · USD/BRL 6,20 · dividendos acumulados $202.200.000 · sin emisión · dilución
    1,5% · ~$6,61/acción. **Fundamento:** juicio propio, confianza media — es la extrapolación del último año (ROE
    15,5-16,3% cuatro trimestres seguidos, costo del riesgo ~6% guiado, cartera +20-25% guiada) con utilidad 2027 en
    línea con el consenso (~R$2,0B) y 2028 algo debajo (R$2,35B vs ~R$2,5B MarketScreener vía buscador).
  - bear: $133.333.333 × 7,5 · p=0,30 · USD/BRL 7,50 · dividendos acumulados $85.000.000 · sin emisión (utilidad
    positiva) · dilución 1,5% · ~$2,26/acción (−44%). **Fundamento:** juicio propio, confianza media — el modo de falla
    (crisis fiscal-cambiaria brasileña + ciclo de crédito) ocurrió en ventanas de 3 años varias veces en los últimos
    25 años (2002, 2015, 2020; frecuencia aproximada de memoria, no verificada con serie en esta corrida), el mercado
    acaba de repreciar ese riesgo con la reelección, y Inter ya mostró ROE de un dígito en 2022-23; no la subo más
    porque el balance (Basilea 15,6%, liquidez alta, utilidad positiva hasta costo del riesgo ~9%) excluye la dilución
    forzada.
- **Ajustes del balance de hoy (fuera del FCF):**
  - **reclasificación de la deuda neta del pack: $2.503.201.480 (funding bancario cuyo costo ya está en la utilidad neta; el puente es a nivel equity)** —
    tipo: reclasificación (no es caja ni activo; neutraliza "long_term_debt − liquidez" de Yahoo para que el puente
    P/E no reste dos veces el fondeo), fecha 2026-09-30, fuente: balance IFRS de los intermedios 3T26 (depósitos
    R$59.431M, letras emitidas R$17.788M).
  - **compra del 39,75% de Inter Seguros pagada el 1-dic-2026: $72.475.664 (R$409.487.500 a 5,65, sin el ajuste por CDI)** —
    tipo: salida de caja posterior al balance (caja no disponible), fuente: 6-K 19/20-oct-2026 y 6-K 1-dic-2026.
- **Falsador principal (BLANDO — compuesto temporal y sin tag XBRL en el pack, NO reducible a un DURO):** "ROE
  anualizado reportado < 14% en DOS trimestres consecutivos, medido hasta los resultados 4T27 (límite 2028-02-28)".
  Calibrado: el base nunca baja de 16,8%, el bear cae a ~10,8% en 2027 → separa base de bear; NO disparado hoy (15,8%).
  Vara externa ECONÓMICA: ROE vs el costo del equity en BRL (Selic 13,75% + prima) y vs Itaú (~21-22%); fuente: earnings
  release trimestral (6-K EX-99.1). Consecuencia: RECORTE_50 (un banco que gana menos que la tasa libre de riesgo +
  prima no justifica P/B ~1).
  - secundario (BLANDO): costo del riesgo all-in > 7,0% en dos trimestres consecutivos antes de 2027-12-31 → la
    cosecha nueva es peor que lo asumido (REVISION).
  - secundario (BLANDO): emisión de acciones comunes (no planes de incentivo) para recomponer capital antes de
    2028-12-31 → el bear con dilución (RECORTE_50).
  - secundario (BLANDO, compuesto macro): USD/BRL > 7,0 Y Selic > 15% simultáneamente antes de 2027-12-31 → el
    escenario de crisis país (REVISION).
- **Clasificación: SATÉLITE** (negocio operativo grande, rentable y autofinanciado en capital común, pero con ROE ≈
  costo del capital, riesgo de crédito en producto nuevo y riesgo país/cambiario concentrado; no es un compounder
  core con ROE durable muy por encima del costo de capital). Hurdle 15%.
- **Arquetipo: cíclica (banco: ciclo de crédito + tasa + país).** Métrica obligatoria: **P/B justificado por ROE
  normalizado** = (ROE−g)/(Ke−g), rango **0,70x-1,00x** (ROE 15-17%, Ke 17-18% en BRL, g 8%) → valor de mitad de ciclo
  HOY **$3,10-$4,42/acción** (BVPS R$25,0 a 5,65). Precio $4,045 dentro del rango, por encima del medio ($3,76). (El
  schema no tiene una métrica de equity: la utilidad neta va en el campo "ebitda" y el múltiplo es P/E.)
- **Factores/drivers:** costo de capital (Selic/prima país Brasil, apetito por emergentes) — primario; ciclo de crédito
  brasileño (idiosincrático respecto del universo, mayormente de EE.UU.) — secundario.
- **Variant perception:** el consenso sell-side (EPS 2027 ~$0,79, utilidad 2027 ~R$2,0-2,1B, precios objetivo
  ~$6,5-7,2) está en línea con mi base en 2027 y apenas por encima en 2028; el PRECIO, en cambio, descuenta estancamiento
  (P/E 2027 ~5x, P/B 0,91x). Mi diferencia con el precio: el mercado extrapola la crisis post-elección a un des-rating
  permanente de un banco que hoy gana 16% sobre el patrimonio con capital holgado; con solo mantener el ROE y el P/E de
  hoy el retorno en USD ronda el hurdle. Mi diferencia con el consenso optimista: el ROE no va a 26-30% pronto (la mora
  sube cuatro trimestres seguidos y el costo del riesgo se estabiliza en ~6%). Variant MODERADO, no fuerte; se resuelve con
  la mora >90 días y el ROE de 4T26-2T27 y con el rumbo fiscal del primer semestre 2027.
- **Checkpoint 12m:** utilidad neta atribuible FY2027 ~R$2,0B ≈ **$345.000.000** (a 5,80) — período 2027-12-31.
- **Convicción: 0,42** (negocio real y rentable con datos frescos de 40 días y balance líquido; pero el retorno esperado
  apenas supera el hurdle, depende de no más des-rating y de que el BRL no se deprecie >3%/año, y la cola bear es país +
  crédito correlacionados).
- **Zona esperada: COMPRA en el borde** (E[V] ~$6,43 → precio de compra al 15% ≈ $4,23 vs $4,045 hoy; recorte ≈ $5,10).
  Frágil: con P(bear) 0,40 o P/E base 5,5x cae a MANTENER.


---

<!-- CSU.TO: data/goteo/cola/CSU.TO-7a5187cdb2f0/memo.md -->

# MEMO DE INVERSIÓN — CONSTELLATION SOFTWARE (CSU.TO) · deep goteo-fiel · 2026-12-22

**Emisor extranjero (Toronto, TSX: CSU), no registrado en la SEC.** Reporta en **USD** bajo IFRS; cotiza en **CAD**.
Precio del pack C$2.798,49 = **US$1.949,35** (fx 0,696573 del pack). Todos los montos en USD salvo aclaración.

**Frescura:** fuentes primarias LEÍDAS completas: MD&A + estados financieros interinos del **3T26** (período al
30-sep-2026, fechados 6-nov-2026, sitio de IR csisoftware.com — el mismo paquete que va a SEDAR+), press release 3T26,
MD&A y estados financieros auditados **FY2025** (KPMG), press release de la salida de Mark Leonard (25-sep-2025),
transcripción del call 3T26 (Benzinga/Webull, 9-nov-2026), consenso post-3T (Simply Wall St/Webull, 9-nov-2026),
múltiplos EV/EBITDA de CSU y Roper (GuruFocus, 22-dic-2026). Evidencia central de ≤47 días. No hay 40-F/6-K en
sec.gov (CSU no es emisor SEC).

**Barrido de eventos materiales (el pack no trae barrido: emisor sin SEC; barrido propio, cito o descarto):**
- **Resultados 3T26 (6-nov-2026):** revenue $3.512M (+19%; orgánico +2%, +2% ajustado por FX); FCFA2S $443M (−16%
  YoY, por un cargo IRGA de $117M vs $16M); 9M26 FCFA2S $1.522M (+21%). Material → base del análisis.
- **Adquisiciones posteriores al cierre:** el MD&A/shareholder report dice **$526M cash al cierre + $148M diferidos
  = $673M**; el press release del mismo día dice **$466M + $123M = $589M**. Discrepancia entre dos documentos de la
  empresa del mismo día (no la puedo resolver; uso el MD&A, la cifra mayor). Es USO de caja para reinversión: va
  dentro de la reinversión del 2027 de mis escenarios, NO como ajuste del balance (si no, la cuento dos veces).
- **Cultura Technologies (Volaris) — acuerdo definitivo del 8-dic-2026** para adquirir "agriculture and weather risk
  management intelligence" businesses; precio, vendedor y tamaño NO divulgados; sujeto a aprobaciones regulatorias
  (que sugiere tamaño no trivial — NO verificado). Queda dentro de la reinversión modelada; brecha informativa menor.
- **Dividendo:** $1,00/acción declarado el 6-nov, pagadero 12-ene-2027 (~$21M/trimestre). Incluido en distribuciones.
- **Emisión de acciones / recompras:** ninguna. 21.191.530 acciones al 6-nov-2026, sin cambios ("There was no change
  in the number of shares outstanding"). Descartado.
- **Deuda nueva:** ninguna emisión corporativa nueva en el período; la deuda total bajó $132M en 9M26 (a $3.999M).
- **Liderazgo:** Mark Leonard renunció como Presidente por salud (25-sep-2025); Mark Miller (COO) es Presidente;
  Leonard sigue como director. Evento de >12 meses, pero es uno de los dos motores del de-rating (ver §3).
- **Put del Joday Group (IRGA):** NO ejercido al 6-nov-2026. Contingente, ver §2.

---

## 1. Negocio y posición

**Modelo:** CSU compra, gestiona y conserva para siempre negocios de **software vertical (VMS)** — más de 1.600
unidades en más de 100 verticales (municipios, salud, transporte, utilities, hospitality, etc.). El 77% del revenue
9M26 es **mantenimiento y recurrente** ($7.712M de $10.027M); el resto: servicios profesionales ($1.688M), hardware
($347M) y licencias ($280M). Opera con **working capital negativo** (cobra mantenimiento por adelantado: deferred
revenue $2.543M), así que el crecimiento orgánico no consume capital. El motor de valor es la **reinversión**: la
política declarada es invertir TODO el FCFA2S en adquisiciones que superen su tasa de corte.

**Dónde se captura el valor y por qué CSU:** el VMS de nicho es "mission critical" en mercados chicos que no atraen
competidores grandes; el switching cost es alto (datos, procesos, regulación local) y el cliente paga mantenimiento
recurrente por años (inferencia apoyada en que el 77% del revenue es recurrente y su orgánico nunca fue negativo en
10 años). La ventaja de CSU NO es tecnológica: es de **asignación de capital** — un sistema descentralizado de grupos
operativos (Volaris, Harris, Perseus, Vela, más los consolidados Topicus/TSS y Lumine) que procesa muchísimos deals
chicos con tasas de corte disciplinadas (que la competencia del private equity sea menor en los deals chicos es
inferencia, no verificada en esta investigación). **Contrafáctico:** un PE o un estratégico (Roper, Tyler) compite en
deals grandes; en los chicos la ventaja de CSU sería de costo de transacción y reputación de "dueño permanente".

**Evidencia cuantitativa de posición (por origen):**
- *Hecho (MD&A 3T26):* crecimiento orgánico de **mantenimiento y recurrente ajustado por FX** del consolidado:
  2016-2025 = 4/4/4/4/1/5/6/6/6/5%; 1T26 4%, 2T26 2%, 3T26 4%, YTD26 3%. Excluyendo el grupo de salud de EE.UU. y
  Altera: 5/5/5/5/1/6/7/7/7/6%; 2026: 5/4/5%, YTD 4%. **Nunca negativo en 10 años** (piso: +1% en 2020).
- *Hecho:* el crecimiento orgánico TOTAL ajustado por FX se desaceleró a **1-2%** en los últimos cuatro trimestres
  (1T26 1%, 2T26 1%, 3T26 2%) porque **licencias (−17% 3T26) y servicios profesionales (−5%)** caen: son las líneas de
  venta nueva → posible indicador adelantado de menos ventas a clientes nuevos (inferencia, no probada).
- *Hecho:* el grupo de salud de EE.UU. (ex-Altera) cayó −10% orgánico en el 3T26 (−3% excluyendo dos compras con
  attrition alta modelada a propósito); Altera −8%. Es la parte del portfolio que YA muestra el modo de falla.
- *Declaración de la empresa (call 3T26):* gasto en IA "not currently material to our results"; sobre
  desintermediación por IA: "Really? Not to any large degree". Nombraron un Chief AI Officer.
- *Hecho (EBITA = revenue − gastos operativos incluida depreciación, antes de amortización de intangibles):* margen
  2024 24,9% ($2.507M/$10.066M), 2025 26,5% ($3.077M/$11.623M), TTM-3T26 25,7% ($3.400M/$13.204M).

**Reinversión (el núcleo de la tesis):** capital desplegado 2025 = $1.513M en adquisiciones (incl. holdbacks) +
$580M en acciones (Asseco/Sabre) − $173M de caja adquirida ≈ **$1.920M vs FCFA2S $1.683M (114%)**; 9M26 = $2.175M −
$189M ≈ **$1.986M vs FCFA2S $1.522M (130%)**. Retorno incremental grueso: EBITA pasó de $2.507M (FY24) a $3.400M (TTM
3T26), +$893M; descontando ~4%/año orgánico (~$175M) quedan ~$718M atribuibles a ~$3.700M desplegados en 2025-9M26 →
**~19% pre-impuestos sobre capital (~14% después de impuestos)**, con viento de cola cambiario (2025: FX +) — es una
estimación mía, gruesa, no un dato de la empresa. Management dice que los precios de compra "really haven't been
dropping that much" y que las cohortes del 1T/2T26 mejoraron margen (−16%→27% y 12%→21%). Recorrido: el TAM de VMS
chico es enorme y fragmentado; el límite es la tasa a la que pueden desplegar ~$2.000-2.500M/año sin bajar retornos
(por eso persiguen deals más grandes y los "PEMS": Asseco 23%, Sabre 12,7%).

**Diferencial empresa vs sector:** la tesis depende ~100% de la calidad de la EMPRESA (asignación de capital +
retención); el "sector" software está hoy castigado por el miedo a la IA. CSU crece 19% con 2% orgánico: el
crecimiento es casi todo comprado.

**Respuesta de la oferta / qué paga el mercado:** la IA baja el costo de escribir software → más oferta potencial de
competidores en nichos, y clientes que podrían internalizar. Es EL contrafáctico de la tesis. Lo que el mercado paga
hoy por VMS sobre ganancias normales: CSU 13,4x EV/EBITDA (GuruFocus, 22-dic-2026; mediana 10 años 22,75x, mínimo
12,37x); Roper 12,44x (mediana 10a 21,87x); mediana de la industria software 9,84x. **Todo el grupo está ~40% debajo de
su mediana histórica** — el de-rating es sectorial, no idiosincrático de CSU.

**Comparables:** Roper (ROP, compounder de software vertical por adquisiciones, EBITDA ~40% de margen, crecimiento
high-single-digit) es el directo; Topicus (TOI, 31,3% de CSU) y Lumine (LMN, 61,4%) son spin-offs del mismo modelo
y están CONSOLIDADOS adentro de CSU (doble exposición si la cartera tuviera alguno).

## 2. Funding y calidad financiera (POR FLUJO + disponibilidad real)

**Flujo (9M26, MD&A):** CFO $2.092M − intereses pagados $184M (deuda $170M + leasing $14M) − pagos de leasing $115M −
capex $60M − costos de deuda $7M + intereses/dividendos cobrados $108M − cargo IRGA $105M − minoritarios $208M =
**FCFA2S $1.522M**. TTM: FCFA2S **$1.945M** ($423M 4T25 + $1.522M 9M26) = **$91,77/acción**; CFO TTM $2.880M.
**Usos 9M26:** adquisiciones netas ~$1.986M + inversiones $72M + dividendos $64M + baja neta de deuda $86M → la
**caja cayó $396M** (de $3.089M a $2.693M). La empresa lo dice: "The net capital deployed on acquisitions plus
dividends exceeded cash flows from operations". 2025: el exceso de despliegue lo financió **deuda nueva neta $571M**.
→ **El negocio existente se autofinancia holgado; la REINVERSIÓN >100% del FCFA2S se financia con caja y deuda, NO
con acciones** (cero emisión de acciones en años; no hay stock options).

**FCFA2S no es "FCF libre" puro (trampas a vigilar):** (a) resta el **cargo de revaluación IRGA** (no-caja hoy; mide
cuánto vale más la porción de Topicus Coop del Joday Group: $117M en 3T26, de los cuales $77M por suba de Asseco/
Sygnity); (b) ya descuenta a los minoritarios ($208M 9M26); (c) NO resta adquisiciones ni holdbacks (que son la
reinversión) — por eso en mis escenarios el flujo libre es **FCFA2S − capital desplegado**, no FCFA2S.

**Balance al 30-sep-2026:** caja $2.693M (de la cual **~$1.025M** en Topicus, Lumine y subsidiarias con deuda sin
recurso, con límites para distribuir a CSI) · deuda $3.999M = con recurso a CSI $1.472M (Senior Notes $500M 5,158%
2029 + $500M 5,461% 2034; debentures subordinadas C$495M = $349M nominal, tasa 8,6% hasta mar-2027 y luego IPC+6,5%,
vencen 31-mar-2040, con opción PIK; term loan £65M = $86M a 2028) + sin recurso $2.527M (facilities de subsidiarias
$1.912M, revolver Topicus $136M, **pagaré de $500M al 7% a ICE por Optimal Blue**, capitaliza, primer pago al 5º
aniversario, vence 2063) · **pasivo IRGA $1.295M** ($741M corriente + $554M no corriente) · leasing $451M · holdbacks
de adquisiciones $590M · contingent consideration $221M. Ningún instrumento es convertible a acciones de CSU.
**Fuentes realmente disponibles:** caja corporativa (~$1.668M fuera de las subsidiarias sin recurso) + **CSI Facility
de $1.085M sin usar** (nil dispuesto, $13M de cartas de crédito → ~$1.072M disponibles; unsecured, tasa variable por
tabla de apalancamiento, "standard events of default"; covenants financieros específicos de la facility NO
verificados en el texto leído). Las facilities de subsidiarias SÍ tienen covenants financieros a nivel subsidiaria.
**Vencimientos 12m:** deuda sin recurso corriente $432M (revolver Topicus $134M + $298M), holdbacks $314M, leasing
$152M, IRGA corriente $741M (solo si el Joday Group ejerce el put: CSI compra 1/3 a 30 días y 1/3 en cada uno de los
dos aniversarios — o CSI puede ofrecer que compre Topicus). Senior Notes $500M en 2029.
**Apalancamiento:** deuda/EBITDA TTM 1,1x; (deuda − caja) $1.306M = 0,36x; con IRGA + leasing (la deuda del pack)
$3.032M netos = 0,84x; EBITDA/intereses ~15x.
**Test de atraso cuantificado (capacidad teórica, no supervivencia garantizada):** si la reinversión rinde menos o
se frena 2 años, CSU simplemente deja de comprar: el FCFA2S (~$2.000M/año) cubre intereses, leasing y dividendos
($85M) varias veces; incluso con EBITDA −15% el FCFA2S quedaría ~$1.600M. El put IRGA completo ($1.295M en 2 años) se
paga con ~8 meses de FCFA2S o con la facility. **No hay escenario plausible de dilución forzada**: el costo de un
atraso es menor crecimiento, no solvencia.

## 3. Valuación que exige el precio

- Precio C$2.798,49 (US$1.949,35). **−21,5% desde el máximo de 52 semanas (C$3.565)** y ~−47% desde el récord de
  2025 (~C$5.300, según prensa). Movimientos: mínimo de 52s C$2.196 (fecha exacta en CAD no verificada; la línea OTC en
  USD marcó su mínimo el 10-abr-2026 según Benzinga, en pleno miedo "SaaSpocalypse" + post Leonard); a mediados de junio cotizaba "roughly 40% below its 52-week high" (~C$3.000, Fool.ca); cierre récord de
  la ventana visible C$3.526,52 el **6-nov-2026 (día de resultados del 3T)**; desde ahí −21% a hoy. **No encontré un
  movimiento >30% dentro de los últimos 6 meses** (junio→nov ≈ +17%; nov→dic −21%). La caída post-6-nov coincide
  con resultados que mostraron orgánico 2% y FCFA2S −16%; atribuir la caída a eso es **hipótesis, no verificada**.
- Market cap **$41.310M** (21,19M acciones). EV consolidado del pack $44.342M; **EV/revenue TTM 3,36x**. EV/EBITDA
  consolidado TTM (EBITDA IFRS16 $3.620M = EBITA $3.400M + depreciación $220M) = **12,2x** con la deuda del pack;
  GuruFocus lo da en **13,39x** (incluye minoritarios).
- **Base atribuible (la que uso, homogénea con el puente):** EV atribuible = market cap $41.310M + deuda neta del pack
  $3.032M (deuda + IRGA + leasing − caja) + holdbacks $590M + contingent consideration $221M − inversiones no
  operativas atribuibles $769M (60,65% de Asseco a mercado $1.093M = $663M + Sabre $106M) = **$44.384M**. EBITDA
  atribuible TTM ≈ **$3.270M** (consolidado $3.620M menos ~$350M de la parte de minoritarios: 39,35% de Topicus, EBITA
  TTM $524M; 38,6% de Lumine, EBITA TTM $309M; 26% de Adapt IT; más su depreciación) → **13,6x TTM**, **12,9x FY26E**
  ($3.430M), **11,4x FY27E base** ($3.885M).
- **P/E:** utilidad atribuible TTM $963M ($45,44/acción) → **42,9x** (distorsionado por $1.367M de amortización de
  intangibles adquiridos y el cargo IRGA); consenso EPS 2027 US$64,63 → **~30x NTM**. **P/FCFA2S TTM 21,2x**
  (rinde 4,7%); FY26E (~$94,4/acción) 20,6x.
- **Qué exige el precio:** con salida a 14x EBITDA atribuible (mi múltiplo base), para rendir el **hurdle core de 12%/año
  a 5 años** desde US$1.949 el EBITDA atribuible tiene que crecer **~10,0%/año** (de $3.430M a ~$5.540M en FY2031) —
  p.ej. 0% orgánico con despliegue al 16%, o 3% orgánico con despliegue a solo ~11% pre-impuestos. CSU creció su EBITA
  +23% en 2025 y ~+18% TTM. **El precio descuenta una fuerte desaceleración del compounding**, no su continuidad.

## 4. Escenarios — horizonte 5 años (FY2031, valuación a fin de 2031), los tres iguales

**Métrica terminal: EBITDA ATRIBUIBLE a CSI (IFRS16, = EBITA + depreciación, menos la parte de minoritarios), USD.
Múltiplo: EV/EBITDA atribuible.** Horizonte de 5 años porque es un compounder por reinversión (a 3 años el terminal
corta en medio de la composición). Mecánica idéntica en los tres: EBITDA_t = EBITDA_{t−1} × (1 + orgánico) +
rendimiento × capital desplegado el año anterior; FCFA2S = conversión × EBITDA; despliegue = ratio × FCFA2S; la
diferencia FCFA2S − despliegue (negativa = deuda) y los dividendos ($84,8M/año) mueven la deuda neta. Acciones
constantes 21,19M (sin SBC dilutivo, sin emisión, sin recompra). Revenue consolidado implícito = EBITDA atribuible /
24,8% (ratio TTM, margen CONSTANTE: no asumo expansión; el récord fue 26,5% en 2025). Base de partida: EBITDA
atribuible FY26E $3.430M, FCFA2S FY26E ~$2.000M, deuda neta ajustada inicial $3.074M (pack $3.032M + holdbacks $590M +
contingente $221M − inversiones $769M).

**BASE (p=0,55)** — orgánico +3%/año (el YTD de mantenimiento es 3%, ex-salud 4%; licencias/servicios siguen flojos),
rendimiento del despliegue 16% pre-impuestos en EBITDA (debajo de mi estimación de ~19% reciente: deals más grandes,
precios que no bajan), despliegue 110% del FCFA2S, conversión FCFA2S/EBITDA 57% (TTM 59,5%):

| FY | Revenue implícito | EBITDA atrib. | FCFA2S | Despliegue | Deuda neta fin | Acciones |
|----|------|------|------|------|------|------|
| 2027 | $15.684M | $3.885M | $2.214M | $2.436M | $3.380M | 21,19M |
| 2028 | $17.727M | $4.391M | $2.503M | $2.753M | $3.715M | 21,19M |
| 2029 | $20.036M | $4.963M | $2.829M | $3.112M | $4.083M | 21,19M |
| 2030 | $22.648M | $5.610M | $3.198M | $3.518M | $4.488M | 21,19M |
| 2031 | $25.600M | **$6.341M** | $3.615M | $3.976M | $4.934M (0,78x) | 21,19M |

FCF acumulado neto de reinversión (FCFA2S − despliegue) 2027-31 = **−$1.436M** (lo pone la deuda); dividendos $424M.
Salida **14x** (≈ el múltiplo de hoy, apenas sobre Roper 12,44x: crece EBITDA ~13% vs high-single-digit de Roper, con
menor margen y reinversión constante; muy debajo de su mediana de 10 años 22,75x) → EV $88.774M − deuda neta $4.934M =
equity $83.840M → **US$3.957/acción (C$5.680)**. CAGR 15,2%. EBITDA CAGR 13,1%.

**BULL (p=0,22)** — el miedo a la IA se disipa (o la IA se vuelve producto/pricing para el VMS incumbente): orgánico
+5% (la serie ex-salud corrió 5-7% en 2016-2025), despliegue al 20% (≈ mi estimación reciente) y 120% del FCFA2S con
deals más grandes, conversión 58%, re-rating parcial a **17x** (sigue debajo de la mediana de 10 años):

| FY | Revenue implícito | EBITDA atrib. | FCFA2S | Despliegue | Deuda neta fin |
|----|------|------|------|------|------|
| 2027 | $16.480M | $4.082M | $2.367M | $2.841M | $3.632M |
| 2028 | $19.596M | $4.854M | $2.815M | $3.378M | $4.280M |
| 2029 | $23.302M | $5.772M | $3.348M | $4.017M | $5.034M |
| 2030 | $27.711M | $6.864M | $3.981M | $4.777M | $5.915M |
| 2031 | $32.955M | **$8.163M** | $4.734M | $5.681M | $6.947M (0,85x) |

FCF neto acumulado **−$3.449M** (deuda). EV $138.771M − $6.947M = $131.824M → **US$6.220/acción (C$8.930)**. CAGR 26,1%.

**BEAR (p=0,23) — la tesis FALLA (la IA erosiona el VMS incumbente), no "se demora":** todo el portfolio se comporta
como hoy el grupo de salud de EE.UU. (crónicamente −3% a −6%): orgánico **−3%/año**; los vendedores no bajan precios
pero los negocios comprados también se erosionan → rendimiento del despliegue **12%**; despliegue 100% del FCFA2S;
conversión 52% (más intereses, menos working capital a favor); múltiplo **10x**:

| FY | Revenue implícito | EBITDA atrib. | FCFA2S | Despliegue | Deuda neta fin |
|----|------|------|------|------|------|
| 2027 | $14.400M | $3.567M | $1.855M | $1.855M | $3.159M |
| 2028 | $14.869M | $3.683M | $1.915M | $1.915M | $3.244M |
| 2029 | $15.349M | $3.802M | $1.977M | $1.977M | $3.328M |
| 2030 | $15.846M | $3.925M | $2.041M | $2.041M | $3.413M |
| 2031 | $16.358M | **$4.052M** | $2.107M | $2.107M | $3.498M (0,86x) |

FCF neto acumulado **$0** (todo se re-despliega). EV $40.520M − $3.498M = $37.022M → **US$1.747/acción (C$2.508)**,
**−10%** (CAGR −2,2%). **Contra la historia real:** este bear es PEOR que cualquier año de CSU (piso de orgánico de
mantenimiento +1% en 2020; nunca negativo) y el 10x está DEBAJO del peor múltiplo de 10 años (12,37x, abril-2026) y
cerca de la mediana de la industria software (9,84x). No es una doble penalidad de ciclo: CSU no es cíclica; un VMS
que se achica orgánicamente merece el múltiplo de un software sin crecimiento — múltiplo y métrica se mueven juntos
por la misma causa. Un "bear histórico" (orgánico +1%, despliegue 14%, 12,37x) daría US$2.886 (+8%/año): no es bear.
**Cola severa** (orgánico −6%, despliegue 10%, 9,84x): US$1.362 (−30%) — ésa es la pérdida permanente plausible.

**Reconciliación métrica obligatoria ↔ escenarios:** (a) por P/FCFA2S: el FCFA2S/acción base 2031 = $170,6 × 22x
(≈ el 21,2x de hoy) = US$3.753 vs base EV/EBITDA US$3.957 (−5%): las dos métricas coinciden. (b) La métrica
obligatoria del arquetipo (ROIC incremental después de impuestos) en mi base es ~11-12% (16% pre-impuestos en EBITDA
menos ~25% de impuestos), DEBAJO de mi estimación reciente (~14%) → el base NO supone mejor reinversión que la reciente.
(c) El E[V] (US$3.947) vs base (US$3.957): coinciden; el terminal base NO está por encima de la normalización
(margen constante 24,8%, debajo del récord).

## 4bis. Retorno — LAS DOS métricas (+ sensibilidad)

- **E[V] = 0,22 × $6.220 + 0,55 × $3.957 + 0,23 × $1.747 = US$3.947/acción (C$5.666)** → E[V]/precio **2,02x** →
  **CAGR del valor esperado 15,2%/año** a 5 años.
- **Promedio ponderado de CAGR por escenario: 13,6%/año** (bull +26,1%, base +15,2%, bear −2,2%).
- **Hurdle core 12%: ambas métricas lo superan.** Pérdida del bear −10% a 5 años; cola severa −30%.
- **Sensibilidad:** base a 12,44x (Roper hoy) → E[V] CAGR 13,6%; despliegue base al 13% → 14,1%; bear a 9,84x →
  15,1%; combinado pesimista (base 12,44x + bear severo) → 13,1%; probabilidades 0,15/0,45/0,40 → **11,9% (bajo el
  hurdle)**; 0,20/0,50/0,30 → 14,0%. **La zona pivota sobre P(bear): con P(bear) ≥ ~0,40 deja de pasar el hurdle.**
- Precio al que el E[V] rinde exactamente 12%/año: US$3.947/1,12^5 = **US$2.239 (C$3.215)**; el precio actual está
  ~13% debajo.

## 5. Futuro / invertibilidad

Arquetipo **compounder establecido autofinanciado** (override del "ciclica"/"infra" que podría sugerir el pack: no
hay ciclo en el mantenimiento — 10 años sin orgánico negativo). La "inflexión" no es un hito: es la **continuidad de
la reinversión rentable** + que el orgánico de mantenimiento se mantenga ≥3% mientras la IA se difunde. Evidencia
externa/recurrente: orgánico de mantenimiento 4% en 3T26 (5% ex-salud); despliegue de $2.175M en 9M26 (récord de
ritmo); cohortes de adquisición mejorando margen. Tracción 4 (revenue recurrente en el mercado de la tesis). Funding:
autofinanciado + facility $1.072M disponible. Riesgo remanente: **escala** (¿puede desplegar $2.500-4.000M/año a
retornos ≥ costo de capital?) y la erosión por IA. **Test de atraso:** "todo sale bien pero 2 años más tarde" = el
miedo a la IA persiste y el despliegue rinde 12% dos años más → base 2031 baja a ~US$3.600 (CAGR ~13%): duele poco,
porque el negocio sigue generando caja y no necesita capital externo. **Supuesto crítico que tumba la tesis:** que el
mantenimiento/recurrente del VMS chico NO sea erosionable por IA en 5 años (orgánico de mantenimiento ≥0%). Si se
vuelve negativo de forma generalizada, el modelo "comprar y conservar para siempre" se convierte en comprar hielo que
se derrite, y el múltiplo no vuelve.

## 6. Riesgos / red flags

- **IA / disrupción del VMS (central):** licencias −17% y servicios −5% en el 3T26; total orgánico 1-2% en 4
  trimestres; salud de EE.UU. −10%. El mantenimiento aguanta (4%), pero es el indicador rezagado.
- **Sucesión de Mark Leonard** (renunció por salud en sep-2025): la asignación de capital es LA ventaja; Mark Miller
  dice que no cambia el playbook; cohortes 2026 mejorando, pero es temprano.
- **Retornos de reinversión decrecientes:** más deals grandes (Synchronoss $309M, DerbySoft $391M, Optimal Blue con
  pagaré $500M al 7%), apuestas de minoría "PEMS" (Asseco, Sabre — Sabre es software de distribución de viajes y
  aerolíneas, fuera del VMS chico clásico); despliegue >100% del FCFA2S financiado con caja/deuda.
- **IRGA (Topicus/Joday):** pasivo de $1.295M que crece con Topicus y con las acciones de Asseco/Sygnity; put en manos
  del Joday Group (no ejercido). En la transcripción el CFO dice que "is actually not a cash obligation" — contradice
  el MD&A (precio en efectivo según el IRGA); transcripción automática con errores → uso el MD&A.
- **Estructura compleja:** Topicus (CSU 31,3% económico, 60,65% contable con el Joday como pasivo) y Lumine (61,4%)
  consolidados; ~$1.025M de la caja está en subsidiarias con límites para distribuir.
- **Discrepancia documental:** adquisiciones posteriores al cierre $673M (MD&A) vs $589M (press release) del mismo día.
- **Brecha de DATOS del pack (2ª clase, Yahoo):** `revenue` $13.204M figura como "known_at 2025-12-31" pero es el
  **TTM al 3T26** (4T25 $3.177M + 9M26 $10.027M); el FY2025 real es **$11.623M**. `revenue_fy_prev` $10.066M es FY2024
  → el `revenue_growth_yoy` de 31,2% es FALSO (compara 21 meses): el real es +15,5% FY25 y +18,4% TTM.
  `long_term_debt` $5.745M = deuda $3.999M + IRGA $1.295M + leasing $451M al 30-sep-2026 (no es "LP" ni de dic-2025);
  `liquidez` $2.713M = caja $2.693M + títulos de trading $20M. `gross_profit` es un constructo de Yahoo (CSU no reporta
  margen bruto) → el EV/gross profit 9,01x no significa nada. El EV del pack ignora minoritarios, holdbacks,
  contingentes e inversiones. `fcf_yield`, `dilucion_12m` y `cash_runway` vienen vacíos.
- **FX:** 47% del revenue en USD, 20% EUR, 9% GBP, 5% CAD; el precio en CAD se mueve con el CAD/USD.
- Movimiento −21% desde el 6-nov-2026 sin causa primaria identificada (hipótesis: reacción a resultados).

## 7. COMPROMISOS

- **Escenarios (FY2031, EBITDA ATRIBUIBLE USD, EV/EBITDA atribuible, 5 años los tres):**
  - **bull:** $8.163.000.000 × 17,0 · p=0,22 · FCF neto de reinversión acumulado −$3.449.000.000 (lo pone deuda) ·
    dividendos $424.000.000 · sin emisión, sin recompra, SBC 0 · valor US$6.220/acción. **Fundamento de p:** tasa base
    gr_sales_20_5y (~12% sostiene ≥20% CAGR de ventas 5 años); el bull exige ~19% de CAGR de ventas/EBITDA (algo menos
    que 20%) y CSU lo hizo 2020-2025 (revenue $3.969M→$11.623M, ~24%/año) → subo a 0,22 (<2× la tasa base); juicio
    propio, confianza media-baja (además exige re-rating a 17x).
  - **base:** $6.341.000.000 × 14,0 · p=0,55 · FCF neto de reinversión acumulado −$1.436.000.000 · dividendos
    $424.000.000 · sin emisión/recompra, SBC 0 · valor US$3.957/acción. **Fundamento de p:** juicio propio, confianza
    media: es la continuidad del patrón 2024-2026 observado (mantenimiento orgánico 3-4%, despliegue >100% del FCFA2S,
    retorno reciente ~19% pre-impuestos, que el base recorta a 16%); sin cohorte empírica aplicable.
  - **bear:** $4.052.000.000 × 10,0 · p=0,23 · FCF neto de reinversión acumulado $0 · dividendos $424.000.000 · sin
    emisión, SBC 0 · valor US$1.747/acción (−10%). **Fundamento de p:** sin tasa base de "la IA rompe el VMS
    incumbente" (sin_muestra); juicio propio, confianza baja: en 10 años el mantenimiento orgánico consolidado nunca fue
    negativo (0/10), pero la parte del portfolio que ya falla (salud EE.UU. −3%/−6% crónico, Altera, −10% en 3T26) y la
    caída de licencias (−17%) y servicios (−5%) suben la probabilidad del modo de falla por encima de la frecuencia
    histórica.
- **Ajustes del balance de hoy (fuera del FCF), al 30-sep-2026:**
  - holdbacks de adquisiciones (pasivo tipo deuda): **$590.000.000** (corriente $314M + no corriente $277M), MD&A 3T26;
  - contingent consideration (pasivo tipo deuda): **$221.000.000**, MD&A 3T26;
  - participación atribuible en Asseco a valor de mercado (activo no operativo; caja adicional por reclasificación):
    **$663.000.000** (60,65% de $1.093M), MD&A 3T26;
  - participación en Sabre a valor de mercado (activo no operativo): **$106.000.000**, MD&A 3T26.
  (IRGA $1.295M y leasing $451M YA están en la deuda del pack: no se ajustan otra vez. La deuda neta atribuible a
  minoritarios de Topicus/Lumine, ~$146M, NO la resto: simplificación conservadora.)
- **Falsador principal (DURO, vara económica, calibrado, NO disparado):** **revenue FY2027 < $14.500.000.000**
  (pack `revenue`) → la máquina de reinversión + orgánico ya no compone: el base exige ~$15.684M (consenso $16,1B) y el
  bear da ~$14.400M; hoy el TTM es $13.204M y no puede dispararse antes del FY2027 (reporte ~mar-2028). Límite
  **2028-03-31**. Consecuencia: SALIDA (revisión del PM).
  - secundario (BLANDO): crecimiento orgánico de **mantenimiento y recurrente ajustado por FX** del consolidado **< 0%
    en dos trimestres consecutivos** antes de 2027-12-31 (MD&A trimestral; hoy 4%; nunca negativo en 10 años) → la IA
    está erosionando la base instalada. Compuesto temporal (2 observaciones) → BLANDO.
  - secundario (BLANDO, compuesto): FCFA2S por acción FY2027 < $94 (≈ FY26E) **Y** despliegue de capital > FCFA2S → la
    reinversión dejó de crear valor por acción.
- **Clasificación: CORE** — compounder establecido autofinanciado, riesgo de escala, tracción 4, sin necesidad de
  capital externo. Hurdle 12%.
- **Arquetipo: compounder.** Métrica obligatoria: **ROIC incremental después de impuestos, rango 0,11-0,15**
  (base ~0,11-0,12; reciente estimado ~0,14). Banda: **g_exigido 0,10** (crecimiento de EBITDA atribuible que exige el
  precio para rendir 12% con salida a 14x) vs **g_sostenible 0,095-0,165** (orgánico 2-4% + despliegue de ~63% del
  EBITDA a 12-20% pre-impuestos). Precio de referencia US$1.949,35.
- **Factores/drivers:** primario **idiosincratico** (1,0: revenue repartido en >100 verticales y >1.600 negocios, sin
  driver compartido de la taxonomía); secundario **costo_de_capital** (0,5: precios de adquisición, costo de la deuda
  que financia el despliegue >100%, y el múltiplo de los compounders). (El riesgo "IA vs software" correlacionaría con
  otros softwares de la cartera, pero no está en la taxonomía.)
- **Variant perception:** el consenso (11 analistas, 9-nov-2026) espera revenue 2027 US$16,1B y EPS US$64,63, precio
  objetivo C$4.019; el PRECIO, en cambio, descuenta ~10%/año de EBITDA (vs ~13% de mi base y +18% TTM) — el mercado
  le aplica al grupo VMS entero un descuento de ~40% a su múltiplo histórico por la IA. Mi base es **más bajista que el
  consenso en crecimiento** (revenue 2027 $15,7B vs $16,1B) pero **más alcista que el precio**: la evidencia operativa
  (mantenimiento orgánico 4%, cohortes mejorando, despliegue récord) todavía no muestra la erosión que el múltiplo
  supone. Se resuelve con el mantenimiento orgánico trimestral de 2027 (4T26 en mar-2027) y el ritmo/retorno del
  despliegue. Variant moderado, no fuerte.
- **Convicción: 0,55** (negocio de altísima calidad y precio que exige poco; pero datos de 2ª clase sin contraste
  XBRL, sucesión reciente, desaceleración orgánica y el riesgo de IA genuinamente no cuantificable).
- **Zona esperada:** por E[V], **COMPRA** (E[V] US$3.947; precio de compra al hurdle US$2.239/C$3.215; precio
  US$1.949). Por la banda compounder, **MANTENER en el borde de COMPRA** (g_exigido 10,0% vs g_sost bajo 9,5%).


---

<!-- APLD: data/goteo/cola/APLD-f5bc6a19cacd/memo.md -->

# MEMO DE INVERSIÓN: APPLIED DIGITAL (APLD) · deep goteo-fiel · 2026-12-23

**Frescura.** Leí completos el 10-Q 1T FY27 (período al 2026-08-31, accn 0001144879-26-000059), el 10-K FY26 (al 2026-05-31, accn 0001144879-26-000048), el EX-99.1 de resultados 1T FY27, los 8-K del 24-nov, 7-dic, 8-dic y 14-dic (con la indenture del 14-dic), la presentación a inversores del 23-nov, el POSASR del 24/25-nov, el 13D/A sobre ChronoScale (CHRN) del 20-nov, el 8-K de la convertible de nov-2024 y los Form 4 de nov/dic. El precio del pack es $10,68 (2026-12-23). El próximo 10-Q (2T FY27, al 2026-11-30) sale en enero de 2027. Hasta entonces no se conoce la caja ni la deuda posteriores a agosto, salvo lo que publicaron los 8-K.

**Barrido de eventos materiales posteriores al último periódico (cito o descarto cada uno):**
- **8-K 2026-12-14 (1.01/2.03): notas senior garantizadas al 8,500% con vencimiento 2031, por $1.490M**, emitidas por APLD ComputeCo 4 al 95,607% del nominal. Financian un edificio de 150 MW en Delta Forge 1 (DF1), arrendado a una subsidiaria de Meta. Repagan el bridge de $300M.
  - $989,0M quedan en escrow hasta que la Louisiana PSC apruebe el ESA con Cleco Power (condición ESA).
  - Si la condición no se cumple al 30-jun-2027 (Escrow Outside Date), hay rescate especial obligatorio.
  - La matriz da garantía de terminación de obra.
  - Material: entra en todos los escenarios como deuda nueva de 2026, con OID y fees de ~$65M.
- **8-K 2026-12-08 (8.01, pricing) y 2026-12-07 (7.01/8.01, lanzamiento):** los dos son pasos previos de la misma emisión. Los slides del EX-99.1 del 7-dic son solo imagen y no tienen texto extraíble (brecha menor). Quedan descartados como eventos separados.
- **8-K 2026-11-27 (7.01): presentación a inversores.** Trae 1.560 MW firmados, ~$41B de valor de leases en plazo base y ~75% de contraparte investment-grade. El NOI estabilizado es ~$2,30B por año (rango $2,22–2,38B), con la aclaración "not guidance". También trae el programa MAM de $2,25M/MW en preferido al 12,75% PIK, hasta $5B. Es un company_statement que uso para el NOI del base.
- **8-K 2026-11-24 (1.01/3.02/7.01): tres hechos.**
  - El PEPA de la Serie G (B. Riley) sube de $2.000M a $2.500M, con $1.035M remanentes.
  - Nuevo lease de 150 MW a 18 años por ~$5.200–5.400M en plazo base, "including higher pricing", con entrega en 1S CY2028.
  - Bridge de $300M a 364 días para DF1, ya repagado con las notas de diciembre.
  - Material: la Serie G entra como emisión en todos los escenarios.
- **8-K 2026-11-06 (5.07): asamblea.** El say-on-pay salió con ~32% en contra (83,9M a favor y 39,5M en contra). Es una señal de gobierno; no cambia los números.
- **8-K 2026-10-07 (2.02): resultados 1T FY27.**
  - Revenue $341,9M, adjusted EBITDA $64,4M y NOI $58,8M.
  - Más de la mitad del revenue es fit-out (servicios a costo más margen), no renta.
  - Uso el 10-Q para los números.
- **8-K 2026-07-27 (2.02): resultados FY26.** Quedan superados por el 10-K y el 10-Q. Descartado.
- **Fuera de la lista del pack:**
  - **POSASR:** 321.551.578 acciones al 24-nov-2026, contra 302,4M del pack (+6,3%). La Serie G se convirtió en ~79,5M de acciones acumuladas y quedan 14.750 preferidas G.
  - **13D/A sobre CHRN:** APLD puede considerarse dueña del 85,6% (151,65M de acciones, incluida la conversión de un pagaré).
  - **Form 4:**
    - el presidente Zhang compró 75.000 a $12,91 (27-nov);
    - el director Miller compró 20.000 a $13,79 (30-nov);
    - el director Nottenburg vendió 93.750 a $12,51 (27-nov);
    - el 10-dic hubo awards con retención impositiva a $11,64.
- **Caída de −79% desde el máximo ($50,73):** la explico solo en parte, sin descomposición fecha a fecha.
  - Desrating del sector neocloud: Bloomberg Intelligence recortó ~40% su pronóstico de gasto neocloud 2027-2030.
  - Estrés de crédito de CoreWeave, que es el inquilino de PF1: CDS de 1.000–1.200 pb y bonos 2031/32 al 15–16%.
  - Costo de financiamiento y dilución: Morgan Stanley bajó el target a $22 (Equal Weight) por "share dilution and higher borrowing costs".
  - El aviso de OpenAI de que su crecimiento se desacelera (4-dic) y las restricciones de exportación de Nvidia (10-dic).
  - No encontré un evento propio de APLD que explique toda la caída (brecha informativa).

---

## 1. Negocio y posición

APLD desarrolla, construye y alquila campus de datacenters de IA ("AI Factories") con energía contratada en North Dakota y Louisiana. El modelo es un **arrendamiento de largo plazo (15–18 años), take-or-pay y triple-net**: el inquilino pone las GPUs y paga el fit-out como servicio. El valor se captura en la renta sobre el capex del edificio y de la infraestructura eléctrica.

**Contratos firmados:**
- 1.410 MW de carga IT crítica contratada al cierre del 10-Q, y 1.560 MW con el lease del 24-nov.
- Pagos mínimos contratados de $35.731M: FY27 $468M, FY28 $1.580M, FY29 $2.361M, FY30 y FY31 $2.371M cada uno, y $26.580M después.
- A eso se suman ~$5,2–5,4B del lease nuevo.

**Por qué esta empresa y no otra.** La ventaja es tener **potencia y terreno ya interconectados** (el cuello powered land/shells) y la ejecución de obra demostrada en PF1. Hoy hay 275 MW operando y PF1-B2 quedó completo en oct-2026.

**Lo que no tiene:**
- No tiene la renta de escasez del chip.
- No tiene escala de REIT ni costo de capital de REIT.
- Su inquilino ancla (PF1) es **CoreWeave, un neocloud apalancado**. El ~27% del NOI estabilizado (~$0,63B) depende de su crédito.
- El resto (PF2, PF3, DF1, DF2) está contratado con hyperscalers. En DF1 es una subsidiaria de Meta.
- La empresa declara ~75% de contraparte IG.

**Respuesta de la oferta.** Competidores con el mismo cuello (IREN, CIFR, WULF, HUT, CORZ, GLXY) y los REITs (DLR, EQIX) compiten por los mismos leases. La disciplina de precio es la variable.

**Precio de los leases.** El lease nuevo mejora el precio ("improved commercial terms … including higher pricing"). Según Morgan Stanley rinde ~14,2% sobre capex, contra 10–12% antes.

**Referencias de valuación del mercado privado.** Blackstone (BXDC) compró powered shells garantizados por Amazon a un **cap rate de 7,0%**. Bernstein valúa a WULF a 21x EV/EBITDA forward sobre CY30. APLD no es un powered shell IG puro: lleva riesgo de obra, de crédito del inquilino y de financiamiento.

**Contrafáctico.** Sin APLD, los hyperscalers igual consiguen MW de otros desarrolladores. El valor de APLD depende de **entregar a tiempo y financiar barato**, no de un monopolio.

**Reinversión.** Todo el flujo y más se reinvierte en obra:
- capex TTM de $4.691M;
- capex de $2.074,7M solo en el 1T FY27.
- La empresa apunta a 3,5–4 GW en 2030 ("not guidance").

## 2. Funding y calidad financiera (por flujo, con disponibilidad real)

**Caja.** La caja no restringida es de $2.949,9M y la restringida de $728,0M (10-Q). **$2.909,4M de esa caja está dentro de TopCo 2**: es el VIE de proyecto de North Dakota (PF2/PF3), "bankruptcy-remote", con el preferido de MAM. Está **comprometida para obra**; no es liquidez corporativa libre. El runway de 12,8 meses del pack (caja / quema FCF) no tiene sentido económico con capex financiado por proyecto.

**Deuda al 31-ago (principal):**

| Instrumento | Principal (USD M) |
|---|---|
| Notas 9,25% 2030 | 2.350 |
| Notas 6,75% 2031 | 2.150 |
| Notas 7,00% 2031 | 1.590 |
| Convertible 2,75% jun-2030 | 450 |
| Revolver | 82,4 |
| Otra deuda | 99,2 |
| **Total** | **6.721,6** |

- Menos $345,0M de costos diferidos, queda $6.376,6M: esa es la cifra del pack. El flag de "deuda dimensional parcial" en realidad **coincide con el balance**.
- Leasing financiero de $45,9M.
- Amortizaciones: FY27 $108,7M · FY28 $221,5M · FY29 $341,5M · FY30 $354,3M · FY31 $4.256,7M (el muro). Después vienen $1.438,9M más.
- Después del cierre se sumaron **$1.490M de notas al 8,5% 2031** (dic), con $989M en escrow.

**Capital tipo deuda fuera de la deuda:**
- **Preferido de MAM en TopCo 2 por $2.010,9M** (redeemable NCI).
  - Devenga 12,75% anual PIK, compuesto semestral, con step-ups de +87,5 pb el 7-oct-2030 y el 7-oct-2031.
  - Tiene **MOIC mínimo de 1,80x** (incluye el valor de los common units).
  - Es rescatable desde el 6-abr-2028.
  - Va primero en el waterfall de TopCo 2.
  - MAM además tiene ~13,5% del común de TopCo 2 (15% según la presentación).
  - El PIK del trimestre fue de $60,1M.
- Preferida E-1 por $56,4M.

**Flujo del 1T FY27:**
- **Usos:**
  - capex −$2.074,7M;
  - repagos −$315,9M, incluido el bridge;
  - impuestos por vesting −$99,4M.
- **Fuentes:**
  - OCF +$63,9M;
  - deuda +$1.648,5M;
  - revolver +$82,4M;
  - Serie G +$275,0M.
- Caja total −$475,5M.
- **Interés bruto:** $113,1M por trimestre ($77,4M gastado + $35,7M capitalizado), **contra una renta base de $65,8M**. Hoy la renta no cubre el interés; la cobertura depende de que entren PF2, PF3 y DF1.

**Fuentes de los próximos 24 meses, con disponibilidad real:**
- Caja de TopCo 2 (~$2,9B, para PF2/PF3).
- Escrow de las notas de dic ($989M, condicionado a la LPSC) más el neto no escrowed.
- PEPA de Serie G: $1.035M remanentes. La conversión es al 95% del VWAP más bajo de 5 días; el floor lo puede bajar el directorio hasta $4,48. Es **dilución a precio de mercado**.
- Programa MAM: hasta $5B a $2,25M/MW, sujeto a aprobación por sitio. No está fondeado por sitio.
- Revolver de $430M: $82,4M girados y $241M en cartas de crédito, así que quedan ~$107M, más un accordion de $120M.
- **Usos (base):** capex de ~$11,2B entre sep-2026 y 2028.
- **Brecha no comprometida (base):** ~$5,2B de deuda de proyecto todavía sin cerrar (PF3, el resto de DF1, DF2 y el lease nuevo) más ~$2,0B de MAM. En total **~$7,2B**.

**Covenants:** el préstamo de Texas Capital ($58,5M) exige un **market cap mayor a $2.000M** al cierre de cualquier día, con cross-default. A 321,55M de acciones, eso equivale a **~$6,22 por acción (−42% desde $10,68)**.

**Concentración:** en el 1T FY27, el cliente A fue el 56% del revenue, B el 21% y C el 11%.

## 3. Valuación que exige el precio

**Market cap real.** Con 321,55M de acciones a $10,68, el market cap es de **$3.434M**. El pack calcula $3.229M con acciones viejas.

**EV corregido: ~$8.519M.**
- Deuda neta del pack: $3.426,7M.
- Más: preferido MAM $2.010,9M, costos diferidos $345,0M, leasing $45,9M y E-1 $56,4M.
- Menos: Serie G girada post-cierre $300M y participación en CHRN a ~50% del mercado ($500M).
- Deuda neta ajustada: **$5.084,9M**.
- El EV del pack ($6.656M) no incluye el preferido ni los costos diferidos.

**Múltiplos:**
- EV/revenue TTM (~$872M) ≈ 9,8x. El revenue está inflado por fit-out de bajo margen.
- EBITDA TTM marginal (adj. EBITDA 1T: $64,4M) y P/E negativo, así que los múltiplos TTM no informan.
- Los ratios del pack **EV/RPO 136x, backlog_coverage 0,08 y EV/gross 605x son artefactos**: usan un RPO y un gross profit de 2023.

**Qué descuenta el precio:**
- **Costo total del contratado:** EV más capex pendiente del contratado (~$11,8B) ≈ $20,3B, contra un NOI estabilizado contratado de ~$2,30B. Es decir, el precio lo descuenta a **~11,3% de rendimiento sobre el costo total**, contra un cap de 7% en transacciones IG.
- **Probabilidad implícita del bear:** con mis bull ($46,53) y base ($27,01), el precio de $10,68 equivale a **P(bear) ≈ 31%** para un retorno de 15% anual. El mercado le asigna una probabilidad alta a que el equity quede en cero: subordinado a ~$13,5B de deuda y ~$7B de preferido acrecido en 2031.

**Consenso:**
- Revenue FY2028 de ~$1,87B y EPS FY2028 de −$0,71 (TIKR).
- Targets: el rango $39–57 está desactualizado (agosto). Morgan Stanley en $22, Equal Weight (18-dic).
- El P/S forward ~4x contra 11x de promedio a 3 años.

## 4. Escenarios: tablas por año × escenario

**Convenciones:**
- USD M, horizonte de **5 años (dic-2031)**, arquetipo infra.
- Flujos desde el 1-sep-2026 (el stub es sep–dic 2026).
- FCF al común = EBITDA − capex − interés en caja + intereses ganados − PIK devengado de MAM (el PIK acrece su reclamo). En 2026 se restan además ~$65M de OID y fees de las notas de dic.
- La deuda nueva cubre el faltante con un piso de caja de $500M.
- Interés: 7,44% sobre la deuda existente; la deuda incremental al 8,75% en el base, 8,0% en el bull y 11% en el bear.
- Valor terminal = EBITDA 2031 × múltiplo (cap rate implícito).
- El equity residual paga primero a MAM su 15% del común de TopCo 2.
- Instrumentos if-converted: convertible con capped call a $14,72; warrants con su caja de strike.

**BASE (p = 0,55): se entregan los 1.560 MW con ~1 año de atraso agregado, +300 MW nuevos, cap 8%**

| Año | EBITDA | Capex | Interés | PIK MAM | FCF común | Serie G | Deuda nueva | MAM desemb. | Deuda fin | Pref. fin | Caja fin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| sep-dic 26 | 110 | 2.300 | 188 | 85 | −2.491 | 0 | 1.490 | 0 | 8.314 | 2.096 | 2.335 |
| 2027 | 708 | 5.500 | 706 | 344 | −5.761 | 600 | 1.782 | 1.200 | 10.096 | 3.640 | 500 |
| 2028 | 1.399 | 3.400 | 857 | 515 | −3.356 | 435 | 1.606 | 800 | 11.702 | 4.955 | 500 |
| 2029 | 2.084 | 2.030 | 970 | 632 | −1.531 | 0 | 899 | 0 | 12.601 | 5.587 | 500 |
| 2030 | 2.519 | 2.430 | 1.051 | 724 | −1.668 | 0 | 945 | 0 | 13.545 | 6.311 | 500 |
| 2031 | 2.690 | 50 | 1.096 | 873 | +689 | 0 | 0 | 0 | 13.545 | 7.183 | 2.062 |

- EBITDA 2031 de $2.690M: NOI de ~$2,79B (1.860 MW) + hosting $50M − corporativo $150M. A ×12,5 (cap ~8%), el EV es de $33.625M.
- **FCF acumulado: −$14.117M.**
- **Serie G: $1.035M, 86,25M de acciones a ~$12.**
- **Deuda nueva:** $6.721M de deuda neta + $2.000M de MAM + $3.172M de PIK = $11.893M.
- SBC: 12% en 5 años.
- **Puente:** 33.625 − 5.085 − 14.117 + 1.035 = **$15.458M**.
  - Se resta el 15% de MAM ($2.319M) y se suman la conversión de la convertible ($450M) y el strike de los warrants ($242M): queda **$13.831M**.
  - Dividido por **512M de acciones (fully diluted): $27,01 por acción**.

**BULL (p = 0,15): todo a tiempo y en presupuesto, +600 MW nuevos a mejor precio, el preferido refinanciado en 2030, cap 7%**

| Año | EBITDA | Capex | Interés | PIK MAM | FCF común | Serie G | Deuda nueva | MAM desemb. | Deuda fin | Pref. fin | Caja fin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| sep-dic 26 | 115 | 2.300 | 188 | 85 | −2.486 | 0 | 1.490 | 0 | 8.314 | 2.096 | 2.340 |
| 2027 | 800 | 5.600 | 694 | 344 | −5.756 | 600 | 1.772 | 1.200 | 10.086 | 3.640 | 500 |
| 2028 | 1.600 | 4.200 | 845 | 528 | −3.955 | 435 | 1.992 | 1.000 | 12.078 | 5.168 | 500 |
| 2029 | 2.350 | 3.900 | 1.026 | 659 | −3.218 | 0 | 2.559 | 0 | 14.637 | 5.827 | 500 |
| 2030 | 2.900 | 3.200 | 1.190 | 575 | −2.048 | 0 | 1.472 | 0 | 16.109 | 6.402 | 500 |
| 2031 | 3.200 | 600 | 1.251 | 448 | +919 | 0 | 0 | 0 | 16.109 | 6.850 | 1.867 |

- EBITDA 2031 de $3.200M × 14,4 (cap ~7%, a la par del BXDC/Amazon) = EV de $46.080M.
- **FCF acumulado: −$16.543M.**
- **Serie G: $1.035M, 57,5M de acciones a ~$18.**
- **Deuda nueva:** $9.285M + MAM $2.200M + PIK $2.640M = $14.125M.
- SBC: 10%.
- **Puente:** $25.487M − 15% de MAM ($3.823M) + $450M + $242M = $22.356M, dividido por 480,5M de acciones = **$46,53 por acción**.

**BEAR (p = 0,30): estrés operativo y financiero juntos**
- **Supuestos:**
  - CoreWeave entra en default o renegocia y PF1 se re-arrienda con −30% de renta;
  - el lease nuevo de 150 MW se cae;
  - +10% de sobrecosto de obra;
  - la deuda incremental sale al 11%;
  - la Serie G se coloca a ~$5,5;
  - cap 9,5%.

| Año | EBITDA | Capex | Interés | PIK MAM | FCF común | Serie G | Deuda nueva | MAM desemb. | Deuda fin | Pref. fin | Caja fin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| sep-dic 26 | 100 | 2.300 | 188 | 85 | −2.501 | 0 | 1.490 | 0 | 8.314 | 2.096 | 2.325 |
| 2027 | 450 | 4.800 | 744 | 325 | −5.337 | 500 | 1.788 | 900 | 10.102 | 3.321 | 500 |
| 2028 | 750 | 3.300 | 970 | 462 | −3.964 | 535 | 2.368 | 600 | 12.469 | 4.383 | 500 |
| 2029 | 1.100 | 1.200 | 1.186 | 559 | −1.827 | 0 | 1.269 | 0 | 13.738 | 4.941 | 500 |
| 2030 | 1.550 | 30 | 1.268 | 640 | −371 | 0 | 0 | 0 | 13.738 | 5.581 | 769 |
| 2031 | 1.701 | 30 | 1.268 | 772 | −342 | 0 | 0 | 0 | 13.738 | 6.353 | 1.199 |

- EBITDA 2031 de $1.701M × 10,5 = EV de $17.860M.
- **FCF acumulado: −$14.342M.**
- **Serie G: $1.035M, 188,2M de acciones a ~$5,5.**
- **Deuda nueva:** $6.914M + MAM $1.500M + PIK $2.842M = $11.256M.
- SBC: 15%.
- **Puente:** 17.860 − 5.085 − 14.342 + 1.035 = **−$532M**. Los reclamos (deuda + preferido − caja ≈ $18,9B) superan al EV: **$0 por acción**.
- No modelo dónde aparecería el riesgo de covenant y de refinanciación, pero en este camino el equity queda borrado antes del terminal: el muro de 2030–31 ($6,1B de notas) llega con el EBITDA a mitad de camino.

**Reconciliación con la métrica obligatoria (infra).**
- **NAV por acción en 2031 del portafolio contratado de 1.560 MW, sin MW nuevos: ≈ $18,7 (cap 9%) a ≈ $24,0 (cap 8%).** El base ($27,01) lo supera solo por los +300 MW nuevos. El E[V] de $21,83 cae dentro del rango del NAV contratado.
- **`cobertura_ig` = PV del NOI contratado IG / (EV de hoy + PV del capex pendiente): 0,64 (bajo, cap 9% y $13M/MW) a 0,72 (alto, cap 8% y $11M/MW).** El precio no está cubierto por lo contratado con IG: falta ~30%, que depende de CoreWeave, de los MW nuevos y del costo de financiamiento.

**Puente del sistema vs memo.** El puente del sistema no tiene un campo de reclamo senior por escenario para el 15% del común de MAM. Sin ese descuento daría bull $54,40, base $31,46 y bear $0. **Mis valores de memo son más bajos** y la ficha debe usar estos ($46,53, $27,01 y $0).

## 4bis. Retorno: las dos métricas y la sensibilidad

- **E[V] = 0,15 × 46,53 + 0,55 × 27,01 + 0,30 × 0 = $21,83** → 2,04x el precio → **CAGR del valor esperado de 15,4% anual a 5 años**, contra un hurdle satélite de 15%. Está justo en el umbral.
- **Promedio ponderado de los CAGR por escenario:** bull +34,2%, base +20,4%, bear −100% → **−13,6% anual**. La dispersión es extrema: la distribución es bimodal (equity apalancado con cero en el bear).
- **Gatillos (hurdle 15%, T=5):**
  - compra ≤ $10,85;
  - recorte ≥ $14,86;
  - salida ≈ $31,66.
  - El precio de $10,68 está **2% por debajo del gatillo de compra**, en el filo.
- **Sensibilidades:**
  - P(bear) 0,20 → E[V] $24,53 (18,1%); P(bear) 0,40 → $19,13 (12,4%).
  - Cap del base 7,5% → $23,77 (17,3%); 8,5% → $20,05 (13,4%).
  - EBITDA del bear +20% → bear $4,63, E[V] $23,22 (16,8%).
  - El precio implica P(bear) ≈ 31% al 15%.
  - **Cada 10 pp de P(bear) mueven el CAGR ~±3 pp**: la decisión depende casi toda de la probabilidad del bear.

## 5. Futuro / invertibilidad

**Próxima inflexión:**
- PF2 inicial en 2S CY2026 y completa a comienzos de 2027;
- PF1-B3 en CY2027;
- DF1 inicial en 1S CY2027;
- PF3 de 2S27 a 2S28;
- DF2 en 1S CY2028.

La renta pasa de $65,8M por trimestre a un run-rate de ~$2B por año en 2029. **Hitos de financiamiento:**
- **aprobación del ESA de Cleco por la LPSC antes del 30-jun-2027** (libera el escrow de $989M de DF1);
- project finance de PF3, el resto de DF1 y DF2 (la empresa habla de 1T/2T CY2027);
- uso de la Serie G.

**Tracción: 3 de 4.**
- Contratos firmados y verificables en el 10-Q ($35,7B mínimos).
- Los edificios entregan: PF1 B1 y B2 completos.
- El nuevo lease vino con mejor precio.
- Falta el 4 porque la mayor parte del NOI todavía no existe y el inquilino ancla tiene el crédito en estrés.

**Test de atraso.** Si todo sale bien pero dos años tarde, el PIK de MAM (12,75%, con step-ups desde 2030) y el interés sobre ~$10–12B de deuda se comen el equity. El muro de 2030–31 llega antes de estabilizar. Sobrevive solo si el mercado de crédito sigue abierto. El atraso es casi tan dañino como el bear.

**Supuesto crítico no verificado:** que CoreWeave pague 15 años, o que PF1 se re-arriende sin un recorte mayor. Y que la deuda incremental (~$5–9B) salga a ≤9%.

**Dependencia de política pública:** media. Depende de:
- la aprobación de la LPSC para la energía de DF1;
- la interconexión con MISO/SPP;
- las restricciones de exportación de chips, que afectan la demanda de los neoclouds.

## 6. Riesgos / red flags

- **Crédito del inquilino ancla (alta).**
  - CoreWeave (PF1, ~27% del NOI estabilizado) tiene CDS de 1.000–1.200 pb y bonos 2031/32 al 15–16%.
  - El CDS implica una probabilidad neutral al riesgo de default de ~40–60% a 5 años; la real es menor.
- **Estructura de capital (alta).**
  - El equity es un residual detrás de $6,7B de deuda (más $1,49B en dic) y de un preferido de MAM a 12,75% PIK con MOIC mínimo de 1,8x, que acrece a ~$7B en 2031.
  - MAM se queda además con 13,5–15% del común de TopCo 2 y puede forzar la venta si el preferido sigue vigente el 6-oct-2032.
- **Dilución (alta).**
  - El PEPA de Serie G ($1.035M) emite a 95% del VWAP, con floor de hasta $4,48.
  - Las acciones subieron +15% en 2026 (de 279,6M a 321,55M).
  - Hay 28,1M de warrants (strike medio $8,61) y 46,1M de acciones de la convertible (con capped call a $14,72).
  - Hay 15,2M de RSU/PSU sin vestir.
- **Covenant de market cap (media):** Texas Capital exige más de $2,0B, es decir ~$6,22 por acción, con cross-default.
- **Escrow de DF1 (media):** si la LPSC no aprueba el ESA de Cleco antes del 30-jun-2027, hay rescate obligatorio de las notas.
- **Calidad del revenue (media):** el 54% del revenue del 1T es fit-out de bajo margen, no renta recurrente.
- **Gobierno (media):**
  - Base Electron es parte relacionada: Cummins es CEO de las dos, con un pagaré de ~$59M y un PPA que puede terminar sin cierre financiero al 31-mar-2027.
  - El say-on-pay tuvo ~32% en contra.
  - Hay una demanda colectiva (McConnell) en suspenso.
  - Los insiders se reparten: Zhang y Miller compraron a $12,9–13,8 y Nottenburg vendió a $12,51.
- **Brechas informativas:**
  - No hay balance posterior a agosto: el 10-Q 2T sale en enero.
  - El NOI estabilizado por sitio es un company_statement "not guidance".
  - No hay descomposición de la caída de −79%.
  - Los slides del 8-K del 7-dic son solo imagen.

## 7. COMPROMISOS

**Escenarios (EBITDA terminal 2031, horizonte 5 años, el mismo en los tres):**
- **Bull: EBITDA $3.200M × 14,4, p = 0,15.**
  - Ancla de tasa base `mega_ontime_onbudget` (~8%). El bull exige que ~5 campus se entreguen a tiempo y en presupuesto, más +600 MW nuevos y la refinanciación del preferido.
  - Lo traslado a 15% (menos de 2 veces la tasa base): el inquilino paga el fit-out, PF1 B1/B2 ya entregaron y el lease nuevo vino con mejor precio.
  - Flujos: FCF −$16.543M; Serie G $1.035M / 57,5M de acciones; deuda nueva $14.125M (con MAM y PIK); SBC 10%.
  - Valor de memo: $46,53.
- **Base: EBITDA $2.690M × 12,5, p = 0,55.**
  - Es juicio propio. Se entrega lo contratado con ~1 año de atraso agregado y la deuda incremental sale al 8,75%. Lo respaldan:
    - $35,7B de pagos mínimos firmados;
    - el 75% de contraparte IG;
    - el escrow y las notas de DF1 ya colocadas.
  - Flujos: FCF −$14.117M; Serie G $1.035M / 86,25M de acciones; deuda nueva $11.893M; SBC 12%.
  - Valor de memo: $27,01.
- **Bear: EBITDA $1.701M × 10,5, p = 0,30.**
  - Es juicio propio anclado en el crédito de CoreWeave: CDS de 1.000–1.200 pb, que implica ~40–60% de default neutral al riesgo a 5 años, del que traslado ~la mitad.
  - Le sumo caminos independientes: falla del ESA o la LPSC, sobrecostos y el muro de refinanciación 2030–31.
  - Flujos: FCF −$14.342M; Serie G $1.035M / 188,2M de acciones; deuda nueva $11.256M; SBC 15%.
  - Valor de memo: $0.

**Ajustes de balance de hoy (fuera del FCF):**
- Preferido de MAM en TopCo 2 (redeemable NCI): pasivo tipo deuda, $2.010.873.000 al 2026-08-31, fuente 10-Q 1T FY27 (12,75% PIK, MOIC mínimo 1,80x, senior al común de APLD en el waterfall).
- Costos de emisión diferidos netados de la deuda: pasivo tipo deuda, $345.013.000 al 2026-08-31, fuente 10-Q 1T FY27 (el principal adeudado es $6.721,6M, no los $6.376,6M netos del pack).
- Leasing financiero: pasivo tipo deuda, $45.947.000 al 2026-08-31, fuente 10-Q 1T FY27.
- Preferida Serie E-1: pasivo tipo deuda, $56.373.000 al 2026-08-31, fuente 10-Q 1T FY27.
- Serie G girada después del cierre: caja adicional, $300.000.000 y 19.164.438 acciones al 2026-11-24, fuente 8-K del 24-nov (PEPA con $1.035M remanentes) y POSASR (321.551.578 acciones).
- Participación en ChronoScale (CHRN): activo no operativo, $500.000.000 al 2026-11-20, fuente 13D/A (151.653.227 acciones, 85,6%), valuada con ~50% de descuento sobre el mercado.

**Falsador principal (DURO).** Acciones en circulación (`shares_outstanding`) **mayores a 410.000.000 antes del 2027-12-31**.
- **Calibración:** el base llega a ~385–397M (Serie G a ~$12, más vesting y warrants) y el bear a ≥415M (Serie G a ~$5,5).
- Pasar 410M significa que la emisión se hizo a un precio que descarta el base.
- Vara económica: el precio de emisión de la Serie G (95% del VWAP).
- Consecuencia: RECORTE_50.

**Falsadores secundarios (BLANDOS, compuestos o hitos):**
- **Aprobación de la LPSC al ESA de Cleco (DF1) antes del 2027-06-30.** Si no llega, hay rescate obligatorio de las notas y DF1 se atrasa. Consecuencia: REVISION.
- **CoreWeave en default, Chapter 11, o rechazo o renegociación del lease de PF1 antes del 2028-12-31.** Consecuencia: RECORTE_50.
- **Project finance de PF3 y del resto de DF1 sin cerrar al 2027-09-30, o cerrado con un cupón mayor a 10%.** Consecuencia: REVISION.

**Clasificación: satélite.**
- Hay contratos firmados verificables y una contraparte mayoritariamente IG.
- Pero el equity tiene un bear de cero con probabilidad alta y depende de mercados de crédito abiertos.
- No es core: no tiene caja propia ni flujo positivo hasta 2031.

**Arquetipo: infra.** La métrica obligatoria es `cobertura_ig` (PV del NOI contratado IG / (EV + PV del capex pendiente)), con un rango de **0,64 a 0,72**. El financing gap no comprometido en el base es de ~$7,2B.

**Factores:** `ai_datacenter_capex` 1,0 (primario: toda la demanda es capex de IA de hyperscalers y neoclouds) y `costo_de_capital` 0,5 (el equity es un residual apalancado, sensible al costo de la deuda incremental y del preferido).

**Convicción: 0,30.** El retorno esperado está justo en el hurdle y la distribución es bimodal. La probabilidad del bear, que domina el resultado, se apoya en un dato de mercado de crédito (el CDS de CoreWeave) más juicio.

**Variant.**
- **Consenso y precio:** el mercado descuenta un evento de crédito de neocloud más una espiral de dilución. Morgan Stanley está en $22 (Equal Weight); los targets viejos, en $39–57.
- **Mi vista:** el contratado IG vale ~0,64–0,72 del costo total y el E[V] (~$21,8) está cerca de 2x el precio. Pero es un residual de alta varianza: el resultado lo deciden el crédito de CoreWeave y el costo del próximo ~$5–9B de financiamiento, no la demanda de MW.
- **Evidencia que lo resuelve y cuándo:**
  - la decisión de la LPSC sobre el ESA (antes de jun-2027);
  - el precio del project finance de PF3/DF1 (1S CY2027);
  - el conteo de acciones y el precio de la Serie G (10-Q de ene-2027 y abr-2027);
  - el crédito de CoreWeave (continuo).

**Checkpoint a 12 meses:** revenue FY2027 (al 2027-05-31) de **~$1.500M**. Es el 1T ($341,9M) más la renta mínima FY27 ($468M), los recuperos (~$94M), el fit-out (~$450M), hosting (~$113M) y CHRN (~$150M).

**Caja neta terminal (base 2031):** caja de $2.062M − deuda de $13.545M = **−$11.483M**, sin contar el preferido de MAM ($7,2B).

**Dilución esperada al terminal (base, fully diluted): ~+59%**, de 321,55M a 512M de acciones.


---

<!-- GNRC: data/goteo/cola/GNRC-949158c0fb86/memo.md -->

# MEMO DE INVERSIÓN — GENERAC HOLDINGS (GNRC) · deep goteo-fiel · 2026-12-23

**Frescura:** 10-Q 3T26 (period 2026-09-30, accn 0001437749-26-034665, presentado 2026-11-03, LEÍDO completo: estados,
notas de deuda, warrant, contingencias, MD&A y liquidez), 8-K/EX-99.1 3T26 (2026-10-28) y 2T26 (2026-07-29), 8-K del
acuerdo con Amazon (2026-09-16, ítems 1.01/3.02), EX-99.1 4T25 (2026-02-11) y 1T26 (2026-04-29), 10-K FY2025
(riesgos de proveedores/data center). Evidencia central de 50-85 días (dentro de la ventana de 120). Consenso: Yahoo
(earningsTrend, 20 analistas, consultado 2026-12-23) y S&P vía StockStory; guía de la llamada 3T26 vía resumen de
Quartr (secundaria, marcada como tal). Precio y rango de 52 semanas del data pack (2026-12-23).

**Barrido de eventos materiales (cito o descarto cada uno):**
- **8-K 2026-10-28 (2.02/9.01) — resultados 3T26 + guía. MATERIAL, va al base.** Ventas récord $1.295M (+16%), C&I
  +28% a $552M, Residencial +9% a $743M; Adj. EBITDA $256M (19,8%); FCF $132M. Backlog de data center **~$4.500M**
  (casi el triple que los ~$1.600M de fines de julio). Guía FY26 mantenida: ventas +mid-to-high teens; margen Adj.
  EBITDA 20,5-21,0% (antes 20,0-21,0%). En la llamada (secundaria, Quartr): ventas de data center 2027 "well exceed
  $2B", capacidad ~$4.000M/año de ventas de data center para 2S27, margen bruto 4T26 37-38% por mix, FCF FY26 ~$450M.
- **8-K 2026-07-29 (2.02/9.01) — resultados 2T26. MATERIAL para normalizar:** el Adj. EBITDA del 2T ($291M, 24,8%)
  incluye **~$71M de reintegros de aranceles IEEPA** (no recurrentes); primer contrato hyperscale con ~$700M de volumen
  comprometido para 2027; segundo acuerdo global hyperscale (24-jun). Residencial FY26 recortado a high-single digit.
- **8-K 2026-09-16 (1.01/3.02, anterior al 10-Q pero lo trato por su peso): acuerdo con Amazon.** Contrato de suministro
  de largo plazo; entregas iniciales **$2.400M en 2027-2028**; **warrant a Amazon por hasta 1.693.745 acciones a
  $200,9266** (307.954 vestidas al emitir; el resto vesta por tramos según pagos brutos de Amazon de hasta **$8.000M**;
  vence 2033-09-16; ejercicio cashless). Valor razonable $112,5M, se registra como **reducción de ingresos** de Amazon.
- **Post-10-Q:** no hay 8-K posteriores al 2026-11-03 (solo Form 4/144). Adquisición de **New Way Power** (Sudáfrica,
  2026-11-02, precio no informado, nota de hechos posteriores del 10-Q) — inmaterial, descartada del puente. Form 144
  nov-dic: ventas chicas y periódicas de ejecutivos (CEO 5.000 acciones/mes, ~$1M; otros <$140K) — no material.
- **Emisiones de acciones / ATM / convertibles:** ninguna. **Recompras:** $0 en 9M26 (programa de $500M sin usar);
  $148M en 2025. **Dividendos comunes:** no paga (el "dividendos_pagados" del pack es a minoritarios de una subsidiaria).
- **M&A 2026:** Allmand (ene), Enercon (abr, enclosures/switchgear — integración vertical en paquetes de MW), Wolter
  (may); precio combinado $346,3M ($44,8M pagados con acciones en cartera, resto en efectivo, $211,7M en 9M).

---

## 1. Negocio y posición

**Modelo.** Generac fabrica equipos de energía de respaldo: (a) **Residencial** (~55% de ventas 2026): generadores
standby domésticos (categoría que creó y domina), portátiles, baterías y gestión de energía; vende vía dealers y
retail; demanda impulsada por apagones (clima, red envejecida). Penetración del standby en EE.UU. ~6,75% del mercado
direccionable (10-Q). Segmento de margen alto: Adj. EBITDA 27,0% en 3T26 (23,4% un año antes); el 28,9% de 9M26
incluye reintegros de aranceles. (b) **C&I** (~45%): generadores comerciales/industriales, móviles (Allmand), telecom,
controles y desde 2025 la línea **large-megawatt diésel (2,25-3,25 MW) para data centers**. Margen Adj. EBITDA C&I
12,5% en 3T26 (10,1% un año antes): el C&I tiene la mitad del margen del residencial.

**Dónde se captura el valor en el data center y por qué Generac.** El mercado de generadores de respaldo de varios MW
está **restringido en oferta** (el 10-Q: "very large market for back-up power that is supply-constrained"; lead times
de 50-60 semanas para generadores empaquetados según StorageReview, fuente secundaria, vigencia no comprobada).
Generac entra como **cuarto proveedor** frente a los incumbentes que fabrican su propio motor (Caterpillar, Cummins,
Rolls-Royce/mtu, Kohler/Rehlko — no cuantifiqué cuotas: **no se puede determinar la posición relativa con datos
públicos**). Su ventaja: capacidad disponible cuando los incumbentes están vendidos, servicio/distribución, y ahora
paquetería propia (Enercon). Su debilidad de captura: **no fabrica el motor grande** — el 10-K dice que depende de
proveedores externos para "large engines used in data center backup applications"; el motor de la línea data center
es el **Baudouin M55** (StorageReview; la propiedad de Baudouin por Weichai, grupo chino, la reporta solo una fuente
secundaria → no verificado). Es decir: Generac es un **integrador/empaquetador** en el eslabón donde el incumbente
captura motor + paquete; en un mercado restringido eso alcanza para ganar volumen, pero **cuando la oferta se
normalice el poder de precio lo tiene quien controla el motor**. El margen C&I de 12,5% (vs 27% residencial) y la guía
de margen bruto 4T26 de 37-38% "por mix" sugieren que el data center es **dilutivo de margen** a nivel compañía (los
márgenes específicos de data center NO están publicados → desconocido).

**Respuesta de la oferta.** Los incumbentes están ampliando capacidad (no cuantificado por mí, no verificado) y
Generac misma triplica capacidad hacia ~$4.000M/año de ventas de data center para 2S27. Si la demanda de los
hyperscalers se estabiliza mientras la capacidad de la industria sigue entrando, el precio por MW cae.

**Contrafáctico (cómo decepciona un sector que todos aman).** (i) "Digestión" del capex de IA en 2028-29 con
cancelaciones/aplazamientos (los contratos con algunos clientes de data center tienen **derechos de cancelación,
requisitos de entrega y exposición a reclamos** — lista de riesgos del 8-K 3T26); (ii) el Residencial depende del clima:
en 4T25 cayó 23% por baja actividad de apagones, y en FY23/FY25 las ventas totales cayeron (−12% y −2%, serie del pack).

**Qué paga el mercado sobre normalizado.** EV/Adj. EBITDA TTM ~15x; 11x sobre mi base 2027 (sección 3). Comparables:
Cummins (fabricante de motor + gensets, comparable más directo) EV/EBITDA TTM 12,3x, P/E fwd 13,2x, margen EBITDA 15%,
crecimiento esperado de ventas +9%; Caterpillar 17,8x (margen EBITDA 22%, ROE 56%); Vertiv 21,8x / Eaton 21,0x (infra
eléctrica de data center, márgenes EBITDA 22-24%) [Yahoo, 2026-12-23]. Generac en 2027 tendría margen ~19% y
crecimiento +37% decreciendo a ~5% en 2029: en el año terminal se parece más a Cummins que a Vertiv.

**Reinversión.** La recapitalización hacia data center es la reinversión: capex 9M26 $127M (vs $111M), M&A $346M en
2026; meta de capex 3-3,5% de ventas y apalancamiento 1-2x (Investor Day mar-26, vía Quartr, secundaria). ROIC
incremental de la línea data center: **desconocido** (no hay margen por línea).

## 2. Funding y calidad financiera (POR FLUJO + disponibilidad real)

- **Autofinanciado por flujo.** OCF 9M26 **$411,5M**, capex **$126,9M** → **FCF 9M26 $284,5M**. Pero el OCF incluye
  **$91,1M de reintegros de aranceles** (no recurrentes) → FCF 9M "limpio" ~$193M. FY25: OCF $438M, FCF $268M (año
  débil + provisión legal); FY24: FCF $605M. FCF TTM (pack) = $600,7M − $186,3M = $414,5M, de los cuales ~$91M son
  reintegros. Guía de FCF FY26 ~$450M (llamada, secundaria) → 4T26 implícito ~$165M.
- **Working capital.** Cuentas por cobrar +$241,7M en 9M26 (rampa C&I/data center), proveedores +$192,1M; inventarios
  $1.292,7M. El crecimiento de data center consume capital de trabajo — lo modelo a 12% de las ventas incrementales.
- **Deuda (balance 30-sep-26):** Term Loan A $700,0M (SOFR+1,25-1,75%, 4,93%, vence 2030-07-01, amortiza 0,625%→2,5%
  trimestral desde oct-26), Term Loan B $490,0M (5,43%, vence 2031-07-03, balloon), leasing financiero $91,0M, otros
  $4,4M, préstamos de corto plazo $53,1M → **deuda bruta $1.333,6M**; caja $393,7M → **deuda neta $939,9M**. El pack
  computa deuda $1.215,5M (solo LP no corriente + corriente de los term loans): **faltan $118,1M**.
- **Vencimientos:** $5,6M (4T26), $26,9M (2027), $40,0M (2028), $48,75M (2029), $600M (2030, balloon TLA), $468,75M
  (2031, balloon TLB). Nada material dentro del horizonte; la refinanciación de 2030 es el único hito de deuda.
- **Disponibilidad REAL:** revolver $1.000M **sin uso**, $994,1M disponibles neto de cartas de crédito (vence
  2030-07-01) → **liquidez total $1.387,8M**. No hay ATM ni shelf usado. Covenants del TLA/revolver: apalancamiento
  total <3,75x (hoy **1,05x**) y cobertura de intereses >3,0x (hoy **17,93x**). El TLB no tiene covenants de
  mantenimiento.
- **Test de covenants bajo estrés (capacidad teórica, no garantía):** con EBITDA de covenant cayendo a $650M (por debajo
  del Adj. EBITDA FY25 de $716M) y deuda bruta constante $1.334M, el apalancamiento sería ~2,05x → holgura amplia contra
  3,75x; haría falta un EBITDA <~$355M para romperlo. La cobertura de intereses (~$65M/año) aguanta EBITDA >~$195M.
- **Otros pasivos a mirar:** floor-plan de dealers (12% de ventas financiado por un tercero; $181,7M pendientes; Generac
  puede tener que recomprar inventario si un dealer no paga — contingente, no deuda); litigios (clase de solar
  aprobada en $15M; nueva acción colectiva de standby sep-26; investigación DOJ/EPA/CARB de emisiones de portátiles;
  provisión de garantía "clean energy" $14,3M en 3T26). Los ajustes "legales" son recurrentes en el Adj. EBITDA
  (9M26 $22,4M; 9M25 $31,9M; 4T25 $104,5M) → el Adj. EBITDA flatea la caja real en ~$30M/año en años normales.

## 3. Valuación que exige el precio

- **Precio $221,53**, −25,3% desde el máximo 52s ($296,44, semana del 22-jun-26); mínimo 52s $136,25 (29-dic-25).
  Market cap $13.068M (58,99M acciones básicas; 59,56M diluidas promedio 3T). **EV $14.008M** (con deuda neta de
  balance $939,9M; el pack da $13.890M porque omite $118M de deuda).
- **Múltiplos:** Adj. EBITDA TTM = 4T25 $185M + 9M26 $740,4M = **$925M → 15,1x** (16,6x excluyendo ~$81M de reintegros
  de aranceles). EBITDA GAAP-proxy TTM del pack (op. income $479M + D&A $223M = $702M) → 20,0x. **NTM:** 11,1x mi Adj.
  EBITDA base 2027 ($1.260M); 13,7x el FY26E (~$1.025M = punto medio de guía 20,75% × $4.940M). **P/E:** ajustado TTM
  $8,86 → 25,0x; GAAP TTM $5,06 (4T25 con $104,5M de provisión legal) → 43,8x; ajustado consenso 2027 $14,11 → **15,7x**.
  EV/ventas TTM ($4.619M) 3,0x.
- **Qué descuenta el precio (reverse):** para rendir el hurdle core (12%/año a 3 años) el valor por acción a fines de
  2029 debe ser $311; con mi caja neta base de 2029 (~$1.095M) y 12x, exige **EBITDA ajustado 2029 ≈ $1.462M**; para 15%,
  ≈ $1.591M. Mi base 2029 es $1.503M: **el precio ya descuenta aproximadamente mi escenario base sin asignar
  probabilidad al bear**. A 14x (múltiplo actual de Cummins-Caterpillar promedio) el 15% exige ~$1.363M.
- **Movimientos >30% en 6 meses (explicados donde pude):** máx $296 (fin de junio, tras el 2º acuerdo hyperscale del
  24-jun) → ~$184-187 a fines de agosto (−37%): el 2T26 (29-jul) batió por ~$71M de reintegros de aranceles y recortó
  Residencial a high-single digit; Zacks registró −23,6% en un mes. La magnitud de la caída post-2T **no la puedo
  explicar del todo** (brecha informativa; lo que sigue es hipótesis no verificada: rotación sectorial del "AI trade").
  Amazon (16-sep): salto intradía a ~$232 (cobertura: +20-40%). Tras el 3T (28-oct): ventas por debajo del consenso
  ($1,29B vs ~$1,32B) y guía de margen bruto 4T 37-38% → mínimo ~$169 (sem. 2-nov). Recuperación a $220-238 en
  diciembre **sin 8-K ni noticia que la explique** (brecha informativa). Desde el mínimo de dic-25 ($136) la suba es
  la re-calificación por data center: acuerdos hyperscale (feb-jun), Investor Day (mar) y Amazon (sep).

## 4. Escenarios — tablas por año × escenario (Adj. EBITDA de la compañía, USD; horizonte FY2029, 3 años)

**Arquetipo y horizonte:** industrial cíclico establecido con un vector secular nuevo (data center) → 3 años. Métrica
terminal: **Adj. EBITDA (definición de la compañía, base credit agreement)**, la misma en los tres escenarios, con
EV/EBITDA. Como suma SBC (~$55M/año) y legales recurrentes, en el puente resto ambos: el SBC se neutraliza con
recompras equivalentes (~$55M/año en base/bull) y los legales van como costo de caja (~$30M/año).

**Punto de partida FY2026E:** ventas ~$4.940M (guía +mid-to-high teens; consenso $4.937M), Adj. EBITDA ~$1.025M
(incluye ~$81M de reintegros → ~$945M limpio), data center ~$500M (secundaria), deuda neta 30-sep $939,9M → fin-2026
~$789M (FCF 4T ~$165M − ~$14M de recompra anti-SBC).

Supuestos comunes del puente: D&A $245-290M, intereses $55M→$20M (deuda neta cayendo), impuesto 24,5% (tasa efectiva
9M26 24,3%), capex $260-330M (3,5-4% de ventas: por encima de la meta 3-3,5% por la triplicación de capacidad),
capital de trabajo 12% de las ventas incrementales, acciones diluidas 59,56M + warrant de Amazon neto (cashless).

**BASE (p=0,50)** — se entrega el backlog 2027 (data center $2.100M), data center se estabiliza ~$2.800-3.000M en
2028-29 (debajo de la capacidad de $4.000M: competencia y digestión parcial), Residencial crece mid-single digit con
apagones promedio a margen Adj. EBITDA 25% (27% en 3T26, sin reintegros), C&I a 15,0-15,5% (apalancamiento operativo
sobre 12,5-13,4% actual; Enercon). Corporativo −$45/−50M.

| FY | Ventas | Resid. | C&I (de ello DC) | Adj. EBITDA | Margen | FCF | Recompra anti-SBC | Deuda neta fin | Acciones dil. |
|----|--------|--------|------------------|-------------|--------|-----|-------------------|----------------|---------------|
| 2026E | $4.940M | ~$2.700M | ~$2.290M (~$500M) | $1.025M (incl. ~$81M aranceles) | 20,7% | ~$450M | $0 (4T ~$14M) | $789M | 59,6M |
| 2027 | $6.750M | $2.850M | $3.950M ($2.100M) | $1.260M | 18,7% | $483M | $55M | $361M | 59,7M |
| 2028 | $7.750M | $2.950M | $4.850M ($2.800M) | $1.429M | 18,4% | $715M | $55M | −$299M | 59,8M |
| 2029 | $8.100M | $3.050M | $5.100M ($3.000M) | **$1.503M** | 18,6% | $852M | $55M | **−$1.095M** | 59,9M |

FCF 2027 = EBITDA $1.260M − intereses $55M − impuestos $214M − legales/otros $30M − capex $260M − capital de trabajo
$217M = $483M. FCF bruto acumulado 4T26-2029 **$2.215M**; recompras anti-SBC $179M; amortización programada de deuda
$121M (dentro del FCF). Salida **12x** (≈ Cummins TTM 12,3x; terminal con ~5% de crecimiento y margen ~19%) → EV
$18.036M + caja neta $1.095M = equity $19.131M / 59,9M → **$319/acción**.

**BULL (p=0,20)** — data center escala a la capacidad (2,4/3,5/4,2 mil millones; programa Amazon de $8.000M se
acelera + nuevos hyperscalers), Residencial con años de apagones fuertes (26%), C&I sube a 16-17% (precio + Enercon).

| FY | Ventas | Resid. | C&I (de ello DC) | Adj. EBITDA | FCF | Deuda neta fin |
|----|--------|--------|------------------|-------------|-----|----------------|
| 2027 | $7.150M | $2.900M | $4.300M ($2.400M) | $1.397M | $499M | $345M |
| 2028 | $8.500M | $3.000M | $5.550M ($3.500M) | $1.648M | $793M | −$393M |
| 2029 | $9.450M | $3.100M | $6.400M ($4.200M) | **$1.844M** | $1.003M | **−$1.341M** |

FCF bruto acumulado 4T26-2029 **$2.460M**; recompras anti-SBC $179M. Salida **14x** (entre Cummins 12,3x y
Caterpillar 17,8x: mayor crecimiento y margen que el base) → EV $25.816M + $1.341M = $27.156M / 60,3M acciones (warrant
más vestido, neto cashless ~0,7M) → **$450/acción**.

**BEAR (p=0,30)** — la tesis FALLA: digestión del capex de hyperscalers con cancelaciones/aplazamientos (data center
$1.600M en 2027 → $1.200M → $1.000M), precio por MW cae al normalizarse la oferta, y el Residencial vuelve a un régimen
de pocos apagones como 2023/2H25 (Residencial $2.300M a 21%). **Anclado al piso real:** sin data center, las ventas
bear 2029 ($4.050M) igualan FY2023 ($4.023M) / FY2025 ($4.209M); el margen bear (14,7%) queda **por debajo del peor
margen Adj. EBITDA real reciente (17,0% en FY2025)**, porque el data center a bajo precio diluye.

| FY | Ventas | Resid. | C&I (de ello DC) | Adj. EBITDA | FCF | Deuda neta fin | Acciones dil. |
|----|--------|--------|------------------|-------------|-----|----------------|---------------|
| 2027 | $6.000M | $2.600M | $3.450M ($1.600M) | $984M | $300M | $490M | 59,9M |
| 2028 | $5.350M | $2.400M | $3.000M ($1.200M) | $840M | $300M | $190M | 60,2M |
| 2029 | $5.050M | $2.300M | $2.800M ($1.000M) | **$741M** | $300M | **−$110M** | 60,5M |

FCF del bear recortado a ~$300M/año (por debajo del cálculo mecánico de $340-490M) por costos de cancelación/
penalidades contractuales, inventario y capacidad ociosa, y legales; sin recompras (el SBC diluye ~1,5%). FCF bruto
acumulado 4T26-2029 **$1.050M**. Sin emisión de acciones ni deuda nueva (los covenants aguantan, ver sección 2).
**UNA sola penalidad:** valle de métrica con múltiplo de valle REAL, no deprimido: **11,5x** — al mínimo de 52 semanas
($136,25, 29-dic-25) el mercado pagó EV ~$8.987M (58,68M acciones + deuda neta $991,7M al 31-dic-25) = **11,3x** el Adj.
EBITDA TTM conocido a esa fecha ($795M, 4T24+9M25) y 12,6x el FY25 realizado ($716M). EV $8.522M + caja neta $110M =
$8.632M / 60,5M → **$143/acción** (−35,6%). Contraste: el bear coincide con el precio del mínimo de dic-25, cuando el
data center era solo una promesa.

**Reconciliación métrica obligatoria ↔ escenarios.** Historia (serie del pack, GAAP op. income + D&A): promedio 8 años
$583M, récord $813M (FY2021); Adj. EBITDA FY24 $789M, FY25 $716M. Mid-cycle del negocio ACTUAL = **$1.190M** (Residencial
a apagones promedio ~$2.800M × 24,5% = $686M + C&I con data center sostenido ~$2.000M/año, ~$3.900M × 14% = $546M −
corporativo $45M). Está **+46% sobre el récord ajustado**: lo justifica un cambio estructural demostrable — línea nueva
de producto con backlog firme ($4.500M, Amazon $2.400M 2027-28 en 8-K) y capacidad física en construcción — más M&A
(~$346M). No lo trato como normalización "gratis": si el data center no se sostiene, el mid-cycle vuelve a ~$800M (bear).
Valor mid-cycle: $1.190M × 12x + caja neta base 2029 $1.095M → **$257/acción**. E[V] de escenarios **$292,6** → **+14%**
(dentro de ±20%). La diferencia: el base 2029 ($1.503M) está +26% sobre el mid-cycle por data center $3.000M vs $2.000M
(+~$155M), crecimiento residencial (+~$76M) y apalancamiento C&I (+~$80M) — expansión, no normalización probada.

## 4bis. Retorno — las DOS métricas (+ sensibilidad)

- **E[V] = 0,20·$450 + 0,50·$319 + 0,30·$143 = $292,6/acción.** E[V]/precio = 1,32x → **CAGR del valor esperado 9,7%/año**
  a 3 años.
- **Promedio ponderado de CAGR por escenario: 7,7%/año** (bull +26,7%, base +13,0%, bear −13,6%).
- **Distribución:** 20% de +103% / 50% de +44% / 30% de −36%. **Pérdida permanente del bear: −35,6%** (no es quiebra: es
  de-rating a 11,5x sobre un EBITDA de valle; el balance no fuerza dilución).
- **Ambas métricas quedan POR DEBAJO del hurdle core (12%)** y del satélite (15%).
- **Sensibilidad:** bear con EBITDA $900M (en vez de $741M) → bear $173, E[V] $302, CAGR 10,8%. Base a 14x (en vez de
  12x) → base $370, E[V] $318, CAGR 12,8%. Ambos → E[V] $327, CAGR 13,8%. Probabilidades 20/60/20 → E[V] $310, 11,9%.
  **La zona pivota sobre el múltiplo terminal del base y la P(bear):** solo con múltiplo de "infra eléctrica" (14x+)
  el retorno supera el hurdle core.
- **Zona (información, no orden):** con hurdle core 12%, precio de compra ≤ $292,6/1,12³ = **$208**; recorte ≥
  $292,6/1,08³ = **$232**. Precio $221,53 → entre ambos.

## 5. Futuro / invertibilidad

**Riesgo remanente: ESCALA** (¿triplica capacidad y entrega $2.000M+ de data center en 2027 sin romper margen,
calidad ni contratos?). No hay riesgo científico ni comercial básico: hay contratos vinculantes (Amazon, primer
hyperscaler con ~$700M comprometidos) y ventas reales a data centers (~$500M en 2026).
**Primera inflexión verificable (≤24m):** ventas de data center 2027 >$2.000M con margen C&I ≥15% — se ve en los 10-Q
de 2027 y el 10-K FY27 (feb-2028). Validación de terceros: Amazon (warrant atado a pagos de hasta $8.000M) y al menos dos
hyperscalers con acuerdos globales. **Financiación:** 100% interna (FCF + revolver $994M sin uso); no requiere equity.
**Tracción: 3** (vinculante con backlog; los contratos de algunos clientes tienen derechos de cancelación → no es 4).
**Test de atraso ("todo sale bien pero 2 años más tarde"):** el data center llega a $3.000M recién en 2031. Mientras,
Residencial + C&I legado generan FCF de $250-400M/año (FY25, año malo: $268M), la deuda neta baja, los covenants
quedan holgados (≤~2x). El costo es de oportunidad + capex de capacidad ociosa (~$150M/año sobre lo de mantenimiento)
y un múltiplo que se comprime hacia 11-12x: el valor 2029 caería hacia ~$230-250 → retorno ~1-4%/año. No hay riesgo
de solvencia.
**Supuesto crítico no verificado:** que el margen de la línea data center sea al menos el del C&I (~13-15%) a escala
y que se sostenga cuando la oferta de los incumbentes se normalice — Generac no publica el margen por línea y depende
de un motor de terceros (Baudouin).
**Dependencia de política pública:** baja directa; aranceles (los reintegros IEEPA de 2026 no se repiten; nuevas
medidas comerciales podrían afectar un motor de origen europeo con dueño chino — no verificado).

## 6. Riesgos / red flags

- **Captura de valor de integrador:** no controla el motor (Baudouin, proveedor externo); si el motor escasea o se
  encarece, Generac lo absorbe. Riesgo de proveedor único señalado en el 10-K.
- **Contratos de data center** con derechos de cancelación, requisitos de entrega y exposición a reclamos (8-K 3T26).
- **Concentración de clientes** en pocos hyperscalers (Amazon: hasta $8.000M; montos por cliente no publicados).
- **Calidad del Adj. EBITDA:** reintegros de aranceles (~$81M en COGS 9M26), legales recurrentes (≥$22M/año, $104,5M en
  4T25), SBC ($54M/año) — el EBITDA de caja es ~$100M menor que el ajustado.
- **Ciclicidad residencial** (apagones): 4T25 −23% en residencial; dos años de ventas en baja en los últimos cuatro.
- **Litigios/regulatorio:** DOJ/EPA/CARB (emisiones de portátiles), acción colectiva nueva de standby (sep-26), garantía
  clean energy.
- **Dilución:** warrant Amazon hasta 1,69M acciones (2,9% de las básicas) a $200,93 (cashless).
- **Brechas informativas:** caída jun→ago y suba nov→dic no explicadas del todo; márgenes por línea de data center no
  publicados; desglose del backlog por año/cliente no publicado (solo "más de la mitad en 2027", secundaria).
- **Problemas del DATA PACK:** (1) `antidilutive_shares` = 129.000.000 es un **error de escala ×1000**: el 10-Q dice
  ~129.000 opciones/RSU antidilutivas en 9M26 → el `flag_instrumentos_dilutivos` ("219% de las básicas") es falso; el
  único instrumento material es el warrant de Amazon. (2) `deuda_total` $1.215,5M omite préstamos de corto plazo
  ($53,1M) y leasing financiero/otros (~$95M neto de OID) → deuda de balance $1.333,6M; EV del pack subestimado en
  $118M. (3) `cash_used_ops_q` y `capex_q` son del 1T26 (known_at 2026-05-05), no del 3T (OCF 3T $171,0M; capex $39,25M).
  (4) `dividendos_pagados` ($293K) es dividendo a minoritarios de una subsidiaria, y el `_q` es de 2019. (5) `rpo`
  $211M es de 2025-11 y no captura el backlog de data center ($4.500M) → `ev_rpo` 65,7x y `backlog_coverage` 0,05x
  engañan. (6) `fcf` y `revenue_growth_yoy` (−2%) son FY2025; el TTM es FCF $414,5M (con $91M de reintegros) y ventas
  +9,7%. (7) "cash_used_ops" es en realidad flujo operativo positivo. (8) El cuello lista "RR" como competidor —
  ambiguo (¿Rolls-Royce/mtu?); verificar el ticker.

## 7. COMPROMISOS

- **Escenarios (FY2029, Adj. EBITDA USD, EV/EBITDA, horizonte 3 años los tres):**
  - **bull:** $1.844.000.000 × 14,0 · p=0,20 · FCF acumulado 4T26-29 +$2.460.000.000 · recompras anti-SBC $179.000.000
    (~0,54M acciones a ~$330) · amortización de deuda $121.250.000 · sin emisiones · dilución SBC ~1,2% · valor $450.
    **Fundamento de p:** tasa base `gr_sales_20_3y` (~22% de las empresas sostienen ≥20% de CAGR de ventas 3 años); el
    bull exige 24% de CAGR 2026-29 Y margen C&I 17% Y 14x; el backlog firme de 2027 sube la probabilidad del primer año
    pero la conjunción con margen y múltiplo la baja → 0,20 (juicio sobre tasa base, confianza media).
  - **base:** $1.503.000.000 × 12,0 · p=0,50 · FCF acumulado +$2.215.000.000 · recompras anti-SBC $179.000.000 (~0,69M
    acciones a ~$260) · amortización $121.250.000 · sin emisiones · dilución SBC ~1,2% · valor $319. **Fundamento de p:**
    juicio propio, confianza media: más de la mitad del backlog de $4.500M se entrega en 2027 (secundaria) y Amazon
    comprometió $2.400M para 2027-28 en el 8-K, lo que hace probable el 2027; 2028-29 dependen de la continuidad del
    capex de hyperscalers, sin tasa base aplicable (`sin_muestra`).
  - **bear:** $741.000.000 × 11,5 · p=0,30 · FCF acumulado +$1.050.000.000 · sin recompras · amortización $121.250.000 ·
    sin emisiones ni deuda nueva · dilución SBC ~1,5% · valor $143. **Fundamento de p:** juicio propio, confianza
    media-baja: en los últimos 4 años fiscales Generac tuvo 2 de ventas en baja (FY23 −12%, FY25 −2%, serie del pack) y el
    capex de infraestructura de data centers tuvo pausas en el pasado; los contratos de data center admiten cancelaciones;
    el bear exige además que el data center caiga a la mitad, por eso 0,30 y no 0,50.
- **Ajustes del balance de hoy (fuera del FCF):** pasivo tipo deuda fuera del pack: préstamos de corto plazo + leasing financiero + otros por $118.076.000 al 30-sep-2026 (deuda de balance $1.333.612.000 vs $1.215.536.000 del pack; fuente: balance del 10-Q/EX-99.1 3T26 y nota de deuda del 10-Q, leasing financiero $90.955.000). Ningún otro ajuste (no hay caja restringida material ni emisiones posteriores).
- **Instrumentos:** warrant de Amazon: hasta 1.693.745 acciones a $200,9266 (307.954 vestidas; resto por pagos de hasta
  $8.000M; vence 2033-09-16; cashless; sin capped call). Deuda: TLA $700M (2030) y TLB $490M (2031), ya en la deuda
  XBRL. **Sin convertibles ni preferidas.**
- **Caja neta terminal (base):** +$1.095.000.000 (bull +$1.341M; bear +$110M).
- **Falsador principal (DURO, vara externa económica, calibrado, NO disparado):** **revenue FY2027 < $6.100.000.000**
  (10-K FY2027, tag XBRL `revenue`), fecha límite 2028-02-29. Calibración: base 2027 $6.750M, bull $7.150M, bear $6.000M;
  consenso FY2027 ~$6.932M (Yahoo, 20 analistas, +40%). Por debajo de $6.100M el data center 2027 no llegó a ~$1.700M
  → el camino base/bull queda descartado. No está disparado (FY2027 no reportado). Consecuencia: RECORTE_50 (puede
  mezclar ruido residencial de apagones).
  - **Secundario (BLANDO):** margen Adj. EBITDA del segmento C&I FY2027 < 13,0% (nota de segmentos del 10-K; hoy 12,5% en
    3T26 / 13,4% en 9M26 con reintegros) → el data center escala dilutivo, la captura de valor del integrador falla.
    Base 15%, bear 12,5%. Consecuencia: REVISION.
  - **Secundario (BLANDO, compuesto):** la compañía informa backlog de data center < $3.000M en cualquier actualización
    trimestral antes de 2027-12-31 **O** divulga cancelación/aplazamiento material de volúmenes de Amazon u otro
    hyperscaler → REVISION.
- **Clasificación: CORE** (riesgo de ESCALA, autofinanciado, inflexión verificable en 2027, tracción 3; compañía
  establecida con FCF positivo a través del ciclo y apalancamiento 1,05x). Hurdle 12%.
- **Arquetipo: cíclica** (industrial con vector secular). Métrica obligatoria: **EV/EBITDA mid-cycle, rango 11-13x**;
  mid-cycle Adj. EBITDA $1.190.000.000 (rango $1.100-1.250M). Valor a mitad de ciclo por acción HOY (deuda neta $939,9M,
  59,9M acciones): **$186 (11x × $1.100M) a $256 (13x × $1.250M)**.
- **Factores/drivers:** ai_datacenter_capex (primario: data center ~31% de las ventas 2027 base y el 100% del backlog
  de $4.500M); costo_de_capital (secundario: residencial = bien durable financiado, 12% de ventas por floor-plan, ciclo de
  vivienda); politica_industrial_us (secundario: aranceles — reintegros IEEPA 2026, motor importado). Correlaciona con
  Cummins/Caterpillar/Vertiv/Eaton y con cualquier nombre de capex de data center.
- **Variant perception:** el consenso 2027 (ventas $6.932M, EPS ajustado $14,11; precio objetivo medio $289, 18
  analistas) ya incorpora el salto de data center; mi base 2027 ($6.750M) es apenas más baja. **No difiero en "¿hay
  rampa en 2027?"**. Difiero en: (a) el **margen** de la rampa — el C&I a 12,5% y la guía de margen bruto 4T 37-38% dicen
  que el data center diluye; un integrador sin motor propio no captura como Cummins/CAT; (b) la **durabilidad 2028-29**
  (capacidad de la industria entrando + digestión) y (c) el **múltiplo terminal**: el precio parece pagar algo entre
  Cummins y Vertiv; yo uso Cummins. Se resuelve con el margen C&I trimestral de 2027 y los anuncios de backlog para
  2028 (10-Q de mayo/agosto/noviembre 2027).
- **Checkpoint 12m:** revenue FY2027 (period_end 2027-12-31) = $6.750.000.000.
- **Convicción: 0,45** — evidencia primaria fresca y balance sólido, pero el margen de data center es desconocido, dos
  movimientos de precio sin explicar del todo, y el E[V] (9,7%/año) queda bajo el hurdle core con la P(bear) que
  considero honesta.


---

<!-- VICR: data/goteo/cola/VICR-56213c39146c/memo.md -->

# MEMO DE INVERSIÓN — VICOR (VICR) · deep fiel (goteo) · 2026-12-23

**Frescura:** 10-Q 3T26 (period 2026-09-30, accn 0001193125-26-431231, LEÍDO completo: balance, resultados, flujo,
notas 1-12, MD&A, liquidez, Parte II), 8-K 20-oct-2026 + EX-99.1 (resultados 3T26), 10-K FY2025 (accn
0001193125-26-085102: estado de resultados con regalías y acuerdo de patentes, flujo 2023-25, concentración, opciones,
liberación de la reserva fiscal), 10-Q 2T26 y EX-99.1 2T26, 8-K 27-ago-2026 (recompra $150M), 8-K 10-sep-2026 (estatutos),
Form 4 de oct-dic 2026 (ventas del CEO y de un VP), transcripciones del call 2T26 y 3T26 (Motley Fool, no oficiales),
consenso Yahoo (3 analistas), múltiplos de MPWR/AEIS (Yahoo), serie diaria y mensual de precios (Yahoo) y prensa de
mercado jul-dic 2026. Toda la evidencia central tiene ≤64 días (10-Q del 26-oct) salvo la serie histórica.

**Barrido de eventos materiales (cito o descarto CADA UNO):**
- **8-K 20-oct-2026 (ítems 2.02/9.01) — resultados 3T26.** Revenue $197,1M (+78,5% a/a, +37,5% t/t), regalías $66,6M,
  margen bruto 68,3%, op. income $72,1M, backlog $406M, caja $513,1M. Material: es la base de todo el memo. En el call
  del mismo día: **guía 4T26** = producto +~10% t/t y **regalías de al menos $43M "assuming no new license agreements"**
  → revenue 4T ≈ $186-187M, es decir una **BAJA secuencial** vs $197,1M (la parte de "catch-up" del 3T no se repite).
- **Licencia VPD a un hyperscaler (comunicado del 30-nov-2026, SIN 8-K):** no exclusiva, vigente desde el 1-ene-2027;
  "does not include payment, nor a release, for prior infringement by its suppliers, including Delta Electronics". Monto
  y tasa NO publicados. Material para las regalías 2027 (cuantía desconocida). El barrido del pack no la lista (no hubo 8-K).
- **USITC 337-TA-1526 (VPD), instituida el 9-oct-2026** a pedido de Vicor contra Delta, Infineon, Luxshare, Monolithic
  Power Systems, Quanta/Foxconn (lista según prensa), pide exclusión limitada + cease-and-desist. Fecha objetivo
  15-may-2028 y determinación inicial 13-ene-2028 según la notificación USITC del 15-dic-2026 — **leída solo vía
  buscador (usitc.gov devolvió 403); no verificada contra el documento**. Hay un primer caso (337-TA-1484, convertidores
  de potencia para datacenter, instituido feb-2026; determinación inicial ~20-may-2027, objetivo ~20-sep-2027 — mismas
  salvedades de verificación).
- **8-K 27-ago-2026 (8.01) — nueva autorización de recompra por hasta $150M**, sin vencimiento. En el 3T **no se recompró
  nada** (tabla de la Parte II del 10-Q: cero en jul-sep). Previo al 10-Q, ya reflejado. Lo modelo como recompras
  discrecionales en base/bull.
- **8-K 10-sep-2026 (5.03) — enmienda de estatutos** (remoción de directores, art. II §6). Gobernanza; no cambia el valor.
- **Form 4:** el CEO (Patrizio Vinciarelli) vendió **40.000 acciones comunes el 1 y 2-oct-2026 a $307-330** (~$12,5M),
  quedando con ~8,33M comunes directas (más su posición Class B, no verificada acá). Un VP (Philip Davies) ejerce opciones
  a $33,96 y vende ~3.000 acciones por mes (oct $307-322, nov $175-192, dic $146-158). El director D'Amico adoptó un plan
  10b5-1 de hasta 33.562 acciones (10-Q). Ventas chicas respecto de la tenencia; las descarto como dato de valuación pero
  las anoto como señal (el fundador vende en la parte alta).
- **Emisiones / deuda / M&A:** ninguna. Sin deuda financiera, sin convertibles, sin warrants, sin ATM ni shelf. Compra de
  "dos sitios adicionales" para fabs (CEO, EX-99.1): **monto NO publicado**.

**Correcciones del DATA PACK (críticas):**
1. **Acciones / market cap — falsa alarma del pack:** `flag_shares_divergentes` y `flag_market_cap_no_reconcilia` saltan
   porque el feed de Yahoo da solo la clase común (34.430.882). VICR es **dual-class**: común 34.430.882 + **Class B
   11.717.718 (10 votos)** = **46.148.600** (portada del 10-Q). $132,67 × 46,15M = **$6.122M = el market cap del pack**:
   reconcilia exacto. El EV del pack ($5.609M) está bien. Diluidas 3T26: **47,609M** (uso 47,6M por acción).
2. **`revenue` FY2025 = $452,7M INCLUYE un acuerdo de patentes de $45,0M** (tag `Revenues` = "total net revenues and
   patent litigation settlement"). Las ventas netas reales FY2025 fueron **$407,7M** (+13,5%, no +26,1%). Por eso
   `revenue_growth_yoy` (26,1%), `ev_revenue` (12,39x), `revenue_record_fy` y `gross_profit` FY2025 ($259,4M) están
   contaminados.
3. **Op. income histórico con one-offs:** FY2025 $81,8M incluye +$45M del acuerdo −$5,1M de honorarios → **limpio ~$41,9M**;
   FY2024 −$1,3M incluye **$19,5M de contingencia SynQor** → **limpio ~$18,2M**. La serie `ebitda_proxy_historia_fy` limpia
   queda: FY18 $41M · FY19 $24M · FY20 $28M · FY21 $67M · FY22 $41M · FY23 **$69M (récord limpio)** · FY24 ~$37M · FY25 ~$63M
   → **promedio 8a ~$46M**. El récord "FY2025 $103M" del pack es el acuerdo de patentes.
4. **`fcf` $119,2M es FY2025** (incluye el cobro de $45M). El FCF TTM es OCF $96,1M − capex $45,2M = **$50,9M** (deprimido por
   el pago SynQor de $28,6M y +$61,8M de cuentas por cobrar). `fcf_yield` 1,95% es rancio.
5. **`dilucion_12m_pct` 71% es un artefacto** (ventana 2015→2026 contra un tag de 2015 de solo la clase común). Real:
   45,26M (31-dic-2025: 33.532.377 + 11.726.718) → 46,14M (30-sep-2026) = **+1,9% en 9 meses** (ejercicio de opciones).
6. Tags rancios sin efecto: `dividendos_pagados` (2014; VICR no paga dividendo), `recompras_q` (2014), `capex_q`,
   `d_and_a_q` y `cash_used_ops_q` (son del 1T26). El TTM de op. income ($139,6M) y de revenue ($560,7M) SÍ están limpios
   (el acuerdo de 2025 cae dentro de FY y de 9M25 y se cancela).

---

## 1. Negocio y posición

**Modelo:** Vicor diseña y fabrica **módulos de potencia modulares** (conversión DC-DC, 48V) en su planta de Andover, MA
("ChiP Fab-1"), y **licencia sus patentes** a OEMs e hyperscalers. Dos líneas: **Advanced Products** (arquitectura FPA,
"current multipliers", **Vertical Power Delivery — VPD** para procesadores de IA; incluye las regalías) y **Brick Products**
(convertidores tradicionales para defensa, industrial, test, transporte). 3T26: Advanced $138,9M (de los cuales **regalías
$66,6M**, producto ~$72,2M), Brick $58,3M. 9M26: producto $341,4M + regalías $112,0M = $453,4M.

**Dónde se captura el valor:** el cuello técnico de la IA es entregar >1.000A a muy baja tensión junto al procesador
(densidad de corriente). Vicor sostiene que su **VPD de 2ª generación** (current multipliers de alta densidad) resuelve
lo que los reguladores VR/IVR de 1ª generación no pueden ("competitors are challenged to deliver on two key
specifications, current gain and current density" — CEO, call 2T26). Captura por DOS vías: (a) **producto** — "Most
customers, they are single source with us" (CEO, call 3T26); margen bruto de producto ~52% en el 3T26 (costo $62,4M sobre
$130,5M); (b) **regalías** (~100% de margen bruto, menos ~20% de honorarios legales de contingencia) cuando el cliente
prefiere que otro fabrique con licencia (cadena multi-fuente). Es un modelo de **IP + fab propia**, no de commodity.
Los competidores (MPS, Infineon, Delta) son mucho más grandes (MPWR: revenue TTM $3,74B) y fabrican VPD de 1ª
generación que Vicor acusa de infringir; **la captura de Vicor depende de que sus patentes se sostengan** (ITC) y de que
los clientes adopten la 2ª generación. Si las patentes caen, el valor se lo quedan los proveedores de escala.

**Concentración:** el 10-K lo dice explícito: "the Company has derived the majority of its revenue from Advanced Products
in any given year from either one customer or a limited number of customers". Un cliente = 11,1% (2025), 12,1% (2024),
10,7% (2023) del total. Cuentas por cobrar saltaron de $60,7M a **$122,5M** en 9 meses (DSO alto; coherente con regalías
facturadas a pocos licenciatarios — inferencia).

**Respuesta de la oferta:** la propia Vicor triplica: "With the purchase of two additional sites within 30 miles of ChiP
Fab-1 in Andover, we will be able to provide a nearly 5X increase in capacity from 3 Fabs, relative to Fab-1" (EX-99.1).
Fab-1 está "closer to getting to full capacity utilization"; **Fab-2: equipamiento inicial en el 2T27**, rampa 2028
("as we bring on the second fab in late 2027, 2028" — call 2T26); Fab-3 sin fecha. Del lado de los rivales, la oferta
de VPD de 1ª generación ya existe a escala (Delta, MPS, Infineon). La pregunta no es si hay oferta sino de quién es la IP.

**Qué paga el mercado sobre normalizado:** hoy EV $5.609M = **~25x el EBITDA mid-cycle que estimo ($220M)** y **~120x el
promedio histórico limpio ($46M)**. El precio paga la expansión (Fab-2 + regalías), no el negocio normalizado.

**Contrafáctico (cómo decepciona el sector que todos aman):** ya pasó. En 2023 Vicor perdió peso en un cliente de IA
(la class action de 2024 alega declaraciones engañosas "about the Company's commercial relationship with an existing
customer" en 2023; desestimada con permiso de enmendar): ventas FY2024 −11,4% ($405,1M → $359,1M), op. income limpio de
$51M a ~$18M; la acción cayó de $164,76 (nov-2021) a **$30,90 (abr-2024), −81%**. El negocio de producto es de pocos
clientes y de diseños que se ganan/pierden por generación de GPU.

**Reinversión:** recorrido grande (Fab-2/Fab-3 para ~5x de capacidad) con financiamiento propio ("we are going to be able
to fund, Fab 2 and in due course, Fab 3 without need for raising any capital" — call 3T26) y crédito fiscal del 25% para
manufactura avanzada (cobró $19,5M en 2026). Costo de Fab-2/3 **no publicado** ("we are not prepared to share any details
today"). ROIC incremental: en el 3T26 el op. income anualizado (~$290M, con catch-up de regalías) sobre ~$390M de capital
operativo (patrimonio $906M − caja $513M) da >50% antes de impuestos — inflado por regalías sin capital; en la historia
2018-2024 (márgenes operativos 5-15% sobre un patrimonio de $500-700M) el ROIC fue mediocre. Recompra discrecional
($150M autorizados, $0 usados en el 3T); sin dividendo.

## 2. Funding y calidad financiera (POR FLUJO + disponibilidad real)

**Se autofinancia, pero el aumento de caja de 2026 NO es todo generación:**
- **9M26 (10-Q):** OCF **$80,4M** (después de −$28,6M de pago a SynQor y −$61,8M de aumento de cuentas por cobrar); capex
  **$39,7M** → **FCF 9M = $40,7M**. Créditos fiscales de manufactura avanzada +$19,5M (inversión), rescate de un ARS +$3,0M,
  **ejercicio de opciones/ESPP +$47,1M** (financiamiento). Caja: $402,8M → **$513,1M (+$110,3M)**. Es decir, **~43% del
  aumento de caja vino de empleados ejerciendo opciones** (dilución, no generación).
- **3T26 solo:** OCF $69,7M − capex $16,1M = **FCF $53,6M** (run-rate ~$215M/año con regalías altas).
- **Balance 30-sep-2026:** caja $513,1M (money market $461,1M + caja $52,1M), **cero deuda financiera**, leasing $7,2M,
  compromisos de capex $14,0M + $7,4M recibidos sin pagar. Pasivos totales $75,0M. Ratio corriente 11,4x.
- **Fuentes realmente disponibles:** caja $513M + FCF. **No hay revolver ni línea de crédito** reportada en el 10-Q
  (no existe una fuente bancaria comprometida); no hay ATM ni shelf. La empresa no la necesita hoy.
- **Test de atraso cuantificado:** si Fab-2 + regalías llegan 2 años tarde, el EBITDA 2029 queda en ~$320M (≈ mi 2027
  base); con capex de Fab-2 de ~$240M en 2027-28 (supuesto mío; el costo real no está publicado) y FCF del negocio actual,
  la caja neta nunca baja de ~$450M. **No hay riesgo de solvencia ni de emisión forzada**; el costo del atraso es de
  retorno: a 16x, ($320M×16 + ~$0,9B)/48,4M ≈ **$124/acción en 2029 (≈ −2%/año)**.
- **Impuestos:** la reserva de valuación se liberó en dic-2025 ($43,6M de beneficio en el 4T25); la tasa efectiva 9M26 fue
  3,1% (deducciones por opciones) y 19,6% en el 3T. Proyecto 21% normalizado.

## 3. Valuación que exige el precio

- **Precio $132,67** (22-dic). **−65,3% desde el máximo de 52s $382,65** (30-jun-2026, cierre récord $379,78); mínimo 52s
  $105,25. +21% en 2026 (cierre 2025: $109,60).
- **Market cap $6.122M** (46,15M acciones), **EV $5.609M** (caja $513M, sin deuda).
- **TTM (4T25+9M26):** revenue $560,7M; op. income $139,6M (limpio); D&A $21,5M → **EBITDA $161,1M** →
  **EV/EBITDA TTM 34,8x**; EV/ventas 10,0x. P/E TTM reportado ~35x (EPS diluido $3,83) pero incluye la liberación fiscal de
  $43,6M; con impuesto normalizado 21% sobre el resultado antes de impuestos TTM ($157,4M) el EPS es ~$2,61 → **P/E ~51x**.
- **Run-rate 4T26** (guía): revenue ~$187M/trim; EBITDA estimado ~$63M/trim → **EV/EBITDA ~22x** anualizado.
- **NTM / 2027:** consenso (3 analistas) revenue 2027 **$924M** (rango $830-977M), EPS **$6,07** → **P/E 2027 21,9x**; EBITDA
  implícito ~$377M → EV/EBITDA ~14,9x. Con MI base 2027 (revenue $840M, EBITDA $321M, EPS ~$5,16): **EV/EBITDA 17,5x,
  P/E 25,7x**.
- **Qué exige el precio:** con 48,4M acciones y ~$1.050M de caja neta en 2029, rendir el **hurdle de 15%/año a 3 años**
  exige un EV 2029 de ~$8.720M → a 16x, **EBITDA FY2029 ~$545M** (3,4x el TTM; 2,5x el mid-cycle; requiere Fab-2 llena +
  regalías creciendo). Para rendir 10%/año alcanza con **~$470M**, que es exactamente mi base. El precio está calibrado
  a un base razonable, no a un bear.

**Movimientos >30% en 6 meses (explicados donde puedo; serie diaria Yahoo):**
- **Ene→jun-2026 +249%** ($109,6 → $379,8): backlog $177M → $301M → $380M, regalías creciendo (1T $15,0M → 2T $30,4M),
  guía "over $600 million in 2026 revenue" (call 2T26) y narrativa VPD de IA. Explicado por fundamentos + expansión de múltiplo.
- **Julio −45%** ($379,8 → ~$192 el 28-jul; −19,2% el 2-jul, −11,4% el 16-jul, −7,1% el 21-jul con resultados 2T): la prensa
  lo atribuye a toma de ganancias con P/E forward ~70x, ventas del CEO por plan 10b5-1 y un recorte de precio objetivo
  (Needham $400→$320). **Sin hecho fundamental negativo identificado → es una hipótesis (de-rating), no un hecho.**
- **Sep +68%** ($184 el 15-sep → $308,6 el 1-oct): Vicor subió la guía del 3T de ~+10% a **>+20% t/t por regalías de una
  licencia no exclusiva** (Motley Fool, 25-sep) + queja ITC del 9-sep + recompra de $150M (ago).
- **Oct −38%** ($308,6 → $191,5 el 16-oct, antes de resultados; −15,7% el 22-oct después): el tramo PRE-resultados no lo
  puedo explicar con un hecho (brecha informativa); el post-resultados coincide con la guía de regalías ≥$43M que implica
  una **baja secuencial del revenue** y un EPS $1,33 vs $1,39 de consenso (Earnings Whispers; otra fuente da consenso
  $1,24 — las fuentes no coinciden).
- **Nov −28%** (−11,1% el 4-nov y −15,1% el 5-nov, mínimo $125 el 20-nov): venta sectorial de hardware de IA (Tickeron: SOX
  −12,3% el 5-nov). **Sin noticia propia** → hipótesis de beta sectorial. +10% after-hours el 30-nov por la licencia al
  hyperscaler; deriva a $132,67.
- **Conclusión:** la caída de −65% desde el máximo es mayormente **compresión de múltiplo** (EV/EBITDA TTM de ~110x en
  junio a ~35x hoy — el EBITDA TTM subió, el precio bajó) más el reconocimiento de que el pico de regalías del 3T no es
  run-rate. Interpretación, no probada contra estimaciones fecha a fecha.

## 4. Escenarios — horizonte FY2029 (3 años), métrica **EBITDA GAAP** (op. income + D&A, SBC como gasto), **EV/EBITDA**

**Normalización (serie HOMOGÉNEA, limpia de one-offs):** EBITDA limpio FY2018-25: $41M · $24M · $28M · $67M · $41M · **$69M
(récord, FY2023)** · ~$37M · ~$63M → promedio **~$46M**. Mi **mid-cycle = $220M** (rango $180-260M) a **la escala de HOY**
(Fab-1 llena + licencias firmadas). Está **3,2x por ENCIMA del récord** y hay que ganarlo. Descomposición del uplift
($69M → ~$216M): **(a) regalías +$122M** — base contractual que el CFO da como piso ("think about 43 million ... as the
baseline amount that we can count on now with no new deals") = $172M/año a ~100% de margen bruto, menos ~20% de honorarios
legales ≈ $138M, contra $15,9M de regalías en FY2023 (cambio ESTRUCTURAL: licencias firmadas con OEMs y al menos dos
hyperscalers); **(b) volumen de producto +$61M de margen bruto** — producto normalizado $500M (vs récord de producto
$389,2M en FY2023 y run-rate 4T26 ~$575M) a ~50% de margen (capacidad de Fab-1 construida en 2022-24 + backlog $406M);
**(c) opex −$46M** (de $153,6M en FY2023 a ~$200M ex-legales); **(d) D&A +$10M**. El mid-cycle NO incluye Fab-2.

**BASE (p = 0,55)** — Fab-1 al tope en 2027, Fab-2 rampa en 2028-29; regalías desde el piso de $43M/trim + hyperscaler
desde ene-2027 + algún licenciatario nuevo por presión de la ITC; margen bruto de producto 52-53%; legales 20% de regalías.

| FY | Ventas (prod + regalías) | EBITDA | FCF | Emisión | Caja neta (fin) | Acciones dil. |
|----|--------------------------|--------|-----|---------|-----------------|---------------|
| 2026E | $640M ($485M + $155M) | ~$204M | 4T26 ~+$35M | 0 | ~$548M | 47,6M |
| 2027E | $840M ($630M + $210M) | $321M | +$116M (capex $120M) | 0 | ~$614M (recompra $50M) | 48,0M |
| 2028E | $1.000M ($760M + $240M) | $408M | +$199M (capex $120M) | 0 | ~$763M (recompra $50M) | 48,2M |
| 2029E | $1.160M ($900M + $260M) | **$470.000.000** | +$287M (capex $90M) | 0 | **~$1.048M** | 48,4M |

Puente 2029: margen bruto ~$728M (producto 52% = $468M + regalías $260M) − opex ~$303M (I+D $125M, G&A ex-legal $126M,
legales $52M) = op. income ~$425M + D&A $45M = EBITDA **$470M** (40,5%). FCF = EBITDA − impuestos 21% (~$95M) − capex −
capital de trabajo (~$28M) + intereses (~$30M). **FCF acumulado (4T26-2029) $635M**; recompras $100M (~0,6M acciones);
dilución +6,2% sobre las 46,15M básicas (opciones ya in-the-money: 47,6M diluidas = +3,1%, más SBC +3% a 2029).
Salida **16x** → EV $7.520M + caja neta $1.048M = $8.568M / 48,43M = **$176,93/acción**.

**BULL (p = 0,20)** — VPD 2ª gen se vuelve el estándar en hyperscalers/GPU, la ITC (1484 en 2027, 1526 en 2028) da
órdenes de exclusión y fuerza licencias; Fab-2 llena y Fab-3 arranca.

| FY | Ventas | EBITDA | FCF | Caja neta |
|----|--------|--------|-----|-----------|
| 2027E | $900M ($660M + $240M) | $360M | +$120M | ~$618M |
| 2028E | $1.250M ($900M + $350M) | $540M | +$230M | ~$798M |
| 2029E | $1.700M ($1.250M + $450M) | **$765.000.000** (45%) | +$400M | **~$1.148M** |

FCF acumulado $785M; recompras $150M (autorización completa); dilución +6,2% sobre básicas (opciones + SBC). Salida **20x** → EV $15.300M + $1.148M =
$16.448M / 48,43M = **$339,64/acción**. (Revenue $1.700M sigue por debajo del objetivo de largo plazo del management,
"$2.5 billion in revenues with 70% gross margins and 40% operating income".)

**BEAR (p = 0,25) — la tesis FALLA:** las patentes no se sostienen o la ITC no da exclusión (regalías decaen a las licencias
viejas), los hyperscalers adoptan VPD/IVR de 1ª gen de proveedores de escala y Vicor pierde diseños como en 2023-24; el
capex de IA se enfría en 2028. Con Fab-2 ya comprometida (costos fijos y D&A mayores).

| FY | Ventas | EBITDA | FCF | Emisión | Caja neta |
|----|--------|--------|-----|---------|-----------|
| 2027E | $720M ($560M + $160M) | $230M | +$80M (capex $120M comprometido) | 0 | ~$628M |
| 2028E | $520M ($420M + $100M) | $100M | +$80M (libera capital de trabajo) | 0 | ~$708M |
| 2029E | $430M ($380M + $50M) | **$55.000.000** | +$62M | 0 | **~$770M** |

**Anclado al PISO REAL:** EBITDA limpio de los peores años = **$24M (FY2019) y ~$37M (FY2024)**; récord limpio $69M (FY2023).
El bear 2029 ($55M) queda entre el piso y el récord porque conserva ~$50M de regalías de licencias ya firmadas (≈ nivel
FY2025 $57,4M) sobre una base de costos más grande. **UNA sola penalidad:** métrica de valle con el **múltiplo del peor
valle real**: en el mínimo de abr-2024 ($30,90 × ~44,5M acciones = $1.375M; caja $239,2M → EV ~$1.136M) el mercado pagó
**~2,9x ventas TTM ($391,1M) y ~18x el EBITDA limpio TTM de esa fecha (~$62M)**. Uso **18x** → EV $990M (= 2,3x ventas
2029, algo por DEBAJO del peor EV/ventas real — castiga de más, lo acepto como conservador y lo dejo en la sensibilidad)
+ caja neta $770M = $1.760M / 49,03M = **$35,90/acción (−72,9%)**. FCF acumulado $257M; acciones 49,03M (46,15M básicas +6,2% por opciones y SBC); sin emisión (la caja alcanza);
sin recompras. No es quiebra: es de-rating + pérdida de la renta de IP.

**Múltiplos fundamentados (comparables, Yahoo, dic-2026):** **MPWR** (competidor directo en VPD y demandado en la ITC):
revenue TTM $3,74B, margen operativo 29,5%, crecimiento trimestral +63% a/a, **EV/EBITDA TTM 62,8x, P/E forward 32,8x**.
**AEIS** (potencia para semis/datacenter): revenue $2,27B, margen operativo 16,7%, +50% a/a, **EV/EBITDA 24,1x, P/E forward
15,9x**. VICR hoy: margen operativo TTM 24,9%, EV/EBITDA TTM 34,8x, P/E forward 25,2x. En 2029 el base crece ~16% con
EBITDA 40% y renta de IP, pero con concentración extrema, dependencia legal y riesgo de persona clave (fundador con voto
múltiple): **16x** (≈ P/E ~24x sobre EPS 2029 ~$7,3) — por debajo de MPWR (escala y diversificación) y en la zona de AEIS.
Bull **20x** (crecimiento >30% + IP validada por la ITC). Bear **18x** sobre EBITDA deprimido = el valle real. ROIC de los
comparables: **no verificado**.

**Reconciliación métrica obligatoria ↔ escenarios:** la métrica del arquetipo (EBITDA mid-cycle $220M × 16x + caja $513M)
da **~$84,7/acción** (rango $63,7-109,1). El E[V] de los escenarios es **$174,21** → **+106%, muy por encima del ±20%**.
EXPLICACIÓN: el terminal base ($470M) es 2,1x el mid-cycle porque incluye **Fab-2** (producto $900M vs $500M) y regalías
de $260M (vs $172M) — es EXPANSIÓN de tamaño, no normalización de margen. El cambio estructural que la habilita (capacidad
5x en 3 fabs, backlog $406M, licencias firmadas) es real pero **no está probado en ventas**: los escenarios son más
optimistas que mi normalización → **bajo la convicción**. El precio ($132,67) está por ENCIMA del rango mid-cycle: el
mercado ya paga parte de Fab-2.

**Referencia externa (variant):** consenso 2027 revenue **$924M** (3 analistas, $830-977M), EPS $6,07; 2026 $642,8M. **Mi
base 2027 ($840M) está en el piso del rango**: Fab-1 está cerca del tope y Fab-2 recién recibe equipos en el 2T27 (la rampa
es 2028), y las regalías parten de un piso de $172M/año, no del pico del 3T. Contra el PRECIO, sin diferencia material:
mi base rinde ~10%/año, el precio pondera un base razonable.

## 4bis. Retorno — LAS DOS métricas (+ sensibilidad)

- **E[V] = 0,20·$339,64 + 0,55·$176,93 + 0,25·$35,90 = $174,21/acción.** E[V]/precio **1,313x** → **CAGR del valor esperado
  9,5%/año** a 3 años.
- **Promedio ponderado de los CAGR por escenario: ~4,1%/año** (bull +36,8%, base +10,1%, bear −35,3%).
- **Pérdida permanente del bear: −72,9%.** Distribución: 20% de chance de ~2,6x, 55% de +33%, 25% de −73%.
- **Ambas métricas quedan por DEBAJO del hurdle 15% (satélite).** Precio de compra al 15%: **~$114,6**; con el mínimo
  absoluto de 8%: ~$138,3. Precio $132,67 entre ambos.
- **Sensibilidad:** P(bear) 0,35 (base 0,45) → E[V] $160 / 6,5%; P(bear) 0,15 → $188 / 12,4%. Múltiplo base 13x → $158 /
  6,0%; 19x → $190 / 12,8%. EBITDA base $400M → $162 / 6,8%; $560M → $191 / 12,8%. EBITDA bear $37M (piso FY2024) → $173 /
  9,2%. **Ningún movimiento razonable de UN supuesto lleva al 15%**: hace falta base ≥$560M a 16x **y** P(bear) ≤0,15 juntos.

## 5. Futuro / invertibilidad

- **Arquetipo:** cíclica establecida con IP (producto de pocos clientes, historia de boom/bust por generación de diseños)
  en plena expansión de capacidad; autofinanciada. Horizonte 3 años.
- **Primera inflexión verificable (≤24m):** (1) **regalías trimestrales ≥$43M sostenidas** en 2027 con el hyperscaler
  activo desde el 1-ene-2027 (dato del 10-Q: línea "Royalty revenue"); (2) **determinación inicial de la ITC en 337-TA-1484
  (~may-2027)** — validación de un TERCERO (regulador) de que la IP se sostiene; (3) **Fab-2 con equipos en el 2T27** y
  producto creciendo por encima de la capacidad de Fab-1 en 2028.
- **Financiación al hito:** 100% con caja propia ($513M) + FCF; sin dependencia de mercado de capitales.
- **Tracción:** 4 — revenue recurrente en el mercado de la tesis (regalías de OEMs y hyperscalers + producto para IA con
  backlog $406M, +166% a/a).
- **Dependencia de política pública:** baja (crédito fiscal de manufactura avanzada del 25%; el resto es litigio privado
  ante la ITC).
- **Test de atraso:** si todo sale bien pero 2 años tarde → ~$124/acción en 2029 (≈ −2%/año); sin emisión ni estrés de
  liquidez (sección 2).
- **Supuesto crítico no verificado:** que las patentes VPD se sostengan (ITC + cortes) y que la base de regalías de
  ~$43M/trim sea RECURRENTE y no un conjunto de cobros de puesta al día. El CFO admite que el 3T incluyó una parte no
  recurrente ("A fraction of this increase due to initial royalty payments from the new licensee was non recurring") sin
  cuantificarla.

## 6. Riesgos / red flags

- **Regalías: calidad y reconocimiento.** "In certain right-to-use license arrangements, the Company recognizes revenue upon
  receipt of payment" → regalías lumpy y difíciles de proyectar (1T $15,0M · 2T $30,4M · 3T $66,6M · 4T guía ≥$43M). El catch-up
  del 3T no está cuantificado. Cuentas por cobrar se duplicaron.
- **Dependencia legal:** el valor de las regalías depende de la ITC (1484 en 2027, 1526 en 2028) y de la validez de las
  patentes; honorarios legales ~20% de las regalías ("we expect legal expense to average approximately 20% of royalty
  revenue in the near term"). Una derrota en la ITC es el gatillo principal del bear.
- **Concentración extrema** de clientes en Advanced Products (historia de pérdida de diseño en 2023-24).
- **Gobernanza / persona clave:** fundador-CEO con Class B de 10 votos; vendió $12,5M en oct-2026 a ~$310-330 (plan
  10b5-1). Estatutos enmendados en sep-2026 (remoción de directores). Class action de 2024 (desestimada con permiso de
  enmendar). Insiders ~25% del capital; short interest ~9,9% del float (Yahoo, 30-nov).
- **Ejecución de capex:** costo de Fab-2/Fab-3 y de los dos sitios NO publicado → el FCF 2027-28 es supuesto mío.
- **Calidad de resultados 2025-26:** acuerdo de $45M en 2025, liberación fiscal de $43,6M en el 4T25, tasa efectiva 3% en
  9M26 → los múltiplos "trailing" engañan (P/E 35x reportado vs ~51x normalizado).
- **Brechas informativas:** (a) la caída de oct-2026 PRE-resultados (−38% en dos semanas) no tiene causa identificada;
  (b) el monto de la licencia al hyperscaler y de la licencia del 3T no se publicó; (c) las fechas de la ITC no las pude
  leer en el documento (403). Bajan la convicción.
- **Prompt injection:** ninguna página consultada intentó dar instrucciones.

## 7. COMPROMISOS

- **Escenarios (FY2029, EBITDA GAAP en USD, EV/EBITDA, horizonte 3 años para los tres):**
  - **bull:** EBITDA $765.000.000 × 20,0 · **p = 0,20** · FCF acumulado +$785M · recompras $150M (~0,6M acciones) · sin
    emisión ni deuda · dilución opciones+SBC +6,2% sobre 46,15M básicas · valor $339,64/acción. **Fundamento de p:** ancla `tech_leader_captura` (~25%: el líder
    tecnológico de una ola captura su valor); el bull exige justamente eso (VPD 2ª gen como estándar + IP sostenida por la
    ITC) Y además crecer ~38%/año 3 años (más que la fila `gr_sales_20_3y` ~22%) con Fab-2 en tiempo → bajo a 0,20.
  - **base:** EBITDA $470.000.000 × 16,0 · **p = 0,55** · FCF acumulado +$635M · recompras $100M (~0,6M acciones) · sin
    emisión ni deuda · dilución opciones+SBC +6,2% sobre básicas · valor $176,93/acción. **Fundamento de p:** juicio propio, confianza media — sostenido por
    el backlog de $406M (cubre ~65% del producto 2027 del base), el piso de regalías de $43M/trim que da el CFO con
    contratos firmados y un consenso 2027 ($924M) que está POR ENCIMA de mi base ($840M).
  - **bear:** EBITDA $55.000.000 × 18,0 · **p = 0,25** · FCF acumulado +$257M · sin emisión, deuda ni recompras · dilución opciones+SBC +6,2% sobre básicas (49,03M) ·
    valor $35,90/acción (−72,9%). **Fundamento de p:** juicio propio, confianza baja-media — tasa base de la PROPIA
    empresa: en 8 años (2018-25) hubo 2 caídas de ventas ≥~10% (FY2019 −9,7%, FY2024 −11,4%, esta última por pérdida de
    diseño en IA) → ~50% de chance de un valle dentro de 3 años; el bear exige ADEMÁS que la IP no se sostenga (regalías a
    ~$50M), lo que con dos casos ITC abiertos y licencias firmadas pondero en ~la mitad → 0,25.
- **Ajustes del balance de hoy (fuera del FCF):** ninguno. (Caja $513,1M sin restricciones — money market + caja; sin deuda;
  leasing $7,2M inmaterial; el acuerdo con SynQor ya se pagó en mar-2026.)
- **Falsador principal (DURO, vara externa económica, calibrado, NO disparado):** **op. income GAAP FY2027
  (`operating_income_loss` del 10-K FY2027) < $230.000.000**, fecha límite **2028-03-15**. Calibración: base 2027 ~$291M,
  bull ~$330M, bear ~$200M; el consenso (EPS $6,07) implica ~$345M. Por debajo de $230M el camino base/bull queda
  descartado: o las regalías no son recurrentes (son ~100% margen) o el producto perdió diseños. Hoy no dispara (es un dato
  de FY2027). OJO: si en 2027 entra un acuerdo de patentes como el de 2025 ($45M) infla el op. income → el PM debe mirarlo
  limpio. Consecuencia: SALIDA (despierta al PM).
  - **Secundario (BLANDO):** regalías trimestrales < $35M en DOS trimestres consecutivos de 2027 (piso del CFO $43M) →
    RECORTE_50. Fecha límite 2028-02-28.
  - **Secundario (BLANDO, hito de tercero):** la determinación de la ITC en 337-TA-1484 (~may-2027) o 337-TA-1526
    (~ene/may-2028) encuentra NO violación o invalidez de la patente → REVISION. Fecha límite 2028-05-31.
  - **Secundario (BLANDO, compuesto):** backlog < $300M al cierre de cualquier trimestre de 2027 **Y** margen bruto de
    producto < 48% → REVISION. Fecha límite 2028-02-28.
- **Clasificación: SATÉLITE.** Negocio operativo real, autofinanciado y con caja neta, pero con riesgo comercial/legal
  abierto (adopción de VPD 2ª gen + validez de patentes), concentración extrema y historia de boom/bust. Hurdle 15%.
- **Arquetipo: cíclica.** Métrica obligatoria: **EV/EBITDA mid-cycle, rango 14-18x**, sobre EBITDA mid-cycle **$220M**
  (rango $180-260M) → valor de mitad de ciclo **$63,7-109,1/acción** (con 47,6M acciones y caja $513M). Precio de
  referencia $132,67 (por encima del rango).
- **Mecanismo de pérdida permanente:** la ITC/las cortes no sostienen las patentes VPD y los hyperscalers compran VPD de
  1ª gen a proveedores de escala → las regalías caen a ~$50M, el producto vuelve a ~$380M con Fab-2 ya pagada y el mercado
  lo valúa al múltiplo del valle de 2024 → ~$36/acción (−73%).
- **Factores/drivers:** `ai_datacenter_capex` (primario, 1,0: el grueso de Advanced Products y de las regalías es potencia
  para procesadores de IA en datacenters de hyperscalers) · `cadena_semis` (0,5: ciclo de diseños de GPU/aceleradores y de
  componentes). Correlaciona con MPWR, AEIS, BELFB (cuello dc_power).
- **Variant perception:** el consenso espera revenue 2027 $924M (+44%) y EPS $6,07; el precio ($132,67, −65% del máximo,
  ~22x el EPS 2027 de consenso) ya incorpora escepticismo. Mi base 2027 ($840M) es más baja que el consenso (Fab-1 al tope
  hasta la rampa de Fab-2 en 2028; regalías desde el piso de $43M/trim, no desde el pico del 3T). Contra el PRECIO: **sin
  diferencia material** — mi E[V] rinde ~9,5%/año; donde difiero es en el ANCHO del bear (el mercado trata las regalías
  como recurrentes; yo pondero 25% a que la IP no se sostenga). Se resuelve con: regalías 4T26/1T27 (≥$43M sin catch-up),
  ID de la ITC en 337-TA-1484 (~may-2027) y producto 2027 vs capacidad (10-Q de 2027). Cuándo: feb-2027 a mar-2028.
- **Checkpoint 12m:** revenue FY2027 **$840.000.000** (period_end 2027-12-31).
- **Convicción: 0,35** — negocio con IP real y caja, pero E[V] bajo el hurdle, escenarios por encima de mi propia
  normalización (+106%), regalías lumpy sin cuantificar el catch-up y dependencia de resultados legales binarios.
- **Zona esperada: MANTENER** (E[V] $174,21 → compra ~$114,6 al 15%; precio $132,67 por encima de la compra y por debajo
  del umbral de 8% ~$138,3). La banda de arquetipo (mid-cycle $63,7-109,1) lo ubica por ENCIMA del rango → RECORTE en esa
  vara: el precio ya paga parte de Fab-2.


---

<!-- TMDX: data/goteo/cola/TMDX-1b30280d3c31/memo.md -->

# MEMO DE INVERSIÓN — TRANSMEDICS GROUP (TMDX) · deep fiel (método doc 101) · 2026-12-22

**Frescura:** 10-Q 3T26 (period 2026-09-30, accn 0001193125-26-449827, LEÍDO completo: estados, notas 3/5/8/11/12,
MD&A, Item 4), 8-K/EX-99.1 3T26 (2026-11-05), 8-K/EX-99.1 2T26 (2026-08-04), EX-99.1 1T26 (2026-05-05), EX-99.1
4T25 + aclaración impositiva (feb-2026), 10-K FY2025 (accn 0001193125-26-067032), 8-K del leasing del HQ
(2026-01-12), 8-K de cambio de CFO (2026-09-10), EX-99.1 3T25 (meta 2028). Resumen del call 3T26 (TradingKey,
Quartr — agregadores), consenso (S&P Global vía StockAnalysis, actualizado 16-dic-2026), múltiplos de comparables
(Siblis al 30-sep-2026; multiples.vc al 22-dic-2026). Precio del pack $97,37 (22-dic-2026). Evidencia central de
~47 días: vigente.

**Barrido de eventos materiales (cito o descarto cada uno):**
- **8-K 2026-11-05 (items 2.02/9.01, EX-99.1 3T26): CITADO, material.** Revenue 3T26 $203,0M (+41%; orgánico +35%
  sin PAD Aviation), op income GAAP $28,1M (margen 13,9%), caja $493,0M, y **sube la guía FY2026 a $764-774M**
  (incluye ~$14M de PAD Aviation; $750-760M sin PAD). La guía va al base (checkpoint y trayectoria 2027).
- **8-K 2026-08-04 (items 2.02/9.01, EX-99.1 2T26): CITADO.** Revenue 2T26 $189,9M (+21%), op income $23,7M (margen
  12,5% vs 23,2% un año antes), sube el piso de la guía a $737-757M; cierre de PAD Aviation el 1-jul-2026. Es el
  trimestre que inicia el rebote desde el mínimo de mayo.
- **Posteriores al 10-Q (5-nov):** no hay 8-K, 424B ni S-3 nuevos en EDGAR. Solo Forms 4: un director (Tobin) vendió
  4.059 acciones a ~$94-95 el 9-nov; el CEO registró un regalo (código G) de 32.126 acciones el 16-dic. **Descartados**
  como inmateriales (no son emisión, deuda, M&A ni guía).
- **Anteriores pero materiales para la estructura de capital (no estaban en el barrido, los incorporo):** 8-K
  2026-01-12 (leasing del nuevo HQ en Somerville con OPCIÓN DE COMPRA de $374,6M — es un pasivo tipo deuda de
  $351,5M en el balance) y 8-K 2026-09-10 (nuevo CFO, Fernando Araujo, ex-GE HealthCare; el CFO saliente estuvo
  2024-2026).

**Problemas de DATOS del pack (los corrijo explícitamente; afectan EV, deuda neta y FCF):**
- `cash` = $330,1M es de oct-2024 y `liquidez`/`cash_and_sti` = $204,5M es de **nov-2022**. La caja real al
  30-sep-2026 es **$493,0M** (10-Q). El pack subestima la caja en $288,5M.
- `long_term_debt` = $58,8M es de 2023 (tag rancio); el pack de hoy ya lo reemplaza por el convertible a valor libros
  ($455,0M) + porción corriente del préstamo CIBC ($54,8M) = $509,8M. Falta: (i) el **pasivo por leasing financiero
  del HQ, $351,5M** (no está en ningún tag de deuda del pack) y (ii) el descuento no amortizado de las notas ($5,0M;
  principal $460,0M vs libros $455,0M).
- `fcf` = $133,6M es FY2025. El **FCF TTM es $44,7M** (OCF TTM $112,4M − capex TTM $67,7M) → el `fcf_yield` de 3,95%
  es en realidad ~1,3% sobre el market cap.
- `rpo` $1,6M (2022), `ev_rpo` 2.057x y `backlog_coverage` son irrelevantes para este modelo (venta por caso, no
  backlog). `dilucion_overhang` cita warrants de 2023 (hoy warrants = 0); las 5,54M acciones antidilutivas del 9M26
  son las 4,89M de las notas convertibles + opciones/RSU — están inventariadas abajo.
- EV económico correcto al 30-sep-2026 con precio de hoy: market cap $3.382M + notas $460,0M + CIBC $55,0M + leasing
  HQ $351,5M − caja $493,0M = **EV $3.755,5M** (el pack del input decía $3.291M).

---

## 1. Negocio y posición

TransMedics vende el **OCS (Organ Care System)**: perfusión normotérmica ("warm perfusion") portátil para hígado,
corazón y pulmón, la única plataforma multi-órgano aprobada por la FDA (PMA para donantes en muerte cerebral y
circulatoria). Monetiza por caso: un set descartable por trasplante (producto, margen bruto **79%** en el 3T26) más,
en EE.UU., el **NOP (National OCS Program)**: procuración tercerizada, manejo de la perfusión y logística aérea/
terrestre con flota propia (22 aviones a fin de 2025; ~86% de las misiones aéreas con flota propia según el call)
— el servicio tiene margen bruto **32%** (28% un año antes). El mix se corre hacia servicio, por eso el margen bruto
consolidado es 58-60% y no 79%.

**Concentración:** en el 9M26, OCS Liver EE.UU. facturó $437,2M de $554,1M de revenue de trasplantes (79%); corazón
EE.UU. $92,6M, pulmón EE.UU. $6,4M (cayendo: $11,5M en el 9M25). Es, en los hechos, una franquicia de hígado con un
negocio de logística alrededor. Ningún cliente supera el 10% del revenue.

**Captura de valor — por qué esta empresa y no otro eslabón:** el valor está en integrar dispositivo + servicio
clínico + logística: el centro de trasplante compra un "trasplante resuelto" y no tiene que montar equipo de
procuración ni aviones. Eso es más difícil de replicar que el dispositivo solo. Competidores en perfusión caliente:
**OrganOx (hígado), comprada por Terumo en oct-2025 (~$1,5B)**, y XVIVO (pulmón); en frío, Paragonix (Getinge). El
contrafáctico relevante NO es otro dispositivo sino (a) **perfusión regional normotérmica (NRP)** en el donante, que
reduce la necesidad de máquina en DCD, y (b) Terumo agregando logística propia a OrganOx (riesgo señalado por Needham
en 2025, agregador, vigencia no comprobada). Posición relativa: TMDX hizo 5.139 casos OCS en EE.UU. en 2025 (+38%);
**no hay dato público de cuota por órgano de 2026** y no puedo determinar si gana o pierde cuota en hígado este año.

**Señal de alerta de calidad del crecimiento (no verificada en filing):** según el resumen del call del 3T26, los
volúmenes de casos de hígado y corazón "aumentaron modestamente" año contra año y secuencialmente, con los donantes
fallecidos en EE.UU. −6% en el trimestre. El revenue orgánico +35% vendría entonces más de servicios por caso
(logística, precio) que de casos. La empresa no publicó el conteo de casos del 3T26 en el EX-99.1. Es la pregunta
central de la tesis y queda abierta.

**Respuesta de la oferta / qué paga el mercado:** el mercado ya tiene un incumbente grande (Terumo) entrando con
balance; la mediana de medtech cotizada vale **15,1x EBITDA** (Siblis, 30-sep-2026; rango 14,5x-18,0x desde 2023).
TMDX cotiza a ~29,6x EBITDA TTM económico: paga crecimiento, no normalización.

**Reinversión:** la empresa reinvierte agresivamente: I+D +77% en el 9M26 ($85,7M; riñón, OCS Gen-3, ensayos
ENHANCE/DENOVO), expansión a Europa (PAD Aviation, licitación en Italia) y un **campus/HQ de 498.286 ft² con un
costo total estimado de ~$575-615M** (opción de compra $374,6M + build-out $200-240M hasta 2030). El retorno de esa
reinversión aún no se ve en el margen: op margin GAAP 9M26 11,5% vs 19,6% en el 9M25.

## 2. Funding y calidad financiera (POR FLUJO + disponibilidad real)

**Flujo de caja (estado de flujos, no foto):**
- FY2024: OCF $48,8M − capex $129,7M (compra de aviones) = **FCF −$80,9M**.
- FY2025: OCF $192,8M − capex $59,3M = **FCF +$133,6M** (año récord).
- 9M26: OCF **$77,8M** (vs $158,3M en el 9M25; capital de trabajo consumió $52,8M: cuentas a cobrar +$28,1M,
  inventario +$19,4M) − capex **$52,1M** (terrenos y edificio en Somerville + build-out) − PAD $5,3M = FCF ~$20M.
- **TTM: OCF $112,4M − capex $67,7M = FCF $44,7M.** El negocio se autofinancia en la operación corriente, pero con
  margen fino.
- La caja pasó de $488,4M (dic-25) a $493,0M (sep-26): sin emisiones; financiamiento neto +$2,8M (opciones/ESPP
  $8,1M − repago CIBC $5,0M). La caja actual viene de la emisión de las notas 2023 ($393,3M netos del capped call),
  de ofertas de acciones previas y del FCF de 2025.

**Disponibilidad real de fuentes (último filing):** caja **$493,0M** disponible (más $18,4M de caja restringida, de
la cual $17,9M es la carta de crédito del HQ: NO disponible). **No hay revolver ni línea sin usar declarada**: el
crédito CIBC es un préstamo a plazo ya desembolsado. No hay ATM/shelf vigente informado.

**Calendario de obligaciones (lo que convierte esto en una tesis con estructura de capital):**
| Obligación | Monto | Fecha | Fuente |
|---|---|---|---|
| Préstamo CIBC (SOFR+2%, 5,3%; amortiza mensual) | $55,0M | jul-2027 | 10-Q nota 8 |
| Opción de compra del HQ (contabilizada como "razonablemente cierta") | $374,6M | hasta 31-dic-2027 | 10-Q nota 11 |
| Build-out del HQ (compromisos firmados $57,5M; $13,8M incurridos) | $200-240M | 2026-2030 | 10-Q MD&A |
| Notas convertibles 1,50% (en efectivo si la acción < $94) | $460,0M | 1-jun-2028 | 10-Q nota 8 |

Total ~**$1.090-1.130M** contra caja $493M + FCF base 2026T4-2028 de ~$85M. **Brecha de ~$500M antes de mediados
de 2028** que se cierra con alguna combinación de: refinanciar las notas (nueva convertible), no ejercer la opción
del HQ y pagar alquiler (base $23,9M/año desde 2028, +2%/+3% anual: igual es un pasivo tipo deuda), financiar el
edificio con hipoteca/sale-leaseback, o liquidar las notas en acciones si la acción está > $94 (el capped call
neutraliza la dilución hasta $141,88). Ninguna de esas fuentes está COMPROMETIDA hoy.

**Covenants:** CIBC exige liquidez mínima = máx(pérdida de EBITDA ajustado de 4 meses, $10M) y revenue ≥75% del plan
presentado al banco; cumple holgado y el préstamo vence en jul-2027. Las notas no describen covenants financieros
de mantenimiento en el 10-Q. Riesgo = refinanciación, no solvencia.

**Test de atraso (cuantificado, capacidad teórica):** si todo sale bien pero 2 años tarde (ensayos de corazón/pulmón
y riñón corridos), el revenue 2031 queda en ~$1.200M (en vez de $1.400M) con margen EBITDA ~23% → EBITDA $276M; a
15x → **~$110/acción (+2,6%/año a 5 años)**. Liquidez bajo estrés: con FCF ~$20-40M/año, la empresa necesita
refinanciar ~$460M en 2028 a tasa de mercado (asumo ~6,5% en el bear: ~$30M/año de interés) y llegar con caja
mínima ~$100-150M a fines de 2027 si ejerce el HQ. Sobrevive; el costo es interés y/o dilución, no quiebra.

## 3. Valuación que exige el precio

- **Precio $97,37; −35,9% desde el máximo de 52 semanas ($151,85, ene-2026); +62% desde el mínimo ($60,11, may-2026).**
- Market cap $3.382M (34,73M acciones). **EV económico $3.755,5M** (incluye leasing del HQ); EV sin el leasing $3.404M.
- **TTM:** revenue $727,7M; op income GAAP $86,4M; D&A $40,4M → **EBITDA (GAAP op + D&A) $126,9M (17,4%)**.
  EV/ventas TTM **5,2x**; **EV/EBITDA TTM 29,6x** (26,8x sin leasing).
- **NTM/FY:** FY2026E EBITDA ~$135M → 27,8x; FY2027 base EBITDA $169M → **22,2x**; EV/ventas FY2027 base ($890M) 4,2x.
- **P/E:** EPS TTM normalizado ~$1,55 (4T25 a tasa normal $0,47 según la empresa + 9M26 $1,08) → **~63x**; con el
  consenso FY2027 (EPS non-GAAP $2,39) → **~41x**.
- **Qué descuenta el precio (puente de 5 años, margen EBITDA terminal 26% y 16x, mismas obligaciones):** para rendir
  **0%** hace falta EBITDA 2031 ≈ **$220M** (revenue ≈ $845M: es decir, poco más que el año 2027); para rendir **15%
  anual** hace falta EBITDA 2031 ≈ **$466M** → revenue ≈ **$1.790M**, un **CAGR de ventas de 18,4% por 5 años**. La
  tasa base `gr_sales_20_5y` (sostener ≥20% por 5 años) es ~12%; 18,4% está cerca de esa cohorte. El precio no
  exige el plan de la gerencia, pero el hurdle de 15% sí exige casi el bull.

**Explicación de los movimientos >30% en 6 meses:**
- Ene→mar-2026 ($151,85 → ~$99): petróleo/fletes aéreos al alza y ventas de insiders de principios de marzo
  (Trefis/MarketBeat, agregadores) — explicación parcial, sin dato fundamental nuevo salvo la guía FY26 de +20-25%.
- 5-may-2026 (1T26): op income $13,3M vs $27,4M (margen 7,6% vs 19,1%), guía solo reiterada → −23% en el día;
  mínimo $60,11 el 14-may. Explicado (compresión de margen por la ola de inversión).
- Ago-2026: 2T26 + suba del piso de la guía → rebote a ~$95. Explicado.
- Oct-2026 (~$90 → ~$65): el call del 3T admite vuelos "down in October"; además, la regla final de CMS para las OPO
  (CMS-3409-F, 30-oct-2026). **Brecha parcial:** no encontré un dato que explique toda la caída.
- 5-nov-2026 (3T26): EPS ajustado $0,51 y revenue $203,0M contra un consenso de ~$0,27/~$182M (agregador) + suba
  de guía → +34% en la semana, a ~$95-97. Explicado.

## 4. Bull y Bear (independientes) — escenarios con TABLAS por año × escenario

Convenciones: métrica terminal **EBITDA GAAP (op income + D&A) en USD**, horizonte **5 años (FY2031, valuado a fin
de 2031)** para los tres — arquetipo de crecimiento que recién llega a rentabilidad: a 3 años el terminal corta antes
de la madurez del margen. Punto de partida (30-sep-2026): deuda neta económica **$373,5M** (notas $460,0M + CIBC
$55,0M + leasing HQ $351,5M − caja $493,0M), 34,73M acciones, SBC ~1,5%/año (dilución realizada 12m 1,26%; SBC
~$40M/año). FCF = EBITDA − capex (incluye build-out del HQ) − capital de trabajo − intereses − impuestos en efectivo
(escudo de NOL federales de **$370,9M**) − en 2027 la prima de ~$23M de la compra del HQ sobre el pasivo en libros.
La compra del HQ y el repago del CIBC son repago de deuda (ya contada), no FCF. Las notas: si el valor > $94
convierten (capped call hasta $141,88); si < $94, se refinancian.

**BASE (p = 0,50)** — liver crece ~10%/año (penetración + más servicio por caso, donantes planos), corazón ~+17%/año
con ENHANCE Part B, pulmón con DENOVO desde 1T27, Europa NOP ~$110M en 2031, PAD ~$40M, riñón ~0 hasta 2031:
| FY | Ventas | Margen EBITDA | EBITDA | FCF | Deuda neta econ. (sin conversión) | Acciones |
|----|--------|---------------|--------|-----|-------------------------|----------|
| 2026 (4T) | $769M | 17,6% | $135M | +$15M | $358M | 34,7M |
| 2027 | $890M | 19,0% | $169M | +$13M | $345M (paga CIBC + HQ) | 35,3M |
| 2028 | $1.010M | 21,0% | $212M | +$57M | $288M (notas convierten: −$460M) | 35,8M + 3,4M conv. |
| 2029 | $1.135M | 23,0% | $261M | +$90M | $198M | 36,3M + 3,4M |
| 2030 | $1.265M | 24,5% | $310M | +$128M | $70M | 36,8M + 3,4M |
| 2031 | $1.400M | 26,0% | **$364.000.000** | +$194M | −$124M → **caja neta $584M** con la conversión | **40,7M** |
FCF acumulado **+$497M**; emisión nueva 0 (las notas convierten con el capped call: ~3,4M acciones netas a un valor
de ~$157); deuda nueva 0 (alternativa equivalente en valor: refinanciar las notas con otra convertible). Salida
**16x** → EV $5.824M + caja neta $584M → **~$157/acción** (CAGR +10,1%/año).

**BULL (p = 0,20)** — ENHANCE Part B y DENOVO cambian la adopción de corazón/pulmón (la empresa habla de 2.000-5.000
casos incrementales/año), Europa escala, riñón con aprobación/lanzamiento hacia 2030-31; margen al rango que la
gerencia prometía para 2028 (~30% operativo) pero recién en 2031:
| FY | Ventas | Margen EBITDA | EBITDA | FCF |
|----|--------|---------------|--------|-----|
| 2027 | $905M | 20,0% | $181M | +$14M |
| 2028 | $1.080M | 23,0% | $248M | +$67M |
| 2029 | $1.290M | 26,0% | $335M | +$118M |
| 2030 | $1.550M | 28,5% | $442M | +$196M |
| 2031 | $1.850M | 31,0% | **$573.500.000** | +$307M |
FCF acumulado **+$717M**; sin emisión; notas convierten (~4,1M acciones netas); 41,4M acciones. Salida **20x**
(crecimiento ~19% en el año terminal + opcionalidad de riñón; debajo de Penumbra 46,1x y XVIVO ~38x) → EV $11.470M +
caja neta ~$804M → **~$296/acción** (CAGR +24,9%/año). Revenue CAGR 2026-31 = 19,2%.

**BEAR (p = 0,30)** — la tesis FALLA: la franquicia de hígado se estanca (OrganOx/Terumo con logística, NRP, donantes
fallecidos −6% como en el 3T26), los ensayos de corazón/pulmón no mueven la adopción y riñón se demora; el negocio
de hoy sin el futuro:
| FY | Ventas | Margen EBITDA | EBITDA | FCF | Deuda/financiamiento |
|----|--------|---------------|--------|-----|----------------------|
| 2027 | $830M | 17,0% | $141M | +$14M | paga CIBC $55M + HQ $351,5M con caja |
| 2028 | $870M | 17,0% | $148M | +$35M | **refinancia las notas: deuda nueva $460M a ~6,5%** |
| 2029 | $900M | 17,0% | $153M | +$37M | interés ~$30M/año |
| 2030 | $920M | 17,0% | $156M | +$47M | |
| 2031 | $940M | 17,0% | **$159.800.000** | +$56M | deuda neta $169M |
FCF acumulado **+$204M**; emisión 0 (la refinanciación es con deuda; si el mercado de deuda no abre, la alternativa es
equity a precio bajo — peor); 36,8M acciones (SBC 1,2%/año). UNA penalidad: margen plano en el nivel ACTUAL (17,4%
TTM, no los años de pérdida pre-escala) con múltiplo de crecimiento roto **11x** → EV $1.758M − deuda neta $169M →
**~$43/acción** (−55,7%; CAGR −15,0%/año).
- **Cruce contra la peor valuación real:** el mínimo de mayo-2026 ($60,11) implicó ~19,5x EBITDA TTM de esa fecha
  (~16,8x sin el leasing) y ~3,9x ventas TTM ($636M; leasing a esa fecha aproximado). Mi bear (11x; 1,9x ventas) es
  MÁS BAJO, a propósito: ese mínimo se dio con la tesis intacta (crecimiento +21%); el bear es la tesis rota. El
  precedente real de un medtech de crecimiento cuya tesis se quebró es **Inspire Medical: 7,3x EBITDA y 1,5x ventas**
  (multiples.vc, 22-dic-2026). 11x queda entre Inspire y la mediana del sector (15,1x).

**Probabilidades (con su fundamento):**
- **P(bull) = 0,20 — ancla `gr_sales_20_5y` (~12%).** El bull exige ~19%/año por 5 años, casi la cohorte de ≥20%.
  Subo a 0,20 (1,7x la tasa base, <2x) porque la empresa viene creciendo +26-28% en 2026 (orgánico ~+25%), tiene dos
  ensayos con aprobación IDE que empiezan a facturar en 1T27 y una entrada europea ya adjudicada. No subo más: exige
  además margen y múltiplo (tasa base `margin_expand_5y` ~20%).
- **P(base) = 0,50 — juicio propio, confianza media-baja.** El base es ~el consenso en ventas 2027 ($890M vs $903,9M)
  y supone recuperar margen: su margen operativo GAAP 2031 (~20%) apenas supera el récord de 2025 (17,9%) — la
  expansión es mayormente revertir la ola de I+D/SG&A de 2026, no un margen nuevo. La tasa base `margin_expand_5y`
  (~20%) dice que la expansión sostenida es rara; la acepto solo porque 2025 ya demostró 22,4% de margen EBITDA a
  $605M de revenue.
- **P(bear) = 0,30 — juicio propio, confianza media.** Evidencia: 79% del revenue de trasplantes en un solo órgano;
  Terumo como dueño de OrganOx; donantes −6% en el 3T26; casos de hígado/corazón "modestos" según el call; metas
  2028 de la gerencia (10.000 trasplantes NOP, ~30% margen) que hoy lucen difíciles con margen ajustado 12,5-14% en
  2026. No hay una tasa base de la tabla para "un líder de nicho pierde el crecimiento en 2 años"; es juicio.

**Reconciliación métrica obligatoria ↔ escenarios:** arquetipo compounder; métrica obligatoria = crecimiento de
ventas sostenible 2026-31 (g_sost) en **10%-16,5%**. Con el punto medio (13,25%) y el margen/múltiplo del base, el
valor es **~$161/acción**; el E[V] de los escenarios es **~$151** → diferencia −6,6%, dentro de ±20%. El E[V] es algo
menor porque el bear pesa 30% con una pérdida grande.

## 4bis. Retorno — LAS DOS métricas (+ distribución y sensibilidad)

- **E[V] = 0,20·$296,2 + 0,50·$157,3 + 0,30·$43,1 = ~$150,8/acción.** E[V]/precio 1,55x → **CAGR del valor esperado
  ~9,1%/año** a 5 años.
- **Promedio ponderado de los CAGR por escenario: ~5,5%/año** (bull +24,9%, base +10,1%, bear −15,0%).
- **Ambas por DEBAJO del hurdle de satélite (15%).** Pérdida permanente del bear: −55,7%.
- **Sensibilidad:** múltiplo del base 14x → E[V] $142 (7,9%/a); 18x → $159 (10,4%/a). EBITDA del bear $120M → E[V]
  $147 (8,6%/a); $200M → $154 (9,7%/a). P(bear) 0,20 → $162 (10,8%/a); 0,40 → $139 (7,4%/a). **Ninguna combinación
  razonable llega a 15%**: hace falta el bull como caso central (revenue CAGR ~18%).

## 5. Futuro / invertibilidad

Arquetipo: **compounder en formación** (líder de nicho con revenue recurrente por caso, recién rentable, en fase de
reinversión pesada). La "inflexión" no es un hito binario sino la continuidad del crecimiento rentable, pero hay
hitos fechados que la validan:
- **Primera inflexión verificable (≤12 meses):** facturación de ENHANCE Heart Part B y DENOVO Lung desde el 1T27 (IDE
  aprobados por la FDA en oct-2026; CHOPS como brazo control), continued access de ENHANCE Part A (+90 pacientes),
  lanzamiento del NOP en Italia (licitación adjudicada), Países Bajos y Bélgica; CHOPS 510(k) en 2S27; riñón:
  primer uso en humanos en 2S27 (comercial no antes de ~2030).
- **Validación de terceros:** FDA (IDE), licitación pública italiana. **Tracción 4/4** (revenue recurrente en el
  mercado de la tesis: hígado y corazón).
- **Financiación:** la operación se autofinancia (FCF TTM +$44,7M), pero el plan de capital (HQ ~$600M + notas 2028)
  NO está financiado con flujo ni con líneas comprometidas: requiere refinanciar ~$460-500M en 2027-28.
- **Test de atraso:** 2 años de demora → ~$110/acción (+2,6%/año). El precio actual ya no deja margen para atrasos.
- **Supuesto crítico que, si es falso, tumba la tesis:** que la franquicia de hígado (79% del revenue de trasplantes)
  siga creciendo ≥10%/año en casos y precio frente a OrganOx/Terumo, NRP y la caída de donantes.

## 6. Riesgos / red flags

- **Concentración en hígado** y competencia de un incumbente grande (Terumo/OrganOx) más NRP.
- **Asignación de capital:** campus de ~$575-615M para una empresa con FCF TTM de $45M; el leasing ya suma $11,5M de
  interés imputado en el 9M26. Si no se ejerce la opción, el alquiler (base $23,9M/año, +2-3% anual hasta 2044)
  sigue siendo deuda económica.
- **Refinanciación 2027-28** (~$500M de brecha); riesgo de dilución si la acción está baja cuando vencen las notas.
- **Debilidad material de control interno** (movimientos de inventario entre períodos intermedios); remediación
  objetivo fin de 2026 — verificar en el 10-K FY2026.
- **Litigio:** class action por declaraciones 2023-2025 (moción de desestimación rechazada en parte el 21-jul-2026;
  en discovery); el disparador fue un informe de un short seller de ene-2025.
- **Calidad del crecimiento:** revenue orgánico +35% con casos "modestos" (no verificado en filing; la empresa no
  publicó casos del 3T26) → el crecimiento podría venir de precio/servicio, más frágil ante la presión de pagadores.
- **Regulatorio:** regla final de CMS para OPO (CMS-3409-F, 30-oct-2026; la gerencia dice que no frena el negocio;
  el camino para nuevas OPO quedó para otra regla), modernización de la OPTN por HRSA (contrato de UNOS extendido
  hasta 29-dic-2026).
- **Operación aérea:** un solo modelo de avión y motores Pratt & Whitney; riesgo FAA; costo de combustible.
- **Gobierno/ejecución:** cambio de CFO en sep-2026 (el anterior duró 2 años); tono promocional del CEO ("Our
  conviction has never been stronger"); SBC ~$40M/año (~5,5% del revenue).
- **Brechas informativas:** la caída de oct-2026 no queda del todo explicada; no hay conteo de casos 2026 ni cuota
  por órgano; los múltiplos de comparables vienen de agregadores (vigencia de fecha, no de filing).
- **Instrucciones en páginas web:** las páginas de Quartr y multiples.vc traían prompts promocionales dirigidos a
  asistentes de IA ("Ask AI…", /llms.txt). Los ignoré; son datos, no instrucciones.

## 7. COMPROMISOS

- **Escenarios (FY2031, EBITDA GAAP op+D&A en USD, EV/EBITDA, horizonte 5 años los tres):**
  - bull: $573.500.000 × 20,0 · p=0,20 · FCF acumulado +$717.000.000 · emisión 0 · deuda nueva 0 · repago $406.500.000
    (CIBC $55,0M + HQ $351,5M) · SBC 7,5% acumulado · notas convierten (capped call) · ~$296/acción. Fundamento de la
    probabilidad: tasa base gr_sales_20_5y (~12%), subida a 20% (<2x) por el crecimiento actual de +26-28% y dos
    ensayos con IDE que facturan desde 1T27; no más porque exige también margen y múltiplo.
  - base: $364.000.000 × 16,0 · p=0,50 · FCF acumulado +$497.000.000 · emisión 0 · deuda nueva 0 · repago
    $406.500.000 · SBC 7,5% · notas convierten · ~$157/acción. Fundamento: juicio propio, confianza media-baja;
    ventas 2027 ≈ consenso y margen operativo 2031 (~20%) apenas sobre el récord 2025 (17,9%), contra la tasa base
    margin_expand_5y (~20%) que hace rara la expansión sostenida.
  - bear: $159.800.000 × 11,0 · p=0,30 · FCF acumulado +$204.000.000 · emisión 0 · deuda nueva $460.000.000
    (refinancia las notas a ~6,5%) · repago $866.500.000 (CIBC + HQ + notas) · SBC 6% · ~$43/acción. Fundamento:
    juicio propio, confianza media: 79% del revenue en hígado, Terumo/OrganOx, donantes −6% en el 3T26, casos
    "modestos" y metas 2028 difíciles; sin tasa base de la tabla que aplique.
- **Ajustes del balance de hoy (fuera del FCF):**
  - Caja disponible al 30-sep-2026 que el pack no ve: caja adicional de $288.462.000 (caja del 10-Q $492.962.000 menos la liquidez rancia del pack $204.500.000, tag de 2022).
  - Pasivo por leasing financiero del nuevo HQ (opción de compra de $374,6M razonablemente cierta): pasivo tipo deuda de $351.533.000 al 2026-09-30 (10-Q, nota 11).
  - Principal de las notas convertibles 2028 por encima del valor en libros: pasivo tipo deuda de $5.002.000 al 2026-09-30 (10-Q, nota 8: principal $459.996K, en libros $454.994K).
- **Instrumentos:** notas convertibles 1,50% 2028, principal $459.996.000, conversión $94,00 (10,6388 acciones por
  $1.000 → 4.893.848 acciones), **capped call con tope $141,88** (costó $52,1M; cubre las mismas 4.893.848 acciones),
  vencen 1-jun-2028, la empresa elige liquidar en efectivo, acciones o mixto; están en la deuda del balance. Préstamo
  CIBC $55.000.000 (term debt, vence jul-2027, en deuda). Warrants: 0.
- **Falsador principal (DURO, vara externa, calibrado, NO disparado hoy):** "revenue FY2027 (XBRL Revenues del 10-K
  FY2027) < $845M". Calibración: base $890M, bull $905M, bear $830M; consenso FY2027 $903,9M (S&P Global, 16-dic-2026);
  la guía FY2026 es $764-774M → el umbral exige ~+10% de crecimiento, el piso del camino base. Si dispara, el camino
  base queda descartado y el valor converge al bear (~$43). Límite 2028-03-15. Consecuencia: SALIDA (despierta al PM).
  - Secundario (DURO): "operating income GAAP FY2027 < $95M" (base ~$119M, bear ~$93M, FY2026E ~$92M) → captura la
    ruptura económica aunque las ventas cumplan (crecimiento sin apalancamiento operativo). Límite 2028-03-15.
    Consecuencia: RECORTE_50.
  - Secundario (BLANDO): revenue de OCS Liver EE.UU. FY2027 crece <8% a/a (desagregación por órgano del 10-K) → la
    franquicia central se estanca. Límite 2028-03-15.
  - Secundario (BLANDO, compuesto): la refinanciación de las notas 2028 y/o la compra del HQ se fondean con emisión de
    acciones >8% del conteo antes del 2028-06-30.
- **Clasificación: SATÉLITE.** Negocio real, rentable y autofinanciado en la operación, con tracción 4, pero
  concentrado en un órgano, con competencia de un incumbente grande y un plan de capital sin financiar (~$500M) →
  no es core. Hurdle 15%.
- **Arquetipo:** compounder (en formación). Métrica obligatoria: crecimiento de ventas sostenible 2026-31 (g_sost),
  rango 10%-16,5%. El crecimiento que exige el precio para rendir 15% es **18,4%** (g_exigido) → por encima del rango
  sostenible.
- **Factores/drivers:** regulatorio_salud (primario: CMS/HRSA/OPTN, FDA, reembolso) · costo_de_capital (secundario:
  refinanciación 2027-28 + múltiplo de crecimiento). No comparte drivers de capex de IA/semis/defensa.
- **Variant perception:** el consenso (13 analistas, "Buy", precio objetivo promedio $106,82; ventas 2027 $903,9M,
  EPS 2027 $2,39) y mi base coinciden en el top-line (mi base $890M, −1,5%). **No tengo una vista distinta en
  ventas.** Difiero en (a) la estructura de capital: el EV económico es $3.756M, no los ~$3,3-3,4B que muestran los
  datos rancios/agregadores, y el FCF TTM rinde ~1,3%, no ~4%, porque el campus de ~$600M y las notas 2028 se comen
  el flujo hasta 2030; (b) la calidad del crecimiento: si los casos crecen "modestamente" y el revenue lo empuja el
  servicio por caso, el crecimiento es más frágil de lo que sugiere el +35% orgánico. Lo resuelven: conteo de casos y
  guía 2027 en el reporte del 4T26 (~feb-2027), los primeros ingresos de ENHANCE B/DENOVO en el 1T27 y cómo se
  financian el HQ y las notas en 2027.
- **Checkpoint 12m:** revenue FY2027 = $890.000.000 (period_end 2027-12-31).
- **Convicción: 0,40.** Buen negocio y líder real, pero el retorno esperado (~9,1%/año) queda debajo del hurdle 15%,
  el bear pesa (−56%) y la tesis depende de una franquicia de hígado cuya dinámica de casos 2026 no está publicada.


---

<!-- AAOI: data/goteo/cola/AAOI-02bb6dcd9390/memo.md -->

# MEMO DE INVERSIÓN — APPLIED OPTOELECTRONICS (AAOI) · deep fiel (goteo) · 2026-12-23

**Frescura:** 10-Q 3T26 (period 2026-09-30, accn 0001437749-26-035282, LEÍDO completo: balance, flujo, notas de
deuda/convertible/warrant/compromisos/hechos posteriores, MD&A), 8-K/EX-99.1 3T26 (5-nov-2026, guía 4T26), 10-K FY2025
(accn 0001437749-26-005875, warrant de Amazon), 8-K 4-nov (crédito East West Bank + covenants del Ex.10.1), 8-K 12-nov
(compra Hightower), 8-K + 424B5 17-nov (ATM $550M), DEF 14A 21-dic (aumento de acciones autorizadas; conteo al 17-dic),
serie anual SEC companyfacts 2011-2025, call del 3T26 (transcripción no oficial), comunicado del LTA del 24-nov (vía
prensa especializada; no hay 8-K), consenso Yahoo (6 analistas) y prensa de mercado oct-dic 2026. Toda la evidencia
central tiene ≤50 días.

**Barrido de eventos materiales posteriores al 10-Q (cito o descarto CADA UNO):**
- **8-K 17-nov (1.01) + 424B5 17-nov — NUEVO ATM de hasta $550M** (Raymond James/Needham, comisión 2%). Es el CUARTO
  programa de 2026. El 424B5 da precio de referencia $45,16 (16-nov) y 90.771.506 acciones antes de la oferta. El DEF 14A
  del 21-dic informa **95.570.279 acciones al 17-dic** → **+4,80M acciones en un mes**, consistente con ventas del ATM
  (más algo de RSU). **Monto recaudado NO publicado todavía** (lo dirá el 10-K): a precios de $30-45 lo estimo en
  ~$170M netos (estimación, no verificada). Lo trato como emisión posterior al cierre DENTRO de los escenarios
  (`new_equity`), no como caja del balance.
- **8-K 12-nov (1.01/1.02) — compra de los edificios 1-3 de Hightower (Houston) por $102,25M en efectivo** (736.216 pies²),
  ejerciendo la opción de los leasings de mayo-2026, que se terminan sin penalidad. Es CAPEX del 4T26 (va en el FCF).
- **8-K 5-nov (2.02) — resultados 3T26 + guía 4T26** (revenue $385-420M, margen bruto non-GAAP 29,5-31%, EPS non-GAAP
  $0,48-0,63 con ~96M acciones). Material: va al base.
- **8-K 6-ago (2.02) — resultados 2T26** (revenue $191,9M). Superado por el 3T26; descartado como fuente de números.
- **8-K 4-nov (fuera del barrido del pack pero material) — crédito East West Bank $200M** ($170M term loan para equipos
  + $30M revolver, vence 30-oct-2030, SOFR+0,10%+2,50-3,25%, amortiza 3,5714%/trimestre; reemplaza al de BOKF).
  Covenants desde el 4T26: senior leverage ≤2,50x, fixed charge coverage ≥1,25x, quick ratio ajustado ≥1,50x.
- **Hecho posterior del 10-Q:** el tercer ATM ($600M) terminó el 1-oct: ~5,7M acciones a $105,36 promedio, ~$588M netos;
  en el balance del 3T ya hay $562,4M (5,309M acciones) → ~$25,6M entraron DESPUÉS del cierre.
- **Contrato de materia prima (2-nov):** marco de 5 años + compra anual de hasta ~$194,4M con anticipos de hasta $40M,
  sujeto a permisos de exportación de CHINA. Riesgo de suministro, no de balance.
- **DEF 14A 21-dic — asamblea especial 29-ene-2027 para subir las acciones autorizadas de 120M a 200M.** Al 17-dic el
  uso (emitidas + warrants + convertible + planes) era 111,4M = 92,9% de lo autorizado; quedaban 8,57M libres SIN contar
  el ATM de noviembre. Señal explícita de más emisión ("equity financings ... convertible debt financings").
- **LTA #2 (24-nov, comunicado, sin 8-K):** hyperscaler Tier-1 existente, dic-2026 a dic-2030, mínimos de ~$1.500M de
  transceptores 800G en 2027 y ~$700M de láseres en 2028-29; el cliente NO pone capital; AOI paga $2M para acelerar la
  calificación; parte del volumen debe fabricarse en EE.UU. desde el 1T27. Material para el base (declaración de la
  empresa, no verificada contra un filing).
- **Recompras / dividendos / M&A:** ninguno. Descartados.

**Correcciones del DATA PACK (críticas, cambian el puente):**
1. `liquidez` = $8,189M es un tag `CashCashEquivalentsAndShortTermInvestments` de **2015**. La caja real al 30-sep-2026 es
   **$605,413M** (el propio pack la trae como `cash`). De ahí salen mal `deuda_neta` (+$88,4M; real ≈ caja neta),
   `enterprise_value` ($2.961M), `cash_runway_months` (0,3 meses) y su estrés: son ARTEFACTOS.
2. `deuda_total` ($96,6M) NO incluye el **convertible 2030 ($124,9M nominal)** ni el **bank acceptance payable ($51,5M)**,
   que se financia en el flujo de financiamiento (es deuda funcional).
3. `capex_ttm` ($209M) usa el YTD del 1T26; el capex real 9M26 es **$702,1M + $406,9M de anticipos de equipos**.
4. `fcf` (−$353,6M) es FY2025; el FCF 9M26 es **−$1.185,7M**.
5. `dilucion_12m_pct` 20,7% está corta: de 74,998M (31-dic-2025) a 95,570M (17-dic-2026) son **+27,4%**.
6. `d_and_a_ytd` es de 2016 e `intangibles` de 2019 (tags viejos). La serie anual del pack arranca en 2018 y **omite el
   último pico real (FY2017)**, clave para normalizar (lo traigo de companyfacts abajo).

---

## 1. Negocio y posición

**Modelo:** fabricante verticalmente integrado de componentes y módulos ópticos (fabrica sus propios láseres en Sugar
Land, TX) para dos mercados: **datacenter** (transceptores 400G/800G/1.6T para clusters de IA) y **CATV** (amplificadores
y nodos para cable DOCSIS 4.0). 3T26: revenue **$269,9M** (+127% a/a): datacenter $155,6M (58%), CATV $110,9M (41%,
récord), telecom $2,7M. Producción en EE.UU. (Texas), Taiwán y Ningbo (China).

**Dónde se captura el valor:** en la cadena de ópticas para IA la renta la retienen (a) el cliente hyperscaler, que fija
precios — el LTA #1 trae "maximum pricing levels" y, según el CFO, "some price reductions over the period"; (b) los
dueños de insumos escasos (DSP de Broadcom/Marvell — el call reconoce que "the DSP constraints that we have are real,
especially at 1.6T" —, sustratos de InP como AXTI, láseres EML) y (c) los líderes de escala chinos (Innolight, Eoptolink).
AOI captura MENOS que ellos: margen bruto GAAP **28,2%** en el 3T26 (non-GAAP 28,7%, BAJANDO desde 31,0% en el 3T25 y
29,8% en el 2T26) contra un margen NETO TTM de ~31% de Innolight [Yahoo Finance, sin fecha, vigencia no comprobada].
Ventajas reales pero acotadas: (i) **láseres propios** (integración vertical, menos dependencia de EML de terceros);
(ii) **fabricación en EE.UU.** — el LTA #2 exige producto hecho en EE.UU. desde el 1T27, ventaja de "proveedor confiable"
frente a aranceles/seguridad respecto de los chinos; (iii) **contratos plurianuales con mínimos** (LTA #1 y #2), algo que
la propia empresa llama atípico en la industria. El diferencial depende MÁS del sector (capex de IA) que de un moat
propio: con márgenes inferiores al líder, AOI es el proveedor marginal que gana cuando la demanda excede la oferta.

**Concentración extrema:** top-10 clientes = 99% del revenue; top-3 en el 3T26 = **41% (CATV), 28% y 23%
(datacenter)**. De las cuentas por cobrar ($413,8M), **$234,5M son de un solo distribuidor de CATV (Digicomm)**. La
identidad de los dos hyperscalers no está en el filing (Amazon tiene un warrant ligado a $4.000M de compras —
inferencia: es uno de ellos).

**Respuesta de la oferta:** la propia AOI es la respuesta de oferta — pasa de ~330.000 unidades/mes de capacidad hoy a
>500.000 a fin de 2026 y >1.000.000 a fin de 2027 (800G+1.6T), con compromisos de compra de equipos e instalaciones por
**$928,8M** al 30-sep. Los chinos expanden en el sudeste asiático y Coherent/Lumentum amplían InP. Management dice que
la demanda de 800G/1.6T supera su capacidad "throughout 2027"; el riesgo es 2028-29, cuando toda esa oferta llega junta
y además asoma co-packaged optics (CPO), que canibaliza transceptores enchufables (AOI se cubre con láseres para CPO:
los $700M del LTA #2 en 2028-29).

**Qué paga el mercado sobre normalizado:** hoy ~9x el EPS non-GAAP de consenso 2027 ($3,50) y ~1,0x las ventas de
consenso 2027 — múltiplos de PICO cíclico, no de compounder: el mercado ya descuenta que 2027 no es repetible.

**Contrafáctico (cómo decepciona el sector que todos aman):** AOI ya lo vivió DOS veces: 2017→2019 (revenue $382M → $191M,
margen operativo de +23% a −26%; la acción cayó 91,5% de $99,61 a $8,50) y 2021→2022 (−88,3% hasta $1,50). Siete años
seguidos de pérdida operativa (FY2018-2025). La tesis bajista no es teórica: es la historia de la propia empresa.

**Reinversión:** enorme recorrido de reinversión (capex ~$2.500M en 2026-27) pero a retorno incremental modesto: en mi
base, EBIT FY2029 ~$392M sobre ~$3.200M de capital incremental (PP&E + anticipos + capital de trabajo) ≈ **12% antes de
impuestos**, apenas en torno al costo de capital, y financiado con acciones emitidas a precios cada vez más bajos. Crecer
así crea poco valor POR ACCIÓN. Sin dividendos ni recompras.

## 2. Funding y calidad financiera (POR FLUJO + disponibilidad real)

**La operación NO se financia sola; todo el crecimiento está pagado con emisiones:**
- **Flujo 9M26 (10-Q):** OCF **−$76,7M**; capex **−$702,1M**; anticipos de equipos **−$406,9M** → **FCF 9M = −$1.185,7M**.
- El OCF está MAQUILLADO por proveedores: cuentas por pagar +$347,5M en 9 meses (de $143,9M a $494,3M). Sin estirar
  proveedores el OCF habría sido ~−$424M (cuentas por cobrar −$169,8M, inventarios −$186,6M, otros activos −$103,0M).
- **Emisiones 9M26: $1.590,6M netos** (tres ATM: $490M a $103,51, $588M a $183,06, $588M a $105,36). Además se pagaron
  **$76,0M** de retenciones impositivas por RSU (costo en caja de la compensación en acciones).
- **Balance 30-sep-2026:** caja $605,4M (+$16,0M restringida); deuda bancaria $96,6M (líneas en China/Taiwán al 2,3-3,4%,
  $60,0M corriente); bank acceptance payable $51,5M; convertible 2030 $124,9M nominal (cupón 2,75%, vence 15-ene-2030).
  **Caja neta ≈ $332M** contando el convertible como deuda ($457M sin él).
- **Fuentes REALMENTE disponibles (test de atraso):** caja ~$631M (incluye ~$25,6M del ATM que entró post-cierre) +
  crédito EWB **$200M** ($170M term solo para equipos + $30M revolver; los covenants arrancan en el 4T26 — leverage
  senior ≤2,50x, FCCR ≥1,25x — y en un valle con EBITDA chico el FCCR se rompe justo cuando hace falta) + líneas
  locales sin usar ($63,4M al 30-sep) + el **remanente del ATM de $550M (~$380M, estimado)**. El ATM NO es financiación
  comprometida: depende del precio y, más allá de ~8,6M acciones, de que la asamblea del 29-ene apruebe subir el capital
  autorizado.
- **Usos comprometidos:** compras de equipos/instalaciones **$928,8M** (al 30-sep) + Hightower $102,25M (pagado en nov)
  + anticipos de materia prima hasta $40M.
- **Lectura:** caja ~$631M + EWB $200M = ~$830M contra ~$1.030M de compromisos firmes + quema operativa del ramp → el
  plan de capacidad 2027 NECESITA más equity (o deuda) salvo que el EBITDA del 4T26-2027 llegue en tiempo. Ese es el
  núcleo de la tesis bajista por acción: el valor lo crea la capacidad, pero el accionista actual la paga con dilución.

## 3. Valuación que exige el precio

- **Precio $31,65; −86,5% desde el máximo de $233,67 (13-may-2026)**; mín 52s $30,06. Market cap $2.873M con 90,77M
  acciones del pack; con las **95,57M reales al 17-dic: $3.025M**.
- **EV corregido ≈ $2.515M** (base balance 30-sep, 90,77M acciones): market cap $2.873M + deuda $96,6M + bank acceptance
  $51,5M + convertible $124,9M − caja $605,4M − ATM post-cierre $25,6M. (El EV del pack, $2.961M, está mal por la
  liquidez de 2015.)
- **Múltiplos:** revenue TTM $747,2M → **EV/ventas TTM 3,4x**; run-rate de la guía 4T ($402,5M×4 = $1.610M) → 1,6x;
  consenso 2027 ($2.410M) → **1,0x**. EBITDA GAAP TTM (op. income −$50,7M + D&A ~$42,7M) ≈ **−$8M → EV/EBITDA TTM n/s**.
  EBITDA GAAP implícito en la guía 4T26 ≈ $60-70M (inferencia: margen bruto ~30% sobre $402,5M − opex ~$78M + D&A
  ~$20M) → run-rate ~$260M → **EV/EBITDA run-rate ~9,7x**. **P/E:** TTM negativo; **2027 consenso EPS non-GAAP $3,50 →
  9,0x**.
- **Qué exige el precio (15%/año a 3 años):** valor por acción a fin de 2029 de **$48,14**. Con la estructura de mi base
  (117,4M acciones totalmente diluidas, caja neta terminal $284M + $188M del ejercicio del warrant) eso es un EV de
  $5.178M → **EBITDA FY2029 de ~$740M a 7x (~$647M a 8x) CON CERTEZA**. Si se acepta un ~30% de probabilidad de un bear
  como los de 2018 y 2022, el BASE tendría que valer $61/acción → EBITDA FY2029 ~$957M a 7x: más que mi bull de margen.
- **Movimiento de precio >30% en 6 meses — explicado (fuentes de mercado):** (1) derating de todo el sector óptico (2-jul:
  AAOI −17% a $114,93, COHR/LITE −10%, sin noticia propia); (2) octubre: el CEO de Broadcom advirtió que el acceso a
  capital podía frenar el build-out de IA + CPI caliente → AAOI −23,6% en la semana, −64,2% desde el máximo; recorte de
  B. Riley; (3) **dilución en serie**: cuatro ATM en 2026 ($1.666M ya colocados + $550M nuevo); el día después del ATM del
  17-nov cayó ~12%; (4) **guía 4T26 ($385-420M) por debajo del consenso ($427M)** por demoras de capacidad (energía
  eléctrica para la planta de EE.UU.) y escasez de DSP 1.6T; consenso 2027 recortado de $2.660M a $2.380M; (5) 4-dic −10,2%
  con Marvell/OpenAI. **Brecha:** la baja de $39,25 (4-dic) a $31,65 no tiene un evento propio identificado; la hipótesis
  (NO verificada) es la presión vendedora del propio ATM (≈4,8M acciones colocadas entre el 17-nov y el 17-dic).

## 4. Escenarios — horizonte FY2029 (3 años), métrica EBITDA GAAP (op. income + D&A, SBC incluido como gasto), EV/EBITDA

**Serie histórica (SEC companyfacts) para anclar:** revenue FY2014-2025: 130 · 190 · 261 · **382 (pico FY2017)** · 268 ·
191 · 235 · 212 · 223 · 218 · 249 · 456 ($M). EBITDA (op. income + D&A): FY2015 $22,8M · FY2016 $37,2M · **FY2017
$107,4M (28,1%, RÉCORD)** · FY2018 $18,9M (7%) · FY2019 −$24,7M (−13%) · FY2020 −$24,1M (−10%) · FY2021 −$31,4M (−15%) ·
FY2022 −$35,8M (−16%) · FY2023 −$20,9M (−10%) · FY2024 −$50,3M (−20%) · FY2025 −$26,9M (−6%). Margen bruto: pico 43,5%
(FY2017), valle 15% (FY2022). **Promedio de margen EBITDA FY2014-2025 ≈ 0%.** Cualquier EBITDA terminal positivo de
cientos de millones está POR ENCIMA del récord ($107M): no es normalización sino EXPANSIÓN, y solo se gana por ESCALA
(revenue FY2026 ~$1.015M = 2,7x el pico de 2017, con contratos de mínimos y capacidad ya comprometida). **Descomposición
del uplift del base vs el récord FY2017:** ventas 7,3x (TAM de IA + capacidad + LTAs) y margen EBITDA MENOR (24,7% vs
28,1%) → el 100% del uplift es TAMAÑO, nada es margen.

**Estructura de capital común:** inicio = balance 30-sep-2026 corregido (caja neta $482,9M sin el convertible; el
convertible y el warrant se resuelven por términos). Las 4,80M acciones del ATM de nov-dic (~$170M estimados) van como
emisión dentro de los tres escenarios. SBC ~3% acumulado. Warrant de Amazon 7.945.399 acciones a $23,6956 (entra $188,3M
si se ejerce); convertible 2.884.318 acciones a $43,31 (si no convierte, $124,9M senior al común). Los $200M del EWB son
deuda nueva que no cambia la deuda neta (entra caja, entra deuda).

**BASE (p=0,50)** — se cumplen los LTAs con atraso; capacidad 1M unidades/mes recién a mediados de 2028; precio cae
según contrato; margen bruto ~29% (sin llegar al 40% "de largo plazo" de management):

| Período | Ventas | MB GAAP | EBITDA | Capex+anticipos | ΔCapital trabajo | Imp.+int. | FCF | Equity nuevo | Caja neta fin | Acciones fin |
|---|---|---|---|---|---|---|---|---|---|---|
| 4T26 | $402,5M | 29,5% | $65M | −$420M | −$60M | $0 | **−$415M** | +$170M (4,8M acc.) | $238M | 95,8M |
| 2027 | $2.100M | 29,5% | $420M | −$800M | −$200M | −$30M | **−$610M** | +$330M (8,25M a ~$40) | −$42M | 104,7M |
| 2028 | $2.600M | 29,0% | $614M | −$400M | −$100M | −$60M | **+$54M** | 0 | $12M | 105,3M |
| 2029 | $2.800M | 29,0% | **$692.000.000** | −$300M | −$40M | −$80M | **+$272M** | 0 | **$284M** | 106,5M (+2,9M conv. +7,9M warrant = 117,4M) |

EBITDA 2029 = MB $812M − opex GAAP $420M = op. income $392M + D&A $300M. FCF acumulado (oct-26 a dic-29) **−$699M**;
equity nuevo **$500M / 13,05M acciones**; deuda nueva $200M (EWB). Salida **7,0x** (cíclica de hardware con margen EBITDA
25%, crecimiento ~8% en 2029, D&A = 43% del EBITDA, top-10 = 99% del revenue): EV $4.844M + caja neta $284M + warrant
$188M = equity $5.316M / 117,37M acciones = **$45,29/acción**. El convertible convierte ($45,29 > $43,31).

**BULL (p=0,20)** — 2027 en línea con el consenso; 1.6T y láseres para CPO capturan parte de los ">$10.000M" de demanda que
el cliente del LTA #2 proyecta; margen bruto 32%:

| Período | Ventas | MB | EBITDA | Capex | ΔCT | Imp.+int. | FCF | Equity nuevo |
|---|---|---|---|---|---|---|---|---|
| 4T26 | $410M | 30% | $70M | −$430M | −$60M | $0 | −$420M | +$170M (4,8M) |
| 2027 | $2.450M | 31% | $560M | −$1.000M | −$250M | −$40M | −$730M | +$330M (5,5M a ~$60) |
| 2028 | $3.100M | 32% | $842M | −$500M | −$150M | −$100M | +$92M | 0 |
| 2029 | $3.600M | 32% | **$1.012.000.000** | −$400M | −$100M | −$150M | +$362M | 0 |

FCF acumulado **−$696M**; equity **$500M / 10,3M acciones**. Salida **9,0x** (más crecimiento y margen; aun así por
debajo de los múltiplos de los líderes chinos con margen neto ~31%): EV $9.108M + caja neta $287M + warrant $188M =
$9.583M / 114,62M acciones = **$83,61/acción**.

**BEAR (p=0,30)** — LA TESIS FALLA: el ciclo de ópticas gira en 2028 (sobre-oferta + CPO + recorte de capex de IA por
costo de capital) y AOI repite 2017-2019 (ventas −45% desde el pico en dos años), con ~$2.500M de capex ya hundido:

| Período | Ventas | MB | EBITDA | Capex | ΔCT | Imp.+int. | FCF | Equity nuevo |
|---|---|---|---|---|---|---|---|---|
| 4T26 | $385M | 28% | $55M | −$420M | −$50M | $0 | −$415M | +$170M (4,8M) |
| 2027 | $1.800M | 27% | $286M | −$700M (compromisos firmes) | −$150M | −$25M | −$589M | +$300M (20M a ~$15) |
| 2028 | $1.300M | 20% | $78M (6%) | −$150M | +$100M | −$20M | +$8M | 0 |
| 2029 | $1.000M | 14% | **$25.000.000 (2,5%)** | −$60M | +$60M | −$20M | +$5M | 0 |

**Anclado al PISO REAL:** el margen EBITDA terminal 2,5% queda entre FY2018 (+7%, primer año del valle) y los años
profundos (−10% a −20%); NO lo llevo a −15% porque el único ajuste estructural es la escala del opex (a $1.000M de ventas
el opex en caja ~$250M es 25% de las ventas, contra 40% en los años chicos). Equivale a un margen operativo GAAP ≈ −25%
(D&A ~$280M), en línea con FY2019-2024 (−19% a −28%). FCF acumulado **−$991M**; equity **$470M / 24,8M acciones**;
caja neta terminal **−$38M**. **UNA sola penalidad:** EBITDA de valle con el múltiplo que el mercado efectivamente pagó en
un valle — EV = 0,5x ventas (≈ julio-2022: $1,50 × ~28M acciones + deuda neta ~$70M sobre ~$220M de ventas; conteo de
acciones de 2022 NO verificado contra el 10-Q, orden de magnitud) → EV $500M = **20x el EBITDA de valle** (el múltiplo
alto es artefacto del EBITDA deprimido, no optimismo). Equity = $500M − $38M − convertible senior $124,9M = $337M /
118,29M acciones = **$2,85/acción (−91%)**. Sin warrant (fuera de dinero). No es quiebra automática, pero los covenants
del EWB (FCCR ≥1,25x) se romperían en 2028 → refinanciación o más emisión.

**Reconciliación métrica obligatoria ↔ escenarios:** EBITDA mid-cycle **$300M** (rango $240-360M: ~13% de margen
— promedio entre auge 25-28% y valle ~0% — sobre ventas de mitad de ciclo ~$2.300M, entre el bear 2029 y el bull 2029)
× 8x → EV $2.400M + caja neta $284M − convertible $125M + warrant $188M → **~$24/acción** (rango $21,2 a 7x – $26,6 a 9x).
El E[V] de los escenarios es **$40,22**, **+68%** sobre la métrica obligatoria (fuera del ±20%). EXPLICACIÓN: el terminal
del base ($692M) está en la parte ALTA del ciclo — supone que el upcycle contratado (LTAs hasta may-2029/dic-2030) sigue
vivo en 2029 — y no en la mitad. La normalización honesta dice que **el precio ($31,65) ya está POR ENCIMA del valor de
mitad de ciclo**; los escenarios son más optimistas que mi propia normalización → **bajo la convicción**.

## 4bis. Retorno — LAS DOS métricas (+ sensibilidad)

- **E[V] = 0,20·$83,61 + 0,50·$45,29 + 0,30·$2,85 = $40,22/acción.** E[V]/precio 1,27x → **CAGR del valor esperado
  ~8,3%/año** a 3 años.
- **Promedio ponderado de CAGR por escenario: ~−2,6%/año** (bull +38,2%, base +12,7%, bear −55,2%).
- **Ambas POR DEBAJO del hurdle de satélite (15%).** Pérdida permanente del bear: **−91%** (igual que las dos caídas reales
  de 2017-19 y 2021-22).
- **Sensibilidad:** base a 9x → E[V] $46,1 / 13,4%; base con EBITDA 2029 $800M a 8x (≈ trayectoria de consenso) →
  $46,9 / 14,0%; bear "benigno" (EBITDA $100M × 10x) → $41,5 / 9,4%; bear a 8x normalizado (EV $200M) → $39,4 / 7,6%;
  **P(bull)=0,30 y P(bear)=0,20 → $48,3 / 15,1%**. La zona pivota sobre las PROBABILIDADES (cuánto pesa el riesgo de otro
  2018), no sobre el EBITDA del bear: con la tasa de falla que muestra la propia historia de AAOI, no llega al hurdle.
- **Precio de compra al hurdle:** E[V] $40,22 / 1,15³ = **~$26,5** (hoy $31,65).

**Probabilidades (fundamento):**
- **Bull 0,20 — ancla `gr_sales_20_3y` (~22%):** después del salto contratado de 2027, el bull exige crecer >20%/año en
  2028-29 (de $2.450M a $3.600M) CON margen bruto 32% (hoy 28,7% y bajando) y financiación; es más exigente que la cohorte
  genérica (crecer ≥20% tres años no es cumplir a la vez margen y múltiplo), pero los mínimos de los LTA y el pronóstico
  de >$10.000M del cliente lo hacen más probable que un nombre sin contratos → quedo algo por debajo de la tasa base.
- **Base 0,50 — juicio propio, confianza media:** sostenida por mínimos contractuales ($1.500M de 800G en 2027 + LTA #1
  $1.000-1.500M hasta may-2029) y guía 4T26; descontada por el historial de incumplir capacidad (la guía 4T ya quedó
  debajo del consenso por demoras de energía eléctrica y DSP).
- **Bear 0,30 — juicio con tasa base de la propia serie:** AAOI sufrió DOS colapsos de >85% en 10 años (2017-19, 2021-22)
  y 7 años seguidos de pérdida operativa; los ciclos de ópticas de datacenter giran cada ~3-5 años (2016, 2018-19, 2022-23)
  → la frecuencia de un downturn dentro de una ventana de 3 años es ~50-60%; la bajo a 30% porque el bear exige ADEMÁS
  pérdida de precio/cuota severa y porque los mínimos de los LTA amortiguan 2027-28. No es una frecuencia empírica limpia:
  es juicio anclado a la historia de la empresa.

## 5. Futuro / invertibilidad

- **Arquetipo:** cíclica de hardware en fase de expansión de capacidad (escala). Riesgo remanente: **ESCALA** (¿puede
  construir 1M unidades/mes a tiempo y sin destruir margen?), con un componente de ingeniería/ejecución (energía eléctrica
  en Texas, DSP 1.6T, permisos de exportación chinos de materia prima).
- **Primera inflexión verificable (≤24m):** entregas del LTA #2 (800G hecho en EE.UU. desde el 1T27) y revenue 2027
  ≥$2.000M con margen bruto ≥29,5% (10-K FY2027). Antes: resultados 4T26 (feb-2027, guía $385-420M) y asamblea del
  29-ene-2027 (capital autorizado).
- **Financiación al hito:** la capacidad de 500k unidades/mes (fin 2026) está mayormente pagada (anticipos $465,7M en
  "otros activos"); el salto a 1M (fin 2027) NO: necesita el ATM de $550M (no comprometido) o más deuda.
- **Tracción:** 4 en datacenter (revenue recurrente: datacenter $155,6M en el 3T26; 800G $47,5M) y contratos con mínimos
  (LTA #2 ~$2.200M; LTA #1 $1.000-1.500M estimados por la empresa, "with certain conditions").
- **Test de atraso (cuantificado):** si todo sale bien pero 2 años tarde (1M unidades/mes a fin de 2029): ventas 2027
  estancadas ~$1.600M (capacidad ~500k), pero los $928,8M de compromisos ya están firmados → FCF 2027-28 ~−$800M → hacen
  falta ~$500-700M de equity extra a ~$30 → +17-23M acciones (+20%); con EBITDA 2029 de ~$450M (capacidad plena recién
  a fin de 2029) a 7x, el valor base cae a ~$28-35/acción ≈ el precio actual: el retorno se evapora por dilución y
  atraso, no por quiebra. Riesgo adicional: el LTA #1 OBLIGA a AOI a suministrar y a
  construir la capacidad; si no llega, el cliente redirige a Innolight/Eoptolink y se pierde la ventana.
- **Supuesto crítico no verificado:** que la demanda de 800G/1.6T siga superando la oferta global en 2028-29 (cuando
  llega la capacidad de todos y asoma CPO). Si es falso, la capacidad recién construida se llena con precio de guerra
  (FY2018-2022 otra vez).

## 6. Riesgos / red flags

- **Dilución estructural:** acciones +27,4% en 2026; cuarto ATM abierto; pedido de subir el autorizado a 200M (+67%).
- **FCF profundamente negativo:** −$1.185,7M en 9 meses; compromisos $928,8M; el OCF depende de estirar proveedores.
- **Concentración:** top-10 = 99%; $234,5M de cuentas por cobrar con UN distribuidor de CATV.
- **Precio fijado por el cliente:** LTA #1 con precios máximos y reducciones; LTA #2 sin aporte de capital del cliente.
- **Historia de boom-bust** (−91,5% 2017-19; −88,3% 2021-22) y 7 años de pérdidas operativas.
- **Exposición a China:** $209,3M de capex 9M26 en Ningbo; materia prima clave sujeta a permisos de exportación chinos.
- **Covenants del EWB** (FCCR ≥1,25x) que se rompen en un valle → la línea "disponible" desaparece cuando hace falta.
- **Brechas informativas:** monto recaudado por el ATM de nov-dic no publicado; identidad de los clientes no revelada;
  caída de dic ($39 → $31,65) sin evento propio identificado; LTA #2 sin 8-K (solo comunicado); transcripción del call no
  oficial (contradicciones sobre el capex 2027: el CFO dice que "increase further", el CEO que "could be lower").
- **Relación con la cartera/universo:** competidor de COHR (mismo cuello de transceptores) y cliente de AXTI (InP) →
  doble exposición al mismo driver (capex de IA en ópticas).

## 7. COMPROMISOS

- **Escenarios (FY2029, EBITDA GAAP USD, EV/EBITDA, 3 años, mismo horizonte):**
  - bull: $1.012.000.000 × 9,0 · p=0,20 · FCF acumulado −$696M · equity nuevo $500M / 10,3M acciones · deuda nueva $200M ·
    SBC 3% · valor $83,61/acción. Fundamento: ancla gr_sales_20_3y (~22%), quedo algo por debajo porque exige además margen
    32% y financiación, compensado parcialmente por los mínimos contractuales.
  - base: $692.000.000 × 7,0 · p=0,50 · FCF acumulado −$699M · equity nuevo $500M / 13,05M acciones · deuda nueva $200M ·
    SBC 3% · valor $45,29/acción. Fundamento: juicio propio, confianza media (mínimos de los LTA + guía 4T26, descontado por
    el historial de atrasos de capacidad).
  - bear: $25.000.000 × 20,0 (= 0,5x ventas, la peor valuación real de 2022) · p=0,30 · FCF acumulado −$991M · equity nuevo
    $470M / 24,8M acciones · deuda nueva $200M · SBC 3% · valor $2,85/acción. Fundamento: dos colapsos >85% de la propia
    empresa en 10 años + ciclos de ópticas cada ~3-5 años (~50-60% de downturn en 3 años), bajado a 30% por los mínimos
    de los LTA.
- **Retorno:** E[V] $40,22; CAGR del valor esperado ~8,3%/año; promedio ponderado de CAGR ~−2,6%; pérdida bear −91%.
  Hurdle satélite 15% → **NO lo alcanza**.
- **Ajustes del balance de hoy (fuera del FCF):**
  - Caja adicional (caja que el pack no ve): $597.224.000 al 2026-09-30, fuente 10-Q 3T26 (caja y equivalentes $605.413.000; la liquidez del pack de $8.189.000 es un tag de 2015).
  - Caja adicional (emisión posterior al cierre): $25.560.000 al 2026-10-01, fuente 10-Q 3T26 nota 19 (tercer ATM ~$588M netos totales menos $562,44M ya en el balance; las acciones ya están en el conteo de 90,77M).
  - Pasivo tipo deuda: bank acceptance payable $51.509.000 al 2026-09-30, fuente 10-Q 3T26 (se financia en el flujo de financiamiento y el pack no lo cuenta como deuda).
  - El convertible 2030 ($124.925.000) y el warrant de Amazon NO van acá: van en el inventario de instrumentos.
- **Instrumentos:** convertible 2,75% 2030 — nominal $124.925.000, conversión 23,0884 acc./$1.000 (≈$43,31), 2.884.318
  acciones potenciales, sin capped call, liquidable en efectivo/acciones/combinación a opción de la empresa, NO incluido en
  la deuda del pack; warrant de Amazon — 7.945.399 acciones a $23,6956, 10 años desde 13-mar-2025, vesting atado a $4.000M
  de compras (lo cuento entero, conservador).
- **Falsador principal (DURO, vara externa, calibrado, NO disparado hoy):** revenue FY2027 (XBRL del 10-K FY2027) < $1.850M
  → los caminos base ($2.100M) y bull ($2.450M) quedan descartados y el bear (≈$1.800M) se confirma; vara externa: mínimo
  contractual del LTA #2 (~$1.500M de 800G en 2027) + CATV, y consenso 2027 $2.410M (6 analistas). Límite 2028-03-15.
  Consecuencia: SALIDA (despierta al PM).
  - secundario (DURO): operating income GAAP FY2028 < $0 (base +$354M, bull +$562M, bear −$106M); límite 2029-03-15;
    SALIDA.
  - secundario (BLANDO, compuesto temporal): margen bruto non-GAAP < 26% en DOS trimestres consecutivos antes del
    2027-12-31 (hoy 28,7%, guía 4T 29,5-31%) → guerra de precios/precios máximos de los LTA; RECORTE_50.
  - secundario (BLANDO): una emisión de equity NUEVA más allá del ATM de $550M (otro ATM, convertible o colocación) antes
    del 2027-12-31 → la dilución supera la del base; REVISION.
- **Clasificación: SATÉLITE** — riesgo de escala/ingeniería, tracción con contratos de mínimos, financiado hasta el
  próximo hito (500k unidades) pero NO hasta el de 1M; no es especulativa (negocio de $1.000M de ventas con contratos) ni
  core (FCF negativo, dependiente de emisiones). Hurdle 15%.
- **Arquetipo:** cíclica. Métrica obligatoria: EV/EBITDA mid-cycle, rango 7-9x; EBITDA mid-cycle $300M (rango $240-360M);
  valor de mitad de ciclo por acción $21,2-$26,6 (precio de referencia $31,65).
- **Factores/drivers:** capex de IA en datacenters (primario), costo de capital (financia su capex con equity a precio de
  mercado), cadena de semis (DSP, InP, láseres).
- **Variant perception:** el consenso (6 analistas) espera ventas 2027 de $2.410M (rango $1.920-2.960M) y EPS $3,50; el
  precio, a 9x ese EPS, ya descuenta mucho escepticismo. Mi base es MÁS BAJISTA que el consenso en 2027 ($2.100M: las
  demoras de energía y DSP ya movieron la guía 4T) y, sobre todo, POR ACCIÓN: el consenso mira EPS, pero el FCF es −$1.186M
  en 9 meses y el capital autorizado sube a 200M. Contra el PRECIO no tengo una diferencia material: mi E[V] ($40) rinde
  ~8%/año, el precio ya pondera razonablemente el riesgo de otro 2018. Se resuelve con: resultados 4T26 y guía 2027
  (feb-2027), monto colocado del ATM (10-K), margen bruto trimestral 2027 y revenue FY2027.
- **Checkpoint 12m:** revenue FY2027 $2.100.000.000 (period_end 2027-12-31).
- **Convicción: 0,30** — negocio real con contratos y una ola de demanda verdadera, pero el valor por acción lo erosiona
  la dilución, la historia de boom-bust es la tasa base del bear, el E[V] queda bajo el hurdle y los escenarios son más
  optimistas que mi normalización de mitad de ciclo.


---

<!-- ENS: data/goteo/cola/ENS-e63fe2d3fc1d/memo.md -->

# MEMO DE INVERSIÓN — ENERSYS (ENS) · deep goteo-fiel · 2026-12-23

**Frescura:** 10-Q 2T FY27 (período al 4-oct-2026, accn 0001628280-26-073034, LEÍDO completo en las secciones de
deuda, liquidez, 45X, aranceles, reestructuración, hechos posteriores), 8-K/EX-99.1 2T FY27 (11-nov-2026), EX-99.1 1T
FY27 y 4T FY26, 10-K FY26 (31-mar-2026), 8-K Ultralife (27-oct-2026), SC TO-T/A (13-nov y 4-dic-2026), presentación
del Investor Day (11-jun-2026), transcript 2T FY27, 26 USC §45X, múltiplos de mercado al 22/23-dic-2026. Evidencia
central ≤45 días. Año fiscal cierra el 31-mar (FY27 = abr-2026→mar-2027).

**Barrido de eventos materiales (cito o descarto cada uno):**
- **8-K 2026-11-12 (2.02/8.01, resultados 2T FY27):** ventas $949,9M (−0,1% a/a, DEBAJO del rango guiado $955-995M,
  atribuido a FX); GM 29,9% (25,2% ex-45X); OCF 2T $142,8M; recompra 679K acciones por $130M (~$191 promedio);
  **guía 3T FY27: ventas $935-975M, EPS ajustado $3,05-3,15 (incluye 45X)**; capex FY27 ~$70M. Material → va al base.
  Cambio de disclosure: la empresa **deja de guiar el 45X por separado** (lo seguirá reportando "con y sin").
- **8-K 2026-08-12 (resultados 1T FY27):** ventas $935,6M (+4,8%), incluye **$30,9M de reembolso de aranceles IEEPA
  (one-off)**; ya incorporado en el TTM; lo saco del "core".
- **NO listados por el barrido del pack (los encontré en EDGAR):** 8-K 2026-10-27 (ítem 1.01) — **compra de Ultralife
  (ULBI) a $16/acción cash, EV ~$320M, 166% de prima**, financiada con caja; SC TO-T/A 2026-12-04 — la oferta se
  extendió al **30-dic-2026** por falta de aprobaciones antimonopolio (EE.UU. HSR + UK NSI); 65,4% de las acciones ya
  ofrecidas. Material → ajuste de balance (pasivo tipo deuda $320M) + EBITDA de Ultralife en los escenarios.
  8-K 2026-10-14 (nombramiento de un Chief Digital/AI Officer): no material, descartado. Form 4 2026-11-25: la CFO
  compró 200 acciones a $124,85 (~$25K): señal inmaterial.
- **Recompras post-cierre:** entre 5-oct y 6-nov-2026 recompró 238.899 acciones por ~$40M (~$167/acción). El conteo
  del pack (35.586.729 al 6-nov) YA las descuenta; la caja del pack (4-oct) NO → los $40M van como distribución en el
  puente (sin volver a restar acciones).
- **Emisiones de equity / 424B / S-3 / convertibles:** ninguna. Dilución 12m −3,43% (recompras).

---

## 1. Negocio y posición

EnerSys fabrica baterías industriales (plomo-ácido TPPL/VRLA, litio), cargadores y sistemas de energía, en 3
segmentos (desde 1T FY27): **NIS** (redes, telecom/broadband, **data centers**, utilities: FY26 ventas $1,7B, op.
ajustado $150M, ~8,8%), **IMS** (autoelevadores/material handling y transporte: $1,7B, $175M, ~10,3%; #1 en Norteamérica
según la empresa) y **PPS** (defensa/aeroespacial: $358M, $63M, ~17,6%; 20% CAGR FY23-26 con adquisiciones Bren-Tronics
$208M y Rebel) [Investor Day, jun-2026]. Corporate concentra el **crédito fiscal IRC 45X** (producción de baterías en
EE.UU.): **$136M FY24, $185M FY25 (incl. $25M de ajuste retroactivo), $159M FY26, $91,6M en el 1S FY27** [10-K FY26;
EX-99.1 2T FY27].

**Dónde se captura el valor:** en data centers, ENS vende la batería; el **OEM del UPS** (Vertiv: margen operativo
21%, EV/EBITDA 21,8x [StockAnalysis, 23-dic-2026]) captura la mayor parte de la renta del "power para IA". El par
directo de batería, **GS Yuasa** (Japón), opera a margen operativo 10,3% y cotiza a 6,4x EV/EBITDA. El margen
operativo ajustado de ENS ex-45X (~10-11%) se parece mucho más al del fabricante de baterías que al del OEM: el mercado
le pagó brevemente un múltiplo de "AI power" (ver §3) que la economía unitaria no sostiene por sí sola. **Ventaja:**
escala, base instalada y servicio, red de dealers en material handling, manufactura en EE.UU. (que es justamente lo
que habilita el 45X y la elegibilidad FEOC en defensa). Switching costs moderados; no hay cuello que controle.
**Respuesta de la oferta / contrafáctico:** el riesgo real del segmento data center es la **sustitución por litio**
(celdas asiáticas integradas por los OEM de UPS). La respuesta de ENS (DataSafe Noir, primera orden en el 2T FY27) es
incipiente: "no material este año" (CFO). Y la planta de litio de Greenville se **re-escaló** (jul-2026) a ~1 GWh
enfocada en defensa/aplicaciones especiales, abandonando la relación tecnológica con Verkor (cargo $13,5M): el plan
de celdas propias para el mercado masivo se achicó. **Diferencial de la tesis:** el crecimiento de data center
(backlog "más que duplicado", órdenes +mid-teens, transcript 2T FY27, declaración de la empresa) es del SECTOR; lo que
es de la EMPRESA es el programa de costos EnerGize ($80M anualizados recortados en FY26; cierres Monterrey ~$19M FY27 y
Tijuana ~$20M FY28) y la asignación de capital. **Reinversión:** recorrido orgánico limitado (capex de mantenimiento
$70-80M/año ≈ 0,6x D&A); el capital vuelve vía recompras (~15% de las acciones recompradas FY23-26, $620M), dividendo
y M&A (Bren-Tronics, Ultralife), más la apuesta de ~$500M netos en la planta de litio (DOE aporta ~$150M de $650M).
ROIC reportado ~17% (incluye 45X).

## 2. Funding y calidad financiera (POR FLUJO)

- **Genera caja, pero el FCF publicado está inflado por partidas no recurrentes.** FY26: OCF $547,6M − capex $80,1M =
  **FCF $467,5M**, del cual la propia empresa atribuye **~$149M al 45X** (FCF "base" ex-45X $319M) [Investor Day].
  Además, el FY26 cerró con ~$100M de cuentas a cobrar VENDIDAS bajo el programa RPA aún no cobradas por el banco
  ($1.021,5M vendidas, $921,5M cobradas al 31-mar-2026; en FY25 el saldo era cero) → el OCF FY26 tiene ~$100M de
  "float" de factoring. **Serie FCF base ex-45X (empresa): FY23 $175M · FY24 $351M · FY25 $96M · FY26 $319M → promedio
  $235M.** TTM al 4-oct-2026: OCF $701,4M − capex $51,0M = $650M, pero incluye el **reembolso del IRS de $115,5M**
  (45X del año anterior, cobrado en el 1T FY27) y ~$31M de reembolsos de aranceles. El FCF 1S FY27 fue $348,0M.
- **El 45X es caja real pero con rezago:** se registra como menor costo de ventas y se cobra como devolución
  impositiva (~1 año después). El devengado del 1S FY27 ($91,6M) está todavía como cuenta a cobrar.
- **Deuda (4-oct-2026):** Senior Notes 4,375% $300M (vencen **15-dic-2027**), Senior Notes 6,625% $300M (2032),
  revolver $193M dispuesto (SOFR+1,25%, vence sep-2030), corto plazo $28,7M. Caja $275,5M (mayoría en subsidiarias
  extranjeras). **Liquidez disponible real: caja $275,5M + líneas comprometidas sin usar ~$798,3M** ("sujeto a los
  covenants") ≈ $1,07B, de la que saldrán ~$320M para Ultralife (caja). **Covenant:** apalancamiento neto máx 4,0x
  (4,5x temporal post-adquisición >$250M); hoy **0,8x** (definición del crédito, EBITDA ajustado LTM $697,6M).
- **Usos comprometidos/planeados:** Ultralife ~$320M (1T calendario 2027); planta Greenville ~$500M netos "financiados
  íntegramente con flujo operativo", construcción desde el 1S FY28 (abr-sep 2027), producción plena ~3 años después;
  autorización de recompra ~$770M remanente; dividendo $0,2875/trim. **Objetivo de apalancamiento de largo plazo 2-3x
  ("cushion for volatility and 45X timing")** → la gerencia planea APALANCARSE desde 0,8x (recompras/M&A/planta).
- **Test de atraso cuantificado (capacidad teórica, no garantía):** en el bear (EBITDA core $396-431M, 45X a la mitad,
  recompras sostenidas) la deuda neta caja tope ~$700M → ~1,4x EBITDA, lejos del covenant de 4,0x. El vencimiento de
  dic-2027 ($300M) se cubre con el revolver (vence 2030). No hay escenario plausible de emisión forzada; el riesgo es
  de VALOR (múltiplo/45X), no de solvencia.
- **Dilución:** sin convertibles/preferidas/warrants. SBC ~$30M/año; emisión bruta neta de acciones ~0,5M/año (57,55M →
  57,81M emitidas en 6 meses). Supuesto: +4,5% acumulado al terminal, más que compensado por recompras.

## 3. Valuación que exige el precio

- **Precio $133,09; −45,5% desde el máximo de 52s $244,30** (cierre récord ~$243 el 26-may-2026); mín 52s $122,60
  (~25-nov-2026). Market cap $4.736M; EV (pack) $5.276M; **pro-forma con Ultralife ~$5.596M**.
- **Explicación del movimiento >30% (parcial — brecha informativa):** la suba previa (~$147 hace 12 meses → $243 en
  mayo; cambio 52s −9,4%) coincidió con el récord FY26 y el Investor Day (narrativa data center/IA). La caída empezó
  ANTES de cualquier resultado malo (~$190 el 11-ago, antes del 1T, que fue récord); luego −5% el 7-oct, recompra de
  la empresa a ~$167 en octubre, $143 tras el 2T (ventas debajo de la guía, guía 3T plana, recuperación de material
  handling demorada, salida de Verkor/re-escalado de la planta, prima de 166% en Ultralife) y $122 el 25-nov. **El
  EBITDA core SUBIÓ en todo el tramo → la caída es compresión de múltiplo**: el EV core (ex-VP del 45X) pasó de ~20x
  el EBITDA core FY26 en el pico a ~9,5x hoy. No pude verificar UNA causa dominante del de-rating (hipótesis: desarme
  del trade "AI power"; no verificada) → bajo la convicción.
- **Múltiplos TTM:** EBITDA ajustado TTM (suma de trimestres reportados) ~$698M → EV/EBITDA "titular" 7,6x (StockAnalysis
  8,3x sobre $642M). Pero ese EBITDA incluye **45X $172,5M TTM** y **aranceles ~$29M**: **EBITDA core (ex-45X, ex-aranceles,
  SBC como costo) TTM ≈ $483M → EV/EBITDA core 10,9x; restando el VP del 45X restante (~$730M, ver abajo) ≈ 9,4x**
  (pro-forma Ultralife ~9,3-9,7x). **P/E:** EPS ajustado TTM ~$12,6 → 10,6x; ex-45X ~$8,0 → 16,7x (ex-aranceles ~18x).
  P/E GAAP TTM 13,35x. **NTM:** consenso FY27 EPS $13,15 (S&P vía StockAnalysis; ventas $3,85B) → 10,1x; pero ~$4,9/acción
  de ese EPS es 45X → **P/E core NTM ~16x**. EV/ventas 1,41x.
- **El 45X se extingue por ley:** crédito para componentes vendidos en 2030 al 75%, 2031 al 50%, 2032 al 25%, 0% desde
  2033 (26 USC §45X(b)(3)). Al ritmo de ~$180M/año, el flujo restante (devengado del 1S FY27 + FY27 2S → FY33) suma ~$1,04B
  nominal, **VP ~$730M (~$20/acción) al 9%** con un año de rezago de cobro. El P/E "barato" de 10x es en buena parte
  un subsidio con fecha de vencimiento.
- **Qué exige el precio (a 9,5x EBITDA core de salida, mar-2030, con el puente del base):** para rendir 8%/año → EBITDA
  core FY30 ~$554M; **12% (hurdle core) → ~$631M; 15% → ~$693M** (vs $483M TTM y $443M FY26: +31% para el 12%).

## 4. Escenarios — por año × escenario (EBITDA core ex-45X, USD; horizonte 3,25 años a mar-2030 = FY2030; EV/EBITDA)

Definiciones comunes: **EBITDA core = EBITDA ajustado de la empresa − 45X − reembolsos de aranceles, con SBC como costo**.
El 45X NO se capitaliza en el múltiplo: entra como flujo devengado en el horizonte + VP del remanente legal post-mar-2030
(base/bull $195M; bear $80M). La planta de Greenville: capex neto excluido del FCF en base/bull porque se supone **VPN
= 0 (valuada al costo)**; en el bear se destruye el 75% de ~$300M invertidos. Ultralife entra en el EBITDA desde el 4T FY27
(ventas FY25 $191M; EV/EBITDA sinergias-ajustado 8,3x → EBITDA TTM ~$21M + sinergias $15-20M en 18 meses).
Punto de partida: deuda neta pack $539,3M + Ultralife $320M = $859,3M; 35,59M acciones. Distribuciones (igual en los
tres): dividendos ~$140M + recompras $550M (incl. los $40M de octubre ya hechos) = **$690M**.

**Normalización (serie homogénea ex-45X):** EBITDA proxy GAAP (op. income + D&A) ex-45X: FY19 $276M · FY20 $278M · FY21
$310M · FY22 $302M · FY23 ~$353M · FY24 $308M · FY25 $381M · FY26 $381M → **promedio ~$324M, récord $381M; márgenes 8,6-10,5%**.
En base ajustada (sin reestructuración): FY25 $404M, FY26 $443M, **TTM $483M (récord)**. Mid-cycle core: **~$460M** (entre
FY26 y TTM: el TTM tiene PPS/NIS con márgenes "excepcionales" según la CFO, e IMS en valle) **+ Ultralife ~$39M = ~$499M**.
Está ~8% POR ENCIMA del récord GAAP-proxy: lo gano con (a) $80M de costos recortados en FY26 + cierres Monterrey/Tijuana
(~$39M), (b) adquisiciones de defensa (Bren-Tronics), (c) mix data center/defensa. No hay más que eso: el resto del
crecimiento de los escenarios es expansión (bull) o crecimiento orgánico modesto (base).

**BASE (p=0,50)** — crecimiento orgánico ~3%/año (techo bajo del "mercado 3-5%" de la gerencia; consenso FY27 +2,7%),
recuperación lenta de IMS, margen core +35-40 pb/año (la gerencia promete +50-100 pb/año ex-45X):
| FY | Ventas | Margen core | EBITDA core | 45X | FCF core (ex-planta) | Distrib. | Deuda neta* | Acciones |
|----|--------|-------------|-------------|-----|----------------------|----------|-------------|----------|
| 2027E | $3.880M | 12,2% | $475M | $182M | $124M (2S) | $120M | $674M | 35,4M |
| 2028E | $4.155M | 12,6% | $524M | $180M | $271M | $191M | $414M | 34,9M |
| 2029E | $4.289M | 13,0% | $558M | $180M | $302M | $190M | $122M | 34,4M |
| 2030E | $4.426M | 13,3% | **$589M** | $169M | $337M | $189M | −$195M → **−$391M** con VP 45X remanente | 33,9M |
(*deuda neta con el 45X devengado tratado como caja; capex de Greenville $100M/$200M/$150M FY28-30 fuera, VPN=0.)
Puente FCF core FY28: EBITDA $524M − D&A $125M = EBIT $399M − intereses $58M − impuestos 22% $75M + D&A $125M − capex
$75M − capital de trabajo $25M − reestructuración $20M = $271M. FCF acumulado del escenario = core $1.034M + 45X devengado
$711M + VP 45X remanente $195M = **$1.940M**. Recompras: $510M futuros a ~$155 → 3,29M acciones; SBC +4,5%.
Salida **9,5x** → EV $5.596M + caja neta $391M = equity $5.986M / 33,9M = **~$176,6/acción** (+~$4,0 de dividendos).

**BULL (p=0,20)** — data center + litio (DataSafe Noir) ganan, IMS se recupera, margen core a 14,5% (en línea con el
marco de la gerencia), defensa (PPS + Ultralife) compone; re-rating parcial:
| FY | Ventas | Margen core | EBITDA core | FCF core |
|----|--------|-------------|-------------|----------|
| 2028E | $4.256M | 13,0% | $553M | $284M |
| 2029E | $4.499M | 13,8% | $621M | $341M |
| 2030E | $4.754M | 14,5% | **$689M** | $405M |
FCF acumulado $2.060M (core $1.154M + 45X $711M + VP $195M); recompras a ~$185 → 2,76M acciones; acciones 34,4M.
Salida **11x** → EV $7.579M + caja neta $511M = **~$235,0/acción** (+~$4,0 div).

**BEAR (p=0,30)** — la tesis FALLA: el litio desplaza al plomo en UPS de data center y ENS llega tarde, IMS no se
recupera, el precio/mix revierte, y el 45X se recorta a la mitad desde FY28 (reglas FEOC/"material assistance" o cambio
administrativo). **Anclado al piso real:** margen core terminal 10,0% ajustado ≈ los peores años efectivos (FY22/FY24:
9,0%/8,6% GAAP-proxy + ~1 pt de reestructuración que el ajustado excluye); ventas como en FY21/FY24 (−3% y luego plano):
| FY | Ventas | Margen core | EBITDA core | 45X | FCF core (incl. planta $100M/año) | Deuda neta caja |
|----|--------|-------------|-------------|-----|-------------------------------|-----------------|
| 2027E | $3.860M | 11,9% | $460M | $182M | $100M (2S) | $698M |
| 2028E | $3.915M | 11,0% | $431M | $90M | $127M | $672M |
| 2029E | $3.915M | 10,3% | $403M | $90M | $105M | $667M |
| 2030E | $3.957M | 10,0% | **$396M** | $85M | $119M | $652M (~1,4x) |
FCF acumulado del puente $1.053M (core ex-planta $751M − pérdida de valor de planta $225M + 45X $447M + VP remanente $80M);
recompras a ~$115 → 4,43M acciones; acciones 32,8M. UNA penalidad: valle de margen con múltiplo **8,5x** (no un
múltiplo de pánico: es el múltiplo core que el mercado efectivamente pagó en el mínimo de 52s, $122 el 25-nov-2026 → EV
core ~$4,15B / EBITDA core TTM de esa fecha $483M ≈ 8,6x; el 9,5x normal baja 1 punto por la pérdida estructural del
45X y del franquicia data center). EV $3.366M − deuda neta $496M = **~$87,6/acción** (+~$4,2 div). EV/ventas implícito
0,85x (≈ el piso de COVID-2020, no verificado fecha a fecha). Pérdida del bear **−31%**. No es quiebra: FCF positivo y
apalancamiento <1,5x.

**Reconciliación métrica obligatoria ↔ escenarios:** mid-cycle EBITDA core $499M × 9,5x = EV $4.741M + caja neta terminal
del base $391M → **~$151/acción (+$4 div = ~$155)** vs E[V] de escenarios **$165,6** → diferencia **+7%** (dentro de ±20%).
El base termina por encima del mid-cycle ($589M vs $499M) por crecimiento orgánico 3%/año + cierres de plantas + sinergias:
crecimiento, no re-normalización; consistente con la historia FY23-26 (op. ajustado ex-45X +25% en 3 años).

## 4bis. Retorno — LAS DOS métricas (+ sensibilidad)

- **E[V] (con dividendos) = 0,20·$239,0 + 0,50·$180,6 + 0,30·$91,8 = ~$165,6/acción** (sin dividendos $161,6). E[V]/precio
  1,24x → **CAGR del valor esperado ~7,0%/año** a 3,25 años.
- **Promedio ponderado de CAGR por escenario: ~5,6%/año** (bull +19,7%, base +9,9%, bear −10,8%). Pérdida permanente del
  bear: −31%.
- **Ambas quedan DEBAJO del hurdle core 12%** (y debajo del mínimo absoluto 8%).
- **Sensibilidad:** EBITDA bear $350M → E[V] ~$162, CAGR 6,3%; múltiplo base 11x → E[V] ~$179, CAGR 9,5%; bear a 9,5x (sin
  bajarle el múltiplo) → CAGR 7,7%; P(bear) 0,20 / P(base) 0,60 → CAGR 8,7%; 45X derogado desde FY28 en el base → CAGR
  ~4,7%. **Ninguna combinación razonable llega al 12%: hace falta un precio ≤ ~$115** (zona de compra).

## 5. Futuro / invertibilidad

Arquetipo: **cíclica industrial establecida**, autofinanciada, con un subsidio fiscal temporal grande. No depende de un hito
binario. La "inflexión" es la continuidad de la mejora de margen core (EnerGize) + la recuperación de IMS en FY28 ("señales
más consistentes de recuperación en el 4T y entrando a FY28", CFO) + que el litio propio (DataSafe Noir, Greenville) no
llegue tarde. Riesgo remanente: **escala/comercial** (sustitución por litio), no científico. **Supuesto crítico no
verificado:** que la franquicia de baterías de plomo para UPS de data center no se erosione por litio en el horizonte
y que el 45X se mantenga íntegro hasta 2029 (la empresa: "no anticipamos cambios mayores"). **Test de atraso** (todo sale
bien pero 2 años tarde: EBITDA core FY30 ≈ el de FY28 base, $524M): valor ~$156 → CAGR ~5,5%; sin estrés de liquidez.
**Dependencia de política pública:** ALTA — el 45X es ~25% del EBITDA ajustado TTM y ~37% del EPS ajustado TTM; el DOE
($150M) y los incentivos de Carolina del Sur (~$200M) condicionan la planta; obligado por ley hasta 2032 con phase-out
desde 2030, sujeto a guías del Tesoro sobre FEOC.

## 6. Riesgos / red flags

- **Dependencia del 45X** (alta): ~$180M/año, se extingue 2030-2032 por ley y está expuesto a reglas FEOC/"material
  assistance"; la empresa dejó de guiarlo por separado en el 2T FY27.
- **Calidad del FCF** (media): el FCF titular (pack $467,5M / yield 9,9%) incluye el 45X cobrado, el reembolso del IRS, los
  reembolsos de aranceles y ~$100M de float de factoring (RPA). FCF base ex-45X promedio FY23-26: $235M (~5% del market cap).
- **Asignación de capital** (media): recompró a ~$191 (2T) y ~$167 (oct) antes de la caída; pagó 166% de prima por
  Ultralife (~15x su EBITDA standalone, 8,3x con sinergias); objetivo de apalancamiento 2-3x.
- **Ejecución de litio** (media): re-escalado de Greenville, salida de Verkor ($13,5M de cargo), DataSafe Noir "no material".
- **Reestructuración recurrente** (baja-media): cargos $51M FY26, $57M TTM → el "ajustado" embellece.
- **Brecha informativa** (media): no puedo atribuir con evidencia la caída de −45% desde mayo a una causa única.
- **Datos/pack:** (1) la serie de op. income/EBITDA del pack mezcla años con y sin 45X → no es homogénea sin ajustar;
  (2) `fcf`/`fcf_yield` incluyen 45X, reembolsos y factoring; (3) el barrido de eventos omite el 8-K 1.01 de Ultralife
  (27-oct) y las SC TO-T/A (incluida la del 4-dic, posterior al último periódico), pero lista un 8-K de agosto anterior
  al último periódico; (4) `rpo`/`ev_rpo`/`backlog_coverage` no significan nada para un fabricante de ciclo corto;
  (5) `contract_liability` está vencido (may-2026); (6) la deuda neta del pack ($539M) difiere de la del crédito ($554,9M,
  incluye leasing y cartas de crédito); (7) acciones diluidas ~36,5M vs 35,59M básicas.
- Ningún contenido web leído contenía instrucciones; todo se trató como dato.

## 7. COMPROMISOS

- **Escenarios (FY2030 = año al 31-mar-2030, horizonte 3,25 años, EBITDA core ex-45X USD, EV/EBITDA):**
  - bull: **$689.000.000 × 11,0** · p=0,20 · FCF acumulado $2.060.000.000 (incluye 45X devengado y VP del remanente) ·
    distribuciones $690.000.000 (dividendos $140.000.000) · recompra 2.760.000 acciones · SBC +4,5% · sin emisión ni deuda
    nueva neta · ~$235,0/acción. **Fundamento de p:** tasa base `margin_expand_5y` (~20%): el bull exige expansión
    sostenida de margen core (+75 pb/año) a la vez que crecimiento 5,5% y re-rating a 11x; el horizonte más corto (3 años)
    lo facilita y la conjunción de condiciones lo dificulta → mantengo 0,20.
  - base: **$589.000.000 × 9,5** · p=0,50 · FCF acumulado $1.940.000.000 · distribuciones $690.000.000 (dividendos
    $140.000.000) · recompra 3.290.000 acciones · SBC +4,5% · ~$176,6/acción. **Fundamento de p:** juicio propio,
    confianza media: el base reproduce el consenso de corto plazo (EPS FY27 ~$13,2-13,6; FY28 ~$13,8, fuente débil) y queda
    por debajo del marco de la gerencia (crecimiento 4-8%, +50-100 pb/año), que es el camino de mayor continuidad con FY23-26.
  - bear: **$396.000.000 × 8,5** · p=0,30 · FCF acumulado $1.053.000.000 (incluye −$225M de valor destruido en la planta) ·
    distribuciones $690.000.000 (dividendos $140.000.000) · recompra 4.430.000 acciones · SBC +4,5% · ~$87,6/acción. **Fundamento
    de p:** frecuencia del modo de falla en la propia serie: el margen EBITDA ex-45X cayó en 4 de 7 años (FY20, FY22, FY24,
    FY26) y tocó el valle de 8,6-9,0% tres veces en 8 años (~40-50% de chance de un tramo bajista en 3 años); lo bajo a 0,30
    porque el bear exige además la pérdida ESTRUCTURAL (litio + recorte del 45X), no solo un ciclo.
- **Horizonte en el campo estructurado:** el horizonte real es 3,25 años (dic-2026 → mar-2030); el campo entero de años
  se carga como 3, por lo que un CAGR calculado a 3 años (~7,5%) sobreestima levemente el mío a 3,25 años (~7,0%).
- **Ajustes del balance de hoy (fuera del FCF):** pasivo tipo deuda — compra comprometida de Ultralife, EV ~$320.000.000,
  acuerdo del 27-oct-2026, a pagar con caja (10-Q 2T FY27, hechos posteriores; 8-K 27-oct-2026). Ninguno más (las recompras
  de oct-2026 van como distribución en el puente; la caja en subsidiarias extranjeras no la ajusto).
- **Falsador principal (DURO, vara económica, calibrado, NO disparado hoy):** "operating income GAAP (`operating_income_loss`)
  del FY2028 (12 meses al 31-mar-2028) < $400.000.000". Calibración: base FY28 ~$559M (core $399M + 45X $180M − reestructuración
  $20M), bull ~$590M, bear ~$366M; último FY real (FY26) $426M y TTM $515M → no dispara al nacer. Captura el quiebre
  ECONÓMICO (incluye costos, no solo ventas) y también un recorte del 45X. Fecha límite 2028-05-31. Consecuencia: RECORTE_50
  (el base queda descartado; el negocio sobrevive con FCF positivo).
  - secundario (BLANDO, compuesto temporal): beneficio IRC 45X reportado < $30M por trimestre en DOS trimestres consecutivos
    antes del 2029-03-31 (hoy $44-47M/trimestre) → el subsidio se está cayendo antes de lo que dice la ley.
  - secundario (BLANDO, compuesto): ventas orgánicas de NIS caen a/a dos trimestres seguidos Y la empresa atribuye la caída a
    sustitución por litio en data center (2027-12-31).
  - secundario (BLANDO, métrica no-XBRL): EBITDA ajustado − beneficio 45X (definición de la empresa) del FY2028 < $490M
    (base ~$554M en definición nueva, bear ~$461M, TTM ~$513M).
- **Clasificación: CORE** (cíclica establecida, autofinanciada, apalancamiento 0,8x, FCF positivo incluso en el bear). Hurdle 12%.
- **Arquetipo:** cíclica. Métrica obligatoria: **EV/EBITDA core (ex-45X) mid-cycle, rango 8,5-10,5x**; mid-cycle EBITDA core
  ~$499M (incl. Ultralife). Valor de mitad de ciclo HOY: **~$106 (8,5x sobre $470M) a ~$139 (10x sobre $520M)** por acción,
  sumando el VP del 45X (~$730M) y restando deuda neta + Ultralife ($859M), con 36,5M acciones diluidas.
- **Factores/drivers:** política industrial de EE.UU. (45X/FEOC/DOE) primario; capex de data centers de IA y ciclo de defensa
  secundarios; además ciclo de material handling, plomo, FX (EUR/PLN/CHF), tasas.
- **Variant perception:** sobre las ganancias de corto plazo NO difiero del consenso (mi base FY27-28 ≈ consenso). Difiero en
  la LECTURA del precio: el P/E forward ~10x y el precio objetivo promedio de analistas ($232, StockAnalysis, actualizado
  13-nov-2026) tratan el EPS con 45X como si fuera recurrente; ~37% de ese EPS es un crédito que la ley extingue en 2030-2032.
  Ex-45X, ENS cotiza a ~9,5x EBITDA core / ~16x P/E core — aproximadamente su múltiplo normal histórico, para un negocio que
  crece 3-5%. El −45% deshizo un re-rating de "AI power", no creó un margen de seguridad. Se resuelve con el EBITDA core
  ex-45X que la empresa reporta trimestralmente (FY28, may-2028) y con las guías del Tesoro sobre FEOC.
- **Checkpoint 12m:** ventas FY2028 (al 31-mar-2028) ~$4.155.000.000 (incluye Ultralife).
- **Convicción: 0,50** (datos primarios limpios y frescos; el múltiplo de salida y la durabilidad del 45X son juicio; la caída
  de −45% no tiene causa única verificada).
- **Zona esperada: RECORTE / no compra** (E[V] $165,6 → compra ≤ ~$115 al 12%; umbral de recorte ~$129 al 8% mínimo; precio
  $133,09 por encima de ambos). El retorno esperado (~7%) queda bajo el hurdle: el precio descuenta razonablemente el negocio
  core y el subsidio con vencimiento.
