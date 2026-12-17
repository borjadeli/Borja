# Auditoría — 5 fichas frescas (corrida POST-FIX, método nuevo doc 101) + análisis del PM

> Generado 2026-12-17. Corrida **post-fix**: reemplaza al export de las 16:22 (pre-fix, con los errores que
> ya auditamos). **Protocolo de validación:** 3 fichas por **goteo** (Analista en flat, $0 API de BORJA) + 2
> por **BORJA** (comité real, Opus Turno 1 vía API) — las 2-por-BORJA tienen que producir lo MISMO que el goteo.

**Qué auditar:** (1) calidad de los 5 deeps del método nuevo (PENSAR→EXTRAER: memo + extracción estructurada +
Verificador); (2) la decisión del PM; (3) **¿las 2-por-BORJA (MKSI, LMND) coinciden con lo que haría el goteo?**

## Contexto del método (doc 101)
- Analista = Opus profundo. Turno 1 = MEMO en prosa (razonamiento, fuente de verdad). Turno 2 = extracción de campos con anclas (cita textual del memo → fidelidad checkeable por código).
- Verificador determinista: contrasta claims numéricos vs XBRL point-in-time. Fuente no-primaria (press release) ya NO bloquea → pasa como OBSERVACIÓN (el PM juzga con contexto). Cita inventada / contradicción-XBRL siguen duras. Dato CENTRAL numérico de fuente no-primaria SIN XBRL → ficha no VIGENTE (EN_REVISION) hasta reconciliar.

| # | Ticker | Vía | Veredicto | Convicción | Ficha | Zona |
|---|---|---|---|---|---|---|
| 1 | **ICHR** | goteo | PASS | 0.4 | VIGENTE | RECORTE |
| 2 | **SHMD** | goteo | PASS | 0.3 | EN_REVISION | SALIDA |
| 3 | **BELFB** | goteo | PASS | 0.42 | VIGENTE | RECORTE |
| 4 | **MKSI** | BORJA (API real) | PASS | 0.4 | VIGENTE | RECORTE |
| 5 | **LMND** | BORJA (API real) | PASS | 0.35 | EN_REVISION | MANTENER |

---

## ICHR — vía **goteo** · veredicto Verificador: **PASS** · convicción analista 0.4
- **Ficha:** VIGENTE · zona **RECORTE** · precio $32 · gatillos compra/recorte/salida: {'compra': 11.9492, 'recorte': 31.3385, 'salida': 47.4281}
- **Negocio/posición:** Integrador de subsistemas de entrega de fluidos/gases para equipos WFE; clientes OEM concentrados (Lam, AMAT). Captura MENOS renta que un dueño de componentes propietarios; palanca = subir contenido propietario (mayor margen) dentro del módulo. Bajo margen (non-GAAP GM 16%), alta concentración.
- **Valuación que exige el precio:** EV $1,12B = ~0,9x ventas FY26 y ~9,7x EBITDA run-rate (~$115M): el mercado NO paga el pico (la acción cayó 71,6% desde $113). Para rendir ~12% a 3a desde $32 pide EBITDA terminal ~$175M (vs ~$115M) a 10x: +50% de EBITDA en 3 años — plausible en el upcycle PERO exige que el margen no se comprima y 2029 no sea valle.
- **Underwriting:** arquetipo=ciclica · métrica=EV/EBITDA mid-cycle [8.0–12.0] · mid-cycle=$120M · status=INCOMPLETE
  - pérdida permanente si: Digestión WFE post-2028 + compresión de margen (integrador bajo margen, concentración OEM) → EBITDA ~$72M a 9x → ~$17/acción; piso blando por net cash $94M + patrimonio tangible
- **Bull:** Upcycle estructural (capex IA/HBM); sube contenido propietario y el margen expande a ~11%  ·  **Bear:** El ciclo WFE gira post-2028 + compresión de margen (integrador bajo margen, precio de OEM)
- **Escenarios:** bull p=0.25 ebitda=$220M ×11.0 @3a | base p=0.5 ebitda=$160M ×10.0 @3a | bear p=0.25 ebitda=$72M ×9.0 @3a
- **Falsador principal:** La tesis de mejora de margen falla: el non-GAAP gross margin cae por DEBAJO de 15% dos trimestres seguidos (límite 2028-02-28)
  - secundario: El crecimiento de ventas de ICHR en 2027 queda >15pts POR DEBAJO del WFE de SEMI (ICHR <17% vs WFE +32%) → pérdida de contenido/cuota
  - secundario: El OCF sigue NEGATIVO todo 2027 y el net cash se da vuelta → emisión dilutiva forzada
- **Observaciones Verificador (contexto p/PM):** central C7: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL · central C9: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL · calibración bull (D3): bull sin ancla empírica (sin_muestra): juicio del analista, no calibrable

<details><summary>MEMO Turno 1 completo (6068 chars)</summary>

```
MEMO DE INVESTIGACIÓN — ICHOR HOLDINGS (ICHR) · deep a fondo (validación auditoría) · 2026-12-17

1. NEGOCIO Y POSICIÓN
Ichor integra subsistemas de entrega de fluidos y gases para equipos de fabricación de semiconductores (WFE):
módulos de gas/químicos que les vende a los OEM (Lam Research y Applied Materials son la mayoría de las ventas).
Es un INTEGRADOR de bajo margen, no un dueño de componentes propietarios: captura menos renta que un UCTT o un
fabricante de válvulas, y tiene alta concentración de clientes y poder de negociación de los OEM. Su esfuerzo
estratégico es subir el "contenido propietario" (componentes de mayor margen dentro del módulo) — ESA es la
palanca de margen, y es la que hay que vigilar. Q3-2026: ventas $328,7M (+37% YoY, +12% QoQ), non-GAAP GM 16,0%
(+190pb secuencial, por mix hacia componentes de mayor margen), EPS non-GAAP $0,63.

2. DÓNDE ESTÁ EN EL CICLO (externo, obligatorio)
ICHR es CÍCLICO y hoy está en la parte ASCENDENTE del ciclo WFE. SEMI (dic-2026) proyecta WFE +34% en 2026, +32%
en 2027 y +16% en 2028, empujado por HBM/memoria avanzada y lógica de punta. La empresa guía 4T26 $345-365M
("~+50% vs 4T25"), crecimiento FY2026 ~30% (→ ~$1.235B, vs FY2025 $947,65M y el récord histórico $1.28B de 2022),
y para 2027 "crecimiento secuencial con las ganancias creciendo >2x las ventas" + visibilidad "bien entrado 2027".
El consenso modela ~$1.65B para FY2027 (+~34%, en línea con el WFE) y los targets están en $55-70 (Moderate Buy),
aunque recortados tras el 3T (TD Cowen $100→$55, B.Riley $85→$70). **NO peleo el upcycle 2026-2028**: la demanda y
el sector lo respaldan. La discusión es la DURABILIDAD y el MARGEN, no si 2027 crece.

3. CALIDAD FINANCIERA (honesta)
Balance: caja $213,5M, deuda $119,1M (term loan: $112,8M LP + $6,25M corriente — NO es "sin deuda"), net cash
~$94,4M. PERO el flujo operativo es NEGATIVO en la rampa: OCF 3T26 −$28,8M, 9M26 −$47,6M (el crecimiento consume
working capital: inventario + cuentas por cobrar). Capex 9M $25,5M. Es decir: a pesar del "net cash", ICHR está
QUEMANDO caja mientras crece, y el net cash se construyó con emisiones (ATM) + dilución (~9% 12m). Esto importa:
un cíclico de bajo margen que quema caja en el upcycle tiene poco colchón si el ciclo gira.

4. VALUACIÓN — QUÉ EXIGE EL PRECIO
A $32,24: market cap $1,21B, EV $1,12B. Sobre FY2026 (~$1.235B ventas, EBITDA ~$115M run-rate) eso es ~0,9x
ventas y ~9,7x EV/EBITDA. No es caro para un cíclico en upcycle; el mercado NO está pagando el pico (la acción
cayó 71,6% desde $113). Para rendir ~12% a 3 años desde $32 hay que llegar a un equity terminal ~$45/acción
(~$1,75B EV), lo que pide EBITDA terminal ~$175M (vs ~$115M hoy) a 10x: +50% de EBITDA en 3 años. Plausible en el
upcycle, PERO exige que el margen no se comprima y que 2029 no sea un valle profundo.

5. ESCENARIOS (3 años, terminal ~FY2029) — bear con UNA sola penalidad
- BULL (p=0,25): el upcycle es estructural (capex IA/HBM sostenido), ICHR sube contenido y el margen se expande a
  ~11%. Ventas FY29 ~$2,0B, EBITDA ~$220M, salida 11x ⇒ ~$60/acción (+86%, ~23%/año). Consistente con los targets.
- BASE (p=0,50): surfea el upcycle a 2028 y 2029 NORMALIZA a mid-cycle. Ventas ~$1,6B, EBITDA margin ~10% ⇒ ~$160M,
  salida 10x ⇒ ~$40/acción (~+24% total, ~7,5%/año).
- BEAR (p=0,25): el ciclo gira post-2028 + compresión de margen (integrador de bajo margen, precio de los OEM).
  Ventas FY29 ~$1,1B, margin ~6,5% ⇒ EBITDA ~$72M. UNA penalidad: múltiplo NORMALIZADO 9x (no un múltiplo de valle
  sobre EBITDA de valle) ⇒ ~$17/acción (−47%, ~−19%/año). Piso blando: net cash $94M + patrimonio tangible.
Valor esperado terminal ≈ $39-40. CAGR del valor esperado ≈ 7% desde $32,24 (y ~16% desde ~$25). E[V]/precio ≈ 1,22:
el valor esperado SUPERA al precio — NO está sobrevaluada; simplemente rinde por DEBAJO del hurdle a este precio.

6. VARIANT PERCEPTION (dónde difiero del consenso)
Consenso: bullish, targets $55-70, extrapola el upcycle WFE. Mi diferencia NO es sobre 2027 (ahí coincido con el
sector) sino sobre la DURABILIDAD y el MARGEN: ICHR es un integrador de bajo margen con concentración OEM que
captura poco del upcycle; a $32 el riesgo/retorno es JUSTO, no barato. La variant es bajista-de-grado: "el mercado
precia una expansión de margen y una durabilidad que la estructura del negocio (16% GM, OEM-dependiente) no
garantiza". Se resuelve con la TRAYECTORIA DE MARGEN en 2027 (¿el contenido propietario sube el GM a 17-18%?) y
con si 2029 normaliza o no.

7. FALSADORES (vara pública, capturan la ruptura económica, NO nacen disparados)
- PRINCIPAL: el non-GAAP gross margin cae por DEBAJO de 15% dos trimestres seguidos (hoy 16% y expandiendo → NO
  disparado). Captura el quiebre real (la tesis de mejora de margen falla). Vara externa: margen vs UCTT y el
  comportamiento de precios de Lam/AMAT. Medible: earnings trimestrales.
- SECUNDARIO (vara externa): el crecimiento de ventas de ICHR en 2027 queda >15pts POR DEBAJO del WFE de SEMI (ICHR
  <17% con WFE +32%) → pérdida de contenido/cuota. Medible: 10-K FY2027 vs SEMI.
- CAJA: el OCF sigue NEGATIVO todo 2027 y el net cash se da vuelta, forzando una emisión dilutiva. Captura el riesgo
  de financiación del working capital.

8. RED FLAGS / HONESTIDAD
Concentración OEM (Lam/AMAT); margen estructuralmente bajo (16%); OCF negativo en la rampa (quema de WC); dilución
~9%/12m; deuda $119M (term loan) — chico pero existe. Brechas: no modelé los términos exactos del term loan ni el
split de contenido propietario por trimestre (lo ideal para el próximo deep).

9. CONCLUSIÓN Y CONVICCIÓN
Tesis defendible: cíclico de bajo margen en upcycle real, ni caro ni barato a $32. El valor esperado (~$40) supera
al precio pero el retorno (~7%/año) queda por DEBAJO del hurdle — NO es sobrevaluación, es "rinde poco a este
precio". Con margen de seguridad (≤$26-27) sería atractivo. Convicción 0,40. Zona esperada MANTENER/RECORTE según
el precio del día (a $32 cerca del límite; a $28 era MANTENER claro). NO forzar compra; vigilar la trayectoria de
margen y el gatillo de precio.
```

