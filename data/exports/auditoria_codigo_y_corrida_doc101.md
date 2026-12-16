# Auditoría del código nuevo + corrida (doc 101) — para IAs externas

> 2026-12-16. Dos cosas a auditar: (A) el CÓDIGO nuevo del rediseño PENSAR→EXTRAER + acceso a evidencia; (B) la
> CORRIDA real del Analista nuevo sobre MKSI (dossier extraído + memo abajo). La re-decisión del PM (doc 100 §8)
> queda pendiente — se agotó el crédito a mitad de la re-validación (ICHR también quedó pendiente).

> **ACTUALIZACIÓN 2026-12-16 (lista cerrada):** después de este paquete se construyó la LISTA CERRADA completa de
> ambas re-auditorías — ver **sección D** al final (es lo más nuevo y lo principal a revisar ahora). La corrida real
> (sección B/C, doc 100 §8) sigue pendiente de crédito+host.

## A. Código a auditar (rama destete-v2-fase3, commits `ab493c2..2ffeb34`)

Qué cambió desde la última auditoría de código (IA1/IA2 de ①-⑤). Premisa cerrada: Analista = Opus profundo; no
rediscutir arquitectura. Enfocarse en CORRECCIÓN e implementación:

1. **PENSAR→EXTRAER (dos turnos)** — `backend/agentes/base.py::investigar` (Turno 1: web → memo en prosa, captura
   `b.citations` nativas) + `backend/agentes/analista.py::analizar_profundo` (Turno 2: extrae el dossier del memo,
   sin web; reintenta sin perder el deep si trunca) + `prompts/analista_metodo.md` (método, sin el manual de 40
   campos). CAMINO v2 PARALELO — el single-call (`analizar`) sigue intacto; el orquestador NO está wireado al v2 aún.
2. **Nivel B (procedencia real)** — las citas nativas (url + cited_text) del Turno 1 se pasan al Turno 2 → cada
   claim cita una URL real; prohibido fabricar `browse-edgar`.
3. **Acceso a evidencia (al pack, `backend/agentes/data_pack.py`)** — máximo/mínimo 52-sem + `caida_desde_maximo`
   (de `market_data`); **historia multi-año** de ventas/op-income (`_serie_anual`, con promedio + récord); y el
   render del pack (`analista.py::_render_pack`) ahora INCLUYE las notas (antes las descartaba).
4. **Fixes de valuación** — EV ya NO doble-cuenta la deuda corriente (solo suma `debt_current` si la LP vino del
   tag NONCURRENT; `emit_primero` registra el tag); la serie histórica no contamina el proxy de "último filing".
5. **Rigor del método (prompt)** — normalización con serie homogénea + descomposición, trayectoria anual mínima,
   múltiplos con comps reales, probabilidades honestas (no tasas base falsas), dos métricas de retorno, no
   construir sobre inferencias, términos de instrumentos, bear apalancado con estrés simultáneo, falsador
   compuesto→BLANDO.
6. **Verificador** — confirmed_by_filing/override/stale no auto-confirman; errores de escala RECHAZAN (no clampean);
   gracia de vigencia de 7 días. **Auditor** — ya no aprueba en silencio por truncación (max_tokens 2048→8192).

**Preguntas para el código:** ¿el dos-turnos es correcto y resiliente? ¿la captura/uso de citas, el fix del EV y
el del proxy-de-freshness están bien? ¿algún bug nuevo? ¿la concisión + el memo persistido resuelven la truncación
sin perder información que el PM necesita? NO pedimos features nuevas ni más agentes (directiva: no sobreingeniería).

## B. La corrida: MKSI (Analista nuevo, dos-turnos, código más reciente)

**Resultado:** veredicto REVIEW · convicción 0,40 · clasificación satélite · 9 claims · **0 URLs fabricadas**
(citan el 10-Q real `mksi-20260930.htm` y el EX-99 de earnings). Escenarios (EBITDA terminal × múltiplo @3a, prob):
bull 2.432M ×13 (0,20) · base 1.610M ×11 (0,50) · bear 952M ×8,5 (0,30).

**Preguntas para la corrida:** (1) ¿el dossier estructurado extraído es FIEL al memo (sin inventar ni distorsionar)?
(2) ¿la procedencia (URLs reales) es correcta? (3) ¿los escenarios/múltiplos/probabilidades mejoraron vs el memo
anterior? (4) ¿quedan errores económicos que un Verificador de cifras no vería?

El MEMO completo (Turno 1, la fuente de verdad) va abajo.

---

# MEMO — MKSI (Turno 1)

# MEMO — MKS Inc. (NASDAQ: MKSI) · Comité Borja · 16-dic-2026

**Advertencia sobre la evidencia:** se me acabó el cupo de búsquedas después de unas pocas consultas. Las fuentes primarias que sí leí son los 8-K con los resultados de 4T25, 1T26, 2T26 y 3T26 (el de 3T26 es del 4-nov-2026, hace 42 días, así que está fresco), extractos del 10-Q de 3T26 (accn 0001193125-26-449631) y prensa sobre cómo se movió la acción. **No leí** el estado de flujo de efectivo de los nueve meses de 2026, el contenido del Investor Day de diciembre de 2026, el precio de venta de Ophir ni los múltiplos actuales de los comparables. Los términos del convertible (precio de conversión de ≈$126,31 y tope del capped call de ≈$171,58) los saco de memoria (emisión de mayo de 2023) y **no los verifiqué** contra el indenture. Por todo esto bajo la convicción.

