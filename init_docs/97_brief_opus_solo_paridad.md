# BRIEF para triangular — PARIDAD DE opus_solo (BORJA, 2026-12-10)

> Para mandar a IAs independientes. **Pregunta central a validar/refutar:** para que la comparación "¿el
> COMITÉ agrega valor?" sea válida, el baseline `opus_solo` debe diferir del PM **SOLO en el comité**. ¿Qué
> contexto determinista debe recibir opus_solo (y cuál NO), dado que mucho de ese contexto está DERIVADO del
> trabajo del comité? Es Parte C §11 + Parte D §9 (docs 93/95). **Riesgo central:** si le damos contexto
> derivado del comité, dejamos de medir el comité (contaminamos el control).

## 1. El diagnóstico (por qué importa)
El diseño experimental es un factorial: **A** = Opus sin memoria · **B** = Opus con memoria · **C** = BORJA sin
memoria · **D** = BORJA con memoria. La comparación indispensable es **D − B** = aporte del comité con ambos con
memoria. Para que D − B signifique "el comité", B (opus_solo) y D (el PM-BORJA) tienen que recibir **el mismo
contexto salvo el comité**. Hoy NO es así: el PM recibe cosas que opus_solo no, pero varias de esas cosas las
PRODUCE el comité → no está claro cuáles son "contexto justo" y cuáles son "trabajo del comité".

## 2. El principio (y lo que NO es)
opus_solo es la vara de "un Opus+web pelado, sin pipeline". doc 49 ya midió que el valor base es **Opus
investigando agénticamente**; esto testea si el comité (Triage/Analista/Bear/Verificador/contraste XBRL/gate)
**agrega** sobre ese Opus. **No** queremos inflar artificialmente a opus_solo ni lisiarlo: queremos que la
ÚNICA diferencia sea el comité.

## 3. Lo que YA tiene opus_solo (y lo que le falta vs el PM)
| Contexto | PM | opus_solo (hoy) | ¿Es "del comité" o determinista? |
|---|---|---|---|
| Universo + límites del IPS (texto) | ✓ | ✓ | determinista |
| Memoria de su PROPIO libro (posiciones + tesis previa) | ✓ (Capa 1) | ✓ (`cartera_previa`) | determinista (cada uno el suyo) |
| Tesis ORIGINAL inmutable + falsador | ✓ | ✗ (solo última tesis) | determinista (del propio ledger) |
| Framing "mesa de asignación / ¿en lugar de qué?" | ✓ | ✗ | determinista (prompt) |
| Canasta de ETFs como benchmark | ✓ | ✗ | determinista (config operador) |
| D3 riesgo conjunto (exposición por supuesto + correlación) | ✓ | ✗ | **mixto** (correlación = determinista; `factores_carga` = del Analista) |
| D5 variant perception | ✓ | ✗ | **del comité** (lo emite el Analista) |
| Fichas/dossiers PASS-REVIEW (negocio, escenarios, bull/bear verificados) | ✓ | ✗ | **del comité** (es LO que se testea) |

## 4. El fork (opciones para la triangulación)
- **Opción A — baseline PURO (control estricto):** opus_solo recibe SOLO lo determinista no-derivado-del-comité:
  universo, IPS, su propia memoria (incl. tesis original + falsador), canasta benchmark, framing de mesa,
  correlación empírica (es puro precio). NO recibe fichas, variant, ni `factores_carga` del Analista. Mide
  "comité completo (análisis + sizing con todo el contexto) vs Opus pelado con las mismas herramientas de
  CARTERA pero sin el análisis". Es el D − B más limpio conceptualmente.
- **Opción B — aislar SOLO el bear/verificador:** opus_solo recibe TODO lo que el PM recibe (incluidas las
  fichas/escenarios/variant), y la única diferencia es que no pasó por Bear/Verificador/contraste XBRL. Mide
  algo más angosto: "¿agregan el red-team y la verificación?" — no "¿agrega el comité?".
- **Opción C — intermedio:** opus_solo recibe las herramientas de cartera deterministas (memoria plena, mesa,
  canasta, correlación) pero hace su PROPIO análisis con web (sin fichas del comité). = Opción A + paridad de
  memoria plena. (Es el default del ingeniero.)

## 5. Preguntas abiertas para la triangulación
1. ¿Qué pregunta importa medir: "comité completo vs Opus pelado" (A/C) o "red-team+verificación vs no" (B)?
2. La correlación empírica 60/120d y la canasta son deterministas (no las toca el comité): ¿van a opus_solo sí
   o sí? ¿Y el mapa de exposición por `factores_carga` (que SÍ los pone el Analista)?
3. Paridad de memoria: ¿opus_solo debe llevar tesis ORIGINAL inmutable + falsador (como la Capa 1 del PM), o
   con su "última tesis" alcanza? ¿El anti-anclaje aplica igual a un modelo solo?
4. Si opus_solo recibe el framing de mesa pero NO las fichas, ¿la mesa tiene sentido sin `ret_esp`/escenarios
   (que vienen del comité)? ¿Se le da una mesa "pelada" (solo precios/IPS/memoria)?
5. ¿Cuántas celdas del factorial se corren a diario (presupuesto) y cuáles son ablaciones selectivas sobre
   decisiones materiales (A y C sin memoria)?
6. Métricas de PROCESO para comparar sin esperar años: cambios de opinión sin dato nuevo ↓, rotación ↓,
   tenencia mediana vs horizonte de la tesis ↑. ¿Son justas entre PM y opus_solo?

## 6. Qué NO hacer (límites del alcance)
- No darle a opus_solo los dossiers verbatim del comité (eso ES el comité; destruye el control).
- No cambiar DOS cosas a la vez (memoria + contexto sectorial) sin poder atribuir el efecto.
- No construir un agente nuevo: opus_solo ya existe y persiste (`correr_persistente`); el trabajo es decidir su
  CONTEXTO, no su mecánica.
