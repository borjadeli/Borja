# Certificación PILOTO ICHR end-to-end (memo v2 + pipeline) — 2026-12-18

> Re-hecho ICHR tras IA1+IA2: memo v2 con las 4 exigencias nuevas (funding real, tablas por escenario,
> reconciliación métrica↔escenarios, bear anclado al piso real 2023-24) + corrido ENTERO por el pipeline
> arreglado (6 fixes) para que esta vez SÍ se certifique end-to-end (el hueco que marcó IA1).

## Resultado del motor + Verificador (salida REAL del pipeline)
- **estado: VIGENTE · zona: MANTENER · clase: satelite**
- gatillos: compra $31.479 · recorte $38.0053 · salida $60.4764
- precio $32.85 · E[V] $47.88 · retorno esperado 13.4%/año · convicción None0.40
- datos_conflicted: False (C3 reconcilió memo↔puente) · sin nota de cobertura parcial (Fix B: citas pasadas)
- veredicto Verificador: **review** (no FAIL) — 2 refinamientos de extracción: tracción 3/4 sin claim vinculante; falsador sin vara_externa estructurada.
- notas del Verificador (lo que cazó SOLO):
  - central c1: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
  - central c2: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
  - central c3: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
  - calibración bull (D3): bull sin ancla empírica (sin_muestra): juicio del analista, no calibrable
  - mid-cycle ebitda $150M SUPERA el récord histórico $121M de la serie — no es normalización sino expansión (revisar)

## Certificación de los 6 fixes (end-to-end, lo que IA1 no pudo validar antes)
- **C1** clase presente ('satelite') → VIGENTE (no el fallback especulativa/5x ni sin_clasificar).
- **C2** el packet del PM ya no imprime 'se paga de más' (motor único).
- **C3** memo↔puente reconciliado (<5%) → NO conflicted; el valor del motor ($47.88) ≈ el del memo ($47.75).
- **Fix B** citas nativas pasadas → chequeo literal corrió, sin marca de cobertura parcial.
- **A9 / dual-class**: no aplican a este nombre (no hay inacción del PM ni estructura dual-class).

## Qué evaluar
¿El memo v2 cierra las correcciones de IA1+IA2 (funding real, bear en piso real, tablas por escenario,
reconciliación, variant vs consenso, dos métricas de retorno)? ¿La zona MANTENER a 13.4% es correcta?
¿Algo más antes de escalar a MKSI/LMND/BELFB/SHMD al mismo estándar?

---
## MEMO v2 (Turno 1)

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