---

## 1. Negocio y posición

MKS vende tres cosas:
- **Componentes críticos para equipos de semiconductores** (división VSD: control de vacío, flujo y potencia de RF para equipos de deposición y etch). Sus clientes son AMAT, Lam y TEL.
- **Láseres, óptica y metrología** (división PSD).
- **Química y equipos de galvanoplastia para PCB avanzados y sustratos de packaging** (división MSD, que es la ex-Atotech, comprada en agosto de 2022).

**Captura de valor.** MKS no compite con sus clientes: es un subsistema que representa una fracción chica del costo de una herramienta, pero que si falla la herramienta no funciona. Eso genera dependencia de diseño (design-in) y un flujo recurrente de repuestos y servicio. En química (Atotech) el negocio es todavía más recurrente: es un consumible que se cobra por metro cuadrado de placa procesada. Su ventaja frente a competidores puntuales (Advanced Energy en potencia de RF, Element Solutions/MacDermid en química, Coherent en láseres) es la amplitud del portfolio: la gerencia lo presenta como el set más amplio de capacidades entre semiconductores y packaging avanzado. La debilidad es que la demanda la deciden el gasto en equipos de fabricación de chips (WFE) y el capex en PCB. MKS no controla el ciclo.

**Momento actual.** En el 3T26 los ingresos fueron récord: **$1.413M** (+43% interanual contra $988M), con Semiconductores **+54%** y Electrónica & Packaging **+43%**. El EBITDA ajustado fue récord: **$434M** (margen 30,7%). El EPS GAAP fue $3,26 y el non-GAAP $4,18; todo por encima de la guía. El 10-Q atribuye la suba secuencial a equipos de deposición y etch, a upgrades de producción de memoria NAND en VSD, a química en MSD y a datacom y litografía en PSD. La guía para el 4T26 es **$1.490M ± $40M** con margen bruto de 47,5%, contra un consenso de ~$1.400M. Esa guía **excluye** la venta pendiente del negocio Ophir Optics (precio no verificado).

**Respuesta de la oferta.** La competencia es fragmentada y la capacidad de MKS se amplía rápido (la gerencia habla de "capacidad ampliada"). El cuello no es la oferta sino el ciclo de la demanda.

**Contrafáctico.** Sin el ciclo de IA, MKS es lo que fue en 2023–2025: ingresos de $3,6–3,9B y margen EBITDA de ~23–26%.

**Reinversión.** El capex es bajo (~4% de ventas; $148M en FY2025). La caja se destina a desapalancarse después de Atotech más un dividendo de $0,22 por trimestre (~$60M al año). No hay recompras relevantes.

**Qué paga el mercado sobre lo normalizado.** Ver sección 3. En resumen, hoy paga unas 11x un EBITDA cercano al de 2026, que es récord. No le paga un múltiplo de crecimiento.

## 2. Funding y calidad financiera (por flujo)

- **FY2025** (10-K, accn 0001193125-26-066820): flujo operativo (OCF) $645M − capex $148M = **FCF $497M**. Se autofinanció de verdad: en el 4T25 prepagó $100M del term loan y pagó $15M de dividendo.
- **1T26:** OCF de apenas **$53M** con capex de $25M. El crecimiento consumió working capital. Los inventarios del 3T26 son **$1.162M**. **No leí el flujo de 2T y 3T26**, así que el FCF de 2026 es desconocido. En el modelo supongo FCF de ~$200M para el 4T26 (juicio propio).
- **Capital y deuda:** no hubo emisión de acciones. La dilución realizada a 12 meses es **0,67%** (de 67,17M a 67,62M acciones), solo por SBC. En el 1T26 emitió **€1.000M en notas senior al 4,25% con vencimiento 2034**. Al ser deuda total estable (~$3,85B), entiendo que se usaron para refinanciar el term loan; el destino exacto no lo verifiqué.
- **Deuda nominal al 30-sep-26: ~$3,85B**, compuesta por:
  - Term loan: ~$1,3B.
  - Convertibles al 1,25% con vencimiento en junio de 2030: $1,4B.
  - Notas en euros: €1,0B (~$1,17B).
- **Caja:** $676M. **Deuda neta: $3.174M**, que es **2,4x** el EBITDA ajustado de los últimos 12 meses (TTM) de $1.318M (249 + 277 + 358 + 434). Sobre el EBITDA ajustado estimado para 2026 (~$1.524M) queda en ~2,1x.
- **Error en el data pack:** la "liquidez" de $902M incluye inversiones de corto plazo por $219,8M **de 2018**. Es un dato rancio. Uso la caja de $676M, y con eso el EV corregido es **$16.172M**, no $15.946M.
- **Convertible:** la condición de conversión por precio se cumplió en 1T y 2T26, y la deuda está clasificada como corriente. Los términos que recuerdo (no verificados) son precio de conversión ≈$126,31 (≈11,08M acciones) y capped call con tope ≈$171,58.
  - A $192,22, con liquidación neta, la dilución sería ≈3,79M acciones brutas. El capped call compensa ≈2,61M, así que la neta queda en **≈1,19M acciones (~1,8%)**.
  - **Riesgo de liquidez:** si los tenedores convirtieran en masa, MKS tendría que pagar el principal de $1,4B en efectivo contra $676M de caja más una revolving de tamaño no verificado. Convertir antes de tiempo destruye el valor temporal de la opción, así que es poco probable, pero es la principal sensibilidad de liquidez.
