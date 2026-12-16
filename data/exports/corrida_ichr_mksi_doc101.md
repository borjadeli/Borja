# Corrida real ICHR / MKSI — validación doc 100 §8 + re-audit doc 101 (2026-12-16)

> Corrida del Analista NUEVO (dos-turnos PENSAR→EXTRAER) + Verificador sobre el **pipeline real de BORJA**, con los
> 5 fixes de la re-auditoría de código (commit `8f6a504`). Objetivo doc 100 §8: comprobar que el análisis corregido
> produce los números corregidos y deja a ICHR **bajo el hurdle** (el dossier VIEJO lo tenía en zona ~7,7%).
> Artefactos crudos para auditar con IAs independientes: `deep_ichr_reaudit.md` (dump completo: memo + claims +
> procedencia + reporte del Verificador + data pack). Costo: ~$0,80/deep (dentro del target $1-2 del operador).

## ICHR — Ichor Holdings (proveedor WFE/semicap, cíclico de bajo margen)

**Veredicto del Verificador: REVIEW** (no comprable). En una corrida previa idéntica dio **FAIL** → ver *no-determinismo* abajo.

**Qué produjo el Analista (memo de alta calidad, convicción 0,35):**
- Normaliza sobre la **serie histórica real del pack** (FY18-25, no "de memoria"): EBITDA proxy mid-cycle ~$96M (récord $121M FY22, peores años $23-24M FY23-24).
- Tres escenarios explícitos (EBITDA FY29 / múltiplo / prob): **Bull** $237,5M×11x, 20%, $75,1 (+164%) · **Base** $145M×9x, 50%, $40,0 (+40%) · **Bear** $25,5M×15x, 30%, $12,8 (−55%).
- **Retorno: valor esperado $38,9 → CAGR 10,9%, por DEBAJO del hurdle 15%.** Clasificación: **watchlist**.
- Diagnóstico central honesto: la caja neta ($94M) viene de **emisión** (ATM $200M a $80,70, ~3x el precio actual), no de flujo (FCF negativo 3 años); el EBITDA run-rate del 3T ya está en el **récord histórico** → el base depende de que el margen de 16% sea estructural, no probado.
- Falsador DURO: ingresos FY2027 < $1.050M (umbral estructurado métrica+operador+umbral → NO se degrada, correcto).

**Veredicto doc 100 §8 — CUMPLE:** el análisis corregido deja a ICHR **bajo el hurdle** (CAGR 10,9% < 15%, watchlist, no comprable). El dossier VIEJO lo tenía en zona de compra ~7,7%. El prompt + dos-turnos bastaron; **no hizo falta ② verificación económica**.

**Motivos del REVIEW (el Verificador funcionó):**
- Dos claims centrales (C6 FCF FY25, C9 margen bruto no-GAAP 16%) se apoyan en **press releases** (EX-99.1 / businesswire = `company_statement`, no cuerpo de filing) → no cuentan como hecho verificado.
- C6 además **stale** (fuente 2026-02-20 < último filing 2026-11-03).
- Los claims numéricos del balance (C1 caja, C2 ventas, C3 op income, C7 shares, C8 equity) **coinciden con XBRL** (contraste numérico OK).

**BUG-1 (deuda) validado en vivo:** ICHR reporta deuda bajo `LongTermDebtNoncurrent` → el EV **suma** la porción corriente: `EV $977,4M = mcap $1.071,9M + deuda $119,1M (LP no-corriente $112,8M + corriente $6,25M) − liquidez $213,5M`. El fix no altera ICHR (ya era correcto) y confirma que no lo rompe.

### Observaciones para la auditoría independiente
1. **No-determinismo entre corridas:** dos deeps idénticos de ICHR dieron **FAIL** y **REVIEW**. Es inherente al Opus+web (distinta ruta de búsqueda / distinto set de claims centrales). Ninguno es comprable, así que la DECISIÓN es estable (no-compra en ambos), pero el veredicto exacto varía. A medir: ¿cuánto varía la decisión final, no solo el veredicto?
2. **Citas nativas vacías → P1.2 inerte esta corrida:** `r.citas = []` pese a 6 web_searches y 38 fuentes — el modelo escribió el memo sin emitir citas inline (`b.citations`), así que el chequeo LITERAL de citas (P1.2 / BUG-3) **fail-opeó para todos los claims**. La línea de defensa real que produjo el REVIEW fue `clase_por_url` + contraste XBRL (no necesitan citas nativas). El chequeo literal es defensa-en-profundidad que queda dormida cuando el modelo no cita inline. **Decisión:** NO forzar citas inline por prompt (riesgo de degradar el memo); registrar que el guard primario es clase_por_url + XBRL.
3. **C10 sin procedencia (serie histórica):** el claim del EBITDA histórico viene del data pack (serie derivada de companyfacts) pero el Analista no le puso URL → el Verificador lo marcó NOTA (no-central). La serie ESTÁ en el pack con procedencia; es cosmético que el claim no la refleje.

