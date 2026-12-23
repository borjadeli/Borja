# Auditoría tanda 4 — memos completos (D): USAR, LEU, MP, OKLO, WULF, ASPI, TE — 2026-12-23
> Memo del Turno 1 (PENSAR) de cada deep del goteo, tal cual quedó persistido. La ficha (números que ve el PM) sale del dossier del Turno 2 + el Verificador + el puente; ver el documento principal §2.


---

<!-- USAR: data/goteo/cola/USAR-fe50d2cf4d79/memo.md -->

# MEMO DE INVERSIÓN — USA RARE EARTH (USAR) · deep goteo-fiel · 2026-12-22

**Frescura:** 10-Q 3T26 (period 2026-09-30, accn 0001970622-26-000072, LEÍDO completo: notas 1-14 + MD&A + liquidez),
8-K/EX-99.1 3T26 (2026-11-09), 8-K + EX-99.2 + 424B5 del 2026-12-14 (emisión + plan de capital 2027, LEÍDOS), 8-K
2026-09-04 (cierre Serra Verde + deuda DFC), DEFM14A 2026-07-24 (proyecciones y fairness opinion de Moelis), 8-K/EX-99.1
2026-04-20 (guía de EBITDA de Serra Verde), Forms 4 del 2026-12-17. Precios de tierras raras: Benchmark (Q3-26, oct-26).
Data pack 2026-12-22. Evidencia central con <40 días: convicción NO se baja por frescura.

**Barrido de eventos materiales posteriores al 10-Q (cito o descarto CADA UNO):**
- **8-K 2026-12-14 (ítems 1.01/7.01/8.01) + 424B5 2026-12-14 — MATERIAL, va al balance.** Registered direct de
  **55.350.552 acciones a $5,42 (~$300M brutos, ~$285,2M netos)**, cierre esperado 15-dic. Mismo 8-K: **caja + restringida
  al 4-dic-2026 = $898M** (vs $1.163,6M al 30-sep → **se consumieron ~$265,6M en ~65 días**), pro forma ~$1.200M.
  **Plan de capital 2027 ≈ $650M** de capex dentro del perímetro USAR (Serra Verde aparte, con financiación propia). La
  emisión **dispara el full ratchet**: preferida Serie A y 2025 PIPE Warrants bajan de $7,00 a **$5,42**. Y la empresa
  **abandona en la práctica el paquete CHIPS** ($1,6B: DFA $277M + garantía de préstamo $1,3B): el plan 2027 se diseñó sin
  esos fondos y "la ejecución del plan no se alinea plenamente con los requisitos" de los acuerdos con el DoC; **el DoC
  indicó que no considera una enmienda** → riesgo de evento de default (hoy no se adeuda nada salvo comisiones inmateriales).
- **8-K 2026-11-09 (2.02) — resultados 3T26: citado abajo** (revenue $3,0M, pérdida operativa $141,4M, guía 4T26).
- **8-K 2026-08-10 (2.02) — resultados 2T26: DESCARTADO** como fuente de números (superado por el 10-Q 3T26).
- Posteriores al barrido del pack: **Forms 4 del 2026-12-17**: el director Michael Blitzer compró 600.000 acciones a
  $4,66 y el CFO 5.000 a $4,40 (16-dic) — señal de insiders, no cambia el puente. **13G de Jane Street (evento 14-dic)**:
  pasivo, descartado. **Form 144 (2-dic, $10K)**: inmaterial.

**Problemas de DATOS del pack (los corrijo acá; el PM debe saberlo):**
1. **Acciones rancias:** `shares_outstanding` 375,3M NO incluye las 55,35M de la emisión de dic → hoy hay **~430,7M** y
   el market cap real a $5,58 es **~$2.403M**, no $2.094M.
2. La suma XBRL "376.544.281" mete **1.224.351 acciones PREFERIDAS** como si fueran comunes; la preferida convierte en
   ~3,25M comunes a $5,42 → va en el inventario de instrumentos, no en el conteo.
3. **`long_term_debt` $667,8M incluye la REGALÍA perpetua de 5,25% ($362,2M) contabilizada como deuda** + el préstamo DFC
   ($305,6M a valor razonable; nominal $325M). Lo mantengo como deuda y por eso **mi EBITDA es ANTES de esa regalía**
   (si no, doble conteo). La CFEM brasileña (~2%) sí la resto como costo.
4. **`cash_runway_months` 151,6 es FALSO en la práctica:** usa el FCF del FY2025 (−$86M). El FCF TTM es **−$463M**
   (OCF TTM −$256,1M − capex TTM $206,9M) y entre el 30-sep y el 4-dic se fueron ~$265,6M. Con el plan 2027 la pista
   real es ~12-18 meses sin nueva financiación. `fcf` del pack (−$86,3M) también es el FY viejo.
5. `stockholders_equity` (−$17M, 2025-03-31) está rancio: al 30-sep-26 es $4.815M (inflado por la compra de Serra Verde).
6. `dilucion_12m_pct` 183,9% NO incluye la emisión de dic: con ella, 132,6M → 430,7M = **+225%**.
7. `recompras` $246,9M (2025-03-31) **probablemente son rescates del trust del SPAC** (Inflection Point II), no recompras
   (inferencia, no verificada).
8. Inconsistencia de la propia empresa: el **10-Q** dice OCF 9m **−$228,2M** e inversión −$375,6M; el **EX-99.1** del mismo
   trimestre dice OCF **−$219,0M** e inversión −$384,8M (~$9,2M reclasificados). Uso el 10-Q (coincide con el XBRL).

---

## 1. Negocio y posición

USAR es hoy un **rollup post-SPAC** (de-SPAC con Inflection Point II en mar-2025) que armó una cadena "mine-to-magnet"
fuera de China comprando activos: **Serra Verde / mina Pela Ema (Goiás, Brasil; comprada el 3-sep-26 por ~$2.574M:
$300M cash + 126,85M acciones a $17,85)**, **Less Common Metals** (metales/aleaciones, UK, nov-25), la planta de imanes
de **Stillwater** (600 tpa, primeras ventas en 3T26), el depósito **Round Top** (Texas, 100% tras comprar TMRC por 3,8M
acciones) y una participación pendiente del 13,6% en **Carester** (Francia, €40M).

**Dónde se captura el valor:** casi todo el valor económico del grupo está en **Serra Verde**, la única mina a escala
fuera de Asia que produce las cuatro tierras raras magnéticas, incluidas las pesadas **Dy y Tb** (arcilla iónica: no
requiere voladura ni molienda). Su producción de Fase 1 está vendida al **100% por 15 años, take-or-pay, a US SIIE LLC**
(SPV con $750M del Departamento de Guerra), con **pisos por kg de óxido: Tb $2.050, Dy $575, Nd $110, Pr $110** y
**70% del excedente** si el índice de mercado supera el piso. En MREC (carbonato mixto) el precio es piso menos un costo
fijo de separación × recuperación fija. El downstream (metales, imanes) captura poco: compite contra imanes chinos y
solo cobra premio por política (DFARS, origen no-chino). La ventaja es **geológica + contractual + política**, no de
costo industrial demostrado.

**Economía unitaria (lo que de verdad importa):** la guía de 4T26 da el valor de la canasta de Serra Verde
**después del costo de separación contratado**: **~$43/kg TREO a precios piso** y **~$97/kg TREO a precios de mercado**
(incluye la parte de USAR del excedente). La guía de abril-26 (EBITDA de Serra Verde de **$550-650M run-rate a fin de
2027**) suponía **100% venta como óxidos separados**, ~4.400 t TREO/año (tras sacar lantano) y una **canasta ilustrativa
de ~$190/kg (Argus, dic-25)**; vendiendo MREC la misma presentación daba **$300-400M**. Es decir: **la canasta de
mercado REAL del 4T26 (~$97/kg, MREC) es aproximadamente la mitad de la base de la guía**. Costos de Serra Verde:
no publicados; de las proyecciones de la propia gerencia en el DEFM14A (2028E revenue neto $955M / EBITDA $735M;
2030E $830M / $634M) se infiere un costo de caja de **~$200-220M/año** a escala (inferencia). Con 4.400 t × $97 =
$427M − CFEM ~$9M − costos ~$205M ≈ **~$210M de EBITDA run-rate de Serra Verde a precios de mercado del 4T26** (cálculo
propio, consistente con escalar la guía MREC $300-400M a la canasta actual).

**Respuesta de la oferta / contrafáctico:** el premio ex-China de las pesadas es extremo — Benchmark (oct-26): el
**Dy CIF Europa ~16,3x el precio China** (6,8x al cierre del 2T), promedio septiembre **$3.500/kg** vs China ~$215/kg
(MeltValue, dic-26) y vs el **piso del offtake $575**. Ese spread depende de (a) los **controles de exportación chinos**
(decisión política revisable), (b) las **restricciones DFARS** sobre la cadena imán desde el 1-ene-2027, y (c) que no
aparezca oferta no-china de pesadas (Lynas, Caremag/Carester H1-27, Energy Fuels, proyectos brasileños — capacidades
no verificadas en esta investigación). El 7-dic un reporte de Bloomberg sobre **waivers del Pentágono** para usar
minerales chinos tiró la acción −12% (prensa, IBTimes). Contrafáctico: si el spread se normaliza, Serra Verde vive de
los pisos (~$43/kg) y apenas cubre costos.

**Qué paga el mercado sobre normalizado (comparables):** en la fairness opinion (abril-26) Moelis usó TEV/EBITDA 2030E
de consenso: **Lynas 10,6x, MP Materials 12,8x, Energy Fuels 13,9x, USAR 3,6x**, y eligió **7,0-9,0x para Serra Verde**
(mina única, Brasil, con pisos). Comparable directo: **MP Materials** (mina→imán en EE.UU.; además demandó a USAR por
secretos comerciales en mayo-26). Los múltiplos son de un mercado caliente (abril) y sobre EBITDA 2030E.

**Reinversión:** el downstream es un sumidero de capital con retorno no demostrado (margen bruto 3T26 **−662%**). El
plan 2027 "por fases" y la redefinición de Blacksburg (de $1,2B y 6.400 tpa a dos fases de 3.200 tpa) reconocen que el
proyecto standalone de USAR (proyecciones DEFM14A: capex 2027E $2.074M) no era financiable.

## 2. Funding y calidad financiera (POR FLUJO + disponibilidad real)

**Todo el balance es equity emitido, no generación:**
- 9m26: **OCF −$228,2M** (incluye ~$79,5M de costos de adquisición en SG&A) + **capex y depósitos −$182,9M (XBRL) →
  FCF 9m ≈ −$411M**; TTM ≈ **−$463M**. Además $191,2M netos de caja para Serra Verde.
- Fuentes 9m26: **PIPE de $1.500M** (69,8M acciones, ene-26, ~$21,5/acción implícito), **16,1M acciones al DoC** (sin caja,
  condición del CHIPS), 10,1M de earn-out, 126,85M a vendedores de Serra Verde, 3,8M por TMRC. **Acciones: 148,1M
  (dic-25) → 375,1M (sep-26) → ~430,7M (dic-26).**
- **Quema post-cierre:** $1.163,6M (30-sep, incluye $72,7M restringidos en escrow de Blacksburg) → **$898M (4-dic)**:
  ~$265,6M en ~65 días (capex + pago de costos devengados de M&A + operación).
- **Fuentes REALMENTE disponibles hoy:** caja pro forma **~$1.110M sin restricción** ($1.090,9M − $265,6M + $285,2M;
  supongo que los $72,7M restringidos siguen en escrow) + **~$140M sin desembolsar del préstamo DFC** (tramo inicial
  $465M, $325M usados; atado a Serra Verde, SOFR+4%, 15 años, amortiza desde 2029: $22,6M en 2029, $15,8M en 2030).
  **NO disponibles:** el CHIPS ($277M DFA + $1.300M LGA, nunca desembolsado; la empresa lo excluyó y el DoC no enmienda;
  los hitos exigen levantar **$375M + $300M (cash de Serra Verde) de equity antes del 31-mar-2027 y $875M antes del
  31-dic-2027** — no se van a cumplir con $300M); no hay revolver (el exigido de $250M a jun-27 no existe); el shelf S-3
  ya se usó para esta emisión. Los $500M de deuda bancaria de US SIIE "no documentada, cerrada ni fondeada" son del SPV,
  no de USAR.
- **Caja atrapada:** la deuda DFC está garantizada con el 100% de Middlebury (Serra Verde) y sus activos; la empresa
  advierte sobre su capacidad de acceder a flujo dentro de la estructura por restricciones de financiamiento. El DFA
  además prohíbe recompras/dividendos 5 años y exige liquidez mínima (monto no publicado).
- **Covenants/estrés (capacidad TEÓRICA, no supervivencia garantizada):** caja $1.110M − stub dic ~$60M + DFC $140M −
  plan 2027 (~$650M capex USAR + ~$100M Stage 2 + quema operativa) ⇒ **caja ~$335M a fin de 2027** en mi base. En 2028
  el FCF todavía es negativo (−$169M base) ⇒ **emisión de ~$250M en 2028** (≈50M acciones a ~$5). Si el plan se atrasa
  2 años, la necesidad sube a ~$500-600M. Solvencia: la deuda de Serra Verde es sin recurso al holdco y casi no amortiza
  hasta 2029, así que el riesgo NO es quiebra corporativa sino **dilución forzada** (y, en el bear, perder Serra Verde
  frente a sus acreedores).

## 3. Valuación que exige el precio

- Precio **$5,58**; máx 52s **$32,80** (fecha no verificada) → **−83%**; mín 52s $4,37 (zona de la emisión a $5,42;
  insiders compraron a $4,40-4,66 el 16-dic).
- **Market cap real ~$2.403M** (430,7M acciones). Deuda $667,8M (DFC $305,6M + regalía $362,2M). Caja pro forma sin
  restricción ~$1.110M → **EV ≈ $1.960M**.
- Múltiplos: revenue TTM ≈ $16,2M → **EV/ventas ~121x** (el 1.017x del pack usa el FY25 rancio); EBITDA TTM ≈ −$246M
  (op. loss TTM −$250,6M + D&A $4,4M) → **EV/EBITDA y P/E no significativos**. NTM (mi base FY2027): ventas ~$365M,
  EBITDA ~−$30M. Sobre el EBITDA run-rate de Serra Verde a precios del 4T26 (~$210M) el EV es ~9x, pero ese EV todavía
  tiene que absorber ~$1.000M de quema del resto del grupo.
- **Explicación de la caída −83% (verificable en parte):** (1) **dilución masiva** (+225% de acciones en 12 meses; la
  compra de Serra Verde se pagó a $17,85/acción y esos 126,85M de acciones están registradas para reventa); (2) **3T26
  flojo** (revenue $3,0M vs ~$6,5M esperado según prensa; margen bruto −662%; SG&A con $68M de consultoría por M&A);
  (3) **cambio de CEO** (oct-26) y abandono del CHIPS; (4) **retroceso de precios ex-China de pesadas en dic** + reporte
  de waivers del Pentágono (−12% el 7-dic); (5) **emisión con descuento** (−14% el 15-dic). No pude fechar el máximo de
  $32,80 ni descomponer la caída fecha a fecha → **brecha informativa parcial** (la dirección de las causas es clara).
- **Qué descuenta el precio (reverse underwriting, con mi conteo base de 537,5M acciones y deuda neta terminal $316M):**
  para **0%/año a 5 años** el EV 2031 tiene que ser ~$3.316M ⇒ **EBITDA 2031 ≈ $474M a 7x** (≈$368M a 9x). Para el
  hurdle de especulativa (**20%**) ⇒ **EBITDA 2031 ≈ $1.111M a 7x** (≈$864M a 9x). La guía de la propia empresa para
  Serra Verde a canasta $190/kg óxidos es $550-650M; a la canasta de mercado actual (~$97 MREC) es ~$210M. **El precio
  exige que el premio ex-China de pesadas se sostenga cerca de los niveles de 2026 Y que el downstream gane plata.**

## 4. Escenarios — horizonte 5 años (FY2031), métrica EBITDA USD (antes de la regalía 5,25%), EV/EBITDA

Arquetipo pre-revenue / comercial temprana → horizonte 5 años (a 3 años el terminal cortaría antes de la madurez).
Supuestos comunes: volumen Serra Verde Fase 1 ~4.400 t TREO pagable/año a pleno (la empresa habla de 6.400 tpa TREO
"run rate" con lantano incluido; uso la base pagable de la propia guía); Fase 2 (duplicar ROM) **fuera** de los tres
escenarios (no financiada). Caja inicial = pack + ajustes (abajo). El FCF acumulado incluye el stub de dic-2026 (~−$60M).

**BASE (p=0,55)** — premio ex-China se comprime parcialmente (canasta neta $100-110/kg, parte vendida como óxidos vía
la planta de separación de 3.000 tpa), ramp con los atrasos típicos, downstream apenas cerca del equilibrio.
| FY | Ventas | EBITDA SV | EBITDA resto | EBITDA total | Capex | FCF | Emisión | Caja fin | Deuda (DFC+regalía) | Acciones |
|----|--------|-----------|--------------|--------------|-------|-----|---------|----------|------|----------|
| 2027 | $365M | $120M | −$150M | −$30M | $750M | −$855M | 0 | $335M (incl. DFC +$140M) | $808M | ~440M |
| 2028 | $550M | $226M | −$80M | $146M | $215M | −$169M | $250M (~50M acc.) | $416M | $808M | ~500M |
| 2029 | $617M | $260M | −$50M | $210M | $135M | −$25M | 0 | $368M | $785M | ~510M |
| 2030 | $675M | $280M | −$40M | $240M | $95M | +$40M | 0 | $392M | $770M | ~520M |
| 2031 | $724M | $295M | −$30M | **$265M** | $95M | +$60M | 0 | ~$432M | ~$750M | ~537M |
(FCF = EBITDA − capex − intereses DFC y pagos de regalía ~$45-65M − impuestos Brasil − capital de trabajo.)
FCF acumulado (con stub) **−$1.009M**; deuda neta terminal **$316M**. Salida **7,0x** (piso del rango Moelis para SVRE;
mina única en Brasil con contraparte única y call option de US SIIE a valor justo) → EV $1.855M − $316M + $17M de
warrants PIPE = equity $1.556M / **537,5M acciones** (431M + 50M emisión, +10,5% SBC/Carester, + preferida 3,25M +
warrants PIPE 3,11M) ⇒ **~$2,90/acción**.

**BULL (p=0,15)** — el spread ex-China de pesadas se sostiene (DFARS desde ene-27; controles chinos siguen), canasta neta
~$180/kg con óxidos propios + itrio, ramp a tiempo, Stillwater 2.400-3.600 tpa y LCM (samario/pesadas) rentables.
| FY | Ventas | EBITDA total | FCF |
|----|--------|--------------|-----|
| 2027 | $560M | $180M | −$700M |
| 2028 | $900M | $450M | +$150M |
| 2029 | $1.100M | $580M | +$240M |
| 2030 | $1.200M | $650M | +$270M |
| 2031 | $1.250M | **$700M** (SV ~$606M ≈ guía + resto ~$90M) | +$300M |
FCF acumulado (con stub) **+$200M**, sin emisión; deuda neta terminal **−$643M** (caja neta). Salida **9,0x** (techo
Moelis SVRE; debajo de Lynas 10,6x / MP 12,8x por concentración en una mina y una contraparte) → EV $6.300M + $643M +
ejercicio de warrants (DoC 17,6M × $17,17 = $302M; PIPE $17M) = equity $7.262M / **~500M acciones** (incluye 17,6M del
DoC, in-the-money) ⇒ **~$14,52/acción**. (EBITDA ≈ la guía de abril con canasta casi el doble de la actual: ES
expansión, no normalización.)

**BEAR (p=0,30)** — la tesis FALLA: el premio ex-China colapsa hacia los pisos del offtake (canasta ~$45/kg con
escalamiento) → Serra Verde apenas cubre costos; el downstream se recorta; la gerencia corta capex en 2027 a ~$450M.
Anclado a los PEORES años reales de Serra Verde: EBITDA **2025 −$16,5M** y **2024 −$169,4M**.
| FY | Ventas | EBITDA total | FCF |
|----|--------|--------------|-----|
| 2027 | $230M | −$100M | −$600M |
| 2028 | $240M | −$30M | −$120M |
| 2029 | $250M | $0 | −$50M |
| 2030 | $255M | $10M | −$40M |
| 2031 | $260M | **$15M** | −$30M |
FCF acumulado (con stub) **−$900M**, sin emisión (se achica); deuda neta terminal **$457M**. Salida 6,0x (USAR cotizaba
3,6x EBITDA 2030E en abril: no castigo dos veces — EBITDA de piso con múltiplo normal-bajo) → EV $90M. **En el puente
consolidado el equity da ≤0** (la deuda DFC + la regalía, ~$800M, superan el valor de Serra Verde). Pero esa deuda es
**sin recurso al holdco** (garantía: acciones y activos de Middlebury): el accionista pierde Serra Verde y conserva la
caja del holdco (~$250M de los ~$291M finales) + activos residuales (LCM/Stillwater/Round Top, ~$100M, juicio) − preferida
$11M ≈ $340M / ~465M acciones ⇒ **~$0,70/acción** (responsabilidad limitada). Pérdida permanente **−87%**. (Si se mira el
puente consolidado sin responsabilidad limitada, el bear es $0.)

**Probabilidades (fundamentadas):**
- **P(bull)=0,15 — ancla `mega_proc_minerales` (~15%)**: el bull exige que la planta de separación y el Stage 2 lleguen a
  tiempo/presupuesto (tasa base 15%) **y** que el spread ex-China se sostenga ~5 años (juicio ~50%) → conjunto ~8%; lo
  subo a 0,15 porque el Stage 1 se completó "on time and within budget" (declaración de la empresa) y porque el bull a
  2031 tolera atrasos parciales si el precio acompaña. No supera 2x la tasa base.
- **P(bear)=0,30 — juicio propio, confianza baja (sin cohorte empírica):** el modo de falla es político-comercial: el
  spread de Dy 16,3x China es extremo y depende de controles chinos revisables, DFARS y de oferta no-china que entra en
  2027 (Caremag H1-27). Evidencia que lo sostiene: la canasta de mercado del 4T26 ya es ~la mitad de la base de la guía;
  waivers del Pentágono (dic); retroceso de pesadas ex-China en dic (SMM, no leído completo). Dos caminos independientes
  (política y oferta) en 5 años justifican 30%, no 20%.
- **P(base)=0,55 — juicio propio**: residual; incorpora los atrasos/sobrecostos que la tasa base de `mega_proc_minerales`
  (85% NO llega a tiempo y presupuesto) hace el caso modal.

## 4bis. Retorno — las DOS métricas (+ sensibilidad)

- **E[V] = 0,15·$14,52 + 0,55·$2,90 + 0,30·$0,70 = ~$3,99/acción.** E[V]/precio **0,71x** → **CAGR del valor esperado
  ≈ −6,5%/año** a 5 años.
- **Promedio ponderado de los CAGR por escenario ≈ −13,8%/año** (bull +21,1%, base −12,3%, bear −34,0%).
- **Hurdle de especulativa 20%: ambas métricas MUY por debajo.** Pérdida permanente del bear −87% (o −100% en el puente
  consolidado). Distribución: 15% de chances de ~2,6x, 85% de perder 48-87%.
- **Sensibilidad:** base a 9x → E[V] ~$4,52 (−4,2%/año). Canasta base a $130/kg (la equivalente MREC de la guía) →
  E[V] ~$4,87 (−2,7%). P(bull) 0,25 / P(bear) 0,20 → E[V] ~$5,37 (−0,8%). Bull a 12,8x (MP) → E[V] ~$4,78 (−3,0%). Bear
  consolidado $0 → E[V] ~$3,78. **Ninguna combinación razonable se acerca al 20%**: haría falta E[V] ≈ $13,9.
- **Reconciliación métrica obligatoria ↔ escenarios:** la métrica del arquetipo pre-revenue es el **funding gap**: en la
  base, la quema acumulada hasta el equilibrio de caja (stub + 2027-2029 ≈ −$1.109M) consume prácticamente toda la
  liquidez disponible ($1.110M + $140M DFC) → con un piso de liquidez razonable el gap es **~$250M** (la emisión de 2028
  de la base), **~$600M** si hay 2 años de atraso. Probabilidad de éxito que implica el precio (bull vs. resto, sin
  descontar): **~0,28** para retorno 0% y **~0,49** para el mínimo IPS de 8%; mi probabilidad razonada es **0,10-0,15**.
  El precio implica MÁS éxito del que razono.

## 5. Futuro / invertibilidad

- **Primera inflexión de valor verificable (≤24m):** Serra Verde a **4.000 tpa TREO run-rate en 2T27** y **6.400 tpa a
  fin de 2027**, con la **canasta trimestral publicada** por la empresa ($/kg a mercado) como termómetro, y el **informe
  S-K 1300 de Serra Verde (1T27)** como primera validación de reservas por terceros. Impacto: el EBITDA de Serra Verde
  es ~todo el valor; cada $10/kg de canasta ≈ $44M de EBITDA anual.
- **Financiación del hito:** el ramp de Serra Verde tiene financiación propia (DFC); el plan 2027 de USAR está
  financiado con la caja actual. **Lo que NO está financiado es 2028 en adelante** (downstream, separación fase 2,
  Blacksburg, Round Top) y el CHIPS está prácticamente perdido.
- **Tracción:** 3 — offtake vinculante take-or-pay a 15 años con pisos, contraparte respaldada por el gobierno de EE.UU.
  (primeras ventas en nov-26). Ojo: la contraparte tiene $750M de equity del DoW pero la deuda bancaria de $500M no está
  cerrada.
- **Test de atraso ("todo sale bien pero 2 años más tarde"):** Serra Verde llega al run-rate en 2029 y el downstream
  rompe equilibrio en 2031-32 → ~2 años extra de quema del resto (~$100-150M/año) + capex comprometido → **necesidad
  adicional de ~$400-500M** de equity en 2028-29; a ~$5 son ~80-100M acciones (+17-20%) → el valor/acción del bull cae
  ~15-20% y el del base ~20%. No hay riesgo de quiebra del holdco (la deuda está en Serra Verde y amortiza poco hasta
  2030), pero sí dilución forzada y posible incumplimiento de covenants DFC en Middlebury si el ramp se atrasa.
- **Supuesto crítico que tumba la tesis:** que el **premio ex-China de Dy/Tb se sostenga** varios años (y que US SIIE
  siga fondeada para pagar). Sin eso, Serra Verde vive de pisos (~$43/kg) y no hay EBITDA que justifique el precio.
- **Dependencia de política pública:** alta y de doble filo — el offtake depende de un SPV del DoW (obligado, ya fondeado
  $750M) y de una compra forward del gobierno ≥$300M; el CHIPS (obligado por contrato) está en riesgo de default por
  decisión de la propia empresa; el premio depende de DFARS y de los controles chinos.

## 6. Riesgos / red flags

- **Dilución estructural:** +225% de acciones en 12 meses; emisiones a la baja con **full ratchet** (preferida Serie A y
  warrants PIPE re-preciados a $5,42); 126,85M acciones de vendedores de Serra Verde y 16,1M del DoC (lock-up hasta
  jun-27) registradas para reventa.
- **CHIPS / DoC:** posible evento de default; el DoC mantiene 16,1M acciones + warrant por 17,6M a $17,17 (10 años, con
  derecho de venta en caso de combinación de negocios).
- **Contraparte y estructura:** un solo cliente para Serra Verde; **call option de US SIIE** sobre Middlebury a valor
  justo ante ciertos eventos (incumplimiento de obligaciones fundamentales, suspensión ≥60 días, cambio de control);
  caja de Serra Verde atrapada por la deuda DFC.
- **Regulatorio Brasil:** avisos de infracción ambiental heredados (operar sin licencias, supresión de vegetación,
  efluentes); la empresa no provisiona nada.
- **Litigio:** MP Materials demanda a USAR por secretos comerciales (imanes), pide medida cautelar.
- **Ejecución/gobierno:** CEO nuevo (oct-26), integración de 4 adquisiciones, control interno sin cubrir Serra Verde
  (62% de los activos), ajuste de inventario en LCM, $79,5M de costos de M&A en 9 meses.
- **Contable:** $930,8M de "deferred arrangement costs" (acciones + warrant dados al DoC) en el activo — si el CHIPS se
  cae, se castigan (no caja). EBITDA reportado no existe; las proyecciones del DEFM14A son de gerencia y ya superadas
  (Blacksburg rediseñado).
- **Brechas informativas:** fecha del máximo de 52s; costos de caja reales de Serra Verde (inferidos); si los $72,7M
  restringidos siguen en escrow; precio de mercado ex-China de dic-26 (solo tengo China dic-26 y ex-China sep/oct-26).

## 7. COMPROMISOS

- **Escenarios (FY2031, horizonte 5 años, EBITDA USD antes de la regalía 5,25% — que está como deuda —, EV/EBITDA):**
  - **bull:** EBITDA $700.000.000 × 9,0 · p=0,15 · ancla tasa base `mega_proc_minerales` (15%): planta + Stage 2 a
    tiempo (15%) × spread ex-China sostenido (~50%, juicio) ≈ 8%, subido a 15% porque el Stage 1 se completó a tiempo y
    el bull tolera atrasos parciales si el precio acompaña · FCF acumulado +$200.000.000 · sin emisión · sin deuda nueva
    salvo el tramo DFC ya comprometido ($140M, ya dentro del FCF) · amortización DFC ~$58M · SBC+Carester 10,5% ·
    valor ~$14,52/acción.
  - **base:** EBITDA $265.000.000 × 7,0 · p=0,55 · juicio propio: residual que incorpora los atrasos/sobrecostos que la
    tasa base `mega_proc_minerales` (85% no llega a tiempo y presupuesto) vuelve modales · FCF acumulado
    −$1.009.000.000 · **emisión $250.000.000 / 50.000.000 acciones (2028, ~$5)** · deuda nueva $140.000.000 (DFC) ·
    deuda repagada ~$58.000.000 · SBC+Carester 10,5% · valor ~$2,90/acción · margen terminal ~37% sobre ventas ~$724M.
  - **bear:** EBITDA $15.000.000 × 6,0 · p=0,30 · juicio propio, confianza baja: el spread ex-China (Dy 16,3x China)
    depende de controles chinos revisables, DFARS y oferta nueva en 2027; la canasta de mercado del 4T26 ya es ~la mitad
    de la base de la guía y hubo waivers del Pentágono — dos caminos independientes de falla en 5 años · FCF acumulado
    −$900.000.000 · sin emisión (se achica) · deuda nueva $140.000.000 (DFC) · SBC 8% · valor **~$0,70/acción** por
    responsabilidad limitada (puente consolidado ≤ $0).
- **Ajustes del balance de hoy (fuera del FCF):**
  - **caja_no_disponible: $265.600.000** — caja del balance del pack (30-sep-2026) que ya no existe: consumida entre el
    30-sep y el 4-dic-2026 (de $1.163,6M a $898M de caja + restringida), fuente 8-K 2026-12-14.
  - **caja_adicional: $285.200.000 con 55.350.552 acciones** — neto de la emisión registered direct a $5,42 (cierre
    esperado 15-dic-2026, posterior al balance del pack), fuente 8-K/424B5 2026-12-14.
  - (La regalía de 5,25% ya está en la deuda del pack: no la vuelvo a sumar. Los $72,7M restringidos de Blacksburg no
    están en la caja del pack: no los agrego.)
- **Instrumentos:** preferida Serie A 12% (liq. $11,1M, convierte a $5,42 en ~3.250.250 acciones); 2025 PIPE Warrants
  (3.109.904 acciones a $5,42 tras el ratchet); warrant del DoC (17.600.584 acciones a $17,17, 10 años); préstamo DFC
  ($325M nominal, en la deuda XBRL).
