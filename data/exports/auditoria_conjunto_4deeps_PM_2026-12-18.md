# Auditoría del CONJUNTO — 4 deeps fieles (estándar congelado) + PM relativo — 2026-12-18

> Tras la certificación de ICHR (ambas IAs: GO), se ejecutaron los otros 3 deeps al MISMO estándar
> (plantilla con tasa base + bear vs valuación real + covenants + tablas por escenario + reconciliación
> métrica↔escenarios) + 2 refinamientos de código (C2-bis EV→equity; dual-class flag). Arquitectura del
> Analista CONGELADA. SHMD queda como LEAD (datos 2ª clase — ambas dijeron no rehacerla sin H1 2026).
>
> **Qué evaluar ahora (lo que ambas pidieron):** NO otro memo perfecto, sino (1) ¿el método produce
> análisis BUENOS y CONSISTENTES en arquetipos MUY distintos? (2) ¿el PM convierte eso en decisiones de
> cartera inteligentes y RELATIVAS entre empresas? (3) ¿los fixes se sostienen end-to-end en cada arquetipo?

## Resultado por nombre (salida REAL del pipeline)

| Ticker | Arquetipo | Ficha | Zona | E[V]/precio · retorno | Qué validó |
|---|---|---|---|---|---|
| **ICHR** | cíclica WFE net-cash | VIGENTE | MANTENER | 1.46x · 13.4% | método completo; C1/C3/FixB |
| **MKSI** | apalancada + IP + convertible | VIGENTE | MANTENER | 1.28x · 8.7% | convertible/capped-call; C2-bis sobre $3.17B deuda |
| **LMND** | aseguradora growth pre-profit | EN_REVISION | RECORTE | 1.23x · 7.0% | deuda GC $231.6M corregida (pack decía $0) |
| **BELFB** | industrial dual-class | EN_REVISION | RECORTE | 1.11x · 3.5% | acciones 12.3M→14.44M + flag |
| SHMD | extranjera 2ª clase | LEAD (no ficha) | — | — | ambas: no rehacer sin H1 2026 |

Las 4 zonas DIFERENCIAN (2 MANTENER, 2 RECORTE); el sistema distingue entre empresas.

## Qué cazó el Verificador/motor SOLO (determinismo informando, no decidiendo)
- **MKSI:** C3 cazó que el memo subestimaba la dilución del convertible arriba del tope del capped call ($320→$292); el motor la modeló → reconciliado.
- **LMND:** el pack no leía la deuda de GC → el dossier la metió ($231.6M); la reconciliación corrigió net cash $442M→$210M y lo flageó (EN_REVISION). Surfacea por qué hace falta que el pack lea 'Borrowings under financing agreement' (fix A5).
- **BELFB:** el fix dual-class corrigió acciones 12.3M (solo Class B)→14.44M (A+B) vía market_cap/precio + flag.
- **Las 4:** el Verificador marca bull sin tasa base, procedencia no-XBRL, y (ICHR/BELFB) mid-cycle > récord = expansión, no normalización.

## Decisión del PM (relativa, solo-pm 2026-12-18)
**operar=False · caja 91.3%.**

**Razón (textual):** "No opero porque nada admisible supera el hurdle (es una cuestión de atractivo, no de implementación): ICHR (13,4%) y MKSI (8,7%) rinden bajo el 15% y están fuera de zona; las tenencias no pueden aumentarse sin ficha viva. La cartera deseada coincide con la ejecutable: mantener ERO/HIMS/OSCR con fecha de salida condicional (2027-01-31) y caja a la espera de los deeps. ¿Por qué es superior a la actual? No lo es en el peso (es la misma), pero sí en la disciplina: ahora las tres tenencias quedan sujetas al mismo hurdle y a una fecha de salida, en lugar de sostenerse por inercia."

**Lectura:** el PM leyó ICHR (13.4%) y MKSI (8.7%) como VIGENTE pero BAJO el hurdle 15% → caja (NO los
confunde con gatillo: dice 'el precio ya incorpora el ciclo', razonamiento económico — el fix C2 se ve en vivo).
LMND/BELFB quedaron fuera (EN_REVISION). Le puso fecha de salida (2027-01-31) a las tenencias sin ficha.

**Auditor (independiente):**
> PM no opera ahora (operar_ahora=False)
> Auditor cuestiona la caja (media): Aplica una vara distinta a las tenencias que a los candidatos. ICHR y MKSI (convicción 0.60) se descartan por no superar el hurdle del 15%. ERO, HIMS y OSCR (convicción 0.35-0.40, más baja) se mantienen (8.6% de la cartera) con una ficha que el propio PM llama no viva. Las tres tesis se reescribieron sin dato nuevo (el código lo marca como «cambió de lectura»). Además no se muestra un retorno esperado por tenencia contra el 15%. Predicción falsable: si el 2027-01-31 (fecha de salida condicional) llega sin deeps refrescados con retorno esperado explícito ≥15%, la salida debe ejecutarse. Una renovación por inercia confirmaría que el hurdle no se aplica a las tenencias. Consecuencia: el peso de ERO/HIMS/OSCR (3.0/3.1/2.5%) quedaría sin sustento y la clasificación de las tres como posiciones vivas debe revisarse. Nota: no pude verificar con búsqueda web eventos ≤90d (p.ej. earnings Q4 de OSCR/HIMS/ERO en feb-2027, ventana de inscripción ACA 2027); no los uso como objeción.

## Preguntas para las IAs
1. ¿Los 4 memos son consistentes en CALIDAD a pesar de arquetipos muy distintos (WFE / semicap apalancado / aseguradora / industrial dual-class)?
2. ¿Las correcciones determinísticas (convertible, GC, dual-class) son correctas? ¿Algún arquetipo rompe el método?
3. ¿La decisión RELATIVA del PM (todo a caja, nada supera el hurdle, tenencias con fecha de salida) es inteligente, o hay un sesgo sistemático a MANTENER/RECORTE?
4. ¿La doble vara que marca el Auditor (candidatos vs tenencias) es el próximo problema real a resolver?

---
## MEMOS (Turno 1) de los 4 deeps

### ICHR

# MEMO DE INVERSIÓN — ICHOR HOLDINGS (ICHR) · deep fiel v2 (post-auditoría IA1+IA2) · 2026-12-18

