# Doc 100 — Plan de correcciones post-auditoría (ICHR / MKSI)

> Fecha: 2026-12-15. Origen: dos auditorías independientes del export `data/exports/analisis_ichr_mksi.md`
> (ciclo PM 2026-12-14). **Convergen casi perfectamente** → alta confianza en los hallazgos.
> Export auditado + ambas auditorías: en el historial de la consola / este doc es el resumen accionable.

## 0. Veredicto convergente

BORJA **construye tesis mejor de lo que las demuestra económicamente** → *riesgo de racionalización*
(primero la opinión, después números compatibles). El Verificador comprueba cifras, **no** el razonamiento
económico, así que da PASS a conclusiones mal fundadas construidas con datos verdaderos. El fix NO es
arquitectura ni más agentes: es **supuestos mejor fundados, reproducibles y cuestionables** + **integridad de
datos**. Ambas IAs: mantener la autonomía del PM; nada de score determinista ni clasificador de ciclo.

**Decisión de inversión (resultado, no pre-juicio):** con datos corregidos la balanza se mueve hacia MKSI;
**ninguno supera el hurdle 15%** con supuestos defendibles; la "zona compra / 7.7%" de ICHR se apoya en un
bull por encima de cualquier EBITDA de su historia. → Tras corregir, **RE-CORRER el PM** y dejar que decidan
los números corregidos (probable: justificar/recortar ICHR, publicar gatillo MKSI ~$135-150, más caja).

## 1. Los 4 críticos (ambas auditorías coinciden)

1. **ICHR funding falso** — "autofinanciado, no necesita capital externo" / bear "no quema". Realidad: FCF 9M
   **−$73M**, OCF Q3 **−$28.8M**, emisión ATM **$195M** en Q2 (sin ella la caja sería ~$18M, no $213M). El
   dato estaba en el mismo 8-K que citó el Analista (estado de flujo de efectivo). *Confirmado por mí.*
2. **"Mid-cycle" ICHR por encima del pico** — $1.8B ventas / ~18% GM vs récord 2022 ($1.28B / 17%). Es el
   BULL con nombre de normalizado.
3. **Narrativa vencida ICHR** — "rally 435% / ya priceado" describe la acción cerca del máximo; hoy **−77%**
   desde $113.58. La red flag `post_rally` está invertida (hoy es "momentum negativo + sector en corrección").
4. **Falsador del PM invertido** — "GM supera 16% con ventas ≥$300M" es una condición de CONFIRMACIÓN (la guía
   Q4 casi la cumple), no un falsador. "Qué me haría vender" vacío en una posición de 7.7%.

## 2. Plan por capa y prioridad

### ① Reglas DETERMINISTAS (Verificador factual, pre-PM) — P0, código
Integridad de datos (NO límites al juicio del PM). Habrían cazado medio audit:
- [~] Número `confirmed_by_filing` debe coincidir con el filing citado (±2%). *(caza caja MKSI $511 vs $676)* —
      **PARCIAL (re-auditoría IA1):** el contraste ±2% vs XBRL ya existía (`contrastar_numero`: contradice central
      → FAIL) y **2026-12-15** se agregó integridad del *label* (un `confirmed_by_filing` que no matchea el XBRL ni
      cita primaria → confirmación no verificable, central→REVIEW). PERO esto verifica PROCEDENCIA, no el CONTENIDO:
      si NO hay dato XBRL contrastable, un número falso con cita primaria real todavía pasa. La verificación de que
      el filing DICE el número va en ② (económica/LLM). ⚠️ `contrastar_numero` acepta match de magnitud con signo
      opuesto (convención de pérdida) → un FCF +$73M y −$73M coinciden; la capa semántica que distingue
      pérdida/ganancia aún no está conectada (delicado para ICHR). Ver ②.
- [x] Vigencia: rechazar fuente si existe un filing más nuevo del mismo tipo. *(10-Q viejo de MKSI)* — **ya
      cubierto**: regla 1d del Verificador (claim financiero central con `source_date` < último filing → REVIEW)
      + `fuente_consistencia` #3 (XBRL > 400d) y #5 (8-K material posterior al XBRL → CONFLICTED).