---

## MKSI — MKS Instruments (componentes/subsistemas semicap + packaging, mayor margen)

**Veredicto del Verificador: REVIEW** (no comprable). Artefacto crudo: `deep_mksi_reaudit.md`.

**Qué produjo el Analista (memo de alta calidad, convicción 0,35):**
- Tres escenarios (valor/acción, CAGR 3a): **Bull** ~$396 (+24,5%), 25% · **Base** ~$233 (+4,4%), 50% · **Bear** ~$94 (−22,8%, pérdida permanente −54%), 25%.
- **Retorno: valor esperado ~$232 → CAGR 4,2%, por DEBAJO del hurdle (~12% ref).** Clasificación: **watchlist**.
- Honesto sobre la **brecha informativa mayor**: no pudo explicar la caída de −54% desde el máximo ($447,62 → $204,92) mientras la empresa reporta récords → convicción reducida.
- Falsador DURO estructurado: ventas FY2027 < $4,2B (métrica+operador+umbral → no se degrada, correcto).

**Veredicto doc 100 §8 — CUMPLE:** deja a MKSI **bajo el hurdle** (CAGR 4,2%, watchlist, no comprable).

**Doble-conteo de deuda (el bug que motivó el fix del doc 100) — correcto:** `EV $17,03B = mcap $13,86B + deuda $3,85B (override de deuda TOTAL, NO vuelve a sumar los $1,4B corrientes del tag ShortTermBorrowings) − liquidez $0,68B`. El override de deuda total se trata como total (no está en `_DEUDA_LP_NONCURRENT`) → mi BUG-1 no interfiere. Los $1,4B de convertibles en corto están dentro del override.

**Motivos del REVIEW:** claims centrales c3/c4/c6 (figuras de earnings) citan **press releases** (`company_statement`) y c6 stale (2026-02-24 < último filing 2026-11-05). Mismo patrón que ICHR.

---

# VEREDICTO CONJUNTO (doc 100 §8)

**CUMPLE.** El Analista nuevo (dos-turnos) + Verificador, sobre el pipeline real con los fixes de la re-audit, deja a
**ambos** nombres **watchlist, bajo el hurdle, no comprables** (ICHR CAGR 10,9%, MKSI 4,2%; ambos convicción 0,35). Esto
confirma lo que doc 100 §8 quería medir: **el prompt + el dos-turnos bastan; NO hace falta construir ② verificación
económica** (habría sido over-engineering). Los memos son de calidad (normalización sobre serie real, escenarios
explícitos, honestidad sobre brechas de evidencia, falsadores estructurados). El PM, leyendo estos memos, NO compra
ninguno — y el candado (ficha REVIEW/no-VIGENTE) ya los excluye deterministamente.

## Patrón común para la auditoría independiente
1. **No-determinismo del veredicto:** ICHR dio FAIL en una corrida y REVIEW en otra (idénticas). La DECISIÓN (no-compra)
   es estable; el veredicto exacto varía. Medir la varianza de la decisión, no del veredicto.
2. **Earnings-figures citadas al press release:** en AMBOS nombres el Analista tagueó figuras de earnings (margen no-GAAP,
   FCF) con la URL del press release (EX-99/businesswire = `company_statement`) en vez del cuerpo del 10-Q/10-K donde
   también están → el Verificador las degrada a REVIEW. Es conducta del ANALISTA, no bug del Verificador (REVIEW es el
   lado seguro). Un nudge de prompt ("para figuras que están en el 10-Q, citá el cuerpo del filing, no el press release")
   movería estos deeps de REVIEW a PASS — tuning futuro, no urgente.
3. **Citas nativas vacías → P1.2 inerte** (ver detalle en ICHR §obs 2): el guard literal de citas no se ejecutó porque el
   modelo no emitió citas inline; la defensa real fue `clase_por_url` + contraste XBRL.

## Estado para el LOCK
- **Código** (lista cerrada + 5 fixes de la re-audit): LISTO. 1520 tests verdes.
- **Corrida empírica** (doc 100 §8): HECHA y registrada acá — CUMPLE.
- **Pendiente antes del LOCK formal:** sign-off del operador + revisión de estos 3 patrones por las IAs independientes.