</details>

---

## SHMD — vía **goteo** · veredicto Verificador: **PASS** · convicción analista 0.3
- **Ficha:** EN_REVISION · zona **SALIDA** · precio $2 · gatillos compra/recorte/salida: {'compra': 0.1395, 'recorte': 0.1913, 'salida': 0.7653}
- **Negocio/posición:** Equipos de manufactura avanzada (electrónica/semis, fotovoltaica) alemán; turnaround apalancado con order book recuperando (China). Data 2ª clase (foreign filer, 20-F).
- **Valuación que exige el precio:** EV ~$230M / revenue ~€110M = ~2x; exige que la guía 2026 (>12% margen) se sostenga Y el balance desapalanque — no demostrado.
- **Underwriting:** arquetipo=ciclica · métrica=EV/EBITDA adj mid-cycle [7.0–12.0] · mid-cycle=None · status=INCOMPLETE
  - pérdida permanente si: Order book no convierte + refinanciación cara del balance apalancado → dilución fuerte del equity
- **Bull:** Recuperación China+fotovoltaica se consolida; revenue €160M, margen 14%  ·  **Bear:** Order book no convierte, refinanciación cara → breakeven + dilución
- **Escenarios:** bull p=0.25 ebitda=$22M ×10.0 @3a | base p=0.45 ebitda=$14M ×7.0 @3a | bear p=0.3 ebitda=$2M ×5.0 @3a
- **Falsador principal:** Revenue FY2026 < €95M desmiente la recuperación (límite 2027-04-30)
  - secundario: Adj EBITDA margin FY2026 < 10% (guía >12% no se sostiene)
- **Observaciones Verificador (contexto p/PM):** central s3: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL · calibración bull (D3): bull sin ancla empírica (sin_muestra): juicio del analista, no calibrable
- ⚠️ **datos_conflicted=True** → ficha EN_REVISION (no comprable). notas_verificador ficha: ['central S1: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL', 'central S2: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL', 'central S3: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL', 'central S4: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL', 'calibración bull (D3): bull sin ancla empírica (sin_muestra): juicio del analista, no calibrable', 'dato CENTRAL numérico de fuente no-primaria sin contraste XBRL → no verificable; ficha no VIGENTE hasta reconciliar contra fuente primaria (auditoría IA2)']

<details><summary>MEMO Turno 1 completo (2460 chars)</summary>

```
# MEMO SHMD — SCHMID Group N.V. (goteo, control positivo / foreign filer)

**Negocio.** Fabricante alemán (fundado 1864) de equipos de manufactura avanzada para electrónica/semis, fotovoltaica,
glass y energía. Foreign filer (20-F), NASDAQ desde mayo-2024 vía SPAC. Data de 2ª clase (Yahoo quoteSummary; sin XBRL
trimestral fino) → convicción limitada por acceso a evidencia, no solo por el negocio.

**Números (FY2025).** Revenue ~€110M (H1 60 / H2 50). Adj EBITDA €6,3M PERO IFRS EBITDA −€62,8M (impairments/one-offs
grandes — baja calidad de ganancia). Order intake 2025 >€90M; guidance 2026: revenue >€100M, adj EBITDA margin >12%
(≈€12M+), order intake ~€114M. Recuperación liderada por China; Europa más lenta.

**Balance = el riesgo central.** Deuda ~$93M vs caja ~$4M (Yahoo). Deuda neta ~$89M contra un adj EBITDA de ~€6M =
~15x. Es un balance ESTIRADO para un turnaround: el riesgo no es la tesis de recuperación sino refinanciación/dilución
si el order book no convierte a caja. Market cap ~$142M; EV ~$230M; EV/revenue ~3,2x.

**Valuación que exige el precio.** A EV $230M y revenue ~€110M, el mercado paga ~2x revenue por un negocio que recién
vuelve a adj EBITDA positivo con balance apalancado. Para justificar el precio, la guía 2026 (>12% margen adj EBITDA)
tiene que sostenerse Y el balance desapalancarse — dos cosas no demostradas.

## Escenarios (3 años, EV/EBITDA sobre adj EBITDA)
- BULL (25%): la recuperación se consolida (China + fotovoltaica), revenue €160M, margen adj EBITDA 14% → EBITDA €22M
  a 10x; desapalanca. Especulativo.
- BASE (45%): guidance 2026 se cumple pero el crecimiento se estanca; revenue €120M, margen 12% → EBITDA €14M a 7x.
- BEAR (30%): el order book no convierte / Europa pesa / refinanciación cara → vuelve a adj EBITDA ~breakeven, dilución
  por el balance. Pérdida mayor (el equity de un apalancado se comprime fuerte).

## COMPROMISOS
Clasificación: **especulativa/watchlist** — turnaround apalancado, data 2ª clase, IFRS deeply negativo. NO es un
margen-de-seguridad limpio. Pasaría a satélite si (a) el balance desapalanca (refinanciación/equity sin dilución brutal)
y (b) dos trimestres de adj EBITDA >12% con conversión a caja.

Falsador DURO: revenue FY2026 < €95M (por debajo de la propia guía → la recuperación no es real).
Falsador secundario: adj EBITDA margin FY2026 < 10% (la guía >12% no se sostiene).

Convicción: 0,30 (baja — por data 2ª clase + balance + IFRS negativo, no por el sector).

```

</details>

---

## BELFB — vía **goteo** · veredicto Verificador: **PASS** · convicción analista 0.42
- **Ficha:** VIGENTE · zona **RECORTE** · precio $211 · gatillos compra/recorte/salida: {'compra': 73.3276, 'recorte': 205.2522, 'salida': 291.0491}
- **Negocio/posición:** Fabricante de componentes (Power/Protection, Connectivity, Magnetics) + Enercon (potencia aeroespacial/defensa, 100%). Mix a mayor margen: AI datacenter power (Data Solutions +61%) y defensa. GM récord 40,9%, adj EBITDA margin 23,8%. Compite por especificación/diseño, no por volumen.
- **Valuación que exige el precio:** EV $2,71B. El múltiplo DEPENDE de la base: ~13x sobre EBITDA ajustado run-rate (~$210M), ~17,5x sobre EBITDA GAAP TTM (~$155M), ~20x sobre el récord GAAP ($137,6M). Valúo sobre ajustado (base del mercado de componentes) pero la brecha GAAP↔ajustado es el riesgo: en GAAP la acción se ve CARA. El precio exige crecimiento sostenido mid-teens + que el múltiplo premium no se desinfle.
- **Underwriting:** arquetipo=ciclica · métrica=EV/EBITDA mid-cycle [12.0–16.0] · mid-cycle=$180M · status=INCOMPLETE
  - pérdida permanente si: Downturn cíclico + diferimiento del backlog 2027 + de-rate (de ~13-17x a ~11x) → drawdown ~40%; piso blando por net cash pro-forma ~$216M y Enercon (defensa, no cíclica)
- **Bull:** AI datacenter power + defensa aceleran; el mix sostiene el margen récord  ·  **Bear:** Downturn cíclico de componentes + diferimiento del backlog 2027 + de-rate del múltiplo
- **Escenarios:** bull p=0.25 ebitda=$320M ×16.0 @3a | base p=0.5 ebitda=$260M ×14.0 @3a | bear p=0.25 ebitda=$150M ×11.0 @3a
- **Falsador principal:** La tesis de margen estructural falla: el gross margin cae por DEBAJO de 38% dos trimestres seguidos (límite 2027-11-30)
  - secundario: El revenue de Data Solutions CAE YoY en 1S2027 (el backlog AI era un pico, no demanda durable)
  - secundario: El EBITDA ajustado converge al GAAP (los ajustes resultan recurrentes) → el múltiplo real es ~17,5x, no ~13x
- **Observaciones Verificador (contexto p/PM):** central B9: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL · calibración bull (D3): bull sin ancla empírica (sin_muestra): juicio del analista, no calibrable · mid-cycle ebitda $180M SUPERA el récord histórico $138M de la serie — no es normalización sino expansión (revisar)

<details><summary>MEMO Turno 1 completo (5085 chars)</summary>

```
MEMO DE INVESTIGACIÓN — BEL FUSE (BELFB) · deep a fondo (validación) · 2026-12-17

1. NEGOCIO Y POSICIÓN
Fabricante de componentes electrónicos (Power Solutions & Protection, Connectivity, Magnetics) + Enercon
(conversión de potencia aeroespacial/defensa). El mix gira a mayor margen: AI datacenter power (end-market "Data
Solutions" +$27M/+61% YoY en 3T) y defensa (Enercon). No es líder de volumen; compite por especificación y
diseños pegajosos. GM en RÉCORD (40,9%), adj EBITDA margin 23,8% (récord) — la tesis es que el mix sube el margen
de forma estructural.

2. EVENTOS MATERIALES (citados, no omitidos — la lección de la auditoría)
- **Emisión de mayo-2026**: 1.500.000 acciones Clase B a $266 ⇒ ~$399M brutos, para pagar deuda + financiar el 20%
  de Enercon. ESTO explica el "net cash $333M / sin deuda": es EQUITY-FUNDED, no generación orgánica, y diluyó
  ~14% (las acciones totales pasaron a ~14,44M: Clase A 2,115M + Clase B 12,325M).
- **Enercon 20% restante** (16-dic-2026): $117M (incluye earnout + dividendos), ahora 100%. El 10-Q ya traía una
  obligación relacionada (~$114M). Pro-forma, el net cash baja a ~$216M. OJO: Enercon YA estaba consolidada al
  80% → comprar el 20% NO suma 20% de EBITDA; solo sube el minoritario atribuible.

3. CALIDAD FINANCIERA
3T26: ventas $220,5M (+23,2%), GM 40,9%, adj EBITDA $52,5M (23,8%). Guía 4T: ventas $220-240M, GM 40-42%. Balance
(pre-Enercon-20%): caja $333M, deuda $0, patrimonio $933M. FCF positivo (~$70M/año histórico). Buen negocio, pero
el "net cash" es, en parte, emisión reciente.

4. VALUACIÓN — QUÉ EXIGE EL PRECIO (y la trampa GAAP vs ajustado, #15)
EV $2,71B. Y acá está el punto que la auditoría marcó: el múltiplo DEPENDE de la definición de EBITDA.
- Sobre EBITDA ajustado run-rate (~$210M, 3T×4): ~13x.
- Sobre EBITDA GAAP TTM (~$155M: op income $127M + D&A $27,5M): ~17,5x.
- Sobre el EBITDA proxy récord GAAP ($137,6M): ~20x.
VALÚO SOBRE AJUSTADO (es la base que reporta la empresa y con la que opera el mercado de componentes), pero lo
DIGO explícito y lo marco como riesgo: a ~13x ajustado el premium ya exige crecimiento sostenido de mid-teens +
que el múltiplo no se desinfle. En GAAP la acción se ve CARA — esa brecha es el riesgo real.

5. ESCENARIOS (3 años, terminal ~FY2029, EBITDA AJUSTADO, bear con UNA penalidad)
- BULL (p=0,25): AI datacenter power + defensa aceleran, ventas FY29 ~$1,3B, adj EBITDA margin ~25% ⇒ ~$320M,
  salida 16x ⇒ ~$359/acción (+70%, ~19%/año).
- BASE (p=0,50): ventas ~$1,1B, margin ~24% ⇒ ~$260M, salida 14x (de-rate parcial al normalizar) ⇒ ~$259/acción
  (~+23% total, ~7%/año).
- BEAR (p=0,25): downturn cíclico de componentes + diferimiento del backlog 2027 + de-rate. Ventas ~$800M, margin
  ~18% ⇒ ~$150M. UNA penalidad: múltiplo NORMALIZADO 11x (no valle sobre valle) ⇒ ~$126/acción (−40%, ~−16%/año).
Valor esperado terminal ≈ $250. CAGR del valor esperado ≈ 6% desde $210,54. E[V]/precio ≈ 1,19: el valor esperado
SUPERA al precio — NO está sobrevaluada sobre ajustado; rinde por DEBAJO del hurdle a este precio.

6. VARIANT PERCEPTION
Consenso: cíclico de componentes con de-rate a la vista. Mi diferencia: el mix a AI-datacenter power + aeroespacial/
defensa (Enercon 100%) subió el margen de forma ESTRUCTURAL (GM récord 40,9%), así que el premium es más defendible
de lo que implica la lente puramente cíclica — PERO la brecha GAAP vs ajustado (~17,5x vs ~13x) es el talón de
Aquiles: si los "ajustes" se normalizan o el ciclo gira, el múltiplo GAAP manda y la acción se ve cara. Se resuelve
con la conversión del backlog de Data Solutions 2027 y la trayectoria del GM.

7. FALSADORES (vara pública, capturan la ruptura, NO nacen disparados)
- PRINCIPAL: el GROSS MARGIN cae por DEBAJO de 38% dos trimestres seguidos (hoy 40,9% récord → NO disparado).
  Captura la compresión de margen (el quiebre de la tesis estructural). Vara externa: GM vs Amphenol/TE. Dato GAAP
  público, trimestral.
- SECUNDARIO: el revenue de Data Solutions CAE YoY en 1S2027 (el backlog AI era un pico, no demanda durable).
  Medible en la nota de segmentos del 10-Q (NO uso book-to-bill por segmento, que no se publica).
- DEFINICIÓN: el EBITDA AJUSTADO converge al GAAP (los ajustes resultan recurrentes) → el múltiplo real es ~17,5x,
  no ~13x. Medible: reconciliación GAAP↔ajustado del 10-K.

8. RED FLAGS / HONESTIDAD
Net cash EQUITY-FUNDED (emisión may ~14% dilución); pago de Enercon $117M (16-dic) que baja el colchón; múltiplo
premium sobre demanda cíclica; cliente AI aún chico ($12,4M/trimestre); estructura dual-class (A+B). Brecha:
no modelé la reconciliación exacta GAAP↔ajustado trimestre a trimestre (lo ideal para el próximo deep).

9. CONCLUSIÓN Y CONVICCIÓN
Calidad real + tailwind AI/defensa + net cash. PERO a $210 el premium es la vulnerabilidad, y la brecha GAAP vs
ajustado hace que "barato o caro" dependa de qué EBITDA creas. Sobre ajustado: valor esperado ~$250 > precio pero
rinde ~6%/año, bajo el hurdle → NO es compra con margen. Convicción 0,42. Zona esperada MANTENER/RECORTE. Vigilar
GM, conversión del backlog 2027 y la brecha GAAP↔ajustado.
```