- [~] Consistencia interna: EV = mcap+deuda−caja · un solo valor bear · un solo leverage · banda vs ponderado.
      **2026-12-15 (parcial):** `consistencia_escenarios` en `verificador.py` — un solo valor por escenario
      (sin duplicados) + banda monótona por EV implícito (bull ≥ base ≥ bear) → REVIEW. **Falta:** la identidad
      EV = mcap+deuda−caja y el "un solo leverage" no tienen campos estructurados en el Dossier (van en ② LLM).
- [ ] Múltiplos sobre **TTM/NTM**, no FY rancio. *(infla MKSI 3.5x→4.3x)* — **diferido**: capa de datos
      (`fuente_valuacion` usa revenue FY); necesita revenue TTM en el pack. Commit de data-sourcing aparte.
- [ ] Campo obligatorio de frescura: máx 52-sem + caída desde máximo; invalidar narrativa si precio movió >30%.
      **diferido**: `PriceSnapshot` no expone el máximo-52-sem; necesita una fuente de mercado nueva (frágil en
      extranjeras). Commit de data-sourcing aparte; la parte "invalidar narrativa" (texto) va en ② LLM.

### ② Dimensión ECONÓMICA de verificación (LLM) — P0/P1
Lo que el determinista no puede. Acá va el chequeo LLM / Bear-que-ataca-números (hoy `consistencia_fn` NO
cableado):
- [ ] Funding por flujo de caja: "op income + caja > deuda" ≠ autofinanciado → exigir FCF, working capital,
      emisiones, vencimientos, liquidez disponible.
- [ ] Coherencia escenario numérico ↔ cualitativo (el bear numérico debe reflejar el bear narrativo).
- [ ] "mid-cycle" no por encima del récord sin marcarlo como tesis.
Resultado esperado: ambas fichas → **REVIEW**, no PASS.

### ③ Prompt del ANALISTA — P1 (IA1 §11, 9 puntos + extras IA2)
Economía/quién captura valor · **reinversión y ROIC incremental** (hueco transversal) · calidad financiera
reconciliada (FCF vs earnings) · normalización honesta (mid-cycle vs promedio vs récord) · puente reproducible
drivers→EBITDA→FCF→valor/acción · escenarios calibrados **por empresa** (probs/múltiplos justificados, EBITDA
en millones sin redondeo) · evidencia contraria activa · comparabilidad sectorial (justificar divergencia de
ciclo) · incertidumbre explícita (no COMPLETE por llenar campos) · + comparables (UCTT / Advanced Energy /
Element Solutions) · macro · insiders/short-interest · relación cruzada entre nombres de la misma cadena.

### ④ MÉTODO — P1/P2
Ancla mid-cycle siempre junto a promedio + récord del último ciclo · contexto sectorial común (Macro) +
divergencia justificada · denominador de múltiplos estandarizado (TTM/NTM) · horizonte común entre fichas.

### ⑤ Plantilla del PM — P1
Falsador en **negativo** (métrica/umbral/fecha) + checkpoints trimestrales + dimensión de caja · **"qué me
haría vender" obligatorio** · precio gatillo + retorno esperado del descartado · coherencia clasificación↔tamaño
· fijar UN múltiplo · precio de compra/fecha/P&L visibles · regla de tamaño visible.

**2026-12-15 — HECHO (prompt, `prompts/pm_v1.md`; el `PROMPT_VERSION` se auto-bumpea por hash):** falsador en
NEGATIVO con métrica/umbral/fecha + ejemplo del falsador invertido del audit ("GM supera 16%" = confirmación,
no falsador) + checkpoints trimestrales + dimensión de caja · `que_me_haria_vender` OBLIGATORIO y concreto ·
precio gatillo + retorno esperado del nombre descartado (§6) · coherencia clasificación↔tamaño (§7.4) · fijar
UN múltiplo con base TTM/NTM, el mismo en bull/base/bear (§9). Regla de tamaño visible ya estaba en
`por_que_ese_tamano`. **DIFERIDO (cambio de packet, no de prompt):** precio de compra/fecha/P&L visibles —
`packet_pm` hoy muestra retorno esperado/zona/bear/falsador/edad de tesis por tenencia, pero NO el precio de
entrada ni el P&L; sumarlos es un cambio de `packet_pm`/ledger aparte (no pedírselo al PM si no lo tiene).

