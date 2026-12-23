# Cambios del 23-12 (tarde): que BORJA fluya sin el operador — re-deeps, mantenimiento de fichas y H8

Pedido del operador (23-12): *"veo que muchas cosas quedan medio colgando… ¿no puede funcionar fluido? que haya
reglas que te hagan hacer cosas para que no me tengas que preguntar. Los re-deeps ya habíamos dicho que no."*
Se agrega al paquete de la tanda 4 (`auditoria_tanda4_29deeps_PM_2026-12-23.md`). Suite: 1834 tests verdes
(34 nuevos en `tests/test_politica_redeep_mantenimiento.py`).

Ninguno de los tres cambios agrega determinismo sobre el juicio (escenarios, probabilidades, valor, selección,
tamaño). Son proceso: qué se investiga, cómo se arregla un dato y qué recuerda el PM de lo que él mismo escribió.

## 1. Política de re-deeps (`backend/agentes/politica_redeep.py`)

**Problema.** El PM pidió re-deeps de ICHR y MKSI (deeps del 18-12) "para después del 4T26" (febrero). La cola los
habría corrido el 28-12, antes de que ese dato exista. Nada frenaba un re-deep sin motivo. El deep es completo y
ciego: con el mismo método sale igual.

**Regla** (pedido por pedido, al elegir de la cola: `goteo.seleccionar` y, si `deeps_via: api`, `drenaje.drenar`):

| Pasa (hay motivo de cadencia) | Se descarta a $0, con el motivo |
|---|---|
| lo pidió el OPERADOR, o es un deep en frío | ficha VIGENTE con tesis de < 90 días (los resultados y eventos materiales la re-encolan solos: poller → EN_REVISION → revalidación; noticias → evaluador de eventos) |
| nombre sin deep, o ficha legacy | ficha EN_REVISION solo por DATOS (se arregla en el dato, punto 2) |
| tesis de 90+ días · TTL de extranjera · ficha VENCIDA/ROTA | |
| ficha EN_REVISION por un EVENTO posterior a la tesis (filing material, noticia material, caída de precio que toca la tesis) | |

**El PM lo ve.** Hay una sección nueva en el packet, `TUS PEDIDOS DE DEEP (últimos 14 días)`, con el destino de cada
pedido. Además se cambiaron dos frases del prompt (`prompts/pm_v1.md` §8): se quitó "refrescar uno cuya ficha no te
convence" y se agregó "si no te convence su juicio, decidí con el tuyo y decí por qué". También se cambió el texto de
FICHAS NO COMPRABLES. Cambia el hash del prompt.

**Medido en seco** sobre la cola real: los 26 pendientes pasan (22 del operador y 4 nombres sin deep); los
re-deeps de ICHR y MKSI del 23-12 se habrían descartado solos.

## 2. Mantenimiento de fichas EN_REVISION sin deep (`backend/agentes/mantenimiento_fichas.py` + `ops.mantenimiento_fichas`)

Lleva a código lo que se hizo a mano el 23-12 con INTR, ZETA, TE y MTZ:
- **Dato** (conteo de acciones o clases, deuda, flags del pack): se verifica en la fuente primaria, se corrige y se
  libera.
- **Evento** (8-K posterior a la tesis): se lee. Si es inmaterial, se libera. Si es material, queda en revisión y la
  revalidación por cadencia encola el deep.

**Comandos:** `listar` (EN_REVISION sin revisar) · `leer TK` (texto del filing citado; portada por clase con aviso
de fila combinada; filings posteriores a la tesis) · `liberar TK --codigo … --nota … --fuente URL [--acciones N]
[--deuda-neta X]` · `dejar TK --decision DEEP_POR_EVENTO|NO_VERIFICABLE` · `log`.

**Guardas de `liberar`** (rechaza y no escribe nada):
- solo actúa sobre fichas EN_REVISION;
- los códigos tienen que cubrir todos los tipos de motivo presentes (evento → EVENTO_INMATERIAL; dato o
  datos_conflicted → uno de los códigos de dato);
- nota de 30 caracteres o más y fuente con URL;
- DATO_CORREGIDO tiene que traer el dato;
- el conteo de acciones no puede cambiar más de 2x;
- el cambio de deuda neta no puede superar la capitalización.