</details>

---

## MKSI — vía **BORJA (API real)** · veredicto Verificador: **PASS** · convicción analista 0.4
- **Ficha:** VIGENTE · zona **RECORTE** · precio $217 · gatillos compra/recorte/salida: {'compra': 170.7589, 'recorte': 206.1606, 'salida': 350.8891}
- **Negocio/posición:** MKS vende subsistemas críticos de RF/potencia, vacío, flujo de gas y fotónica a OEMs de semicap (Semiconductor), química de recubrimiento Atotech (consumible recurrente, E&P) y fotónica/láseres (Specialty Industrial). Captura valor por especificación (spec-in) en la cámara del OEM, amplitud de cartera y consumibles; margen bruto ~47% contra ~15–20% de integradores (ICHR/UCTT). La ventaja es real pero no monopólica (AEIS en RF; OEMs pueden hacer dual-source). Q3-26: revenue récord $1.413M, Semiconductor +54% y E&P +43% (dicho por el CEO); EBITDA ajustado TTM $1.318M, ~30% sobre el récord anterior (≈$1,0B FY25, estimado). Múltiplos y márgenes de comparables NO verificados; la posición relativa frente al sector no se puede determinar con evidencia. Reinversión: capex bajo (~3,7% del revenue), caja a desapalancar y dividendo $0,25/trim.
- **Valuación que exige el precio:** A $217,53 (EV $17,9B): 13,6x EV/EBITDA ajustado TTM ($1.318M), ~11,7x FY2026E, ~10,9x FY27 base; P/E GAAP TTM 25,8x, no-GAAP 17,8x; FCF yield 3,75% TTM. Acción −51,4% desde el máximo de 52s ($447,62), mínimo $153,55. El precio equivale a que el EBITDA 2026 sea ~sostenible en el rango histórico propio (≈10–14x, de memoria). Mi base FY2029 ($1.638M) es ~60% sobre el récord pre-auge: es expansión, no normalización. CAGR del valor esperado +8,0% (VE $274) vs hurdle satélite 15%.
- **Underwriting:** arquetipo=ciclica · métrica=EBITDA ajustado mid-cycle (FY2029) vs récord pre-auge ≈$1,0B [1035000000.0–2432000000.0] · mid-cycle=None · status=INCOMPLETE
  - pérdida permanente si: El EBITDA de 2026 resulta ser un pico cíclico y, con deuda neta de 2,4x y refinanciación a tasas altas, el valor converge a ~$140/acción (≈ −35%) sin recuperación.
- **Bull:** El ciclo de IA/semicap se estira y MKS gana contenido en packaging avanzado y química de sustratos: revenue $7,6B en 2029 con margen EBITDA 32% (EBITDA $2.432M), múltiplo 14x (techo histórico), caja neta al final. Valor ~$471/acción (+29,4% CAGR).  ·  **Bear:** El auge de 2026 era un pico cíclico de WFE/IA: revenue vuelve a $4,45B/$4,15B/$4,5B con márgenes de peores años reales (23,5%/21,5%/23%), EBITDA FY29 $1.035M (valle 2028 $892M), múltiplo normalizado 11x, refinanciación al 7%. Valor ~$140/acción (−13,6% CAGR, pérdida ≈ −35%).
- **Escenarios:** bull p=0.25 ebitda=$2.43B ×14.0 @3a | base p=0.45 ebitda=$1.64B ×11.5 @3a | bear p=0.3 ebitda=$1.03B ×11.0 @3a
- **Falsador principal:** EBITDA ajustado FY2027 < $1.300M (reportado en el 8-K de Q4-27): descarta la tesis base/bull; el bear lo viola ($1.046M), la base exige $1.638M. No disparado hoy (TTM $1.318M, run-rate Q4 ~$1,8B). (límite 2028-03-31)
  - secundario: Revenue FY2027 < $4.900M Y margen EBITDA ajustado FY2027 < 26%, mientras el WFE global de SEMI 2027 no cae más de 10% (MKS pierde contenido/cuota en un mercado sano). No reducir a una sola métrica.
- **Observaciones Verificador (contexto p/PM):** central c2: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL · c3: match NO confirma — la referencia es OVERRIDE MANUAL (no es fuente independiente) · central c6: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL · calibración bull (D3): ancla 'gr_sales_20_3y' no verificada contra la fuente — informa, no gatea

<details><summary>MEMO Turno 1 completo (23601 chars)</summary>