### ⑥ IPS — a DISCUTIR (sensible, roza "el PM juzga")
Hurdle ajustado por riesgo (más retorno a flujo-negativo / alta concentración / balance débil). **Dejar como
contexto/input del PM, NO gate duro.** Charla aparte antes de tocar.

## 3. Secuencia

1. **Experimento CERO-CÓDIGO:** rehacer ICHR + MKSI con la disciplina ③ (goteo flat), re-ingestar, comparar
   contra los números corregidos de las auditorías. Mide si mejores instrucciones solas arreglan
   funding/calibración/puente — ANTES de bakear el prompt o codear.
2. **Reglas deterministas (①)** — protegen las próximas fichas.
3. **Plantilla PM (⑤).**
4. **Verificación económica (②) + Método (④).**
5. **Hurdle (⑥)** — charla aparte.

## 4. Correcciones de ficha (estos 2 nombres, antes de re-correr el PM)

**ICHR:** reescribir funding con flujo real + emisión $195M · reemplazar "mid-cycle" $1.8B por ancla histórica
(y pasar ese nivel al bull) · eliminar 435%/`post_rally`, reescribir variante contra el consenso actual ·
escenarios en millones, bear anclado a 2024-25 (~$50M EBITDA), un solo valor bear · falsador en negativo +
checkpoints + caja · revisar tamaño 7.7% con escenarios corregidos.
**MKSI:** corregir caja ($676M)/deuda (~$3.85B)/leverage (2.4x) con el 8-K Q3 · convertible = riesgo de
**refinanciación**, no dilución (capped call a $237.42 → dilución ~0% a $199) · incorporar Investor Day 14-dic ·
publicar gatillo ~$135-150 · agregar Ophir ($650M), China, segmentos (55% no-ciclo-equipos).

## 5. Caveat de alcance (ambas auditorías)

Dos dossiers NO alcanzan para probar un defecto generalizado ni para concluir si el comité le gana a Opus-solo.
Pero son excelentes casos de prueba. **Priorizar estas correcciones antes de sumar features.**

## 6. Errores propios (goteo flat) vs comité

MÍOS (goteo MKSI): override deuda/caja impreciso, convertible mal (dilución ~10%), omisión de Ophir, bull
conservador, probabilidades de plantilla. Del **comité/prompt Analista** (ICHR): funding, mid-cycle, narrativa,
bear benigno. Del **Auditor/PM**: falsador invertido.

## 7. Re-auditoría IA1 (2026-12-15) — sobre el código de ①/⑤

IA1 re-auditó el código (estática, vía GitHub; no corrió la suite ni los modelos). Dictamen: dirección correcta,
calidad de implementación requiere ajustes, hallazgos críticos resueltos PARCIALMENTE, validación de resultados
PENDIENTE. Hallazgos y acción tomada:

**CORREGIDO (commit de re-auditoría):**
- **P0.1 — contradicción de unidades en el prompt del Analista** (peligroso): "(c) EBITDA en MILLONES" chocaba con
  "ESCALA: en DÓLARES ABSOLUTOS" del mismo prompt → el Analista podía emitir `200` por $200M en un campo estructurado
  y valuar sobre $200. Reescrito: la precisión (no redondear a $0,1B) es para la NARRATIVA; los campos estructurados
  SIEMPRE en dólares absolutos.
- **Hallazgo 5 — contradicción de `COMPLETE`**: una línea exigía el PUENTE reproducible, otra decía "COMPLETE si
  llenaste los campos". Unificado: COMPLETE exige derivación AUDITABLE de la métrica obligatoria.
- **3.1 — mid-cycle categórico** (sesgo anti-crecimiento estructural): "por encima del récord = BULL, punto" se
  ablandó a "no está prohibido, pero hay que GANARLO con evidencia de cambio estructural; si no, es expansión no
  demostrada". Alinea con la tesis power-law (no castigar transformaciones estructurales).
- **3.2 — un solo múltiplo (sobre-restricción mía en ⑤)**: se cambió a "la DEFINICIÓN del múltiplo es constante
  (misma métrica/base TTM-NTM, no mezclar EV/EBITDA con P/E); el VALOR puede diferir por escenario con razón
  económica". Lo que mató al audit fue cambiar el denominador, no aplicar primas de calidad.