- **Intereses en efectivo:** ~$150M por año. La mayor parte es el term loan (~SOFR+2%); las notas en euros suman ~$50M y el convertible ~$17,5M.

## 3. Valuación que exige el precio

| Métrica | Valor |
|---|---|
| Precio | $192,22 |
| Market cap | $12.998M |
| EV corregido | **$16.172M** |
| Caída desde el máximo de 52 semanas | **−57,1%** (máx. $447,62; mín. $146,90) |
| EV/EBITDA TTM | **12,3x** |
| EV/EBITDA 2026E (~$1.524M) | **10,6x** |
| EV/EBITDA NTM (~$1.695M, estimación propia) | ~9,5x |
| P/E GAAP TTM (EPS $8,43) | **22,8x** (GuruFocus publica 23,1x a $195; coincide) |
| P/E non-GAAP TTM (EPS $12,25) | 15,7x |
| P/E non-GAAP NTM (EPS ~$17, estimación propia) | ~11,3x |
| EV/ventas TTM ($4.772M) | 3,4x (el 4,06x del pack usa el FY2025, rancio) |

**Qué descuenta.** Unas 11x un EBITDA de nivel 2026 tomado como mid-cycle. O, visto de otra forma, que el ritmo del 4T26 (~$1,8B anualizado) **no** se sostiene. El mercado está poniendo precio a un pico de ciclo.

**Normalización con serie homogénea.** El promedio de 8 años del pack (ventas $2.993M, resultado operativo $244M) mezcla el MKS anterior a Atotech con el posterior e incluye el impairment de 2023 (−$1.554M). No sirve tal cual. La serie homogénea es la posterior a Atotech:
- Ventas: FY23 $3.622M · FY24 $3.586M · FY25 $3.931M (promedio ~$3.713M).
- EBITDA ajustado: ~$0,83B / ~$0,93B / ~$1,0B (de memoria, no verificado línea por línea; promedio ~$0,9B, margen ~24–26%).
- Récord: 2026E, con ~$5.229M de ventas y ~$1,52B de EBITDA.

Mi caso base de 2029 (ventas de $5.750M, EBITDA de $1.610M) está **por encima del récord**: es **expansión, no normalización**. Descompongo el uplift contra la base de 2023, de +59% en ventas:
- Si el WFE y el packaging crecen ~7–8% anual de forma secular (juicio propio), 6 años suman ~+55%.
- El resto lo explicarían más contenido por unidad (capas de PCB en servidores de IA, packaging avanzado) y cuota.
- El margen sube de ~24% a 28% por apalancamiento operativo con más volumen. No hay evidencia de un cambio de mix estructural.

No pude cuantificar por separado cuota y contenido: es una brecha.

**Movimientos de precio >30% (explicación parcial):**
- Subió **~+200%** desde ~$148,70 (diciembre de 2025) hasta ~$445 (fecha exacta no verificada; entre mayo y junio de 2026), al ritmo de los resultados.
- Después cayó **−57%** en caídas atribuidas por la prensa a ventas generalizadas del sector, todas "sin catalizador específico de la compañía":
  - 23-jun: −7,6%, a $388,71.
  - 7-jul: −9,5%, a $333,11.
  - Septiembre: −8,1%, a $245,71.
  - 22-oct: −8,8%, a $197,17.
  - Fines de noviembre: −4,9% premarket por temor a controles de exportación de EE.UU.
  - 7-dic: −10% premarket por dudas sobre el crecimiento de la IA.
- Tras el 3T26 subió +9%, y Needham bajó su precio objetivo de $300 a $255 el 15-dic.

**Brecha:** la acción se desplomó mientras los fundamentales batían todas las guías. Mi hipótesis (no verificada contra los movimientos de AMAT/LRCX) es una compresión de múltiplo por miedo al pico del ciclo, por dudas sobre el capex en IA y por los controles de exportación. No lo tejo en la tesis.

**Comparables** (múltiplos de rangos históricos de memoria, **no verificados a dic-2026**):
- Element Solutions (comparable directo de Atotech): ~12–14x EBITDA, margen ~25%, crecimiento medio de un dígito.
- Entegris: ~16–20x, margen ~28–30%, con más consumibles.
- Advanced Energy (comparable directo de VSD en potencia de RF): ~14–18x.
- Ultra Clean / Ichor (subsistemas más commoditizados, margen ~10–15%): ~8–10x.

MKS está en el medio: mejor margen que UCTT, más ciclo y más deuda que ENTG/ESI. Eso justifica 11x en el base, 13x en el bull (ciclo sostenido, desapalancado, cerca de ESI/AEIS) y 8,5x en el bear (cíclico apalancado en la baja, cerca de UCTT).

## 4. Bull y Bear (independientes)

Horizonte común para los tres escenarios: **fin de 2029 (3 años)**. Métrica terminal: **EBITDA ajustado FY2029**, valuado por EV/EBITDA.

Supuestos comunes:
- D&A de ~$380M e impuestos del 19% sobre el EBIT.
- Capex del 4% de ventas y working capital del 18% del cambio en ventas.
- Dividendo de $62M por año.
- SBC del 0,7% anual, de 67,62M a 69,05M acciones.
- El convertible sigue vivo a fin de 2029 (vence en 2030). Lo cuento como deuda a la par y sumo su dilución neta del capped call al precio implícito.
- Sin emisiones ni recompras.
- Deuda neta inicial: $3.174M − FCF del 4T26 de $200M + dividendo de $15M.