```
# MEMO DE INVERSIÓN: MKS Inc. (NASDAQ: MKSI)
**Fecha:** 17-dic-2026 · **Precio:** $217,53 · **Market cap:** $14.709M · **EV:** $17.883M · **Analista:** comité BORJA

**Nota previa sobre fuentes y frescura.** La evidencia central es primaria y reciente:
- Los 8-K con el EX-99.1 de resultados de Q4-25 (17-feb-2026), Q1-26 (6-may), Q2-26 (5-ago) y Q3-26 (4-nov-2026), todos en sec.gov.
- El 8-K del 2-nov-2026 (estatutos y recompra).
- Un 8-K del 19-oct-2026 sobre la venta de Ophir.
- Prensa de precio (GuruFocus, stockanalysis, Yahoo) para explicar los movimientos de la acción.

Llegué al límite de búsquedas antes de poder leer cuatro cosas: (i) el texto completo del indenture del convertible, (ii) el precio de la venta de Ophir, (iii) el tamaño del nuevo programa de recompra y (iv) los múltiplos actuales de los comparables y el consenso FY27. Cada vez que aparecen, los marco como **no verificado** o **desconocido**, y eso baja la convicción.

---

## 1. Negocio y posición

MKS tiene tres patas:

- **Semiconductor.** Subsistemas para equipos de fabricación de chips (WFE): generadores de RF y potencia DC, medición y control de vacío y presión, control de flujo de gas, válvulas, gases reactivos y fotónica. Se los vende a los fabricantes de equipos (OEMs) como Applied Materials, Lam y Tokyo Electron, y a las fábricas como repuestos y servicio.
- **Electronics & Packaging (E&P).** Es básicamente Atotech, comprada en ago-2022: química de recubrimiento para PCB, sustratos IC y packaging avanzado, más láseres y equipos de perforación de Electro Scientific Industries (ESI). La química es un **consumible recurrente** atado al volumen producido, no al capex.
- **Specialty Industrial.** Fotónica, láseres y metrología para industria, ciencia y defensa. Ophir sale de acá (ver eventos).

**¿Por qué MKS captura valor y no sus clientes o competidores?** Hay tres razones:

1. **Especificación.** El subsistema de RF o de flujo queda especificado ("spec-in") dentro de la cámara del OEM. Recalificar un generador de RF en un proceso de grabado ya validado cuesta tiempo y riesgo de rendimiento, así que el proveedor ganado se queda lo que dura ese nodo o plataforma.
2. **Amplitud.** MKS es el proveedor con la cartera más ancha de subsistemas críticos de vacío, potencia y gas. Pierde contra especialistas en algunas líneas (Advanced Energy en RF, Ichor y UCT en integración de gas de margen bajo), pero cobra márgenes brutos de ~47% contra ~15–20% de los integradores.
3. **Consumibles de química (Atotech).** La facturación sigue el volumen producido de PCB y sustratos, con un ciclo distinto y más suave que el WFE.

**Respuesta de la oferta.** Los OEMs pueden traer adentro o dar a un segundo proveedor (dual-source) los subsistemas menos diferenciados. La competencia directa es Advanced Energy (AEIS) en potencia. Ichor (ICHR) y Ultra Clean (UCTT) son a la vez clientes, competidores parciales en flujo y gas, y referencia de valuación de "subsistema commodity".

**Contrafáctico.** Sin MKS, el OEM compra RF a AEIS o a proveedores japoneses y flujo a Horiba o Brooks. La ventaja es real pero no monopólica. El foso más profundo es la química de Atotech, donde la competencia relevante son pocos jugadores especializados.

**Momento actual.** En Q3-26 el revenue fue récord: $1.413M. Según el CEO, Semiconductor creció 54% interanual y E&P 43%. El EBITDA ajustado fue récord ($434M) y el EPS no-GAAP $4,18; todo superó el techo de la guía (8-K 4-nov-2026, EX-99.1). La guía de Q4-26 es **revenue de $1.490M ± $40M y margen bruto de 47,5% ± 1,0%**.

**Reinversión.** El capex es bajo: $178M TTM, ~3,7% del revenue. El uso principal de la caja desde 2022 es desapalancarse tras Atotech. En nov-2026 hubo un prepago voluntario de $100M del term loan B en USD, más un dividendo de $0,25 por trimestre.

**Qué paga el mercado sobre lo normalizado.** Todo indica que hoy está en un nivel superior a lo normalizado:

| Métrica | Nivel actual | Referencia histórica |
|---|---|---|
| Revenue TTM | $4.772M | Récord FY anterior: $3.931M (FY2025); promedio 8 años: $2.993M |
| EBITDA ajustado TTM | **$1.318M** | ≈$1,0B en FY2025, estimado (ver §3) |

El revenue TTM sale de $1.033 (Q4-25) + 1.078 (Q1-26) + 1.248 (Q2-26) + 1.413 (Q3-26). El EBITDA ajustado TTM sale de $249 + 277 + 358 + 434, con fuente primaria trimestre a trimestre. A precio de hoy, el mercado paga 13,6x un EBITDA TTM que está ~30% arriba del récord anterior. Lo que paga sobre un EBITDA "normal" depende de dónde se ancle el ciclo (ver §3–4).

---

## 2. Funding y calidad financiera (por flujo)

**Flujo de caja TTM (DATA PACK, derivado de XBRL):**

| Concepto | Monto TTM |
|---|---|
| Flujo operativo (OCF) | $730M |
| Capex | $178M |
| **FCF** | **$552M** |
| Dividendos | $66M |
| Recompras | $0 |

- La conversión de FCF sobre EBITDA ajustado es **42%**. Es baja: la absorben los intereses (~$200M/año sobre ~$3,85B de deuda bruta, estimado), los impuestos en efectivo y sobre todo el capital de trabajo de un revenue que crece 30%+ (inventario de $1.162M al 30-sep).
- En FY2025 el FCF fue $497M (OCF $645M − capex $148M).
- **No hubo emisiones de acciones.** La dilución realizada en 12 meses es 0,67% (solo compensación en acciones). La caja **no** subió por emisión: el negocio se **autofinancia por flujo** (FCF positivo y cubre el dividendo) y además repaga deuda.

**Balance al 30-sep-2026:**

| Partida | Monto |
|---|---|
| Caja | $676M |
| Deuda total nominal | ~$3.850M |
| — Term loan B en USD (antes del prepago de $100M de noviembre) | ~$1,3B |
| — Convertible | $1,4B |
| — Tramo en EUR | €1,0B |
| **Deuda neta** | **$3.174M (2,4x EBITDA ajustado TTM)** |

Si se cuenta el prepago de noviembre, la deuda neta pro forma es ~$3,07B, salvo que haya salido de la caja de Q4.

**El convertible es el punto delicado de liquidez.** La empresa dice que el precio de la acción siguió cumpliendo en Q3 la condición de conversión. Por eso los bonos son convertibles a opción del tenedor durante Q4-26 y se reclasificaron como deuda de corto plazo. Términos:
- Precio de conversión ~$147,4/acción, umbral de 130% ≈ $191,6, cupón 1,25%, vencimiento jun-2030, liquidación neta (principal en efectivo, excedente en acciones) y capped call con cap ~$218.
- **Todos estos términos son de memoria y no verificados en esta sesión.** Lo verificado en el 8-K es solo que se cumplió la condición y la reclasificación a corto plazo.

Si los términos son esos, a $217,53 el excedente de conversión vale ~$665M, o **~3,0M de acciones (~4,5%) antes del capped call**. Con el cap cerca del precio actual, el capped call neutralizaría la mayor parte de esa dilución, pero no por encima del cap. En los escenarios cuento **3,0M de acciones adicionales en base y 4,5M en bull** (prudente, ignora parcialmente el capped call) y **0 en bear**, con precio debajo de la conversión.

**Riesgo de liquidez.** Si se convierte una parte relevante, MKS debe pagar principal en efectivo. Eso se cubre con caja ($676M), el revolver (tamaño no disponible: **desconocido**) y FCF de ~$0,9–1,0B/año al ritmo actual. Conversiones anticipadas son raras mientras el bono tenga valor temporal, pero no puedo descartarlas con evidencia.

---

## 3. Valuación que exige el precio

**Múltiplos:**

| Base | Métrica | Múltiplo |
|---|---|---|
| TTM | EV/EBITDA ajustado ($1.318M) | **13,6x** |
| FY2026E | EV/EBITDA ajustado (≈$1.529M) | **11,7x** |
| FY2027 base | EV/EBITDA ajustado ($1.638M) | **10,9x** |
| TTM | P/E GAAP (EPS $8,43) | **25,8x** |
| TTM | P/E no-GAAP (EPS $12,25) | **17,8x** |
| FY | EV/ventas (DATA PACK) | 4,55x |
| — | FCF yield sobre market cap | 3,4% FY2025 / **3,75% TTM** |

- El FY2026E suma Q1–Q3 reales ($1.069M) y un Q4 estimado por mí en ~$460M, con incremental ~30% sobre la guía de $1.490M. **La guía de EBITDA de Q4 no la leí.**
- EPS GAAP TTM: 1,58 + 1,18 + 2,41 + 3,26. EPS no-GAAP TTM: 2,47 + 2,30 + 3,30 + 4,18.
- **Caída desde el máximo de 52 semanas:** −51,4% ($447,62 → $217,53). Mínimo de 52 semanas: $153,55.

**Movimientos de precio >30% en 6 meses: explicación parcial.**
- Los fundamentals mejoraron en cada trimestre de 2026 (todas las guías superadas), y aun así el precio cayó a la mitad desde el pico. Es **compresión de múltiplo**, no deterioro de resultados.
- A $447,62, el EV era ≈$33,5B, unas ≈29–30x el EBITDA TTM de ese momento (≈$1,13B si Q3-25 fue ~$250M, no verificado).
- Episodios identificados:
  - 14-sep: −10,5% a $239,27, sin causa identificada.
  - 16-oct: −6,0% a $214,83.
  - 30-oct: −6,5% a $202,04.
  - 20-nov: −10,0% a $184,52.
  - 24-nov: −10,4% en una venta de acciones de chips liderada por Nvidia, AMD y Micron, **sin noticia de la empresa**.
  - 26-nov: cierre en $183,82, −32% en tres meses.
- El rally previo (~$114–153 → $447) también es probablemente sectorial (IA/semicap), pero **no verifiqué** su fecha ni su causa.
- **Brecha informativa:** no puedo atribuir el pico ni el derrumbe a un dato específico de MKS. Mi hipótesis, **no verificada**, es que el mercado descuenta un pico del ciclo WFE/IA en 2027. La marco como hipótesis.

**Qué descuenta el precio.** A ~11x el EBITDA FY2026E, el mercado valúa a MKS cerca de su rango histórico (≈10–14x EV/EBITDA a futuro en 2019–2025, de memoria, confianza media). Equivale a suponer que el EBITDA de 2026 es más o menos el sostenible, sin más crecimiento, o que vuelve hacia ~$1,1–1,2B con un múltiplo algo mayor.

**Normalización con serie homogénea.** La serie limpia arranca en FY2023, con Atotech consolidada el año completo; FY2022 tiene solo 5 meses de Atotech. El EBITDA ajustado aproximado:

| Año | EBITDA ajustado | Margen | Fuente |
|---|---|---|---|
| FY2023 | ≈$0,84B | ~23% | memoria, no verificado |
| FY2024 | ≈$0,90B | ~25% | memoria, no verificado |
| FY2025 | ≈$1,0B | ~25–26% | GAAP op. income $528M + D&A ~$380M + SBC y one-offs; solo Q4 = $249M verificado |
| TTM | **$1.318M** | 27,6% | verificado |
| Q3-26 anualizado | $1.736M | 30,7% | verificado |

- Promedio 2023–25 ≈ $0,91B. Récord pre-auge ≈ $1,0B.
- Mi **mid-cycle base FY2029 de $1.638M** es ~60% mayor que el récord anterior, así que **no es normalización: es expansión**, y requiere un puente.
- Revenue: de $3.931M (FY25) a $5.850M (FY29 base), +$1.919M.
  - **Crecimiento del mercado (WFE + PCB/sustratos):** ~$1,3B. Es el uplift de 2026 menos la digestión de 2028; supone un TAM de WFE ~6–7% anual secular de 2025 a 2029, con más intensidad de deposición/grabado por pila 3D, HBM y gate-all-around. Es juicio propio.
  - **Contenido y cuota** (diseños nuevos en packaging avanzado y química de sustratos, según la empresa): ~$0,4B.
  - **Mix:** ~$0,2B.
- Margen: ~25% → 28%, +3 pp por apalancamiento operativo sobre una base de gastos que crece menos que las ventas. Es ~+$175M de EBITDA. El resto (~$480M) es volumen al margen histórico.
- La parte más frágil del puente es el **tamaño** del mercado en 2029. Un nivel de revenue en 2029 parecido a 2026 supone que el escalón de 2026 es en gran parte permanente (crecimiento secular) y no un pico.

**Vara externa.**
- La guía de Q4-26 ($1.490M) anualiza a $5,96B. Mi base FY2027 ($5.650M) queda **por debajo** de esa tasa de ejecución.
- El precio objetivo promedio de los analistas es **$332,71** con recomendación "Buy" (stockanalysis.com).
- No obtuve el consenso de revenue/EBITDA FY27: **desconocido**.
- **Variant perception:** mi base es **más bajista que el consenso implícito** (el precio objetivo de $333 supone ~16–17x mi EBITDA FY27 base o un EBITDA mayor). El argumento es que en 2026 Semiconductor creció 54% en un año, y en la historia de MKS los saltos de esa magnitud (2017, 2021) fueron seguidos de digestión (2019: revenue −8%, margen operativo 12%; 2023: plano). Por eso modelo 2028 con −5%. Si el ciclo de IA es más largo que los anteriores, el consenso tiene razón y mi base es conservadora.

**Comparables.**
- **AEIS:** competidor directo en potencia RF, margen bruto ~37–39%, balance con caja neta, históricamente con prima a MKSI.
- **UCTT / ICHR:** integradores, margen bruto ~13–20%, históricamente con descuento.
- MKSI tiene margen bruto mayor (~47%) pero apalancamiento de 2,4x e intangibles grandes. Eso justifica un múltiplo intermedio.
- **No pude verificar en esta sesión** los múltiplos, márgenes, crecimiento ni ROIC actuales de los comparables: el múltiplo de salida queda anclado sobre todo al rango histórico propio de MKSI.
- Los tres comparten el motor de demanda (capex de WFE), así que no justifico diferencias de ciclo. E&P le da a MKS un ciclo parcialmente distinto (PCB/sustratos, consumibles).

---

## 4. Escenarios (horizonte común: valor a dic-2029, 3 años; métrica: EV/EBITDA ajustado FY2029)

Puntos de partida de todos los escenarios: deuda neta $3.174M, 67,62M de acciones y revenue FY2026E de $5.229M. Supuestos comunes:
- Intereses: 5,5% sobre la deuda neta (7% en bear) + $15M.
- Capex: 3,5% del revenue.
- Impuestos en efectivo: 20% de (EBITDA − depreciación 2,5% del revenue − intereses).
- Capital de trabajo: 20% del cambio en revenue.
- Dividendo: $68M/año.
- Compensación en acciones: +0,4M acciones/año (consistente con la dilución realizada de 0,67%).
- Todo el FCF residual va a bajar deuda (equivale a recompras a efectos de valor).
- **Emisiones futuras: ninguna necesaria en ningún escenario.**

### BULL: el ciclo de IA se estira y MKS gana contenido (P = 25%)
**Supuestos:**
- Revenue de $6.300M en 2027, $6.950M en 2028 y $7.600M en 2029, con margen EBITDA de 31%, 32% y 32%. **EBITDA FY2029: $2.432M.**
- Múltiplo de 14x: el techo del rango histórico. Lo justifican márgenes récord, crecimiento de ~10% y balance con caja neta; queda muy debajo de las ~30x del pico de 2026.

**Trayectoria:**

| Año | EBITDA | FCF | Deuda neta |
|---|---|---|---|
| 2027 | $1.953M | $1.008M | $2.234M |
| 2028 | $2.224M | $1.330M | $972M |
| 2029 | $2.432M | $1.533M | **−$493M (caja neta)** |

**Valor:** FCF acumulado $3.871M. Acciones 68,8M + 4,5M por el convertible = 73,3M. EV $34.048M → equity $34.541M → **$471/acción, CAGR +29,4%**.

**Probabilidad.** Anclada en la tasa base `gr_sales_20_3y` (~22%, Mauboussin & Callahan): el bull exige un CAGR de revenue de 20,9% de FY25 a FY28 ($3.931M → $6.950M). La subo a 25% porque el primer año (+33% en FY26) ya está prácticamente cumplido. El ajuste es juicio propio, con confianza media.

### BASE: digestión en 2028 y un escalón de tamaño de mercado que en gran parte se queda (P = 45%)
**Supuestos:**
- Revenue de $5.650M en 2027 (+8%), $5.370M en 2028 (−5%) y $5.850M en 2029 (+9%), con margen de 29%, 27% y 28%. **EBITDA FY2029: $1.638M.**
- Múltiplo de 11,5x: mitad del rango histórico, para una empresa con 28% de margen, crecimiento de un dígito medio y deuda neta casi nula.

**Trayectoria:**

| Año | EBITDA | FCF | Deuda neta |
|---|---|---|---|
| 2027 | $1.638M | $905M | $2.337M |
| 2028 | $1.450M | $940M | $1.465M |
| 2029 | $1.638M | $962M | $570M |

**Valor:** FCF acumulado $2.808M. Acciones 68,8M + 3,0M = 71,8M. EV $18.837M → equity $18.267M → **$254/acción, CAGR +5,3%**.

**Probabilidad:** juicio propio, confianza media.

### BEAR: la tesis falla y el auge de 2026 era pico cíclico (P = 30%)
Escenario independiente. Lo que vale el negocio de hoy sin el "futuro de la IA": el EBITDA vuelve al nivel de FY2025 y el margen a los peores años reales (FY2023 ~23%).

**Supuestos:**
- Revenue de $4.450M en 2027, $4.150M en 2028 y $4.500M en 2029, con margen de 23,5%, 21,5% y 23%. **EBITDA FY2029: $1.035M**, con valle en 2028 de $892M.
- **Una sola penalidad:** métrica en valle, múltiplo normalizado de 11x. Es apenas debajo del base por el costo de refinanciación y el apalancamiento todavía relevante; no es un múltiplo deprimido.
- Estrés financiero conjunto: refinanciación al 7%, menor conversión de EBITDA a caja y sin dilución del convertible (precio bajo la conversión).

**Trayectoria:**

| Año | EBITDA | FCF | Deuda neta |
|---|---|---|---|
| 2027 | $1.046M | $669M | $2.573M |
| 2028 | $892M | $493M | $2.148M |
| 2029 | $1.035M | $491M | $1.725M |

**Valor:** FCF acumulado $1.653M. EV $11.385M → equity $9.660M → **$140/acción, CAGR −13,6%. Pérdida permanente ≈ −35%.**

**Probabilidad:** juicio propio, confianza media.

### Retorno esperado
- **Valor esperado: $274/acción. CAGR del valor esperado: +8,0%.**
- **Promedio ponderado de los CAGR por escenario: +5,7%.**
- Distribución: +29% / +5% / −14%, con pérdida en bear de −35%.
- Contra el hurdle de **satélite (15%)**, el CAGR del valor esperado queda **7 pp por debajo**. Queda debajo incluso del hurdle de core (12%).

---

## 5. Futuro / invertibilidad

**Arquetipo:** cíclico con componente secular (subsistemas de semicap + consumibles de química), apalancado. No depende de un hito. La "inflexión" relevante es si el EBITDA de 2027 se sostiene por encima del récord pre-auge mientras baja la deuda.

**Validación de terceros:**
- El crecimiento de Semiconductor (+54%) y E&P (+43%) en Q3 es facturación real a OEMs y fábricas.
- La guía de Q4 de $1.490M implica otro récord.
- **Financiación:** totalmente por flujo; no necesita mercado de capitales.

**Test de atraso** ("todo sale bien pero 2 años más tarde"): el crecimiento se retoma recién en 2029–30 y 2027–28 se parece al bear. Chequeo de liquidez bajo estrés:
- FCF bear de 2027–28: $1.162M acumulado, más caja de $676M = $1,84B disponibles.
- Eso cubre el principal del convertible ($1,4B) aunque se convirtiera entero, más el dividendo ($136M), sin tocar el revolver.
- Deuda neta / EBITDA en el valle de 2028: **$2.148M / $892M = 2,4x**. Es manejable, sin riesgo de covenants identificable (los covenants del term loan B **no los verifiqué**).
- Conclusión: el atraso **cuesta retorno** (precio de ~$140–180 por 2 años), **no solvencia**.

**Supuesto crítico:** que el revenue de 2026 (~$5,2B) refleje en gran parte un escalón **estructural** (más intensidad de WFE por la IA, packaging avanzado, contenido en química de sustratos) y no un pico. Si es falso, el valor converge al bear.

---

## 6. Riesgos / red flags

1. **Ciclicidad sobre un pico:** EBITDA TTM ~30% arriba del récord anterior y run-rate de Q3 ~70% arriba.
2. **Convertible en el dinero y convertible en Q4-26:** riesgo de dilución neta y de demanda de caja. Los términos exactos (precio de conversión, cap del capped call, liquidación) **no están verificados**.
3. **Apalancamiento de 2,4x** con term loan a tasa variable.
4. **Exposición a China y controles de exportación** (no cuantificada en esta sesión: desconocido).
5. **Ventas de insiders** por $41,5M en 12 meses sin compras, según GuruFocus a sep-2026. Es dato de un agregador, no verificado en Form 4.
6. **Brechas informativas:**
   - causa del pico de $447 y del derrumbe del −51% (solo parcialmente explicado por la venta sectorial del 24-nov);
   - precio y EBITDA de Ophir;
   - tamaño del programa de recompra de 2026;
   - consenso FY27;
   - múltiplos actuales de los comparables;
   - tamaño del revolver.
7. **Volatilidad alta:** beta 2,14.

**Eventos materiales posteriores al último periódico (cada uno):**
- **8-K del 4-nov-2026 (fechado 2-nov), ítems 2.02, 5.03, 7.01, 8.01 y 9.01:**
  - **2.02 / 9.01:** resultados de Q3 y guía de Q4 (revenue de $1.490M ± $40M, margen bruto de 47,5% ± 1%, opex GAAP de $355M ± $5M). **Citado y usado** en la valuación. Incluye además la condición del convertible cumplida y el prepago de $100M del term loan B en noviembre, que **reduce deuda y es pro forma positivo** (no incluido en la deuda neta de partida, que es conservadora).
  - **5.03:** el directorio aprobó los Third Amended and Restated By-Laws. Es gobierno corporativo, **sin efecto económico identificable; descartado** para la tesis.
  - **8.01:** el nuevo programa de recompra de 2026, vigente desde el 2-nov, reemplaza al programa de 2011, que tenía ~$28M disponibles. Tamaño **desconocido** (no leído). No modelo recompras explícitas porque, a efectos de valor, el FCF residual va a deuda.
  - **7.01:** contenido no leído (probablemente comunicado de prensa o presentación vía Reg FD). **Desconocido, sin impacto modelado.**
- **8-K del 5-ago-2026 (2.02 / 9.01):** resultados de Q2 (revenue $1.248M, EBITDA ajustado $358M). Ya está absorbido en el TTM y la guía de Q3 que daba quedó superada. **Citado, ya incorporado.**
- **Adicional (fuera del barrido):** 8-K del 19-oct-2026 con el acuerdo definitivo de venta de **Ophir**. Precio y perímetro **desconocidos**. Es una desinversión menor dentro de Specialty Industrial; los ingresos irían probablemente a bajar deuda (upside no modelado; también resta algo de EBITDA).

---

## 7. COMPROMISOS

**Escenarios.** Métrica: EBITDA ajustado FY2029 en USD. Múltiplo: EV/EBITDA. Horizonte: dic-2029, 3 años, igual para los tres.

| Escenario | EBITDA FY2029 | Múltiplo | Probabilidad | Valor/acción | CAGR | FCF acumulado 2027–29 | Deuda neta final | Acciones adicionales por convertible |
|---|---|---|---|---|---|---|---|---|
| **Bull** | $2.432M | 14x | 25% (ancla `gr_sales_20_3y` ~22%, ajustada) | $471 | +29,4% | $3.871M | −$493M | +4,5M |
| **Base** | $1.638M | 11,5x | 45% (juicio propio) | $254 | +5,3% | $2.808M | $570M | +3,0M |
| **Bear** | $1.035M | 11x | 30% (juicio propio) | $140 | −13,6% | $1.653M | $1.725M | 0 |

- En los tres escenarios: emisión futura 0 y compensación en acciones de +0,4M acciones/año. En bear, la refinanciación es al 7%.
- Retorno: **CAGR del valor esperado +8,0%** (VE $274) y **promedio ponderado de los CAGR +5,7%**. Pérdida permanente en bear: −35%. Hurdle de satélite: 15%.

**Falsadores (en negativo):**
- **DURO:** "si el **EBITDA ajustado FY2027 es < $1.300M**", reportado en el 8-K de resultados de Q4-27 (~feb-2028), la tesis base/bull queda descartada.
  - La base exige $1.638M; el bear lo viola ($1.046M).
  - No está disparado hoy: el TTM es $1.318M y el run-rate de Q4 implícito es ~$1,8B.
  - Vara externa: la propia guía trimestral de la empresa y el récord pre-auge (≈$1,0B).
- **BLANDO (compuesto):** "revenue FY2027 < $4.900M **Y** margen EBITDA ajustado FY2027 < 26%, **mientras** el WFE global de SEMI en 2027 no cae más de 10%". Es decir, MKS pierde contenido o cuota en un mercado sano. No reducir a una sola métrica.

**Clasificación:** **satélite.** Es un cíclico de calidad con componente secular, apalancado, con beta 2,1 y la tesis expuesta a un solo factor (capex de semis). Al precio actual el CAGR esperado (+8,0%) queda debajo del hurdle de satélite (15%). La decisión la toma el PM.

**Arquetipo:** cíclico con tendencia secular (subsistemas de WFE + consumibles), apalancado. Métrica obligatoria: **EBITDA mid-cycle contra el récord**. Base $1.638M dentro de un rango de $1.035M (bear) a $2.432M (bull), contra un récord pre-auge ≈$1,0B y un TTM de $1.318M.

**Factores comunes para la correlación de cartera:**
- capex de WFE y semicap (memoria/HBM, foundry/lógica);
- capex de IA en centros de datos;
- PCB/sustratos/packaging avanzado;
- China y controles de exportación;
- tasas de interés (deuda a tasa variable);
- EUR/USD (tramo en EUR y Atotech).

Mismo grupo que AEIS, UCTT e ICHR.

**Convicción: 0,40.** La calidad del negocio y el autofinanciamiento por flujo están bien documentados con 8-Ks primarios. Baja por cuatro razones: (i) no puedo explicar con un dato específico de MKS el −51% desde el máximo (brecha informativa); (ii) los términos del convertible, el consenso FY27 y los múltiplos de los comparables no están verificados; (iii) el EBITDA está muy por encima del récord histórico y la normalización depende de un puente de tamaño de mercado que es juicio propio; (iv) el resultado es muy sensible al múltiplo de salida.
```

