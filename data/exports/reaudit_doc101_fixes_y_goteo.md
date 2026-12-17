# Re-auditoría doc 101 — fixes de IA1/IA2 + self-review + validación por goteo (2026-12-16)

> Para auditar con IAs independientes. Recorre los **12 fixes** aplicados tras las re-auditorías de IA1 e IA2,
> el **self-review** (code-review del propio diff antes de mandarlo), y la **validación por goteo** (yo = Turno 1/2
> a $0; BORJA = pack + Verificador + ficha con el código nuevo) sobre ICHR, MKSI y SHMD.
>
> **Rango de código:** `64375b0..HEAD` (el `64375b0` es lo que IA1/IA2 auditaron). Archivos: `backend/agentes/`
> {analista, verificador, ficha, data_pack, schemas}.py + ops/{drenar_cola, ingestar_dossier}.py. **Suite: 1529 verde.**
> **No se rediseñó nada** (premisa Analista = dos turnos CERRADA); todos los cambios son puntuales/aditivos.

## A. Los 12 fixes (recorrido)

### De la convergencia IA1+IA2+operador
1. **FY no es "dato viejo"** (`3b0b2f6`, `verificador.py`). Un flujo de año fiscal CERRADO (`periodo="FY"`) que
   matchea XBRL ya NO se anula como stale por venir del 10-K (meses antes del último 10-Q). Triple convergencia
   (IA1 §5.1, IA2 §1, operador). Protección de saldos "instant" (caja MKSI) intacta. +3 tests.

### De IA1
2. **Persistir el memo aunque falle la extracción** (`e689823`, `analista.py`). `_persistir_memo_turno1` escribe el
   memo a disco apenas sale del Turno 1 (best-effort, gitignored) → el deep pagado no se pierde si el Turno 2 falla.
3. **Dilución desconocida ≠ cero** (`ec99d97`, `ficha.py`). `dilucion_esperada_pct=None` + dilución material
   (instrumentos dilutivos o emisión) → ficha `datos_conflicted` (no una valuación por acción optimista con 0%).
   Era "el único problema de diseño de extracción materialmente abierto" (IA1 §6.3). +2 tests.
4. **Persistir TODOS los falsadores** (`7f8627f`, schema+extracción+ficha). `Dossier.falsadores_secundarios`; cada
   uno con `clase` (mecanico=DURO+triple / revision) + `principal`. Antes se perdían los secundarios. +1 test.
5. **Cita literal por par URL+fragmento** (`e689823`, `verificador.py`). `cita_es_literal` exige que la cita nativa
   sea de la MISMA URL del claim (antes bastaba el fragmento suelto). +2 tests.

### De IA2
6. **Cash flow YTD + TTM** (`16c2473`, `data_pack.py`). El cash flow en un 10-Q es acumulado del año (9M), no
   trimestral → el `_q` solo capturaba el Q1. Ahora cada flujo emite `_ytd` (acumulado) + `_ttm`. +1 test.
7. **Mid-cycle > récord** (`172e6ac`, schema+pack+verificador). El pack emite el récord estructurado
   (`*_record_fy`); el Analista emite el mid-cycle estructurado (`underwriting.mid_cycle_metrica_usd`); el
   Verificador marca (NOTA) si el mid-cycle supera el récord (expansión, no normalización). +1 test.
8. **max_uses 6→10** (`e689823`). El cap cortaba la investigación (las "brechas mayores" se cerraban con 2-3
   búsquedas más). Solo se confirma corriendo con web (pendiente de un deep pago real).
9. **Hurdle del IPS al Turno 1** (`e689823`). El hurdle lo inventaba el memo (15% ICHR vs 12% MKSI); ahora sale
   del IPS por clase. + instrucción de no volcar notas internas al memo.

### Del self-review (code-review del diff, 3 finders, ANTES de mandar a las IAs) — `1d247c7`
10. **[ALTO] YTD/TTM elegía mal la duración**: `_pit(anual=False)` tomaba arbitrariamente el 3M standalone en
    métricas de P&L (10-Q taguea 3M y 9M con mismo end/filed) → `_ytd` mal etiquetado + TTM incorrecto. Fix: tomar
    el end más reciente y la duración MÁS LARGA (= el acumulado). +1 test.
11. **[MED] `mid_cycle_tipo=None` evadía el chequeo** → ahora se marca "sin tipo".
12. **[MED] falsadores: `clase` no la lee nadie** (`confirmados_para_salida` filtra por `tipo`); un secundario
    compuesto marcado DURO evadía la degradación → el `tipo` persistido es DURO solo si mecánico.
    **[BAJO] `_dilucion_material` incluía `term_debt`** (no diluye) → solo instrumentos dilutivos gatillan.