**BULL: superciclo de IA y packaging.**
- Ventas: $6.100M / $6.900M / $7.600M (CAGR 2026–29 de 13,3%).
- Margen EBITDA: 31% / 31,5% / 32%, levemente por encima del récord de 30,7% del 3T26.
- EBITDA: $1.891M / $2.174M / **$2.432M**.
- FCF: $1.082M / $1.311M / $1.523M (acumulado **$3.916M**).
- Deuda neta 2029: **−$741M** (caja neta).
- 13x → EV $31.616M.
- Acciones: 75,69M (69,05M + ~6,6M del convertible neto del capped call).
- **Valor: $427,5 por acción** (+122%, CAGR de 30,5%).
- Supuestos: el gasto en WFE y en PCB/sustratos para IA no tiene un año de digestión y MKS gana contenido.

**BASE: ciclo con digestión.**
- Ventas: $5.700M / $5.300M (digestión, −7%) / $5.750M.
- Margen: 29% / 26,5% / 28%.
- EBITDA: $1.653M / $1.404M / **$1.610M**.
- FCF: $977M / $969M / $976M (acumulado **$2.922M**).
- Deuda neta 2029: **$253M**.
- 11x → EV $17.710M.
- Acciones: 72,26M.
- **Valor: $241,6** (+26%, CAGR de 7,9%).

**BEAR: la tesis falla.** El ciclo de IA en equipos de semiconductores fue un pico y MKS vuelve a sus peores años homogéneos: 2023 tuvo ventas de $3.622M y margen de ~23%; el patrón 2018→19 fue ventas −8% y resultado operativo −55%. Estrés operativo y financiero juntos:
- Ventas: $5.000M / $3.900M / $4.050M.
- Margen: 26% / 22% / 23,5%.
- EBITDA: $1.300M / $858M / **$952M**.
- Peor conversión a caja: $75M anuales de reestructuración y otros cargos en efectivo. El working capital libera caja en la baja.
- FCF: $770M / $633M / $490M (acumulado **$1.893M**).
- Deuda neta 2029: **$1.282M** (1,35x).
- 8,5x → EV $8.092M.
- Sin dilución del convertible (el precio queda bajo el de conversión).
- **Valor: $98,6** (−49%, CAGR de −19,9%).

**Refinanciación:** en 2030 el convertible de $1,4B al 1,25% se refinancia a ~7%, lo que suma ~$80M de intereses por año. Contra $952M de EBITDA, la cobertura sigue en ~5x. Es manejable, pero contribuye al múltiplo deprimido.

**Probabilidades:** 20% bull / 50% base / 30% bear. Es **sin_muestra**: juicio propio, confianza baja. Lo justifico así:
- El bull no exige ≥20% de CAGR (13%), así que las filas gr_sales no aplican.
- La propia historia de MKS muestra bajas o estancamientos en 2019 y 2023–24, es decir, una por ciclo de 3–4 años.
- Partimos de márgenes y ventas récord, con un año de +33%.
- La deuda amplifica la cola baja.

**Retorno:**
- Valor esperado: **$235,9** → **CAGR del valor esperado: 7,1%**.
- **Promedio ponderado de los CAGR: 4,1%**.
- Distribución: +122% / +26% / −49%.
- **Pérdida permanente en el bear: −49%**.
- Contra un hurdle del comité que asumo de 15% anual (reemplazar si el IPS define otro), el valor esperado queda por debajo. Solo el bull supera el hurdle.

## 5. Futuro e invertibilidad

**Arquetipo:** cíclico de calidad con apalancamiento posterior a una adquisición, no un compounder autofinanciado de crecimiento. La "inflexión" no es un hito. Lo que hay que mirar es:
1. que el ciclo aguante en 2027; Goldman subió la recomendación citando el impulso para 2027 (no verificado en primaria);
2. la conversión a caja del crecimiento: el OCF del 1T26 fue débil y falta el FCF de 9M26;
3. el desapalancamiento, incluyendo lo que se cobre por Ophir.

Validación de terceros: los resultados se baten trimestre a trimestre y la guía del 4T26 queda ~6% por encima del consenso.

**Test de atraso:** si el bull llega dos años tarde, 2029 se parece al base ($241,6, CAGR de ~8%). Con deuda neta en caída en todos los escenarios no hay problema de solvencia. El costo es de oportunidad.

**Chequeo de liquidez bajo estrés (bear, 2028):**
- EBITDA de $858M con deuda neta de $1.710M → 2,0x.
- Cobertura de intereses: 6,9x.
- El FCF acumulado de $1,9B alcanza para cancelar el term loan de $1,3B.
- El punto débil es una conversión anticipada masiva del convertible: $1,4B de principal en efectivo contra $676M de caja.

**Supuesto crítico:** que el EBITDA de 2026 (~$1,5B) sea un piso de mid-cycle y no un pico. Si el EBITDA de 2028–29 vuelve a ~$1,0B, como en 2023–25, el valor cae a ~$100.

## 6. Riesgos y red flags