</details>

---

## LMND — vía **BORJA (API real)** · veredicto Verificador: **PASS** · convicción analista 0.35
- **Ficha:** EN_REVISION · zona **MANTENER** · precio $41 · gatillos compra/recorte/salida: {'compra': 28.9788, 'recorte': 49.0759, 'salida': 114.0074}
- **Negocio/posición:** Lemonade es una aseguradora directa al consumidor (Renters, hogar, mascotas, auto, vida) en EE.UU. y Europa, con cotización y siniestros automatizados. Gana por margen técnico y por una estructura de costos con gastos fijos que crecen muy por debajo de la prima: el IFP pasó de $609M (Q3-22) a $1.551M (Q3-26, carta a accionistas 05-nov-2026) con la plantilla de 1.371 a 1.321. No hay un cuello estructural. La ventaja es de costo, marca digital y venta cruzada, y es modesta frente a Progressive, State Farm o Allstate. El revenue (+73%) crece más que el IFP (+34%) por la menor cesión del quota-share (renovación de mediados de 2025), así que la serie de revenue no es comparable entre años y se normaliza sobre IFP/GEP. Nunca hubo Adj. EBITDA ni GAAP anual positivo, así que cualquier margen positivo futuro es expansión, no normalización. Los múltiplos de los comparables (Progressive, Kinsale, Root, Trupanion) no se verificaron en esta sesión.
- **Valuación que exige el precio:** El EV del data pack es $2.776M (market cap $3.218M menos liquidez $442M). Sumando el pasivo estimado con GC (~$300M, sin verificar) queda en ≈$3.076M. EV/IFP es 1,79x (2,0x ajustado), EV/Revenue TTM 2,49x y EV/Gross profit TTM ≈6,2x. EV/EBITDA y P/E no son significativos (pérdida). A 13x, el precio exige un Adj. EBITDA 2031 de ≈$270M, que el base alcanza cerca de 2029. El mercado descuenta una ejecución parecida a la base con unos 2 años de atraso. El retorno esperado es un CAGR de 7,8% (promedio ponderado de CAGR por escenario: 1,7%), contra un hurdle de 20% para watchlist. La acción está −58,7% desde su máximo de 52 semanas ($99,90).
- **Underwriting:** arquetipo=None · métrica=EV/IFP [1.0–3.0] · mid-cycle=None · status=INCOMPLETE
  - pérdida permanente si: Crecer con suscripción peor (mascotas, auto, catástrofes) obliga a emitir capital para sostener el capital estatutario, con GC como fuente frágil. Un bear de $9,27 implica una pérdida de −78%.