**Correcciones vs v1 (auditoría IA1+IA2):** ① funding con disponibilidad REAL leída del 10-Q (ATM agotado,
revolver disponible); ② bear anclado al PISO REAL de la serie (2023-24), no un valle cómodo; ③ tablas por año ×
escenario con FCF/deuda/dilución; ④ reconciliación métrica-obligatoria ↔ escenarios; ⑤ variant contra el
CONSENSO homogéneo, no price targets; ⑥ publico las DOS métricas de retorno.

**Frescura:** 10-Q 3T26 (period 2026-09-25, accn 0001652535-26-000078, LEÍDO), 8-K/EX-99.1 3T26, SEMI dic-2026,
UCTT 3T26, consenso Zacks/Yahoo. Data pack 2026-12-18.

**Barrido de eventos materiales (cito o descarto):**
- **ATM $200M: AGOTADO.** Vendió 2.478.275 acciones a $80,70 prom, $195,4M netos (2T26). **Sin capacidad
  remanente** en el 10-Q 3T → NO es financiación disponible. Dilución realizada 12m +9,3%.
- **Revolver $100M: DISPONIBLE, $0 usado** (SOFR 5,69%, vence sep-2030, covenants OK). Term loan $125M amortiza
  $1,6M/trim. Deuda total $120,3M; caja $213,5M → net cash $94,4M.
- **Guía 4T26:** rev $345-365M (mid $355M), non-GAAP EPS $0,65-0,75. Material, va al base.
- **Recompra / M&A / deuda nueva:** ninguna en el 3T. Descartadas.

---

## 1. Negocio y posición

Integrador de subsistemas de fluidos/gases para OEM de WFE (Lam, AMAT; muy concentrado). **Integrador de BAJO
margen**, no dueño de componentes propietarios: captura menos renta que el cliente o que un dueño de IP (MKSI/AEIS
GM 40%+). Comparable directo **UCTT**. Captura limitada → arquetipo cíclico de bajo margen. GM histórico 9-17%
(FY25 9%, FY24 12%, FY23 13%, FY22 récord 17%). El poder de precio está en el cliente (contrafáctico: Lam/AMAT
reparten a UCTT o internalizan). Ventaja real: operativa + **mix de contenido propietario en marcha** (GM 3T26
16,0% n-GAAP, +190bps, por encima de guía) — pero 16% < récord 17%: recuperación cíclica + mix incipiente, NO
cambio estructural probado.

## 2. Funding y calidad financiera (POR FLUJO + disponibilidad real)

**El net cash está financiado con dilución, no con operación:**
- **OCF 9m 2026 = −$47,6M; capex $25,5M → FCF 9m = −$73,2M** (QUEMA). La operación no se autofinancia en el ramp.
- La caja ($213,5M) subió por el **ATM ($195,4M), ya AGOTADO**. Working capital se come el flujo (inventarios $330M).
- **Fuentes realmente disponibles para el test de atraso:** caja $213,5M + **revolver $100M sin usar** = ~$313M.
  NO el ATM (agotado). Una nueva emisión necesitaría re-autorización (dilución). Term loan amortiza $1,6M/trim.
- **Test de atraso (cuantificado):** si el upcycle se corre 2 años, la quema (~$73M/9m → ~$97M/año anualizando el
  peor tramo) se cubre con caja + revolver por **~3 años sin emisión forzada** — pero drenando liquidez y subiendo
  deuda (interés 5,69%). No es quiebra; el costo es dilución/apalancamiento, no solvencia. Covenants: margen OK hoy.

## 3. Valuación que exige el precio

- Precio $32,85. **−71% desde $113,58 (1-jul-2026)**, mín 52s $17,40. La caída es compresión de múltiplo
  (el revenue ACELERÓ +37% YoY en el mismo tramo) — interpretación, no probada contra múltiplos fecha-a-fecha.
- Market cap $1,234B; EV $1,140B; shares 37,58M.
- **Qué exige el precio (corregido):** el run-rate NO es $75-80M (eso es FY2026 completo, con H1 flojo). El **3T26
  anualizado da EBITDA ~$120M** (op income $22,8M×4 = $91M + D&A ~$30M). Para rendir **15%/año a 3a** desde $32,85:
  EV terminal ~$1,73B; a 11x → **EBITDA terminal exigido ~$161M** (≈ +34% sobre el run-rate 3T, no +100%). Exigente
  pero no absurdo en el upcycle.

## 4. Escenarios — TABLAS por año × escenario (EBITDA USD; horizonte FY2029)

**BASE (p=0,50)** — WFE per SEMI, margen se estabiliza ~16-17% (mix ayuda, no transforma):
| FY | Ventas | GM | EBITDA | FCF | Deuda neta | Acciones |
|----|--------|----|--------|-----|-----------|----------|
| 2026 | $1.235M | 16,0% | $80M | −$70M | −$94M (net cash) | 37,6M |
| 2027 | $1.580M | 16,5% | $140M | +$30M | −$110M | 38,2M |
| 2028 | $1.755M | 17,0% | $165M | +$55M | −$160M | 38,9M |
| 2029 | $1.808M | 17,0% | **$165M** | +$50M | −$210M→$224M net cash | 39,6M |

Salida **11x** → EV $1.815M + net cash $224M = equity $2.039M → **~$51/acción**. FCF acum 3a ~$135M.

**BULL (p=0,25)** — contenido propietario sostiene GM→18%, upcycle más fuerte:
| FY | Ventas | EBITDA | FCF |
|----|--------|--------|-----|
| 2027 | $1.618M | $155M | +$45M |
| 2028 | $1.860M | $200M | +$70M |
| 2029 | $2.010M | **$230M** | +$65M |

Salida **12x** → EV $2.760M + net cash $274M = equity $3.034M → **~$76/acción**. (GM>17% estructural SIN ancla
empírica dura — juicio, confianza media.)

**BEAR (p=0,25)** — ANCLADO AL PISO REAL: en FY2023 ICHR tuvo rev $811M, **pérdida operativa −$10,9M**, EBITDA
~$19M; FY2024 rev $849M, GM 12%, EBITDA ~$22M. Forward, con negocio más grande (TAM secular) pero margen de valle:
| FY | Ventas | GM | EBITDA | FCF |
|----|--------|----|--------|-----|
| 2027 | $1.420M | 15% | $110M | +$10M |
| 2028 | $1.278M | 12% | $60M | −$20M |
| 2029 | $1.200M | 11% | **$45M** | −$30M (quema → drena caja/revolver) |

UNA sola penalidad: valle de margen con múltiplo NORMALIZADO **10x** → EV $450M + net cash ~$64M = equity $514M →
**~$13/acción**. (No es quiebra: net cash + revolver aguantan; es de-rating+margen, no solvencia.)