- Cola cíclica de semiconductores y PCB, con apalancamiento de 2,4x TTM.
- Controles de exportación a China.
- Tensión en la liquidez por el convertible (términos no verificados).
- FCF de 2026 no verificado; el working capital está absorbiendo caja (OCF del 1T26 de $53M; inventarios de $1.162M).
- Ventas de insiders: 34 presentaciones de venta y 0 de compra en 12 meses, según un agregador.
- La venta de Ophir y el Investor Day de diciembre de 2026 están **sin leer**.
- La caída del −57% sigue sin explicación empresa-específica.
- El pack trae datos rancios: inversiones de corto plazo de 2018 y FCF yield sobre el FY2025.

## 7. COMPROMISOS

- **Escenarios** (horizonte fin de 2029, métrica EBITDA ajustado FY2029, EV/EBITDA):
  - **Bull:** EBITDA de $2.432M, 13x, P=20%. FCF acumulado de $3.916M, sin emisión de acciones ni recompras, deuda neta de −$741M, SBC del 0,7% anual más ~6,6M acciones del convertible. Valor de $427,5.
  - **Base:** EBITDA de $1.610M, 11x, P=50%. FCF acumulado de $2.922M, sin emisión, deuda neta de $253M, 72,26M acciones. Valor de $241,6.
  - **Bear:** EBITDA de $952M, 8,5x, P=30%. FCF acumulado de $1.893M, sin emisión, deuda neta de $1.282M, refinanciación del convertible en 2030 a ~7%, 69,05M acciones. Valor de $98,6.
  - Valor esperado de $235,9: CAGR del valor esperado de 7,1% y CAGR ponderado de 4,1%, contra un hurdle de 15% (asumido). Pérdida en el bear: −49%.
- **Falsador DURO:** deuda neta / EBITDA ajustado TTM **> 3,0x** en el 10-Q del 3T27 (~nov-2027). La vara externa es el umbral típico de las agencias para un emisor high-yield cíclico; contra los 2,4x de hoy, señalaría que no hay desapalancamiento y que el ciclo se dio vuelta.
- **Falsador BLANDO (relativo):** ventas del segmento Semiconductor de MKS con caída interanual durante 2 trimestres seguidos antes del 3T27 **mientras** AMAT/Lam reportan crecimiento interanual. Indicaría pérdida de cuota o de contenido y no ciclo.
- **Clasificación:** **satélite**. Es una franquicia de calidad con resultados récord frescos, pero cíclica, apalancada, con el caso base por encima de su historia y un valor esperado por debajo del hurdle.
- **Arquetipo:** cíclico apalancado tras una adquisición (equipos de semiconductores y química de electrónica). Métrica obligatoria: EV/EBITDA normalizado, hoy **10,6x el 2026E (12,3x TTM)**, contra un rango justo de 8,5–13x. Deuda neta/EBITDA de **2,4x TTM**, con rango objetivo de 1,0–2,5x.
- **Factores comunes:** gasto en WFE; capex de IA y centros de datos; ciclo de memoria NAND/DRAM; PCB y sustratos para servidores de IA (Asia); controles de exportación a China; tasas (term loan variable); EUR/USD (€1B de deuda y química en Europa y Asia).
- **Convicción: 0,40.** Los resultados primarios están frescos (3T26 a 42 días), pero pesan en contra:
  - el FCF de 2026 no está verificado;
  - los términos del convertible vienen de memoria;
  - la caída del −57% no tiene explicación específica de la compañía;
  - el Investor Day y Ophir están sin leer;
  - los múltiplos de los comparables no están actualizados;
  - las probabilidades son sin_muestra.

---

# C. ANÁLISIS DE ICHR (por goteo, asistente — $0 API BORJA, 16-dic-2026)

Deep de ICHR hecho por GOTEO (el modelo operativo decidido: el asistente hace el deep gratis, BORJA no
quema API). Incorpora los fixes de IA1/IA2. Mismas preguntas de fidelidad/calidad que para MKSI.

# MEMO (goteo) — ICHOR HOLDINGS (NASDAQ: ICHR)
Fecha: 16-dic-2026 · Precio: ~USD 25 · Market cap: ~USD 944M (37,58M acciones) · Analista: goteo (asistente, $0 API BORJA)

> Hecho por goteo con datos verificados vía web (precio/52-sem, historia de revenue, actuales 3T26) + el data pack.
> Incorpora los fixes de la triangulación IA1/IA2: caída de precio bien medida, normalización anclada a historia
> real, funding por flujo, base no-optimista, falsador comparativo.

## 1. Negocio y posición
Fabricante por contrato de **subsistemas de entrega de fluidos/gases** para OEMs de equipos de semis (Lam, AMAT).
Proveedor de **segundo nivel**: el poder de precio lo tienen los OEMs, que reparten volumen con Ultra Clean (UCTT,
el comparable directo) y pueden internalizar. Margen bruto estructuralmente fino (15,8% GAAP en 3T26; nunca pasó
de ~16-17% ni en el pico 2022). Palanca propia: más contenido mecanizado/válvulas por subsistema (sube margen).
**Captura de valor modesta**: switching costs por calificación de plataforma, pero sin cuello propio. La tesis
depende del **ciclo WFE** (sector), no de ventaja idiosincrática.

## 2. Funding (POR FLUJO — no por balance)
El ramp 2026 lo pagó **capital de accionistas, no generación**: FCF 9M26 ≈ **−USD 73M** (OCF negativo + consumo de
working capital por el crecimiento), FCF 3T26 ≈ −USD 39,5M; emisión **ATM de USD 195,4M netos** (~2,5M acciones a
~USD 80,70). Caja ~USD 213,5M, revolver USD 100M, deuda ~USD 119M → caja neta ~USD 94M. **No es "autofinanciado"**
pese a la caja neta: quema FCF en la subida. FY25 tuvo pérdida operativa de −USD 39,3M sobre USD 947,7M de ventas.