## B. Validación por goteo (BORJA corre pack + Verificador + ficha con el código nuevo, $0 API)

Yo (asistente) hice el Turno 1 (memo) + Turno 2 (dossier estructurado con los campos nuevos); BORJA ingirió por
`ops.ingestar_dossier` → MISMO pipeline que el deep pago (pack → Verificador → ficha).

| Nombre | Veredicto | Ficha | Qué valida |
|---|---|---|---|
| **ICHR** | REVIEW | **VIGENTE / RECORTE** | FY fix (C6 FCF FY2025 ya NO se marca stale) · 3 falsadores · `cash_used_ops_ytd=−$47,6M` (9M, antes "desconocido") + TTM · récords estructurados · mid-cycle $96M < récord $121M → correctamente SIN nota |
| **MKSI** | REVIEW | **VIGENTE / RECORTE** | `cash_used_ops_ytd=$588M` CONFIRMADO contra el metric nuevo (el flujo 9M que IA2 halló a mano) · 2 falsadores · Verificador cazó 2 números mal cargados (contradicen XBRL) antes de corregirlos |
| **SHMD** | REVIEW | EN_REVISION / SALIDA | Foreign filer (20-F, data 2ª clase Yahoo) corre end-to-end · 2 falsadores · conflicted por shares feed (62,8M) ≠ XBRL (43M) — bandera de calidad preexistente, NO el fix de dilución |

**Evidencia clave (ICHR, pack con código nuevo):**
```
cash_used_ops_ytd = -47,618,000  (acumulado 9 meses)
cash_used_ops_ttm = -38,448,000
revenue_record_fy = 1,280,069,000 (FY2022)
ebitda_proxy_record_fy = 120,923,000 (FY2022)
falsadores (3): Ingresos FY2027<1050M [DURO/mecanico/principal] | Margen no-GAAP [DURO/mecanico] | Competitivo [BLANDO/revision]
```

## C. Hallazgos HONESTOS para las IAs (lo que la validación mostró)

1. **El sistema SÍ puede producir fichas VIGENTE limpias** (ICHR, MKSI) → el candado NO es una pared ciega (era la
   preocupación central de IA2). El FY fix fue decisivo: ICHR pasó de FAIL/REVIEW-por-stale a VIGENTE limpio.
2. **PERO no hay control positivo en zona COMPRA todavía.** Los 3 nombres quedaron en RECORTE/SALIDA (precio alto
   relativo a los escenarios; SHMD apalancado). Que el sistema pueda emitir un **COMPRA** sobre un nombre genuinamente
   barato sigue SIN probarse — hace falta un nombre limpio y barato (US, XBRL fino) como control positivo real.
3. **El mid-cycle check depende de `ebitda_proxy_record_fy`**, que **falta para MKSI** (la D&A está stale — el hueco
   #23 de IA2). Validó correctamente-silencioso en ICHR (mid < récord), pero para cazar el mid-cycle de MKSI (el caso
   que lo motivó) hay que arreglar antes la D&A. El código maneja el récord faltante sin romper.
4. **El goteo NO ejercita**: el Turno 2 de Sonnet (lo hice yo) ni `max_uses` (sin web de BORJA). Esos dos necesitan
   un deep pago real para confirmarse.
5. **No-determinismo y "correr el PM"** (IA1 §7, IA2 §4): siguen pendientes — son corridas, no código.