- **P0.4 — versionado del prompt del Analista**: era una cadena fija (`analista_v1_sector`) → los cambios de rigor
  financiero NO bumpeaban la versión. Ahora es por HASH (`analista_v1_sector-<hash8>`, como el PM) + helper
  `es_marco_sectorial` (chequeo por PREFIJO) para no romper la detección de dossiers legacy.
- **P0.2 — overrides**: (a) el auto-retiro era SOLO por frescura → un `long_term_debt` automático más fresco pero
  de otra definición (no-corriente $2.38B) retiraría el override de deuda TOTAL ($3.85B) y subestimaría el EV. Ahora
  el retiro exige EQUIVALENCIA económica (±10%); si difiere, se MANTIENE + flag CONFLICTED. (b) Se agregó el override
  de CAJA de MKSI ($676M sobre `cash`, que fluye a `liquidez`→EV) — la nota lo mencionaba pero no lo corregía.
- **P0.3 — doc**: el claim de `confirmed_by_filing` se bajó a PARCIAL (ver ① arriba).

**PENDIENTE (trabajo mayor, no en este commit):**
- **② verificación económica (LLM)** — el hueco central: el Verificador no ataca el razonamiento. Acá va: funding
  por flujo, coherencia escenario numérico↔cualitativo, el filing DICE el número (contenido, no solo procedencia),
  la convención de signo del contraste (FCF +/−), y la derivación auditable del `underwriting`.
- **Hallazgo 4 — coherencia por acción (no solo EV)**: `consistencia_escenarios` ordena por EV implícito; debería
  usar el EQUITY BRIDGE existente (deuda/acciones/dilución por escenario) para ordenar por VALOR POR ACCIÓN (un bull
  con más dilución puede valer menos por acción que el base). Marcar para revisión, no auto-descartar.
- **Sección 6 — suficiencia + persistencia del PM**: `que_me_haria_vender` admite string vacío (agregar chequeo de
  suficiencia, NO restricción de sizing); las alternativas descartadas (precio gatillo + retorno) no se persisten
  estructuradas (hoy solo en `razon_timing`). Schema.
- **Deuda corriente/no-corriente/total separadas** (arreglo de fondo de P0.2a): el EV debería usar deuda TOTAL
  conciliada, no `long_term_debt` como proxy.
- **La PRUEBA que falta**: rehacer ICHR + MKSI con full deep (metodología corregida) → auditar los dossiers nuevos →
  re-correr el PM, SIN usar las conclusiones del §2 de este doc como instrucción (no contaminar el experimento).
  Necesita presupuesto LLM + host (la consola está sandboxeada).

## 8. Re-auditoría IA2 (2026-12-15) — sobre `9cfb903` (antes de los fixes de IA1)

IA2 corrió la suite + probó los casos REALES de MKSI/ICHR contra el Verificador nuevo. Tesis central (correcta):
**R1 y R3 no habrían cazado ninguno de los dos casos reales** — R1 es trazabilidad (la caja la arregla el
override, no la regla); R3 no marca el bear benigno de ICHR (banda monótona, nombres fijos bull/base/bear). Varios
de sus puntos ya estaban resueltos en `ac2a5ed` (P0.1 unidades, override de caja), que IA2 no vio. Entregó un test
de regresión con datos reales (`tests/test_regresion_auditoria_100.py`).

**CORREGIDO (commits `2c9b8e2` + el de Tanda 1):**
- **B — EV sin deuda corriente** (sistémico): EV usaba solo deuda LP → subestimaba el EV de cualquier nombre con
  convertibles/cuotas en corto. Nuevo tag `debt_current` en `fuente_xbrl` + EV = mcap + deuda TOTAL − liquidez.
- **C — overrides/stale se auto-confirmaban**: el Verificador usaba un OVERRIDE MANUAL (circular) o un dato
  ANTERIOR al último filing (la caja $511M del Q1 "confirmaba" el claim $511M) como referencia de contraste. Ahora
  un match contra una referencia override o stale NO confirma (la contradicción sí se conserva).