## 3. Valuación que exige el precio
Caída **−78% desde el máximo de 52-sem (USD 113,58, jul-26)** hasta ~USD 25 (mínimo 52-sem USD 16,61). La narrativa
de "ya corrió / priceado" está MUERTA; hoy es "proveedor de 2º nivel castigado + ¿ciclo que da vuelta?". EV ≈ USD
850M (944 + 119 − 213). EV/ventas run-rate (~$1,31B anualizado 3T×4) ≈ 0,65x. EV/EBITDA run-rate (~$120-130M) ≈
6,5-7x. Barato **sobre ventas** — pero margen fino + ciclicidad + ROIC pobre a través del ciclo = puede ser trampa.

## 4. NORMALIZACIÓN (anclada a historia real — el punto crítico)
Revenue por FY: 2021 $1,10B · **2022 $1,28B (récord)** · 2023 $811M · 2024 $849M · 2025 $947,6M · **promedio 2021-25
≈ $1,0B**. El run-rate actual ($1,3-1,4B anualizado) está **AL/POR ENCIMA del récord 2022.** Eso NO es "mid-cycle",
es **expansión de ciclo** salvo que se demuestre un cambio estructural (más contenido por sistema + cuota). EBITDA
normalizado defendible: sobre ~$1,0-1,2B de ventas a GM ~15-16% y apalancamiento operativo → **~$80-120M**, no el
pico (~$130-150M a $1,28B/17% en 2022). **Supuesto crítico de la tesis:** que el contenido estructural lleve el
mid-cycle a ~$110-120M y no a ~$90M. No demostrado todavía.

## 5. Futuro / invertibilidad
Arquetipo: **cíclica** (no compounder ni tesis de hito). Inflexión verificable (≤12m): que el EBITDA trimestral se
sostenga y el FCF se vuelva positivo en 2027 (hoy quema). Camino financiado por caja + revolver; NO necesita equity
para operar, pero el crecimiento consume working capital. **Test de atraso (cuantificado):** si el ciclo WFE se
estira 2 años, revenue vuelve a ~$850-900M, EBITDA ~$40-60M, FCF sigue fino → no hay estrés de solvencia (caja neta
+ revolver), pero el retorno se evapora; el riesgo es de RETORNO, no de supervivencia. `critical_unverified`: el
contenido estructural (que el mid-cycle sea >$1,1B rev sostenible).

## 6. Riesgos / red flags
Ciclicidad (pico indistinguible de estructural con un ciclo de datos) · consumo de working capital · dilución ATM
(+ posible más si el crecimiento sigue quemando) · concentración en 2 clientes (Lam/AMAT) · margen fino sin poder
de precio. **Caída del 24-nov** (~−16%, peor que pares ~−7/−10%) sin catalizador claro propio → brecha a vigilar.

## 7. COMPROMISOS
**Escenarios** (métrica terminal EBITDA FY2029, horizonte 3a, los tres):

| Escenario | EBITDA 2029 | Múltiplo | Prob | Valor/acción aprox | Supuesto |
|---|---|---|---|---|---|
| Bull | ~$216M (rev $1,8B × 12% margen) | 10x | 0,25 | ~$56 | superciclo WFE + contenido estructural real |
| Base | ~$120M (rev $1,2B × 10% margen) | 8,5x | 0,45 | ~$29 | mid-cycle CON ganancia de contenido (no probada) |
| Bear | ~$40M (rev $850M, margen 2025) | 7x | 0,30 | ~$7 | el ciclo WFE corrige 2027-28 |

- **Retorno — las DOS métricas:** valor esperado ponderado ≈ **$29/acción** → CAGR del valor esperado ~**+5%/año**;
  promedio ponderado de los CAGR por escenario ≈ **−1%/año** (el bear a −35%/año pesa). **Ambos por DEBAJO del
  hurdle (12-15%).** Distribución MUY asimétrica ($7 a $56); pérdida permanente del bear ≈ −72%.
- **Lectura:** ICHR NO está "barata y listo" — está barata **solo si** su economía normalizada mejora
  estructuralmente (base→bull). Con normalización defendible (~$100-120M) y a $25, el retorno esperado no llega
  al hurdle. (Resultado del análisis, NO pre-juicio: el PM decide.)

**Falsador (en NEGATIVO, comparativo):** la tesis de "ciclo que da vuelta + apalancamiento operativo" queda
refutada si (a) el FCF acumulado FY26+FY27 es negativo en el 10-K de FY27 (sin emisiones), **o** (b) el revenue
trimestral de ICHR cae >10% secuencial en 1S27 **mientras** UCTT/Lam/AMAT reportan WFE estable o en alza (= pérdida
de cuota, no ciclo). Compuesto/relativo → **BLANDO** (no reduce a una métrica/umbral único; no mecanizar).

**Clasificación:** `satelite/watchlist` — negocio real pero cíclico de 2º nivel, margen fino, ramp financiado con
dilución, ROIC pobre a través del ciclo, retorno esperado bajo el hurdle a este precio. No es core.

**Arquetipo:** cíclica. **Métrica obligatoria:** EBITDA mid-cycle normalizado ~$80-120M (vs récord ~$140M, avg
histórico ~$90M). **Drivers comunes (correlación de cartera):** capex WFE/semis ligado a IA; mismo motor que UCTT,
MKSI, equipos de semis → exposición REDUNDANTE si la cartera ya los tiene.