- **Falsador principal (DURO, vara económica):** **revenue FY2027 < $250.000.000** (fecha límite 2028-03-31). Calibrado:
  mi base exige ~$365M y el bull ~$560M; el bear da ~$230M. Por debajo de $250M el premio ex-China y/o el ramp de
  Serra Verde ya no sostienen ni la base. Vara externa: la canasta de mercado que publica la empresa ($97/kg en 4T26)
  contra el piso del offtake ($43/kg) y el índice ex-China (Benchmark/Argus). No está disparado hoy (FY2027 no existe).
  - secundario (DURO): **caja < $250.000.000 al 2027-12-31** (base ~$335M) → señal de dilución forzada anticipada.
  - secundario (BLANDO, compuesto): canasta de mercado de Serra Verde publicada < $60/kg TREO **en dos trimestres
    consecutivos** antes del 2027-12-31 (el premio colapsa hacia el piso).
  - secundario (BLANDO, hito de tercero): Serra Verde no alcanza 4.000 tpa TREO run-rate al 2027-09-30 (objetivo 2T27).
- **Clasificación: ESPECULATIVA** — camino financiado solo hasta fin de 2027, dilución central, valor dependiente de un
  precio político; tracción 3 (offtake take-or-pay con pisos) pero sin caja propia. Hurdle 20%.
- **Arquetipo:** pre_revenue (comercial temprana). Métrica obligatoria: **funding gap** hasta el equilibrio de caja,
  rango **$250M-$600M** (base / atraso de 2 años). Probabilidad implícita en el precio 0,28-0,49; probabilidad razonada
  0,10-0,15 (no elegible a opcionalidad: el precio implica más éxito del razonado).
- **Factores/drivers:** precio_commodity (primario, 1,0: canasta Dy/Tb/NdPr ex-China), politica_industrial_us (0,5:
  offtake del DoW, DFARS, CHIPS), costo_de_capital (0,5: depende de emitir). Correlaciona con MP, UUUU (cuello tierras
  raras).
- **Variant perception:** el consenso de analistas sigue anclado a la guía (precio objetivo promedio ~$20 de 9 analistas,
  rango $9,50-$35; varios recortes recientes: Canaccord $32→$10, Northland $20→$9,50) y a los $550-650M de EBITDA de
  Serra Verde. El mercado ya castigó −83%, pero **incluso a $5,58 el precio exige ~$474M de EBITDA 2031 a 7x solo para
  empatar**, porque el camino hasta ahí consume ~$1.000M más de caja. Mi diferencia: (a) la canasta REAL del 4T26
  (~$97/kg MREC) es la mitad de la base de la guía (~$190/kg óxidos); (b) el downstream no tiene economía demostrada y
  su capex se financia con dilución; (c) el CHIPS se perdió. Lo resuelve: la canasta trimestral publicada y el revenue
  de 2027, el S-K 1300 de Serra Verde (1T27) y la decisión del DoC sobre el default (hito de equity al 31-mar-2027).
  Donde puedo estar equivocado: si DFARS + controles chinos sostienen Dy a ~$3.000/kg ex-China, el bull pesa más.
- **checkpoint 12m:** revenue FY2027 ~$365.000.000 (base), period_end 2027-12-31.
- **Convicción: 0,30** — evidencia fresca y primaria, pero el valor depende de un precio político sin cohorte y de
  costos de Serra Verde inferidos (no publicados).
- **Zona esperada: fuera de zona de compra** (precio $5,58 > E[V] $3,99; para el hurdle de 20% a 5 años el precio de
  compra sería ~$1,60).


---

<!-- LEU: data/goteo/cola/LEU-a63c2797661a/memo.md -->

# MEMO DE INVERSIÓN — CENTRUS ENERGY (LEU) · deep goteo-fiel (método doc 101) · 2026-12-23

**Frescura:** 10-Q 3T26 (period 2026-09-30, accn 0001628280-26-070557, LEÍDO completo en las notas de deuda,
warrants, patrimonio, contingencias, MD&A y liquidez), 8-K/EX-99.1 3T26 (2026-11-04), 8-K/EX-99.1+99.2 Investor Day
(2026-12-07), 8-K Westerman (2026-10-16), 424B5 de la emisión de septiembre (2026-09-11), 10-K FY2025 (términos de los
convertibles), 8-K del contrato DOE $900M (2026-07-01), 8-K Oklo (2026-11-12), 8-K de RSU de performance (2026-08-18).
Evidencia central de ≤50 días. Data pack 2026-12-23. Comparables: Urenco (resultados FY2025), Orano GB-II, historia del
propio American Centrifuge Project (ACP) de USEC.

**Barrido de eventos materiales posteriores al 10-Q (cito o descarto cada uno):**
- **8-K 2026-12-07 (7.01): Investor Day.** MATERIAL. Sube la guía 2026: revenue $500-550M (antes $450-500M) y "capital
  deployment" $500-650M (antes $350-500M); objetivo de **96 cascadas para 2033** (antes 2046, "13 años antes"); planta de
  Piketon con edificios existentes para ~3,5M SWU/año ("Current facility capable of holding 96 cascades"); Oak Ridge
  apunta a 250 centrífugas/mes ≈ 1M SWU/año de capacidad nueva por año; el **baseline de costo Clase 3 se espera para
  el 1T27** (todavía no hay presupuesto total publicado). Va a la tesis y al bear (más capex, sin costo total).
- **8-K 2026-11-24 (7.01): anuncio del Investor Day.** Sin contenido económico; descartado.
- **8-K 2026-11-12 (8.01): contratos definitivos con Oklo** (HALEU para hasta 5 Aurora, entregas desde 2029, con
  **prepagos** cuyo monto NO se publica). Material para la tracción (contraparte = startup respaldada por prepago de Meta,
  no utility IG). Entra como prepagos modestos en el puente.
- **8-K 2026-11-10 (5.02): nombramiento de Kevin Graney al directorio.** Gobierno; sin impacto económico. Descartado.
- **8-K 2026-11-04 (2.02): resultados 3T26** (es el release del 10-Q). Revenue $55,5M (−26% a/a), pérdida bruta −$10,6M,
  pérdida operativa −$29,7M; el net income GAAP +$31,6M viene de una ganancia NO caja de $46,4M por revaluar el pasivo de
  warrants. Va al funding y a la valuación.
- **8-K 2026-08-05 (2.02): resultados 2T26.** Anterior al último periódico; superado por el 10-Q 3T26. Descartado.
- No listados por el barrido pero leídos y relevantes: **S-3ASR del 2026-11-02** (nuevo shelf automático → capacidad de
  emitir sin tope práctico; riesgo de dilución) y **compra de Westerman (8-K 2026-10-16): $116,0M = $95,0M cash + $21,0M en
  acciones**, cerrada DESPUÉS del balance del 30-sep → ajuste de balance (abajo).

---

## 1. Negocio y posición

Centrus hoy son **cuatro cosas** de calidad muy distinta: (a) un **broker-dealer de SWU/LEU** (compra enriquecimiento a
TENEX —Rusia— y a Orano y lo revende a utilities con contratos multianuales; FY2025 segmento LEU revenue ~$346M, gross
profit $111,5M); (b) **Technical Solutions**, que operaba la cascada demo de HALEU para el DOE — ese contrato se terminó: el
presupuesto DOE FY2027 no lo financia y el DOE no piensa ejercer más opciones, así que los ~$0,8B de backlog de TS son
prácticamente letra muerta; (c) **Westerman** (fabricación de cilindros UF6 / recipientes a presión, comprada en oct-2026
por $116M; pronóstico de la empresa FY2030E revenue $270-280M con margen EBITDA 9,75-10%, declaracion_empresa); y (d) la
**opción grande: reconstruir el enriquecimiento estadounidense en Piketon** con su centrífuga AC-100M (TRL-9: cascada de
16 máquinas operando desde 2023), fábrica de centrífugas en Oak Ridge (primera máquina despachada oct-2026) y licencia NRC
para LEU y HALEU (único licenciado para HALEU en EE.UU.).

**Captura de valor.** El cuello real del ciclo de combustible occidental es el **enriquecimiento**: Rusia tiene ~43% de la
capacidad mundial y EE.UU. prohibió su LEU (waivers solo hasta el 1-1-2028). Los dueños del cuello hoy son Urenco
(~27% global, planta en New Mexico) y Orano; Centrus es el único con tecnología estadounidense "unobligated" (apta para usos
de seguridad nacional) → tiene un nicho que Urenco/Orano NO pueden servir (tritio, naval, HALEU militar) y un "home court"
político. Contrafáctico: si Centrus no existiera, la demanda comercial de LEU la cubren Urenco USA (+700K SWU a 2027 y
+2,1M SWU anunciados para 2032) y Orano (Project IKE en Oak Ridge, ~$5B, con otra task order de $900M del DOE); el nicho
"unobligated" y HALEU sí quedan sin oferta. **La ventaja es regulatoria/estratégica (licencia + tecnología propia + sitio),
NO de costo**: Centrus no demostró costo competitivo a escala y su historia es la contraria (ver Bear).

**Qué paga el mercado sobre normalizado.** El negocio de hoy (broker) es un margen de trading sobre contratos ajenos que
**se corta**: "Through 2027, well over one-half of the LEU that we expect to deliver to customers was sourced under the
TENEX Supply Contract" (10-Q) y el contrato TENEX vence el 31-12-2027 (Orano el 31-12-2030). Serie histórica del pack:
revenue promedio 8a $307M, récord $449M (FY2025); EBITDA proxy promedio $36M, récord $77M (FY2021), piso −$85M (FY2018, GM
−9%, op −$92M). **Nada de esa serie sirve para normalizar el negocio futuro**: el EBITDA terminal de cualquier escenario
alcista es EXPANSIÓN (un negocio nuevo de enriquecimiento propio), no normalización — lo marco como tal.

**Reinversión.** Recorrido enorme (hasta 96 cascadas ≈ 3,5M SWU/año en edificios existentes; tierra para ~14M SWU) pero a
un retorno incremental **no demostrado**: la empresa NO publicó costo total ni costo por SWU (el baseline Clase 3 llega
1T27). Mi ancla de costo: el propio ACP de USEC estimó **$3,5B para 3,8M SWU/año (2009)** ≈ $920/SWU-año en dólares de
2009 (~$1.400 en dólares de hoy, inferencia por inflación), subió desde $1,7B → $2,3B → $3,5B, el DOE le negó el préstamo
garantizado en 2009 y la empresa quebró ("the Company emerged from bankruptcy, September 30, 2014", 10-Q). Comparable
brownfield de un incumbente: Orano GB-II +2,5M SWU por €1,7B (USD 1,9B) ≈ $760/SWU-año (WNN). Economía unitaria de un
enriquecedor maduro: Urenco FY2025 revenue €2.096,2M, EBITDA €804,2M → margen ~38% (cálculo mío; incluye contratos viejos a
precios bajos: los utilities de EE.UU. pagaron en promedio ~$109/SWU en 2025 según EIA vía agregador, mientras el spot/LT
está hoy en ~$180-210 según el gráfico del Investor Day — lectura de gráfico, vigencia no comprobada).

**Diferencial empresa vs sector.** La tesis depende ~80% de que la EMPRESA ejecute una construcción industrial a costo y
plazo (el sector —déficit occidental de 10-12M SWU/año según la empresa— es el viento de cola, pero Urenco y Orano también
lo capturan). Comparable directo: **Urenco** (privado) y **Orano** (estatal); en EE.UU. cotizado no hay par limpio
(ASPI —mismo cuello— es pre-revenue de láser/isótopos; Cameco/BWXT son vecinos de cadena, no enriquecedores).

## 2. Funding y calidad financiera (POR FLUJO + disponibilidad real)

**El "net cash" está financiado con emisiones, no con operación:**
- **9M26: OCF −$11,1M; capex −$226,4M → FCF 9M = −$237,5M.** TTM (pack): OCF −$59,5M, capex $236,0M → **FCF TTM ≈ −$295,5M**.
  El pack dice "fcf = +$31,3M / runway None: no quema caja" — eso es FY2025 rancio; **HOY QUEMA**. El OCF 9M además está
  inflado por working capital de broker (inventarios +$106,9M) y deprimido por "inventories owed" (−$138,7M): ruido de
  timing, no generación.
- **La caja subió por emisiones:** "cash of $493.8 million was provided from the net proceeds related to the sale of Class A
  Common Stock, pre-funded warrants, and common warrants" (sept-2026, a $199,64 por unidad con la acción a $181,49) + ATM
  $54,2M en el 2T26. En 2025: convertible 0% de $805M + ATM $140M. Caja 30-sep: **$2.236,1M** (no restringida).
- **Las "ganancias" de hoy son intereses sobre esa caja:** investment income 9M26 $50,2M vs pérdida operativa −$18,5M; el
  GAAP 3T (+$31,6M) es la revaluación del pasivo de warrants (+$46,4M). Ese ingreso financiero se evapora a medida que la
  caja se gasta en el buildout.
- **Deuda:** convertibles **2,25% 2030 $402,5M** (conversión $97,50; 10,2564 acc/$1.000 → 4,13M acciones) y **0% 2032
  $805,0M** (conversión $229,62; 4,3551 acc/$1.000 → 3,51M acciones). **Principal a liquidar en EFECTIVO**; solo el exceso
  sobre el precio de conversión va en acciones/cash ("the principal amount ... must be settled in cash"). **Sin capped
  call** (no aparece en 10-K ni 10-Q). Sin amortizaciones antes del vencimiento, sin covenants de mantenimiento conocidos
  (son notas senior no garantizadas; no verifiqué cada cláusula del indenture). Deuda en libros $1.178,8M vs principal
  $1.207,5M.
- **Warrants de sept-2026:** 2.005.513 **pre-funded a $0,10** (económicamente acciones: ya están en el EPS básico) + 6.992.382
  **comunes** en 4 series: A $226,8625 (vence 2028), B $272,2350 (2029), C $317,6075 (2030), D $362,9800 (2031). La empresa
  vende esto como "$2B de capital en línea de vista"; **a $77,36 todas están 2,9-4,7x fuera del dinero → NO es financiación
  disponible.** El pasivo de warrants ($220,4M Level 3) NO es deuda (se liquida en acciones; es un derivado contable).
- **Fuentes REALMENTE disponibles:** caja $2.236,1M − $95,0M pagados por Westerman el 16-oct = **~$2.141M**; **DOE task order
  $900M** (contrato firmado 1-jul-2026, pagos por hitos, tratados como menor capex; primer hito alcanzado en 4T26 según la
  empresa) — comprometido pero CONDICIONADO a hitos; prepagos de clientes (Oklo, montos no publicados); shelf. **No hay
  revolver.** Los warrants no cuentan. Uso comprometido: **$402,5M en efectivo en nov-2030** (convertible 2,25%, a $77 no
  convierte) y **$805M en ago-2032**.
- **Test de atraso cuantificado (todo sale bien pero 2 años tarde):** primera producción 2031 en vez de 2029. Con capex
  ~$550M/año, DOE ~$170M/año y un operativo + intereses ~+$60M/año que cae a ~0 al gastarse la caja, la quema neta es
  ~$320M/año: $2.141M − ~$1.300M (2027-2030) − $402,5M (repago 2030) ≈ **~$440M a fin de 2030, sin producción**, y el muro de
  $805M llega en ago-2032 con la planta recién arrancando. Capacidad TEÓRICA: aguanta hasta 2030 sin emitir, pero el atraso
  convierte la estructura en **emisión forzada a precios deprimidos o refinanciación cara** justo antes de ganar plata. No es
  quiebra inmediata (no hay covenants ni vencimientos antes de 2030); es dilución.

## 3. Valuación que exige el precio

- Precio **$77,36**; máx 52s $345,6 → **−77,6%**; mín 52s $66,59. TIKR: "down 67% in 2026 and sit 77% below their January high".
- **Conteo económico de acciones: 22,62M** = Clase A 19.899.250 + Clase B 719.200 (pack: 20.618.450) **+ 2.005.513
  pre-funded** que el pack omite. Market cap económico **~$1.750M** (pack $1.595M).
- **EV corregido ≈ $888M** = $1.750M + deuda principal $1.207,5M + OPEB/pensiones $71,0M − caja pro-forma $2.141M (pack:
  $538M; omite pre-funded, el cash de Westerman, el principal y el OPEB). Caja neta económica (ajustada) **$862,6M ≈
  $38/acción**: el mercado paga ~$39/acción por encima de la caja neta por el broker que se apaga, Westerman y la opción del
  buildout.
- Múltiplos: revenue TTM $454,5M → **EV/ventas TTM ~1,95x**; NTM (consenso 2026 $524M / mi 2027 $560M) ~1,6-1,7x. EBITDA
  TTM (op income −$5,7M + D&A $9,8M) ≈ $4M → **EV/EBITDA TTM no significativo (~220x)**; ajustado por SBC/growth costs
  (~$58M, no-GAAP de la empresa) ~15x; EV/EBITDA NTM 2027 (mi base, sin intereses) ~$15M → ~59x. **P/E TTM GAAP ~23x** (NI
  TTM $76,2M), pero sin la ganancia de warrants (−$46,4M) ~59x, y casi todo el resultado es interés sobre la caja.
- **Qué exige el precio (puente a 5 años, FY2031):** para **empatar** ($77 a fin de 2031, con ~27,5M acciones y la caja neta
  consumida por el capex del base) hace falta un EV terminal ~$2,8B → a 17x efectivo, **EBITDA NTM ~$165M ≈ ~40 cascadas
  instaladas a fin de 2031 con margen de base** (el plan acelerado de la empresa dice 50; mi base 26). Para rendir el hurdle
  15% (valor 2031 ~$156) haría falta más que mi bull. Implícitamente el precio asigna **~34% de probabilidad al bull**
  (cálculo: P·$152 + (1−P)·$33,5 = $77,36), contra una tasa base de megaproyectos en tiempo y presupuesto de ~8%.
- **Explicación de la caída >30%** (enero → hoy): (1) 11-feb resultados 4T25 por debajo del consenso (−19,3% en el día,
  Fool); (2) desarme sectorial de los nombres nucleares especulativos; (3) emisión de $500M con warrants en septiembre
  (acción $181,49 el día previo) — dilución ~11% + overhang; (4) 3T26 débil (revenue −26%, pérdida ajustada) y fin del
  financiamiento DOE de la cascada HALEU; (5) nuevo shelf automático (2-nov); (6) Investor Day del 7-dic: más capex sin costo
  total, −10,7% a −12% en el día; recortes de targets (BofA $147→$100, UBS $120→$80, Northland $270→$130). **Brecha:** no
  reconstruí la secuencia completa enero ($345,6) → septiembre ($181) con precios fecha a fecha; parte de la caída desde el
  máximo de enero es compresión de un múltiplo especulativo (P/S forward pico 16,8x en oct-2025 vs 2,6x hoy, TIKR) —
  interpretación, no probada.

## 4. Escenarios — puente por año × escenario (horizonte 5 años = fin FY2031; métrica = EBITDA NTM a la salida)

**Elección de horizonte y métrica.** Arquetipo infra en construcción: a 3 años (2029) la planta recién arranca y el valor
sería solo caja; uso **5 años (fin de 2031)**, el mismo para los tres. Métrica terminal: **EBITDA NTM a la salida (FY2032
implícito por la capacidad instalada a fin de 2031)**, EV/EBITDA, misma definición en los tres. Como a fin de 2031 la
rampa está a mitad de camino, el múltiplo EFECTIVO incluye la obra en curso: base = 11x sobre la capacidad instalada +
obra en curso al 80% de su costo + fábrica al 50% → **17x efectivo**; bull = 14x + obra en curso al 120% (crea valor) →
**17x**; bear = **7x** sobre Westerman (lo único con EBITDA positivo; el enrichment residual ≈ cubre el corporativo).
Comparables: Cameco ~16x EV/EBITDA 2027 y BWXT ~25x (agregadores, nov-sep 2026, vigencia no comprobada); infraestructura
contratada madura 10-12x. **Supuestos comunes:** 36.500 SWU/año por cascada (3,5M SWU / 96, Investor Day); broker:
TENEX hasta 2027, Orano hasta 2030; Westerman según pronóstico de la empresa; corporativo + I+D no capitalizable ~$55M/año +
growth costs $35M (2027) y $20M (2028); interés sobre caja 4%; sin impuestos en efectivo (NOLs + plan 382); repago en
efectivo de los $402,5M de 2030; caja pro-forma inicial $2.141M; 4T26: capex remanente ~$200M (guía $500-650M menos lo
ejecutado y Westerman), operativo +$30M. Valores en USD millones salvo indicación.

**BASE (p=0,50)** — la planta arranca a fines de 2029 (≈1 año de atraso vs el plan acelerado, más rápido que el plan viejo
de 2046); **26 cascadas instaladas a fin de 2031** (0,95M SWU); precio realizado $210/SWU, costo caja $85/SWU (margen 60%,
por encima del 38% de Urenco por precios nuevos); capex all-in **$1.800/SWU-año** (estimación 2009 del ACP llevada a hoy +
~25% de sobrecosto); broker cae tras TENEX.

| FY | Cascadas fin año | Revenue | EBITDA operativo | Interés neto | Capex | DOE + prepagos | FCF | Caja fin | Deuda |
|----|------|---------|------|------|------|------|------|------|------|
| 4T26 | 0 | — | — | — | 200 | — | −170 | 1.971 | 1.207,5 |
| 2027 | 0 | 560 | 15 | +70 | 550 | 200 | −265 | 1.706 | 1.207,5 |
| 2028 | 0 | 400 | −16 | +71 | 600 | 200 | −345 | 1.661 (+$300M equity a $70) | 1.207,5 |
| 2029 | 1 | 424 | 9 | +51 | 600 | 200 | −340 | 1.521 (+$200M deuda) | 1.407,5 |
| 2030 | 8 | 474 | 25 | +38 | 550 | 250 | −237 | 882 (−$402,5M repago) | 1.005 |
| 2031 | 26 | 480 | 59 | +21 | 500 | 250 | −170 | 712 | 1.005 |

FCF acumulado (4T26-2031) **−$1.527M**; emisión **$300M / 4,29M acciones**; deuda nueva $200M; repago $402,5M; SBC 3%.
Deuda neta terminal ~$293M (+ OPEB). EBITDA NTM salida **$103.000.000** (0,95M SWU × $125 + Westerman $29M + otros $10M −
corporativo $55M) × 17 = EV $1.745M → equity $1.381M / 27,5M acciones → **~$50,2/acción**.

**BULL (p=0,15)** — el plan acelerado de la empresa se cumple: 8 / 26 / **50 cascadas** a fin de 2029/2030/2031 (1,82M
SWU), precio $240/SWU (prima HALEU), costo $75, capex **$1.400/SWU** (= estimación del ACP en dólares de hoy, con los ahorros
que promete la empresa), prepagos $400M.

| FY | Cascadas fin año | Revenue | EBITDA operativo | Interés neto | Capex | DOE + prepagos | FCF | Caja fin |
|----|------|---------|------|------|------|------|------|------|
| 2027 | 0 | 560 | 17 | +70 | 650 | 230 | −333 | 1.638 |
| 2028 | 0 | 400 | −14 | +57 | 800 | 230 | −528 | 1.110 |
| 2029 | 8 | 455 | 33 | +32 | 800 | 280 | −455 | 1.455 (+$500M deuda, +$300M equity a $150) |
| 2030 | 26 | 589 | 110 | +14 | 750 | 280 | −346 | 707 (−$402,5M) |
| 2031 | 50 | 683 | 213 | −7 | 668 | 280 | −181 | 525 |

FCF acumulado **−$2.013M**; emisión $300M / 2,0M acciones; deuda nueva $500M; SBC 2,5%. EBITDA NTM salida
**$288.000.000** (1,82M SWU × $165 + Westerman $32M + $10M − $55M) × 17 = EV $4.898M → equity ~$4.048M. A ese valor el
convertible 2,25% (venció en 2030 por encima de $97,50) entrega el exceso en acciones (~1,5M) → **~$152/acción**. El 0%
2032 ($229,62) y todos los warrants comunes quedan fuera del dinero.

**BEAR (p=0,35)** — **la tesis FALLA (no "se demora")**: Clase 3 / ejecución muestran sobrecosto (capex efectivo
$2.500/SWU), atrasos de 2+ años y el precio SWU cae a $160 (vuelve oferta rusa vía acuerdo político o la oleada
Urenco+Orano+IKE llena el déficit); la empresa gasta ~$1,45B en 2027-2031 y frena con **6 cascadas** (0,22M SWU, margen
$50/SWU subescala); broker se corta antes (TENEX 2027, Orano reducido). Anclado al piso real: FY2018 GM −9% / op −$92M.

| FY | Cascadas fin año | Revenue | EBITDA operativo | Interés neto | Capex | DOE + prepagos | FCF | Caja fin |
|----|------|---------|------|------|------|------|------|------|
| 2027 | 0 | 478 | −8 | +70 | 500 | 170 | −268 | 1.703 |
| 2028 | 0 | 315 | −40 | +59 | 450 | 170 | −261 | 1.441 |
| 2029 | 0 | 332 | −18 | +49 | 250 | 120 | −100 | 1.342 |
| 2030 | 1 | 352 | −15 | +45 | 150 | 120 | 0 | 939 (−$402,5M) |
| 2031 | 6 | 286 | −28 | +38 | 100 | 120 | +30 | 968 |

FCF acumulado **−$770M**; sin emisión (no la necesita para sobrevivir hasta 2031; el 0% de $805M se paga con la caja
remanente en 2032); SBC 4%. Valor de salida: **EBITDA $20.000.000 (Westerman) × 7x = $140M** (≈ lo que se pagó por
Westerman) → equity ~$233M / 23,4M acciones → **~$9,9/acción (−87%)**. UNA sola penalidad: el bear castiga la economía
del buildout (capital gastado que no rinde), no además un múltiplo de liquidación sobre un EBITDA de valle. Cruce con la
peor valuación real: un market cap de ~$230M está por debajo de la caja neta de HOY ($862,6M) porque es el estado DESPUÉS de
quemar $770M — coherente con un "cash box" que gastó su caja; no verifiqué el market cap mínimo histórico de LEU
(2014-2020, fue muy inferior a $230M; dato no verificado).

**Probabilidades — fundamento:**
- **Bull 15%** — tasa base `mega_ontime_onbudget` (~8%, Flyvbjerg); la de `mega_nuclear` (~5%) es más dura pero aplica a
  reactores, no a cascadas modulares. Traslado: el bull exige el plan acelerado EN FECHA + capex en la estimación original
  + precio alto a la vez. Lo subo a 15% (<2x la tasa base) porque es brownfield (edificios y licencia existentes),
  máquina TRL-9, cadena de suministro ya contratada y el DOE cubre ~$900M. Confianza baja.
- **Base 50%** — juicio propio, confianza baja/media: es "la planta arranca con ~1 año de atraso y sobrecosto moderado",
  el modo más frecuente en megaproyectos (la mayoría se atrasa/encarece sin morir) y coincide con el historial reciente de la
  empresa cumpliendo hitos de corto plazo (primera centrífuga, contratos críticos, paquete CfC antes de lo previsto).
- **Bear 35%** — ancla: complemento de `mega_ontime_onbudget` (~92% se atrasa o encarece) recortado a la falla SEVERA, más
  la tasa propia del nombre: **este mismo proyecto (ACP) ya falló una vez** (costo $1,7B → $3,5B, préstamo DOE negado en
  2009, quiebra 2014). Sumo riesgo político (lease de Piketon vence 1-oct-2027 y la extensión de largo plazo no está firmada
  a 8 días del objetivo del 31-dic-2026; HALEU sin presupuesto DOE FY27). Juicio con ancla, confianza media.

**Reconciliación métrica obligatoria ↔ escenarios.** Métrica del arquetipo infra: cobertura del EV por contratos. Valor
"contratado + caja": RPO firme $0,8B × margen bruto 26% = $209M (pack) + caja neta económica $862,6M = $1.072M / 22,62M =
**~$47,4/acción**. E[V] de escenarios **$51,4** → diferencia **+8%** (dentro de ±20%): los escenarios no son más optimistas
que el valor contratado + caja; el bull es la única fuente de upside.

## 4bis. Retorno — LAS DOS métricas (+ sensibilidad)

- **E[V] = 0,15·$152,1 + 0,50·$50,2 + 0,35·$9,9 = ~$51,4/acción.** E[V]/precio 0,66x → **CAGR del valor esperado ~−7,9%/año**
  a 5 años.
- **Promedio ponderado de CAGR por escenario: ~−13,7%/año** (bull +14,5%, base −8,2%, bear −33,7%).
- **Ambas muy por debajo del hurdle 15% (satélite).** Pérdida permanente del bear: **−87%**. Hasta el bull rinde apenas el
  hurdle: el precio ya descuenta buena parte del plan acelerado.
- **Sensibilidad:** (a) capex base $1.400/SWU en vez de $1.800 → V_base ~$69, E[V] ~$61 (−4,6%/a); (b) margen base $150/SWU
  en vez de $125 → V_base ~$65, E[V] ~$58 (−5,5%/a); (a)+(b) → E[V] ~$69 (−2,2%/a); (c) broker sostiene ~$220M/año de
  revenue hasta 2030 (lo que parece asumir el consenso) → V_base +~$2-5; (d) P(bull) 25% tomada del bear → E[V] ~$67,7
  (−2,6%/a). **Ninguna combinación razonable lleva el E[V] al precio, y menos al hurdle**: el precio exige ~34% de bull.

## 5. Futuro / invertibilidad

- **Riesgo remanente: ingeniería/escala** (la máquina funciona —TRL-9— pero falta probar manufactura en serie, construcción
  e instalación a costo). **Primera inflexión verificable (≤24m):** el **baseline de costo Clase 3 (1T27)** + la **extensión de
  largo plazo del lease de Piketon** + "Cascade 1 manufacturing complete" (4T27). La inflexión de VALOR (enriquecimiento de
  la primera cascada nueva) es 2029 (~36 meses), fuera de la ventana de 24m.
- **Financiación al hito:** la caja ($2,14B) + DOE ($900M por hitos) cubren holgado la primera cascada (2029); NO cubren el
  plan completo de 96 cascadas (mi base necesita +$500M externos a 2031 y el muro de $805M en 2032; el bull +$800M).
- **Validación de terceros:** DOE task order $900M (contrato firmado), backlog contingente $5,4B ($5,1B en contratos
  definitivos, condicionados a hitos operativos), Oklo con prepagos (startup), NNSA carta de intención (seguridad nacional).
  **Tracción 2/4**: contratos vinculantes con condiciones precedentes.
- **Dependencia de política pública: ALTA** — lease del DOE sobre Piketon (vence 1-oct-2027), task order DOE por hitos,
  prohibición de LEU ruso (sin ella el déficit que justifica la planta se reduce), presupuesto HALEU. Obligado (contrato DOE)
  > anunciado (lease "trabajará diligentemente").
- **Incentivos:** RSU extraordinarias que vesten SOLO con "enrichment from a first cascade" (CEO $5M) con un rango de costo —
  alinea con el hito, pero premia velocidad; directorio con reclasificación de RSU por retenciones fiscales más allá de lo
  legal ($17,2M de SG&A en el 2T26): bandera menor de gobierno.
- **Supuesto crítico no verificado:** el **capex por SWU** (y su contracara, el margen por SWU). Con $1.800/SWU y $125/SWU de
  EBITDA, la planta rinde ~7% caja antes de impuestos sobre el capital — por debajo del costo de capital: crecer destruye
  valor. Con $1.400 y $165, crea valor. La empresa todavía no publicó el número.
- **Test de atraso:** ver §2 — 2 años de atraso = producción 2031 con la caja ~agotada a fin de 2030 y el muro de $805M en
  2032 → emisión forzada a precios bajos; el valor por acción converge al bear-base.

## 6. Riesgos / red flags

- **Ejecución/costo del buildout** (el riesgo dominante; historia propia de fracaso del ACP; sin presupuesto total publicado;
  la guía de capital 2026 subió de $350-500M a $500-650M en un mes).
- **Lease de Piketon:** vence 1-oct-2027; la extensión de largo plazo era objetivo al 31-dic-2026 y no hay 8-K que la anuncie
  al 23-dic; sin ella, "impair or expense all or a portion of the capitalized improvements" (cargo no caja) y peligra el plan.
