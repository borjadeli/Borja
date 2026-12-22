# BORJA · Anexo de auditoría — paquete mecánico de la tanda 3

22 de diciembre de 2026 · rama `fix/tanda3-mecanicos` (`ef52a8f` + correcciones de la revisión de código) · ADVISORY

Origen: devoluciones IA1 e IA2 de la tanda 3 (`devolucion_tanda3_ia1_2026-12-22.md`, `devolucion_tanda3_ia2_2026-12-22.md`).
Criterio: **reglas económicas generales con tests**, no un parche por caso. No toca el prompt del PM ni los hurdles
(decisión del 21-12 intacta). Suite: 1745 tests verdes (35 nuevos en `tests/test_tanda3_reglas.py`).

## Resultado medido (antes de desplegar)

Rehice en seco las 33 fichas desde el mismo dossier, con el código viejo y con el nuevo **al mismo tiempo** (mismo
precio). Nada se escribió.

| | Código viejo | Código nuevo |
|---|---|---|
| COMPRA | 2 (CSU.TO, ICHR) | 2 (las mismas) |
| MANTENER | 5 | 7 |
| RECORTE | 26 | 24 |
| EN_REVISION | 0 | 2 (NRG, AG1.DE) |

(Después de la revisión de código. IREN cruzó a COMPRA, 20,3%, en la última medición por PRECIO: con los mismos valores
de puente el código viejo da lo mismo a ese precio.)

- **Por dividendos:** 0522.HK RECORTE 6,9% → MANTENER 9,7% · 3445.T RECORTE 7,2% → MANTENER 8,4% · EXE 5,0% → 7,4%.
  Con precio fijo, el código de la ficha cambia solo 7 fichas y todas por dividendos.
- **EN_REVISION por reglas nuevas:** NRG (bear ×3,7 entre puente y memo) y AG1.DE (bloqueo manual del operador, que
  antes el rehacer perdía).
- **Ninguna compra nueva.** Los arreglos mecánicos no explican que el PM no compre: eso es la pregunta siguiente
  (escenarios sistemáticamente conservadores / alpha futuro, caso SHMD).

## Cambios, uno por uno

### 1. Dividendos cobrados = retorno del accionista (IA1+IA2, P0.2)
- **Antes:** `distributions` (dividendos + recompras) se restaba del equity y nunca se acreditaba.
- **Regla:** `valor_accion` = valor de la acción a T + dividendos cobrados por acción (`Puente.dividendos_accion`).
  `EscenarioF.dividends` nuevo (el Analista lo separa). Legacy sin recompra modelada (`buyback_shares` = 0) → toda la
  distribución se acredita; legacy con recompra → 0 (conservador). Tope a `distributions`. Por acción sobre el MAYOR
  conteo entre hoy y T. Sin reinversión (conservador). El tope del memo compara el puente **sin** dividendos (el memo
  los excluye).
- **Pregunta:** ¿acreditar toda la distribución cuando el Analista puso recompras en `distributions` sin `buyback_shares`
  (CIEN $900M) es correcto? Lo tomamos como "efectivo devuelto al accionista" (una recompra a valor justo ≈ dividendo).
- **Mirar en corridas:** fichas pagadoras con `dividendos_accion`; que el Analista emita `dividends` en los deeps nuevos.

### 2. Caja disponible ≠ reclasificación (IA2, P0.1)
- **Antes:** `caja_adicional` sumaba a `caja` (AG1.DE: caja $2.496M con ~$757M de efectivo contable).
- **Regla:** un ajuste que no es efectivo que entró tiene variación de caja CERO; solo baja la deuda neta. Solo una
  emisión posterior al cierre (trae acciones) entra a `caja`. Tipo nuevo `activo_no_operativo` (participaciones,
  inversiones fuera de la métrica). El Verificador le exige respaldo igual que a `caja_adicional`.
- **No resuelto (queda para el re-deep):** si la deuda ABS de AG1.DE debe restarse de la deuda neta es juicio del Analista.
  La separación completa en 5 conceptos que propuso IA2 no se hizo.

### 3. Escenarios inválidos no dan número (IA2)
- **Antes:** un escenario incompleto se descartaba en silencio, se renormalizaban las probabilidades y se usaba el
  horizonte mayor.
- **Regla:** incompleto, horizontes distintos o probabilidades que no suman 1 (±2pp) → sin puente + motivo
  (`validar_escenarios`). Hoy ninguna ficha está afectada.

### 4. Cita a filing (IA2)
- `_cita_es_filing` exige accession number o un documento en EDGAR (`/Archives/edgar/data/<cik>`). "https://www.sec.gov/"
  pelado ya no cuenta. Hoy ninguna ficha cambia.

### 5. Puente ↔ memo (IA1+IA2, caso NRG)
- **Comparabilidad** en TODOS los escenarios (antes solo el base, y exigía ambos > 0): ratio > 3× con ambos ≥ 5% del
  precio, o base/bull ≈ 0 contra un valor material → EN_REVISION. En el bear, un 0 frente a un valor chico es legítimo.
- **Acuerdo de zona → nota, NO bloqueo** (cambiado tras la revisión de código). La primera versión mandaba a EN_REVISION
  si la zona cambiaba según la lectura. Se sacó: (a) la lectura conservadora toma el MENOR valor por escenario, nunca es
  más optimista que el puente ni que el memo, así que no puede empujar una compra equivocada; (b) dependía del precio
  del día (CENX entraba y salía); (c) el poller manda toda no-tenencia EN_REVISION a re-deep (contra la directiva del
  22-12). Ahora la nota marca "⚠ la zona CAMBIA según la lectura" y el PM juzga (por ejemplo antes de recortar una tenencia).