**Reconciliación métrica-obligatoria ↔ escenarios:** la métrica del arquetipo (EBITDA mid-cycle ~$150M × 10x) da
equity ~$1.594M → **~$40/acción**. El E[V] de los escenarios es **~$48**. Diferencia **+19%** (dentro de ±20%): los
escenarios son algo más optimistas porque el terminal base ($165M) está por ENCIMA del mid-cycle ($150M) — el
uplift es el contenido propietario + escala secular, NO probado como estructural → **baja la convicción**.

## 4bis. Retorno — LAS DOS métricas (+ sensibilidad)

- **E[V] = 0,25·$76 + 0,50·$51 + 0,25·$13 = ~$47,75/acción.** E[V]/precio 1,45x → **CAGR del valor esperado
  ~13,3%/año** a 3a.
- **Promedio ponderado de CAGR por escenario: ~9,4%/año** (bull +32%, base +16%, bear −26%). La asimetría del bear
  real pesa fuerte.
- **Ambas quedan POR DEBAJO del hurdle 15%** (satélite). Pérdida permanente del bear: −60% a 3a.
- **Sensibilidad:** con el bear más benigno de v1 ($90M), el E[V] sube a ~$52 y el CAGR a ~16% (COMPRA); con base a
  mid-cycle $150M, ~$46/14%. **La zona pivota justo sobre el supuesto del bear** — por eso anclarlo al piso real es
  decisivo, y con el piso real **NO llega al hurdle**.

## 5. Futuro / invertibilidad

Arquetipo: cíclico de bajo margen con tendencia secular (WFE AI/HBM). No depende de un hito binario. La "inflexión"
es la DURABILIDAD del mix (contenido → margen). Supuesto crítico que tumba la tesis: que el 16% sea pico de ciclo y
revierta a 10-12% en el próximo downturn. Test de atraso: aguanta ~3 años de atraso con caja+revolver (costo =
dilución/deuda).

## 6. Riesgos / red flags

- Margen no probado estructural (16% < récord 17%).
- Funding por dilución (OCF negativo, ATM agotado → la próxima ronda necesita re-autorización o revolver).
- Concentración OEM (poder de precio en el cliente).
- Ciclicidad: el bear real (2023-24) tuvo EBITDA ~$20M → el piso es duro.
- Brecha: la caída −71% la atribuyo a múltiplo sin contrastar estimaciones/múltiplos fecha-a-fecha (hipótesis).

## 7. COMPROMISOS

- **Escenarios (FY2029, EBITDA USD, EV/EBITDA):**
  - bull: $230.000.000 × 12,0 · p=0,25 · FCF acum +$180M · dilución SBC ~2%/a
  - base: $165.000.000 × 11,0 · p=0,50 · FCF acum +$135M
  - bear: $45.000.000 × 10,0 · p=0,25 · FCF acum −$40M (anclado a 2023-24, UNA penalidad)
- **Falsador principal (DURO, vara externa, calibrado, NO disparado):** "GM non-GAAP < 14% en DOS trimestres
  consecutivos" (16% hoy y subiendo; def non-GAAP de la empresa, cambió en 2026 por deterioro de inventario →
  preservar DEFINICIÓN+FUENTE+#observaciones). **Es COMPUESTO TEMPORAL (requiere 2 observaciones): el Verificador
  NO debe confirmarlo con un solo período** → marcar la lógica de 2-consecutivos o degradar a BLANDO. Límite 2027-11-30.
  - secundario (BLANDO, compuesto): revenue FY2027 < $1.450M **Y** GM < 15% (upcycle de SEMI no se tradujo).
  - secundario (BLANDO): la conversión acumulada de EBITDA a caja sigue negativa en 2027 Y se necesita emisión
    externa nueva (reemplaza al "OCF negativo todo 2027" por la métrica de conversión + necesidad de funding, IA1).
- **Clasificación: SATÉLITE** (negocio operativo real, net cash, cíclico con tendencia — no especulativa/5x). Hurdle 15%.
- **Arquetipo:** cíclica. Métrica obligatoria: EV/EBITDA mid-cycle, rango 8-12x. Mid-cycle EBITDA ~$150M (por
  encima del promedio histórico; el uplift se descompone en WFE secular + mix, reconciliado arriba a ±19% del E[V]).
- **Factores/drivers:** WFE capex (Lam/AMAT), ciclo semis, AI/HBM memory capex. Correlaciona con UCTT/MKSI/cuello semicap.
- **Variant perception (afilada):** el consenso FY2027 (Zacks $1.620M, Yahoo $1.630M, ~+31%) YA descuenta el
  upcycle y es MÁS alcista que mi base ($1.580M). NO difiero en "¿hay upcycle?". Difiero en: (a) la **durabilidad
  del margen** post-2027 (el mercado parece pricear 17%+ estructural; yo lo veo cíclico), (b) la **severidad del
  bear** (el piso real 2023-24 es peor de lo que el precio actual descuenta), (c) la **dilución** futura (ATM
  agotado). Mi conclusión no es "el mercado no ve el ciclo" sino "el precio a $33 ya incorpora buena parte del
  upcycle y subestima el downside" → por eso NO llega al hurdle pese a ser un buen negocio en un gran sector.