- **Precipicio del broker:** TENEX (>50% de las entregas hasta 2027) termina en 2027; waivers terminan 1-1-2028.
- **Dilución:** S-3ASR nuevo + $554,5M remanentes en el shelf viejo; emisión de sept-2026 con warrants; el management habló
  explícitamente de "a lot of concern ... around dilution".
- **Precio del SWU:** un acuerdo de paz que normalice el flujo ruso, o la oleada Urenco (+2,8M SWU) + Orano (+2,5M GB-II +
  IKE), puede bajar el precio justo cuando Centrus empieza a producir.
- **Calidad de resultados:** el GAAP está dominado por intereses sobre la caja y por revaluaciones de warrants; el negocio
  operativo pierde plata (3T26: −$29,7M operativo).
- **Brechas informativas:** (i) costo total / por SWU del buildout (Clase 3 recién 1T27); (ii) monto de los prepagos de
  Oklo y otros; (iii) volúmenes del contrato Orano post-2027; (iv) secuencia de precio enero→septiembre no reconstruida.
- **Datos del pack (para el pipeline):** shares 20,62M omite 2,0M pre-funded (económicamente acciones); `warrants_outstanding`
  250.000 es un tag de 2021 (real: 6,99M comunes + 2,0M pre-funded); `fcf` +$31,3M y `cash_runway_months` None ("no quema")
  usan FY2025 — el TTM es −$295,5M; `dilucion_12m_pct` 50,8% usa una ventana 2022→2026 (no 12 meses);
  `enterprise_value` $538M omite pre-funded, el cash de Westerman post-cierre, el principal y el OPEB (EV económico ~$888M);
  `cost_of_revenue` es de 2019; `goodwill` de 2016; `antidilutive_shares` 0 (el 10-Q excluye 1,26M del 0% y 1,11M de
  warrants); SIC 1400 (minería) no describe el negocio.

## 7. COMPROMISOS

- **Escenarios (horizonte 5 años, fin FY2031; métrica = EBITDA NTM a la salida, USD; EV/EBITDA efectivo):**
  - **bull: $288.000.000 × 17,0 · p=0,15** · FCF acumulado −$2.013.000.000 · emisión $300.000.000 / 2.000.000 acciones ·
    deuda nueva $500.000.000 · repago $402.500.000 (2030) · SBC 2,5% · ~$152/acción. Fundamento: tasa base
    `mega_ontime_onbudget` (~8%) subida a 15% por brownfield + TRL-9 + DOE; confianza baja.
  - **base: $103.000.000 × 17,0 · p=0,50** · FCF acumulado −$1.527.000.000 · emisión $300.000.000 / 4.290.000 acciones ·
    deuda nueva $200.000.000 · repago $402.500.000 · SBC 3% · ~$50,2/acción. Fundamento: juicio propio — el modo típico de
    megaproyecto (atraso ~1 año + sobrecosto moderado), consistente con la ejecución reciente de hitos chicos; confianza
    baja/media.
  - **bear: $20.000.000 × 7,0 · p=0,35** · FCF acumulado −$770.000.000 · sin emisión · sin deuda nueva · repago $402.500.000 ·
    SBC 4% · ~$9,9/acción. Fundamento: complemento severo de `mega_ontime_onbudget` + el antecedente del propio ACP (falló en
    2009-2014) + riesgo de lease/política; juicio con ancla, confianza media.
- **Ajustes del balance de hoy (fuera del FCF):**
  - Pago en efectivo por Westerman: caja no disponible, $95.000.000, 2026-10-16, 8-K 2026-10-16 ("paid by the Company $95.0 million in cash").
  - Principal de los convertibles por encima del valor en libros: pasivo tipo deuda, $28.700.000 al 2026-09-30 (10-Q: principal $1.207,5M vs long-term debt en libros $1.178,8M).
  - Obligaciones de salud/vida post-retiro y pensiones: pasivo tipo deuda, $71.000.000 al 2026-09-30 (10-Q: $68,1M + $2,9M).
- **Instrumentos:** convertible 2,25% 2030 $402,5M, conversión $97,50, 4.128.201 acciones potenciales, en deuda, principal en
  efectivo (net-share), sin capped call · convertible 0% 2032 $805,0M, conversión $229,62, 3.505.856 acciones potenciales, en
  deuda, principal en efectivo, sin capped call · pre-funded warrants 2.005.513 a $0,10 (≈ acciones) · warrants comunes
  Serie A 2.203.978 a $226,8625 (vence 2028), Serie B 1.836.648 a $272,2350 (2029), Serie C 1.574.270 a $317,6075 (2030), Serie D
  1.377.486 a $362,98 (2031).
- **Falsador principal (DURO, económico, calibrado, NO disparado):** **gross profit GAAP FY2030 (XBRL GrossProfit del 10-K
  FY2030) < $60.000.000.** Base FY2030 ~$95M (broker Orano + Westerman + primeras cascadas), bull ~$160M, bear ~$20M: por debajo
  de $60M el camino base está descartado (la planta no produce margen y el broker se apagó). Vara externa: margen de un
  enriquecedor establecido (Urenco FY2025 EBITDA/revenue ~38%). Fuente: 10-K FY2030 (~marzo 2031). Fecha límite 2031-03-15.
  Consecuencia: SALIDA (despierta al PM).
  - secundario (BLANDO, hito/económico): el baseline Clase 3 (esperado 1T27) o la guía de capital 2027 implican **capex >
    $2.200/SWU-año** para la primera fase, **o** la guía de capital 2027 supera $900M sin adelantar capacidad → la economía de
    base queda descartada. Límite 2027-06-30. REVISION.
  - secundario (BLANDO, hito tercero): **sin extensión de largo plazo del lease de Piketon firmada con el DOE al 2027-06-30**
    (vence 2027-10-01). RECORTE_50.
  - secundario (BLANDO, hito): **sin enriquecimiento de la primera cascada nueva al 2029-12-31.** REVISION.
- **Clasificación: SATÉLITE** — riesgo de ingeniería/escala, financiado hasta el primer hito (primera cascada 2029) con caja +
  DOE comprometido, tracción 2 (contratos definitivos con condiciones). No core (no autofinanciado, el plan completo no está
  financiado); no especulativa (la tecnología está probada). Hurdle 15%.
- **Arquetipo: infra** (capacidad de enriquecimiento en construcción respaldada por offtake). Métrica obligatoria: **cobertura
  del EV por contratos (backlog ajustado por margen / EV)**: bajo **0,24** (RPO firme $0,8B × 26% / EV $888M), alto **3,0**
  (sumando los $5,1B contingentes definitivos a ~50% de margen, SIN neto del capex que hacen falta para entregarlos — techo no
  económico).
- **Factores/drivers:** demanda_nuclear (primario; backlog LEU/HALEU, SMR/microreactores), politica_industrial_us (DOE task
  order, lease de Piketon, prohibición del LEU ruso), precio_commodity (precio del SWU). Correlaciona con ASPI (mismo cuello),
  OKLO (cliente HALEU), Cameco/BWXT.
- **Variant perception:** el consenso (revenue 2026 $524M → **$731M en 2029**, TIKR; targets promedio ~$155, MarketBeat; tras
  el Investor Day los recortes fueron a $80-200) trata a Centrus como el ganador del déficit de SWU occidental y mantiene el
  revenue creciendo con el broker intacto. Difiero en: (a) **el precipicio del broker** — mi base 2029 es ~$424M (−42% vs
  consenso) porque TENEX (>50% de las entregas) termina en 2027; (b) **la economía del buildout** — sin costo por SWU publicado
  y con el antecedente del ACP, mi base la ubica cerca del costo de capital: crecer consume la caja sin crear valor por acción;
  (c) el precio a $77 ya exige ~40 cascadas a fin de 2031 (≈ plan acelerado) solo para empatar. Evidencia que resuelve: baseline
  Clase 3 (1T27), guía 2027 (feb-2027), extensión del lease, revenue del segmento LEU 2028. Cuándo: feb-2027 a dic-2028.
- **Checkpoint 12 meses:** revenue FY2027 ~$560.000.000 (LEU ~$330M con el último año de TENEX + Westerman ~$215M + TS ~$15M),
  período que cierra 2027-12-31.
- **Convicción: 0,30** — tesis de largo plazo real y estratégica, pero el supuesto que decide el valor (capex/SWU) no está
  publicado, el antecedente del mismo proyecto es de fracaso, y el retorno esperado (~−8%/año) queda lejos del hurdle aun con
  sensibilidades favorables.
- **Zona esperada: RECORTE** (E[V] ~$51,4 → compra ≲$25,5 a 15%/5a; recorte sobre ~$35 (8%/5a); salida sobre ~$103,5 (bull a
  8%/5a); precio $77,36 queda en RECORTE).


---

<!-- MP: data/goteo/cola/MP-56e21b1739ef/memo.md -->

# MEMO DE INVERSIÓN — MP MATERIALS (MP) · deep fiel (método doc 101) · 2026-12-22

**Frescura:** 10-Q 3T26 (period 2026-09-30, accn 0001801368-26-000057, LEÍDO completo: notas 1-21 + MD&A), 8-K/EX-99.1
3T26 (2026-11-05), 10-K FY2025 (accn 0001801368-26-000008: términos de la preferida del DoW, del offtake de 10X y del
PPA), 8-K 2026-12-17, transcript del call 3T26 (6-nov-2026), prensa ≤30 días (waivers del Pentágono, NdPr, consenso).
Data pack 2026-12-22. La evidencia central tiene ~45-80 días: vigente.

**Barrido de eventos materiales posteriores al último periódico (cito o descarto CADA UNO):**
- **8-K 2026-12-17 (items 5.02/9.01): se amplía el directorio de 7 a 8 y entra Joseph W. Gorder (ex-CEO de Valero).**
  Gobierno corporativo; sin compensación especial ni transacción con partes relacionadas. **No cambia la tesis**: descartado.
- **8-K 2026-11-05 (2.02/9.01): resultados 3T26.** Es la fuente del trimestre que uso (revenue $147,7M, PPA $8,1M,
  Adj. EBITDA $41,1M). Va al puente.
- **8-K 2026-08-06 (2.02/9.01): resultados 2T26.** Superado por el 10-Q 3T26 (sus cifras están dentro del acumulado de
  9 meses). Descartado como evento separado.
- **No hay 424B/S-3/ATM** en el barrido: no hubo emisión de acciones posterior al 10-Q. Recompras: $0. La última emisión
  fue jul-2025 (13.590.908 acciones a $55,00, neto $724,2M).
- Fuera del barrido SEC pero material: (a) **convertibles 2030 CONVERTIBLES a opción del tenedor en el 4T26** (se cumplió
  la condición de precio en el 3T) y **rescatables por MP desde el 5-mar-2027**; (b) 4-dic-2026, Bloomberg: el Pentágono
  seguirá dando **waivers** para minerales chinos tras la prohibición del 1-ene-2027 (MP cayó ~5-7% ese día); (c) los
  proyectos de ley de defensa limitan futuras participaciones accionarias del Pentágono (no verificado en fuente
  primaria); (d) hoy (22-dic) la acción sube ~11% (cierre previo $35,83) con un rally sectorial de tierras raras por un
  proyecto de ley de control de exportaciones de IA — el precio del pack ($39,85) ya incluye ese salto.

---

## 1. Negocio y posición

MP es el **único productor integrado de tierras raras de escala en EE.UU.**: mina + concentración + separación en
Mountain Pass (California) y metalurgia/aleación/imanes en Independence (Fort Worth), más una segunda planta de imanes
(10X, Northlake TX) en construcción. Dos segmentos: **Materials** (óxido y metal de NdPr; desde el 4T26 también Dy/Tb) y
**Magnetics** (precursores para GM y, desde el 4T26, imanes NdFeB). Reservas probadas+probables 1,96M de toneladas cortas
de REO (ley 5,89%, ~28 años de vida, SRK, 10-Q).

**Qué cambió estructuralmente (jul-2025, acuerdos con el DoW/"DoW"):** (1) **PPA — piso de precio de $110/kg** para el
NdPr de Mountain Pass, oct-2025 a dic-2035: el DoW paga trimestralmente la diferencia entre $110 y el benchmark; cuando
10X llegue a capacidad plena y el benchmark supere $110, MP le cede **30% del excedente**. (2) **Offtake de 10X**: el DoW
compra **todos** los imanes de 10X a **costo de producción + EBITDA garantizado de ≥$140M/año** (indexado 2%/año desde
2025 → ~$155M en 2030), 10 años desde la puesta en marcha; antes de la capacidad plena cobra una proporción según la
capacidad **demostrada**; si se venden imanes a terceros, el DoW se queda con los primeros $30M sobre el umbral y 50% del
resto. (3) El DoW puso **$400M en una preferida convertible** (conversión $30,03; PIK 7%), un **warrant** por 11,2M de
acciones a $30,03 y un **préstamo de $150M** (5,38%, 2037). Además: Apple ($200M de prepagos sujetos a hitos; $80M
cobrados/devengados) y GM (prepagos de $150M por precursores, quedan $27,6M a entregar).

**Captura de valor — por qué ESTA empresa:** fuera de China (que tiene >90% de los imanes según el management) casi no
hay cadena mina→imán. MP captura valor por (a) un yacimiento de bastnasita de clase mundial y bajo costo, (b) ser el
proveedor doméstico al que el gobierno de EE.UU. le aseguró piso de precio y demanda, y (c) integración vertical. Pero
la renta HOY no es de mercado: **el PPA explica ~82% del Adj. EBITDA TTM** (PPA TTM $119,0M = $51,0M 4T25 + $68,0M 9M26,
contra Adj. EBITDA TTM $145,5M = $39,2M 4T25 + $106,2M 9M26). El precio realizado del NdPr en el 3T fue ~$100/kg y el
CFO espera lo mismo en el 4T, con ~$8/kg de PPA: **el piso está mordiendo**. China cotiza NdPr ~$109,8/kg (14-dic,
Rare Earth Exchanges) — es decir, MP no captura todavía ningún "premio ex-China" en el óxido.

**Economía unitaria de Materials (calculada del 10-Q, segmento):** 1S26: revenue+PPA $227,7M sobre 2.012 t vendidas →
~$113/kg; costos de segmento (COS ex D&A/SBC + SG&A + otros) $158,4M → ~$79/kg; EBITDA ~$34/kg. 3T26: NdPr $101,0M +
PPA $8,1M sobre 1.020 t → ~$107/kg; el EBITDA del segmento ($47,8M) incluye una venta **única** de SEG+ de $31,6M a un
cliente de defensa (margen no informado). Producción NdPr 3T: 1.018 t (+41% a/a); 9M: 2.775 t. Guía operativa: >5.000
t/año en 2027 ("500 t/mes normalizado"). Concentración: el cliente A de Materials es 33% del revenue 3T.

**Respuesta de la oferta (anti-manada):** Lynas expande (Malasia/Australia, pesadas), USA Rare Earth (USAR) y otros
construyen imanes en EE.UU.; China puede inundar o restringir a voluntad (suspendió los controles de oct-2025 en nov-2025;
la extensión al 10-ene-2027 solo la vi en prensa, no verificada). El Pentágono ya anticipa que dará waivers porque la
oferta occidental no llega a la prohibición de 2027 (EE.UU. necesita ~48.000 t de imanes, según prensa). **Qué paga el
mercado:** Lynas, el comparable directo occidental (sin piso de precio, más escalado), cotiza ~24,8x EV/EBITDA LTM y
11,5x EV/ventas (agregador multiples.vc al 22-dic-2026; vigencia y calidad no comprobadas). MP cotiza ~54x EV
fully-diluted/Adj. EBITDA TTM (ver §3): el mercado paga por MP un múltiplo del doble del comparable sobre un EBITDA que
es mayormente subsidio.

**Contrafáctico:** el sector que todos aman puede decepcionar si (i) China mantiene precios bajos y vende imanes con
waivers, (ii) el NdPr queda en el piso 10 años (MP gana "como bono", no como opción), (iii) el soporte político se erosiona
(apropiaciones del Congreso, límites a participaciones del Pentágono). **Reinversión:** enorme recorrido (10X >$1.250M,
Independence a 3.000 t, HREE, cloro-álcali, reciclaje, Upstream 60K), pero a retornos todavía no demostrados; la parte con
retorno asegurado es 10X (EBITDA garantizado ~$155M sobre >$1.250M de capex bruto ≈ 12-15% antes de impuestos, si llega a
capacidad plena) y el piso del PPA.

## 2. Funding y calidad financiera (POR FLUJO + disponibilidad real)

**Quema fuerte y creciente, financiada con la caja de 2025 (emisión + DoW), no con operación:**
- **9M26: OCF −$7,8M; capex −$420,3M → FCF −$428,0M** (definición de la empresa, neta de subsidios: −$421,5M). FY2025:
  OCF −$155,8M, FCF (empresa) −$303,9M. El OCF de 9M26 está inflado por $110,9M cobrados del DoW por PPA y $19,0M de 45X.
- **La caja bajó de $1.830,3M (dic-25) a $1.337,9M (sep-26)** (caja $260,3M + inversiones de corto plazo $1.077,6M). Esa
  caja vino de la emisión de jul-2025 ($724,2M netos) y del paquete del DoW ($550M en efectivo: preferida $400M +
  préstamo $150M — el pack los muestra como "convertible_pref_proceeds" $299,4M + "warrant_proceeds" $189,1M + deuda
  $61,5M: es la asignación contable de esos $550M, **no** un ejercicio de warrants).
- **Capex guiado 2026: $500-600M** neto (9M: $413,8M neto) → 4T26 ~$90-190M. **10X: >$1.250M** de inversión, ~$200M de
  incentivos estatales/locales; comisionamiento fines de 2028. Más HREE, cloro-álcali, reciclaje Apple, Independence.
- **Deuda (principal):** convertibles 3,00% 2030 $862,8M (en libros $848,3M) + préstamo Samarium del DoW $150,0M (en
  libros $88,0M; valor razonable $91,9M) + equipment notes $30,3M (fuera de "long-term debt", en otros pasivos). La
  2026 Notes se liquidó en abr-2026 ($67,5M cash + 337.741 acciones).
- **Fuentes REALMENTE disponibles:** caja+inversiones $1.337,9M + **revolver de $275M con $203,0M disponibles** (sin uso;
  SOFR+1,75-2,50%, vence ago-2030). **Covenants del revolver:** hasta el trimestre en que el Consolidated EBITDA llegue a
  $400M o hasta jun-2027 (lo que ocurra primero) MP debe mantener **≥$500M de caja irrestricta**; después, **deuda total/
  EBITDA <4,0x** y cobertura de intereses en efectivo >3,0x. Con deuda bruta ~$1.040M y un EBITDA 2027 de $165-240M, el
  ratio quedaría en 4,3-6,3x → **la línea probablemente NO está disponible justo en el valle** salvo que las notas
  conviertan (la definición exacta —bruta/neta, ajustes— no la verifiqué). No hay ATM vigente. Apple: ~$120M más de
  prepagos esperados en 1-2 años (declaración del CFO).

**Liquidez proyectada (base):** fin-2026 ~$1.198M → fin-2027 ~$694M → **fin-2028 ~$450M (piso)** → fin-2030 ~$607M.
Alcanza sin emitir en el base, pero queda por debajo del colchón de $500M del covenant a fines de 2028 (ya vencido para
entonces) y sin margen para sobrecostos. El pack dice runway 48,9 meses con la quema FY2025 ($328M/año): **está rancio**;
con la quema 2026 (~$560-570M/año) son ~28 meses brutos, y ~18 si se respeta el mínimo de $500M hasta jun-2027.

**Test de atraso (cuantificado, "todo sale bien pero 2 años tarde"):** si 10X comisiona en 2030 en vez de 2028 y
Independence tarda dos años más, el EBITDA 2029-30 cae ~$100M/año y el capex se estira (+$200M de sobrecosto típico):
FCF acumulado ~−$1.100M → liquidez mínima ~$240M en 2029, **justo antes del vencimiento de las notas (1-mar-2030,
$862,8M)**. Si la acción está por encima de $21,74 las notas se liquidan con acciones (dilución, no caja); si está abajo,
hay que refinanciar ~$860M a tasa de mercado (~9%) o emitir. Capacidad teórica de cobertura: liquidez $1.338M + revolver
$203M (condicionado al covenant) contra necesidades de ~$1.100-1.450M → **sin margen**: el atraso se paga con dilución o
deuda cara, no con quiebra (el piso del PPA sostiene ~$140M de EBITDA). Valor por acción en ese caso: ~$20,6 (−48%).

## 3. Valuación que exige el precio

- **Precio $39,85; −48,1% desde el máximo de 52s ($76,80)**; mínimo de 52s $31,63 (dic-2026). Cerró 2025 en $50,52 (dato
  del 10-Q) → −21% en el año; al 30-sep-2026 valía $47,29.
- **Explicación de la caída >30% (máx→mín −59%):** (1) recorte del consenso: EPS normalizado 2027 de $0,86 (mediados de
  septiembre) a $0,28; 2028 $1,00 (tikr, 16-dic); PT de consenso $63 (desde $79 hace un año), Morgan Stanley $66→$58
  (10-dic); (2) el 3T mostró NdPr realizado ~$100/kg (piso mordiendo, sin upside de precio), costos altos y "contribución
  modesta" de imanes en 2027; (3) política: waivers del Pentágono (4-dic), límites del Congreso a participaciones
  estatales; (4) venta sectorial (emisión con descuento de USAR) y factor macro/cuantitativo que el CEO menciona.
  **Brecha:** no pude fechar el máximo de $76,80 (cayó en algún punto entre ene y sep-2026); la secuencia es plausible
  pero no la reconstruí fecha a fecha → convicción algo más baja.
- **Conteo de acciones económico (crítico):** básicas 178,27M; pero las notas 2030 están muy en el dinero (conversión
  $21,74): 39,68M acciones, de las que el capped call (cap $31,06, solo sobre 34,4M acciones del tramo de mar-2024; el
  tramo de dic-2024 de $115,3M NO tiene capped call) devuelve ~8,0M a $39,85 → +31,6M netas; preferida del DoW 13,32M
  (en el dinero); warrant 11,2M a $30,03 (~2,8M netas con liquidación neta); RSU/PSU 2,15M. **Fully diluted ≈ 228M**
  (+28% sobre las básicas). Las 66,4M "antidilutivas" del pack son exactamente este inventario.
- **Market cap FD ~$9,09B; EV FD ~$7,87B** (si las notas convierten, la deuda remanente es Samarium + equipos y la caja
  queda: $1.338M − $118M). El EV del pack ($6,70B) suma las notas como deuda a valor contable y usa acciones básicas:
  subestima el valor económico que se paga.
- **Múltiplos:** revenue TTM $399,5M → EV FD/ventas ~19,7x (el pack usa FY2025 rancio: 29,9x). Adj. EBITDA TTM $145,5M →
  **EV FD/EBITDA ~54x** (~46x con el EV del pack); sin el PPA el EBITDA TTM sería ~$26M. Base 2027 (mío, $165M) → ~48x
  NTM. Op. income TTM −$81,9M (pack). P/E: EPS ajustado TTM ~$0,16 → ~250x; sobre consenso 2027 ($0,28) ~142x, sobre
  2028 ($1,00) ~40x. FCF yield negativo.
- **Qué exige el precio (expectations investing):** con la estructura de capital del base (notas convertidas, preferida
  y warrant en el dinero), **rendir 0% a 4 años exige EBITDA 2030 ~$624M a 14x (o ~$485M a 18x); rendir el hurdle de 15%
  exige ~$1.152M a 14x (o ~$896M a 18x)**. Para llegar a $1.100M hace falta NdPr sostenido ~$170/kg (el pico de 2022)
  + Independence llena + 10X pleno + pesadas grandes. Tasa base: "expansión de margen sostenida 5 años" ~20%
  (margin_expand_5y); "planta de procesamiento en tiempo y presupuesto" ~15% (mega_proc_minerales).

## 4. Escenarios — horizonte FY2030 (4 años), Adj. EBITDA USD, EV/EBITDA

**Por qué 4 años:** MP es un híbrido — productor de commodity con piso (cíclica) + build-out contratado (10X) que recién
llega a régimen. A 3 años (FY2029) el terminal corta en el medio del ramp de 10X (comisiona fines-2028) y subvalúa (la
lógica LMND); a 5 años agrego dos años de incertidumbre de NdPr sin ganar información. FY2030 es el primer año con 10X
cerca de capacidad, Independence a régimen y el PPA todavía vigente (hasta 2035). Mismo horizonte para los tres.

**Construcción del EBITDA (Adj., excluye SBC; la SBC la cargo como dilución):** Materials = toneladas NdPr × margen/kg
(precio efectivo = realizado + PPA − 30% de excedente post-hito, menos costo ~$79/kg hoy → ~$65-68/kg a escala) + pesadas
(Dy/Tb/Sm/Gd/SEG+) + Independence (t de imanes × EBITDA/kg, no informado: supuesto mío) + 10X (proporción del umbral
garantizado ~$155M en 2030) − corporativo (~$45M/año hoy, $11,3M en el 3T).

**BASE (p=0,50)** — guía del management + NdPr apenas sobre el piso:
| FY | NdPr (t) | Precio efectivo | Ventas | Adj. EBITDA | FCF | Emisiones | Liquidez fin | Deuda neta (principal) |
|----|----------|-----------------|--------|-------------|-----|-----------|--------------|------------------------|
| 2026E | ~3.800 | ~$108 | ~$460M | ~$140M | ~−$560M | 0 | $1.198M | −$155M (caja neta) |
| 2027 | 5.000 | $110 | $585M | $165M | −$504M | 0 | $694M | $349M |
| 2028 | 5.500 | $112 | $755M | $240M | −$244M | 0 | $450M | $593M |
| 2029 | 5.800 | $114 | $1.000M | $340M | +$6M | 0 | $456M | $587M |
| 2030 | 6.000 | $115 | $1.400M | **$455.000.000** | +$151M | 0 | $607M | $436M (→ caja neta ~$430-490M si convierten las notas) |

EBITDA 2030 = Materials $282M (6.000 t × $47/kg) + pesadas $25M + Independence $87M (2.500 t × $35/kg) + 10X $116M (75%
del umbral) − corporativo $55M. FCF = EBITDA − intereses en efectivo ~$34M − start-up − capital de trabajo + prepagos
Apple + intereses ganados − impuestos − capex ($650M 2027, $450M 2028, $260M 2029, $220M 2030). **FCF acumulado 4T26-2030:
−$731M.** Sin emisiones; las notas 2030 convierten (precio terminal > $21,74) y el capped call recupera parte. SBC ~3%
acumulada. Salida **14x** (prima estratégica moderada sobre un minero/fabricante industrial de 8-12x y muy por debajo de
Lynas 24,8x LTM, cuyo EBITDA está en un punto bajo; en 2030 el crecimiento de MP se aplana y 10X es un contrato tipo
anualidad con fin en ~2038) → EV $6.370M + caja neta → **~$30,2/acción** (la preferida queda justo en su precio de
conversión, $30,03).

**BULL (p=0,20)** — NdPr ≥$140 benchmark + ramp a tiempo + prima de escasez:
| FY | Ventas | Adj. EBITDA | FCF | Emisiones |
|----|--------|-------------|-----|-----------|
| 2027 | $700M | $230M | −$439M | 0 |
| 2028 | $950M | $380M | −$124M | 0 |
| 2029 | $1.350M | $560M | +$146M | 0 |
| 2030 | $1.750M | **$741.000.000** | +$337M | 0 |

Materials 6.500 t × $64/kg = $416M (efectivo ~$129 tras ceder 30% del excedente) + pesadas $75M + Independence $150M
(3.000 t × $50) + 10X $160M − corporativo $60M. FCF acumulado −$220M; liquidez mínima ~$775M (2027); sin emisiones. Salida
**18x** (escasez occidental persistente, estilo Lynas) → **~$60,7/acción**. Ni el bull llega a rendir 15%/año (+11%).

**BEAR (p=0,30)** — LA TESIS FALLA: downstream no escala + erosión política, con el piso vigente:
| FY | Ventas | Adj. EBITDA | FCF | Emisiones / deuda |
|----|--------|-------------|-----|-------------------|
| 2027 | $500M | $130M | −$589M | 0 |
| 2028 | $560M | $135M | −$464M | **+$400M de equity (~20M acciones a ~$20)** |
| 2029 | $600M | $135M | −$184M | 0 |
| 2030 | $650M | **$140.000.000** | −$74M | **refinanciación de las notas: $862,8M de deuda nueva (~9%) para repagar $862,8M al vencimiento (precio < $21,74)** |

Materials 5.000 t × $32/kg = $160M (precio efectivo ~$108 por el piso, costo $76) + Independence $10M + 10X $25M (ramp
técnico fallido: el DoW paga solo según capacidad DEMOSTRADA) − corporativo $55M; pesadas $0. Capex con sobrecosto
(10X en 2029-30). FCF acumulado −$1.451M; liquidez fin-2030 ~$287M tras la emisión. La preferida no convierte (precio <
$30,03) y queda como reclamo senior de liquidación ($435,6M hoy, acreciendo al 7% PIK trimestral → ~$580M en 2030; uso
$435,6M en el puente — conservador para el común sería usar el acrecido). SBC ~4%. **UNA sola penalidad:** EBITDA ≈ el
negocio de HOY (TTM $145,5M) con múltiplo normalizado **13x** (flujos de Materials protegidos por el piso hasta 2035),
no valle de métrica + múltiplo de valle. EV $1.820M − deuda neta ~$694M − preferida $435,6M → **~$3,4/acción (−92%)**.

**Bear contra la historia real:** los peores años reales de la serie son FY2024 (Adj. EBITDA −$50,2M, op. −$169M) y FY2025
($11,4M). Mi bear ($140M) está muy por encima porque hay un cambio ESTRUCTURAL demostrado: el piso de $110/kg es
contractual hasta 2035 (el DoW ya pagó $110,9M en efectivo en 9M26) y el volumen separado es ~4x el de 2024 (1.142 t
vendidas en 2024 vs ~4.000 t/año hoy). Si el piso se anulara (riesgo que la propia empresa lista: apropiaciones, que se
declare "unauthorized, void or voidable"), el EBITDA caería a ~$85M y el equity valdría ~$0 (deuda + preferida > EV):
eso es la cola dentro del 30%. **Peor valuación real:** en el mínimo de 2024 (~$10,49, Macrotrends, no verificado en
primaria) el EV rondaba ~$1,7-1,8B con EBITDA negativo (EV/EBITDA no significativo; EV/ventas ~8,5x sobre ventas de
concentrado). Mi bear tiene EV $1,82B ≈ ese valle en términos absolutos: no castiga por debajo de lo peor que el
mercado pagó; el EV/ventas del bear (~2,8x) no es comparable porque en 2024 se pagaba opcionalidad sobre un negocio de
concentrado que hoy ya no existe.

**Reconciliación métrica obligatoria ↔ escenarios:** EV/EBITDA mid-cycle. Mid-cycle Adj. EBITDA **$400M** (negocio ya
construido con NdPr en el piso ~$112: Materials ~$264M + pesadas $25M + Independence $87M + 10X parcial − corporativo) ×
13x (rango 11-15x) → **~$23,9/acción** (11x → $19,6; 15x → $28,1). El E[V] de los escenarios es ~$28,3: **+18%**, dentro
del ±20%; los escenarios son algo más optimistas porque el base 2030 suma upside de precio y 10X al 75%. **OJO:** el
mid-cycle de $400M SUPERA el récord histórico de la serie (EBITDA proxy $346M en FY2022, ventas de concentrado a NdPr
~$150) y el promedio 7a ($56M): no es normalización de la serie vieja sino de un negocio distinto; el uplift se
descompone en (i) separación propia (vende óxido, no concentrado), (ii) piso PPA $110 vs ~$60 de 2024, (iii) EBITDA
CONTRATADO de 10X (~$116-155M) y (iv) imanes de Independence ($87M, no probado). (iii) es contrato; (iv) es supuesto.