### 6. Auditor: demora por orden + las dos rondas + web (IA1+IA2, B7/B5/B3)
- **B7:** `AuditObjecion.ticker`. Una ALTA con ticker demora SOLO esa compra (`tickers_demorados`). Una ALTA sin ticker,
  o con un ticker que no está ni en la decisión ni en la cartera → todas (fail-safe). Una ALTA sobre una tenencia que la
  decisión no toca no demora compras de otros. El 22-12, la ALTA sobre ICHR habría dejado pasar AG1.DE.
- **B5:** `RegistroCartera.auditoria_inicial` / `auditoria_final` / `demoradas`.
- **B3 — corrección de mi informe:** la web del Auditor **funcionaba**. La evidencia (~2.300 tokens de entrada) era un
  artefacto: `llm_calls` no guardaba los tokens leídos de caché (~27K). Problema real: con `web_search_20260209` el
  modelo lanza las búsquedas desde código, de a varias, y `max_uses=5` se agotaba en la 1ª ronda ("Server tool use limit
  exceeded"). Ahora: `max_uses` 12, `llm_calls` guarda los tokens de caché, y una auditoría de compras con 0 búsquedas
  agrega una ALTA sin ticker (auditoría incompleta → demora un ciclo; control de proceso, como el de truncación).
- **Mirar en corridas:** que el Auditor llene `ticker`; `web_searches` > 0; si alguna vez dispara el control de 0
  búsquedas.

### 7. El packet muestra lo que el gate va a bloquear (IA1+IA2, P0.3)
- Una ficha VIGENTE en COMPRA sin `factores_carga` (plantilla vieja: ICHR, MKSI, LMND, BELFB) va a "no comprables" con el
  motivo y una alerta. El PM ya no la elige para que muera en el gate.

### 8. Pack (IA1+IA2, P1/P2)
- **P2 capex:** tag alternativo `PaymentsToAcquireProductiveAssets` (EME: capex $112,8M que el pack no veía). Capex
  ausente o de otro ejercicio → `fcf` MISSING ("NO es igual al flujo operativo"), no FCF = OCF. TGB queda MISSING.
- **P1 deuda rancia:** un componente de deuda >180 días más viejo que el balance de hoy se **reemplaza** solo si hay un
  convertible fresco para el mismo rol (S: deuda $0 → $1.408M). Si no hay reemplazo, **se mantiene y se marca** en la
  nota. Nunca se borra deuda en silencio: la primera versión excluía y bajaba $875M de deuda de EXE (bug mío, cazado
  con datos reales).
- **Efecto colateral:** un pack que cambia cambia el hash del dossier → si el comité semanal re-triagea ese nombre,
  después de 7 días puede pedir un deep nuevo (por goteo, $0 de API).

### 9. Rehacer sin deep conserva los bloqueos del operador
- Medido en seco: el rehacer volvía VIGENTE a AG1.DE (EN_REVISION por decisión del operador). Ahora los motivos
  "operador …" sobreviven.

## Revisión de código independiente (22-12) — 4 hallazgos, los 4 reales y corregidos
1. **Escenarios inválidos congelaban la zona.** `calcular_puente` da None y `recalcular` dejaba el latido viejo (p.ej.
   COMPRA a un precio que ya no existe). Ahora el recálculo diario marca EN_REVISION con el motivo (sin duplicar).
2. **Pista de caja más optimista sin capex.** El FCF pasó a MISSING sin capex, pero la pista seguía diciendo "no quema
   caja" con flujo operativo positivo, y el capex de otro ejercicio se descartaba también para la pista. Ahora: sin capex
   → pista MISSING ("capex DESCONOCIDO"); capex de otro ejercicio → se usa como ESTIMACIÓN marcada (solo para la pista).
3. **Deuda corriente perdida al reemplazar.** Al reemplazar el LP rancio por el convertible, la deuda corriente fresca
   dejaba de sumarse (el tag del convertible no está en la lista de LP no corriente). Corregido.
4. **La regla de zona disparaba re-deeps automáticos.** Ver punto 5: pasó a nota.

## Lo que NO se hizo (decisiones del operador o fuera de alcance)
- Piso de riesgo inactivo (p(bear) ≤ piso nunca restringe) → decisión de política del operador.
- Lectura obligatoria de la llamada de resultados (IA1) → cambio de prompt del Analista, no mecánico.
- P(bear) base calculada, mid-cycle > 50% ⇒ 2 zonas, MOD en carril aparte → diseño, no mecánico.
- Calibración de probabilidades → se mide con la cartera sombra, no se arregla.

## Preguntas para IA1 / IA2
1. ¿La regla de acreditación de dividendos en legacy (punto 1) es económicamente correcta, o debería ser 0 hasta
   re-extraer?
2. ¿Está bien que el acuerdo de zona del tope del memo sea solo nota (punto 5), dado que la lectura conservadora nunca es
   más optimista que ninguna de las dos? ¿Hay un caso de VENTA de una tenencia donde debería bloquear?
3. ¿Falta algún caso en `tickers_demorados` donde una orden demorada debería arrastrar a otra (p.ej. una rotación
   financiada con una venta)?
4. ¿Mantener la deuda rancia sin reemplazo (punto 8) es el criterio correcto, o debería bloquear la ficha hasta verificar?