- **Bull:** El IFP crece 32%/30%/27%/23%/20% y el margen de Adj. EBITDA sube de 4% a 18%. El ratio de gross profit sobre GEP sube hacia 36-38% por el mix con Car y la maduración de cohortes. En 2031 el IFP llega a $5,3B, el revenue a $4,3B y el Adj. EBITDA a $782M.  ·  **Bear:** La tarificación no aguanta un ciclo completo de catástrofes y mascotas, y Car no escala. Para cumplir con el EBITDA hay que recortar el gasto de crecimiento y la empresa se estanca: IFP +15%/10%/8%/7%/6% y Adj. EBITDA 2031 de solo $89M. Una temporada de catástrofes con +10 puntos de loss ratio (~$160M) fuerza la emisión de capital.
- **Escenarios:** bull p=0.15 ebitda=$782M ×16.0 @5a | base p=0.55 ebitda=$427M ×13.0 @5a | bear p=0.3 ebitda=$89M ×10.0 @5a
- **Falsador principal:** Si el IFP reportado al cierre del Q4-2027 (carta a accionistas, feb-2028) es menor a $1.950M (≈+18% interanual), el camino base/bull queda descartado. El base exige ~$2.096M y el bear da ~$1.897M. Hoy no se dispara: el IFP del Q3-26 es $1.551M. (límite 2028-02-29)
  - secundario: Compuesto: el IFP del Q4-27 llega a ≥$1.950M, pero el Adj. EBITDA FY2027 es menor a $0 o el ratio de gross profit ajustado sobre GEP cae por debajo de 30% en el 2S-27. Es crecimiento comprado con suscripción peor, y contradice la guía de EBITDA positivo para 2027.
- **Observaciones Verificador (contexto p/PM):** no-central C10 sin procedencia · calibración bull (D3): ancla 'gr_sales_20_5y' no verificada contra la fuente — informa, no gatea
- ⚠️ **datos_conflicted=True** → ficha EN_REVISION (no comprable). notas_verificador ficha: ['no-central C10 sin procedencia', "calibración bull (D3): ancla 'gr_sales_20_5y' no verificada contra la fuente — informa, no gatea"]

<details><summary>MEMO Turno 1 completo (22537 chars)</summary>