## 4bis. Retorno — LAS DOS métricas (+ sensibilidad)

- **E[V] = 0,20·$60,7 + 0,50·$30,2 + 0,30·$3,4 = ~$28,3/acción.** E[V]/precio 0,71x → **CAGR del valor esperado ~−8,2%/año**
  a 4 años.
- **Promedio ponderado de CAGR por escenario: ~−15,0%/año** (bull +11,1%, base −6,7%, bear −46,1%).
- **Ambas por DEBAJO del hurdle 15% (satélite) y por debajo de cero.** Pérdida permanente del bear: −92%; con el piso
  anulado, ~−100%. El precio que rendiría 15%/año sobre el E[V] es ~$16.
- **Sensibilidad:** base a 18x → E[V] ~$32,0 (−5,3%/año); base con NdPr efectivo $125 (EBITDA $533M) → ~$30,5 (−6,5%);
  bear con EBITDA $200M → ~$29,4 (−7,3%); TODO generoso a la vez (base 18x sobre $533M + bear $200M) → ~$36 (−2%/año).
  P(bear) 0,20 / base 0,60 → ~$30,2 (−6,7%). **Ninguna combinación razonable lleva el retorno al hurdle:** la zona no
  pivota sobre un supuesto; el precio exige un resultado tipo bull con NdPr de pico.

## 5. Futuro / invertibilidad

**Riesgo remanente: ingeniería/escala** (imanes a escala con calificación automotriz — GM ya calificó; 10X a capacidad
plena) más riesgo político. **Inflexiones (≤24m):** (1) entregas vendibles de imanes a GM desde el 4T26 y a Apple desde
2S27 (el CFO: contribución "modesta" en 2027, poder de ganancia visible en 2028); (2) Dy/Tb separados desde fines de 2026;
(3) NdPr >5.000 t/año en 2027; (4) 10X comisiona fines de 2028 (fuera de los 24m). **Financiación al hito:** la caja
($1.338M) cubre el plan base sin emitir, pero con piso de ~$450M en 2028 y covenant de apalancamiento que probablemente
inhabilite el revolver; bajo estrés hace falta capital. **Validación de terceros:** DoW (offtake vinculante con EBITDA
garantizado + PPA + préstamo), GM y Apple (contratos con prepagos), un offtake de NdPr con "una empresa líder tecnológica
e industrial de EE.UU." (feb-2026). **Tracción 3/4** en la tesis downstream (vinculante, con prepagos; revenue de imanes
recién empieza). **Dependencia de política pública: ALTA** — obligada por contrato (PPA, offtake) pero sujeta a
apropiaciones; el 82% del EBITDA TTM es PPA. **Supuesto crítico:** que la renta del DoW (piso + EBITDA garantizado de
10X) se cobre completa y a tiempo mientras Independence/10X alcanzan escala técnica; si 10X no demuestra capacidad, la
garantía es proporcional y el capex de >$1.250M queda sin retorno. **Test de atraso:** ver §2 (−48%, liquidez mínima
~$240M antes del muro de las notas en mar-2030).

## 6. Riesgos / red flags

- **Calidad de la ganancia:** ~82% del Adj. EBITDA TTM es ingreso del PPA (subsidio contractual del DoW); el Adj.
  EBITDA excluye SBC (~$47M/año) y start-up (~$40M/año, efectivo).
- **Stack de reclamos por delante del común:** notas $862,8M (convertibles en el 4T26; rescatables desde mar-2027),
  preferida con piso de liquidación $435,6M que acrece 7%/año, warrant 11,2M. FD ≈ 228M acciones (+28%).
- **Funding:** FCF 9M26 −$428M; capex por delante >$1.000M; covenant de caja mínima $500M hasta jun-2027 y luego <4,0x de
  apalancamiento; runway del pack (48,9 meses) rancio.
- **Política:** waivers del Pentágono (dic-2026) erosionan la exclusividad; límites del Congreso a participaciones
  estatales; riesgo de apropiaciones; China puede reactivar o relajar controles (suspensión con vencimiento en ene-2027
  según prensa).
- **Ejecución:** 10X es un megaproyecto (tasa base de planta de minerales en tiempo y presupuesto ~15%); la propia MP
  advierte que la separación tarda "muchos trimestres" en llegar a diseño.
- **Concentración:** cliente A 33% del revenue 3T; un solo sitio minero.
- **Transparencia limitada en imanes:** no hay precio/margen por kg ni guía de volumen para Independence (el CFO se negó
  a darla) → mis supuestos de Independence son juicio.
- **Insiders:** prensa reporta ~$3,57M de compras de insiders en nov-2026 a $34,86-37,30 (no verificado en Form 4).
- **Brechas:** fecha del máximo de 52s no verificada; definición del ratio de apalancamiento del covenant no verificada;
  consenso de revenue/EBITDA 2027-28 solo en agregadores sin fecha (EPS sí: tikr).

## 7. COMPROMISOS

- **Escenarios (FY2030, horizonte 4 años, Adj. EBITDA USD, EV/EBITDA):**
  - **bull:** $741.000.000 × 18,0 · p=0,20 · FCF acumulado −$220M · sin emisión ni deuda nueva · SBC 2,5% · ~$60,7/acción.
    Fundamento: tasa base mega_proc_minerales (~15% de plantas de procesamiento en tiempo y presupuesto); el bull exige 10X
    a tiempo + NdPr ≥$140 + prima de escasez, pero un sobrecosto solo no lo mata (la caja lo absorbe) y la reactivación de
    controles chinos abre camino a un premio ex-China → 20% (≤2x la tasa base).
  - **base:** $455.000.000 × 14,0 · p=0,50 · FCF acumulado −$731M · sin emisión · notas convierten · SBC 3% · ~$30,2/acción.
    Fundamento: juicio propio, confianza media-baja — es la guía del management (>5.000 t en 2027, imanes modestos en 2027,
    10X fines de 2028) con NdPr spot pegado al piso (~$100 realizado + $8 PPA).
  - **bear:** $140.000.000 × 13,0 · p=0,30 · FCF acumulado −$1.451M · emisión $400M (20M acciones) en 2028 · refinancia
    $862,8M de notas en 2030 · preferida como reclamo senior $435,6M · SBC 4% · ~$3,4/acción. Fundamento: juicio con
    ancla — el complemento de mega_proc_minerales (~85% de las plantas se atrasan o se pasan de presupuesto) acotado a una
    falla SEVERA del downstream + erosión política ya visible (waivers dic-2026, límites del Congreso) + NdPr en el piso;
    la propia historia de MP (la separación tardó trimestres en acercarse al diseño) lo sostiene.
- **Ajustes del balance de hoy (fuera del FCF):**
  - Equipment notes de Caterpillar Financial: pasivo tipo deuda, $30.340.000 al 2026-09-30 (10-Q, Nota 8; están en otros pasivos, no en long-term debt).
  - Principal de las notas 2030 por encima del valor en libros: pasivo tipo deuda, $14.530.000 al 2026-09-30 (10-Q, Nota 8: principal $862.793K, en libros $848.263K).
- **Falsador principal (DURO, vara económica, calibrado, NO disparado):** operating income GAAP FY2028 (XBRL
  OperatingIncomeLoss del 10-K FY2028) **< −$60M** → el downstream no dio el poder de ganancia que la empresa promete para
  2028; el camino base queda descartado y el valor converge al bear. Calibración: base FY2028 ~−$15M, bear ~−$110M, bull
  ~+$125M; TTM hoy −$81,9M (pero el período evaluado es FY2028, no el actual). Fuente: 10-K FY2028, ~mar-2029. Consecuencia:
  SALIDA (despierta al PM).
  - secundario (BLANDO, compuesto): producción NdPr FY2027 < 4.500 t (KPI del 10-K) **O** el management corre el
    comisionamiento de 10X a 2029 o después — fecha 2028-03-15.
  - secundario (BLANDO): el DoW suspende, recorta o disputa los pagos del PPA o del offtake de 10X (apropiaciones/política) — fecha 2027-12-31.
  - secundario (BLANDO): EBITDA ajustado del segmento Magnetics FY2027 < $15M una vez agotado el precursor de GM (imanes no escalan) — fecha 2028-03-15.
- **Clasificación: SATÉLITE** (riesgo de ingeniería/escala en downstream, financiado al hito en el base, tracción 3, alta
  dependencia política). Hurdle 15%.
- **Arquetipo:** cíclica (commodity con piso + build-out contratado). Métrica obligatoria: EV/EBITDA mid-cycle, rango
  11-15x; mid-cycle Adj. EBITDA $400M (supera el récord $346M: expansión estructural explicada arriba). Valor mid-cycle
  por acción $19,6-28,1.
- **Instrumentos:** notas 3,00% 2030 — tramo mar-2024 $747,5M (34,38M acciones, capped call cap $31,06) + tramo dic-2024
  $115,3M (5,30M acciones, sin capped call); conversión $21,74; en deuda XBRL; convertibles en el 4T26, rescatables desde
  5-mar-2027. Preferida Serie A del DoW $400M, conversión $30,03 (13,32M acciones), PIK 7%, piso de liquidación $435,6M,
  no mandatoria. Warrant del DoW 11,2M acciones a $30,03 hasta 2035. Préstamo Samarium $150M (en deuda XBRL a $88,0M).
- **Factores/drivers:** política industrial de EE.UU. (DoW: piso, offtake, DFARS) primario; precio del NdPr; ciclo de
  defensa. Correlaciona con USAR, UUUU (mismo cuello) y Lynas.
- **Variant perception:** el consenso (EPS 2028 $1,00 → Adj. EBITDA 2028 implícito ~$450-500M, derivado por mí; PT $63)
  supone NdPr bien por encima del piso y un ramp rápido de imanes. Mi base 2028 es $240M: difiero en (a) el precio — el
  piso muerde y el spot chino está en ~$110, (b) el conteo FD (228M, no 178M) y el stack de reclamos (notas + preferida),
  (c) el funding (liquidez mínima ~$450M en 2028 con covenant que apaga el revolver). Coincido con el mercado en que
  10X contratado y el piso dan un activo estratégico real; difiero en que a $39,85 el precio ya exige EBITDA 2030 de
  ~$620M sólo para rendir 0%. Se resuelve con: NdPr realizado 2027, volúmenes/márgenes de imanes (GM/Apple) en 1S27, guía
  de capex 2027 en el 10-K (feb-2027), decisión sobre las notas (conversión/rescate desde mar-2027).
- **Checkpoint 12m:** revenue FY2027 $585.000.000 (base; un agregador sin fecha da ~$675M).
- **Convicción: 0,35** (datos primarios sólidos sobre contratos e instrumentos; la economía de imanes no es observable;
  el retorno esperado es negativo y no depende de un solo supuesto).
- **Zona esperada: RECORTE** (E[V] ~$28,3 < precio $39,85; ni el bull llega al hurdle).


---

<!-- OKLO: data/goteo/cola/OKLO-d8f6175c1775/memo.md -->

# MEMO DE INVERSIÓN — OKLO INC. (OKLO) · deep goteo-fiel · 2026-12-23

**Arquetipo:** pre-revenue (reactor rápido de sodio FOAK + combustible + isótopos). Método: reverse underwriting,
funded critical path, dilución central, horizonte 5 años (terminal FY2031).

**Frescura:** 10-Q 3T26 (period 2026-09-30, accn 0001628280-26-071319, presentado 2026-11-06, LEÍDO completo:
estados, notas, MD&A, liquidez, 10b5-1); 8-K 2026-11-17 (Centrus HALEU, LEÍDO); 8-K 2026-09-11 + 424B5 (ATM nuevo,
LEÍDOS); 8-K 2026-05-13 (ATM 1); 10-Q 2T26 (para aislar el 3T); 10-K FY2025 (guía original); 10-Q/A 1T26 (motivo
de la enmienda); 8-K 5.02 de abr/jul-2026; página NRC del docket Aurora. Prensa ≤60 días (Yahoo/TIKR/FPJ/MarketBeat
vía Koalagains, transcript 3T26). Data pack 2026-12-23. La evidencia central tiene 47 días (10-Q): fresca.

**Barrido de eventos materiales posteriores al último periódico (cito o descarto):**
- **8-K 2026-11-17 (ítems 1.01/9.01) — CITADO, material para compromisos, no para el balance de hoy.** Contrato
  HALEU con Centrus (Piketon): Oklo se compromete "on a take-or-pay basis" a comprar servicios de enriquecimiento
  para entregas **2029-2031**, con **dos prepagos por $35M en total** (uno a fecha fija, otro contra un hito comercial
  de Centrus), acreditables contra compras futuras; vigencia hasta 2039. Es distinto del contrato HALEU del
  30-sep-2026 ligado a Meta. El monto total del take-or-pay está **redactado/no divulgado → desconocido**. El 10-Q
  decía "no material commitments" al 30-sep (antes de este contrato): ahora hay un compromiso de combustible que se
  paga AUNQUE Aurora se atrase. No toca el balance de hoy más allá del prepago a fecha fija (≤$35M, fecha no
  divulgada) → no lo ajusto aparte; queda dentro del capex/opex de los escenarios.
- **ATM:** no hubo 424B nuevo después del 11-sep-2026. El "2026 ATM Program 2" ($1.000M) estaba "ongoing" al
  30-sep con 2.260.556 acciones vendidas a $39,30 ($88,8M brutos) → **capacidad remanente ~$911M**. La portada
  dice 195.289.593 acciones al 4-nov (vs 195.161.750 al 30-sep): **sin ventas ATM entre 1-oct y 4-nov**. Ventas
  entre 4-nov y hoy: **no verificable** hasta el 10-K (brecha informativa).
- **Form 4 / Form 144 (nov-dic 2026):** numerosas presentaciones de insiders; no las leí una por una. El 10-Q
  documenta un plan 10b5-1 de los fundadores (trusts de Jacob y Caroline DeWitte) para vender **hasta 2.500.000
  acciones** desde el **12-ene-2027** hasta fin de 2027, y uno del CFO (ejercicio de 233.714 opciones con
  sell-to-cover desde feb-2027). Oferta de acciones de insiders = presión, no dilución.
- **SCHEDULE 13G (12 y 16-nov):** posiciones pasivas de terceros; descartado (no cambia la tesis).
- **10-Q/A 1T26 (17-jun-2026):** revisado — "sole purpose" = corregir la firma conformada omitida del CFO en el
  Exhibit 31.2. **No es restatement**; descartado como red flag.
- **Zeno Power (7-dic-2026, prensa, sin 8-K):** acuerdo plurianual de americio-241 para el programa lunar de la NASA,
  "multi-million", sin monto divulgado. No material para el valor; es la primera venta contratada de isótopos.
- **Recompra / deuda nueva / M&A posterior:** ninguno. Descartado.

---

## 1. Negocio y posición

Oklo quiere ser **dueño-operador** (build-own-operate) de reactores rápidos de sodio "Aurora" de **15-75 MWe**
(potencialmente 100 MWe+) y vender **energía por PPA** — no licenciar diseños —, integrado verticalmente en
**combustible** (fabricación, reciclaje de combustible usado, plutonio excedente del DOE) e **isótopos** (Atomic
Alchemy, reactor de prueba Groves). Hoy no vende energía: revenue 3T26 **$1,861M**, todo de dos ingenierías
compradas en junio (ARMEC, CEI) — "primarily resulted from the June 2026 acquisitions" — que **no valida la tesis**.