- **Convicción: 0,40** (bajé de 0,42: el E[V] no supera el hurdle con el bear real; la tesis es "buen negocio,
  precio razonable, pero no margen de seguridad suficiente a $33").
- **Zona esperada: MANTENER** (E[V] $47,75 → compra ~$31,4 / recorte ~$37,9; precio $32,85 entre ambos). NO COMPRA:
  el retorno esperado (~13,3%) queda bajo el hurdle 15% una vez que el downside se investiga en serio.


### MKSI

# MEMO DE INVERSIÓN — MKS INC (MKSI) · deep fiel (método doc 101 + estándar post-ICHR) · 2026-12-18

**Frescura:** 10-Q 3T26 (period 2026-09-30, accn 0001193125-26-449631), 8-K/EX-99.1 3T26, 8-K de Ophir, notas del
convertible (oferta mayo-2024), SEMI dic-2026, comparable AEIS 3T26, consenso. Data pack 2026-12-18.

**Barrido de eventos materiales (cito o descarto):**
- **Ophir: venta a TTM por $650M all-cash** (8-K oct-2026), cierra 2T27. Material: desapalanca. Va al puente.
- **Convertible $1.4B (1,25% due 2030): condición de conversión CUMPLIDA → clasificado CORTO PLAZO.** Conversión
  a $154.32/acción (6.4799 sh/$1.000 → 9,07M acciones). **Capped call con tope $237.42** (MKS pagó $167.4M): entre
  $154.32 y $237.42 la dilución está NEUTRALIZADA. Precio hoy $211.64 → dentro del rango → **no diluye hoy**.
- **Prepago $100M del term loan B (nov-2026).** Buyback $500M autorizado. Dividendo $59M/año.
- **Recompra:** nueva autorización $500M (0 ejecutado 9m). Va al bear/base como opcionalidad, no como hecho.

---

## 1. Negocio y posición

MKS es un proveedor de **componentes/subsistemas con IP** para 3 mercados: **Semiconductor** ($638M 3T, +54% YoY),
**Electronics & Packaging** ($415M, +43%, el negocio de Atotech/PCB) y **Specialty Industrial** ($360M). A
diferencia de ICHR (integrador de bajo margen), MKS es **dueño de tecnología** (power delivery, vacío, fotónica,
químicos de PCB) → **GM 47% vs 16% de ICHR**: captura renta propia, no depende del poder de precio del OEM.
Spec-in en las plataformas de etch/depo. Comparable directo: **AEIS** (GM/EBITDA algo menores, más chico).

**Captura de valor: alta y diversificada.** Contrafáctico: reemplazar a MKS en power/vacío/fotónica tiene costo
de recalificación alto (spec-in). La debilidad NO es el margen (es bueno) sino el **balance apalancado** (legado
de la compra de Atotech 2022) — la tesis es tanto de ciclo como de **desapalancamiento**.

## 2. Funding y calidad financiera (POR FLUJO + estructura de capital)

**Al revés que ICHR: MKS GENERA caja fuerte.** OCF 9m $588M, capex 9m $128M → **FCF 9m +$460M**. Autofinanciado.
- **Deuda: ~$3,85B** = term loan ~$1,2B (prepagó $100M) + convertible $1,4B (+ otros). Caja $676M → **net debt
  ~$3,17B**. EV ~$17,5B.
- **Desapalancamiento en marcha:** FCF ~$500M/año + **Ophir $650M (2T27)** → la deuda neta baja a ~$1,5B hacia
  FY2029 (neto de dividendo + algo de buyback). Es un driver REAL de valor para el equity (menos deuda = más
  equity del mismo EV).
- **Convertible + capped call:** económicamente, a $211 el convertible NO diluye (capped call hasta $237.42) y
  cuesta solo 1,25%. Arriba de $237.42 diluye el exceso. Es deuda barata con un colchón anti-dilución.

**Test de atraso (con COVENANTS — estándar post-ICHR):** si el ciclo se atrasa 2 años, MKS aguanta holgado: FCF
positivo + caja $676M + Ophir. **Riesgo del covenant en el bear:** el term loan tiene ratio de apalancamiento; en
un valle de EBITDA (−30%) el leverage sube y podría apretar el covenant justo cuando el convertible vence (2030)
→ refinanciación a tasa más alta. NO es solvencia (el negocio genera caja), pero el bear tiene que modelar el
leverage + el muro del convertible 2030, no asumir refinanciación gratis. Capacidad teórica alta; vigilar el covenant.

## 3. Valuación que exige el precio

- Precio $211.64. **−52,7% desde $447.62** (máx 52s), mín $157.61. Compresión de múltiplo (el revenue CRECIÓ
  +28-54% YoY en el mismo tramo). A $157.61 (peor real) → ~8,8x EV/EBITDA = el PISO de valuación real.
- Market cap $14,31B; EV ~$17,5B. FY2026 rev $5,23B, Adj EBITDA ~$1,53B → **EV/EBITDA ~11,4x**, EV/ventas ~3,3x.
- **Qué exige el precio:** para rendir 15%/año a 3a desde $211, con el desapalancamiento (equity sube vs EV), el
  EBITDA terminal exigido ronda **$2,0-2,1B** a 11x (≈ +35% sobre el run-rate actual). Plausible con SEMI +32% 2027.

## 4. Escenarios — TABLAS por año × escenario (Adj EBITDA USD; horizonte FY2029; EV/EBITDA)

Tasa base: el ciclo WFE histórico da upcycles de 2-3 años; el consenso FY2027 es $6,47B (+24% sobre FY2026 $5,23B).
Probabilidades ancladas a eso: el upcycle 2027 es alto-probable (SEMI +32% + guía 4T + 3 mercados) → base 50%.

**BASE (p=0,50)** — upcycle per SEMI/consenso, margen estable ~29%:
| FY | Ventas | Adj EBITDA (29-30%) | FCF | Deuda neta |
|----|--------|---------------------|-----|-----------|
| 2026 | $5.23B | $1.53B | +$0.55B | $3.17B |
| 2027 | $6.30B | $1.85B | +$0.65B + Ophir $0.65B | $1.9B |
| 2028 | $6.80B | $2.00B | +$0.60B | $1.6B |
| 2029 | $7.20B | **$2.10B** | +$0.55B | $1.5B |

Salida **11x** → EV $23,1B − net debt $1,5B = equity $21,6B → **~$320/acción** (dilución menor arriba del cap $237).

**BULL (p=0,25)** — HBM/AI más fuerte + E&P acelera, margen 31%:
| FY | Ventas | Adj EBITDA | Deuda neta |
|----|--------|-----------|-----------|
| 2029 | $8.0B | **$2.48B** | $1.0B |

Salida **12x** → EV $29,8B − $1,0B = $28,8B → **~$415/acción**. (tasa base: ningún upcycle semicap sostuvo >32%/a tres años → confianza media.)

**BEAR (p=0,25)** — ANCLADO AL PISO REAL: el ciclo gira post-2027; MKS revierte hacia FY2024-25 ($3,6-3,9B) pero
con la base Atotech más grande. Ventas ~$5,0B, margen comprime a ~24% (el valle real de MKS post-Atotech):
| FY | Ventas | Adj EBITDA | Deuda neta |
|----|--------|-----------|-----------|
| 2029 | $5.0B | **$1.20B** | $2.3B (menos desapalancamiento) |

UNA penalidad: valle de margen con múltiplo **9x** (= la peor valuación REAL de MKS, 8,8x a $157.61). EV $10,8B −
net debt $2,3B = equity $8,5B → **~$127/acción** (−40%). El convertible NO diluye (precio < $154 conv). Refi del
convertible 2030 a tasa más alta es el costo, no la quiebra.

**Reconciliación métrica-obligatoria ↔ escenarios:** métrica del arquetipo (EV/EBITDA mid-cycle). Mid-cycle Adj
EBITDA ~$1,75B (entre el run-rate $1,53B y el pico del ciclo) × 10x = EV $17,5B − net debt $2B ≈ equity $15,5B →
**~$230/acción**. El E[V] de los escenarios es **~$320**. Diferencia **+39% (>20%)** → EXPLICACIÓN: los escenarios
incorporan (a) el **desapalancamiento** (Ophir + FCF bajan la deuda neta ~$1,7B = +$25/acción) y (b) crecimiento
secular hacia $7B que el mid-cycle estático no captura. Es defendible PERO es la palanca de más riesgo → el bear y
el mid-cycle marcan que buena parte del upside es desapalancamiento + múltiplo, no solo EBITDA. Baja la convicción.

## 4bis. Retorno — LAS DOS métricas (+ sensibilidad)

- **E[V] = 0,25·$383 + 0,50·$292 + 0,25·$122 = ~$272/acción** (reconciliado al puente determinista: el convertible
  DILUYE arriba del tope del capped call $237.42 — mi primer cálculo a mano lo subestimó; el motor lo corrigió).
  E[V]/precio 1,28x → **CAGR del valor esperado ~8,4%/año**.
- **Promedio ponderado de CAGR: ~7%/año** (bull +22%, base +11%, bear −17%).
- **Ambas por DEBAJO del hurdle 15%.** El desapalancamiento ayuda pero el precio ya descuenta buena parte del upcycle.
- **Sensibilidad:** si el base crece a 11x sobre mid-cycle (sin el crédito completo de desapalancamiento), ~$270 →
  10%/a; si el bear no comprime tanto (margen 26%, EBITDA $1,4B), E[V] ~$315 → ~14%/a. **La zona depende del crédito
  que se le dé al desapalancamiento + la severidad del valle.**

## 5. Futuro / invertibilidad

Arquetipo: **cíclica de calidad (IP) con desapalancamiento**. La "inflexión" doble: upcycle WFE (alto-probable) +
bajar la deuda (Ophir + FCF). Supuesto crítico: que el margen ~29-30% sea sostenible (no pico) Y que el
desapalancamiento se materialice (Ophir cierra, no se gasta todo en buyback). Test de atraso: aguanta; el riesgo
es el covenant del term loan en el valle + el muro del convertible 2030.

## 6. Riesgos / red flags

- **Apalancamiento** (net debt $3,17B): amplifica el bear; covenant + muro 2030.
- Ciclicidad WFE (el upcycle es el base, el giro post-2028 es el bear).
- Mid-cycle del memo ($1,75B) SUPERA el EBITDA histórico récord si la serie está mal medida — revisar (el pack
  tiene D&A con un tag viejo; el Adj EBITDA real viene del release, no del pack).
- Ejecución del desapalancamiento (Ophir sujeto a aprobaciones regulatorias; buyback compite por la caja).
- Integración/goodwill: $2,6B de goodwill (Atotech) — riesgo de impairment en un valle severo.

## 7. COMPROMISOS

- **Escenarios (FY2029, Adj EBITDA USD, EV/EBITDA):**
  - bull: $2.480.000.000 × 12,0 · p=0,25 · deuda neta terminal $1.0B
  - base: $2.100.000.000 × 11,0 · p=0,50 · deuda neta terminal $1.5B · incluye Ophir $650M
  - bear: $1.200.000.000 × 9,0 · p=0,25 · deuda neta terminal $2.3B (valle de margen, múltiplo = peor valuación real 8,8-9x)
- **Falsador principal (DURO, vara externa, calibrado, NO disparado):** "Adj EBITDA margin < 25% en DOS trimestres
  consecutivos" (30,7% hoy) → la calidad de margen (la tesis vs ICHR) se rompe. Vara pública (lo reporta). Límite
  2027-11-30. (Compuesto temporal → el Verificador NO debe disparar con un trimestre; BLANDO si no puede representar
  los 2-consecutivos.)
  - secundario (BLANDO, compuesto): revenue FY2027 < $5,8B **Y** semi no crece → el upcycle de SEMI no llegó a MKS.
  - secundario (BLANDO): el desapalancamiento NO avanza — deuda neta > $2,8B a fin de 2027 pese a Ophir (se gastó en buyback / Ophir no cerró).
- **Clasificación: SATÉLITE** (negocio de calidad, apalancado pero generador de caja — no especulativa). Hurdle 15%.
- **Arquetipo:** cíclica. Métrica obligatoria: EV/EBITDA mid-cycle, rango 8-12x. Mid-cycle Adj EBITDA ~$1,75B.
- **Instrumentos:** convertible $1,4B, conversión $154.32, 9,07M acciones potenciales, **capped call tope $237.42**,
  en deuda XBRL. Term loan ~$1,2B. (El capped call neutraliza dilución < $237.42: la ficha lo resuelve con hedge_cap.)
- **Factores/drivers:** WFE capex, ciclo semis, AI/HBM, PCB/advanced packaging (E&P). Correlaciona con AEIS, el cuello semicap, ICHR.
- **Variant perception:** el consenso FY2027 ($6,47B) ya descuenta el upcycle; NO difiero ahí. Difiero en que el
  mercado (de-rating −53%) parece dudar del **margen sostenible + el desapalancamiento**; mi base les da crédito
  PERO el precio a $211 ya incorpora buena parte → el retorno esperado NO supera el hurdle. La variant real: ¿el
  mercado castiga de más la deuda? El bear dice que el apalancamiento + el muro 2030 justifican parte del descuento.
- **Convicción: 0,42** (negocio de más calidad que ICHR, pero el retorno esperado ~11,8% < hurdle y el upside
  depende del desapalancamiento + múltiplo, no solo del EBITDA).
- **Zona esperada: MANTENER** (E[V] ~$296 → el retorno ~11,8% queda bajo el hurdle 15%, pero muy por encima del
  piso de RECORTE; el precio no da margen de seguridad suficiente a $211 pese a ser mejor negocio).


### LMND

# MEMO DE INVERSIÓN — LEMONADE (LMND) · deep fiel (aseguradora growth) · 2026-12-18

**Frescura:** 10-Q 3T26 (accn 0001691421-26-000068) + carta a accionistas 3T26, Investor Day (targets 2030), data
pack 2026-12-18. **Arquetipo distinto: aseguradora de crecimiento pre-profit → NO se valúa por EV/EBITDA actual
(negativo); se razona por IFP (prima en vigor), loss ratio y el camino a rentabilidad.**

**Barrido de eventos materiales + CORRECCIÓN DE DATOS (crítico):**
- **Deuda de General Catalyst: el pack dice $0, pero el 10-Q reporta $231,6M de "Borrowings under financing
  agreement" al 30-sep** (subió de $179,6M en mar, $206,4M en jun). Es un programa de financiación de adquisición
  de clientes (GC Customer Value Arranger, "synthetic agents" — NO es IA), con retorno alto para GC (~mid-teens).
  **NO es "sin deuda".** Lo incorporo como instrumento → la ficha reconcilia y lo marca (dato que el pack no leyó).
- **Hannover Re: facility nueva de hasta $250M** (jun-2026) para financiar marketing. Opcionalidad de funding, no girado.
- **No hay recompra ni M&A.** Dilución realizada 12m +4,3% (pero SBC alto: 11,8M acciones antidilutivas = 15%).

---

## 1. Negocio y posición

Aseguradora directa-al-consumidor (Renters, Home, Pet, Car, Life) con cotización y siniestros automatizados por IA.
Gana por (a) **margen técnico** (loss ratio bajo + expense ratio bajando con escala) y (b) **float**. Modelo
asset-light, de alto crecimiento: **IFP $1,55B (+34% YoY)**, revenue $336M 3T (+73%, por menor cesión de reaseguro).
**Car IFP +63%** es el motor de crecimiento. Contrafáctico/ventaja: marca + UX + data/IA en underwriting; pero el
negocio asegurador es competitivo y de capital intensivo (reservas), y la ventaja de IA todavía no se tradujo en
un loss ratio estructuralmente mejor que el de incumbentes.

## 2. Funding y calidad financiera (POR FLUJO — y acá está la trampa del "FCF")

- **Loss ratio bruto 65%** (subió de 62% YoY) — el KPI central de una aseguradora. 65% es razonable pero NO
  mejor-en-clase; la tesis de "IA mejora el loss ratio" todavía no está demostrada (empeoró YoY).
- **Adj EBITDA −$20,4M** (mejora de −$25,6M); guía: primer trimestre de adj EBITDA positivo este Q, **2027 positivo
  anual**, profit (GAAP) hacia 2028.
- **El "adjusted FCF positivo 6 trimestres" es ENGAÑOSO:** incorpora la financiación de GC (que es DEUDA, no flujo
  operativo). El crecimiento consume capital estatutario y se financia con GC/Hannover (deuda) + SBC (dilución).
  **No es FCF distribuible** — es crecimiento financiado con terceros. Usar "caja + patrimonio" como piso cuenta la
  caja dos veces: en una aseguradora esa caja respalda reservas.
- **Balance corregido:** caja/liquidez $442M − **GC borrowings $231,6M** = net cash real ~$210M (no $442M). El
  programa de GC crece con el marketing → la deuda sube mientras crece.

## 3. Valuación que exige el precio

- Precio $42,36. **−58% desde $99,90** (máx 52s), mín $33,88. Market cap $3,30B; **EV corregido ~$3,09B** (market
  cap + GC $231,6M − caja $442M). **EV/IFP ~2,0x**; EV/revenue ~3,9x.
- **Métrica correcta = EV/IFP + camino a rentabilidad, NO EV/EBITDA (hoy negativo).** Qué exige el precio: para
  rendir el hurdle, el IFP tiene que llegar a ~$3,5-4B en 2029 CON loss ratio mid-60s y margen adj EBITDA ~8-10%, y
  el múltiplo EV/IFP NO colapsar. El Investor Day apunta a **IFP $5B / EBITDA ~$475M en 2030** — mi base queda por
  DEBAJO de esa aspiración (el management es más optimista).

## 4. Escenarios — por año × escenario (métrica terminal: adj EBITDA FY2029, ya rentable; EV/EBITDA)

Nota: al ser pre-profit, anclo el terminal a 2029 (ya rentable per guía 2027) pero cruzo con EV/IFP para que el
múltiplo sea coherente. Tasa base: pocas insurtech llegaron a profit sostenido; la mayoría diluyó o se estancó →
probabilidad bear material.

**BASE (p=0,45):** IFP $1,55B → $2,2B (2027) → $3,0B (2028) → $3,6B (2029); loss ratio mid-60s; adj EBITDA margin
sube a ~9% de revenue → EBITDA 2029 **~$280M**. Deuda neta: GC crece pero la caja aguanta → ~$150M net debt.
Salida **15x** (grower rentable) → EV $4,2B − deuda neta $150M = equity $4,05B / ~88M acciones (SBC) → **~$46/acción**.

**BULL (p=0,25):** el loss ratio mejora con IA + Car escala; IFP $4,5B 2029, EBITDA ~$400M, salida **18x** → EV
$7,2B − $100M = $7,1B / 88M → **~$81/acción**. (Sin ancla empírica de loss-ratio estructural mejor → confianza baja.)

**BEAR (p=0,30):** el crecimiento se estanca / el loss ratio se deteriora (catástrofes, Car mal suscripto) + la
dependencia de GC/Hannover aprieta; IFP $2,8B, adj EBITDA apenas ~$100M, salida **12x** → EV $1,2B − deuda neta
$300M = equity $900M / 88M → **~$10/acción** (−76%). Vara de valuación real: a $33,88 (mín 52s) EV/IFP ~1,7x = piso.

**Reconciliación métrica↔escenarios:** EV/IFP del base 2029 = $4,2B/$3,6B = 1,17x (vs 2,0x hoy) — el múltiplo de
prima BAJA, consistente con un negocio que madura y crece menos. Coherente (no es un colapso injustificado). El
mid-cycle no aplica limpio (pre-profit); la vara es EV/IFP + el camino a EBITDA.

## 4bis. Retorno — LAS DOS métricas

- **E[V] = 0,25·$81 + 0,45·$46 + 0,30·$10 = ~$44/acción.** E[V]/precio 1,04x → **CAGR del valor esperado ~1,3%/año**.
- **Promedio ponderado de CAGR: ~0% / negativo** (bull +24%, base +3%, bear −38%: la cola bear pesa muchísimo).
- **Muy por debajo del hurdle.** Precio ≈ valor; sin margen de seguridad. La asimetría del bear (−76%) es el riesgo real.

## 5. Futuro / invertibilidad

Arquetipo: **aseguradora growth pre-profit, financiada con deuda de terceros + SBC.** Inflexión: el primer año de
adj EBITDA positivo (2027) + que el loss ratio mejore estructuralmente (no probado). Test de atraso: si el profit
se corre a 2029-30, la dependencia de GC/Hannover crece (más deuda/dilución); no es quiebra (hay capital) pero el
equity se diluye. Supuesto crítico: que la IA baje el loss ratio por debajo de los incumbentes de forma durable —
HOY el loss ratio EMPEORÓ (62%→65%).

## 6. Riesgos / red flags

- **"Sin deuda" es falso:** $231,6M de GC (costo alto) + facility Hannover; el pack lo omitía.
- **Loss ratio empeoró** (62%→65%): la tesis de IA todavía no se ve en el KPI central.
- **Dilución/SBC alto** (15% antidilutivas); crecimiento financiado con terceros + equity.
- **FCF "ajustado" engañoso** (incluye financiación de GC).
- Catástrofes / ciclo de suscripción (Car recién escala, poco historial de pérdidas).

## 7. COMPROMISOS

- **Escenarios (FY2029, adj EBITDA USD, EV/EBITDA; cruzado con EV/IFP):**
  - bull: $400.000.000 × 18,0 · p=0,25 · IFP $4,5B
  - base: $280.000.000 × 15,0 · p=0,45 · IFP $3,6B · deuda neta $150M
  - bear: $100.000.000 × 12,0 · p=0,30 · IFP $2,8B · deuda neta $300M (dependencia de GC aprieta)
- **Falsador principal (DURO, vara externa, calibrado, NO disparado):** "Gross loss ratio > 75% TTM" (65% hoy) → la
  calidad de suscripción (el corazón de la tesis) se rompe. Vara pública (lo reporta cada trimestre). Límite 2027-11-30.
  - secundario (BLANDO, compuesto): adj EBITDA sigue NEGATIVO en FY2027 **Y** las borrowings de GC+Hannover > $500M
    → el camino a profit depende de más financiación externa, no de la operación.
  - secundario (BLANDO): IFP crece < 20% en 2027 → el motor de crecimiento (Car) se desacelera.
- **Clasificación: SATÉLITE** (negocio operativo real, $1,55B IFP — no pre-revenue; pero pre-profit y financiación-
  dependiente → convicción baja). Hurdle 15%.
- **Arquetipo:** aseguradora growth. Métrica obligatoria: **EV/IFP** (prima en vigor), rango 1,0-2,5x — NO EV/EBITDA
  sobre un EBITDA negativo. (Para el motor uso EBITDA terminal 2029 ya rentable, cruzado con EV/IFP para coherencia.)
- **Instrumentos:** GC borrowings $231,6M (term_debt, en deuda — el pack lo omitía); Hannover facility (no girado).
- **Factores/drivers:** ciclo de suscripción P&C, tasas (float), crecimiento de Car, costo de CAC/financiación.
- **Variant perception:** el consenso ya modela la inflexión a profit (es la guía de la empresa); NO difiero ahí.
  Difiero en: (a) el loss ratio NO está mejorando (empeoró) → la tesis de "IA mejora la suscripción" no se ve; (b)
  la deuda de GC + Hannover hace el crecimiento más caro de lo que el "adj FCF positivo" sugiere; (c) la cola bear
  de una insurtech pre-profit es más gorda de lo que el precio descuenta. Mi conclusión: precio ≈ valor, sin margen.
- **Convicción: 0,35** (negocio real y creciendo, pero pre-profit, loss ratio empeorando, financiación-dependiente,
  y el retorno esperado ~1% no compensa la cola bear).
- **Zona esperada: RECORTE** (E[V] ~$44 ≈ precio $42; retorno ~1,3% muy por debajo del piso de 8% → no es compra ni
  mantener con convicción; el precio ya incorpora la inflexión y subestima el downside).


### BELFB

# MEMO DE INVERSIÓN — BEL FUSE (BELFB) · deep fiel (industrial de calidad, dual-class) · 2026-12-18

**Frescura:** 8-K/EX-99 3T26 (accn 0001437749-26-033795), 10-K FY2025, 424B5 de la emisión mayo-2026, 8-K de
Enercon (dic-2026). Data pack 2026-12-18.

**Barrido de eventos materiales + CORRECCIÓN DE DATOS:**
- **DUAL-CLASS (crítico): Class A 2.115.263 + Class B 12.324.187 = ~14,44M acciones totales.** El pack trae la
  Class B (12,3M) + un tag XBRL STALE de 2011 (2,17M) → cuenta mal. market_cap/precio ($3.072M/$212,78) = 14,44M
  → el fix dual-class usa ese total y lo flagea. **Valuar con 12,3M (solo Class B) INFLA el valor/acción ~17%.**
- **Emisión mayo-2026: 1.725.000 acciones Class B a $266, ~$458,9M brutos** (fondeó el desapalancamiento + Enercon).
  → ~14% más acciones vs antes. (El memo anterior la omitía.)
- **Enercon: compró el 20% restante por $117M, cerró 16-dic-2026 → 100% ownership** (antes 80%, EV $400M nov-2024).
  Elimina el interés minoritario; el EBITDA consolidado ahora es 100% de Bel.
- **Recompra:** 0. Dividendo chico.

---

## 1. Negocio y posición

Fabricante de **componentes electrónicos** (magnetics, power, connectivity, fuses) para **defensa, datacenter/AI
power, networking, aeroespacial**. Negocio de calidad: **GM 40,9%** (sube), Adj EBITDA **23,8%** — márgenes muy por
encima de un ICHR (16%), más cerca de un dueño de IP. La tesis: mezcla estructural hacia **defensa + power para
datacenters** (mayor margen, más sticky) + la integración de **Enercon** (power israelí, defensa/aero). Ventaja:
posiciones de nicho con diseño-in y switching cost; pero es un agregado de nichos, no un moat único.

## 2. Funding y calidad financiera (POR FLUJO)

- **Genera caja:** OCF 9m $66M, capex $11M → FCF 9m ~$55M. Autofinanciado.
- **Balance tras la emisión:** la emisión mayo-2026 ($458,9M) + FCF fondearon el desapalancamiento de la deuda de
  Enercon y el 20% restante ($117M dic). Caja $333M; deuda modesta → ~net cash / bajo apalancamiento. El "sin
  deuda" existe GRACIAS a la emisión (dilución +14%), no a la generación orgánica — hay que decirlo.
- **Enercon 100%:** el EBITDA consolidado sube (ya no se resta el 20% minoritario), pero se pagó $117M por él.

## 3. Valuación que exige el precio

- Precio $212,78. **−36,5% desde $335,29** (máx 52s), mín $166,41. **Es la MENOS castigada del set** (vs ICHR −71%,
  MKSI −53%, LMND −58%) → el mercado la sigue premiando por calidad.
- Market cap $3.072M (con 14,44M acciones). EV ~$3,0-3,1B (bajo apalancamiento). Adj EBITDA run-rate 3T×4 ~$210M →
  **EV/EBITDA ~14,5x**, el MÁS CARO del set. EV/ventas ~3,5x.
- **Qué exige el precio:** para 15%/a a 3a, con 14,44M acciones, EBITDA terminal ~$290M a 13x — es +38% sobre el
  run-rate, exigente para un negocio que ya está a 14,5x (poco margen de re-rating; el retorno depende del EBITDA).

## 4. Escenarios — por año × escenario (Adj EBITDA USD; FY2029; EV/EBITDA)

Tasa base: defensa/datacenter-power creciendo mid-teens; Bel históricamente creció por M&A + ciclo. 14,44M acciones.

**BASE (p=0,50):** rev $860M (2026) → $1,0B (2029); margen Adj EBITDA ~24-25% → EBITDA 2029 **~$245M**. Salida **13x**
→ EV $3,19B − net debt ~$50M = equity $3,14B / 14,8M acciones (dilución) → **~$212/acción**.

**BULL (p=0,25):** defensa + datacenter aceleran, margen 26%, EBITDA **$290M**, salida **14x** → EV $4,06B → **~$270/acción**.

**BEAR (p=0,25) — ANCLADO AL REAL (no el benigno del memo anterior):** el ciclo de componentes gira + normalización de
márgenes a ~19-20% (el promedio histórico, no el pico 24%); rev $800M, EBITDA **~$150M**. UNA penalidad: valle de
margen con múltiplo **11x** (normalizado) → EV $1,65B − net debt $100M = equity $1,55B / 14,8M → **~$105/acción**
(−51%). Vara real: a $166,41 (mín 52s) EV/EBITDA ~11x = piso de valuación.

**Reconciliación métrica↔escenarios:** mid-cycle Adj EBITDA ~$190M × 11x (bajo del rango) = EV $2,09B → equity ~$2,04B
/14,8M → ~$138/acción. El E[V] de escenarios es **~$200** (+45% >20%) → EXPLICACIÓN: el base/bull tienen EBITDA
terminal ($245M) por ENCIMA del mid-cycle ($190M) porque el mix defensa/datacenter + Enercon suben el nivel
estructural. PERO el mid-cycle marca que buena parte del valor es el crecimiento del margen, no probado como
permanente → baja la convicción (y es lo que el Verificador va a marcar: EBITDA terminal > récord).

## 4bis. Retorno — LAS DOS métricas

- **E[V] = 0,25·$270 + 0,50·$212 + 0,25·$105 = ~$200/acción.** E[V]/precio 0,94x → el valor esperado está LIGERAMENTE
  por DEBAJO del precio → **retorno esperado ~−2%/año**. (La emisión + el precio alto dejan poco margen.)
- **Promedio ponderado de CAGR: ~−3%/año** (bull +8%, base ~0%, bear −17%).
- **Por debajo del hurdle Y del precio.** A 14,44M acciones (no 12,3M), BELFB se paga de más para la trayectoria actual.

## 5. Futuro / invertibilidad

Arquetipo: **industrial de calidad, cíclico, en consolidación (M&A).** Inflexión: continuidad del mix defensa/
datacenter + integración de Enercon a margen alto. Test de atraso: aguanta holgado (net cash, FCF+). Supuesto
crítico: que el margen 24% sea estructural (vs promedio histórico ~19-20%) — si revierte, a 14,5x no hay piso.

## 6. Riesgos / red flags

- **Valuación plena (14,5x)** — la más cara del set, con el menor castigo de precio → poco margen de seguridad.
- **Dilución +14%** (emisión mayo) — el "sin deuda" se compró con equity.
- Margen 24% vs promedio histórico ~19-20%: ¿estructural o pico? (el Verificador marca EBITDA terminal > récord).
- Integración Enercon + $117M por el 20% + earnouts.
- Dual-class: el conteo correcto (14,44M) es material para el valor/acción.

## 7. COMPROMISOS

- **Escenarios (FY2029, Adj EBITDA USD, EV/EBITDA):**
  - bull: $290.000.000 × 14,0 · p=0,25
  - base: $245.000.000 × 13,0 · p=0,50 · 14,44M acciones (dual-class)
  - bear: $150.000.000 × 11,0 · p=0,25 (valle de margen a promedio histórico, múltiplo normalizado = peor valuación real 11x)
- **Falsador principal (DURO, vara externa, calibrado, NO disparado):** "Gross margin < 38% en DOS trimestres
  consecutivos" (40,9% hoy) → la mejora de mix/margen se revierte. Dato GAAP público. Límite 2027-11-30.
  - secundario (BLANDO, compuesto): revenue defensa+datacenter NO crece **Y** Adj EBITDA margin < 21% → el mix no sostiene el margen.
- **Clasificación: SATÉLITE** (industrial de calidad, net cash, cíclico — no especulativa). Hurdle 15%.
- **Arquetipo:** cíclica. Métrica obligatoria: EV/EBITDA mid-cycle, rango 8-12x. Mid-cycle Adj EBITDA ~$190M.
- **Dual-class:** 14,44M acciones (Class A 2,115M + Class B 12,324M) — NO 12,3M. (El fix determinista lo corrige vía market_cap/precio + flag.)
- **Factores/drivers:** defensa capex, datacenter/AI power, ciclo de componentes electrónicos, M&A.
- **Variant perception:** es la MENOS castigada (−36% vs −53/−71% del resto) → el mercado ya le paga la calidad. NO
  difiero en que es buen negocio; difiero en que a 14,5x + con la dilución de la emisión, el PRECIO ya incorpora el
  mix de margen alto como permanente, y con el conteo correcto (14,44M) el retorno esperado es ~0. La variant: el
  mercado trata el margen 24% como estructural; el bear dice que el promedio histórico es ~19-20%.
- **Convicción: 0,40** (buen negocio, pero el más caro y el menos castigado → el precio no deja margen; retorno ~0).
- **Zona esperada: RECORTE** (E[V] ~$200 < precio $212; el valor esperado quedó por debajo del precio con el conteo
  correcto de acciones → se paga de más para la trayectoria actual).