```
# MEMO DE INVERSIÓN — Lemonade, Inc. (NYSE: LMND)
**Fecha:** 17-dic-2026 · **Precio:** $41,30 · **Market cap:** $3.218M · **Analista:** comité BORJA

> **Advertencia de proceso.** Llegué al límite de búsquedas antes de terminar. Tengo verificados con fuente primaria (sec.gov) las cartas a accionistas del Q2-26 y Q3-26, el 10-Q del Q1-26 y la carta del Q4-25. Tres cosas quedaron **sin verificar** y se marcan en el texto:
> 1. El saldo exacto de la deuda con General Catalyst ("Synthetic Agents").
> 2. Qué se anunció en el Investor Day 2026.
> 3. Los múltiplos actuales de los comparables.
>
> Por eso la convicción es más baja.

---

## 1. Negocio y posición

**Qué hace.** Lemonade es una aseguradora directa al consumidor en EE.UU. y Europa. Vende seguros de inquilinos (Renters), hogar, mascotas, auto (Car) y vida. Tiene una pila tecnológica propia: atención, cotización y siniestros automatizados con IA.

**Cómo captura valor.** Gana de dos maneras:
- El **margen técnico**: prima ganada menos siniestros y gastos.
- La **eficiencia operativa**: según la carta del Q3-26, la prima anualizada vigente (IFP) pasó de $609M (Q3-22) a $1.551M (Q3-26), mientras la plantilla bajó de 1.371 a 1.321 empleados.

**Por qué esta empresa y no otra.** En seguros personales el valor lo capturan quienes tienen escala, buena tarificación y un costo de adquisición bajo frente a lo que vale el cliente en el tiempo. Ni los proveedores (reaseguradores, nube) ni los clientes (individuos) tienen poder sobre el margen. La ventaja de Lemonade sobre un incumbente directo como Progressive no es el precio. Es una **estructura de costos variable**: los gastos fijos crecen muy por debajo de la prima. A eso se suma la venta cruzada a una base joven que "sube de categoría" (de inquilino a dueño de casa, a auto, a mascota).

**Respuesta de la oferta.** El sector es comoditizado y muy competitivo. Ninguna tecnología cierra la entrada. Lo que defiende es la escala de datos de siniestros y la marca entre consumidores digitales.

**Tracción reciente (carta Q3-26, 8-K del 05-nov-2026):**

| Métrica | Q3-26 | Crecimiento interanual |
|---|---|---|
| IFP | $1.551M | +34% (12º trimestre seguido de aceleración) |
| Clientes | 3,52M | +23% |
| Prima por cliente | $440 | +9% |
| Prima bruta ganada (GEP) | $364,1M | +33% |
| Revenue | $336,1M | +73% |
| Gross profit | $118,1M | +48% |
| Adj. EBITDA | −$20,4M | vs −$25,6M |
| Pérdida neta | −$43,7M | vs −$37,5M |

En 2026 lanzaron 25 nuevas combinaciones producto-geografía, y Renters ya está disponible en todo el país.

**Ojo con la homogeneidad de la serie de revenue.** El revenue (+73%) crece mucho más que el IFP (+34%) porque **bajó la cesión del quota-share** con la renovación de mediados de 2025 (lo explica la carta del Q4-25). El 10-Q del Q1-26 lo muestra: prima neta ganada +104%, comisión de cesión −12%.

Por eso la serie del data pack no sirve para comparar años:

| | FY2018 | FY2025 (récord) | Promedio 8 años |
|---|---|---|---|
| Revenue | $22M | $738M | $283M |

La serie homogénea es **IFP/GEP**, que crece 30-34%. Normalizo sobre IFP, no sobre revenue.

**Qué paga el mercado sobre normalizado.** No hay historia de rentabilidad que normalizar:
- Adj. EBITDA récord: nunca fue positivo en un año completo. El primer trimestre positivo guiado es el Q4-26, con +$5M a +$9M.
- GAAP: nunca rentable.

Cualquier "mid-cycle" con margen positivo es **expansión, no normalización** (lo descompongo en la sección 4).

**Contrafáctico.** Si Lemonade no existiera, Progressive, State Farm y Allstate absorberían esa demanda sin problema. La empresa vale por su costo y su retención, no por la escasez de lo que ofrece.

**Reinversión.** Todo se reinvierte:
- Gasto de crecimiento (marketing): $70,6M en el Q3-26, frente a $46,1M un año antes.
- Capital estatutario para sostener la prima que ahora retiene.

---

## 2. Funding y calidad financiera (por flujo)

**Flujo operativo (data pack, SEC XBRL):**

| Período | OCF | Capex | FCF |
|---|---|---|---|
| FY2025 | −$16,5M | $9,4M | **−$25,9M** |
| 9M-2026 (acumulado) | +$3,3M | $13,5M | — |
| TTM (derivado) | +$24,0M | $16,6M | **≈ +$7,4M** |

Por trimestre, según la carta del Q3-26:
- OCF: Q3-25 $5M · Q4-25 $21M · Q1-26 −$1M · Q2-26 −$3M · Q3-26 $7M.
- "Adjusted FCF" de la empresa: $18M · $37M · $17M · $19M · $27M (≈ $100M en el TTM).

**Por qué el OCF sobreestima la caja del dueño:**
- En una aseguradora que crece, el OCF incluye el **float**: primas cobradas antes de pagar siniestros. Crecer infla el OCF sin que haya ganancia.
- El "Adj. FCF" de la empresa suma además la **financiación de General Catalyst (Synthetic Agents)**. GC financia la mayor parte del gasto de crecimiento a cambio de una porción de las primas futuras de esos clientes, así que es un pasivo tipo deuda.
- La brecha entre Adj. FCF y OCF es de ≈ $76M en el TTM. **Infiero** (sin verificarlo en el estado de flujos) que la mayor parte son desembolsos netos de GC.
- Conclusión: el FCF real a nivel holding, antes de esa financiación, está **cerca de cero**. **Lemonade NO se autofinancia todavía.**

**Rentabilidad contable.** La pérdida neta del TTM ronda los −$145M (EPS TTM −$1,87 × ~77M acciones; dato de agregador). Los grandes componentes son el SBC (guía 2026: $95M, carta Q2-26) y el costo de la financiación de GC.

**Balance (data pack, 10-Q del 05-nov-2026):**
- Caja del holding: $369,2M, más inversiones de corto plazo por $72,8M → **liquidez $442M**.
- Patrimonio: $471,8M. Goodwill más intangibles: $27,1M.
- La carta reporta caja e inversiones totales por **$1.179M**, frente a $1.061M en el Q3-25. La diferencia (≈ $737M) está en las subsidiarias aseguradoras, respaldando reservas y capital estatutario. **No está disponible para el accionista.**

**Deuda.** El data pack dice deuda $0 porque no hay deuda de largo plazo tageada en XBRL. **Esto subestima los pasivos.** El pasivo con GC existe y no está en el EV del data pack.
- Saldo: **no verificado**. Mi estimación: ≈ $300M al Q3-26 (de memoria, ≈ $140M a fines de 2024, más ≈ $80-90M al año de desembolsos inferidos). Confianza baja.
- Sensibilidad: cada $100M de error equivale a $1,28 por acción.
- No conozco convertibles ni preferidas (de memoria; **no verificado en el 10-Q**).

**Dilución:**
- Realizada en 12 meses: **4,27%** (de 74,73M a 77,92M acciones). Es compatible con SBC más ejercicios. **No verifiqué si hubo ventas ATM.**
- Acciones antidilutivas excluidas del EPS: **11,8M (15% de las básicas)**. Según mi conocimiento son opciones, RSUs y PSUs, y no hay warrants ni convertibles materiales. **El inventario exacto con strikes no está verificado.** Techo teórico de dilución si todo se ejerce: 15%.

**Runway.** El data pack da 204,8 meses (157,5 en estrés). **Engaña** porque usa la quema de FY2025 y no incluye:
- el capital que hay que aportar a las subsidiarias para sostener una prima que crece ~33% con menos cesión,
- la dependencia del flujo de GC.

El test de liquidez bajo estrés está en la sección 5.

---

## 3. Valuación que exige el precio

**Enterprise value:**
- Data pack: **$2.776M** (market cap $3.218M menos liquidez $442M).
- Ajustado por el pasivo estimado con GC (+$300M): **≈ $3.076M**.

**Múltiplos:**

| Múltiplo | TTM | NTM / forward |
|---|---|---|
| P/E | n.s. (pérdida) | n.s. |
| EV/EBITDA | n.s. (Adj. EBITDA ≈ −$61M) | ≈ 55x sobre mi Adj. EBITDA 2027 base de $50M (≈ 62x con el EV ajustado) |
| EV/Revenue | 2,49x (revenue ≈ $1.116M) | ≈ 1,66x (revenue 2027 base $1.671M) |
| EV/Gross profit | ≈ 6,2x (GP ≈ $445-450M) | — |
| EV/IFP | 1,79x (2,0x ajustado) | — |
| P/Book | 6,8x | — |

Cómo armé las cifras TTM:
- Revenue TTM = Q4-25 $228,1M + Q1-26 $258,0M + Q2-26 ≈ $294M (derivado del +79%) + Q3-26 $336,1M.
- Adj. EBITDA TTM ≈ −$61M: −$4,6M − ~$16,6M (Q1 derivado de la guía) − ~$19M − $20,4M.
- Guía FY2025 (carta Q4-25): Adj. EBITDA −$52M a −$48M, revenue $1.187-1.192M. La guía actual sube el revenue a $1.231-1.235M y mantiene el EBITDA en −$51M a −$47M (con Q4 en +$5M a +$9M).

**Caída desde el máximo:** −58,7% desde el máximo de 52 semanas ($99,90; fecha no verificada, probablemente principios de 2026). Mínimo de 52 semanas: $33,88. Un artículo de Yahoo Finance de hace ~24 días ubicaba la caída en lo que va del año en −53%, desde $71,18 al 1-ene.

**Movimientos de precio >30% en 6 meses (precio a mediados de junio ≈ $62, inferido; caída ≈ −33%):**
1. **29-jul-2026, −24%.** El precio cerró en $47,19 tras el 8-K del Q2. El revenue superó lo esperado, pero la empresa mantuvo sin cambios la guía de IFP y de EBITDA, subió el gasto de crecimiento y anunció la salida del CFO (TipRanks, Montana Insights, Koalagains). En julio la caída fue de −26% (Fool / S&P Global). **Explicado.**
2. **Del 16-nov ($44,88) al ~10-dic ($34,78), −22%.** **No pude explicarlo.** Coincide con recortes de precio objetivo (Morgan Stanley de $48 a $45 el 16-nov; Piper Sandler de $47 a $37 el 23-nov; Truist de $70 a $60) y con el **Investor Day 2026**, cuyo contenido no verifiqué. Es una brecha informativa material.
3. **Del 10-dic al 17-dic, de $34,8 a $41,3 (+19%).** Hubo un upgrade de KBW a Outperform (precio objetivo de $45 a $48) el 11-dic, y una compra del Presidente Shai Wininger de 28.000 acciones a ~$36 el 14-dic (MarketBeat; Form 4 no leído). El salto de los últimos dos días (+12%) no está explicado.

**Qué descuenta el precio.** Con un múltiplo de salida de 13x sobre Adj. EBITDA, el precio actual exige un Adj. EBITDA 2031 de ≈ $270M (EV ajustado + dilución). En mi modelo, esa cifra se alcanza **cerca de 2029** del escenario base. Dicho de otra forma: el mercado descuenta una ejecución parecida a la base con unos 2 años de atraso.

---

## 4. Escenarios (horizonte común: dic-2026 → dic-2031, valuados sobre el Adj. EBITDA FY2031)

### Supuestos comunes
- **Métrica terminal:** Adj. EBITDA según la definición de la empresa (excluye el SBC). El SBC se cobra **vía dilución** en el conteo de acciones.
- **Revenue:** ≈ GEP × 0,92 (ratio del Q3-26). GEP ≈ IFP promedio × 0,97.
- **Capex:** 1,5% del revenue. Costo de la financiación de GC: 10% del saldo. Impuestos ≈ 0 (hay NOLs).
- **El FCF acumulado se trata como capital estatutario absorbido por el crecimiento, no como caja distribuible.** Chequeo: con un ratio prima/patrimonio de ~2,5x y 80% de retención, el base necesita ≈ $0,85B de capital adicional y genera ≈ $0,88B. Se autofinancia justo.
- **Equity a 2031** = EV + liquidez del holding ($442M) − pasivo con GC.

### Base (P = 0,55)

Crecimiento del IFP: 27% / 22% / 18% / 15% / 12%. Margen Adj. EBITDA: 3% / 7% / 10% / 12% / 13%.

| Año | IFP fin | Revenue | Adj. EBITDA | FCF pre-capital | Acciones |
|---|---|---|---|---|---|
| 2027 | $2.096M | $1.671M | $50M | −$5M | 80,3M |
| 2028 | $2.557M | $2.076M | $145M | $84M | 82,7M |
| 2029 | $3.017M | $2.487M | $249M | $181M | 84,7M |
| 2030 | $3.469M | $2.894M | $347M | $274M | 86,4M |
| 2031 | $3.885M | $3.282M | **$427M** | $347M | 88,2M |

- **Múltiplo de salida:** 13x → EV $5.551M + $442M − $300M (GC) = equity $5.693M.
- **Por acción:** **$64,6** → CAGR **9,4%**.
- **Flujos de capital:** sin emisión. Pasivo con GC estable en ~$300M. SBC ≈ 2-3% anual de dilución (de 77,9M a 88,2M acciones).
- **Revenue CAGR 2026-31:** 21,6%.

**Descomposición del uplift** (de −$61M a +$427M, es decir +$488M; es expansión, no normalización):
- **+$735M** de gross profit ajustado por **escala pura**, manteniendo constante el ratio de ~33% sobre GEP del Q3-26. No asumo mejora del ratio técnico.
- **−$71M** de crecimiento de costos fijos (5% anual sobre ≈ $256M).
- **−$176M** de mayor gasto de crecimiento (de ~$250M a ~$426M).
- Todo el uplift sale del **apalancamiento operativo**. Ni la cuota ni el mix agregan.

### Bull (P = 0,15)

IFP: 32% / 30% / 27% / 23% / 20%. Margen: 4% → 18%. El ratio de gross profit sube hacia 36-38% por el mix con Car y la maduración de las cohortes.

- **2031:** IFP $5.308M · revenue $4.342M · **Adj. EBITDA $782M**.
- **Múltiplo:** 16x (crece más de 20% en el año terminal) → EV $12.512M → equity $12.654M.
- **Acciones:** 86,9M → **$145,7** → CAGR **28,7%**.
- **Flujos de capital:** sin emisión. GC en ~$300M. FCF acumulado ≈ $1,6B, que alcanza para el capital que exige el crecimiento (≈ $1,2B).

### Bear: la tesis FALLA (P = 0,30)

Qué pasa: la tarificación no aguanta un ciclo completo de catástrofes y mascotas, Car no escala, y para cumplir con el EBITDA hay que recortar el gasto de crecimiento, con lo que la empresa se estanca.

IFP: 15% / 10% / 8% / 7% / 6%. Margen: −1% / 1% / 2% / 3% / 4%.

- **2031:** IFP $2.557M · revenue $2.217M · **Adj. EBITDA $89M**.
- **Estrés financiero conjunto:** FCF acumulado −$152M. **Emisión de $200M a $25** (8M acciones) para capital estatutario. Pasivo con GC sube a $400M y se refinancia más caro. SBC 3,5% anual.
- **Múltiplo:** 10x. Penalidad **única**: es una aseguradora estancada de bajo margen, no un cíclico en su valle, y el EBITDA ya refleja la falla. EV $890M → equity $932M.
- **Acciones:** 100,5M → **$9,27** → CAGR **−25,8%**. **Pérdida permanente: −78%.**
- Coherencia: $9,27 es aproximadamente 2x el valor libro actual por acción (≈ $6). Se parece a lo que vale el negocio de hoy sin futuro.

### Probabilidades (juicio propio, confianza media-baja)
- El base implica un revenue CAGR de ~22% durante 5 años. La tasa base **gr_sales_20_5y** (Mauboussin & Callahan) es ~12%, así que el base ya es de por sí un resultado exigente.
- El bull (~29% de CAGR) está cerca de **gr_sales_30_5y** (~6%).
- Subo el bull a 15% por el impulso documentado (12 trimestres de aceleración del IFP, guía 2027 de EBITDA positivo) y por una cuota de mercado mínima en P&C personal de EE.UU. Le doy 30% al bear porque nunca hubo rentabilidad en un año completo.
- **Ancla elegida: gr_sales_20_5y.**

### Retorno
- **Valor esperado:** 0,15 × 145,7 + 0,55 × 64,6 + 0,30 × 9,27 = **$60,1** → **CAGR del valor esperado: 7,8%**.
- **Promedio ponderado de los CAGR por escenario: 1,7%.**
- **Distribución:** bull +253% / base +56% / bear −78%.
- **Hurdle de la clase asignada (watchlist):** 20%. Ambas métricas quedan por debajo. Incluso contra el hurdle satélite (15%) quedarían por debajo.

### Referencias externas
- **Guía de la empresa:** IFP +33% en FY26, revenue $1.231-1.235M, Adj. EBITDA positivo en Q4-26 y en todo 2027.
- **Consenso de precio objetivo:** ~$54-59,5, con rating Hold / "Moderate Buy" (MarketBeat; stockanalysis). Rango: Jefferies Sell $33, Piper $37, MS $45, KBW $48, Truist $60, Citizens JMP $75.

**Variant perception.** Mi base es **más bajista en crecimiento** que el ritmo actual: IFP +27% en 2027 contra +33-34% hoy. Lo argumento así:
- El compromiso de EBITDA positivo limita el gasto de crecimiento.
- La ley de los grandes números con un IFP de $2B+.
- La presión en la siniestralidad de mascotas reconocida en la llamada del Q3, por la que se subió la guía de revenue pero no la de EBITDA.

En cambio, mi base es **compatible con la meta de EBITDA de 2027**. No conozco el consenso de EBITDA 2027 (desconocido).

### Comparables (múltiplos NO verificados en esta sesión, valores de memoria, confianza baja)
- **Progressive:** el comparable directo de escala. Históricamente P/E ~15-20x, ROE ~25-30%, crecimiento de primas de 10-20% en 2023-25.
- **Kinsale:** P/E ~20-28x con ROE ~25%, pero es E&S, no personal lines.
- **Root:** insurtech de auto, rentable desde 2024, con múltiplos más bajos.
- **Trupanion:** mascotas, EV/EBITDA alto, márgenes finos.

**Justificación de los múltiplos.** 13x Adj. EBITDA pre-SBC en el base equivale a un P/E 2031 de ~18-19x después de SBC e impuestos bajos. Es un rango Progressive para un nombre que crece ~12-15% en el año terminal. Por eso es fundamentado pero no conservador. Lemonade y Root comparten el motor de demanda (P&C personal de EE.UU.). La diferencia de ciclo se explica por el mix: Root es casi todo auto y capturó el hard market de auto en 2023-24; Lemonade es Renters/Home/Mascotas, con Car todavía chico.

---

## 5. Futuro / invertibilidad

**Arquetipo:** crecimiento hiper en transición a rentabilidad, una "inflexión de margen" en una aseguradora con escala.

**Primera inflexión verificable:**
1. Adj. EBITDA positivo en el **Q4-26** (guía +$5M a +$9M), reportado en la carta de **feb-2027**.
2. **Adj. EBITDA positivo en todo 2027.**

La validación de terceros es limitada: reaseguradores que renuevan el quota-share (lo que implica que tarifican el libro) y GC, que sigue financiando.

**Financiación del camino:** parcial.
- Capital estatutario en las subsidiarias más $442M en el holding, sin deuda bancaria.
- Pero el gasto de crecimiento depende de que GC siga financiando (los términos de renovación no están verificados).
- Hay un **S-3ASR (shelf automático) presentado el 06-nov-2026** (sec.gov, lmndforms-3asr2026.htm). Habilita emisiones en cualquier momento. No encontré ningún 424B de colocación posterior. Es opcionalidad de dilución, no un hecho.

**Test de atraso.** Si el base ocurre pero 2 años tarde (EBITDA 2031 = $249M, que es el 2029 del base): 13x → EV $3.237M + $142M = $3.379M / 88,2M acciones = **$38,3 → CAGR −1,5%**. El atraso, por sí solo, destruye el retorno esperado.

**Test de liquidez bajo estrés (bear, 2027-2029):**

| Necesidad | Monto |
|---|---|
| Quema pre-capital | ≈ $159M |
| Capital a subsidiarias por un IFP +$0,36B (al 80% retenido / 2,5x) | ≈ $115M |
| Corte parcial de GC (40%) | ≈ $90M |
| **Total** | **≈ $364M** |

Frente a una liquidez de $442M, queda un **colchón de ≈ $78M**. Con un shock de catástrofes (por ejemplo, una temporada que suba el loss ratio 10 puntos sobre ~$1,6B de prima neta, unos $160M), la emisión pasa a ser **necesaria**. Por eso el bear la incluye.

**Supuesto crítico.** Que la siniestralidad se sostenga (ratio de gross profit ajustado sobre GEP ≥ ~33%) **mientras** el IFP crece ≥ 20-25%. Si para crecer hay que suscribir peor (mascotas, auto), la tesis cae.

---

## 6. Riesgos / red flags

- **Pasivo con GC no tageado.** El EV del data pack lo omite. La estimación de ~$300M no está verificada.
- **"Adj. FCF" positivo que depende de financiación**, no de operaciones. El FCF real TTM es de ≈ +$7M y FY2025 fue −$26M.
- **SBC de $95M/año** (~3% del market cap) más 11,8M de acciones antidilutivas (15%) cuyo inventario no verifiqué. Más el shelf S-3ASR.
- **Revenue inflado por menor cesión.** No es comparable con años previos. Además, la empresa retiene más riesgo de catástrofe.
- **Brechas informativas:**
  - Caída de −22% entre el 16-nov y el 10-dic sin explicar.
  - Contenido del Investor Day 2026 desconocido.
  - Fecha del máximo de $99,90 no verificada.
  - Rebote de +12% en dos días sin explicar.
- **Gobierno corporativo:** transición de CFO en jul-2026 (nombre del sucesor no verificado). La compra del Presidente es una señal favorable, pero chica (~$1M).
- **Concentración:** catástrofes en Home, siniestralidad de mascotas, competencia de precios en auto.

**Eventos materiales posteriores al último filing:**
- **8-K del 29-jul-2026 (ítems 2.02/9.01).** Resultados del Q2-26. En el EX-99, guía Q3 (IFP $1.537-1.540M, revenue $323-326M, EBITDA −$23M a −$20M) y FY26 (IFP $1.632-1.639M, revenue $1.214-1.220M, EBITDA −$51M a −$47M, SBC $95M, 78M acciones). Q4 implícito ≈ +$8M. Prensa: salida del CFO. **Incorporado:** explica el −24%.
- **8-K del 05-nov-2026 (ítems 2.02/9.01).** Resultados del Q3-26, ya incorporados. El Q3 cumplió la guía (IFP $1.551M por encima del rango; revenue $336,1M por encima). Guía FY26 de revenue $1.231-1.235M y Q4 Adj. EBITDA +$5M a +$9M. **Incorporado:** es el ancla del base 2027.
- **Adicional, no listado en el barrido:** S-3ASR del 06-nov-2026. Es un shelf sin colocación conocida, considerado como riesgo de dilución.
- No encontré recompras, M&A ni deuda nueva en el período.

---

## 7. COMPROMISOS

**Escenarios.** Todos sobre Adj. EBITDA FY2031 (USD, definición de la empresa), horizonte dic-2026 → dic-2031.

| | Adj. EBITDA 2031 | Múltiplo | Probabilidad | Valor por acción | Flujos de capital |
|---|---|---|---|---|---|
| **Bull** | $782M | 16x | 0,15 | $145,7 | Sin emisión; GC ~$300M; dilución SBC ~2%/año (86,9M acciones) |
| **Base** | $427M | 13x | 0,55 | $64,6 | Sin emisión; GC ~$300M; SBC ~2-3%/año (88,2M acciones) |
| **Bear** | $89M | 10x | 0,30 | $9,27 | Emisión de $200M a $25 (8M acciones); GC sube a $400M; SBC 3,5%/año (100,5M acciones) |

- Valor esperado: **$60,1**. CAGR del valor esperado: **7,8%**. Promedio ponderado de CAGR: **1,7%**. Pérdida permanente del bear: **−78%**.
- Hurdle de la clase (watchlist): 20%. No se supera.

**Falsadores** (en negativo):
- **DURO:** "Si el IFP reportado al cierre del Q4-2027 (carta a accionistas, feb-2028) es < $1.950M (≈ +18% interanual)", el camino base/bull queda descartado.
  - El base exige ~$2.096M y el bear da ~$1.897M.
  - No se dispara con los datos de hoy: el IFP del Q3-26 es $1.551M y el Q4-26 guiado ~$1.64B.
  - Vara externa: la propia guía de la empresa de +33%.
- **BLANDO (compuesto):** "IFP del Q4-27 ≥ $1.950M **pero** Adj. EBITDA FY2027 < $0, o ratio de gross profit ajustado sobre GEP < 30% en el 2S-27". Captura el crecimiento comprado con suscripción peor. Contradice la guía de EBITDA positivo para 2027.

**Clasificación: watchlist.**
- Es una aseguradora todavía no rentable, con un FCF real cerca de cero y dependiente de la financiación de GC.
- La distribución es muy ancha (+253% / −78%).
- El CAGR del valor esperado (7,8%) queda por debajo del hurdle de 20%.
- Hay brechas informativas sin resolver (Investor Day, pasivo con GC).

**Arquetipo:** crecimiento hiper en inflexión de rentabilidad (insurtech).
- Métrica obligatoria: **EV/IFP 1,79x** según el data pack (≈ 2,0x con el pasivo con GC estimado). Rango de referencia propio: 1,0-3,0x.
- Métrica secundaria: EV/gross profit TTM ≈ 6,2x.

**Factores comunes:**
- Ciclo de precios de P&C personal en EE.UU. y catástrofes climáticas.
- Tasas de interés (ingreso por inversiones, costo de GC).
- Apetito por crecimiento no rentable y "IA aplicada" (beta 1,95).
- Mercado de reaseguro.
- Consumo digital.

**Convicción: 0,35.**
- **A favor:** tracción verificada con fuente primaria (IFP +34% acelerando, EBITDA guiado positivo y cumplido trimestre a trimestre).
- **Resta:**
  - el pasivo con GC y el inventario de dilución no están verificados;
  - el Investor Day y el −22% de noviembre no tienen explicación;
  - los múltiplos de comparables vienen de memoria;
  - el base mismo requiere un crecimiento de baja frecuencia histórica (~12% de los casos sostienen 20%+ durante 5 años).
```