**Captura de valor.** Si funciona, el modelo dueño-operador captura TODO el margen de la planta (no una regalía de
diseño), pero también carga TODO el riesgo de construcción, combustible y operación: el 10-Q lo dice ("this model
exposes us directly to the costs of building, owning, and operating our powerhouses"). La ventaja propia es (a) el
camino regulatorio DOE para la primera unidad (Reactor Pilot Program; NSDA y PDSA de Aurora-ID aprobados por el DOE
en feb/jun-2026; PDC aprobado por la NRC en abr-2026), (b) 5 t de HALEU del EBR-II asignadas por el DOE para
Aurora-ID, (c) la experiencia de ejecución de Groves-1 (criticidad 5-ago-2026; construido en 229 días por ~$75M
"all in", según el management en el call del 3T — declaración, no filing). No hay cuello que controle: HALEU lo
controla Centrus/el DOE; la red (PJM) controla la interconexión; el cliente (Meta) controla la demanda.

**Respuesta de la oferta / competencia.** El cuello "SMRs y reactores avanzados" está lleno: NuScale (SMR, diseño
certificado, sin cliente firme), TerraPower (Natrium, sodio — el comparable tecnológico directo, privado), Kairos,
X-energy (privados), NNE; y la alternativa de gas + renovables para data centers. Varios compiten por el mismo HALEU
escaso. **Qué paga el mercado sobre "normalizado":** no hay normalizado — no hay EBITDA positivo; el mercado paga
por la opción. El comparable listado más cercano, **NuScale**, cotizaba en dic-2026 cerca o por debajo de su caja
($1,86B de caja+inversiones vs una capitalización citada de $1,53B [Motley Fool/Mitrade, dic-2026; vigencia no
comprobada, el conteo de clases de SMR no lo verifiqué]) → el mercado ya paga ~P/caja ≈ 1x por SMRs sin pedido firme.

**Contrafáctico.** El sector "nuclear para IA" decepciona si (i) el costo por kW de los FOAK sale a $7.000+ y el PPA
no lo paga, (ii) el HALEU no llega a tiempo, (iii) el capex de IA se enfría (el 10-Q agregó en 3T26 un risk factor
nuevo sobre eso), (iv) la política federal cambia (el camino DOE es administrativo; hubo elección de Congreso el
4-nov-2026 y hay elección presidencial antes del commissioning de Aurora). **Reinversión:** todo el capital va a
plantas cuyo retorno no está demostrado; no hay distribución al accionista.

**Economía unitaria (el núcleo, no divulgada por la empresa).** Oklo NO publicó el costo total de Aurora-INL: el CFO
dijo en ago-2026 "we're still narrowing in on what total cost for the project is going to be with Kiewit" (vía
Implicator). Piper Sandler subió su estimación de costo a **$7.000/kW desde $4.000/kW** (oct-2026; estimación de
un tercero). Mi cuenta (inferencia): una unidad de 75 MWe a 90% de factor de capacidad y $110/MWh factura ~$65M/año;
con margen EBITDA de planta ~60% → ~$39M/año ≈ **$520/kW/año**. Sobre $7.000/kW es un rendimiento EBITDA de **~7,4%**
(debajo de un costo de capital de ~9-10% → crecer la flota NO crea valor); a $5.000/kW ~10,4% (≈ neutro); a
$4.000/kW ~13% (crea valor). A $130/MWh y $5.000/kW → ~12%. **La tesis vive o muere en costo/kW × precio del PPA**,
y ninguno de los dos está divulgado hoy.

## 2. Funding y calidad financiera (POR FLUJO + disponibilidad real)

**La caja es 100% emisión, no operación.**
- **9M26 (10-Q):** OCF **−$110,9M**; capex **−$280,9M** → **FCF 9M = −$391,8M**. Aislando el 3T (contra el 10-Q
  2T): OCF 3T −$45,5M, capex 3T **−$154,0M**. El OCF está maquillado por **intereses de $72,4M en 9M** sobre la caja
  emitida: el gasto de caja operativo real ronda **$73M/trimestre** (~$290M/año) antes de intereses.
- **Emisiones 9M26:** 32.608.356 acciones por ATM, **$2.253,7M netos** (2025 ATM a $96,95 prom.; ATM 1 a $55,64; ATM 2
  a $39,30). Financiamiento 9M: +$2.253,0M. La caja subió de $788M (dic-25) a $1.550M; liquidez (caja + valores de
  deuda) **$3.130,8M** al 30-sep-2026, más **$81,9M de caja restringida**.
- **Guía 2026 (10-Q 3T):** caja usada en operaciones **$120-150M** y capex **$400-500M** — **subida** respecto del
  10-K (mar-2026: operación $80-100M e inversión $350-450M). → 4T26 implica OCF ~−$30M y capex ~−$170M (punto medio).
- **Fuentes REALMENTE disponibles:** caja + valores negociables **$3.131M** + LC liberada $58M (ver ajustes) +
  **ATM 2 remanente ~$911M** (vivo, pero es dilución a precio de mercado: a $20 son ~45M acciones, +23%). **No hay
  revolver ni deuda** (el pack trae $0,7M de deuda LP del 10-Q 2T; en el balance del 3T no hay línea de deuda: la de
  ARMEC se pagó, "Payment of debt 2,242"). Sin covenants. El ATM no es financiación comprometida.
- **Compromisos fuera del balance:** take-or-pay de enriquecimiento Centrus 2029-31 (monto desconocido); pasivo
  ROFR de $25M (pago no reembolsable de un cliente que se devuelve como descuento en el PPA — no es deuda financiera).
- **Funded critical path.** La **primera inflexión física** (Aurora-ID operando) está **financiada con caja propia**:
  aun con el costo de Piper ($7.000/kW × 75 MWe ≈ $525M) +50% de sobrecosto FOAK y la planta de combustible, entra
  holgado en $3,1B. Lo que **NO está financiado** es la flota que da el valor: el campus de Meta de 1,2 GW (~16
  unidades) cuesta $6-8,4B a $5.000-7.000/kW. El consenso proyecta quema de FCF de **~$6,3-6,7B 2026-2030** (TIKR,
  oct/nov-2026), es decir, la caja de hoy cubre ~2028 y falta **~$3,5B** externo antes de 2030.
- **Test de atraso (cuantificado).** Si todo sale bien pero 2 años tarde (Aurora COD 2031, Meta fase 1 2033): el
  overhead (~$250-300M/año de caja) + capex de Aurora/combustible (~$1,5B) consumen ~$3,0B hasta 2031 → la caja se
  agota hacia 2030-31 y hace falta **~$1,0-1,5B de equity** antes de tener la primera planta facturando, a precios
  que hoy son $20 → **+25-40% de acciones**. No es insolvencia (no hay deuda), es **dilución forzada**; el valor del
  bull se corre 2 años (a 20% de hurdle, el bull vale ~1/1,44 hoy).

## 3. Valuación que exige el precio

- Precio **$20,39**; máximo 52s **$115,72** (≈ mediados de ene-2026, tras el acuerdo con Meta; fecha exacta no
  verificada) → **−82,4%**; mínimo 52s $17,28. Market cap **$3.982M** (195,29M acciones). Pico histórico ~$194
  (oct-2025, TIKR).
- **EV:** $3.982M − liquidez $3.131M ≈ **$852M** (pack). Con la LC liberada y las inversiones en acciones
  (+$98,6M) ≈ $753M; restando la quema estimada del 4T26 (~$200M, aún no reportada) el EV a fin de año ronda
  ~$0,95B. **P/B 1,09x** (patrimonio $3.648M); P/TBV ~1,11x. **Caja por acción ~$16,0** (liquidez/acciones).
- **Múltiplos:** P/E y EV/EBITDA **no aplican** (pérdida operativa TTM −$252,3M; EBITDA TTM ≈ −$251M; pérdida
  neta TTM ≈ −$165M). EV/ventas TTM sin sentido (revenue TTM $3,1M de ingenierías adquiridas). NTM: revenue 2027
  de consenso **$9,45M** (FPJ, nov-2026) → EV/ventas NTM ~90x.
- **Qué descuenta el precio (reverse underwriting).** El mercado trata la acción como "caja + opción de ~$0,85B".
  Pero la caja NO es un piso: está comprometida a capex FOAK y a un overhead de ~$290M/año. Para rendir **0%/año** a
  5 años, el equity de 2031 tiene que valer ~$5,1B (≈ $20,39 × ~248M acciones): es decir, después de gastar ~$3,9B,
  el mercado tiene que pagar **~1,7x el patrimonio contable de 2031** (~$3,0B en mi base) — exige que la flota
  ya esté creando valor visible en 2031. Para rendir el **hurdle de 20%/año** el E[V] a 2031 debe ser **≥$50,7/acción**
  (equity ~$12,4B) = **mi escenario bull con certeza**. Probabilidad de éxito implícita: ~0,31 para rendir 0%;
  >1 (imposible) para rendir 20%.
- **Movimiento de precio −82% (explicado parcialmente):** (1) **dilución por ATM**: +32,6M acciones en 9 meses
  vendidas a $97 → $56 → $39 (el propio ATM fue oferta continua); (2) **costo y calendario**: guía 2026 subida
  (operación $80-100M → $120-150M), primera planta **2028 → "2028-2029"** (10-Q 3T vs 10-K), Piper $4.000 →
  $7.000/kW (oct); pérdida 2T peor que consenso; (3) **sector**: NuScale −72%/−81% en el año, venta de "AI power"
  tras la elección del 4-nov (−6% ese día; −10% el 5-nov a ~$20); (4) **recortes de precio objetivo**: BofA
  $80→$40 y UBS $41→$26 (cayó −13% el 4-dic a ~$19,76), PT promedio $106 → $55 en un año. El PESO de cada causa
  **no está verificado** (hipótesis); los hechos sí.

## 4. Escenarios — tablas por año × escenario (revenue USD; terminal FY2031; 5 años, mismo horizonte)

Punto de partida (30-sep-2026): liquidez $3.130,8M + LC liberada $58,0M = $3.188,8M (las inversiones en acciones
$40,6M se suman al final); 195,29M acciones; deuda ~0. "Prepagos" = caja de clientes (Meta) dentro del FCF.
Métrica terminal: **revenue FY2031 × EV/revenue**. El múltiplo NO se ancla a margen (el EBITDA consolidado de 2031
es negativo o ~0 por el overhead): se ancla y CRUZA contra **P/patrimonio contable de 2031** y capital invertido,
que es lo que el mercado paga por SMRs pre-flota (NuScale ≈ 1x caja).

**BASE (p=0,50) — Aurora funciona pero tarde y caro (FOAK típico):** COD Aurora-ID **2030** (un año más que la guía),
costo ~$7.000/kW (Piper) + extras de prueba; Meta avanza con prepago + project finance (fase 1 en construcción
2030-31); isótopos chicos (Groves-2).

| Año | Revenue | OCF | Capex | Prepago Meta | FCF | Equity nuevo | Deuda nueva | Liquidez fin | Acciones |
|---|---|---|---|---|---|---|---|---|---|
| 4T26 | $2M | −$30M | −$170M | 0 | −$200M | 0 | 0 | $2.989M | 195,3M |
| 2027 | $10M | −$170M | −$650M | 0 | −$820M | 0 | 0 | $2.169M | ~199M |
| 2028 | $25M | −$200M | −$600M | +$100M | −$700M | +$250M (@$15, 16,7M acc.) | 0 | $1.719M | ~220M |
| 2029 | $40M | −$220M | −$500M | +$100M | −$620M | +$250M (@$15, 16,7M acc.) | 0 | $1.349M | ~241M |
| 2030 | $70M | −$210M | −$600M | +$100M | −$710M | 0 | +$300M | $939M | ~245M |
| 2031 | **$115M** | −$190M | −$700M | 0 | −$890M | 0 | +$400M | $449M | **248,15M** |

FCF acumulado **−$3.940M**; equity nuevo **$500M / 33,33M acciones**; deuda de proyecto $700M; SBC +10% (195,29 ×
1,10). Revenue 2031 = Aurora 75 MWe × 8.760 h × 85% × $100/MWh ≈ $56M + isótopos/servicios ~$60M. Caja neta
terminal = 3.130,1 + 98,6 (ajustes) − 3.940 + 500 = **−$211,3M** (deuda $700M, caja ~$489M). Salida **28x
revenue** → EV $3.220M → equity **$3.008,7M** / 248,15M = **$12,12/acción**. Cruce: patrimonio contable 2031 ≈
$3.648M + $500M equity + ~$500M SBC − ~$1.670M de pérdidas ≈ **$3,0B → P/B ≈ 1,0x**: una flota con ~7,4% de
rendimiento EBITDA sobre capex (≈ costo de capital) vale ~su capital invertido, no más.

**BULL (p=0,10) — Aurora en guía, costo ~$5.000/kW, PPA vinculante con Meta a ~$125/MWh, flota financiada:** COD
Aurora-ID 2029; fase 1 de Meta (4 × 75 MWe) 2030-31; isótopos y combustible escalan.

| Año | Revenue | OCF | Capex | Prepago | FCF | Equity nuevo | Deuda nueva | Liquidez fin |
|---|---|---|---|---|---|---|---|---|
| 4T26 | $2M | −$30M | −$170M | 0 | −$200M | 0 | 0 | $2.989M |
| 2027 | $12M | −$160M | −$700M | 0 | −$860M | +$500M (@$40, 12,5M) | 0 | $2.629M |
| 2028 | $45M | −$170M | −$900M | +$200M | −$870M | +$500M (@$45, 11,1M) | 0 | $2.259M |
| 2029 | $90M | −$120M | −$1.100M | +$200M | −$1.020M | +$500M (@$50, 10,0M) | +$500M | $2.239M |
| 2030 | $230M | $0 | −$1.200M | +$200M | −$1.000M | 0 | +$500M | $1.739M |
| 2031 | **$500M** | +$120M | −$1.300M | 0 | −$1.180M | 0 | 0 | $559M |

FCF acumulado **−$5.130M**; equity **$1.500M / 33,6M acciones**; deuda $1.000M; SBC +8% → acciones 2031 **244,5M**.
Revenue 2031 = 375 MWe × 8.760 × 90% × $125 ≈ $370M + isótopos/combustible ~$130M. Caja neta = 3.130,1 + 98,6 −
5.130 + 1.500 = **−$401,3M**. Salida **25x revenue** → EV **$12.500M** → equity $12.098,7M / 244,5M =
**$49,48/acción**. Justificación del múltiplo: activos operando/en construcción (~$5,6B invertidos) a ~1,5x + VPN de
~2 GW contratados con spread positivo (~$2B) + isótopos (~$1B) ≈ $11-12,5B; equivale a ~20x EV/EBITDA sobre el
EBITDA de régimen 2034 (~$600M). Es el escenario donde la narrativa se valida; el mercado ya pagó $16B de EV por
ella sin revenue (sep-2025).

**BEAR (p=0,40) — la tesis FALLA (no "se demora"):** Aurora-ID sin operación comercial en el horizonte o con
problemas mayores (sodio/combustible/commissioning) y sobrecosto a ~$2B; Meta no firma PPA para construir (hoy "it
is not binding as is to build the reactor", CEO en el call 3T); el take-or-pay de Centrus se paga igual;
management sigue gastando hasta 2029 y recién ahí recorta. Queda un negocio chico de isótopos/ingeniería.

| Año | Revenue | OCF | Capex | FCF | Equity nuevo | Liquidez fin |
|---|---|---|---|---|---|---|
| 4T26 | $2M | −$30M | −$170M | −$200M | 0 | $2.989M |
| 2027 | $8M | −$180M | −$650M | −$830M | 0 | $2.159M |
| 2028 | $15M | −$220M | −$700M | −$920M | 0 | $1.239M |
| 2029 | $25M | −$230M | −$550M | −$780M | +$300M (@$10, 30M) | $759M |
| 2030 | $35M | −$180M | −$300M | −$480M | +$300M (@$6,67, 45M) | $579M |
| 2031 | **$40M** | −$150M | −$150M | −$300M | 0 | $279M |

FCF acumulado **−$3.510M**; equity **$600M / 75M acciones**; SBC +12% → acciones 2031 **293,7M**. Caja neta =
3.130,1 + 98,6 − 3.510 + 600 = **+$318,7M**. Salida **4x revenue** (negocio de servicios/isótopos chico y sin
margen; el activo varado de Aurora vale ~0) → EV $160M → equity $478,7M / 293,7M = **$1,63/acción (−92%)**. Es "caja
remanente + negocio chico": el bear de un pre-revenue NO es la caja de hoy, es la que queda después de gastarla.
Cruce contra la peor valuación real: el mínimo de 52s ($17,28) fue EV ≈ $0,3B con $3,1B de caja intacta; el bear no
compite con ese piso porque supone la caja YA gastada.

**Reconciliación métrica obligatoria ↔ escenarios.** La métrica del arquetipo pre-revenue es el **funding gap** (no
da un valor por acción); el ancla de valor que uso es el **patrimonio contable 2031 a P/B 1,0x ≈ $12,1/acción**, y
el E[V] de los escenarios es **$11,66** → diferencia −4% (dentro de ±20%). Contra la **caja por acción de hoy
($16,5 con ajustes)** el E[V] es −29%: la diferencia es el overhead no capitalizable (~$1,0B en 5 años) + la pérdida
de capital del bear. No hay terminal por encima de lo "normalizado" porque no hay normalizado.

## 4bis. Retorno — LAS DOS métricas (+ sensibilidad)

- **E[V] = 0,10 × $49,48 + 0,50 × $12,12 + 0,40 × $1,63 = $11,66/acción.** E[V]/precio = **0,572x** → **CAGR del
  valor esperado −10,6%/año** a 5 años.
- **Promedio ponderado de CAGR por escenario: −18,9%/año** (bull +19,4%, base −9,9%, bear −39,7%).
- **Hurdle (especulativa) 20%** → precio de compra equivalente **~$4,69** (E[V]/1,2⁵). Pérdida permanente del bear:
  **−92%**. Distribución: 10% de ~2,4x, 50% de ~0,6x, 40% de ~0,08x.
- **Sensibilidad:** (a) base a P/B 1,5x (≈41x revenue) → base $18,1, E[V] $14,7 → −6,4%/año; (b) bull a 35x y
  P(bull) 0,15 / P(bear) 0,35 → bull $69,9, E[V] $17,1 → −3,4%/año; (c) bear "parada temprana" (recorta tras
  divulgar el costo en 2027 y conserva ~$1,6B) → bear $8,0, E[V] $14,2 → −7,0%/año; **(a)+(b)+(c) juntos → E[V]
  $22,4 → +1,9%/año.** Ninguna combinación razonable se acerca al hurdle: la zona NO pivota sobre un supuesto; el
  precio exige el bull.

## 5. Futuro / invertibilidad

- **Riesgo remanente: INGENIERÍA** (¿funciona un reactor rápido de sodio comercial a un costo que el PPA pague?) +
  regulatorio + combustible. No es científico (EBR-II operó 30 años; Groves-1 llegó a criticidad), pero el FOAK
  comercial nunca se hizo en EE.UU.
- **Próxima inflexión de valor verificable (≤24m):** la **divulgación del costo total de Aurora-INL** (el consenso
  de analistas la espera en un capital markets day en primavera 2027 — Piper Sandler vía TIKR; no confirmado por la
  empresa) **+ un PPA VINCULANTE con precio** para Ohio (hoy el acuerdo con Meta es un marco de prepago: "provides a
  framework for Meta to prepay for power and provide funding to advance powerhouse deployment"; el dinero ya fluye
  pero hacia combustible — "an initial funding amount from Meta was released from escrow and paid directly to
  Centrus"). Meses a la inflexión: ~12. Impacto si sale bien: convierte el bull de narrativa en economía (costo/kW
  × precio). Evidencia independiente: aprobaciones del DOE (NSDA/PDSA de Aurora-ID), PDC aprobado por la NRC,
  prepago real de Meta, Groves-1 crítico. La inflexión FÍSICA (Aurora-ID operando, "2028-2029") cae fuera de 24m.
- **Financiación al hito:** Aurora-ID + combustible: **financiado** con caja propia aun con sobrecosto de 50%.
  **Capital posterior:** ~$3,5B externo hasta 2030 (consenso) / $6-8B para el campus de Meta → project finance,
  prepagos de clientes y equity. **Bajo estrés:** sin gap hasta el hito; el gap aparece en la flota.
- **Dependencia de política pública:** Aurora-ID avanza por **autorización DOE** (Reactor Pilot Program; OTA
  firmado feb-2026 = obligado) apoyada en órdenes ejecutivas de may-2025; el combustible inicial es una asignación
  del DOE; el plutonio excedente está en "advanced negotiations". Es un camino **administrativo**, revertible por otra
  administración (la elección presidencial de nov-2028 cae justo antes del commissioning). La NRC publicó (oct-2026,
  vigente 25-nov) una regla para usar datos de reactores autorizados por el DOE en licencias NRC — ayuda, pero la
  flota comercial necesita licencia NRC, y la NRC **ya denegó una COLA de Oklo** (6-ene-2022, por falta de
  información).
- **Tracción: 2** (vinculante con condiciones): prepago de Meta con elementos vinculantes ("they have provided some
  capital that gives them reservation capacity", CFO) pero "not binding as is to build the reactor"; take-or-pay
  de HALEU con Centrus; OTA con el DOE. Switch (12 GW "Master Power Agreement"), Equinix, Diamondback y Prometheus
  son LOI/marcos no vinculantes (cero).
- **Supuesto crítico no verificado:** que el costo instalado de Aurora quede **≤~$5.000/kW** y que haya PPAs a
  **≥~$120/MWh**; sin eso la flota no crea valor aunque el reactor funcione.

## 6. Riesgos / red flags

- **Dilución estructural:** +25% de acciones en 12 meses (pack: 24,99% realizado); ATM vivo de ~$911M; el modelo
  exige más equity o deuda de proyecto para cualquier flota. Insiders con plan de venta desde ene-2027 (2,5M acc.).
- **Costo FOAK no divulgado** + calendario que ya se corrió (2028 → 2028-2029 en el 10-Q 3T; "modest pushout"
  según el call) + guía de gasto 2026 subida dos veces.
- **Overhead pesado:** ~$290M/año de gasto de caja operativo antes de intereses (headcount +155 en R&D YoY); los
  intereses ($72M en 9M) caen a medida que se gasta la caja → la quema operativa SUBE sola.
- **Combustible:** take-or-pay de enriquecimiento 2029-31 (monto desconocido) que se paga aunque Aurora se atrase;
  HALEU escaso en toda la industria.
- **Cliente/red:** Meta no vinculante para construir; PJM retiró una solicitud de interconexión de Oklo en Virginia
  (Yahoo, dic-2026; no verificado en filing); nuevo risk factor sobre demanda de IA/data centers.
- **Política/regulatorio:** dependencia del DOE/órdenes ejecutivas; antecedente de COLA denegada por la NRC (2022).
- **Gobierno:** salida del CTO a rol no ejecutivo (abr-2026); EGC hasta el 31-dic-2026.
- **Brechas informativas:** ventas del ATM entre 4-nov y hoy; monto del take-or-pay; montos del prepago de Meta;
  costo de Aurora-INL; peso de cada causa de la caída de −82%.

**PROBLEMAS DE DATOS DEL PACK (para el pipeline):**
- `cash_runway_months = 325,6` es **erróneo en lo económico**: usa el FCF FY2025 (−$115M) cuando la guía 2026 es
  OCF −$120-150M + capex −$400-500M (≈ −$585M en el punto medio) y el FCF TTM del propio pack es −$452M → runway real
  ~64 meses a la tasa 2026 y ~45 meses a la tasa base 2027 (−$820M). El estrés (250,5 meses) hereda el mismo error.
- `fcf = −$115,4M` (FY2025) es rancio frente a un FCF 9M26 de −$391,8M.
- `capex_q`, `cash_used_ops_q`, `d_and_a_q` vienen del **10-Q/A del 1T26** (known_at 2026-06-17): el "_q" no es el
  último trimestre (capex 3T real −$154,0M; OCF 3T −$45,5M). La enmienda (solo firma) se tomó como último trimestral.
- `recompras = $215,9M` (FY2023, accn 0001410578-24-000365) **no es una recompra de Oklo**: es el tag
  PaymentsForRepurchaseOfCommonStock del 10-K del SPAC AltC (rescates del trust, inferencia). Debe ignorarse.
- `long_term_debt = $0,7M` es del 10-Q 2T; en el balance del 3T no hay deuda (se pagó). Inmaterial.
- `liquidez` excluye la caja restringida ($81,9M) — correcto — pero la LC de $58,0M liberada el 13-oct ya es caja
  disponible (ajuste abajo).

## 7. COMPROMISOS

- **Escenarios (terminal FY2031, revenue USD, EV/revenue, 5 años los tres):**
  - **bull: $500.000.000 × 25,0 · p=0,10.** Fundamento: tasa base `mega_nuclear` (~5%, Flyvbjerg: central nuclear sin
    sobrecosto/atraso mayor); el bull no exige cero atraso (ya absorbe 2028→2029) pero sí costo ≤~$5.000/kW + PPA
    vinculante ~$125/MWh + financiación de flota; lo subo a 10% (2x, el tope) por la menor escala (75 MWe vs las
    centrales de GW de la muestra) y la ejecución demostrada de Groves-1 (229 días, ~$75M). Flujos: FCF acumulado
    −$5.130.000.000; equity nuevo $1.500.000.000 / 33.600.000 acciones; deuda nueva $1.000.000.000; SBC 8%;
    valor **$49,48/acción**.
  - **base: $115.000.000 × 28,0 · p=0,50.** Fundamento: juicio propio, confianza baja — es el modo más frecuente de
    un FOAK nuclear (la misma tasa base `mega_nuclear` implica ~95% con atraso o sobrecosto mayor): Aurora funciona
    con sobrecosto (~$7.000/kW, Piper Sandler) y un año más de atraso, Meta avanza con prepago y project finance.
    Flujos: FCF acumulado −$3.940.000.000; equity nuevo $500.000.000 / 33.330.000 acciones; deuda nueva
    $700.000.000; SBC 10%; valor **$12,12/acción**.
  - **bear: $40.000.000 × 4,0 · p=0,40.** Fundamento: tasa base `mega_nuclear` trasladada — ~95% de los proyectos
    nucleares tienen sobrecosto/atraso mayor y estimo (juicio, confianza media) que ~4 de cada 10 de esos rompen la
    economía o la flota dentro de 5 años → ~0,40; evidencia: la NRC ya denegó una COLA de Oklo (2022), el
    calendario ya se corrió (2028→2028-29), Meta no es vinculante para construir, HALEU take-or-pay. Flujos: FCF
    acumulado −$3.510.000.000; equity nuevo $600.000.000 / 75.000.000 acciones; deuda 0; SBC 12%; valor
    **$1,63/acción**.
- **Retorno:** E[V] **$11,66** vs precio $20,39 (0,572x) → **CAGR del valor esperado −10,6%/año** vs hurdle 20%;
  promedio ponderado de CAGR −18,9%/año; pérdida del bear −92%.
- **Ajustes del balance de hoy (fuera del FCF):**
  - **Caja adicional:** "carta de crédito de $58.014.000 liberada el 13-oct-2026, que el 30-sep figuraba como caja restringida y ahora está disponible" — monto $58.014.000, fecha 2026-10-13, fuente 10-Q 3T26 (Nota 14).
  - **Activo no operativo:** "inversiones en acciones no cotizadas por $25.600.000 al 30-sep-2026" — monto $25.600.000, fuente 10-Q 3T26 (Item 3).
  - **Activo no operativo:** "inversiones en acciones cotizadas por $15.000.000 al 30-sep-2026" — monto $15.000.000, fuente 10-Q 3T26 (Item 3).
  - Pasivo ROFR $25M: NO es deuda (se cancela con descuento en un PPA futuro) → sin ajuste.
- **Falsador principal (DURO, económico, calibrado, NO disparado):** **revenue GAAP FY2030 < $45.000.000** (XBRL del
  10-K FY2030, límite **2031-03-31**) → Aurora-ID no vendió energía de forma relevante en 2030: base ($70M) y bull
  ($230M) descartados; solo el bear (~$35M) lo cumple. Vara externa: consenso de revenue 2030 ~$217-315M (TIKR/Yahoo,
  2026) y la economía de una unidad (75 MWe ≈ $56M/año a $100/MWh). Hoy revenue TTM $3,1M: no dispara al nacer
  (mide FY2030). Consecuencia: SALIDA.
  - **Secundario (BLANDO, compuesto):** al **2027-12-31** Oklo no divulgó el costo total de Aurora-INL **O** lo
    divulgó por encima de **$8.000/kW**, **Y/O** no firmó un PPA vinculante con precio para Ohio (Meta u otra
    contraparte grado de inversión). Vara: Piper Sandler $7.000/kW; economía unitaria (§1). → REVISION.
  - **Secundario (BLANDO, hito de tercero):** el DOE no otorgó la autorización de arranque (startup authorization)
    de Aurora-ID al **2029-12-31**. → SALIDA.
  - **Secundario (DURO, económico):** **pérdida operativa GAAP FY2027 peor que −$450.000.000** (operating_income_loss
    < −450M; base ~−$370M, bull ~−$360M) → el overhead se come la caja más rápido que cualquier escenario. → REVISION.
- **Clasificación: ESPECULATIVA** (hurdle 20%). El primer hito está financiado, pero el valor depende de una flota
  sin financiar ($3,5-8B), con costo/kW no divulgado, calendario corrido, tracción 2 y antecedente regulatorio
  adverso. No es satélite porque el riesgo económico (costo × precio) sigue abierto además del de ingeniería.
- **Arquetipo:** pre_revenue. Métrica obligatoria: **funding gap hasta breakeven de caja, $1.200.000.000 (mi base,
  externo hasta 2031) a $3.500.000.000 (consenso de quema 2026-2030 menos la caja)**. Probabilidad de éxito
  implícita en el precio: **0,31** (para rendir 0%) a **>1** (para rendir el hurdle 20%); probabilidad razonada
  del bull **0,06-0,15** → el precio implica MÁS éxito del razonado: sin margen para opcionalidad.
- **Checkpoint 12m:** revenue FY2027 **$10.000.000** (consenso $9,45M).
- **Factores/drivers:** demanda_nuclear (primario), ai_datacenter_capex (Meta/Switch/Equinix), politica_industrial_us
  (DOE RPP, HALEU, órdenes ejecutivas). Correlaciona con SMR/NNE/LEU (Centrus es su proveedor de HALEU: doble
  exposición si ambos están en cartera).
- **Variant perception:** el mercado/la calle (PT promedio $55, consenso de revenue 2030 $217-315M) trata la acción
  como "caja de $16 + opción barata". Mi diferencia: (a) **la caja no es un piso** — está comprometida a capex FOAK y
  a ~$290M/año de overhead; en mi base Oklo termina 2031 con deuda neta; (b) **el consenso 2030 supone calendario en
  guía**: mi base tiene Aurora COD 2030 y revenue 2030 ~$70M; (c) **a $7.000/kW la flota no crea valor** salvo PPAs
  ≥$130/MWh. Lo resuelve: el costo total de Aurora-INL y el precio del primer PPA vinculante (2027), y la guía de
  capex 2027 en el 10-K (mar-2027).
- **Convicción: 0,35** — alta en la dirección (ninguna sensibilidad razonable acerca el E[V] al precio, menos al
  hurdle) y baja en el nivel (el múltiplo de la base y el costo/kW son juicio; la evidencia de costo no existe aún).
- **Zona esperada: RECORTE** (E[V] $11,66 < precio $20,39; compra equivalente al hurdle ~$4,69). Lo que el precio
  descuenta es el bull, no la base.


---

<!-- WULF: data/goteo/cola/WULF-d5020bfdc6ae/memo.md -->

# MEMO DE INVERSIÓN — TERAWULF (WULF) · deep goteo-fiel (método doc 101) · 2026-12-23

**Frescura:** 10-Q 3T26 (period 2026-09-30, accn 0001628280-26-071671, LEÍDO: estados, notas 1-18 y MD&A),
8-K 2026-11-06 (EX-99.1 resultados 3T26 + EX-99.2 presentación a inversores con cap table al 2-nov-2026),
8-K 2026-12-14 (lanzamiento de la emisión de Raylan + EX-99.1 proyecciones del proyecto + EX-99.2 factores de
riesgo) y 8-K 2026-12-16 (pricing). Prensa ≤30 días (24/7 Wall St., TIKR, Yahoo Finance) y la transcripción del
call de actualización del 17-dic-2026 (stockanalysis.com) solo para precio, consenso y declaraciones del CEO. NO
releí el 10-K FY2025 (feb-2026): el 10-Q 3T26 lo supersede para balance, deuda e instrumentos. Precio $9,92 (pack).

**Barrido de eventos materiales (cito o descarto cada uno):**
- **8-K 2026-12-16 (ítems 7.01/8.01/9.01) — MATERIAL, va al puente.** Raylan Finance LLC (subsidiaria) colocó
  **$5.250M de senior secured notes 10,250% due 2031 a 97,500**; por carta con Anthropic, **TeraWulf paga 8,5625% y
  Anthropic 1,6875%** del cupón. Cierre esperado 28-dic-2026. Garantía de terminación de obra (completion guarantee)
  de TeraWulf + garantía de los pagos al proveedor de soporte crediticio (Google). Deuda NUEVA posterior al balance:
  casi duplica la deuda bruta (principal hoy $5.725M → ~$10.975M pro forma). Va al puente como `new_debt` (los fondos
  se gastan en la obra, que va en el FCF). También convoca el call del 17-dic (ver abajo).
- **8-K 2026-12-14 — MATERIAL.** Anuncio de la emisión + factores de riesgo nuevos + proyección del proyecto
  (Raylan): renta 2028 $612M / 2029 $731M / 2030 $753M; NOI 2028 $522M / 2029 $623M / 2030 $641M (margen 85%);
  interés neto a cargo de TeraWulf 2028 $340M / 2029 $422M; amortización desde el COD de CB-1. Revela que Raylan
  Data debe hacer **pagos CSA a Google por hasta $656,25M**, pagables a elección de TeraWulf en efectivo o en
  **Google Warrants** (dilución potencial), y que el backstop de Google **solo rige desde la entrega del último data
  hall** y **se extingue si Anthropic logra BBB+/Baa1**. El contrato EPC con Fluor es **cost-plus sin GMP fijado**.
- **8-K 2026-11-06 (2.02/7.01) — resultados 3T26 + presentación.** Usado entero (números en §2-3). Guía cualitativa:
  CB-4 (168 MW) entrega por fases en 4T26, CB-5 (168 MW) objetivo 1T27; costo WULF Compute dentro de $8-10M/MW;
  meta de firmar 250-500 MW de IT crítico por año.
- **8-K 2026-08-05 (resultados 2T26) — descartado:** superado por el 10-Q 3T26 (mismos conceptos, dato más nuevo).
- **Otros hechos posteriores al cierre leídos en el 10-Q (nota 18 / nota 3 / nota 10):** credit support agreements
  con Google para los leases de Anthropic (4-nov-2026); EPC con Fluor (oct-2026); revolver subido de $250M a $400M
  (oct-2026); ESA de Muskie ampliado a 1.000 MW (sujeto a la KPSC) con nuevos compromisos (ver §6).
- **Recompras / dividendos:** ninguno en 2026 (autorización de $200M sin uso). **ATM:** el programa de $200M está
  AGOTADO al 30-sep (vendió 10,88M acciones por $196,0M en 2026). **Emisión de abril-2026: 54,51M acciones a $19,00**
  ($1.003,8M netos).

**Movimiento de precio >30% (obligatorio):** $29,84 (máximo de 52 semanas, junio-2026 según prensa) → $9,92
(**−66,8%**). Explicación con evidencia PARCIAL (prensa, no fecha-a-fecha): (a) **des-rating sectorial de neoclouds/
infra de IA** — Bloomberg Intelligence recortó ~40% su pronóstico de gasto en neoclouds 2027-30 ($1,27T → $754,8B,
7-dic), caídas en bloque de IREN/CoreWeave/Nebius/APLD/CORZ, informes de ingresos de OpenAI por debajo de sus metas;
(b) **costo de capital propio de WULF** — el FT informó el 3-dic el plan de ~$5B de high yield (−14,5% el 4-dic) y el
cupón final de 10,25% confirma que el mercado "raciona capital" (Boockvar, 18-dic); (c) **dilución** (emisión a $19 en
abril, acciones +19,8% en 12 meses); (d) bitcoin < $41.000 (impacto menor: minería ~17% del revenue del 3T). No
descompuse cuánto es múltiplo vs. expectativas: es una hipótesis con evidencia parcial → baja la convicción.

---

## 1. Negocio y posición

TeraWulf es un **desarrollador/arrendador de data centers "power-first"** reconvertido desde la minería de bitcoin:
controla tierra, interconexión y energía, construye los edificios y los **alquila a 10-20 años** (shell + potencia
+ refrigeración; el inquilino pone las GPUs). NO es un neocloud (a diferencia de IREN, no compra GPUs ni asume el
riesgo de recolocación de cómputo). Captura una **renta por MW** (~$1,8M por MW-año de renta en Lake Mariner: $46,0M
de renta del 3T sobre 102 MW) con margen NOI objetivo ~85%, financiada con deuda de proyecto amortizable.

**Cartera contratada (839 MW IT crítico, ~$27B de revenue contratado según la empresa):**
- **Lake Mariner (Barker, NY) 438 MW:** Core42 60 MW (10 años, todo en servicio) + **Fluidstack 378 MW** (10 años +
  2×5 opciones), con **backstop de Google** (si Fluidstack no paga o quiebra, Google elige pagar el termination fee o
  asumir el lease). ~$8B de revenue contratado, "~$700M de NOI anualizado promedio una vez operativo" (empresa).
  102 MW operando al 30-sep; CB-4 168 MW "online, generando revenue" (CEO, 17-dic); CB-5 168 MW objetivo 1T27.
  Revenue run-rate "aproximadamente $450M hoy" (CEO, 17-dic).
- **Justified (Hawesville, KY) 401 MW:** lease de **20 años con Anthropic** (+2×5), ~$19B de revenue contratado,
  "~$800M de NOI anualizado promedio"; backstop de Google (efectivo recién desde el último data hall). Entregas
  CB-1 4T27 / CB-2 1T28 / CB-3 2T28. EPC Fluor ~$4,3B + 10% de contingencia (presupuesto de construcción ~$4.765M según el 8-K); financiado con los $5.250M de Raylan +
  ">$950M de equity ya comprometido" (levantado en abril).
- **Pipeline sin contrato (~2,1 GW):** Muskie (Grayson, KY; ESA de 1 GW sujeto a la KPSC, rampa desde 4T28, "active
  discussions" con clientes), expansión de Lake Mariner (+162 MW), Lake Hawkeye (~320 MW), Chesapeake/Morgantown
  (compra pendiente). **Abernathy (168 MW) se VENDIÓ** a Fluidstack y otros por ~$530M (TIR ~20% según la empresa).

**¿Por qué ESTA empresa captura valor?** La escasez es de **potencia interconectada con fecha cierta**; WULF la tiene
(sitios brownfield con subestación, ESA aprobado de 482 MW en Hawesville, 1 GW contratado en Muskie) + equipo propio
de energía (Beowulf E&D). Pero el poder de negociación está en el inquilino y en quien da el crédito: **Google** se
queda con ~73,6M de penny warrants (~12% del diluido) por el backstop de Lake Mariner y cobra hasta $656M por el de
Hawesville; **Anthropic** obtuvo que la renta base se calcule sobre el monto de la deuda del proyecto (si la deuda es
menor, la renta baja). Es un negocio de **spread entre yield-on-cost y costo de capital**: Hawesville rinde ~10% sobre
costo (NOI 2029 $623M / ~$6,2B de fuentes) contra un cupón de 8,56% a cargo de WULF → spread fino; la creación de
valor está en el múltiplo al que el mercado capitalice ese NOI una vez estabilizado.

**Respuesta de la oferta / contrafáctico:** decenas de ex-mineros y desarrolladores (CIFR — comparable más directo,
también con Fluidstack+backstop de Google —, HUT, CORZ, GLXY, APLD, IREN) compiten por los mismos inquilinos; el
cuello "power" se está liberando (ESA de 1 GW en Kentucky, utilities construyendo generación para cargas grandes). El
contrafáctico de la narrativa: si el gasto de neoclouds/labs se recorta (BI −40%), los inquilinos no-IG (Fluidstack,
Anthropic antes de ser IG) son el eslabón débil, y el valor residual de edificios a 10 años de vida contractual
depende de re-contratar. **Diferencial empresa vs sector:** la ejecución (Lake Mariner a tiempo y dentro de
$8-10M/MW) es de la empresa; la demanda y el múltiplo de salida son del sector.

**Reinversión:** recorrido largo (2,1 GW de pipeline × $10-12M/MW = >$20B de capex) pero cada MW exige ~15% de
equity y el equity de WULF hoy cuesta caro (acción −67%, emisión a $19 en abril, cupón 10,25%). Retorno incremental
razonable ~10-12% sin apalancar ("low-teens yield on cost", empresa) contra costo de deuda 8,5-10% → el crecimiento
crea poco valor por acción salvo que el múltiplo de salida sea alto.

## 2. Funding y calidad financiera (POR FLUJO + disponibilidad real)

**Flujo 9m 2026 (10-Q):** OCF **−$178,9M**; compra/depósitos de PP&E **−$2.230,8M** → **FCF 9m −$2.409,7M**; compras
de sitios −$234,7M; cobro Abernathy +$250M. Financiado con **equity**: emisión de abril + ATM **$1.199,8M netos**,
menos **$148,1M de impuestos pagados por liquidación neta de RSUs**. La caja cayó $1.367M (de $3.722,8M a $2.355,3M
incluyendo restringida). **TTM (pack): OCF −$267,1M, capex $2.845,8M → FCF ≈ −$3.113M.** El FCF del pack (−$1.183M)
es del FY2025 y el runway de 16,2 meses NO aplica: el capex es de proyecto y está financiado con deuda específica.

**Rentabilidad hoy:** revenue 3T $76,2M (HPC $63,0M, minería $13,2M); **Adj. EBITDA 3T −$12,8M** (TTM ≈ −$86M:
4T25 −$51,1M, 1T −$4,1M, 2T −$18,3M, 3T −$12,8M); pérdida operativa 3T −$88,2M; **SBC 9m $215,4M**; interés 3T
$53,6M en resultados + $37,2M capitalizados. El resultado neto del 3T (+$709,9M) es por el cambio de valor de los
warrants de Google (no caja).

**Balance al 30-sep-2026 (10-Q):** caja $1.602,1M + **restringida $753,2M** (de la cual $295,3M es colateral en efectivo
de cartas de crédito de Muskie); cuenta a cobrar Abernathy $272,8M ($150M antes del 31-dic-2026, ~$130M antes del
30-abr-2027). **Deuda — principal $5.725,0M** (no $5.232M): Senior Secured Notes 7,75% 2030 de WULF Compute $3.200M
(amortizan: 2027 $210,7M, 2028 $296,7M, 2029 $302,7M; bullet 2030), convertibles 2030 $500M + 2031 $1.000M + 2032
$1.025M. El valor contable ($5.232,3M) es menor por el descuento de la convertible 2031 ($374,7M) y costos.
**Pro forma Raylan:** principal ~$10.975M.

**Fuentes realmente disponibles:** caja libre de la matriz (no la de WULF Compute ni la restringida) — la presentación
asigna ~$1,2B de la caja a WULF Compute (con $0,4B de DSRA+IDC) para su capex remanente (~$1,0B) → la matriz tiene
del orden de **$0,8-0,9B** (estimación mía, no reportada) + Abernathy $280M + **revolver $400M** (Morgan Stanley,
SOFR+1,75%, vence 2030 con vencimiento anticipado si la convertible 2030 sigue viva; **covenant de liquidez mínima**
de nivel no revelado; ~$74M usado en LCs; tope de $150M hasta la entrega de CB-4/CB-5). **ATM agotado** — no es
fuente. Contra eso: equity remanente de Hawesville (parte de los >$950M ya se invirtió; el resto se aporta al cierre),
pagos CSA a Google en efectivo (si no se pagan con warrants), colateral y cargos de Muskie (§6), G&A en efectivo
~$90-130M/año, interés de convertibles ~$24M/año y el **2% del capex al fideicomiso de ex-empleados de Beowulf**
(parte relacionada; $20,6M pagados en 2026 por el capex 2025).

**Dependencia de flujos de subsidiarias:** las notas de WULF Compute y de Raylan restringen distribuciones y tienen
ofertas de recompra con el 50% del excess cash flow → la caja que sube a la matriz es fina hasta el refinanciamiento
de 2030 ("cash flow after offer" de Raylan: $67M 2028, $80M 2029). La matriz garantiza la terminación de AMBAS obras.

**Test de atraso (cuantificado, capacidad TEÓRICA):** si todo sale bien pero 2 años tarde — (i) Lake Mariner
sobrevive (deuda propia, backstop de Google, CB-4 ya en renta); (ii) **Hawesville es el punto de quiebre**: el IDC y
la DSRA "son limitados en monto y duración"; 2 años de atraso = ~$1,1B de NOI perdido (2028-29) + ~$0,9B de interés
a cargo de WULF sin renta → **hueco ~$2B** contra ~$1,0-1,5B de liquidez de la matriz (caja libre + Abernathy +
revolver, sujeto al covenant). Además **Anthropic puede rescindir por atrasos significativos y esa rescisión NO
dispara el backstop de Google**; Raylan tiene 6 meses para un lease de reemplazo o es default. **FALLA:** se cubre solo
con equity en el valle, más deuda cara o pérdida del proyecto. (iii) Muro 2030: convertible $500M (feb-2030) + notas de
WULF Compute ~$2,4B (oct-2030) → depende de refinanciar Lake Mariner estabilizado (la empresa apunta a ~4,5x).

## 3. Valuación que exige el precio

- **Precio $9,92; −66,8% desde $29,84** (máx 52s); +20% sobre el mínimo de $8,26 (fecha del mínimo no verificada).
- **Conteo de acciones:** el pack usa 501,5M; el diluido económico es **~612M** (cap table de la empresa al 2-nov:
  501,5M + 73,58M penny warrants de Google a $0,01 + 4,1M otros warrants + 32,8M RSUs no devengadas = 612,0M). Market
  cap económico **~$6,07B** (vs $4,98B del pack).
- **EV económico hoy ~$9,6B** = $6,07B + deuda neta ajustada $3.532M (principal $5.725M + pasivos Muskie $140M −
  caja $1.602M − Abernathy $273M − restringida disponible $458M). El EV del pack ($8,6B) subestima.
- **Múltiplos:** EV/revenue TTM ($190,9M) **~50x**; EV/revenue run-rate ($450M) ~21x; EV/revenue NTM (consenso FY27
  $858M) ~11x. **EV/EBITDA TTM: negativo** (Adj. EBITDA TTM ≈ −$86M); EV/EBITDA FY27 (mi base $469M) ~20x sobre el EV
  de hoy, que todavía no incluye los $5.250M de Raylan. **P/E: negativo** (consenso FY27 −$0,28 por acción).
- **Lo que descuenta el precio:** con la cartera CONTRATADA completa (Lake Mariner + Hawesville) el EBITDA run-rate
  2030 es ~$1.181M (NOI LM $670M + Hawesville $641M − G&A $130M − desarrollo $20M) y la deuda neta a fin de 2029 ~$10,1B
  (sin crecimiento nuevo). **El precio de hoy equivale a valuar SOLO lo contratado a ~14x EBITDA (≈7,1% de yield)
  a fin de 2029** — el cap rate de la venta de shells de AWS a Blackstone (7,0%, inquilino Amazon, 12 años) — sin valor
  para el pipeline y sin retorno por esperar 3 años. A 12x lo contratado vale ~$6,0/acción; a 13x ~$7,8.
- **Para rendir el hurdle satélite (15%/a a 3 años) el E[V] tendría que ser ~$15,1** (20%/a: ~$17,1): eso es mi BULL
  (≈ $2,15B de EBITDA run-rate a 14x con Muskie 500 MW + expansión de Lake Mariner contratados y entregados a fin de
  2029 sin dilución de valle). Tasa base de megaproyectos on-time y on-budget: ~8%.

## 4. Escenarios — TABLAS por año × escenario (EBITDA USD; horizonte fin de 2029 = 3 años; EV/EBITDA run-rate de salida)

Definiciones comunes: métrica terminal = **EBITDA run-rate de salida a fin de 2029** (NOI de los edificios en
servicio − G&A en efectivo − costos de desarrollo; antes de SBC, que entra como dilución). Deuda neta de partida
ajustada **$3.532M** (ver ajustes). FCF = OCF − capex (incluye interés pagado, capex de obra, pagos CSA en efectivo,
colateral/cargos de Muskie y el 2% del fideicomiso Beowulf). Las convertibles se liquidan con principal en efectivo
(el indenture solo permite efectivo o combinación) y las resuelve el código con sus capped calls. Acciones: 501,5M
básicas + warrants (73,58M Google a $0,01, 2,84M a $1,925, 1,29M a $1,00) + dilución SBC/RSU del escenario + emisiones.

**Anclas de NOI (empresa/Raylan):** Lake Mariner año 1 completo ~$610-630M subiendo hacia ~$700M promedio del plazo
(escaladores); Hawesville 2028 $522M, 2029 $623M, 2030 $641M (8-K 14-dic). **Revenue FY2027 de mi base ~$740M** =
run-rate $450M + CB-5 desde ~marzo (~$190M) + Hawesville CB-1 (~$40M) + minería (~$20M) + passthrough — por DEBAJO del
consenso ($858M).

**BASE (p=0,55)** — lo contratado se entrega en fecha (CB-5 1T27, Hawesville 4T27-2T28) + **Muskie fase I de 300 MW
firmada a mediados de 2027 y entregada en 2S29** (la empresa apunta a 250-500 MW/año; firmó 378 MW en 2025 y 401 MW en
2026). Muskie cuesta ~$13,5M/MW ($4.050M + $350M de IDC), 85% deuda de proyecto.

| Año | Revenue | EBITDA | FCF | Emisión equity | Deuda neta fin | Acciones dil. (aprox) |
|-----|---------|--------|-----|----------------|----------------|------------------------|
| 4T26 | ~$95M (FY26 ~$250M) | ~+$15M (FY26 ~−$20M) | −$1.535M | 0 | $5.067M | 612M |
| 2027 | $740M | $469M | −$4.592M | 0 | $9.659M | ~625M |
| 2028 | $1.410M | $1.022M | −$3.681M | $1.400M a ~$12 (116,7M acc.) | $11.940M | ~755M |
| 2029 | $1.560M | $1.193M | −$1.331M | 0 | **$13.271M** | ~771M |

Run-rate de salida: NOI LM $670M + Hawesville $641M + Muskie 300 MW $450M − G&A $130M − desarrollo $20M =
**EBITDA $1.611.000.000**. FCF acumulado **−$11.139M**; deuda nueva $9.390M (Raylan $5.250M + Muskie $3.740M + revolver
$400M); repago $1.047M (amortización WULF Compute $825M + Raylan $222M). Salida **12x** → EV $19.332M − deuda neta
$13.271M = equity $6.061M / ~771M acciones (SBC/RSU 15%) → **~$7,87/acción**.

**BULL (p=0,15)** — todo en fecha + **Muskie 500 MW y expansión de Lake Mariner 162 MW firmadas en 2027 y entregadas a
fin de 2029**, múltiplo de activo estabilizado con backstop IG.

| Año | Revenue | EBITDA | FCF | Emisión equity | Deuda neta fin |
|-----|---------|--------|-----|----------------|----------------|
| 2027 | $760M | $469M | −$5.060M | 0 | $10.127M |
| 2028 | $1.430M | $1.022M | −$5.760M | $2.500M a ~$16 (156,25M acc.) | $13.387M |
| 2029 | $1.700M | $1.283M | −$3.626M | 0 | **$17.013M** |

Run-rate de salida: LM $670M + Hawesville $641M + Muskie 500 MW $750M + LM expansión $250M − G&A $140M − desarrollo
$20M = **EBITDA $2.151.000.000**. FCF acumulado **−$15.981M**; deuda nueva $13.097M; repago $1.047M; SBC 13%. Salida
**14x** (≈ cap rate 7,1%, el de la venta AWS→Blackstone) → EV $30.114M − $17.013M = equity ~$13.100M → **~$16,13/acción**
(la convertible 2030 convierte con principal en efectivo y capped call hasta $12,80; la 2031 queda cubierta hasta
$18,76; la 2032 a $19,94 no convierte).

**BEAR (p=0,30)** — LA TESIS FALLA por crédito del inquilino + costo de capital: el gasto de neoclouds se recorta,
**Fluidstack deja de pagar a mediados de 2028**; Google elige pagar el termination fee (~$2,6B, que cancela las notas de
WULF Compute) y Lake Mariner se re-alquila lento y barato (NOI run-rate $400M); Hawesville se entrega 6 meses tarde
con **$500M de sobrecosto** (Fluor cost-plus sin GMP) a cargo de la matriz; Muskie no consigue inquilino (~$500M de
colateral/cargos perdidos); la matriz emite **$1.100M a ~$5 (220M acciones)** para cubrir liquidez.

| Año | Revenue | EBITDA | FCF | Emisión equity | Deuda neta fin |
|-----|---------|--------|-----|----------------|----------------|
| 2027 | $700M | $445M | −$3.766M | 0 | $8.833M |
| 2028 | $760M | $540M | +$61M (incluye fee de Google $2.600M) | $1.100M a ~$5 | $7.672M |
| 2029 | $1.050M | $790M | +$296M | 0 | **$7.376M** |

Run-rate de salida: LM $400M + Hawesville $641M − G&A $110M = **EBITDA $931.000.000**. FCF acumulado **−$4.944M**;
deuda nueva $5.650M (Raylan + revolver); repago $3.250M (WULF Compute pagada con el fee de Google + amortización);
SBC/warrants CSA 20%. UNA sola penalidad de múltiplo: **9x** (≈11% de yield, coherente con un mercado que ya le cobra
10,25% a deuda garantizada del mismo activo) → EV $8.379M − $7.376M = equity ~$1.003M / ~897M acciones → **~$1,12/acción
(−89%)**. Cola peor NO modelada: Anthropic rescinde Hawesville por atraso antes de que rija el backstop → default de
Raylan con garantía de obra de la matriz.

**Cruce con la peor valuación real:** no es una cíclica con historia comparable (el negocio de leasing HPC existe desde
2025 y la serie anterior a 2021 es de IKONICS, ver §6); no hay "valle" propio con el cual anclar. La vara externa del bear
es el costo de la deuda garantizada (10,25%): un yield de EV de ~11% no es más severo que lo que el mercado de crédito ya
cobra.

**Reconciliación métrica obligatoria ↔ escenarios:** la métrica del arquetipo infra es la **cobertura del EV por el
margen contratado**: VP del NOI de los contratos durante su PLAZO (LM ~$700M × 10 años; Hawesville $16.429M de NOI en
el plazo según Raylan) **$10,1-10,9B** (descuento 9%-8%) − capex pendiente ($1,0B WULF Compute + ~$5,1B Hawesville +
~$0,3B CSA) = **$3,7-4,5B** → **cobertura 0,38-0,47** del EV económico ($9,6B). Equity "solo contratos, sin renovación
ni pipeline" = $3,7-4,5B − deuda neta $3,5B − VP del G&A ~$0,8B ≈ **$0 a $0,2B (~$0-0,3/acción)**. El base de los
escenarios ($7,87) está MUY por encima (>20%): la diferencia es **todo valor RESIDUAL** (el múltiplo terminal de 12x
capitaliza el NOI a perpetuidad, i.e. supone que Lake Mariner re-contrata en 2036-37 y Hawesville en 2048 a rentas
similares) **+ pipeline** (Muskie ~$0,9/acción en el base). Es defendible (los edificios tienen vida útil más larga que
los leases y la potencia es el activo escaso) pero NO está cubierto por contratos → baja la convicción.

## 4bis. Retorno — LAS DOS métricas (+ sensibilidad)

- **E[V] = 0,15·$16,13 + 0,55·$7,87 + 0,30·$1,12 = ~$7,08/acción.** E[V]/precio **0,71x** → **CAGR del valor esperado
  ≈ −10,6%/año** a 3 años.
- **Promedio ponderado de CAGR por escenario ≈ −17%/año** (bull +17,6%, base −7,4%, bear −51,7%).
- **Ambas muy por DEBAJO del hurdle satélite (15%)** y por debajo de cero. Pérdida permanente del bear: **−89%**.
- **Sensibilidad (la palanca es el múltiplo del base: ±1x = ±$2,1/acción):** base a 13x → E[V] $8,23 (−6,0%/a); a 14x →
  $9,38 (−1,8%/a); a 11x → $5,93 (−15,7%/a). Bear a 10x → E[V] $7,39 (−9,3%/a); bear con EBITDA $1.100M → $7,59 (−8,5%/a).
  Probabilidades 20/55/25 → E[V] ~$7,83 (−7,6%/a). **Ni con el base al múltiplo del bull el retorno esperado llega a cero.**

## 5. Futuro / invertibilidad

- **Arquetipo: infra** (revenue contratado a 10-20 años con soporte crediticio de Google). Riesgo remanente:
  **ingeniería/ejecución + financiamiento** (entregar Hawesville en fecha y costo; refinanciar 2030; firmar Muskie).
- **Primera inflexión verificable (≤24m):** CB-5 en renta (1T27) → Lake Mariner completo (438 MW, run-rate ~$730M de
  renta); luego **CB-1 de Hawesville en renta (4T27)**. Validación de terceros: Google (backstop, Aa2/AA+), Anthropic
  (inquilino), Fluor (EPC), $5.250M colocados en un mercado difícil.
- **Financiación al hito:** lo CONTRATADO está financiado (Lake Mariner ~97% del capex asegurado según la empresa;
  Hawesville: "We do not need additional equity to complete Hawesville", CEO). Lo NO contratado (Muskie ~$4,4B por 300
  MW, ~$0,7-1,4B de equity) no tiene financiación; el ESA de Muskie además exige colateral y cargos ANTES de tener
  inquilino.
- **Tracción 4** (revenue recurrente de leasing HPC: $63,0M en el 3T, 270 MW en renta en dic-2026), con contraparte
  no-IG (Fluidstack, Core42, Anthropic) mitigada por Google.
- **Supuesto crítico no verificado:** que el NOI contratado se capitalice a ≥12x al estabilizarse (cap rate ≤8,3%) aun
  con inquilinos no-IG, leases de 10 años en Lake Mariner y deuda al 8,5-10%; y que Fluidstack pague (o Google asuma).
- **Test de atraso:** FALLA en Hawesville (ver §2); Lake Mariner aguanta.

## 6. Riesgos / red flags

- **Apalancamiento:** principal pro forma ~$10,98B contra EBITDA contratado run-rate 2030 ~$1,18B (**~8,6x deuda neta/
  EBITDA a fin de 2029 en lo contratado**); interés a cargo de WULF ~$650M/año desde 2028; muro 2030 (~$2,9B).
- **Crédito del inquilino:** Fluidstack (venture-backed, no-IG) = 378 MW; Anthropic no-IG hasta BBB+; el backstop de
  Google de Hawesville solo rige desde el último data hall, se extingue si Anthropic llega a BBB+, y la rescisión por
  atraso NO lo activa; el termination fee de Google está topeado.
- **Dilución:** acciones +19,8% en 12 meses; ATM agotado; SBC $215,4M en 9m (33,1M RSUs otorgadas en 2026; 32,8M sin
  devengar); 73,58M penny warrants de Google; pagos CSA de hasta $656,25M que pueden pagarse en Google Warrants.
- **Partes relacionadas / gobierno:** ground lease de Lake Mariner con un arrendador controlado por el management (los
  edificios revierten al arrendador al vencer los 35 años); lease de Cayuga a 80 años con parte relacionada; oficina en
  Jackson Hole con parte relacionada; compra de Beowulf E&D (parte relacionada) con **fideicomiso financiado con el 2%
  del capex anual** para personas ligadas a Beowulf; contribuciones de hasta $13M/año a la fundación de la empresa.
- **Muskie (pasivos sin inquilino):** colateral ESA $435,9M (tras la KPSC) + LOA hasta $320,2M; **cargos de hasta
  $465,4M** sobre la obra de generación de Kentucky Power; $100M de créditos a clientes residenciales; cargos mínimos
  mensuales desde el in-service (no antes de oct-2028); $50M diferidos (may-2027) + $90M contingentes.
- **Construcción:** Fluor cost-plus sin GMP; OFCI de ~$1,2B (80% comprometido); ambientales en sitio industrial.
- **Interés minoritario de Hawesville:** 6,8% con put a monto FIJO no revelado (pasivo desconocido).
- **DATOS / pack (brechas):** (a) `pasivos_tags_propios` $5.725M NO son pasivos adicionales: es el principal total de la
  MISMA deuda (notas $3.200M + convertibles $2.525M); sumarlo duplicaría. La brecha real es el descuento no amortizado
  ($492,7M). (b) La deuda dimensional del pack está COMPLETA a valor contable ($5.232,3M = 3.032,1 + 1.627,3 + 81,3 +
  491,5). (c) Acciones: el pack usa 501,5M e ignora 73,58M penny warrants + 32,8M RSUs. (d) Las series históricas
  2017-2020 (revenue, márgenes, EBITDA proxy, D&A, inventarios, intangibles, dividendos 2014) son de **IKONICS** (el
  registrante anterior del CIK 1083301), no de TeraWulf → inútiles para normalizar. (e) FCF/runway del pack sobre FY2025
  y sin separar capex financiado por proyecto. (f) Caja restringida ($753,2M) y la cuenta a cobrar de Abernathy fuera de
  la liquidez. (g) SIC 6199 no describe el negocio. (h) La emisión de Raylan ($5.250M) es posterior al balance.
- **Brecha informativa:** la caída de −67% la explico con evidencia de prensa, no con múltiplos fecha-a-fecha; no
  verifiqué los múltiplos de los comparables (CIFR/HUT/CORZ/APLD) con fuente primaria; el costo TOTAL de Hawesville
  (~$6,2B) lo infiero: el 8-K del 14-dic da un presupuesto de construcción de ~$4.765M (con contingencia, SIN
  intereses, DSRA, pagos CSA ni fees), a lo que sumo IDC, DSRA, CSA, fees y la compra del sitio.

## 7. COMPROMISOS

- **Escenarios (horizonte 3 años, fin de 2029; métrica = EBITDA run-rate de salida en USD; EV/EBITDA):**
  - **bull:** $2.151.000.000 × 14,0 · **p=0,15** · ancla `mega_ontime_onbudget` (~8%). Fundamento: el bull exige
    entregar Hawesville en fecha y costo + firmar, financiar y entregar Muskie 500 MW y la expansión de Lake Mariner
    antes de fin de 2029; la tasa base de megaproyectos on-time/on-budget es ~8% y la subo a 15% porque WULF entregó
    Lake Mariner por fases dentro de su guía de costo ($8-10M/MW) y de calendario (CB-4 en 4T26), sin pasar 2x la tasa
    base. Flujos: FCF acumulado −$15.981M; deuda nueva $13.097M; repago $1.047M; emisión $2.500M a ~$16 (156,25M
    acciones); SBC 13%; sin distribuciones. Valor ~$16,13.
  - **base:** $1.611.000.000 × 12,0 · **p=0,55**. Fundamento: juicio propio, confianza media — lo contratado está
    financiado (Hawesville sin equity adicional; Lake Mariner ~97% del capex asegurado) y respaldado por Google, y la
    empresa firmó ~400 MW por año en 2025 y 2026, por lo que una firma de 300 MW en Muskie en 2027 es el camino central;
    el 12x (8,3% de yield) refleja inquilinos no-IG frente al 7% de los shells de Amazon. Flujos: FCF acumulado
    −$11.139M; deuda nueva $9.390M; repago $1.047M; emisión $1.400M a ~$12 (116,7M acciones); SBC 15%. Valor ~$7,87.
  - **bear:** $931.000.000 × 9,0 · **p=0,30**. Fundamento: juicio propio, confianza baja — el modo de falla (inquilino
    no-IG que deja de pagar en un recorte del gasto en neoclouds, sobrecosto de obra y equity emitido en el valle) no
    tiene muestra limpia; lo anclo en que BI recortó 40% el gasto proyectado en neoclouds, en que Fluidstack es una
    startup sin grado de inversión con 378 MW, y en el precedente de los mineros apalancados en 2022 (Core Scientific
    en Chapter 11). Flujos: FCF acumulado −$4.944M (incluye el termination fee de Google de ~$2.600M); deuda nueva
    $5.650M; repago $3.250M; emisión $1.100M a ~$5 (220M acciones); SBC/warrants 20%. Valor ~$1,12.
- **Retorno:** E[V] ~$7,08 vs precio $9,92 (0,71x) → **CAGR del valor esperado ≈ −10,6%/año**; promedio ponderado de
  CAGR ≈ −17%/año; ambos por debajo del hurdle satélite 15%. Pérdida permanente del bear −89%.
- **Ajustes del balance de hoy (fuera del FCF):**
  - Descuento no amortizado de la deuda (principal $5.725,0M vs valor contable $5.232,3M): +$492,7M de deuda económica.
  - Pasivos de la compra de Muskie: $50,0M diferidos (mayo-2027) + $90,0M contingentes reconocidos: +$140,0M.
  - Cuenta a cobrar por la venta de Abernathy: $272,8M (cobro $150M antes del 31-dic-2026 y ~$130M antes del 30-abr-2027).
  - Caja restringida $753,2M menos $295,3M de colateral de cartas de crédito de Muskie: +$457,9M de caja que fondea IDC/DSRA/obra de WULF Compute.
  - (Los $1.088,2M de "warrant liabilities" NO son deuda: son los 73,58M penny warrants de Google, que van como acciones.)
- **Falsador principal (DURO, vara económica, calibrado, NO disparado):** **revenue FY2027 < $620M** (XBRL `revenue`
  del 10-K FY2027; mi base $740M, consenso $858M; con el run-rate de $450M de dic-2026 solo se queda debajo si CB-5 se
  atrasa más de dos trimestres o Fluidstack deja de pagar). Fecha límite 2028-03-15. Consecuencia RECORTE_50.
  - secundario (DURO): **revenue FY2028 < $1.100M** (base $1.410M; bear ~$760M) → Hawesville o Fluidstack fallaron. Fecha 2029-03-15.
  - secundario (BLANDO, hito de tercero): Hawesville CB-1 sin inicio de renta de Anthropic al 2028-03-31 (objetivo 4T27).
  - secundario (BLANDO, compuesto): antes del 2028-06-30 WULF emite más de $1.500M de equity a precio promedio < $8
    **O** las acciones básicas superan 700M → la expansión se financia con dilución de valle.
  - secundario (BLANDO): default de pago de Fluidstack o activación del backstop de Google en Lake Mariner (8-K).
- **Clasificación: SATÉLITE** (riesgo de ingeniería/ejecución y financiamiento; lo contratado está financiado al hito;
  tracción 4 con contraparte no-IG). Hurdle 15%.
- **Arquetipo: infra.** Métrica obligatoria: cobertura del EV por el margen contratado (VP del NOI de contratos en su
  plazo neto de capex pendiente / EV), rango **0,38-0,47** (extremo desfavorable 0,38). Financing gap (no comprometido):
  ~$4.400M de Muskie fase I.
- **Instrumentos:** convertible 2030 $500M (2,75%, conversión $8,48, 58,96M acciones, capped call $12,80, convertible hoy
  por el gatillo de precio); convertible 2031 $1.000M (1%, $12,43, 80,46M acciones, capped call $18,76); convertible 2032
  $1.025M (0%, $19,94, 51,41M acciones, sin capped call informado); todas en la deuda del balance y liquidables en efectivo
  o combinación a elección de WULF. Warrants: Google 73,58M a $0,01; octubre-2022 2,84M a $1,925; "Dollar" 1,29M a $1,00
  (vencen 31-dic-2026). Pagos CSA a Google hasta $656,25M, pagables en Google Warrants (términos no publicados).
- **Factores/drivers:** ai_datacenter_capex (primario, 1,0: todo el revenue futuro son leases a labs/neoclouds de IA) +
  costo_de_capital (0,5: deuda de $11B a 7,75-10,25% y refinanciación 2030). Correlaciona con IREN, CIFR, CORZ, APLD, GLXY.
- **Variant perception:** el consenso (revenue FY27 $858M / FY28 $1,74B; precio objetivo promedio ~$24, mínimo $14) y el
  mercado ($9,92) discrepan entre sí; yo estoy más cerca del mercado y algo más abajo: (1) mi revenue FY27 ($740M) sale
  de la matemática del run-rate de Lake Mariner y queda bajo el consenso; (2) por acción hay que usar ~612M acciones
  (penny warrants de Google + RSUs), no 501,5M; (3) los contratos durante su plazo cubren solo 0,38-0,47 del EV: el equity
  es el valor residual + el pipeline, apalancado ~8-9x. El precio ya paga lo contratado a ~14x. Se resuelve con el 10-K
  FY2026 (feb-mar 2027: CB-5 y run-rate), la entrega de CB-1 de Hawesville (4T27) y la firma (o no) de Muskie en 2027.
- **Checkpoint 12m:** revenue FY2027 (al 2027-12-31) ~$740.000.000.
- **Convicción: 0,30** (el contratado es real y financiado, pero el retorno esperado es negativo con el múltiplo como
  palanca dominante — ±1x en el base = ±$2,1/acción — y la caída de −67% no está explicada fecha-a-fecha).
- **Zona esperada:** el precio ($9,92) está POR ENCIMA del valor esperado (~$7,08): fuera de zona de compra; el valor del
  base (~$7,87) también queda debajo del precio.


---

<!-- ASPI: data/goteo/cola/ASPI-d4bfd80da0f0/memo.md -->

# MEMO DE INVERSIÓN — ASP ISOTOPES (ASPI) · deep goteo-fiel · 2026-12-22

**Frescura:** 10-Q 3T26 (período 2026-09-30, accn 0001193125-26-463698, presentado 2026-11-16, LEÍDO completo:
balance, flujo, notas de deuda, convertibles, adquisiciones, segmentos, liquidez, hechos posteriores); 10-K FY2025
(accn 0001193125-26-151294); 8-K/EX-99.1 del 4-ago-2026 (carta al accionista con metas 2031); 8-K 1.01/2.03 del
20-ago-2026 (enmienda SBSA + put); S-4/A de ENDRA del 16-dic-2026 (reservas Sproule de Renergen, PV-10, fecha límite
de la fusión); los seis 8-K posteriores al 10-Q (abajo); Forms 4 de nov-dic 2026; serie semanal de precios de Yahoo
(1 año). Data pack 2026-12-22. La evidencia central tiene 36 días (10-Q) y ≤1 día (8-K del 21-dic).

**Barrido de eventos materiales posteriores al último periódico (cito o descarto CADA UNO):**
- **8-K 2026-12-21 (7.01):** Tetra4 completó el tie-in de todos los pozos de Fase 1 (nameplate ~3 MMscf/d de gas crudo
  → ~2.500 GJ/d de LNG y ~70 Mcf/d de helio líquido); helio líquido estable desde oct-26, primeras entregas "en los
  próximos días". Contratado: ~75% del LNG de Fase 1 (take-or-pay 5-8 años) y ~15% del helio de Fase 1 (take-or-pay
  5 años a más de $600/Mcf). Fase 2: plan final en 1S27 y decisión de optimización a fines del 2T27; DFC con
  aprobación CONDICIONAL de hasta $500M y SBSA "dispuesto a considerar" $250M. **Material: es el hito operativo de
  Renergen y fija el calendario de Fase 2 (se corrió: la carta de ago-26 decía arrancar la construcción en 2S26).**
- **8-K 2026-12-18 (7.01):** seis patentes PROVISORIAS de radioteranósticos (VHH, TROP2/CD146/CD38) de PET Labs Global;
  primeros datos de imagen en humanos esperados en 1S27. Material solo como opcionalidad biotech; sin impacto en el
  puente (no hay revenue ni costo estimable). Lo descarto del valor y lo cuento en la quema corporativa.
- **8-K 2026-12-04 (7.01):** primer lote "tamaño comercial" de Si-28 terminado, enviado a un LABORATORIO de EE.UU. para
  un estudio de conductividad térmica (no es una venta de volumen); dos lotes más en 12 semanas; reconoce demoras por
  componentes OEM. Material para la credibilidad de la plataforma ASP, pero NO es revenue comercial de isótopos.
- **8-K 2026-12-02 (8.01):** asamblea anual postergada al 21-dic-2026 por problemas de impresión/envío de proxies. La
  asamblea solo vota directores y auditor (DEF 14A del 24-nov): no hay aumento de capital autorizado ni split inverso
  en agenda. Descartado (no material para la tesis).
- **8-K 2026-12-01 (7.01):** nuevo CEO (Dr. Stuart Lake) y CFO de Renergen; grant inductivo de 400.000 acciones.
  EX-99.2: el CEO de ASPI cambia 100% de su salario 2027 por acciones restringidas valuadas a **$1,43 (cierre del
  27-nov-2026)**; el COO 50%; directores 1/3-50%. Material como señal y como dilución chica adicional (acciones a $1,43).
- **8-K 2026-08-04 (2.02/7.01):** carta al accionista: PET Labs revenue FY2026 ~$14M (vs $6M en 2025) y "objetivo" de
  $50-100M de EBITDA en 2031; Renergen Fase 1 >$27M de revenue anualizado a $15-18/GJ y $600/Mcf; Fase 2 ~13x la
  Fase 1, ~44 meses de construcción, >$360M de revenue a nameplate; meta de grupo >$300M de EBITDA en 2031.
  **Es la guía/aspiración de la empresa: la uso como referencia externa de lo que el management promete, no como base.**
- **No hubo emisión de acciones, ATM ni 424B posteriores al 10-Q** (revisé el índice de EDGAR: el S-3ASR es del
  16-jul-2026; no hay suplemento 424B en 2026). Tickeron menciona un "ATM"; no lo encontré en filings → no verificado.

---

## 1. Negocio y posición

ASPI es hoy un **holding de cuatro negocios en etapas muy distintas**, no una empresa de enriquecimiento con ventas:
(a) **Radiofarmacia** (PET Labs 51% en Sudáfrica + ECNP 100% y Numed 60% en EE.UU.): el ÚNICO negocio con revenue
recurrente y margen bruto positivo (margen bruto de radiofarmacias 38% en el 3T26 y 44% en 9M26, según el MD&A del
10-Q). (b) **Helio + LNG (Renergen, adquirida el 6-ene-2026 por 14,27M acciones; 94,5% de Tetra4)**: Fase 1 recién
llega a nameplate; en el 3T26 el segmento facturó $0,87M con margen bruto −96% y pérdida operativa de $10,4M. (c)
**Isótopos enriquecidos** (Si-28, Yb-176, C-14 por tecnologías ASP/QE en Pretoria): el 10-Q dice textual que **no
generaron ningún revenue por venta de isótopos enriquecidos** al 30-sep-2026, tres años después de las primeras plantas.
(d) **QLE** (combustible nuclear: HALEU con TerraPower — préstamo condicional de $20M netos y acuerdos de suministro de
hasta 150 t de HALEU 2028-2037 — y JV con Necsa en Pelindaba): sin permiso para enriquecer U-235, sin planta comercial.

**Captura de valor.** En radiofarmacia la captura es local/regional (licencias, logística de vida media corta, cercanía
al hospital) — un negocio de nicho decente pero chico. En helio, Renergen tiene un recurso raro (concentración de helio
>3% vs <0,5% típico, declaración del 10-Q) y un derecho de producción único en Sudáfrica: si produce, el valor queda en
el dueño del recurso, no en el cliente, mientras dure la escasez. En isótopos y HALEU la captura depende de que la
tecnología funcione a escala comercial — pregunta todavía abierta (ingeniería). **El "cuello" del pack (SWU/LEU) es el
negocio MENOS avanzado de ASPI**: el valor de los próximos 5 años lo definen Renergen y la radiofarmacia, no el SWU.

**Respuesta de la oferta (helio).** La tesis de precio de helio se apoya en un shock de oferta 2026: QatarEnergy paró
Ras Laffan (force majeure desde mar-2026) con daños de años, Rusia restringió exportaciones hasta fin de 2027 y China
también (carta de ago-26 + prensa de mar-abr 2026, vigencia no comprobada). La oferta responde: Qatar se repara, hay
proyectos nuevos de helio (Tanzania, Canadá, EE.UU.) y el helio de contrato se mueve mucho menos que el spot (Fitch:
+20-40% en renegociación, vs spot ×2). **Contrafáctico:** si Qatar vuelve en 2028-29, el precio de contrato largo
puede volver a ~$400/Mcf (el nivel pre-conflicto que cita la propia empresa) — y la Fase 2 se decide justo en el pico.

**Qué paga el mercado.** EV corregido ~$377M (ver §3) por un grupo con revenue TTM continuo ~$16,5M y EBITDA TTM
≈ −$118M. No hay "normalizado": la serie histórica de EBITDA es toda negativa (récord FY2024 −$26M; FY2025 −$58M) →
cualquier EBITDA positivo es EXPANSIÓN, no normalización. **Reinversión:** el grupo despliega ~$100M/año de caja en
cuatro frentes a la vez, financiado con acciones (40,6% de dilución realizada en 12 meses); el retorno incremental
de ese capital todavía no se observó en ningún segmento salvo la radiofarmacia.

**Comparables.** No hay un comparable directo del holding. Por pieza: Centrus (LEU) es el comparable del cuello SWU,
pero QLE está años detrás (sin licencia); Renergen fue valuada por la propia ASPI en **$125M** al adquirirla (contraprestación
contable ene-2026: $92,9M en acciones + préstamo de $32,1M) y en **~$365M** por el precio del private placement de
Noble Africa ($6,57/unidad × 55,5M unidades de ASPI; negociado, SIN fairness opinion, con Lucid como asesor de ENDRA Y
agente colocador). No verifiqué múltiplos de radiofarmacias ni de productores de helio listados → **los múltiplos de
salida de abajo son juicio propio, confianza baja**, y eso baja la convicción.

## 2. Funding y calidad financiera (POR FLUJO, disponibilidad real)

- **Quema 9M26 (operaciones continuas):** flujo operativo −$65,3M (−$66,4M total con discontinuadas) y capex −$13,6M
  → **FCF 9M ≈ −$78,9M (~−$105M anualizado)**. El SBC fue $18,6M en 9M (no caja, pero se paga en acciones).
- **Caja:** $201,7M de caja y equivalentes al 30-sep-2026 (bajó de $279,6M + $47,7M de inversiones de corto plazo a fin
  de 2025) + $20,9M restringidos (de los cuales $14,0M son colateral del préstamo SBSA). $28,0M están en subsidiarias
  extranjeras. **La caja vino de emisiones, no de la operación:** en 2025 ASPI levantó ~$302M en tres emisiones ($6,65,
  $8,00 y $12,25/acción) más los convertibles de QLE.
- **Deuda en balance $53,0M, casi toda CORRIENTE por DEFAULT, no por calendario:** Tetra4 está en default con el DFC
  ($21,7M; no registró la servidumbre ni entregó estados auditados), incumple los covenants financieros (a)-(d) del IDC
  ($8,3M) desde feb-2026, y eso dispara el cross-default del préstamo SBSA ($14,1M, vence ago-2027; SBSA exigía
  waivers por escrito antes del 30-nov-2026 — no encontré evidencia de que se hayan obtenido → no verificado). El DFC
  "informalmente" indicó disposición a extender plazos. AIRSOL ($2,7M) se pagaba el 30-nov-2026.
- **Pasivo FUERA de la deuda del pack: convertibles de QLE.** Principal $80,6M + intereses devengados $5,6M (valor
  razonable $85,9M al 30-sep), vencen nov-2030, convierten en acciones de QLE (no de ASPI) al 80% del precio de un
  listing de QLE, con cap. Es un reclamo senior sobre el valor de QLE: lo trato como instrumento senior de $86,2M.
- **Contingencias:** put de MGE sobre su 5,5% de Tetra4 a no menos de ZAR 550M ×1,035 (~$33M) si ocurre un "Put Option
  Event"; put de SBSA sobre 1,55M acciones de ASPI pignoradas (recompra a VWAP del JSE si hay default; ~$4M a precio de
  hoy); compromiso con la Comisión de Competencia (fideicomiso HDP/trabajadores con 5% de Tetra4 → Renergen baja a 89,5%).
- **Fuentes REALMENTE disponibles:** solo la caja. No hay revolver, no hay ATM vigente. La deuda de Fase 2 (DFC $500M +
  SBSA $250M) **NO está comprometida**: "No binding definitive agreements have been executed with respect to either
  facility" (10-Q). El préstamo TerraPower ($20M netos) exige licencias para enriquecer uranio que no tiene. El
  private placement de Noble ($50M brutos, ~$30M de terceros) depende de cerrar la fusión con ENDRA (fecha límite
  movida al 31-dic-2026 en el S-4/A; la asamblea de ENDRA todavía sin fecha al 16-dic) → no la cuento.
- **Runway real:** $201,7M / ~$105M ≈ **23 meses** sobre caja bruta (≈17 meses neto de la deuda en default), ANTES de
  cualquier capex de Fase 2. El runway del pack (51 meses) usa el FCF FY2025 (−$47,4M, con Skyline y sin Renergen) y
  es engañoso. El management dice que la caja alcanza "at least the next 12 months ... and beyond" y que "will need to
  raise substantial additional capital".

## 3. Valuación que exige el precio

- **Precio $2,82; −67% desde el máximo de 52s ($8,60, ene-2026 tras cerrar Renergen) y +182% desde el mínimo ($1,00,
  24-nov-2026).** Market cap $439,5M (155,8M acciones, portada del 10-Q al 16-nov).
- **EV corregido ≈ $377M** = $439,5M + deuda $53,0M + convertibles QLE $86,2M − caja $201,7M (el EV del pack, $291M,
  omite los convertibles de QLE).
- **Múltiplos:** P/E n/s (pérdida neta). EV/EBITDA TTM n/s (op income TTM −$124,6M + D&A ~$6,9M ≈ −$117,7M). EV/ventas
  TTM de operaciones continuas ≈ **23x** (revenue TTM continuo ≈ $16,5M = 9M26 $14,4M + 4T25 continuo ~$2,1M). EV/ventas
  NTM ≈ 6,4x contra el consenso FY2027 ($58,65M) y ≈ 8,0x contra mi base FY2027 ($47M). El ev_revenue del pack (12,2x)
  usa un FY2025 de $23,8M que incluye **$18,2M de Skyline** (construcción en Hong Kong, desconsolidada el 29-mar-2026).
- **Qué descuenta (expectations investing):** con los flujos de mi base (dilución y deuda incluidas), para rendir **0%
  anual a 5 años** el precio exige un revenue de régimen al cierre de 2031 de ~$398M a 3,35x (≈2,1x mi base de $193M),
  o — dicho como probabilidad — una **P(bull) implícita ≈ 31%** manteniendo la proporción base/bear. Para el hurdle de
  20% exige ~$873M de revenue de régimen (≈ P(bull) 91%). Hace falta que Fase 2 se construya a tiempo Y que el helio
  siga caro Y que los isótopos/QLE agreguen; con la tasa base de megaproyectos (8% on-time/on-budget) eso es exigente.

## 4. Escenarios — horizonte 5 años (cierre 2031), MISMA métrica en los tres

**Métrica terminal:** revenue consolidado **de régimen** al cierre de 2031 (= capacidad instalada operando a régimen
≈ FY2032E). Uso revenue (no EBITDA) porque el bear tiene EBITDA negativo y el múltiplo de EBITDA no está definido ahí;
publico el margen EBITDA (ex-SBC; el SBC se refleja en la dilución) que justifica cada múltiplo. Punto de partida común:
caja neta $148,7M (caja $201,7M − deuda $53,0M al 30-sep-2026), 155,8M acciones, y el reclamo senior de los
convertibles de QLE ($86,2M) restado en los tres. El FCF acumulado incluye el 4T26 (~−$27M) y es SOLO flujo futuro.

**BASE (p=0,48) — "sobrevive, pero la dilución se come el valor":** Fase 1 a nameplate desde 2027; Fase 2 FASEADA
(módulo 1 ≈ 1/3 de la escala, ~$420M de capex, FID 2028 con ~$300M de deuda senior DFC/SBSA) entrando en rampa en 2031;
helio de contrato largo normaliza a ~$450-500/Mcf; radiofarmacia ~$45M de revenue (~21% CAGR desde ~$17M run-rate) con
22% de EBITDA; isótopos con ventas comerciales chicas (~$15M); QLE listada/escindida, sin HALEU comercial (opción ~$80M).

| FY | Revenue | EBITDA ex-SBC | FCF | Emisión (USD / acciones) | Deuda nueva | Caja neta (pre-QLE) | Acciones |
|----|---------|---------------|-----|--------------------------|-------------|---------------------|----------|
| 2026E | $20M | −$100M | −$27M (4T) | — | — | $122M | 157M |
| 2027E | $47M | −$60M | −$90M | $150M / 60M a $2,50 | — | $182M | ~221M |
| 2028E | $62M | −$40M | −$170M (capex F2 −$100M) | $100M / 40M | $50M | $112M | ~266M |
| 2029E | $80M | −$25M | −$205M (capex F2 −$150M) | $100M / 40M | $130M | $7M | ~312M |
| 2030E | $100M | −$5M | −$170M (capex F2 −$130M) | $50M / 20M | $100M | −$113M | ~340M |
| 2031E | $140M (régimen $193M) | +$25M (régimen $58M) | −$65M | — | $20M | −$178M | ~379M |

Revenue de régimen $193M = Fase 1 $25M + módulo 1 de Fase 2 $108M + radiofarmacia $45M + isótopos $15M; EBITDA de
régimen $58M (30%) = Renergen $70M + radiofarmacia $10M + isótopos $3M − corporativo $25M. Salida **3,35x revenue
(≈11x EBITDA de régimen, incluye la opción QLE)** → EV $646,5M (Renergen $70M×7 = $490M + radiofarmacia $10M×12 =
$120M + isótopos $40M + QLE $80M − corporativo capitalizado $85M). FCF acumulado −$727M; emisiones $400M (160M
acciones a ~$2,50); deuda nueva $300M; SBC +20% acumulado. Equity = $646,5M − $178,3M − $86,2M = $382M / 379M acciones
→ **~$1,01/acción**.

**BULL (p=0,12) — "la tesis del management, con haircut":** Fase 2 completa financiada en 2027 (DFC ~$535M + SBSA $250M
≈ $800M), producción desde 2030 y cerca de nameplate a fin de 2031; helio ~$550/Mcf e hidrocarburos ~$14/GJ;
radiofarmacia ~$90M; isótopos comerciales ~$40M; QLE con primeras ventas de HALEU (~$40M).

| FY | Revenue | EBITDA ex-SBC | FCF | Emisión | Deuda nueva | Caja neta (pre-QLE) |
|----|---------|---------------|-----|---------|-------------|---------------------|
| 2027E | $60M | −$40M | −$150M | $200M (~44M a ~$4,5) | — | $172M |
| 2028E | $95M | −$10M | −$330M | $180M (~21M a ~$8,5) | $200M | $22M |
| 2029E | $140M | +$20M | −$380M | — | $350M | −$358M |
| 2030E | $260M | +$90M | −$260M | — | $250M | −$618M |
| 2031E | $420M (régimen $554M) | +$170M (régimen $243M) | −$30M | — | — | −$648M |

Revenue de régimen $554M (Fase 1 $30M + Fase 2 $354M + radiofarmacia $90M + isótopos $40M + QLE $40M), EBITDA de
régimen $243M (44%). Salida **4,8x revenue (≈10,9x EBITDA, incluye la opción QLE ~$400M)** → EV $2.659M (Renergen
$228M×8 = $1.824M; coherente en orden de magnitud con el PV-10 probado de Sproule — gas $106,6M + helio $666,7M, 100%,
antes de impuestos, neto de capex futuro, feb-2026). FCF acumulado −$1.177M; emisiones $380M (63,3M acciones);
deuda nueva $800M; SBC +15%. Equity = $2.659M − $648,3M − $86,2M = $1.925M / 252,0M → **~$7,64/acción**.

**BEAR (p=0,40) — "la tesis FALLA":** Fase 2 nunca consigue deuda vinculante (o los acreedores de Tetra4 aceleran);
Fase 1 opera por debajo de nameplate como en 2022-26 (~$18M de revenue, helio ~$400/Mcf); isótopos sin revenue
material; QLE sin licencia ni planta; solo queda la radiofarmacia (~$30M, 15% EBITDA). Anclado al PISO REAL: la empresa
NUNCA tuvo EBITDA positivo (FY2024 −$26M, FY2025 −$58M, 9M26 ≈ −$94M GAAP) — el bear no supone rentabilidad.

| FY | Revenue | EBITDA ex-SBC | FCF | Emisión | Caja neta (pre-QLE) |
|----|---------|---------------|-----|---------|---------------------|
| 2027E | $30M | −$70M | −$80M | $80M (~53M a ~$1,50) | $122M |
| 2028E | $36M | −$40M | −$78M (incl. put MGE −$33M) | $70M (~72M a ~$0,97) | $114M |
| 2029E | $42M | −$20M | −$25M (recortes) | — | $89M |
| 2030E | $46M | −$12M | −$18M | — | $71M |
| 2031E | $50M | −$8M | −$12M | — | $59M |

Salida **1,5x revenue** (radiofarmacia ~2x sus $30M + Fase 1 ~0,8x sus $18M; EBITDA consolidado ≈ −10%) → EV $75M.
FCF acumulado −$240M; emisiones $150M (125M acciones); sin deuda nueva; SBC +10%. Equity = $75M + $58,7M − $86,2M =
$47,5M / 308,9M → **~$0,15/acción (−95%)**. **Cruce con la peor valuación real:** en el mínimo de $1,00 (24-nov-2026)
el EV fue ~$93M ($156M de market cap + $53M de deuda + $86M de convertibles QLE − $202M de caja) ≈ 5,6x el revenue TTM
continuo de esa fecha (~$16,5M). Mi bear (1,5x) está por DEBAJO de ese valle a propósito: en nov-26 el mercado todavía
pagaba por opciones vivas (Fase 2, isótopos, QLE) que en el bear están muertas; si en cambio el bear valiera el
múltiplo del valle (5,6x × $50M = $280M de EV), el valor bear sería ~$0,82 — lo publico como sensibilidad. Si los
convertibles de QLE no tuvieran recurso más allá de QLE (que en el bear vale poco), el bear sería ~$0,25.

**Reconciliación métrica obligatoria ↔ escenarios.** Arquetipo pre_revenue (en la tesis: los negocios que definen el
valor — Fase 2, isótopos, HALEU — no tienen revenue): la métrica obligatoria es el **funding gap** y la P(éxito)
implícita vs razonada. Funding gap hasta el breakeven de caja del grupo SIN Fase 2: ~$250M (quema base 2027-31 ~$280M +
4T26 − caja neta usable, con colchón por los defaults); CON el módulo 1 de Fase 2: ~$700M (de los cuales ~$300M deuda).
P(bull) implícita 31% (0%/año) a 91% (hurdle 20%) vs P(bull) razonada 8-15% → el precio implica MÁS éxito del razonado.
El E[V] de los escenarios ($1,46) y el valor de la suma de partes de HOY (~$2,3/acción: caja neta pos-QLE ~$63M +
radiofarmacia ~$50M + Renergen ~$175M entre la contraprestación de $125M y el PV-10 desarrollado + isótopos ~$50M + QLE
~$100M + inversiones ~$43M − overhead capitalizado ~$120M → ~$361M) difieren porque los escenarios cargan 5 años de
quema y dilución: la diferencia ES la tesis (el capital que falta se emite a precios bajos).

## 4bis. Retorno — LAS DOS métricas (+ sensibilidad)

- **E[V] = 0,12×$7,64 + 0,48×$1,01 + 0,40×$0,15 = ~$1,46/acción.** E[V]/precio = 0,52x → **CAGR del valor esperado
  ≈ −12,3%/año** a 5 años.
- **Promedio ponderado de CAGR por escenario ≈ −23,9%/año** (bull +22,0%, base −18,6%, bear −44,1%).
- **Ambas muy por debajo del hurdle de 20% (especulativa).** Pérdida permanente del bear: −95%. Solo el bull supera el
  hurdle, y apenas (+22%).
- **Sensibilidad:** con emisiones de la base a $4 en vez de $2,50 → E[V] ~$1,57; bull a 6x revenue (EV $3,3B) → E[V]
  ~$1,78; probabilidades 20/45/35 → E[V] ~$2,03 (−6,3%/año); bear al múltiplo del valle real (5,6x) → E[V] ~$1,73. **El
  E[V] recién iguala el precio con P(bull) ≥ ~31%.** Para el hurdle, compra ≈ $0,59 (E[V]/1,2^5).

## 5. Futuro / invertibilidad

- **Riesgo remanente: ingeniería** (enriquecer a escala comercial — compresores del Si-28, láseres/vasija continua del
  Yb-176 — y construir una Fase 2 de >$1.000M) más comercial (contratos largos de helio a precio alto).
- **Primera inflexión verificable (≤12 meses):** Fase 1 entregando helio y LNG a nameplate (revenue trimestral de Helio
  y LNG ≥ ~$6M y margen bruto positivo del segmento) + **firma de deuda senior vinculante de Fase 2** (decisión a fines
  del 2T27). Validación de tercero: DFC/SBSA firmando, offtakers de helio take-or-pay.
- **Financiación del camino:** el camino al hito de Fase 2 NO está financiado (deuda condicional, sin equity comprometido
  más allá de la caja); el grupo quema ~$100M/año y la caja alcanza ~23 meses. Toda inflexión posterior requiere
  emisiones.
- **Tracción (0-4): 2** — contratos take-or-pay reales pero chicos para Fase 1 (75% del LNG, 15% del helio), acuerdos de
  suministro HALEU con TerraPower sujetos a condiciones, contratos de Si-28/C-14 declarados por la empresa sin volumen
  facturado. La radiofarmacia (revenue recurrente) no valida la tesis de enriquecimiento/helio.
- **Test de atraso ("todo sale bien pero 2 años tarde"):** Fase 2 produciendo en 2033 en vez de 2031 → ~2 años extra de
  quema del grupo (~$50-80M/año) + escalamiento de capex → ~$150M más de equity a ~$2,50 (+60M acciones, +16%) y el valor
  por acción del bull cae ~25% (CAGR del bull bajo 15%). No es quiebra del holdco (la deuda de proyecto está en Tetra4),
  pero ASPI está expuesta por el préstamo intragrupo a Renergen (hasta $200M aprobado) y el put de SBSA.
- **Supuesto crítico que, si es falso, tumba la tesis:** que Renergen consiga ~$750M de deuda senior vinculante para
  Fase 2 y contratos take-or-pay de helio a ≥$450-500/Mcf de largo plazo; sin eso Renergen es una planta de ~$25-30M de
  revenue y el valor vuelve a la radiofarmacia + caja.
- **Dependencia de política pública:** alta — DFC (agencia de EE.UU.; aprobación condicional, anunciada, no obligada),
  IDC (estatal sudafricana), Necsa (estatal) y permisos de enriquecimiento en Sudáfrica.

## 6. Riesgos / red flags

- **Dilución estructural:** +40,6% de acciones en 12 meses (14,27M por Renergen, 23,16M por el canje de convertibles de
  QLE a ~$4,58, RSAs); SBC ~$25M/año; acciones restringidas a $1,43 para el CEO en 2027; RSUs de QLE por 15% de su capital.
- **Defaults de Tetra4** con DFC, IDC y SBSA (cross-default); waivers no verificados; el put de SBSA y el put de MGE.
- **Ejecución histórica:** Renergen tardó ~4 años desde el primer LNG (2022) hasta los tie-ins de nameplate (dic-2026)
  y tuvo una fuga en el cold box de helio; los isótopos llevan 3 años de "envíos inminentes" sin revenue.
- **Gobierno corporativo / complejidad:** subsidiarias listadas en cascada (Noble Africa vía fusión inversa con ENDRA,
  QLE vía listing, Skyline antes), ganancia contable de $19,3M por desconsolidar Skyline, partes relacionadas en
  inversiones biotech (IsoBio, Opeongo: directores de ASPI en ambos lados), juicio colectivo de 2024 en acuerdo en
  principio y cuatro acciones derivativas; ENDRA sin fairness opinion y Lucid con doble rol (Lucid además bajó su
  precio objetivo de ASPI de $15 a $5 el 25-nov-2026).
- **Ventas de insiders chicas en el rebote:** insiders (Forms 4; un director independiente y dos reportantes sin
  cargo ejecutivo) vendieron ~$0,24M a $1,18-1,22 (23/24-nov) y ~$0,12M a $2,77
  (18-dic); el COO $19K a $2,29 (7-dic) — en paralelo al programa de "convicción" de salario por acciones.
- **Precio de helio:** la tesis compra en el pico de un shock de oferta geopolítico.
- **Brecha informativa — movimientos >30% en 6 meses:** (i) jul-2026 ~$5,6 → $3,9: coincide con el canje de $109,2M de
  convertibles de QLE por 23,2M acciones de ASPI (16-jul) y el S-3ASR de reventa (inferencia, no verificado causalmente);
  (ii) sep-nov 2026 $4,2 → $1,10: el 10-Q del 16-nov mostró pérdida operativa del 3T de $40,5M y los defaults de Tetra4,
  más demoras de isótopos (la semana del 16-nov cayó de $1,74 a $1,10); (iii) rebote nov-dic $1,00 → $3,24: coincide con
  el programa salario-por-acciones (1-dic), el primer lote de Si-28 (4-dic) y los hitos de helio, pero **no puedo
  explicar un +180% en 4 semanas solo con esos 8-K** (no hubo resultados ni contratos grandes) → brecha, baja convicción.

## 7. COMPROMISOS

- **Escenarios (horizonte 5 años, cierre 2031; métrica = revenue consolidado de régimen al cierre de 2031, USD;
  múltiplo EV/revenue):**
  - **bull:** $554.000.000 × 4,8 · margen EBITDA de régimen 44% · p=0,12 · FCF acumulado −$1.177M · emisiones $380M
    (63,3M acciones) · deuda nueva $800M · SBC +15% · valor ~$7,64/acción. **Fundamento de p:** tasa base
    mega_ontime_onbudget (~8%, Flyvbjerg) para una Fase 2 de >$1.000M a tiempo; la subo a 12% porque el bull tolera
    ~1 año de atraso ya incorporado y tiene rutas parcialmente independientes (radiofarmacia, isótopos, QLE) — 1,5x la
    tasa base.
  - **base:** $193.000.000 × 3,35 · margen 30% · p=0,48 · FCF acumulado −$727M · emisiones $400M (160M acciones a
    ~$2,50) · deuda nueva $300M · SBC +20% · valor ~$1,01/acción. **Fundamento de p:** juicio propio, confianza baja:
    es el modo más frecuente de un megaproyecto (la misma tasa base implica ~92% con atraso o sobrecosto) → Fase 2
    faseada/atrasada pero financiada con la aprobación condicional del DFC.
  - **bear:** $50.000.000 × 1,5 · margen ≈ −10% · p=0,40 · FCF acumulado −$240M (incluye put de MGE ~$33M) · emisiones
    $150M (125M acciones) · sin deuda nueva · SBC +10% · valor ~$0,15/acción. **Fundamento de p:** juicio propio,
    confianza media, con evidencia: Tetra4 en default con tres acreedores, Renergen tardó ~4 años en llegar a nameplate,
    cero revenue de isótopos enriquecidos tras 3 años, QLE sin permiso para U-235 — tres caminos de falla y una deuda
    de Fase 2 sin firmar.
- **Ajustes del balance de hoy (fuera del FCF): ninguno como ajuste.** Los convertibles de QLE (principal $80,6M +
  intereses $5,6M = $86,2M al 30-sep-2026, 10-Q) NO están en la deuda del pack: van al inventario de instrumentos como
  reclamo senior (no convierten en acciones de ASPI), para no contarlos dos veces. No sumo la caja restringida ($20,9M)
  ni el placement de Noble (no cerró).
- **Instrumentos:** convertibles 2025 de QLE ($80,6M de principal, $86,2M con intereses, vencen 19-nov-2030, convierten
  en acciones de QLE al 80% del precio del listing con cap — no diluyen a ASPI pero son senior sobre QLE); deuda de
  Tetra4 ya en el balance: DFC $21,7M, IDC $8,3M, SBSA $14,1M; warrants de ASPI 69.778 (inmateriales); put de MGE y put
  de SBSA (contingentes).
- **Falsador principal (DURO, vara externa económica, calibrado, NO disparado hoy):** "revenue GAAP FY2027 (XBRL del
  10-K FY2027) < $35M" (base $47M, bull $60M, bear $30M; FY2026 ~$20M; consenso FY2027 $58,65M) → Fase 1 no llegó a
  régimen y la radiofarmacia no escala: el camino base/bull queda descartado → SALIDA. Fecha límite 2028-03-31.
  - **secundario (BLANDO, hito de tercero):** al 2027-12-31 no hay acuerdo definitivo VINCULANTE de deuda senior para la
    Fase 2 (DFC y/o SBSA) → RECORTE_50.
  - **secundario (BLANDO, compuesto):** aceleración de la deuda de Tetra4 por DFC/IDC/SBSA O ejercicio del put de SBSA
    o del put de MGE antes del 2027-09-30 → REVISION.
  - **secundario (BLANDO):** sin revenue reportado por venta de isótopos enriquecidos (Si-28/Yb-176/C-14) en el 10-K
    FY2027 → REVISION.
- **Clasificación: ESPECULATIVA** — camino plausible pero SIN financiar (Fase 2 sin deuda vinculante, isótopos sin
  revenue, QLE sin licencia), riesgo de ingeniería; hurdle 20%.
- **Arquetipo: pre_revenue** (holding de opciones con un negocio chico real). Métrica obligatoria: funding gap,
  rango $250M (sin Fase 2) a $700M (con módulo 1 de Fase 2). P(bull) implícita 0,31 (0%/año) a 0,91 (hurdle) vs
  razonada 0,08-0,15 → NO elegible por banda (el precio implica más éxito del razonado).
- **Factores/drivers:** precio_commodity (helio/LNG, primario), demanda_nuclear (QLE/HALEU, isótopos médicos),
  costo_de_capital (depende de emitir acciones y de deuda de agencia).
- **Checkpoint 12m:** revenue FY2027 (cierre 2027-12-31) ~$47.000.000 (base).
- **Variant perception:** el sell-side (3 analistas: Cantor $13 ene-26, Canaccord $11 sep-26, Lucid $15→$5 nov-26) y el
  consenso de revenue FY2027 ($58,65M) leen ASPI como suma de partes de opciones (helio + isótopos + HALEU) sobre las
  metas del management (>$300M de EBITDA en 2031). Mi diferencia: el precio de $2,82 ya implica P(bull) ≈ 31% y la suma
  de partes ignora el capital que falta: >$1.000M de Fase 2 más ~$100M/año de quema del grupo, financiados con acciones
  a precios bajos (40,6% de dilución en 12 meses). Mi base de revenue FY2027 ($47M) está ~20% debajo del consenso porque
  no cuento revenue material de isótopos en 2027. Lo resuelve: revenue FY2027, la firma (o no) de la deuda de Fase 2 en
  2S27, los waivers de Tetra4 y el primer revenue de isótopos. Cuándo: 2027-06-30 a 2028-03-31.
- **Convicción: 0,25** — la evidencia de que el E[V] está por debajo del precio es robusta a las sensibilidades (solo se
  revierte con P(bull) ≥ 31%), pero los múltiplos de salida son juicio sin comparables verificados y el rebote de
  dic-2026 no está explicado.
- **Zona esperada: RECORTE / fuera de compra** (E[V] ~$1,46 < precio $2,82; compra para el hurdle ≈ $0,59).


---

<!-- TE: data/goteo/cola/TE-e86ec824c1fc/memo.md -->

# MEMO DE INVERSIÓN — T1 ENERGY (TE) · deep fiel · 2026-12-22

**Frescura:** 10-Q 3T26 (período al 30-sep-2026, accn 0001992243-26-000032, presentado el 12-nov-2026, LEÍDO: balance,
flujo de fondos, nota de deuda, preferidas, partes relacionadas, litigios, operaciones discontinuadas, liquidez,
controles). 8-K/EX-99.1 y EX-99.2 (presentación) del 3T26 (12-nov). 8-K + prospecto final 424B5 de la colocación del
16/18-dic-2026 (LEÍDOS: términos de los warrants, capitalización pro forma, dilución, uso de fondos, eventos
recientes). 8-K del ATM (16-nov) y del 18-nov (Presidente/CCO + reventa Evervolt). EX-99.1 del 28-jul (preliminar 2T26:
capex G2, venta de 45X 2025) y del 30-jul (convertible 4,75%). 13D/A de Trina (23-nov) y de Encompass (13-nov).
Consenso (S&P Global vía stockanalysis, actualizado 17-dic-2026) y FSLR como comparable. Data pack 2026-12-22. La
evidencia central tiene ≤40 días; el último balance auditable (30-sep) tiene 83 días y NO incluye la colocación de
diciembre ni el ATM: los incorporo como ajustes explícitos.

**Barrido de eventos materiales posteriores al último periódico (cito o descarto CADA UNO):**
- **8-K 18-dic-2026 (ítems 1.01/8.01/9.01) + 424B5 final 18-dic: CITADO, cambia la tesis.** Colocación "best
  efforts" con D. Boral (comisión 7%): 52.568.538 acciones a $1,08 + 21.737.037 pre-funded warrants a $1,07, cada una
  con DOS warrants comunes a $1,08 → **148.611.150 warrants comunes**, vencen 18-dic-2033, con **"full ratchet"**
  anti-dilución sin piso y **recompra en efectivo a valor Black-Scholes** ante una "fundamental transaction". Neto
  ~$74,0M. Lock-up de 75 días para la empresa (no puede emitir acciones ni equivalentes salvo excepciones). Acciones en
  circulación post-oferta según el prospecto: **413.388.132** (incluye pre-funded y las acciones Evervolt en abeyance).
- **424B5 17-dic-2026 (preliminar): DESCARTADO como evento separado** — es el suplemento preliminar de la MISMA
  colocación; los términos finales están en el 424B5 del 18-dic.
- **8-K 16-nov-2026 (8.01) + 424B5 16-nov: CITADO.** ATM de hasta $100M con Roth (comisión hasta 3%). Al 15-dic vendió
  **18.478.777 acciones por $25.238.087 brutos** (neto estimado ~$24,5M). Le quedan ~$74,8M de capacidad, pero **NO
  está disponible hasta ~marzo-2027** por el lock-up de 75 días de la colocación de diciembre.
- **8-K 18-nov-2026 (5.02/8.01): CITADO.** El CFO Evan Calio pasa a ser también Presidente; el COO pasa a CCO y sus
  tareas las absorben un SVP de proyectos especiales (incorporado jun-2026) y un EVP de ingeniería. Además registra la
  reventa de 18.858.524 acciones de Evervolt (pago del IP). Señal de gobierno: reacomodo operativo en plena
  construcción de G2; no hay cambio de CEO (Dan Barcelo sigue como Chairman y CEO).
- **8-K 12-nov-2026 (2.02/7.01/9.01): CITADO** (resultados 3T26 y presentación; ver §2-§3).
- **8-K 12-ago-2026 (2T26): DESCARTADO** como insumo central — superado por el 10-Q del 3T26; uso del 2T solo la
  serie (ventas ~$250M, 835 MW).
- **8-K 28-jul-2026 (2.02/8.01): CITADO parcialmente.** Subió el capex de G2 Fase 1 de $425M a **$510M** (contingencia
  20%, costo laboral por competencia con data centers en Texas) y atrasó la primera celda; vendió el resto de los
  créditos 45X de 2025 por $39,1M a **$0,93 por dólar**.
- **Fuera de la lista determinista pero material:** compromiso de Encompass (parte relacionada) de comprar hasta $15M
  de acciones, vencido el 16-nov-2026; **no verificado** que se haya ejecutado (el prospecto de diciembre no lo menciona
  entre los eventos recientes). No lo cuento como caja.

**Movimiento de precio (>30% en 6 meses — explicado parcialmente):** máximo histórico **$12,49 el 4-jun-2026**;
$3,72 el 29-jul; $1,08 el 16-dic; **$0,5684 hoy (−95,5% desde el máximo)**. Tramos explicados con fuente: (i)
19-may-2026 reporte bajista de Fuzzy Panda (alega que Evervolt es una pantalla de Trina y que T1 no cumple FEOC,
cuestionando los 45X — **alegaciones, no hechos**); (ii) 28-jul: capex de G2 +20% y atraso; (iii) jul-sep: dos
convertibles "puente" ($120M + $50M) a $4,46 de conversión; (iv) 12-nov: el 10-Q revela una **investigación de la
SEC (Fort Worth) sobre la divulgación de elegibilidad a 45X** y otros temas contables; (v) nov-dic: ATM y la
colocación con warrants tóxicos a $1,08 (la acción cayó ~28-31% el 17-dic y siguió bajando). **Brecha informativa:**
la caída de ~−70% entre el 4-jun y el 29-jul no la puedo atribuir a un evento primario concreto (hay crónicas que
hablan de un "overhang" de créditos fiscales y caídas sectoriales del 5-jun y 7-jul, sin fuente primaria). Lo marco
como brecha y bajo la convicción.

---

## 1. Negocio y posición

**Modelo real.** T1 (ex FREYR Battery, SPAC de baterías que pivotó) compró en dic-2024 la planta de módulos de
Trina Solar en Wilmer, Texas (**G1_Dallas, 5 GW nominales**) y está construyendo una fábrica de celdas TOPCon en
Rockdale, Texas (**G2_Austin Fase 1, 2,1 GW**, capex estimado $510M, $250M ya gastados, primera celda prevista para
abril-2027). Hoy arma módulos con **celdas importadas** y, según el 10-Q, **un solo cliente explicó ~99% de las
ventas de los 9M26**: el Grupo Trina (ventas brutas de módulos de $651,4M en 9M26 al Grupo Trina, que además le
vendió insumos por $643,0M en el mismo período). Es decir: hasta hoy, en términos económicos, T1 es un **ensamblador
de módulos que compra celdas/insumos a Trina y le vende los módulos a Trina**, con un 45X federal en el medio. Recién
en el 3T26 empezó a firmar contratos directos (Avantus, Clearway, Treaty Oak: >3,5 GW de su capacidad 2027 bajo
contrato, declaración de la empresa).

**Dónde se captura el valor.** En la cadena solar el cuello es la celda/oblea doméstica y la elegibilidad a
créditos (45X para el fabricante; contenido doméstico para el 48E del desarrollador) en un mercado protegido por
aranceles (AD/CVD, IEEPA, y desde el 4-dic-2026 la Sección 232 sobre polisilicio y derivados). El ensamblado de
módulos con celdas importadas NO es un cuello: es la etapa de menor valor agregado. T1 captura valor solo si (a)
mantiene la elegibilidad al 45X (≈7 centavos/W por módulo, +4 c/W por celda cuando G2 produzca) y (b) logra celdas
domésticas que le den el premio de precio que hoy cotiza el mercado (empresa: módulos con celdas importadas "mid
$0,30's/W" vs con celdas domésticas "mid $0,40's/W", post-232 — **declaración de la empresa**).

**Evidencia cuantitativa de posición (ex-subsidio).** El 45X se contabiliza **restando del costo de ventas** (10-Q:
"These costs are offset by our generation of 45X Tax Credits"). En 9M26 la empresa dice haber generado **$155,3M de
45X** (declaración de la empresa, EX-99.1) y reconoció **$24,4M de reintegros de aranceles IEEPA** también contra
costo. Resultado: utilidad bruta 9M26 GAAP $94,9M (margen 15,2%) → **sin 45X ni reintegros, ≈ −$84,8M (−13,6%)**.
A nivel EBITDA proxy (resultado operativo + D&A): 9M26 = −$99,8M + $79,6M = −$20,2M con subsidios; **sin subsidios ≈
−$199,9M** (≈ −$267M anualizado). El "Adjusted EBITDA" 9M26 de la empresa (+$3,3M) incluye los $24,4M de reintegros.
Conclusión de posición: **hoy el negocio núcleo, sin el 45X, pierde plata a nivel bruto y operativo**; todo el EBITDA
es subsidio. Esto es un cálculo mío derivado del 10-Q y del EX-99.1 (no un dato reportado), y lo marco así.

**Comparable directo:** First Solar (FSLR), el único fabricante integrado estadounidense de escala: EV $15,08B,
**EV/EBITDA TTM 6,07x**, margen bruto 49,25%, margen operativo 37,69% (stockanalysis, 22-dic-2026). FSLR tiene
tecnología propia (CdTe), cero dependencia china y margen ex-45X positivo; aun así el mercado le paga solo ~6x
EBITDA porque descuenta el vencimiento del 45X (escalonado 2030-2032). T1 es lo opuesto en calidad: TOPCon con IP
comprada a Evervolt (Singapur, ex-licencia de Trina), celdas importadas, núcleo deficitario.

**Respuesta de la oferta y contrafáctico.** La 232 y el FEOC empujan a todos a onshorear celdas (Qcells, ES
Foundry, Silfab, Talon y otros anuncian capacidad — **vigencia no comprobada, no lo verifiqué en esta sesión**): el
premio de la celda doméstica es una renta de escasez que la oferta va a erosionar hacia 2028-2030, justo cuando el
45X empieza a bajar. Además, la demanda de utility-scale en EE.UU. depende de proyectos que califican al 48E/45Y bajo
las reglas de inicio de obra de la OBBBA (la empresa vende a "pipelines of safe harbored projects"): la ventana de
demanda subsidiada se estrecha hacia 2029-2030 (inferencia, no verificada en filings de terceros). **Qué paga el
mercado sobre normalizado:** para el sector, ~6x EBITDA con subsidio (FSLR); para T1, que no tiene EBITDA normalizado
positivo en su historia (EBITDA proxy FY2021-25: −$76M, −$122M, −$62M, −$69M, −$141M), no hay "normalizado" que
anclar: récord = −$62M (FY2023), promedio 5 años = −$94M.

**Reinversión.** No hay reinversión rentable demostrada: el capex de G2 ($510M) se financia con deuda convertible,
equity dilutivo y (en negociación desde mediados de 2026) un paquete de deuda que no cerró. La "reinversión" es una
apuesta a que el 45X de celdas + el premio doméstico paguen la fábrica antes del escalón del 45X.

## 2. Funding y calidad financiera (POR FLUJO + disponibilidad real)

**Flujo 9M26 (10-Q):** flujo operativo **−$175,8M** (con +$210,0M de aumento de inventario y +$102,8M de créditos
45X por cobrar — es decir, gran parte del EBITDA "subsidiado" todavía no es caja), capex **−$250,1M** → **FCF 9M26 ≈
−$425,9M**. Financiamiento +$300,3M (convertibles netos $341,6M). **TTM:** flujo operativo −$132,8M (pack), capex TTM ≈
$268,1M (9M26 $250,1M + 4T25 $18,0M) → **FCF TTM ≈ −$400,9M**. El pack dice `fcf` = +$16,7M y `cash_runway_months` =
None ("no quema caja"): **ERROR del pack** (usa el FY2025, cuando el flujo operativo fue +$95,5M por anticipos de
clientes y capital de trabajo). La empresa quema caja fuerte.

**Caja disponible (foto + post-cierre):** caja libre al 30-sep **$59,5M** (+$77,5M restringida, no disponible: queda
fuera de la liquidez, igual que en el pack). Posterior al cierre: colocación de diciembre neto **$74,0M** + ATM
**~$24,5M neto** → **caja pro forma ~$158M ANTES de la quema del 4T26** (desconocida; la estimo en −$30M a −$50M).
Otras fuentes potenciales, NO comprometidas: (a) **créditos 45X por cobrar $139,1M** en balance + los que genere el
4T (la empresa negocia su venta; los de 2025 se vendieron a $0,93/dólar, pero la investigación de la SEC sobre la
elegibilidad 45X puede encarecer o demorar la venta — inferencia); (b) ATM remanente ~$74,8M, **bloqueado hasta
~marzo-2027**; (c) paquete de deuda para G2 "bajo exclusividad" desde el 3T26, **sin documentos definitivos** y que
"puede requerir equity o equity-linked"; (d) no hay revolver.

**Usos comprometidos/visibles a dic-2027:**
- Capex G2 Fase 1 remanente: **~$260M** ($510M − $250M gastados; empresa).
- Amortizaciones de deuda: **$13,3M** resto de 2026 + **$51,6M** en 2027 (+$72,0M 2028, +$87,2M 2029, $161M 2030,
  $354M después) — cronograma del 10-Q, principal total **$739,1M** (crédito senior HSBC $159,1M a SOFR+2,5%, fee de
  reserva de producción a Trina $65,0M, convertibles 5,25% 2030 $161M, 4,00% 2031 $184M, 4,75% 2031 $170M).
- **Preferidas Serie B/B-1 (Encompass, parte relacionada): redimibles en EFECTIVO el 23-dic-2027** a $10/acción +
  dividendos acumulados (liquidación $66,0M + $3,63M acumulados al 30-sep = **$69,63M**), salvo que conviertan a $1,70
  (con la acción a $0,57 no convierten). El pack NO las cuenta como deuda.
- **Fees a Trina por no vender Europa: $2M/mes** + 19,9% del faltante si la venta < $45M; **acumulados $47,2M** al
  30-sep (pasivo de operaciones discontinuadas). Más **$7,0M** de subsidios gubernamentales a devolver.
- Intereses en efectivo ~$37M/año (convertibles ~$24M + HSBC ~$13M).
- Covenants: el crédito HSBC exige un ratio de servicio de deuda; **en cumplimiento** según el 10-Q, pero está
  garantizado por los activos de G1 — en estrés (pérdida de 45X) el covenant es el primero en romperse.

**Test de atraso cuantificado (liquidez bajo estrés):** fuentes realmente disponibles hoy ≈ caja pro forma $158M.
Usos hasta dic-2027 en mi base: FCF 4T26-2027 ≈ −$317M (incluye el capex de G2 y el cobro de 45X) + amortizaciones
$64,9M + preferidas $69,6M ≈ **$452M**. **Brecha ≈ $290M** (≈ $340M si se mantiene un mínimo operativo de $50M).
Sin el paquete de G2 ni la venta de los 45X, la caja no llega al 2T27. Si además el 45X se cuestiona (SEC/FEOC), el
EBITDA pasa a ≈ −$267M/año y no hay capacidad teórica de cobertura: reestructuración. **La empresa NO está
autofinanciada; cada dólar de los últimos 12 meses vino de convertibles, equity y anticipos.** El going concern NO
está en duda según la gerencia (10-Q), pero esa afirmación se apoya en "available financing through the issuance of
equity, equity-linked debt and debt securities" y en monetizar los 45X.

**Dilución realizada:** +41,6% en 12 meses (pack), y después del 30-sep se suman 18,5M (ATM) + 74,3M (colocación,
con pre-funded) + 21,1M Evervolt (7,0M emitidas en nov + 14,1M en abeyance) ≈ **+38% sobre las 299,5M del 30-sep**.

## 3. Valuación que exige el precio

- **Precio $0,5684. −95,5% desde el máximo de 52 semanas ($12,49, 4-jun-2026).** Mínimo 52s $0,5552.
- **Acciones:** 413,39M pro forma (prospecto, incluye pre-funded y Evervolt en abeyance). El pack usa 360,17M (Yahoo)
  y 300,6M (portada 10-Q): ambos quedaron viejos. **Market cap pro forma ≈ $235,0M** (pack: $204,7M).
- **EV económico ≈ $940M** = market cap $235,0M + deuda a principal $739,1M + preferidas $69,6M + pasivos tipo deuda
  de Europa $54,2M − caja pro forma $158,0M. (EV del pack: $848,7M, con deuda contable $703,5M, sin preferidas ni
  pasivos de Europa ni la caja post-cierre.)
- **Múltiplos:** ventas TTM ≈ $982,9M (FY25 $755,3M − 9M25 $396,7M + 9M26 $624,4M) → **EV/ventas TTM ≈ 0,96x**.
  **EV/EBITDA TTM: no significativo** (EBITDA proxy TTM ≈ −$82,5M = op. TTM −$186,8M + D&A TTM $104,3M). **P/E: no
  aplica** (pérdidas). NTM (FY2027, mi base): EBITDA ≈ $102M → **EV/EBITDA NTM ≈ 9,2x**; sobre mi EBITDA FY2029 base
  ($295M) ≈ 3,2x; sobre la guía "run-rate integrada" de la empresa ($375-450M de Adjusted EBITDA con 5 GW G1 + 2,1 GW
  G2) ≈ 2,1-2,5x.
- **Qué descuenta el precio:** el mercado ya pricea distress (−95%), pero a $0,57 **todavía paga una probabilidad de
  éxito material**: con éxito = mi bull ($1,98/acción a fin de 2029) y fracaso = promedio ponderado base/bear
  (~$0,12), el precio implica **p(éxito) ≈ 24% sin descontar y ≈ 46% exigiendo el hurdle de 20%/año**. Para rendir 20%
  anual a 3 años desde $0,5684 hace falta un valor esperado de **$0,98/acción a fin de 2029**.

## 4. Escenarios — horizonte FY2029 (3 años, valuación a fin de 2029), métrica EBITDA proxy GAAP (resultado operativo + D&A, INCLUYE 45X), múltiplo EV/EBITDA

**Por qué 3 años y no 5 (aunque es pre-profit):** el EBITDA de T1 es casi enteramente 45X, y el 45X tiene fin
legal: 100% hasta 2029, después **75% (2030), 50% (2031), 25% (2032), 0 (2033)** (10-Q: "available from 2023 to
2032, subject to phase down beginning in 2030"). La madurez operativa (G2 rampeado) llega en 2028-29; a 5 años el
terminal caería dentro del escalón y mezclaría dos regímenes. Valúo a fin de 2029 y meto el escalón en el múltiplo.

**Por qué múltiplos tan bajos (la palanca decisiva):** a fin de 2029 un comprador recibe un 45X en extinción + un
núcleo que hoy pierde ~$267M/año. Valor presente (12%) de la cola de 45X 2030-32 con haircut de monetización 0,93 ≈
1,16x el 45X de 2029. Si el núcleo ex-subsidio mejora a ~0 hacia 2032 (232 + celda doméstica), el EV a fin de 2029
da ≈ 1,0-1,5x el EBITDA FY2029 en mi base; uso **2,5x en el base** (le doy valor a la planta doméstica y a la
protección 232, que no tiene vencimiento), **3,5x en el bull** (núcleo ex-subsidio en equilibrio, guía cumplida) y
**3,0x en el bear** (irrelevante: el equity queda en cero). FSLR, con núcleo rentable y sin riesgo FEOC, cotiza 6,07x
TTM: T1 merece un descuento grande, no una prima.

**Punto de partida común (balance de hoy, misma fecha):** deuda neta del pack $644,0M (deuda contable $703,5M −
caja $59,5M) + descuento no amortizado de la deuda $35,6M (se paga a la par) + fees de Europa $47,2M + subsidio a
devolver $7,0M − caja de la colocación $74,0M − caja del ATM $24,5M = **deuda neta económica ≈ $635,3M**, más las
**preferidas como reclamo senior de $69,63M** (si no convierten a $1,70). **Acciones de partida 413,39M.**

**BASE (p=0,45) — sobrevive con dilución pesada; G2 se financia tarde y caro; el 45X sigue fluyendo.**
| FY | Ventas | Supuestos | EBITDA (con 45X) | FCF | Emisiones | Deuda neta (con pref.) | Acciones |
|----|--------|-----------|------------------|-----|-----------|------------------------|----------|
| 4T26 | — | 4,0-4,2 GW año (guía) | — | −$40M | — | — | 413M |
| 2027 | $1.420M | 4,6 GW vendidos a $0,30/W + NRI $40M; GM ex-45X −8%; 45X $322M; SG&A $230M; D&A $115M | **$102M** | **−$277M** (capex G2 $260M + mant. $30M; intereses $37M; WC −$50M) | equity $150M a ~$0,50 (300M acc.) + deuda G2 $200M | ~$872M | ~723M |
| 2028 | $1.650M | 5,0 GW a $0,32/W; G2 1,2 GW; GM ex-45X −7%; 45X $398M; SG&A $220M; D&A $150M | **$221M** | **+$116M** (int. $45M, capex $40M, WC −$20M) | — | ~$756M | ~734M |
| 2029 | $1.780M | 5,2 GW a $0,33/W; G2 1,9 GW; GM ex-45X −5%; 45X $440M; SG&A $215M; D&A $155M | **$295M** | **+$200M** | — | **~$556M** | **~744M** |

FCF acumulado 4T26-2029 ≈ **−$1M**. Deuda nueva $200M, amortizada $224,1M (cronograma). SBC + RSU ~7,5% en 3 años.
Salida **2,5x** → EV $737,5M − deuda neta $486,3M − preferidas $69,6M = equity $181,6M / 744,4M acciones = **~$0,24/acción**.
(El "full ratchet" lleva el strike de los 148,6M warrants a ~$0,50 con la emisión del base; quedan fuera de dinero a
$0,24.)

**BULL (p=0,12) — el paquete de deuda de G2 cierra en 1S27 con poco equity, el 45X se monetiza, la guía se cumple.**
| FY | Ventas | EBITDA | FCF |
|----|--------|--------|-----|
| 4T26 | — | — | −$30M |
| 2027 | $1.590M (5,0 GW a $0,31 + NRI) | $200M | −$165M |
| 2028 | $1.830M (5,2 GW a $0,34; G2 1,8 GW) | $370M | +$270M |
| 2029 | $1.925M (5,3 GW a $0,35; G2 2,1 GW; GM ex-45X +1%) | **$400M** (≈ guía $375-450M) | +$310M |

FCF acumulado **+$385M**; equity $75M a ~$1,00 (75M acciones); deuda G2 $250M; amortizaciones $224,1M; ejercicio de
los 148,6M warrants (+$160,5M a $1,08); preferidas convierten (38,8M acciones); SBC 6%. Salida **3,5x** → EV $1.400M −
deuda neta ~$14,8M = equity ~$1.385M / ~700,6M acciones = **~$1,98/acción**.

**BEAR (p=0,43) — la tesis FALLA: el 45X se pierde o queda trabado (SEC/FEOC) y/o el financiamiento de G2 no cierra
→ reestructuración.** Anclado al piso real de la serie: EBITDA proxy FY2025 −$141M, TTM −$82,5M, núcleo ex-subsidio
≈ −$267M/año. Trayectoria: 4T26 FCF −$50M; 2027 EBITDA −$50M, FCF −$207M (G2 frenado tras parte del capex); 2028
EBITDA −$20M, FCF −$90M; 2029 EBITDA **$20M** (G1 achicado, 45X parcial), FCF −$10M → FCF acumulado **−$357M**,
financiado con equity de rescate $100M a ~$0,20 (500M acciones) + deuda de rescate $150M (amortiza $100M). Salida
**3,0x** → EV $60M contra deuda neta ~$892M + preferidas → **equity $0** (**~$0,00/acción**). UNA sola penalidad (el
EBITDA de valle; el múltiplo es irrelevante porque cualquier EV < ~$960M deja al común en cero). Contraste con la peor
valuación real: hoy el mercado paga EV/ventas ≈ 0,96x; el bear implica ~0,05x — es una quiebra, no un de-rating, y
así lo modelo.

**Reconciliación métrica obligatoria ↔ escenarios:** para un pre-profit la métrica del arquetipo es la **brecha de
financiamiento** hasta G2 operativo: **$290M-$340M** en el base (rango $250M bull – $450M bear). El E[V] de los
escenarios ($0,35) es coherente con esa brecha: cerrarla con equity a ~$0,50 (base) diluye ~70% y deja ~$0,24; solo
si se cierra con deuda y el 45X fluye (bull) el valor se acerca a $2. No hay un "mid-cycle" contra el cual
reconciliar (no existe EBITDA positivo en la historia).

## 4bis. Retorno — LAS DOS métricas (+ sensibilidad)

- **E[V] = 0,12·$1,98 + 0,45·$0,24 + 0,43·$0,00 = ~$0,35/acción.** E[V]/precio = 0,61x → **CAGR del valor esperado ≈
  −15,3%/año** a 3 años.
- **Promedio ponderado de los CAGR por escenario ≈ −48,1%/año** (bull +51,6%, base −25,0%, bear −100%).
- **Ambas muy por debajo del hurdle de la clase especulativa (20%).** Pérdida permanente del bear: **−100%**.
- **Distribución:** 43% de cero, 45% de perder ~58%, 12% de ~3,5x. Es una opción fuera de dinero con un bear binario.
- **Sensibilidad:** con múltiplo base 4,0x (en vez de 2,5x) el base vale ~$0,84 y el E[V] sube a ~$0,62 (≈ +2,7%/año);
  con P(bear) 30% / P(base) 58% el E[V] es ~$0,38 (≈ −12,6%/año); con el EBITDA base en el piso de la guía ($375M) a
  2,5x, ~$0,47 (≈ −6,3%/año). **Ninguna combinación razonable llega a 20%/año**: hace falta un E[V] de $0,98, que exige
  a la vez múltiplos tipo FSLR (6x), financiamiento de G2 sin equity y 45X intacto.

**Probabilidades — fundamento:**
- **Bull 12%** — ancla `mega_ontime_onbudget` (~8%, Flyvbjerg): el bull exige que un megaproyecto industrial (fab de
  $510M) llegue funcionando y financiado; G2 ya falló el "on-time/on-budget" (primera celda: 4T26 → 1T27 → abril-2027;
  capex $400-425M → $510M). Subo a 12% (≤2x la tasa base) porque el bull tolera el atraso ya ocurrido y G1 opera con
  >3,5 GW contratados para 2027 (declaración de la empresa) y los 45X de 2025 se vendieron a $0,93 (un tercero aceptó
  la elegibilidad de 2025).
- **Bear 43%** — juicio propio, confianza media (no hay fila de tasa base para "emisor en distress con warrants full
  ratchet"): evidencia — colocación best-efforts con full ratchet sin piso + put Black-Scholes (estructura típica de
  emisores sin acceso a capital convencional), precio < $1 (riesgo de cotización en NYSE y reverse split, que además
  resetea el strike de los warrants), investigación de la SEC sobre la elegibilidad al 45X (que es todo el EBITDA),
  citación del DOJ (ventas de acciones de un director en 2023), brecha de ~$290-340M a dic-2027 con caja pro forma de
  $158M, preferidas de $69,6M redimibles en efectivo en dic-2027, audiencia de la ITC por la patente de First Solar
  sobre celdas TOPCon importadas (16-feb-2027), material weakness en ingresos e inventario, 99% de ventas a una sola
  parte relacionada china.
- **Base 45%** — juicio propio: el camino más probable es que la empresa consiga financiar G2 tarde y caro (equity +
  deuda) porque tiene un activo operativo real (G1 produjo 1.056 MW en el 3T26), contratos directos y créditos 45X
  monetizables; pero a costa de dilución que destruye la mayor parte del valor por acción.

## 5. Futuro / invertibilidad

- **Arquetipo:** pre-profit con subsidio (opción). Riesgo remanente: **ingeniería + financiamiento** (¿G2 produce
  celdas a escala y costo razonable antes del escalón del 45X?) más un riesgo **regulatorio** de elegibilidad (FEOC).
- **Primera inflexión de valor verificable (≤24m):** (1) cierre de un financiamiento COMPROMETIDO para el remanente
  de G2 (~$260M) — hoy no existe; (2) primera celda de G2 en abril-2027 (empresa) y rampa a 2,1 GW; (3) venta de los
  45X de 2026 a precio de mercado (~$0,90+) pese a la investigación de la SEC. Validación de terceros: compradores de
  créditos 45X, prestamistas del paquete G2, la ITC (First Solar) y la SEC.
- **Camino financiado:** **NO.** Caja pro forma ~$158M vs brecha ~$290-340M a dic-2027. El ATM está bloqueado hasta
  ~marzo-2027 y, cuando se libere, cualquier venta por debajo de $1,08 baja el strike de 148,6M warrants (full ratchet).
- **Dependencia de política pública:** máxima y **obligada por ley** hoy (45X §45X, aranceles 232/AD-CVD), pero con
  reglas FEOC/"material assistance" (MACR 50% en 2026, subiendo cada año) que la empresa dice cumplir (~65% no-FEOC en
  2026 según una due diligence de terceros, declaración de la empresa) y que la SEC investiga. Una pérdida de
  elegibilidad borra el EBITDA.
- **Tracción:** 3 — contratos vinculantes directos por >3,5 GW para 2027 (Avantus, Clearway; declaración de la
  empresa), pero el 99% de las ventas reales todavía es a Trina.
- **Test de atraso ("todo sale bien pero 2 años tarde"):** si G2 produce en 2029 en vez de 2027, pierde 2 años de 45X
  de celdas a tasa plena y entra directo al escalón (75% en 2030); mientras tanto la brecha de 2027 (preferidas +
  amortizaciones + capex) se cubre con equity a precio de distress. El resultado del atraso ≈ el bear: **el atraso no
  es neutral, destruye la tesis** porque el subsidio tiene fecha de vencimiento.
- **Supuesto crítico no verificado:** que T1 mantiene la elegibilidad al 45X (y puede venderlo) pese a su relación
  con Trina (cliente del 99%, proveedor de $643M en 9M26, accionista del 9,2%, acreedor de $65M, beneficiaria de
  derechos anti-dilución y de los fees europeos) y a la investigación de la SEC.

## 6. Riesgos / red flags

- **Investigación de la SEC (Fort Worth, sep-2026)** sobre la divulgación de elegibilidad al 45X "y otros temas
  contables"; **citación del DOJ** y pedido de la SEC (nov-2025) por ventas de acciones de un director/ejecutivo en 2023.
- **Warrants tóxicos:** 148,6M a $1,08 con full ratchet sin piso, reset por reverse split, put en efectivo a valor
  Black-Scholes ante cambio de control (desalienta compradores estratégicos) y contabilizados como pasivo.
- **Cotización:** precio < $1 desde el 17-dic; el camino típico de NYSE es aviso + plazo de cura + reverse split
  (inferencia), que gatilla el reset de los warrants.
- **Concentración y partes relacionadas:** ~99% de ventas al Grupo Trina; insumos de Trina por $643M; reclamos de
  Fuzzy Panda/Culper (alegaciones) sobre la independencia de Evervolt y compras de celdas a Trina en 2026.
- **Material weakness** en controles de TI y en los procesos de ingresos e inventario de G1 (no remediada al 30-sep).
- **Litigios:** First Solar (patente '074, ITC con audiencia el 16-feb-2027, pide orden de exclusión general sobre
  celdas TOPCon importadas — T1 importa celdas); RWE (incumplimiento de offtake, T1 contrademanda la garantía de $100M);
  CBP (aranceles 2024 de una entidad de Trina, indemnizables).
- **Controles de exportación chinos** (propuesta del 16-oct-2026) sobre tecnología/equipos TOPCon: pueden trabar la
  puesta en marcha de G2 (equipos ya en puertos de EE.UU., pero soporte/know-how) y la Fase 2.
- **Fees a Trina por Europa** que crecen $2M/mes hasta vender los activos noruegos.
- **Brechas informativas:** caja y quema del 4T26 (no publicadas); términos del paquete de G2; si se usó el compromiso
  de Encompass ($15M); causa primaria de la caída jun-jul 2026.
- **Problemas del data pack:** `fcf`/`fcf_yield`/`cash_runway_months` usan el FY2025 (FCF TTM real ≈ −$401M);
  `stockholders_equity` es de mar-2025 ($188,8M; real $246,4M al 30-sep-2026); `revenue_growth_yoy` 25.573% es un
  artefacto de la compra de la planta de Trina en dic-2024; `shares_outstanding` (360,2M / 300,6M) no incluye la
  colocación de diciembre ni las Evervolt en abeyance (real 413,4M); `warrants_outstanding` = 0 quedó viejo (hoy 148,6M
  + 21,7M pre-funded + 0,5M penny); `rpo` $21,7M no refleja los >3,5 GW contratados para 2027 (el diferido es $202,1M);
  la deuda del pack excluye preferidas redimibles ($69,6M) y los pasivos de Europa ($54,2M).

## 7. COMPROMISOS

- **Escenarios (FY2029, EBITDA proxy GAAP con 45X en USD, EV/EBITDA, horizonte 3 años para los tres):**
  - **bull:** EBITDA $400.000.000 × 3,5 · p=0,12 · FCF acumulado +$385.000.000 · equity nuevo $75.000.000 (75.000.000
    acciones) · deuda nueva $250.000.000 · deuda repagada $224.100.000 · SBC 6% · warrants a $1,08 ejercidos ·
    valor ~$1,98/acción. Fundamento de p: ancla mega_ontime_onbudget (~8%) — G2 ya falló on-time/on-budget; subo a 12%
    porque el bull tolera el atraso ya ocurrido, G1 opera con >3,5 GW contratados y los 45X de 2025 se vendieron a $0,93.
  - **base:** EBITDA $295.000.000 × 2,5 · p=0,45 · FCF acumulado −$1.000.000 · equity nuevo $150.000.000 (300.000.000
    acciones a ~$0,50) · deuda nueva $200.000.000 · deuda repagada $224.100.000 · SBC 7,5% · valor ~$0,24/acción.
    Fundamento de p: juicio propio — financia G2 tarde y caro porque tiene un activo operativo real, contratos directos
    y 45X monetizables, pero con dilución que destruye la mayor parte del valor por acción.
  - **bear:** EBITDA $20.000.000 × 3,0 · p=0,43 · FCF acumulado −$357.000.000 · equity de rescate $100.000.000
    (500.000.000 acciones a ~$0,20) · deuda de rescate $150.000.000 · deuda repagada $100.000.000 · SBC 7,5% · valor
    $0,00/acción (anclado al piso real: EBITDA FY2025 −$141M). Fundamento de p: juicio propio, confianza media —
    estructura de financiamiento de distress (full ratchet + put Black-Scholes), precio < $1, investigación de la SEC
    sobre el 45X, brecha de ~$290-340M a dic-2027 con caja pro forma de $158M, preferidas redimibles en dic-2027, ITC de
    First Solar.
- **Ajustes del balance de hoy (fuera del FCF), cada uno con fuente:**
  - **caja_adicional: $74.000.000 con 74.305.575 acciones** — neto de la colocación del 16/18-dic-2026 (52.568.538
    acciones + 21.737.037 pre-funded), 8-K del 18-dic-2026.
  - **caja_adicional: $24.480.000 con 18.478.777 acciones** — neto estimado del ATM ($25.238.087 brutos al 15-dic-2026,
    comisión hasta 3%), prospecto 424B5 del 18-dic-2026.
  - **pasivo_tipo_deuda: $35.626.000** — descuento y costos de emisión no amortizados de la deuda (principal $739,1M vs
    contable $703,5M; se paga a la par), 10-Q al 30-sep-2026.
  - **pasivo_tipo_deuda: $47.200.000** — fees acumulados a Trina por no haber vendido el negocio europeo ($2M/mes),
    10-Q al 30-sep-2026.
  - **pasivo_tipo_deuda: $7.000.000** — subsidios gubernamentales a devolver (Coweta County), 10-Q al 30-sep-2026.
  - Las preferidas Serie B/B-1 ($69.630.000 de liquidación, redimibles en efectivo el 23-dic-2027, convertibles a
    $1,70) van como INSTRUMENTO (reclamo senior), no como ajuste, para no contarlas dos veces.
  - La caja restringida ($77,5M) ya está fuera de la liquidez del pack: no requiere ajuste.
- **Falsador principal (DURO, vara externa económica, calibrado, NO disparado hoy porque evalúa FY2027):** "utilidad
  bruta GAAP FY2027 (`gross_profit`, que INCLUYE el 45X) < $130.000.000". Mi base exige ~$217M, el bull ~$297M, el
  bear (45X perdido) es negativo. Captura la ruptura económica: si el 45X se pierde o no se puede reconocer, o el
  núcleo empeora, la utilidad bruta cae por debajo aunque las ventas superen cualquier umbral. Vara externa: crédito
  45X estatutario (7 c/W módulo) × volumen vendido, y margen bruto de FSLR como referencia sectorial. Fuente: 10-K
  FY2027 (XBRL GrossProfit), ~marzo-2028. Consecuencia: SALIDA. Fecha límite 2028-03-31.
  - **Secundario (BLANDO, compuesto):** al 2027-06-30 no hay financiamiento COMPROMETIDO para el remanente de G2
    (~$260M) **O** la SEC/IRS cuestiona formalmente la elegibilidad al 45X (Wells notice, ajuste o restatement) →
    REVISION/SALIDA según el caso.
  - **Secundario (DURO, continuo):** `liquidez` (caja libre + inversiones) < $40.000.000 en un 10-Q/10-K → REVISION
    (la caja libre al 30-sep era $59,5M; con la colocación debería estar por encima en el 10-K FY2026).
- **Clasificación: ESPECULATIVA** — camino plausible (G1 opera, G2 avanza) pero SIN financiar (brecha ~$290-340M),
  riesgo de ingeniería + regulatorio + estructura de capital tóxica. Hurdle 20%.
- **Arquetipo: pre_revenue** (override razonado: factura ~$983M TTM, pero nunca tuvo resultado operativo positivo y
  su EBITDA proyectado es ~100% 45X con vencimiento legal; el equity es una opción sobre financiar G2 + mantener la
  elegibilidad). **Métrica obligatoria: brecha de financiamiento hasta G2 operativo, rango $250.000.000 –
  $450.000.000** (base $290-340M). p implícita en el precio ≈ 0,24-0,46; p razonada ≈ 0,08-0,15 → el precio implica
  MÁS éxito del razonado.
- **Factores/drivers comunes:** política industrial de EE.UU. (45X, Sección 232, FEOC; primario), costo de capital
  (secundario: financiamiento de distress, refinanciación de G2). Correlaciona con FSLR y con cualquier nombre de
  manufactura subsidiada por la IRA/OBBBA.
- **Variant perception:** el consenso vendedor (9 analistas, S&P Global vía stockanalysis al 17-dic-2026: ventas 2026
  $976,6M, precio objetivo promedio $6,61 — viejo, 11x el precio) trata la guía de $375-450M de EBITDA integrado como
  un EBITDA "normal". El precio ya descuenta distress, pero a $0,57 aún implica una p(éxito) de 24-46%. **Difiero en
  tres cosas:** (a) ese EBITDA es ~100% 45X con vencimiento 2030-2033, así que el múltiplo terminal correcto es de
  1-3x, no de 6x; (b) el núcleo ex-subsidio pierde ~$267M/año (9M26 anualizado) y no hay evidencia de que 232 lo cierre;
  (c) la cascada de dilución (warrants full ratchet, preferidas en efectivo dic-2027, brecha de G2) se lleva la mayor
  parte del valor aun si la operación funciona. Lo resuelve: términos del paquete de G2 (componente de equity), venta
  de los 45X 2026 (precio y plazo), resultado de la investigación de la SEC, decisión de la ITC (audiencia
  16-feb-2027), y el 10-K FY2026 (~marzo-2027: caja de cierre, utilidad bruta con y sin 45X).
- **Checkpoint 12 meses:** ventas FY2027 ≈ $1.420.000.000 (base), cierre 2027-12-31.
- **Convicción: 0,25** — el análisis de la estructura de capital y del subsidio es sólido (filings leídos), pero
  quedan brechas materiales (caja del 4T26, términos de G2, causa de la caída jun-jul, resultado SEC/ITC) y las
  probabilidades son juicio, no frecuencia.
- **Zona esperada:** el precio ($0,5684) está POR ENCIMA del valor esperado (~$0,35): con el hurdle de 20% la zona de
  compra estaría por debajo de ~$0,20 (E[V]/1,2³). Fuera de compra; el retorno esperado es negativo.