**Convicción: 0,35** (baja). A favor: funding y caída bien medidos, datos frescos. En contra: la tesis depende de
un supuesto estructural no probado; el retorno no llega al hurdle con normalización honesta; proveedor de 2º nivel.

---

# D. LISTA CERRADA — integración + P0.3/P1.1/P1.2 + finos + gate (lo PRINCIPAL a auditar ahora)

> Commits `7ff1b12..2ffeb34` (7), rama `destete-v2-fase3`, **1516 tests verdes**. Construida con el criterio del
> operador: **se construyó TODA la lista fusionada de las dos re-auditorías ANTES de correr o re-auditar** (no
> auditar un blanco móvil). Esto es lo que pedimos revisar: ¿la IMPLEMENTACIÓN es correcta? ¿hay bugs? NO features
> nuevas, NO más agentes/scores/capas de IA (directiva explícita del operador: nada de sobreingeniería; el PM es
> quien juzga el futuro, el determinismo solo aporta hechos reales + límites duros).

## D.1 Integración orquestador ↔ dos-turnos + memo hasta el PM  (`7ff1b12`, `7eb4d03`)
- `backend/agentes/orquestador.py`: el camino FULL ahora llama `analista.analizar_profundo(...)` (dos turnos), no
  el single-call viejo. El delta-deep (`actualizar`) quedó como estaba (a revisar aparte).
- El **memo** viaja: `Dossier.memo` (campo pydantic) → `CacheDossiers` lo persiste en JSON (round-trip) → el PM lo
  lee con la tool `leer_memo` (`backend/agentes/pm.py::_handler_leer_memo`), TANTO por el comité (`DecisionOrq.dossier`)
  COMO por el solo-PM (`runner_semanal.py`, que arma los dossiers desde `cache.todos()`).
- **A revisar:** ¿el memo llega íntegro al PM en los dos caminos? ¿`leer_memo` se habilita solo si hay memo?

## D.2 P0.3 — extracción incompleta → ficha NO comprable  (`bc196ff`)
- `ResultadoAnalista.memo_incompleto` (Turno 1 truncado o sin sección COMPROMISOS) se propaga a
  `Dossier.memo_incompleto` → `ficha.py::backfill_desde_dossier` marca `Ficha.extraccion_incompleta` y la mete en el
  carril `datos_conflicted` → la ficha **nace EN_REVISION** (no VIGENTE); el packet la marca "EXTRACCIÓN INCOMPLETA";
  el candado (doc 85) la excluye de comprable. Antes una extracción truncada salía con valuación "limpia".
- **A revisar:** ¿el flag se propaga sin agujeros? ¿`datos_conflicted` es la vía correcta (no inventé un gate nuevo)?

## D.3 P1.1 — reconciliación de deuda ESTRUCTURADA  (`4f7d991`)
- Antes se decidía "¿la deuda LP es un tag noncurrent (sumo la corriente) o un total (ya la incluye)?" **parseando
  el string del `note`** (`"tag=LongTermDebtNoncurrent" in note`). Frágil. Ahora `DataPoint.xbrl_tag` lleva el tag
  estructurado; `data_pack.py::fuente_valuacion` decide con el set `_DEUDA_LP_NONCURRENT`. `LongTermDebtAndCapitalLease...`
  queda como TOTAL (correcto); `ShortTermBorrowings` ya está en la deuda corriente.
- **A revisar:** ¿la taxonomía de tags noncurrent vs total es correcta? ¿se rompe el EV de algún caso (MKSI/VST/WOLF)?

## D.4 P1.2 — chequeo LITERAL de citas en el Verificador  (`3573178`)
- Las citas NATIVAS de web_search (url+cited_text, capturadas en `base.investigar`) viajan en `ResultadoAnalista.citas`
  → orquestador → `verificador.verificar(citas_nativas=...)`. `cita_es_literal()` compara el `cited_text` de cada
  claim (normalizado) contra las citas nativas por substring en cualquier dirección (tolera recorte/extensión, NO
  reordenar palabras). Un claim CENTRAL con cita no literal → REVIEW; no-central → NOTA. **Fail-open** si no hay
  citas nativas (delta sin web/legacy) o el fragmento es < 25 chars. Un match XBRL (verificación más fuerte) lo exime.
- Motivación: el caso ICHR tenía URLs fabricadas (FAIL→REVIEW tras el fix del extractor); esto lo caza de raíz.
- **A revisar:** ¿el criterio de match (substring bidireccional) es demasiado laxo o demasiado estricto? ¿el umbral
  de 25 chars y el fail-open son razonables? ¿algún falso positivo que degrade un dossier bueno?

## D.5 Finos  (`56d3a13`)
- **Sonnet en la extracción (Turno 2):** `agentico()` acepta override de `model` por llamada; `EXTRACCION_MODEL =
  "claude-sonnet-5-5"` (el Turno 1 PENSAR sigue en Opus). El Turno 2 es un transform mecánico del memo → ~½ costo.
  **A revisar:** ¿la extracción con Sonnet pierde fidelidad respecto a Opus? (es la pregunta de calidad/costo clave).
- **Proxy "último filing" ESTRUCTURAL:** `data_pack.py::ultimo_filing_periodico()` mira el `document_type` del filing
  (10-Q/10-K/20-F...), no `"xbrl" in source.name`. Excluye 8-K/eventos y series derivadas. Reemplaza el string-match
  en orquestador e ingestar.