</details>

---

# ANÁLISIS DEL PM (corrida solo-pm, 2026-12-17 19:46, sobre las 5 fichas frescas)

**Decisión: operar=False · caja 91.2%.**

**Razón (textual del PM):** "No opero porque no hay atractivo, no por una restricción del mandato. Las tres fichas vivas (BELFB +7,1%, ICHR +7,0%, MKSI +6,2%) rinden bajo el hurdle de 15% y tienen VP/precio <1, así que ninguna le gana a la caja. Las tenencias no tienen ficha viva: no se pueden aumentar, y venderlas sin que su tesis se haya falsado sería una operación administrativa. La cartera propuesta no es superior a la actual; por eso la mantengo y concentro el esfuerzo en los deeps de refresco. El próximo despliegue depende de esas fichas o de que MKSI se acerque a $171."

**Cartera autorizada:** ERO 3.1% · HIMS 3.2% · OSCR 2.5% · CAJA 91.2%
**Deeps solicitados por el PM:** ERO, HIMS, OSCR, EXE, CSU.TO
**Método PM:** r14-2026-12-10

**Auditor (independiente) — objeción:**
> PM no opera ahora (operar_ahora=False)
> Auditor cuestiona la caja (media): Doble vara económica. Para los candidatos (BELFB, ICHR, MKSI) el PM exige un hurdle del 15% con ficha viva, y los descarta con +6–7%. En cambio, ERO, HIMS y OSCR (8,8% de la cartera) se mantienen con convicción 0,35 y SIN ficha viva, es decir, sin retorno esperado calculado contra ese mismo hurdle. Además, las tres tesis fueron reescritas 'SIN dato nuevo' (cambio de lectura). Predicción falsable: cuando los deeps de refresco de ERO/HIMS/OSCR produzcan fichas, al menos una rendirá por debajo del 15% y de la caja, y la tenencia 'mantener' no se habrá ganado el lugar. Hasta entonces, el 8,8% invertido está sostenido por inercia y no por un retorno esperado verificado. Consecuencia: el peso objetivo y la clasificación de esas tres posiciones no tienen sustento numérico en el puente económico (D1). Si el refresco no está hecho a más tardar en el próximo ciclo, la decisión de mantener debería tratarse como no justificada. Esta objeción no está verificada con fuentes externas: se agotó mi cupo de búsquedas. Un dato que encontré (Yahoo Finance, Q3 2026 earnings call de OSCR, ~41 días de antigüedad) es favorable a OSCR: guía de 2026 elevada, alza de tarifas de ~14% para 2027 y ganancia de cuota por ~850k vidas desplazadas. Por eso no objeto la tesis de OSCR, solo la falta de ficha.

---

# HALLAZGOS / PUNTOS A AUDITAR

1. **Validación goteo↔BORJA (lo central de esta corrida).** MKSI y LMND se corrieron por **BORJA (API real)**; ICHR/SHMD/BELFB por **goteo**. En la corrida PREVIA (16:22) LMND por goteo salió PASS/VIGENTE; por BORJA ahora salió **EN_REVISION** (`datos_conflicted`). ¿Es divergencia real del método o una reconciliación de datos legítima que el goteo se salteó? Comparar la calidad del memo BORJA (22,5KB) vs lo que haría el goteo.
2. **MKSI — nota del Verificador:** el puente valúa ~6% por debajo del memo (posible insumo perdido en la extracción, FCF/flujo/dilución) → la zona RECORTE podría ser espuria. ¿El Turno 2 (EXTRAER) perdió un input?
3. **SHMD EN_REVISION legítimo:** dato central numérico de fuente no-primaria SIN contraste XBRL (`conocido_hasta` 2026-05-15, nombre 2ª clase). Memo de solo 2,5KB. ¿Alcanza para una ficha o debería quedar como lead?
4. **Las 3 VIGENTE quedaron en RECORTE** (ICHR/MKSI/BELFB, +6–7% < hurdle 15%). ¿Método demasiado conservador en múltiplos/escenarios, o el mercado está caro? El Auditor marcó **doble vara**: hurdle 15% a los candidatos pero las tenencias (ERO/HIMS/OSCR, sin ficha viva) se mantienen sin ese mismo cálculo.
5. **Cita de fuente no-primaria (varias):** cifras operativas citan el press release (8-K), no el cuerpo del 10-Q → ahora PASA con observación (no bloquea). ¿De acuerdo con el criterio?
6. **Calidad de los deeps:** ¿los memos fundamentan los 4-5 supuestos centrales? ¿El reverse-underwriting y los falsadores son falsables con vara externa? ¿La variant perception es real o repite el consenso?