**Lo que escribe:** un backup del store, recalcula el puente si cambió un dato, un evento `mantenimiento_libera` en
el historial (con actor, códigos y fuente) y una línea en `data/mantenimiento_fichas.jsonl`. Una ficha que se dejó
en revisión no vuelve a la lista hasta que cambien sus motivos.

**Quién lo corre:**
- **Paso 0** de la sesión desatendida del goteo (`ops/prompts_programados/goteo_cola.md`), antes de los deeps. Pauta
  de materialidad: ante la duda, se deja en revisión.
- El **ciclo diario** agenda el goteo también cuando no hay pedidos en la cola pero hay fichas para mantener. Esto
  requiere reiniciar el host; lo demás ya está vivo.

## 3. H8: la memoria del PM perdía sus rechazos (`ledger_decisiones.memoria_por_ticker` + `packet_pm`)

**Caso ICHR, en orden:**
1. 22-12 14:25Z: "comprar 3%", frenada por el gate.
2. 22-12 21:56Z: el PM la rechaza ("ACEPTO la objeción y no la compro… ~11,5%/año, bajo el hurdle"), pero el rechazo
   solo queda en el `razon_timing`.
3. 23-12: la memoria mostraba la compra frenada como "última". El PM la "ejecutó" a $28,35 sin dato nuevo.

**Arreglo.** Si la última decisión que opera (comprar, aumentar, recortar o vender) quedó sin ejecutar y después
hubo otras corridas que no la operaron, el packet muestra:
- "[NO ejecutada — el gate la frenó; NO es una orden pendiente]";
- cuántas corridas vinieron después;
- un extracto literal de lo que el PM escribió de ese nombre en la más reciente que lo menciona.

**Reproducido con el ledger hasta el 23-12 a las 14:00Z:** el PM habría leído *"(1) ICHR — ACEPTO la objeción y no
la compro… rinde ~11,5%/año, bajo el hurdle satélite de 15%"*.

Se corrigió de paso un error previo: las decisiones `caja` o `mantener` salían como "NO ejecutada — el gate la frenó"
(IREN 14-12), y esas nunca operan.

**Lo que no cambia:** la compra de ICHR 2% no se revierte a mano. El PM la re-decide viendo su propio rechazo.

## Preguntas para la auditoría
1. ¿Es correcto descartar un SOLICITAR_DEEP del PM sobre una ficha VIGENTE con menos de 90 días? ¿O le quita al PM
   un camino legítimo (p.ej. una noticia que el evaluador de eventos no marcó)? ¿90 días es el umbral razonable?
2. Las marcas de evento se detectan por texto (`MARCAS_EVENTO`, con un test que fija los textos de los escritores).
   ¿Conviene un campo estructurado `tipo` en `motivos_revision`?
3. ¿Las guardas de `liberar` alcanzan para una sesión desatendida? (2x en acciones; deuda acotada por la
   capitalización; URL obligatoria pero sin verificar que el número esté en esa URL).
4. ¿La pauta de materialidad del Paso 0 es la correcta? ¿Falta alguna categoría material?
5. H8: un extracto por oraciones (la oración que nombra al ticker y las dos siguientes, hasta 700 caracteres),
   ¿alcanza, o el PM debería emitir los rechazos estructurados (`descartes: [{ticker, motivo, reentrada}]`)? Eso
   sería un cambio del contrato de salida y del prompt.

## Qué mirar en las corridas reales
- Goteo de las 16:20Z del 23-12 (y las del 28-12 en adelante): en el resumen, el Paso 0 ("nada que mantener" si no
  hay EN_REVISION) y ningún re-deep sin motivo en `preparar`. En `data/research_queue.json`, los DESCARTADO con
  `sin_motivo_de_deep`.
- Próxima corrida del PM (comité del domingo 27-12): que aparezca `TUS PEDIDOS DE DEEP` con ICHR/MKSI DESCARTADO, y
  que no vuelva a pedirlos sin motivo. ICHR ya tiene una compra ejecutada, así que H8 no aplica ahí; mirar AG1.DE
  (frenada el 22-12) y cualquier compra frenada nueva.
- Primera ficha que caiga en EN_REVISION: `ops.mantenimiento_fichas log` debería mostrar LIBERA o DEJA con nota y
  fuente. Revisar a mano las primeras 3 o 4 decisiones de la sesión desatendida.
- Riesgo a vigilar: una sesión que libere un evento material como "inmaterial". El log lo deja auditable, y la
  reversión es volver a poner la ficha EN_REVISION.