## D. Qué NO se hizo (a propósito, ambas IAs)
- ② agente de verificación económica · rediseño del Analista. Ninguno.
- Pendientes de diseño (NO urgentes): verificar centrales contra el doc SEC vía EDGAR (IA2 §2) · distinguir
  earnings-release de PR promocional en `clase_por_url` · tags alternativos de D&A (#23) · override que vence con
  filing posterior · términos del convertible accesibles.

---

# E. Segunda ronda IA1+IA2 (2026-12-17) — 6 fixes A→F + control positivo

Ambas IAs **cerraron el diseño del Analista**. Se aplicó la unión de hallazgos (suite **1532 verde**):

| | Fix | Quién |
|---|---|---|
| **A** | **Falsadores disparan por dato**: `_fals_dict` persiste `fuente=xbrl:<metrica>` + "mecánico" = métrica EN el pack + operador + umbral. Antes `fuente` no se persistía → `_es_numerico` siempre False → el umbral nunca se miraba (mecanismo de salida inerte). | IA2 §1 |
| **B** | **Deuda neta ÚNICA**: `fuente_valuacion` emite `deuda_total`/`deuda_neta` deterministas (misma deuda que el EV); `backfill_fichas` las consume (no recalcula con solo long_term_debt). | IA1 §2 |
| **C** | **TTM con guardas + DERIVED**: solo si fy.end≈ytd.start−1d y YTD previo a ±15d de un año antes; se emite DERIVED (no ORIGINAL/CONFIRMED) con linaje de accn; `filed` como desempate. | IA1+IA2 |
| **D** | **Goteo rechaza ticker mismatch** (`ingestar()` raise, no solo el CLI). | IA1 §3 |
| **E** | **Chequeo valor-por-acción memo↔puente**: `EscenarioValuacion.valor_accion_memo`; difiere >5% del puente → conflicted (caza CUALQUIER pérdida de extracción, no solo convertibles). | IA2 §2 |
| **F** | **Memo filename con hash** → dos corridas del mismo día no se pisan (habilita el experimento de varianza). | IA1+IA2 |

**Deliberadamente NO agrandado** (IA2 lo declaró débil): el mid-cycle check (#7 de la ronda 1) — queda como advisory.

## Control positivo SINTÉTICO (IA2 §5, variante "resultado matemático conocido") — **PASA**
Ficha sintética barata y limpia (escenarios → bear $40 / base $74 / bull $110; precio $20):
```
estado=VIGENTE · zona=COMPRA · conflicted=False
COMPRABLE (candado pleno) = True · ADMISIBLE DURO = True
```
**El sistema SÍ puede decir "comprá"** cuando un nombre es barato y limpio → el candado NO es una pared (responde la
preocupación central de IA2 a nivel CÓDIGO, $0). **Falta la variante 2** (empresa real barata) + **correr el PM real**
(que Opus elija) — ambas necesitan crédito.

## Lo que queda (necesita crédito, NO es código)
- Control positivo con **empresa real barata** (criterio de inversión, no código).
- **Correr el PM** sobre los memos (la validación que ambas IAs piden) + **varianza** (3 corridas mismo prompt).
- El `max_uses 6→10` y el Turno 2 de Sonnet siguen sin confirmarse con un deep pago.

**Veredicto de ambas IAs:** cerrar el Analista, **empezar paper**, **mover el foco al PM y la construcción de cartera**.

---

# F. Ronda 3 IA1+IA2 (2026-12-17) — LOCK del Analista + correcciones finales

**IA1 aprobó el LOCK arquitectónico** (scores 8.5-9.5). **IA2 coincidió en cerrar y pasar al PM**, con una condición:
arreglar el fix A (seguía dando falso CONFIRMED al nacer). Correcciones finales aplicadas (commits tras `5b4ddd2`):

- **A robusto (IA2 P0):** un falsador de FLUJO (ventas/op income/gross profit/fcf) solo es mecánico si trae
  `periodo_objetivo`; si no → revisión (no auto-dispara). Antes, ventas FY2027 se comparaban contra el último FY
  reportado (FY2025) → falso CONFIRMED el día 1. + `Falsador.periodo_objetivo` + gate en `confirmados_para_salida`
  (pospone hasta que el período sea reportable). + test negativo.
- **E asimetría (IA1+IA2):** conflicted SOLO si el puente sale MÁS optimista que el memo (valuación inflada = el
  riesgo); si el puente es más conservador → gap seguro, no bloquea (evita el sistema demasiado restrictivo).
  + denominador robusto (caso valor-cero) + pedir el valor SIN dividendos.
- **B (IA2):** el fallback de deuda usa `deuda_total` (incluye la corriente), no `long_term_debt`; marca conflicted
  si falta un insumo material.

## Control positivo COMPLETO (vía `_gate`, no solo el candado) — **PASA**
```
ficha sintética barata+limpia → VIGENTE/COMPRA/comprable=True
PM compra 5% → OrquestadorDecision.procesar (FAIL/clase/IPS/admisibilidad) → pesos_finales={'CTRL': 0.05}, 0 alertas
→ ABRIÓ la posición al 5%
```
**El sistema puede ABRIR una posición** cuando el nombre es barato, limpio y admisible — no solo marcarla comprable.
Responde la objeción de IA2 ($0, sin LLM).

## Estado: ANALISTA CERRADO. Próximo frente = el PM.
Falta solo (crédito): **1 deep pago** como prueba de aceptación (confirma max_uses:10, Turno 2 Sonnet, que se emita
`valor_accion_memo` y los falsadores con período) + **correr el PM real** + **varianza** (3 extracciones del mismo
memo congelado → ¿cambia la cartera?, la más barata de medir, sin deeps nuevos — IA1/IA2).