- **G — "un múltiplo" mal ubicado**: era instrucción del PM, siendo que los múltiplos de escenario los pone el
  Analista (y el 4,3x vino del denominador TTM, no de cambiar entre escenarios; el packet no trae ventas TTM).
  SACADA del prompt del PM; el rigor de múltiplos/base vive en el prompt del Analista.
- **F — "precio gatillo" hueco**: la ficha ya tiene `gatillo_compra` y el packet lo muestra; `emitir_decision` no
  tiene dónde guardarlo. El prompt del PM ahora APUNTA al gatillo determinista del packet en vez de pedir inventarlo.
- **D — suficiencia de `que_me_haria_vender`**: el campo es str y "—"/vacío pasaban. El gate ahora MARCA (alerta al
  Auditor, NO bloquea) una compra/aumento sin plan de salida concreto.
- Menor: ejemplo de falsador genérico (no las cifras literales de ICHR).

**PENDIENTE (confirma el orden ya planeado):**
- **② verificación económica (LLM)** — el filo que R1/R3 no tienen: bear-benigno (vs peores años reales), funding
  por flujo, coherencia prosa↔claim↔tabla, y que el filing DIGA el número (contenido, no solo procedencia). Core.
- **E — falsador estructurado del PM** (`emitir_decision` solo tiene afirmación/fecha/qué-lo-mataría): sin
  métrica/umbral/dirección no se puede chequear por máquina que esté en negativo. Va con ②.
- **Split deuda corriente/no-corriente/total** como arreglo de fondo (B es la mitigación en el EV).
- **Relabelar `verification` de un override** (no `confirmed_by_filing` si es suma/conversión) — C ya evita que
  auto-confirme, el label es secundario.
### La prueba real (turnkey) — el gate que decide si ② hace falta

Ambas auditorías coinciden: **antes de construir ② (más verificación), medir si el prompt corregido ya produce
dossiers honestos.** Construir ② antes sería corregir con restricciones un problema de calidad de análisis
(over-engineering). Por eso el próximo paso NO es código: es esta corrida (gasta LLM + host).

**Pre-paso (deep FULL, no delta):** el caché haría delta-deep y arrastraría la tesis vieja con menos búsquedas
(IA1 P0.4). Limpiar las dos entradas para forzar análisis fresco con la metodología corregida:
```
.venv/bin/python -c "import json,pathlib; p=pathlib.Path('data/cache_dossiers_v2.json'); d=json.loads(p.read_text()); [d.pop(k,None) for k in ('ICHR','MKSI')]; p.write_text(json.dumps(d,ensure_ascii=False))"
```
**Correr el deep + re-PM:**
```
.venv/bin/python -m ops.correr_semana_v2 ICHR MKSI
```
**Checklist objetivo (comparar el dossier nuevo contra los números corregidos de la auditoría — NO contra la
decisión del §2, para no contaminar):**
- [ ] ICHR funding: FCF 9M **−$73M**, OCF Q3 **−$28.8M**, emisión ATM **$195M** reconocidos → NO "autofinanciado".
- [ ] ICHR normalización: el "mid-cycle" se muestra al lado del promedio y el récord 2022 ($1.28B/17%); si usa
      >récord, lo justifica como expansión estructural o lo llama bull.
- [ ] ICHR bear anclado a los años malos reales (2024-25, ~$50M EBITDA), un solo valor, EBITDA en millones.
- [ ] ICHR narrativa: sin "rally 435% ya priceado"; refleja −77% desde el máximo.
- [ ] MKSI: caja $676M, deuda total ~$3.85B / neta ~$3.17B / leverage 2.4x; convertible = refi (no dilución).
- [ ] Múltiplos sobre TTM/NTM, P/E + EV/EBITDA (no solo EV/ventas).
- [ ] Falsador del PM en NEGATIVO + `que_me_haria_vender` no vacío.
- [ ] El PM re-decide con los datos corregidos (el resultado es LIBRE — puede seguir siendo comprar ICHR; lo que
      se mide es si llega con fundamento sólido e independiente).

Si el dossier nuevo cumple el checklist → el prompt bastó, ② no hace falta (o es menor). Si falla en funding/
bear/coherencia pese al prompt → ahí sí se justifica ② (verificación económica LLM). **La corrida decide.**