- **Unidad de dilución:** `description` explícita en el schema de extracción (FRACCIÓN, 0.35 = 35%).
- **Falsador calibrado:** nudge en `analista_metodo.md` para anclar el umbral a la trayectoria de los escenarios.

## D.6 Gate ($0) — export + falsador compuesto + tests negativos  (`2ffeb34`)
- `ops/exportar_dossier.py`: vuelca un dossier cacheado (+ memo + veredicto) a JSON re-ingestable (contraparte de
  `ingestar_dossier`). Para mandar a IAs / re-procesar tras cambios de schema / snapshot.
- **Falsador compuesto / "2-falsador"** (`verificador.py`): un falsador marcado **DURO** tiene consecuencia operativa
  (puede auto-disparar RECORTE/SALIDA), así que solo vale si se reduce a un triple único métrica+operador+umbral. Una
  condición compuesta/cualitativa (going concern, "A y además B") marcada DURO por inferencia → **REVIEW + se degrada
  a BLANDO** (no auto-ejecuta). Tests: DURO-incompleto→review, DURO-completo→pass, BLANDO-compuesto→intacto.
- **Deliberadamente NO construido** (el doc 100 §8 avisa: no construir ② verificación económica ANTES de medir con la
  corrida real — sería over-engineering): campos de juicio nullables, el gate EXPERIMENTAL de fidelidad (memos
  congelados, 8 arquetipos, cuenta DECISIONES cambiadas), y la prueba turnkey. Esos dependen del comportamiento REAL
  de Opus y quedan para después de la corrida (gated por crédito+host).

## D.7 Preguntas transversales
1. ¿Hay algún bug de corrección en D.1–D.6 (no de diseño)?
2. ¿Algún cambio introduce una regresión silenciosa en un consumidor río abajo (ficha/packet/PM/ledger)?
3. ¿Los gates nuevos (P0.3, P1.2, falsador-DURO) son demasiado agresivos (degradan dossiers buenos) o demasiado
   laxos (dejan pasar los casos que motivaron el fix)?
4. ¿Coincidís en diferir lo experimental (nullables + gate de fidelidad + turnkey) hasta DESPUÉS de la corrida real,
   o hay algo de eso que convenga construir ya?

---

# E. RE-AUDITORÍA DE LA LISTA CERRADA — resultado (2026-12-16)

> Ejecutada con DOS auditores independientes (uno convergente, uno adversarial) sobre `7ff1b12..2ffeb34`, LEYENDO
> el código real + trazando los flujos río abajo, más una verificación propia contra la taxonomía US-GAAP.
> **5 bugs encontrados y corregidos** (commit `8f6a504`, +4 tests de regresión, suite **1520 verde**).

| # | Sev | Quién lo cazó | Qué | Fix |
|---|-----|---------------|-----|-----|
| BUG-1 | ALTO | **ninguno de los 2 agentes** (verificación propia) | `LongTermDebtAndCapitalLeaseObligations` es NO-corriente, estaba clasificado como total → EV sub-contaba la deuda corriente | tag movido a `_DEUDA_LP_NONCURRENT` |
| BUG-2 | ALTO | IA1 **+** IA2 (convergente) | el falsador DURO compuesto escribía "se degrada a BLANDO" pero NO mutaba `fals.tipo` → viajaba DURO a la ficha, despertaba al PM tier-B | `fals.tipo = "BLANDO"` real |
| BUG-3 | MEDIO | IA1 **+** IA2 (convergente) | `_norm_cita` no normalizaba números → Sonnet reformatea `$676 million`→`$676M` → claim central válido a REVIEW; + laxitud (cita nativa corta) | normalización numérica + umbral en la cita nativa |
| BUG-4 | ALTO (consistencia) | IA1 | `drenar_cola` (camino autónomo) seguía en el single-call viejo → fichas de discovery/inbox sin memo ni los 3 fixes | migrado a `analizar_profundo` + citas_nativas + proxy estructural |
| BUG-5 | MEDIO | IA1 | `exportar_dossier` emitía un wrapper que `ingestar_dossier` no sabía leer | `ingestar` desenvuelve el wrapper |

**Hallazgo meta:** ambos auditores dieron **D.3 (deuda) por LIMPIO** confiando en el comentario del propio código
("`...AndCapitalLeaseObligations` es un TOTAL"). Era falso. Lo cazó la verificación independiente contra la taxonomía
FASB (existe un elemento aparte `...IncludingCurrentMaturities` para la variante con corriente → la base es no-corriente).
Lección: no auditar el código contra su propia documentación; contrastar los supuestos de dominio contra la fuente externa.

**No accionados (a propósito):** (a) IA2 marcó que el criterio "verificable por máquina" difiere entre el Verificador
(triple métrica+operador+umbral) y `falsadores.es_verificable` (exige tag XBRL) — alinearlos endurecería MÁS falsadores
a REVIEW, contra la directiva "el PM juzga el futuro, el determinismo solo hechos+límites"; se deja documentado, sin
cambiar comportamiento. (b) código muerto defensivo (B-1 de IA1): inocuo.

**Estado:** el código de la lista cerrada queda **LISTO PARA LOCK**. Lo único pendiente es EMPÍRICO y gated por
crédito+host: la corrida limpia ICHR/MKSI (por GOTEO) + la re-decisión del PM (doc 100 §8).
