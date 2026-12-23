# Auditoría del CONJUNTO — tanda 4: 29 deeps nuevos + 2 corridas del PM + paquete mecánico e IPS — 2026-12-23

> **Contexto.** Después de la tanda 3 (16 deeps + PM → 100% caja; devoluciones IA1 e IA2 el 22-12), pasó esto:
> (1) se aplicó el **paquete mecánico** que pidieron IA1+IA2 (dividendos en el retorno, demora POR NOMBRE, 1ª auditoría
> persistida, guards del pack, etc.); (2) el **goteo autónomo** corrió **29 deeps nuevos** entre el 22-12 15:14Z y el
> 23-12 13:25Z: 11 de la cola previa / pedidos del PM (EXE, CSU.TO, AVAV, KLIC, MP, TMDX, INTR, CARR, USAR, TE, ASPI)
> y 18 de los nombres que perdieron la ficha en el vaciado del 16-12 (WOLF, LEU, AXTI, AAOI, APLD, GLXY, OKLO, ENS,
> WULF, VICR, IESC, AMKR, STRL, LYC.AX, ZETA, BWXT, GNRC, FN); (3) el **PM corrió dos veces**: el ciclo diario del 22-12
> a las 21:56Z (**compró CSU.TO 6%**, la primera compra desde la tanda 2) y una corrida pedida por el operador el
> 23-12 (§7b); (4) se desplegó un **paquete del IPS** (piso de market cap $50M + carril micro, FX de las extranjeras,
> gigantes admisibles). El universo pasó de 29 fichas a **58** (54 VIGENTES).
>
> **Cómo se corrió.** Los 29 deeps en plan flat (Claude Code de Analista, Opus 5.5 effort high, corridas desatendidas
> `goteo_cola_*` del scheduler de BORJA, retomadas por cupo), con el MISMO Verificador, backfill, caché y ficha que el
> deep pago (`ops.ingestar_dossier`, con citas nativas). El PM: Opus 5.5 effort high (`pm_v2-e17c4501`, sin cambios de
> prompt desde la tanda 3), Auditor Sonnet 5.5 (`auditor_v1`). El 22-12 por el ciclo diario del scheduler; el 23-12 con
> `ops.correr_semana_v2 --solo-pm`, después de reiniciar el host con todo el código (14:35Z).
>
> **Archivos del paquete (9):**
> 1. este documento (universo, 29 deeps por nombre, foco del operador, bugs, decisiones del PM, preguntas);
> 2-5. `auditoria_tanda4_memos_{A,B,C,D}_2026-12-23.md`: los 29 memos completos (A: INTR, CSU.TO, APLD, GNRC, VICR,
>    TMDX, AAOI, ENS · B: IESC, ZETA, EXE, CARR, STRL, GLXY, BWXT · C: AVAV, AMKR, FN, KLIC, AXTI, LYC.AX, WOLF ·
>    D: USAR, LEU, MP, OKLO, WULF, ASPI, TE);
> 6. `cambios_post_tanda3_para_auditoria_2026-12-23.md`: anexo de TODO lo que cambió desde la tanda 3 (código +
>    intervenciones manuales sobre datos + qué mirar);
> 7. `cambios_tanda3_paquete_mecanico_2026-12-22.md`: el detalle del paquete mecánico (respuesta a IA1+IA2);
> 8. `cambios_pantallas_2026-12-22.md` y 9. `cambios_filtro_noticias_2026-12-23.md`: anexos chicos (display y candado).
> 10. `cambios_fluidez_redeeps_mantenimiento_H8_2026-12-23.md`: política de re-deeps, mantenimiento de fichas sin deep
>     y arreglo de H8 (la memoria del PM perdía sus rechazos), hechos el 23-12 a la tarde a pedido del operador.
>
> **Antes de recomendar, leé el §0 (el core del diseño):** el PM emite juicio y decide; el determinismo, lo
> mínimo y necesario; las reglas que limitan el juicio sin proteger hechos o límites duros son candidatas a salir.
>
> **Qué evaluar:** (1) ¿la calidad de los deeps se sostiene en 29 nombres sin supervisión, incluidos los de "futuro"
> (nuclear, SiC, tierras raras, cripto/IA)? (2) ¿el paquete mecánico arregló lo que IA1+IA2 pidieron, sin bugs nuevos?
> (3) **FOCO DEL OPERADOR (§5):** *"el PM no compra nada: o el prompt del PM es muy conservador o el sistema no
> distingue el ALPHA FUTURO"* (caso SHMD). ¿Dónde está el cuello: en el PM, en los escenarios del Analista o en las
> reglas? (4) ¿las 2 decisiones del PM son buenas? (5) ¿qué bugs arreglar primero? (6) **¿qué reglas deterministas
> sacar (§0.1)?**

## 0. EL CORE DEL DISEÑO — restricción para TODAS las recomendaciones (operador, 23-12)

> **El PM emite juicio y decide. El determinismo, lo mínimo y necesario. Si hace falta sacar reglas que pusimos,
> se sacan.**

Es el paradigma de BORJA desde la v2 (doc 51/52; directiva del 3-12; doc 39): un sistema de PM de IA, no un
algoritmo de reglas. El alpha es el juicio del futuro (negocio, sector, management, contratos, precio, escenarios,
probabilidades). En olas anteriores, las auditorías tendieron a proponer más gates, más consistencia y más reglas:
**esta vez no.**

- **Lo que SÍ es del determinismo (y nada más):** (1) **hechos verdaderos**: acciones de todas las clases, deuda,
  caja, FX, que la aritmética de los escenarios cierre, filings y eventos detectados; (2) **límites duros del IPS**:
  peso máximo por nombre, caps de sector, banda de market cap, liquidez, caja, operaciones por semana, presupuesto;
  (3) **seguridad de proceso**: pipeline vivo, tier A catastrófico (quiebra 8-K 1.03 / restatement 4.02).
- **Lo que NO es del determinismo:** escenarios bull/base/bear, sus probabilidades, el valor, el precio de entrada,
  la selección de nombres y el tamaño dentro de los límites. Las tasas base y las calibraciones son *priors* que
  INFORMAN; nunca techos ni gates.
- **Cómo pedimos que recomienden:** un bug de datos se arregla en el dato (no con una regla que bloquee). Una
  preocupación sobre el juicio se le muestra al PM o al Auditor como información, no como regla. **Toda propuesta que
  agregue una regla sobre el juicio debe justificar por qué el PM no puede manejarlo; toda regla existente que limite
  el juicio sin proteger hechos o límites duros es candidata a SALIR.**

### 0.1 Inventario de reglas deterministas que HOY tocan el juicio — ¿cuáles sacar?

Para que las IAs lo evalúen. Clasificación propia (a revisar): **J** = toca el juicio (candidata a salir o a pasar a
información), **H** = protege hechos, **L** = límite duro del IPS.

| # | Regla | Dónde | Qué hace hoy | Clase | Nota |
|---|---|---|---|---|---|
| R1 | **Hurdle por clase como regla de entrada** (core 12% / satélite 15% / especulativa 20%) | `config/ips.yaml` `ficha_hurdles`; prompt del PM §1 ("un nombre entra si su retorno esperado supera al hurdle") y motivo de no-compra (b) "rinde bajo el hurdle" | En el gate la zona COMPRA es BLANDA, pero el prompt la convierte en regla: el PM no compra lo que rinde bajo el hurdle (APLD hoy, por 0,4 pp). Los hurdles son "provisionales, puestos a ojo" (comentario en `ficha.py`) | J | ¿Que el hurdle sea referencia y el PM decida contra la caja y su propia vista? |
| R2 | **Especulativa: COMPRA exige V_bull ≥ 5× el precio** | `ips.yaml` `ficha_bull_min_especulativa: 5.0` | De 8 especulativas solo IREN puede estar en COMPRA (§5.1) | J | Choca de frente con la tesis power-law si el bull del Analista es conservador |
| R3 | **Gatillo de compra determinista** que el PM debe usar | prompt del PM ("apoyate en ESE gatillo… no inventes un número") | El PM no puede formar su propio precio de entrada ni su propio E[V]: hereda los números del Analista y solo los revisa (en la práctica, hacia abajo: ICHR el 22-12) | J | ¿Que el PM pueda discrepar del valor de la ficha, hacia arriba o hacia abajo, con argumento? |
| R4 | **Tope del memo**: cada escenario se valúa con el MENOR entre el puente y el memo | `backend/agentes/ficha.py::_reconciliar_puente_memo` (l. 875) | Sesgo conservador por construcción (APLD: puente 19,0% → ficha 15,4%) | J/H | Nació como control de extracción (H); ¿debería ser alerta de inconsistencia y que decida el PM? |
| R5 | **Piso de riesgo** p(bear) × pérdida bear ≤ 0,35 (core) / 0,50 (satélite) | `ips.yaml` `ficha_pisos`; `ficha.py::calcular_puente` (l. 480) | IA2 (tanda 3): nunca restringe → regla muerta | J | Candidata obvia a salir |
| R6 | **Asimetría del Verificador con los ajustes**: rechaza los que SUBEN valor sin respaldo verificable, nunca los que bajan | Verificador | CSU.TO: rechazó participaciones cotizadas (Asseco/Topicus, ~$36/acción) | J | ¿Tratar igual los dos sentidos? (H4) |
| R7 | **Fail-closed sin `factores_carga`**: no se aumenta y el packet la saca de BANCA | `orquestador_decision.py`, `packet_pm.py` | Bloqueó ICHR en la tanda 3 por una clasificación faltante | J/L | Las cargas sirven para medir riesgo conjunto; ¿alerta en vez de bloqueo? |
| R8 | **Flag de supervivencia no resuelto → tope 4%** | `ips.yaml` `cap_flag_supervivencia: 0.04` | Capa el tamaño si el PM no responde el flag | L/J | ¿Límite de seguridad legítimo o tamaño decidido por regla? |
| R9 | **Objeción ALTA del Auditor → la compra se demora 1 ciclo**; auditoría sin búsquedas web → ALTA automática | `orquestador_decision.tickers_demorados`, `auditor.py` | Ahora es por nombre (paquete mecánico) | J (proceso) | ¿El Auditor cuestiona y el PM decide, o el Auditor veta? |
| R10 | **Deuda rancia sin reemplazo fresco se MANTIENE** | data pack (paquete mecánico) | EXE: conserva $875M ya pagados (H2) | H | Sesgo conservador en un HECHO: arreglar el dato, no la regla |
| R11 | **`datos_conflicted` → EN_REVISION → no comprable** (candado DURO) | `ficha.py`, `ficha_store.comprable_por_ticker` | Correcto como regla (protege hechos), pero con falsos positivos: INTR (dual-class 20-F), ZETA (doble conteo) | H | Mantener la regla; arreglar los extractores (H1, H3) |

**Ya sacadas antes** (referencia de que el criterio funciona): el cap de 3% para entrar fuera de zona (contradecía
doc 80 §H), el piso de 5% por posición como gate (hoy es guía y lo revisa el Auditor), el clasificador de cuellos
(backtest pro-cíclico), el Bear (decorativo), el auto-ejecutar todo salvo el tier A (r10).


## 1. El universo al 23-12 — 58 fichas (salida real de la ficha viva, precios del 23-12 ~15:00Z)

Ordenado por zona y retorno esperado. "Ret. esperado" = retorno anual ponderado por probabilidades al horizonte;
hurdle de COMPRA: core 12%, satélite 15%, especulativa 20% (+ V_bull ≥ 5× el precio). "Ajuste balance" = ajustes
fuera del FCF declarados por el Analista y aplicados (+ suma valor, − resta). "Tope memo" = la ficha valúa algún
escenario con el MENOR entre el puente y el memo.

| Ticker | Estado | Deep | Clase | Zona | Ret. esperado | Pérdida bear | E[V]/P | Horiz. | P bull/base/bear | Ajuste balance aplicado | Tope memo | Origen |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ICHR | VIGENTE | 2026-12-18 | satelite | COMPRA | +18.4% | -56.1% | 1.66x | 3a | 25/50/25 | — | — | anterior |
| INTR | VIGENTE | 2026-12-22 | satelite | COMPRA | +16.7% | -44.0% | 1.59x | 3a | 20/50/30 | +2,431 M$ (2) | — | deep nuevo (tanda 4) + liberada por operador 23-12 |
| CSU.TO | VIGENTE | 2026-12-22 | core | COMPRA | +15.4% | -9.8% | 2.05x | 5a | 22/55/23 | -811 M$ (2) | — | deep nuevo (tanda 4) |
| APLD | VIGENTE | 2026-12-23 | satelite | COMPRA | +15.4% | -100.0% | 2.04x | 5a | 15/55/30 | -1,658 M$ (6) | sí | deep nuevo (tanda 4) |
| IREN | VIGENTE | 2026-12-21 | especulativa | MANTENER | +19.5% | -81.0% | 1.71x | 3a | 15/50/35 | — | — | anterior |
| AG1.DE | VIGENTE | 2026-12-22 | satelite | MANTENER | +14.1% | -57.3% | 1.69x | 4a | 20/55/25 | +1,700 M$ (2) | — | tanda 3 + rehecha |
| MKSI | VIGENTE | 2026-12-18 | satelite | MANTENER | +12.7% | -37.5% | 1.43x | 3a | 25/50/25 | — | — | anterior |
| GNRC | VIGENTE | 2026-12-23 | core | MANTENER | +9.9% | -34.9% | 1.33x | 3a | 20/50/30 | -118 M$ (1) | — | deep nuevo (tanda 4) |
| 0522.HK | VIGENTE | 2026-12-22 | satelite | MANTENER | +9.7% | -36.3% | 1.32x | 3a | 20/50/30 | +223 M$ (2) | — | tanda 3 |
| VICR | VIGENTE | 2026-12-23 | satelite | MANTENER | +9.5% | -72.9% | 1.31x | 3a | 20/55/25 | — | — | deep nuevo (tanda 4) |
| TMDX | VIGENTE | 2026-12-22 | satelite | MANTENER | +9.4% | -55.3% | 1.56x | 5a | 20/50/30 | -68 M$ (3) | — | deep nuevo (tanda 4) |
| CRDO | VIGENTE | 2026-12-22 | satelite | MANTENER | +9.2% | -64.2% | 1.30x | 3a | 15/50/35 | -40 M$ (2) | — | tanda 3 |
| TLN | VIGENTE | 2026-12-22 | satelite | MANTENER | +9.1% | -55.7% | 1.30x | 3a | 25/55/20 | -1,615 M$ (2) | — | tanda 3 |
| NRG | VIGENTE | 2026-12-18 | satelite | MANTENER | +9.1% | -63.4% | 1.30x | 3a | 20/50/30 | — | sí | anterior + rehecha |
| 3445.T | VIGENTE | 2026-12-22 | satelite | MANTENER | +8.4% | -37.3% | 1.27x | 3a | 20/55/25 | -275 M$ (2) | — | tanda 3 |
| AAOI | VIGENTE | 2026-12-23 | satelite | MANTENER | +8.3% | -91.0% | 1.27x | 3a | 20/50/30 | +571 M$ (3) | — | deep nuevo (tanda 4) |
| MTZ | EN_REVISION | 2026-12-21 | satelite | RECORTE | +7.6% | -53.2% | 1.25x | 3a | 20/55/25 | -1,656 M$ (3) | — | tanda 3 + rehecha |
| ENS | VIGENTE | 2026-12-23 | core | RECORTE | +7.5% | -31.2% | 1.24x | 3a | 20/50/30 | -320 M$ (1) | — | deep nuevo (tanda 4) |
| IESC | VIGENTE | 2026-12-23 | satelite | RECORTE | +7.4% | -45.9% | 1.24x | 3a | 20/50/30 | +409 M$ (4) | — | deep nuevo (tanda 4) |
| ZETA | EN_REVISION | 2026-12-23 | satelite | RECORTE | +7.2% | -50.7% | 1.42x | 5a | 20/50/30 | -241 M$ (4) | — | deep nuevo (tanda 4) |
| EXE | VIGENTE | 2026-12-22 | satelite | RECORTE | +7.1% | -67.9% | 1.23x | 3a | 20/55/25 | -86 M$ (1) | sí | deep nuevo (tanda 4) |
| CARR | VIGENTE | 2026-12-22 | core | RECORTE | +6.9% | -18.7% | 1.22x | 3a | 20/52/28 | -1,806 M$ (2) | — | deep nuevo (tanda 4) |
| S | VIGENTE | 2026-12-22 | satelite | RECORTE | +5.9% | -64.3% | 1.33x | 5a | 20/50/30 | -160 M$ (1) | — | tanda 3 + rehecha |
| POET | VIGENTE | 2026-12-22 | especulativa | RECORTE | +5.8% | -41.8% | 1.32x | 5a | 15/40/45 | — | — | tanda 3 + rehecha |
| TGB | VIGENTE | 2026-12-22 | satelite | RECORTE | +5.8% | -74.9% | 1.18x | 3a | 20/50/30 | -69 M$ (1) | — | tanda 3 |
| STRL | VIGENTE | 2026-12-23 | satelite | RECORTE | +5.7% | -60.5% | 1.18x | 3a | 20/50/30 | -249 M$ (2) | — | deep nuevo (tanda 4) |
| GLXY | VIGENTE | 2026-12-23 | satelite | RECORTE | +5.5% | -100.0% | 1.18x | 3a | 15/55/30 | -720 M$ (4) | — | deep nuevo (tanda 4) |
| VST | VIGENTE | 2026-12-22 | core | RECORTE | +5.1% | -62.5% | 1.16x | 3a | 20/55/25 | -6,998 M$ (6) | — | tanda 3 + rehecha |
| BWXT | VIGENTE | 2026-12-23 | core | RECORTE | +4.5% | -36.5% | 1.14x | 3a | 22/58/20 | +655 M$ (1) | — | deep nuevo (tanda 4) |
| SANM | VIGENTE | 2026-12-22 | satelite | RECORTE | +4.2% | -68.1% | 1.13x | 3a | 20/53/27 | -470 M$ (2) | — | tanda 3 |
| CENX | VIGENTE | 2026-12-22 | satelite | RECORTE | +4.2% | -61.4% | 1.13x | 3a | 20/50/30 | -84 M$ (3) | — | tanda 3 |
| AVAV | VIGENTE | 2026-12-22 | satelite | RECORTE | +4.0% | -60.9% | 1.17x | 4a | 20/50/30 | -68 M$ (1) | — | deep nuevo (tanda 4) |
| CIEN | VIGENTE | 2026-12-22 | core | RECORTE | +2.4% | -71.6% | 1.07x | 3a | 22/53/25 | -82 M$ (2) | — | tanda 3 |
| HIMS | VIGENTE | 2026-12-21 | satelite | RECORTE | +2.2% | -100.0% | 1.11x | 5a | 15/50/35 | — | sí | anterior + rehecha |
| HROW | VIGENTE | 2026-12-18 | satelite | RECORTE | +1.5% | -72.9% | 1.08x | 5a | 20/50/30 | — | — | anterior |
| AMKR | VIGENTE | 2026-12-23 | satelite | RECORTE | +1.4% | -52.7% | 1.04x | 3a | 20/50/30 | -709 M$ (3) | — | deep nuevo (tanda 4) |
| FN | VIGENTE | 2026-12-23 | satelite | RECORTE | +1.4% | -53.8% | 1.04x | 3a | 25/45/30 | — | — | deep nuevo (tanda 4) |
| EME | VIGENTE | 2026-12-21 | core | RECORTE | +1.2% | -56.7% | 1.04x | 3a | 23/50/27 | -202 M$ (3) | — | tanda 3 |
| ERO | VIGENTE | 2026-12-21 | satelite | RECORTE | +0.7% | -84.0% | 1.02x | 3a | 20/50/30 | — | — | anterior |
| KLIC | VIGENTE | 2026-12-22 | satelite | RECORTE | +0.6% | -48.3% | 1.02x | 3a | 15/55/30 | -68 M$ (2) | — | deep nuevo (tanda 4) |
| OSCR | VIGENTE | 2026-12-21 | satelite | RECORTE | +0.4% | -86.6% | 1.02x | 5a | 20/50/30 | — | — | anterior |
| MOD | VIGENTE | 2026-12-22 | satelite | RECORTE | -0.1% | -55.4% | 1.00x | 1a | 4/86/10 | +199 M$ (1) | — | tanda 3 |
| LMND | VIGENTE | 2026-12-18 | satelite | RECORTE | -0.2% | -77.4% | 0.99x | 3a | 25/45/30 | — | sí | anterior + rehecha |
| BELFB | VIGENTE | 2026-12-18 | satelite | RECORTE | -0.3% | -47.9% | 0.99x | 3a | 25/50/25 | — | sí | anterior + rehecha |
| POWL | VIGENTE | 2026-12-18 | watchlist | RECORTE | -0.5% | -72.7% | 0.98x | 3a | 25/55/20 | — | — | anterior |
| AXTI | VIGENTE | 2026-12-23 | satelite | RECORTE | -1.8% | -66.1% | 0.95x | 3a | 20/50/30 | -280 M$ (2) | — | deep nuevo (tanda 4) |
| SYM | VIGENTE | 2026-12-20 | satelite | RECORTE | -4.1% | -87.9% | 0.81x | 5a | 15/50/35 | — | — | anterior + rehecha |
| UEC | VIGENTE | 2026-12-22 | satelite | RECORTE | -4.6% | -65.6% | 0.79x | 5a | 12/60/28 | +90 M$ (3) | — | tanda 3 |
| LYC.AX | VIGENTE | 2026-12-23 | satelite | RECORTE | -6.4% | -59.5% | 0.82x | 3a | 20/55/25 | — | — | deep nuevo (tanda 4) |
| WOLF | VIGENTE | 2026-12-23 | especulativa | RECORTE | -7.1% | -91.5% | 0.69x | 5a | 15/45/40 | +492 M$ (5) | sí | deep nuevo (tanda 4) |
| USAR | VIGENTE | 2026-12-22 | especulativa | RECORTE | -7.6% | -100.0% | 0.67x | 5a | 15/55/30 | +20 M$ (2) | sí | deep nuevo (tanda 4) |
| LEU | VIGENTE | 2026-12-23 | satelite | RECORTE | -7.8% | -87.2% | 0.67x | 5a | 15/50/35 | -195 M$ (3) | — | deep nuevo (tanda 4) |
| MP | VIGENTE | 2026-12-22 | satelite | RECORTE | -8.8% | -91.8% | 0.69x | 4a | 20/50/30 | -45 M$ (2) | — | deep nuevo (tanda 4) |
| SHMD | VIGENTE | 2026-12-21 | especulativa | RECORTE | -9.5% | -100.0% | 0.74x | 3a | 20/45/35 | — | sí | anterior + rehecha |
| OKLO | VIGENTE | 2026-12-23 | especulativa | RECORTE | -10.6% | -92.0% | 0.57x | 5a | 10/50/40 | +99 M$ (3) | — | deep nuevo (tanda 4) |
| WULF | VIGENTE | 2026-12-23 | satelite | RECORTE | -10.6% | -88.7% | 0.71x | 3a | 15/55/30 | +98 M$ (4) | — | deep nuevo (tanda 4) |
| ASPI | VIGENTE | 2026-12-22 | especulativa | RECORTE | -11.9% | -94.7% | 0.53x | 5a | 12/48/40 | — | sí | deep nuevo (tanda 4) |
| TE | EN_REVISION | 2026-12-22 | especulativa | RECORTE | -16.8% | -100.0% | 0.58x | 3a | 12/45/43 | +9 M$ (5) | sí | deep nuevo (tanda 4) |

**Lectura rápida:** 58 fichas (55 VIGENTES, 3 EN_REVISION): 4 en COMPRA, 12 en MANTENER, 42 en RECORTE. De los 29 deeps nuevos: 3 en COMPRA (INTR, CSU.TO, APLD), 4 en MANTENER (GNRC, VICR, TMDX, AAOI) y 22 en RECORTE. Valor base/precio mediano ≈ 1,25x; bull/precio mediano 2,14x. Tenencias tras la corrida del 23-12: CSU.TO ~8%, INTR 3%, ICHR 2%, caja ~87%.

## 2. Los 29 deeps nuevos — por nombre (ficha viva; orden: zona y retorno esperado)

### INTR — COMPRA · VIGENTE · retorno esperado +16.7% a 3a · E[V] $6.43 vs precio $4.05 · clase satelite · veredicto ingesta pass

- **Tesis:** Banco digital brasileño (46,8M clientes, 27,1M activos; 3T26) controlado por la familia Menin (Clase B ~78% de los votos, 20-F). Gana por spread con fondeo barato (costo 70% del CDI, earnings release 3T26) sobre una cartera ampliada de R$58,1B (+25% a/a) sesgada a crédito garantizado, más fees (22% del ingreso). La escala ya se ve en la eficiencia (62,4% en 1T23 → 41,9% en 3T26) y en el ROE (0,7% → 15,8%), pero un ROE ~16% apenas supera la Selic de 13,75%: Itaú (~21-22%) y Nubank (~28%) ganan bastante más que su costo de capital (agregadores, vigencia no comprobada). Ventaja de fondeo y costo
- **Vista propia vs consenso:** Base en línea con el consenso 2027 y algo debajo en 2028 (el ROE no va al 26-30% de la dirección mientras la mora suba), pero más alcista que el precio: con solo sostener ROE ~17% y el P/E actual, el retorno en USD ronda el hurdle. Variant moderado, no fuerte.
- **Consenso que lee:** El sell-side (EPS 2027 ~$0,79, 9 analistas; utilidad 2027 ~R$2,0-2,1B; precios objetivo ~$6,5-7,2) espera que la utilidad siga creciendo ~20%; el PRECIO, en cambio, descuenta estancamiento: P/E 2027 ~5x y P/B 0,91x tras la reelección de Lula y la suba de la mora.
- **Escenarios:** bull p=0.2 → $12.24; base p=0.5 → $6.61; bear p=0.3 → $2.27
- **Dividendos por acción en el horizonte:** {'bull': 0.5402, 'base': 0.4512, 'bear': 0.1897}
- **Exige el precio:** rendir 15% a 3a pide ≤ $4.23; hoy $4.05 (retorno esperado 17%)
- **Balance usado:** deuda neta 70 M$ · caja 1,230 M$ · acciones 441.5M · dilución total 0.015 · cargas de factor {'costo_de_capital': 1.0, 'idiosincratico': 0.5}
  - Ajuste caja_adicional 2,503 M$ (aplicado): RECLASIFICACIÓN (no es caja ni activo): la 'deuda neta' del pack (long_term_debt − liquidez de Yahoo) es funding bancario (depósitos/letras) cuyo costo ya está restado en la utilidad neta; el puente es a nivel equity (utilidad × P/E) → se neutraliza a cero. El schema no tiene un tipo 'reclasificación'.
  - Ajuste caja_no_disponible 72 M$ (aplicado): Compra del 39,75% de Inter Seguros pagada el 1-dic-2026 (posterior al balance de sep): salida de caja; R$409.487.500 a 5,65, sin el ajuste por CDI
- **Falsador principal:** ROE anualizado reportado < 14% en DOS trimestres consecutivos, medido hasta los resultados 4T27 (15,8% hoy): el banco deja de ganar su costo de capital (BLANDO, RECORTE_50, vence 2028-02-28) — 4 falsadores en total
- **Notas del Verificador / motor:**
  - calibración bull (D3): ancla 'margin_expand_5y' no verificada contra la fuente — informa, no gatea
  - respaldo de las probabilidades: bull 20% = tasa base margin_expand_5y (20%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 30% = juicio fundamentado
  - conteo de acciones reconciliado por CLASE (operador 2026-12-23, verificado en fuente primaria): nota 23.a de los estados intermedios al 30-sep-2026 (sec.gov/Archives/edgar/data/1864163/000207097926000296/a092026_en-isa.htm) Clase A 325.822.548 + Clase B 115.720.675 = 441.543.223 (mismos derechos económicos) ≈ market cap/precio 441.543.231 (0,0%). El feed (325,8M) es solo la Clase A y el XBRL (228,5M, 2022) está vencido; Inter&Co presenta 20-F/6-K, sin conteo por clase en companyfacts → el pipeline no podía reconciliarlo solo. La ficha ya valuaba con 441,5M.
- **Memo completo:** anexo de memos (data/goteo/cola/INTR-ac5fcb3f8fb3/memo.md)

### CSU.TO — COMPRA · VIGENTE · retorno esperado +15.4% a 5a · E[V] $3,930.03 vs precio $1,918.83 · clase core · veredicto ingesta pass

- **Tesis:** Compra y conserva para siempre >1.600 negocios de software vertical (VMS) en >100 verticales; 77% del revenue 9M26 es mantenimiento/recurrente, con working capital negativo [MD&A 3T26]. La ventaja no es tecnológica sino de asignación de capital: reinvierte >100% del FCFA2S en adquisiciones (retorno reciente estimado ~19% pre-impuestos, cálculo propio) y el orgánico de mantenimiento ajustado por FX nunca fue negativo en 10 años (piso +1% en 2020; 3T26 4%, 5% ex-salud) [MD&A 3T26]. Riesgo de posición: licencias −17% y servicios −5% en 3T26, salud EE.UU. −10%, y el mercado teme que la IA erosione
- **Vista propia vs consenso:** Más bajista que el consenso en crecimiento (revenue 2027 $15,7B vs $16,1B) pero más alcista que el precio: la evidencia operativa (mantenimiento orgánico 4%, cohortes mejorando, despliegue récord) todavía no muestra la erosión que el múltiplo supone. Variant moderado, no fuerte.
- **Consenso que lee:** Consenso de 11 analistas (9-nov-2026): revenue 2027 US$16,1B, EPS US$64,63, precio objetivo C$4.019. El precio, en cambio, cotiza a 13,4x EV/EBITDA (41% bajo su mediana de 10 años) y descuenta ~10%/año de EBITDA por el miedo a la IA y la sucesión de Leonard.
- **Escenarios:** bull p=0.22 → $6,204.32; base p=0.55 → $3,940.02; bear p=0.23 → $1,730.74
- **Dividendos por acción en el horizonte:** {'bull': 20.008, 'base': 20.008, 'bear': 20.008}
- **Exige el precio:** rendir 12% a 5a pide ≤ $2,230.00; hoy $1,918.83 (retorno esperado 15%)
- **Balance usado:** deuda neta 3,843 M$ · caja 2,713 M$ · acciones 21.2M · dilución total 0.0 · cargas de factor {'idiosincratico': 1.0, 'costo_de_capital': 0.5}
  - Ajuste pasivo_tipo_deuda 590 M$ (aplicado): Holdbacks de adquisiciones (pagos diferidos por negocios ya comprados), no incluidos en la deuda del pack
  - Ajuste pasivo_tipo_deuda 221 M$ (aplicado): Contingent consideration (earn-outs) a valor razonable, no incluida en la deuda del pack
  - Ajuste caja_adicional 663 M$ (NO aplicado: sube el valor sin respaldo verificable (Verificador)): RECLASIFICACIÓN (no es caja): participación atribuible (60,65%) en Asseco a valor de mercado ($1.093M), activo no operativo fuera del EBITDA (método de la participación). El schema no tiene un tipo 'activo no operativo'.
  - Ajuste caja_adicional 106 M$ (NO aplicado: sube el valor sin respaldo verificable (Verificador)): RECLASIFICACIÓN (no es caja): participación de 12,7% en Sabre a valor de mercado, activo no operativo fuera del EBITDA
- **Falsador principal:** Revenue FY2027 (pack `revenue`) < $14.500M: la reinversión + el orgánico dejaron de componer (DURO, SALIDA, vence 2028-03-31) — 3 falsadores en total
- **Notas del Verificador / motor:**
  - central c2: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
  - central c3: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
  - central c4: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
  - calibración bull (D3): ancla 'gr_sales_20_5y' no verificada contra la fuente — informa, no gatea
  - respaldo de las probabilidades: bull 22% = tasa base gr_sales_20_5y (12%, fila sin verificar) + traslado explicado · base 55% = juicio fundamentado · bear 23% = juicio fundamentado
  - ajuste de balance 'Holdbacks de adquisiciones (pagos diferidos por negocios ya comprados)' aplicado (es conservador) pero sin respaldo pleno: fuente media_o_busqueda
  - ajuste de balance 'Contingent consideration (earn-outs) a valor razonable, no incluida en' aplicado (es conservador) pero sin respaldo pleno: fuente media_o_busqueda
  - ajuste de balance 'RECLASIFICACIÓN (no es caja): participación atribuible (60,65%) en Ass' (caja adicional) NO aplicado: fuente media_o_busqueda
  - ajuste de balance 'RECLASIFICACIÓN (no es caja): participación de 12,7% en Sabre a valor ' (caja adicional) NO aplicado: fuente media_o_busqueda
- **Memo completo:** anexo de memos (data/goteo/cola/CSU.TO-7a5187cdb2f0/memo.md)

### APLD — COMPRA · VIGENTE · retorno esperado +15.4% a 5a · E[V] $21.84 vs precio $10.68 · clase satelite · veredicto ingesta pass

- **Tesis:** APLD desarrolla y alquila campus de datacenters de IA con potencia contratada en North Dakota y Louisiana, con leases take-or-pay de 15-18 años donde el inquilino paga el fit-out. Tiene 1.560 MW firmados ($35,7B de pagos mínimos en el 10-Q más ~$5,3B del lease de nov), ~75% con contraparte IG, pero el inquilino de PF1 es CoreWeave (~27% del NOI estabilizado). Su ventaja es la potencia interconectada y la ejecución de obra; no tiene costo de capital de REIT y todo el flujo se reinvierte en obra financiada con deuda y preferido.
- **Vista propia vs consenso:** El contratado IG cubre ~0,64-0,72 del costo total y el E[V] (~$21,8) es ~2x el precio, pero es un residual de alta varianza con bear de cero: lo deciden el crédito de CoreWeave y el costo del próximo financiamiento, no la demanda de MW.
- **Consenso que lee:** El precio (−79% desde el máximo) descuenta un evento de crédito de neocloud más una espiral de dilución; Morgan Stanley $22 Equal Weight por dilución y costo de deuda; los targets viejos estaban en $39-57.
- **Escenarios:** bull p=0.15 → $46.53 (memo $46.53); base p=0.55 → $27.01 (memo $27.01); bear p=0.3 → $0.00
- **Exige el precio:** rendir 15% a 5a pide ≤ $10.86; hoy $10.68 (retorno esperado 15%)
- **Balance usado:** deuda neta 5,085 M$ · caja 3,250 M$ · acciones 321.6M · dilución total 0.59 · cargas de factor {'ai_datacenter_capex': 1.0, 'costo_de_capital': 0.5}
  - Ajuste pasivo_tipo_deuda 2,011 M$ (aplicado): Preferido de MAM en TopCo 2 (redeemable NCI, 12,75% PIK, MOIC mín. 1,80x, senior al común)
  - Ajuste pasivo_tipo_deuda 345 M$ (aplicado): Costos de emisión diferidos netados de la deuda (el pack usa deuda neta de costos, no el principal)
  - Ajuste pasivo_tipo_deuda 46 M$ (aplicado): Leasing financiero (corriente $43,49M + LP $2,457M)
  - Ajuste pasivo_tipo_deuda 56 M$ (aplicado): Preferida Serie E-1 (temporary equity)
  - Ajuste caja_adicional 300 M$ (aplicado): Serie G girada después del cierre del 10-Q (PEPA: $1.165M usados al 31-ago vs $1.465M al 24-nov) y sus acciones
  - Ajuste activo_no_operativo 500 M$ (aplicado): Participación en ChronoScale (CHRN, 85,6%) valuada con ~50% de descuento sobre el mercado
- **Falsador principal:** Acciones en circulación (shares_outstanding) mayores a 410.000.000 antes del 2027-12-31 (base ~385-397M con Serie G a ~$12; bear ≥415M con Serie G a ~$5,5). (DURO, RECORTE_50, vence 2027-12-31) — 4 falsadores en total
- **Notas del Verificador / motor:**
  - puente↔memo: el puente difiere >5% del valor del memo en bull +17% (puente $54.40 vs memo $46.53), base +16% (puente $31.46 vs memo $27.01) → la ficha valúa cada escenario con el MENOR de los dos (nunca más optimista que el memo); posible insumo perdido o duplicado en la extracción
  - zona COMPRA (retorno esperado 15.4%) con la lectura conservadora · solo puente: COMPRA (19.0%) · solo memo: COMPRA (15.4%) — la diferencia no cambia la zona
  - calibración bull (D3): ancla 'mega_ontime_onbudget' no verificada contra la fuente — informa, no gatea
  - respaldo de las probabilidades: bull 15% = tasa base mega_ontime_onbudget (8%, fila sin verificar) + traslado explicado · base 55% = juicio fundamentado · bear 30% = juicio fundamentado
  - balance: el pack tiene 8-K posteriores a su último XBRL (2026-11-24, 2026-12-14), pero el deep del 2026-12-23 los leyó y los reconcilió (citados en el memo/fuentes; ver ajustes de balance) → no bloquea
- **Memo completo:** anexo de memos (data/goteo/cola/APLD-f5bc6a19cacd/memo.md)

### GNRC — MANTENER · VIGENTE · retorno esperado +9.9% a 3a · E[V] $294.02 vs precio $221.53 · clase core · veredicto ingesta pass

- **Tesis:** Líder en generadores standby residenciales (Adj. EBITDA 27% en 3T26, penetración ~6,75% en EE.UU.) que entra a data centers como integrador de gensets de 2,25-3,25 MW con motor de terceros (Baudouin M55) en un mercado restringido en oferta [10-Q 3T26; StorageReview, vigencia no comprobada]. Captura volumen mientras los incumbentes (Caterpillar, Cummins, Rolls-Royce/mtu, Kohler) están vendidos, pero no controla el motor: el C&I corre a 12,5% de margen y la guía de margen bruto 4T26 (37-38%) cae por mix — el data center diluye. Posición relativa en cuota no determinable con datos públicos; reinv
- **Vista propia vs consenso:** No difiero en la rampa 2027 (mi base $6.750M, apenas menor). Difiero en el margen (integrador sin motor propio; C&I 12,5% y margen bruto 4T 37-38% → el DC diluye), en la durabilidad 2028-29 (capacidad de la industria + digestión) y en el múltiplo terminal (uso Cummins, 12x).
- **Consenso que lee:** Consenso 2027: ventas $6.932M (+40%), EPS ajustado $14,11, precio objetivo medio $289 (18 analistas); el mercado ya descuenta la rampa de data center y paga algo entre Cummins (12,3x) y Vertiv (21,8x).
- **Escenarios:** bull p=0.2 → $451.88; base p=0.5 → $320.79; bear p=0.3 → $144.16
- **Exige el precio:** rendir 12% a 3a pide ≤ $209.28; hoy $221.53 (retorno esperado 10%)
- **Balance usado:** deuda neta 940 M$ · caja 394 M$ · acciones 59.0M · dilución total 0.012 · cargas de factor {'ai_datacenter_capex': 1.0, 'costo_de_capital': 0.5, 'politica_industrial_us': 0.5}
  - Ajuste pasivo_tipo_deuda 118 M$ (aplicado): Préstamos de corto plazo ($53,1M) + leasing financiero ($91,0M) + otros ($4,4M) neto de OID: deuda de balance $1.333.612.000 vs $1.215.536.000 del pack
- **Falsador principal:** Si las ventas FY2027 (10-K) son menores a $6.100M, la rampa de data center 2027 no llegó a ~$1.700M y el camino base/bull queda descartado. (DURO, RECORTE_50, vence 2028-02-29) — 3 falsadores en total
- **Notas del Verificador / motor:**
  - calibración bull (D3): ancla 'gr_sales_20_3y' no verificada contra la fuente — informa, no gatea
  - respaldo de las probabilidades: bull 20% = tasa base gr_sales_20_3y (22%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 30% = juicio fundamentado
  - mid-cycle ebitda $1,190M SUPERA el récord histórico $813M de la serie — no es normalización sino expansión (revisar)
- **Memo completo:** anexo de memos (data/goteo/cola/GNRC-949158c0fb86/memo.md)

### VICR — MANTENER · VIGENTE · retorno esperado +9.5% a 3a · E[V] $174.21 vs precio $132.67 · clase satelite · veredicto ingesta pass

- **Tesis:** Módulos de potencia propios (VPD/current multipliers para procesadores de IA, fab propia en Andover) + licencias de patentes: margen bruto de producto ~52% y regalías ~100% (menos ~20% de honorarios legales) [10-Q 3T26]. Captura valor si sus patentes VPD se sostienen frente a MPS/Infineon/Delta (ITC 337-TA-1484 y 1526); si caen, la renta se la llevan los proveedores de escala (MPWR revenue TTM $3,74B). Concentración extrema (mayoría de Advanced Products de uno o pocos clientes [10-K FY2025]) e historia de pérdida de diseño en 2023-24 (ventas −11,4%, acción −81% hasta $30,90). Reinversión: Fab-
- **Vista propia vs consenso:** Más bajista que el consenso en 2027 ($840M): Fab-1 al tope hasta la rampa de Fab-2 en 2028 y regalías desde el piso de $43M/trim, no desde el pico del 3T. Contra el PRECIO sin diferencia material (E[V] rinde ~9,5%/año); difiero en el ancho del bear: el mercado trata las regalías como recurrentes y yo pondero 25% a que la IP no se sostenga.
- **Consenso que lee:** El consenso (3 analistas) espera revenue 2027 $924M (+44%, rango $830-977M) y EPS $6,07; el precio ($132,67, −65% del máximo, ~22x ese EPS) ya incorpora escepticismo tras el de-rating de hardware de IA.
- **Escenarios:** bull p=0.2 → $339.64; base p=0.55 → $176.92; bear p=0.25 → $35.90
- **Exige el precio:** rendir 15% a 3a pide ≤ $114.55; hoy $132.67 (retorno esperado 10%)
- **Balance usado:** deuda neta -513 M$ · caja 513 M$ · acciones 46.1M · dilución total 0.0624 · cargas de factor {'ai_datacenter_capex': 1.0, 'cadena_semis': 0.5}
- **Falsador principal:** Op. income GAAP FY2027 (XBRL OperatingIncomeLoss del 10-K FY2027) menor a $230M: base ~$291M, bull ~$330M, bear ~$200M; el consenso (EPS $6,07) implica ~$345M. (DURO, SALIDA, vence 2028-03-15) — 4 falsadores en total
- **Notas del Verificador / motor:**
  - central c7: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
  - calibración bull (D3): ancla 'tech_leader_captura' no verificada contra la fuente — informa, no gatea
  - respaldo de las probabilidades: bull 20% = tasa base tech_leader_captura (25%, fila sin verificar) + traslado explicado · base 55% = juicio fundamentado · bear 25% = juicio fundamentado
  - mid-cycle ebitda $220M SUPERA el récord histórico $103M de la serie — no es normalización sino expansión (revisar)
  - conteo de acciones reconciliado por CLASE: portada 46.1M (CommonStock 34,430,882 + CommonClassB 11,717,718) ≈ market cap/precio 46.1M; el feed (34.4M) reporta una sola clase → se usa la suma
- **Memo completo:** anexo de memos (data/goteo/cola/VICR-56213c39146c/memo.md)

### TMDX — MANTENER · VIGENTE · retorno esperado +9.4% a 5a · E[V] $150.81 vs precio $96.42 · clase satelite · veredicto ingesta pass

- **Tesis:** Perfusión normotérmica portátil multi-órgano (OCS, única con PMA de la FDA para hígado/corazón/pulmón) cobrada por caso, más el NOP en EE.UU. (procuración + logística aérea con 22 aviones); producto con margen bruto 79% y servicio 32% [10-Q 3T26]. Es en los hechos una franquicia de hígado: 79% del revenue de trasplantes del 9M26, con OrganOx (comprada por Terumo en oct-2025) y la perfusión regional normotérmica como contrafácticos [10-K FY2025]. La captura de valor viene de integrar dispositivo + servicio clínico + logística; no hay dato público de cuota por órgano 2026 y, según el call (agreg
- **Vista propia vs consenso:** Sin diferencia material en ventas (mi base 2027 $890M, −1,5%). Difiero en la estructura de capital y la conversión a caja: el EV económico es $3.756M (leasing del HQ + notas), el FCF TTM rinde ~1,3% y el campus de ~$600M más las notas 2028 se comen el flujo hasta 2030; y en la calidad del crecimiento (casos 'modestos', revenue empujado por servicio por caso). Con eso el retorno esperado es ~9%/año, no 15%.
- **Consenso que lee:** 13 analistas, 'Buy', precio objetivo promedio $106,82; ventas 2027 $903,9M (+17,8%) y EPS 2027 $2,39 (S&P Global vía StockAnalysis, 16-dic-2026): el mercado paga un crecimiento de ~18% sostenido y ve el balance como neto de caja.
- **Escenarios:** bull p=0.2 → $296.17; base p=0.5 → $157.27; bear p=0.3 → $43.14
- **Exige el precio:** rendir 15% a 5a pide ≤ $74.98; hoy $96.42 (retorno esperado 9%)
- **Balance usado:** deuda neta 373 M$ · caja 204 M$ · acciones 34.7M · dilución total 0.075 · cargas de factor {'regulatorio_salud': 1.0, 'costo_de_capital': 0.5}
  - Ajuste caja_adicional 288 M$ (aplicado): Caja disponible al 30-sep-2026 que el pack no ve (el pack usa liquidez $204,5M de un tag de 2022)
  - Ajuste pasivo_tipo_deuda 352 M$ (aplicado): Pasivo por leasing financiero del nuevo HQ (opción de compra $374,6M razonablemente cierta)
  - Ajuste pasivo_tipo_deuda 5 M$ (aplicado): Principal de las notas convertibles 2028 por encima del valor en libros
- **Falsador principal:** Revenue FY2027 (XBRL Revenues del 10-K FY2027) menor a $845M (base $890M, bull $905M, bear $830M; consenso $903,9M). (DURO, SALIDA, vence 2028-03-15) — 4 falsadores en total
- **Notas del Verificador / motor:**
  - calibración bull (D3): ancla 'gr_sales_20_5y' no verificada contra la fuente — informa, no gatea
  - respaldo de las probabilidades: bull 20% = tasa base gr_sales_20_5y (12%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 30% = juicio fundamentado
- **Memo completo:** anexo de memos (data/goteo/cola/TMDX-1b30280d3c31/memo.md)

### AAOI — MANTENER · VIGENTE · retorno esperado +8.3% a 3a · E[V] $40.22 vs precio $31.65 · clase satelite · veredicto ingesta pass

- **Tesis:** Fabricante verticalmente integrado (láseres propios en Texas) de transceptores 400G/800G/1.6T para IA (58% del revenue 3T26) y equipos CATV (41%) [10-Q 3T26]. Captura menos renta que el hyperscaler (precios máximos en los LTA), los dueños de DSP/InP y los líderes chinos: margen bruto non-GAAP 28,7% y bajando vs margen neto ~31% de Innolight [Yahoo, vigencia no comprobada]; sus ventajas son fabricar en EE.UU. y contratos plurianuales con mínimos. Concentración extrema (top-10 = 99%; top-3 41/28/23%) y la tesis depende más del ciclo de capex de IA que de un moat; reinvierte ~$2.500M en capacidad
- **Vista propia vs consenso:** Más bajista que el consenso en 2027 ($2.100M: las demoras de energía y DSP ya movieron la guía 4T) y sobre todo por acción (FCF −$1.186M en 9 meses, autorizado a 200M). Contra el PRECIO, sin diferencia material: mi E[V] $40,22 rinde ~8%/año; el precio pondera razonablemente el riesgo de otro 2018.
- **Consenso que lee:** El consenso (6 analistas) espera ventas 2027 de $2.410M (rango $1.920-2.960M) y EPS non-GAAP $3,50; el precio ($31,65, ~9x ese EPS, −86,5% del máximo) ya descuenta mucho escepticismo por dilución y ciclo.
- **Escenarios:** bull p=0.2 → $83.61; base p=0.5 → $45.29; bear p=0.3 → $2.85
- **Exige el precio:** rendir 15% a 3a pide ≤ $26.45; hoy $31.65 (retorno esperado 8%)
- **Balance usado:** deuda neta -483 M$ · caja 8 M$ · acciones 90.8M · dilución total 0.03 · cargas de factor {'ai_datacenter_capex': 1.0, 'costo_de_capital': 0.5, 'cadena_semis': 0.5}
  - Ajuste caja_adicional 597 M$ (aplicado): Caja y equivalentes del 10-Q que el pack no ve (su liquidez de $8,189M es un tag de 2015)
  - Ajuste caja_adicional 26 M$ (aplicado): Remanente del tercer ATM liquidado después del cierre (acciones ya incluidas en el conteo de portada)
  - Ajuste pasivo_tipo_deuda 52 M$ (aplicado): Bank acceptance payable (financiamiento bancario que el pack no cuenta como deuda)
- **Falsador principal:** Revenue FY2027 (XBRL del 10-K FY2027) menor a $1.850M: base $2.100M, bull $2.450M, bear ~$1.800M; mínimo contractual del LTA #2 ~$1.500M de 800G en 2027. (DURO, SALIDA, vence 2028-03-15) — 4 falsadores en total
- **Notas del Verificador / motor:**
  - central c5: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
  - calibración bull (D3): ancla 'gr_sales_20_3y' no verificada contra la fuente — informa, no gatea
  - respaldo de las probabilidades: bull 20% = tasa base gr_sales_20_3y (22%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 30% = juicio fundamentado
  - mid-cycle ebitda $300M SUPERA el récord histórico $19M de la serie — no es normalización sino expansión (revisar)
- **Memo completo:** anexo de memos (data/goteo/cola/AAOI-02bb6dcd9390/memo.md)

### ENS — RECORTE · VIGENTE · retorno esperado +7.5% a 3a · E[V] $165.51 vs precio $133.09 · clase core · veredicto ingesta pass

- **Tesis:** Fabricante de baterías industriales (plomo TPPL/VRLA y litio) y sistemas de energía en 3 segmentos: NIS (telecom/data center, FY26 $1,7B, margen op. ajustado ~8,8%), IMS (material handling, $1,7B, ~10,3%) y PPS (defensa, $358M, ~17,6%) [Investor Day jun-2026]. En data center el OEM del UPS captura la renta (Vertiv: margen op. 21%, 21,8x EV/EBITDA) y ENS se parece al par de batería GS Yuasa (margen 10,3%, 6,4x) [StockAnalysis 23-dic-2026]; su ventaja es escala, servicio y manufactura en EE.UU., que habilita el crédito 45X (~$180M/año, se extingue 2030-32). Riesgo de oferta: sustitución por liti
- **Vista propia vs consenso:** Sin diferencia material en las ganancias de corto plazo (mi base ≈ consenso). Difiero en la lectura del precio: ~37% del EPS ajustado es el crédito 45X que la ley extingue en 2030-2032; ex-45X ENS cotiza a ~9,5x EBITDA core / ~16x P/E core, cerca de su múltiplo normal para un negocio que crece 3-5%. El −45% deshizo un re-rating de "AI power", no creó margen de seguridad.
- **Consenso que lee:** El consenso proyecta EPS ajustado FY27 ~$13,15 (ventas $3,85B) y FY28 ~$13,8, y el precio objetivo promedio es $231,98 (StockAnalysis, 13-nov-2026): trata el P/E forward ~10x como barato tras la caída de −45%.
- **Escenarios:** bull p=0.2 → $238.91; base p=0.5 → $180.53; bear p=0.3 → $91.54
- **Dividendos por acción en el horizonte:** {'bull': 3.9341, 'base': 3.9341, 'bear': 3.9341}
- **Exige el precio:** rendir 12% a 3a pide ≤ $117.80; hoy $133.09 (retorno esperado 8%)
- **Balance usado:** deuda neta 859 M$ · caja 276 M$ · acciones 35.6M · dilución total 0.045 · cargas de factor {'politica_industrial_us': 1.0, 'ai_datacenter_capex': 0.5, 'ciclo_defensa': 0.5}
  - Ajuste pasivo_tipo_deuda 320 M$ (aplicado): Compra comprometida de Ultralife (tender a $16/acción, EV ~$320M incl. deuda neta asumida), financiada con caja; posterior al cierre del 4-oct-2026
- **Falsador principal:** Operating income GAAP del FY2028 (12 meses al 31-mar-2028) < $400M: el camino base (~$559M) y bull (~$590M) quedan descartados. (DURO, RECORTE_50, vence 2028-05-31) — 4 falsadores en total
- **Notas del Verificador / motor:**
  - calibración bull (D3): ancla 'margin_expand_5y' no verificada contra la fuente — informa, no gatea
  - respaldo de las probabilidades: bull 20% = tasa base margin_expand_5y (20%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 30% = juicio fundamentado
- **Memo completo:** anexo de memos (data/goteo/cola/ENS-e63fe2d3fc1d/memo.md)

### IESC — RECORTE · VIGENTE · retorno esperado +7.4% a 3a · E[V] $216.45 vs precio $174.91 · clase satelite · veredicto ingesta pass

- **Tesis:** Contratista eléctrico/tecnológico y fabricante de equipos a medida (gabinetes de generadores, bus duct) para data centers, más Residential en contracción y, desde el 5-oct-2026, DBM Global (acero estructural, ventas TTM $1.636M, margen operativo ~6,6%) [10-K FY2026; 8-K/A 17-dic-2026]. Captura una renta de escasez de mano de obra calificada y capacidad de fabricación, no de propiedad intelectual: ventaja real pero cíclica, con la oferta respondiendo (el propio IES compró Gulf Island, WHF y DBM). Margen operativo 13,5% en FY26, intermedio entre EMCOR (9,9%) y Comfort/Sterling (16,8%/18,6%) [sto
- **Vista propia vs consenso:** Sin diferencia material en FY27 (mi base: ventas $6.850M, EPS ~$12,65). Más bajista que los analistas en FY28-29 (EBITDA plano en $800M) y con un bear de 30% por la moratoria. Frente al PRECIO, sin diferencia material: es beta del ciclo de data centers, no alpha.
- **Consenso que lee:** Consenso de 2 analistas (stockanalysis, 8-dic-2026): FY27 ventas $7.050M y EPS ajustado $12,14; FY28 $7.810M y $14,75 (+21%); precio objetivo promedio $316. El precio de mercado (8,75x EBITDA pro forma, 14,4x P/E FY27) descuenta en cambio EBITDA plano.
- **Escenarios:** bull p=0.2 → $370.16; base p=0.5 → $228.09; bear p=0.3 → $94.58
- **Exige el precio:** rendir 15% a 3a pide ≤ $142.32; hoy $174.91 (retorno esperado 7%)
- **Balance usado:** deuda neta 40 M$ · caja 0 M$ · acciones 39.9M · dilución total 0.01 · cargas de factor {'ai_datacenter_capex': 1.0, 'politica_industrial_us': 0.5, 'costo_de_capital': 0.5}
  - Ajuste caja_adicional 119 M$ (aplicado): Caja pro forma post-cierre de DBM al 30-sep-2026 ($194,9M, EX-99.3) que el pack no ve (usa liquidez rancia de 2023, $75,77M)
  - Ajuste activo_no_operativo 289 M$ (aplicado): Cartera de acciones cotizantes (marketable equity securities, Level 1) a valor razonable
  - Ajuste activo_no_operativo 88 M$ (aplicado): Participación 12,5% en Jett Texas Company LLC (método de participación) a valor de libros
  - Ajuste caja_no_disponible 87 M$ (aplicado): Recompras posteriores al balance: 350.000 acciones a $248,00 (1-oct a 19-nov-2026), ya fuera del conteo
- **Falsador principal:** Resultado operativo GAAP del FY2027 (XBRL OperatingIncomeLoss del 10-K FY2027) menor a $600M. Mi base FY27 da ~$695M y mi bear ~$545M; el FY26 sin DBM fue $605,7M → con DBM sumada, quedar debajo de $600M descarta el camino base. (DURO, RECORTE_50, vence 2027-11-30) — 3 falsadores en total
- **Notas del Verificador / motor:**
  - deuda del inventario del Analista ($525M) >20% sobre la del pack ($35M): los instrumentos citan el filing → se usó la del filing (la mayor, conservadora); el pack estaba atrasado
  - las salidas de caja declaradas ($87M) superan la caja del pack: el excedente ($11M) se financió con deuda → entra como deuda neta
  - calibración bull (D3): ancla 'margin_expand_5y' no verificada contra la fuente — informa, no gatea
  - respaldo de las probabilidades: bull 20% = tasa base margin_expand_5y (20%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 30% = juicio fundamentado
- **Memo completo:** anexo de memos (data/goteo/cola/IESC-a7533cce6dee/memo.md)

### ZETA — RECORTE · EN_REVISION · retorno esperado +7.2% a 5a · E[V] $53.86 vs precio $38.05 · clase satelite · veredicto ingesta review

- **Tesis:** Plataforma de marketing basada en datos (ZMP + Data Cloud de identidad propia + AthenaOS) que cobra suscripción, uso y servicios; híbrido software+media con margen bruto ex-D&A ~60% y 29% del revenue "integrated platform" (3T26, 10-Q). El valor se captura en el presupuesto de marketing del cliente vía dato propio + IA; compite contra dueños de canal y clouds integrados (Salesforce compra Braze por ~$5,66B de EV, oct-2026, 8-K de Braze) — no hay cuello, la ventaja es dato + switching cost, durabilidad media por regulación de privacidad. Crece ~27-30% orgánico (FY24-3T26, definición de la empres
- **Vista propia vs consenso:** Sin diferencia en FY27 (base $2.420M). Difiero en que el valor POR ACCIÓN compone más lento que el FCF headline (SBC ~10% de ventas + M&A en acciones diluyen ~3-4%/año brutos), en que el crecimiento post-2027 está más apoyado en M&A de lo que sugiere el "orgánico", y en que el re-rating de 2,0x a 4,3x ventas forward ya pagó buena parte del bull.
- **Consenso que lee:** El consenso (S&P Global: FY27 $2,39B = guía, EPS non-GAAP $1,39, precio objetivo medio $43,29) y el precio (18x EBITDA ajustado y 27x FCF FY27) descuentan que el ~20% orgánico y la expansión de margen siguen, con múltiplo de software de calidad.
- **Escenarios:** bull p=0.2 → $92.91; base p=0.5 → $59.29; bear p=0.3 → $18.77
- **Exige el precio:** rendir 15% a 5a pide ≤ $26.78; hoy $38.05 (retorno esperado 7%)
- **Balance usado:** deuda neta 145 M$ · caja 152 M$ · acciones 262.9M · dilución total 0.19 · cargas de factor {'costo_de_capital': 1.0}
  - Ajuste pasivo_tipo_deuda 53 M$ (aplicado): Pasivos de adquisición (earn-outs de LiveIntent, valor razonable Level 3)
  - Ajuste caja_no_disponible 175 M$ (aplicado): Efectivo pagado por Tealium al cierre (salida de caja posterior al balance)
  - Ajuste caja_no_disponible 8 M$ (aplicado): Efectivo pagado por Senso Agentic (salida de caja posterior al balance)
  - Ajuste caja_no_disponible 6 M$ (aplicado): Efectivo pagado por Digital Audience (salida de caja posterior al balance)
- **Falsador principal:** Si el revenue FY2027 es menor a $2.300M, el camino base (≥$2.390M, = guía y consenso) queda descartado (DURO, SALIDA, vence 2028-03-15) — 3 falsadores en total
- **Motivos de EN_REVISION:** acciones feed (239.3M) vs XBRL (510.9M) difieren >25% | conteo de acciones no reconciliado: market_cap/precio implica 262.9M vs 239.3M del conteo (9%; ¿dual-class o conteo XBRL viejo?) → se usó el implícito
- **Notas del Verificador / motor:**
  - central c4: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
  - calibración bull (D3): ancla 'gr_sales_20_5y' no verificada contra la fuente — informa, no gatea
  - respaldo de las probabilidades: bull 20% = tasa base gr_sales_20_5y (12%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 30% = juicio fundamentado
  - mid-cycle revenue $3,751M SUPERA el récord histórico $1,305M de la serie — no es normalización sino expansión (revisar)
  - balance: el pack tiene 8-K posteriores a su último XBRL (2026-12-02, 2026-12-08), pero el deep del 2026-12-23 los leyó y los reconcilió (citados en el memo/fuentes; ver ajustes de balance) → no bloquea
- **Memo completo:** anexo de memos (data/goteo/cola/ZETA-61f70020b76e/memo.md)

### EXE — RECORTE · VIGENTE · retorno esperado +7.1% a 3a · E[V] $105.44 vs precio $85.89 · clase satelite · veredicto ingesta pass

- **Tesis:** Mayor productor de gas de EE.UU. (7,54 Bcfe/d en 3T26, 92% gas; Haynesville + Appalachia) [10-Q 3T26]; tomador de precio que gana el spread entre HH − ~$0,20 y un costo caja de ~$1,40/Mcfe (GP&T $0,98 en alza, sin midstream propio). Ventaja = escala, inventario (25,9 Tcfe probadas, ~9,5 años R/P, 10-K FY25), Haynesville cerca del LNG del Golfo, grado inversión y marketing (Twin Eagle, sep-2026); NO es el de menor costo: breakeven ~$2,80 con dividendo vs EQT <$2 [Finviz/Enverus, oct-2026, definiciones distintas]. La oferta responde: EIA ve producción 118,7 Bcf/d en 2027 vs LNG 19,2 Bcf/d → HH 2
- **Vista propia vs consenso:** Mi EPS 2027 base (~$5,2) está muy debajo del consenso, que parece rancio frente al strip. Frente al precio no difiero en dirección: difiero en ASIMETRÍA — el bear (gas $2,3-2,4 dos años, frecuencia histórica ~20%) vale −68% por el costo fijo de transporte, y el valor esperado (+25% a 3 años, CAGR 7,7%; ~10,5% con dividendos) no paga el riesgo de un satélite.
- **Consenso que lee:** Sell-side en Buy con objetivos ~$123-130 y EPS 2027 ~$8,1 (agregadores, fechas no verificadas); el precio ($81,83, 4,1x TTM, ~5,0x 2027E) ya descuenta un 2027 débil (Cal-27 $2,91) y escepticismo sobre el strip largo ($3,55-3,64).
- **Escenarios:** bull p=0.2 → $184.94; base p=0.55 → $111.94; bear p=0.25 → $27.55 (memo $25.90)
- **Dividendos por acción en el horizonte:** {'bull': 7.4213, 'base': 7.4213, 'bear': 5.1338}
- **Exige el precio:** rendir 15% a 3a pide ≤ $69.33; hoy $85.89 (retorno esperado 7%)
- **Balance usado:** deuda neta 5,475 M$ · caja 118 M$ · acciones 231.0M · dilución total 0.007 · cargas de factor {'precio_commodity': 1.0, 'ai_datacenter_capex': 0.5}
  - Ajuste pasivo_tipo_deuda 86 M$ (aplicado): Cesión de cuentas a cobrar de Twin Eagle (MUFG), registrada en otros pasivos corrientes; la empresa la incluye en su deuda neta
- **Falsador principal:** Si el flujo operativo (OCF) FY2027 es < $3.800M, la normalización del gas no ocurre y el bear se materializa (base ≈$4.330M, bull ≈$5.030M, bear ≈$3.490M; hoy OCF FY2025 $4.575M). (BLANDO, RECORTE_50, vence 2028-03-15) — 3 falsadores en total
- **Notas del Verificador / motor:**
  - puente↔memo: el puente difiere >5% del valor del memo en bear -13% (puente $22.41 vs memo $25.90) → la ficha valúa cada escenario con el MENOR de los dos (nunca más optimista que el memo); posible insumo perdido o duplicado en la extracción
  - zona RECORTE (retorno esperado 5.0%) con la lectura conservadora · solo puente: RECORTE (5.0%) · solo memo: RECORTE (6.2%) — la diferencia no cambia la zona
  - calibración bull (D3): bull sin ancla empírica (sin_muestra): juicio del analista, no calibrable
  - respaldo de las probabilidades: bull 20% = juicio fundamentado · base 55% = juicio fundamentado · bear 25% = juicio fundamentado
  - balance: el pack tiene 8-K posteriores a su último XBRL (2026-11-20), pero el deep del 2026-12-22 los leyó y los reconcilió (citados en el memo/fuentes; ver ajustes de balance) → no bloquea
- **Memo completo:** anexo de memos (data/goteo/cola/EXE-498c76b103ef/memo.md)

### CARR — RECORTE · VIGENTE · retorno esperado +6.9% a 3a · E[V] $60.94 vs precio $49.87 · clase core · veredicto ingesta pass

- **Tesis:** Fabricante global de climatización (residencial/light commercial con ~un tercio del mercado residencial de EE.UU. según el CEO, Viessmann en Europa, HVAC comercial/chillers/CDUs, BMS, aftermarket y refrigeración de transporte); el moat es canal, marcas y escala, no tecnología. Data centers son ~$2B de ~$24B de ventas 2026 (~8%, ≥$3B en 2027 con un LTA de >$3B con mínimos de volumen): NO es un pure play del cuello dc_thermal. Evidencia en contra de la ventaja: margen de CSA ~19% en 2026 vs 23,2% en 9M25 por precio 'lower-than-expected' frente a aranceles/insumos, impairment de $3.100M en Viessm
- **Vista propia vs consenso:** Sin diferencia material en 2027 (mi base: ventas $25,2B, EPS ~$3,06, ~3% debajo). Difiero de los precios objetivo: con ~$800M de inflación de insumos en 2027 y precio/costo neutro el margen no se recupera y el valor a 3 años es ~$58 ex-dividendo (E[V] ~5-7%/año). Frente al PRECIO, sin diferencia material: es beta del ciclo HVAC, no alpha.
- **Consenso que lee:** Consenso (stockanalysis, 18-dic-2026): ventas 2027 $25,32B (+6,3%) y EPS $3,15 (+10%), precio objetivo promedio $63,87 (+28%, 26 analistas, 'Buy'); a 15,8x P/E NTM el precio ya castigó (−35%) margen y riesgo de contenido de chillers.
- **Escenarios:** bull p=0.2 → $82.92; base p=0.52 → $63.47; bear p=0.28 → $40.53
- **Dividendos por acción en el horizonte:** {'bull': 3.0556, 'base': 2.9945, 'bear': 2.9334}
- **Exige el precio:** rendir 12% a 3a pide ≤ $43.38; hoy $49.87 (retorno esperado 7%)
- **Balance usado:** deuda neta 11,926 M$ · caja 1,354 M$ · acciones 818.2M · dilución total 0.005 · cargas de factor {'costo_de_capital': 1.0, 'ai_datacenter_capex': 0.5, 'precio_commodity': 0.5}
  - Ajuste pasivo_tipo_deuda 1,236 M$ (aplicado): Interés minoritario (NCI) a valor económico (~12x la ganancia neta minoritaria de $103M de FY2025)
  - Ajuste pasivo_tipo_deuda 570 M$ (aplicado): Pasivo AFFF/KFI por acuerdos de litigio ($67M corriente + $503M largo plazo; recupero de seguros no registrado)
- **Falsador principal:** Operating income GAAP FY2027 (XBRL OperatingIncomeLoss del 10-K FY2027) menor a $2.450M (base 2027 ~$2.650M; bear 2027 ~$2.335M; FY2025 real $2.172M, FY2024 $2.646M). Un nuevo impairment no-caja de CSE también lo dispararía: el PM debe leerlo como señal económica de Europa. (DURO, RECORTE_50, vence 2028-02-28) — 3 falsadores en total
- **Notas del Verificador / motor:**
  - calibración bull (D3): ancla 'margin_expand_5y' no verificada contra la fuente — informa, no gatea
  - respaldo de las probabilidades: bull 20% = tasa base margin_expand_5y (20%, fila sin verificar) + traslado explicado · base 52% = juicio fundamentado · bear 28% = juicio fundamentado
  - balance: el pack tiene 8-K posteriores a su último XBRL (2026-11-04), pero el deep del 2026-12-22 los leyó y los reconcilió (citados en el memo/fuentes; ver ajustes de balance) → no bloquea
- **Memo completo:** anexo de memos (data/goteo/cola/CARR-3b73a9079e43/memo.md)

### STRL — RECORTE · VIGENTE · retorno esperado +5.7% a 3a · E[V] $348.97 vs precio $295.22 · clase satelite · veredicto ingesta pass

- **Tesis:** Contratista de site development y eléctrico (CEC) para data centers, fabs y manufactura: E-Infrastructure es 79% del revenue 9M26 con margen operativo 22,6% en el 3T26 (10-Q), más rutas (13%) y losas residenciales (8%). Captura valor por capacidad de ejecución a escala y relación repetida por fases con pocos clientes grandes (top-4 = 27% del segmento en 2025, 10-K), no por un cuello propio; la oferta responde vía M&A y entrada de contratistas regionales. El castigo es sectorial (IESC −57%, MTZ −59%, DY −69% desde máximos; Yahoo 2026-12-23, vigencia: hoy) y STRL es la más castigada (−71%) cotiz
- **Vista propia vs consenso:** Más bajista que el consenso en 2027 (base $5,55B con Birdsong, ~$5,30B sin él) por backlog firmado en baja (0,9x), peor conversión a caja y riesgo político; contra el PRECIO sin diferencia material (E[V] rinde ~5,7%/año). Difiero en el balance: el net cash de $122M es caja de JV (deuda neta económica ~$127,5M, ~$450M con Birdsong) y en la cola: el float de anticipos ($917M) convierte una baja de adjudicaciones en drenaje de caja.
- **Consenso que lee:** El consenso (10 analistas, Yahoo 2026-12-23) espera revenue 2027 $5,73B (+22%) y EPS ajustado $27,56, subiendo (era $25,40 hace 90 días); el precio (10,7x ese EPS, −71% del máximo) descuenta reversión del ciclo de data centers.
- **Escenarios:** bull p=0.2 → $629.23; base p=0.5 → $376.20; bear p=0.3 → $116.76
- **Exige el precio:** rendir 15% a 3a pide ≤ $229.46; hoy $295.22 (retorno esperado 6%)
- **Balance usado:** deuda neta 127 M$ · caja 17 M$ · acciones 30.5M · dilución total 0.02 · cargas de factor {'ai_datacenter_capex': 1.0, 'politica_industrial_us': 0.5, 'costo_de_capital': 0.5}
  - Ajuste caja_no_disponible 200 M$ (aplicado): Caja de joint ventures de construcción consolidadas (no disponible para el accionista de Sterling)
  - Ajuste pasivo_tipo_deuda 49 M$ (aplicado): Earn-outs de CEC y Stone Ridge (valor razonable al adquirir; máximos $80M y $15M)
- **Falsador principal:** Operating income GAAP FY2027 (XBRL OperatingIncomeLoss del 10-K FY2027) menor a $800M: FY2026 ~$850M, base FY2027 ~$980M, bull ~$1.150M, bear ~$740M; el consenso (EPS ajustado $27,56) implica ~$1,05B+. (DURO, SALIDA, vence 2028-03-15) — 3 falsadores en total
- **Notas del Verificador / motor:**
  - central c5: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
  - central c6: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
  - calibración bull (D3): ancla 'gr_sales_20_3y' no verificada contra la fuente — informa, no gatea
  - respaldo de las probabilidades: bull 20% = tasa base gr_sales_20_3y (22%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 30% = juicio fundamentado
  - mid-cycle ebitda $750M SUPERA el récord histórico $483M de la serie — no es normalización sino expansión (revisar)
- **Memo completo:** anexo de memos (data/goteo/cola/STRL-ba4222e524aa/memo.md)

### GLXY — RECORTE · VIGENTE · retorno esperado +5.5% a 3a · E[V] $11.25 vs precio $9.57 · clase satelite · veredicto ingesta pass

- **Tesis:** Tres negocios pegados en una Up-C (385,74M unidades): (a) Helios, desarrollador de data centers en West Texas con 526 MW de carga IT alquilados 100% a CoreWeave a 15 años (133 MW entregados; adjusted EBITDA del segmento $69M en el 3T26, margen ~87%) [10-Q 3T26]; (b) una financiera cripto (trading, préstamos, asset management) cíclica, con adjusted EBITDA de $2M (FY23), $113M (FY24), $247M récord (FY25) y −$39M (9m26) [EX-99.3]; (c) una cartera propia de ~$1.700M neta que domina el resultado GAAP. La ventaja de Helios es energía aprobada en ERCOT (1,63 GW con Base Load confirmado el 17-dic-2026
- **Vista propia vs consenso:** El valor depende del crédito de CoreWeave y del costo de capital de Helios, no del precio de BTC. Pongo P(bear) en 30%, por debajo del ~40% del precio, pero el E[V] queda en $11,25 (CAGR ~5,5%), y difiero de los targets que ignoran la deuda al 9,875%, el capex pendiente y la concentración en un no-IG: no hay diferencia material con el precio que alcance para el hurdle.
- **Consenso que lee:** A $9,57 (−73%) GLXY cotiza como beta cripto más estrés de crédito neocloud; con mi bull/base el precio implica ~40% de probabilidad de pérdida casi total. Los targets de analistas (MS $27, Jefferies $29, Piper $24 en noviembre; Goldman $16 el 14-dic) siguen por encima del precio.
- **Escenarios:** bull p=0.15 → $27.73; base p=0.55 → $12.89; bear p=0.3 → $0.00
- **Exige el precio:** rendir 15% a 3a pide ≤ $7.40; hoy $9.57 (retorno esperado 6%)
- **Balance usado:** deuda neta 1,326 M$ · caja 5,981 M$ · acciones 385.7M · dilución total 0.05 · cargas de factor {'ai_datacenter_capex': 1.0, 'costo_de_capital': 0.5}
  - Ajuste pasivo_tipo_deuda 100 M$ (aplicado): Fallo BitGo (Delaware Chancery): daños por la fusión terminada en 2022, sin provisión en el 10-Q; intereses no cuantificados, no sumados
  - Ajuste pasivo_tipo_deuda 115 M$ (aplicado): Acuerdo LUNA con el NYAG (provisión descontada; $120M sin descontar, cuotas de $60M en 2027 y 2028)
  - Ajuste pasivo_tipo_deuda 155 M$ (aplicado): Tax Receivable Agreement
  - Ajuste caja_no_disponible 350 M$ (aplicado): Marca estimada del 4T26 sobre la cartera de Treasury & Corporate (BTC −46% entre el 30-sep y el 15-dic); ESTIMACIÓN del analista sobre la exposición neta de $1.700M
- **Falsador principal:** Unidades en circulación (Class A + Class B de la portada del 10-Q/10-K) > 430.000.000 antes del 2027-12-31 (hoy 385,7M): el financiamiento del plan salió por dilución forzada. (DURO, RECORTE_50, vence 2027-12-31) — 3 falsadores en total
- **Notas del Verificador / motor:**
  - calibración bull (D3): ancla 'mega_ontime_onbudget' no verificada contra la fuente — informa, no gatea
  - respaldo de las probabilidades: bull 15% = tasa base mega_ontime_onbudget (8%, fila sin verificar) + traslado explicado · base 55% = juicio fundamentado · bear 30% = juicio fundamentado
  - conteo de acciones reconciliado por CLASE: portada 385.7M (CommonClassA 189,140,238 + CommonClassB 196,596,698) ≈ market cap/precio 385.7M; el feed (189.1M) reporta una sola clase → se usa la suma
- **Memo completo:** anexo de memos (data/goteo/cola/GLXY-8bcc11ad52dd/memo.md)

### BWXT — RECORTE · VIGENTE · retorno esperado +4.5% a 3a · E[V] $157.13 vs precio $137.54 · clase core · veredicto ingesta pass

- **Tesis:** Monopolio de hecho en reactores y combustible nuclear naval de EE.UU. (NFS es el único proveedor de combustible de la Marina, 10-K FY2025) frente a un monopsonio: volumen casi asegurado pero márgenes negociados (op. Government 16,8% FY2025, 19,2% 3T26); gobierno = 68% del revenue FY2025. Commercial (~1/3: CANDU, Kinectrics, PCG; médico vendido 1-dic-2026) compite con Doosan/IHI/Framatome y su ola de new-build en EE.UU. todavía no tiene pedidos. ROIC ~12% TTM (~15% sin el médico) pero ROIC incremental 2019→TTM ~5-7% (cálculo propio de XBRL): la capacidad invertida aún no rinde; crecimiento 3T26
- **Vista propia vs consenso:** Diferencia MODERADA: el plan 2030 depende de pedidos comerciales todavía no firmados (el primero ya se corrió un año), por eso mi base 2029 ($890M) queda ~11% debajo; y el múltiplo de un contratista naval creciendo ~10% se normaliza cerca de su historia (15-16x), no de CW. No veo un error grosero: tras −43% dejó de ser precio de pico pero sigue sobre su valuación histórica.
- **Consenso que lee:** A 18,7x adj. EBITDA 2027E y ~26,5x P/E 2027E, con analistas en Buy y targets recortados a $150-180 (TD Cowen, J.P. Morgan), el mercado descuenta aproximadamente el plan de la gerencia (2030: revenue $5,5-6,0B, adj. EBITDA $1,1-1,2B) a ~17x de salida.
- **Escenarios:** bull p=0.22 → $214.60; base p=0.58 → $159.39; bear p=0.2 → $87.36
- **Dividendos por acción en el horizonte:** {'bull': 3.5438, 'base': 3.5438, 'bear': 3.5438}
- **Exige el precio:** rendir 12% a 3a pide ≤ $111.84; hoy $137.54 (retorno esperado 5%)
- **Balance usado:** deuda neta 799 M$ · caja 569 M$ · acciones 91.6M · dilución total 0.01 · cargas de factor {'ciclo_defensa': 1.0, 'demanda_nuclear': 0.5, 'politica_industrial_us': 0.5}
  - Ajuste activo_no_operativo 655 M$ (aplicado): Venta del negocio médico a Nordic Capital (cerrada 1-dic-2026), fuera de la métrica terminal: activos netos mantenidos para la venta (valor libro; sin ganancia/pérdida significativa esperada)
- **Falsador principal:** Operating income GAAP FY2027 (XBRL OperatingIncomeLoss del 10-K FY2027) menor a $500M: base ~$550M, bull ~$575M, bear ~$485M; la guía y el consenso implican ≥$530M. (DURO, RECORTE_50, vence 2028-03-15) — 3 falsadores en total
- **Notas del Verificador / motor:**
  - calibración bull (D3): ancla 'margin_expand_5y' no verificada contra la fuente — informa, no gatea
  - respaldo de las probabilidades: bull 22% = tasa base margin_expand_5y (20%, fila sin verificar) + traslado explicado · base 58% = juicio fundamentado · bear 20% = juicio fundamentado
  - balance: el pack tiene 8-K posteriores a su último XBRL (2026-11-03, 2026-11-13), pero el deep del 2026-12-23 los leyó y los reconcilió (citados en el memo/fuentes; ver ajustes de balance) → no bloquea
- **Memo completo:** anexo de memos (data/goteo/cola/BWXT-d9081a1b3575/memo.md)

### AVAV — RECORTE · VIGENTE · retorno esperado +4.0% a 4a · E[V] $162.80 vs precio $139.39 · clase satelite · veredicto ingesta pass

- **Tesis:** Contratista de defensa de plataformas autónomas (drones tácticos, Switchblade, contra-drones LOCUST) más un segmento espacio/ciber (SCDE) heredado de BlueHalo; el cliente manda (gobierno de EE.UU. ~85% y DoD ~63% del revenue FY26 [10-K FY26]) y captura renta de diseño/calificación, no de precio. AxS crece +31% a/a con margen de segmento 17,4% y SCDE cae −15% en el semestre [10-Q 2T FY27]; la respuesta de la oferta es fuerte (Drone Dominance premió entrantes baratos; no se puede determinar la cuota de AV). Comparable KTOS: guía 2027 Adj EBITDA $230-240M (~11% de margen, +18-22%) a ~21x vs AV ~2
- **Vista propia vs consenso:** No difiero en el revenue (mi base FY28 = consenso). Difiero en la conversión a caja (FCF negativo 5 años seguidos, capex 12-13%), en la severidad del bear (precedente propio FY12-FY17 y entrantes baratos) y en el muro de 2030; a $143, +43% en un mes, el precio ya incorpora el bull.
- **Consenso que lee:** El sell-side espera revenue FY28 $2,54B y EPS non-GAAP $4,47 (precio objetivo promedio ~$201-212; 19 de 24 compran) y valúa por EPS non-GAAP que excluye amortización, descontando el plan FY2030 ($3,5-4,0B).
- **Escenarios:** bull p=0.2 → $275.62; base p=0.5 → $182.63; bear p=0.3 → $54.52
- **Exige el precio:** rendir 15% a 4a pide ≤ $93.08; hoy $139.39 (retorno esperado 4%)
- **Balance usado:** deuda neta 224 M$ · caja 510 M$ · acciones 50.8M · dilución total 0.035 · cargas de factor {'ciclo_defensa': 1.0, 'politica_industrial_us': 0.5}
  - Ajuste caja_no_disponible 68 M$ (aplicado): Inversiones de largo plazo ilíquidas incluidas en la liquidez del pack: fondos LP por método de participación $60.069.000 + inversiones al costo $8.000.000
- **Falsador principal:** Revenue FY2028 (ejercicio que cierra el 30-abr-2028) menor a $2.350M: el base exige $2.530M y el bull $2.700M; el bear ($2.150M) lo dispara. Hoy no está disparado (guía FY27 $2,175-2,275B). (DURO, SALIDA, vence 2028-07-15) — 4 falsadores en total
- **Notas del Verificador / motor:**
  - central c6: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
  - calibración bull (D3): ancla 'margin_expand_5y' no verificada contra la fuente — informa, no gatea
  - respaldo de las probabilidades: bull 20% = tasa base margin_expand_5y (20%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 30% = juicio fundamentado
  - mid-cycle ebitda $305M SUPERA el récord histórico $108M de la serie — no es normalización sino expansión (revisar)
- **Memo completo:** anexo de memos (data/goteo/cola/AVAV-906c6871a15f/memo.md)

### AMKR — RECORTE · VIGENTE · retorno esperado +1.4% a 3a · E[V] $31.57 vs precio $30.25 · clase satelite · veredicto ingesta pass

- **Tesis:** Segundo OSAT global y el único de escala con sede y fábrica (Arizona, en obra) en EE.UU.; cobra por ensamble/test con costo fijo alto, y el poder de precio está del lado del cliente (Apple 29,8% y Qualcomm 11,1% de las ventas 2025 [10-K]). En el 3T26 creció +0,2% interanual con margen bruto 18,3% [10-Q], mientras ASE (ATM) creció +51,0% con margen 30,6% [ASE 3T26 vía finviz, 29-oct-2026]: hoy NO gana posición relativa en la ola de IA y su mejora de margen es de mix, no de volumen. La reinversión es el centro: súper-ciclo de capex (Arizona ~$12B en dos fases [TNW, sep-2026], Corea, Vietnam) fin
- **Vista propia vs consenso:** Más bajista en dos cosas: (a) el FCF — entre 2026 y 2029 el capex corre 2,5-3,5x la D&A y se financia con anticipos (deuda en especie) y una convertible, así que el FCF económico acumulado al 2029 es ~−$3,6B en el base y el EPS sobrestima lo que queda al accionista; (b) la posición relativa — Amkor creció +0,2% vs ASE +51%, por eso mi base 2027 ($8,10B) está debajo del consenso. A 6x histórico el precio ≈ mi base: sin margen de seguridad. No difiero en que el packaging avanzado es un mercado estructural en crecimiento.
- **Consenso que lee:** Los analistas (S&P Global, 11; Buy, precio objetivo promedio $64,6, rango $38-92, 2-dic-2026) ven ventas FY2026 $7,53B / EPS $2,50 y next year $8,59B / EPS $2,76; la gerencia guía 2028 $9,0B / EPS $2,50 y 2030 ~$11B / ~$5,00. A $30,25 el mercado mira ~11x EPS forward tras −69%.
- **Escenarios:** bull p=0.2 → $62.44; base p=0.5 → $29.58; bear p=0.3 → $14.31
- **Dividendos por acción en el horizonte:** {'bull': 1.0734, 'base': 1.0734, 'bear': 0.7554}
- **Exige el precio:** rendir 15% a 3a pide ≤ $20.76; hoy $30.25 (retorno esperado 1%)
- **Balance usado:** deuda neta 800 M$ · caja 2,376 M$ · acciones 247.8M · dilución total 0.015 · cargas de factor {'cadena_semis': 1.0, 'ai_datacenter_capex': 0.5, 'politica_industrial_us': 0.5}
  - Ajuste pasivo_tipo_deuda 118 M$ (aplicado): Arrendamientos financieros de largo plazo (no incluidos en la deuda del pack)
  - Ajuste pasivo_tipo_deuda 44 M$ (aplicado): Arrendamientos financieros de corto plazo (en gastos devengados, fuera de la deuda del pack)
  - Ajuste pasivo_tipo_deuda 548 M$ (aplicado): Pasivos contractuales por anticipos de clientes: se cancelan con servicio futuro que no trae caja (deuda en especie a 0%)
- **Falsador principal:** Ventas FY2027 de Amkor < $7.700M (FY2026E ~$7,52B; mi base exige $8,10B, el bear $7,60B; el consenso espera $8,59B y la gerencia Computación +30%). (DURO, REVISION, vence 2028-02-28) — 4 falsadores en total
- **Notas del Verificador / motor:**
  - calibración bull (D3): ancla 'margin_expand_5y' no verificada contra la fuente — informa, no gatea
  - respaldo de las probabilidades: bull 20% = tasa base margin_expand_5y (20%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 30% = juicio fundamentado
- **Memo completo:** anexo de memos (data/goteo/cola/AMKR-8de6e591e201/memo.md)

### FN — RECORTE · VIGENTE · retorno esperado +1.4% a 3a · E[V] $365.68 vs precio $350.93 · clase satelite · veredicto ingesta pass

- **Tesis:** Manufactura por contrato de óptica de precisión en Tailandia para OEMs y hyperscalers (data center 52,7% de las ventas del 1T FY27, +77,6% a/a; telecom/DCI 30,1%; auto/industrial 17,2%) [10-Q, nov-2026]. Captura una renta chica pero estable (margen bruto 11-13% y operativo 7-10% en 8 años; op 10,0% TTM vs Celestica 8,3%, Jabil 5,2% [StockAnalysis, 2026-12-23]) por escala en empaquetado óptico, protección de IP y no competir con sus clientes; sin poder de precio. Concentración extrema: Cisco 19,9%, NVIDIA 16,3%, Nokia 10,7%, Amazon 10,5% en FY26, con NVIDIA cayendo desde 35,1% (FY24) → los prog
- **Vista propia vs consenso:** No difiero en la demanda de corto plazo (guía 2T +44% a/a). Difiero en FY28 (~5% bajo el consenso por portabilidad de programas, NVIDIA 35%→16%), en la calidad de las ganancias (el consenso usa ~4% de impuesto excluyendo Pillar Two: el P/E real es ~21x) y en el FCF (la capacidad triplicada consume caja; el owner-FCF va detrás del EPS).
- **Consenso que lee:** Consenso FY27 ventas $6,60B y FY28 $8,03B (+21,7%), EPS non-GAAP FY28 $24,00, precio objetivo medio $531 (9 analistas); el precio (15x EBITDA NTM) ya descuenta la rampa de óptica para IA.
- **Escenarios:** bull p=0.25 → $576.10; base p=0.45 → $384.53; bear p=0.3 → $162.05
- **Exige el precio:** rendir 15% a 3a pide ≤ $240.44; hoy $350.93 (retorno esperado 1%)
- **Balance usado:** deuda neta -681 M$ · caja 756 M$ · acciones 35.7M · dilución total 0.012 · cargas de factor {'ai_datacenter_capex': 1.0, 'politica_industrial_us': 0.5}
- **Falsador principal:** Si las ventas de FY2028 (10-K, año al ~30-jun-2028) son menores a $6.900M, el camino base/bull queda descartado (base $7.600M, bull $8.700M, bear $5.600M). (DURO, RECORTE_50, vence 2028-08-31) — 3 falsadores en total
- **Notas del Verificador / motor:**
  - calibración bull (D3): ancla 'gr_sales_20_3y' no verificada contra la fuente — informa, no gatea
  - respaldo de las probabilidades: bull 25% = tasa base gr_sales_20_3y (22%, fila sin verificar) + traslado explicado · base 45% = juicio fundamentado · bear 30% = juicio fundamentado
  - mid-cycle ebitda $609M SUPERA el récord histórico $531M de la serie — no es normalización sino expansión (revisar)
- **Memo completo:** anexo de memos (data/goteo/cola/FN-aac6d71e8693/memo.md)

### KLIC — RECORTE · VIGENTE · retorno esperado +0.6% a 3a · E[V] $57.32 vs precio $56.27 · clase satelite · veredicto ingesta pass

- **Tesis:** Líder histórico en wire bonding (ball bonding 64,9% de las ventas FY26) con consumibles/aftermarket cautivos (APS 12,8%) y una pata de packaging avanzado (Advanced Solutions 9,5%: TCB sin fundente) que todavía pierde dinero (−$38,4M operativos); comparable directo ASMPT (0522.HK) [10-K FY26]. El +81% de FY26 vino del wire bonding para 'capacity expansion in certain regions': 56,3% de las ventas a clientes con sede en China y dos clientes chinos = 29,6% [10-K, nov-2026], contra un mercado de equipos A&P que creció +25,8% [SEMI, dic-2026] → mayor sensibilidad al ciclo chino, no cuota estructural
- **Vista propia vs consenso:** Más bajista que los analistas para FY28-29 (base FY28 $1,40B, FY29 $1,10B): el ciclo de K&S es más violento que el agregado A&P (creció +81% vs +26%) y sus tres ciclos previos cayeron 36-57% tras el pico. Sin diferencia material con el PRECIO: E[V] ~$57,3 vs $56,30.
- **Consenso que lee:** Los analistas (S&P Global, 3: dos Hold y Needham Buy, precio objetivo promedio $73,67) ven ventas FY27 $1,69B y FY28 $1,56B (−7,5%); SEMI proyecta equipos A&P +25% en 2027 y +16,5% en 2028. El precio (P/E forward 7,9x, −58% desde el máximo) ya valúa FY27 como pico.
- **Escenarios:** bull p=0.15 → $110.04; base p=0.55 → $58.32; bear p=0.3 → $29.11
- **Exige el precio:** rendir 15% a 3a pide ≤ $37.69; hoy $56.27 (retorno esperado 1%)
- **Balance usado:** deuda neta -506 M$ · caja 517 M$ · acciones 52.9M · dilución total 0.042 · cargas de factor {'cadena_semis': 1.0, 'ai_datacenter_capex': 0.5, 'politica_industrial_us': 0.5}
  - Ajuste caja_no_disponible 57 M$ (aplicado): Corrección de la liquidez del pack: toma $574,2M (CashCashEquivalentsAndShortTermInvestments de 2017); la caja + inversiones de corto plazo reales al 3-oct-2026 son $517,0M
  - Ajuste pasivo_tipo_deuda 11 M$ (aplicado): Dividendo por pagar al cierre (declarado el 27-ago-2026, pagado después del cierre), fuera de la deuda del pack
- **Falsador principal:** Ingresos trimestrales de K&S < $330M en cualquier trimestre que cierre en 2027 (hoy 4T26 $410,3M, guía 1T27 $410M ± $20M), mientras SEMI proyecta que el mercado de equipos de ensamblado y packaging crece +25,0% en 2027. (DURO, REVISION, vence 2028-02-15) — 3 falsadores en total
- **Notas del Verificador / motor:**
  - calibración bull (D3): bull sin ancla empírica (sin_muestra): juicio del analista, no calibrable
  - respaldo de las probabilidades: bull 15% = juicio fundamentado · base 55% = juicio fundamentado · bear 30% = juicio fundamentado
- **Memo completo:** anexo de memos (data/goteo/cola/KLIC-8c881fded469/memo.md)

### AXTI — RECORTE · VIGENTE · retorno esperado -1.8% a 3a · E[V] $32.78 vs precio $34.58 · clase satelite · veredicto ingesta pass

- **Tesis:** Fabricante de sustratos compuestos (InP ~74% del revenue 3T26, GaAs, Ge) con toda la producción en China vía Tongmei (~85,5%). Captura renta por ESCASEZ en un oligopolio de tres (Sumitomo/AXT ~80% juntos, JX ~10% [TrendForce jun-2026, vigencia no comprobada]): margen bruto 56% vs récord 37% por suba de precios del InP (10-Q 3T26), no por un moat de IP. La oferta responde fuerte (JX 7-10x a FY2030, Sumitomo ~3x a FY2028, AXT ~6x a 2027, entrantes chinos) y cada exportación requiere permiso del MOFCOM; el diferencial depende del sector y de la política más que de una ventaja propia demostrada (p
- **Vista propia vs consenso:** Sin diferencia material con el PRECIO (mi base ~$33 ≈ $34,58), pero más bajista que el consenso: ventas 2027 −10% ($450M) y sobre todo 2028-29, donde la respuesta de oferta normaliza el precio del InP antes de que el volumen compense; la caja (32% del market cap) es el único piso duro.
- **Consenso que lee:** El sell-side (7 analistas; target promedio $82,77, rango $43-$125; ventas 2027 $500,5M, EPS 2027 $2,55, ~$4,36 en 2028) extrapola la escasez de InP; el precio ($34,58, ~13,6x EPS 2027, −76% del máximo) ya descuenta bastante normalización.
- **Escenarios:** bull p=0.2 → $63.04; base p=0.5 → $33.32; bear p=0.3 → $11.71
- **Exige el precio:** rendir 15% a 3a pide ≤ $21.55; hoy $34.58 (retorno esperado -2%)
- **Balance usado:** deuda neta -734 M$ · caja 830 M$ · acciones 65.7M · dilución total 0.03 · cargas de factor {'ai_datacenter_capex': 1.0, 'cadena_semis': 0.5, 'politica_industrial_us': 0.5}
  - Ajuste caja_no_disponible 272 M$ (aplicado): Corrección: inversiones de largo plazo contadas dos veces en la liquidez del pack (cash_and_sti ya las incluye)
  - Ajuste pasivo_tipo_deuda 8 M$ (aplicado): Preferencia de liquidación de la Serie A (no convertible, senior al común)
- **Falsador principal:** Operating income GAAP FY2027 (XBRL OperatingIncomeLoss del 10-K FY2027) menor a $120M (base ~$165M, bull ~$235M, bear ~$107M; run-rate 4T26 ~$164M anualizado). (DURO, SALIDA, vence 2028-03-31) — 3 falsadores en total
- **Notas del Verificador / motor:**
  - calibración bull (D3): ancla 'gr_sales_20_3y' no verificada contra la fuente — informa, no gatea
  - respaldo de las probabilidades: bull 20% = tasa base gr_sales_20_3y (22%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 30% = juicio fundamentado
  - mid-cycle ebitda $120M SUPERA el récord histórico $21M de la serie — no es normalización sino expansión (revisar)
- **Memo completo:** anexo de memos (data/goteo/cola/AXTI-c5a6acf6a87b/memo.md)

### LYC.AX — RECORTE · VIGENTE · retorno esperado -6.4% a 3a · E[V] $8.68 vs precio $10.60 · clase satelite · veredicto ingesta pass

- **Tesis:** Minero-procesador integrado de tierras raras (Mt Weld → Kalgoorlie/Kuantan) que vende óxidos NdPr y pesadas separadas (Dy, Tb, Sm); reporta en A$ con año fiscal a 30-jun. Captura valor en la SEPARACIÓN fuera de China: se declara el único productor comercial de óxidos livianos y pesados fuera de China [AR FY26, declaración] y lo muestra en el ASP récord A$102,1/kg de Q1 FY27 (pisos >50% de la producción, prima pesada), pero es tomador de precio del NdPr chino con piso parcial (JARE 5.000 tpa a US$110/kg). Comparable directo MP Materials (1.018t NdPr y Adj EBITDA US$41,1M en 3T26 vs 2.082t de Ly
- **Vista propia vs consenso:** Mi base es más bajista: NdPr chino plano en US$100-110 (spot dic-2026 US$109-110) con el ex-China por debajo del piso (US$95, Benchmark); el piso cubre solo 5.000t; el fin del tax holiday de Malasia y costos de A$660-740M/año recortan el EPS (FY27 ~33c vs 42,5c). Con eso el E[V] (A$13,14) queda ~24% bajo el precio.
- **Consenso que lee:** El consenso es más alcista que mi base en ganancias (FNArena EPS FY27 42,5c; UBS EPS FY28 106c, por encima incluso de mi bull ~62c) pero su precio objetivo (~A$16,7-16,9) ≈ el precio de hoy: descuenta NdPr sostenido ≥US$110 y subiendo con volumen creciente.
- **Escenarios:** bull p=0.2 → $15.13; base p=0.55 → $8.33; bear p=0.25 → $4.29
- **Dividendos por acción en el horizonte:** {'bull': 0.3619, 'base': 0.1508}
- **Exige el precio:** rendir 15% a 3a pide ≤ $5.71; hoy $10.60 (retorno esperado -6%)
- **Balance usado:** deuda neta -565 M$ · caja 785 M$ · acciones 1,007.4M · dilución total 0.005 · cargas de factor {'precio_commodity': 1.0, 'politica_industrial_us': 0.5}
- **Falsador principal:** Beneficio operativo (profit from operating activities, operating_income_loss) del FY2028 (año a 30-jun-2028) < A$300M (US$194.666.000): el camino base/bull queda descartado (DURO, SALIDA, vence 2028-09-30) — 4 falsadores en total
- **Notas del Verificador / motor:**
  - calibración bull (D3): ancla 'gr_sales_20_3y' no verificada contra la fuente — informa, no gatea
  - respaldo de las probabilidades: bull 20% = tasa base gr_sales_20_3y (22%, fila sin verificar) + traslado explicado · base 55% = juicio fundamentado · bear 25% = juicio fundamentado
- **Memo completo:** anexo de memos (data/goteo/cola/LYC.AX-c692234457ed/memo.md)

### WOLF — RECORTE · VIGENTE · retorno esperado -7.1% a 5a · E[V] $18.66 vs precio $26.96 · clase especulativa · veredicto ingesta pass

- **Tesis:** Único productor integrado 'cristal a chip' de SiC de escala en EE.UU. (Materials 25% / Power 75% del revenue 1T FY27), emergido de un Chapter 11 en sep-2025 [10-Q 1T FY27]. La renta del cuello se evaporó: sobrecapacidad del sector (~50% de utilización upstream hasta 2027-28, Yole dic-2025) y guerra de precios de sustratos chinos (Materials −41% interanual); dos clientes = 38% del revenue [10-K FY2026]. El costo fijo está construido para >$2.000M de ventas operando a ~$623M TTM: margen bruto GAAP −22% y EBITDA proxy negativo los 8 años de la serie; la tesis depende de que el SECTOR se recupere
- **Vista propia vs consenso:** Más bajista: con los convertibles en el dinero son ~120-124M acciones y el EV económico (~$2,47B) ya equivale al EV del plan de reorganización ($2,6B). Micron baja ~$100M/año de intereses pero no arregla el margen bruto (−22%) ni la pérdida de cuota en sustratos; el revenue de packaging arranca con muestras en 2028 y el OSC es condicional. Mi base crece ~11%/año, la mitad que el mercado de SiC de Yole.
- **Consenso que lee:** El mercado leyó el acuerdo con Micron (+37% el 17-dic) como validación del giro a IA/800V y valúa a WOLF sobre 53,6M acciones (market cap headline $1,44B; P/S NTM ~2,1x según TIKR); los analistas esperan ventas FY2027 debajo de los $807M de FY2024.
- **Escenarios:** bull p=0.15 → $60.50 (memo $60.50); base p=0.45 → $19.25; bear p=0.4 → $2.30 (memo $2.30)
- **Exige el precio:** rendir 20% a 5a pide ≤ $7.50; hoy $26.96 (retorno esperado -7%)
- **Balance usado:** deuda neta 193 M$ · caja 1,195 M$ · acciones 62.2M · dilución total 0.07 · cargas de factor {'cadena_semis': 1.0, 'ai_datacenter_capex': 0.5, 'politica_industrial_us': 0.5}
  - Ajuste caja_adicional 200 M$ (aplicado): Colocación privada a Micron (5.721.299 acciones + 2.883.398 warrants pre-pagados), posterior al balance del pack
  - Ajuste caja_adicional 275 M$ (aplicado): Prepago único de renta de Micron por los subarriendos de Mohawk Valley, posterior al balance del pack
  - Ajuste pasivo_tipo_deuda 32 M$ (aplicado): Rescate de las New Senior Secured Notes (~$723,7M) por encima de su valor contable en la deuda del pack ($692,2M)
  - Ajuste pasivo_tipo_deuda 148 M$ (aplicado): Principal de las notas remanentes por encima de su valor contable (descuentos no amortizados 2L/1.5L)
  - Ajuste activo_no_operativo 197 M$ (aplicado): Créditos fiscales AMIC (48D) por cobrar: $84,4M corto + $112,2M largo plazo
- **Falsador principal:** Gross profit GAAP FY2028 (XBRL GrossProfit del 10-K FY2028) menor a $0 (base ~+$41M; bear ~−$39M; bull ~+$121M). (DURO, SALIDA, vence 2028-08-31) — 4 falsadores en total
- **Notas del Verificador / motor:**
  - puente↔memo: el puente difiere >5% del valor del memo en bull +17% (puente $70.71 vs memo $60.50), bear +5% (puente $2.42 vs memo $2.30) → la ficha valúa cada escenario con el MENOR de los dos (nunca más optimista que el memo); posible insumo perdido o duplicado en la extracción
  - zona RECORTE (retorno esperado -7.1%) con la lectura conservadora · solo puente: RECORTE (-5.6%) · solo memo: RECORTE (-7.3%) — la diferencia no cambia la zona
  - calibración bull (D3): ancla 'gr_sales_20_5y' no verificada contra la fuente — informa, no gatea
  - respaldo de las probabilidades: bull 15% = tasa base gr_sales_20_5y (12%, fila sin verificar) + traslado explicado · base 45% = tasa base margin_expand_5y (20%, fila sin verificar) + traslado explicado · bear 40% = tasa base margin_expand_5y (20%, fila sin verificar) + traslado explicado
  - balance: el pack tiene 8-K posteriores a su último XBRL (2026-12-17), pero el deep del 2026-12-23 los leyó y los reconcilió (citados en el memo/fuentes; ver ajustes de balance) → no bloquea
- **Memo completo:** anexo de memos (data/goteo/cola/WOLF-4469783273de/memo.md)

### USAR — RECORTE · VIGENTE · retorno esperado -7.6% a 5a · E[V] $3.75 vs precio $5.58 · clase especulativa · veredicto ingesta pass

- **Tesis:** Rollup post-SPAC mine-to-magnet fuera de China; casi todo el valor está en Serra Verde (Brasil, única mina a escala fuera de Asia de Nd/Pr/Dy/Tb), con offtake 100% take-or-pay a 15 años con US SIIE (SPV del DoW) y pisos Tb $2.050/Dy $575/NdPr $110 por kg + 70% del excedente [10-Q 3T26]. La canasta de mercado del 4T26 es ~$97/kg TREO (piso ~$43) [EX-99.1 nov-26], ~la mitad de la base de la guía de $550-650M de EBITDA (~$190/kg, óxidos) [8-K abr-26]; el downstream (LCM, imanes Stillwater) no tiene economía demostrada (margen bruto 3T26 −662%). La ventaja es geológica, contractual y política: el
- **Vista propia vs consenso:** Incluso a $5,58 el precio exige ~$474M de EBITDA 2031 a 7x solo para empatar, porque el camino consume ~$1.000M más de caja: la canasta real del 4T26 (~$97/kg MREC) es la mitad de la base de la guía (~$190/kg óxidos), el downstream no tiene economía demostrada y el CHIPS se perdió. Puedo estar equivocado si DFARS + controles chinos sostienen Dy ~$3.000/kg ex-China.
- **Consenso que lee:** El sell-side sigue anclado a la guía (precio objetivo promedio ~$20 de 9 analistas, rango $9,50-$35, con recortes recientes) y a $550-650M de EBITDA de Serra Verde; el precio ($5,58, −83%) ya castigó la dilución y el CHIPS.
- **Escenarios:** bull p=0.15 → $14.39; base p=0.55 → $2.90; bear p=0.3 → $0.00 (memo $0.70)
- **Exige el precio:** rendir 20% a 5a pide ≤ $1.51; hoy $5.58 (retorno esperado -8%)
- **Balance usado:** deuda neta -443 M$ · caja 1,110 M$ · acciones 431.9M · dilución total 0.105 · cargas de factor {'precio_commodity': 1.0, 'politica_industrial_us': 0.5, 'costo_de_capital': 0.5}
  - Ajuste caja_no_disponible 266 M$ (aplicado): Caja del balance del pack (30-sep-2026) ya consumida entre el 30-sep y el 4-dic-2026 (de $1.163,6M a $898M de caja + restringida)
  - Ajuste caja_adicional 285 M$ (aplicado): Neto de la emisión registered direct de 55.350.552 acciones a $5,42 (posterior al balance del pack)
- **Falsador principal:** Revenue GAAP FY2027 (XBRL del 10-K FY2027) menor a $250M (base ~$365M, bull ~$560M, bear ~$230M). (DURO, SALIDA, vence 2028-03-31) — 4 falsadores en total
- **Notas del Verificador / motor:**
  - puente↔memo: el puente difiere >5% del valor del memo en bear -100% (puente $0.00 vs memo $0.70) → la ficha valúa cada escenario con el MENOR de los dos (nunca más optimista que el memo); posible insumo perdido o duplicado en la extracción
  - zona RECORTE (retorno esperado -7.6%) con la lectura conservadora · solo puente: RECORTE (-7.6%) · solo memo: RECORTE (-6.5%) — la diferencia no cambia la zona
  - central c8: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
  - calibración bull (D3): ancla 'mega_proc_minerales' no verificada contra la fuente — informa, no gatea
  - respaldo de las probabilidades: bull 15% = tasa base mega_proc_minerales (15%, fila sin verificar) + traslado explicado · base 55% = tasa base mega_proc_minerales (15%, fila sin verificar) + traslado explicado · bear 30% = juicio fundamentado
- **Memo completo:** anexo de memos (data/goteo/cola/USAR-fe50d2cf4d79/memo.md)

### LEU — RECORTE · VIGENTE · retorno esperado -7.8% a 5a · E[V] $51.46 vs precio $77.36 · clase satelite · veredicto ingesta pass

- **Tesis:** Hoy Centrus es un broker de SWU/LEU (revende enriquecimiento de TENEX y Orano; FY2025 GP del segmento $111,5M, 10-K) que se corta: TENEX, más de la mitad de las entregas hasta 2027, vence a fin de 2027 [10-Q 3T26]. Le suma Westerman (cilindros UF6, comprada en oct-2026 por $116M) y la opción grande: reconstruir el enriquecimiento de EE.UU. en Piketon con la AC-100M (TRL-9), única licencia HALEU y tecnología 'unobligated' para seguridad nacional. La ventaja es regulatoria/estratégica, NO de costo (sin costo/SWU publicado; el mismo ACP pasó de $1,7B a $3,5B para 3,8M SWU y USEC quebró en 2014);
- **Vista propia vs consenso:** Más bajista: (a) el broker se cae tras TENEX (mi base 2029 ~$424M, −42% vs consenso); (b) sin costo/SWU publicado y con el antecedente del ACP, la economía de base queda cerca del costo de capital (capex $1.800/SWU vs EBITDA $125/SWU ≈ 7% caja), así que crecer consume la caja sin crear valor por acción. E[V] ~$51,4 vs $77,36.
- **Consenso que lee:** El consenso (revenue 2026 $524M → $731M en 2029, TIKR; target promedio ~$155, MarketBeat) trata a Centrus como el ganador del déficit de SWU occidental con el broker intacto; aun tras los recortes post Investor Day ($80-200), el precio de $77 exige ~40 cascadas a fin de 2031 (≈ el plan acelerado) solo para empatar.
- **Escenarios:** bull p=0.15 → $151.99; base p=0.5 → $50.37; bear p=0.35 → $9.93
- **Exige el precio:** rendir 15% a 5a pide ≤ $25.58; hoy $77.36 (retorno esperado -8%)
- **Balance usado:** deuda neta -863 M$ · caja 2,141 M$ · acciones 20.6M · dilución total 0.03 · cargas de factor {'demanda_nuclear': 1.0, 'politica_industrial_us': 0.5, 'precio_commodity': 0.5}
  - Ajuste caja_no_disponible 95 M$ (aplicado): Pago en efectivo por la compra de Westerman, posterior al balance del 30-sep-2026
  - Ajuste pasivo_tipo_deuda 29 M$ (aplicado): Principal de los convertibles (2,25% 2030 + 0% 2032) por encima del valor en libros de long-term debt
  - Ajuste pasivo_tipo_deuda 71 M$ (aplicado): Obligaciones de salud/vida post-retiro ($68,1M) y pensiones ($2,9M) no fondeadas
- **Falsador principal:** Gross profit GAAP FY2030 (XBRL GrossProfit del 10-K FY2030) menor a $60M (base ~$95M, bull ~$160M, bear ~$20M): la planta nueva no produce margen y el broker ya se apagó. (DURO, SALIDA, vence 2031-03-15) — 4 falsadores en total
- **Notas del Verificador / motor:**
  - calibración bull (D3): ancla 'mega_ontime_onbudget' no verificada contra la fuente — informa, no gatea
  - respaldo de las probabilidades: bull 15% = tasa base mega_ontime_onbudget (8%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 35% = juicio fundamentado
- **Memo completo:** anexo de memos (data/goteo/cola/LEU-a63c2797661a/memo.md)

### MP — RECORTE · VIGENTE · retorno esperado -8.8% a 4a · E[V] $28.26 vs precio $40.83 · clase satelite · veredicto ingesta pass

- **Tesis:** Único productor integrado mina→imán de escala en EE.UU. (Mountain Pass + Independence; 10X en construcción). Desde jul-2025 su renta depende del DoW: piso de NdPr de $110/kg hasta 2035 (el PPA es ~82% del Adj. EBITDA TTM: $119,0M de $145,5M) y offtake de 10X a costo + EBITDA garantizado ≥$140M/año [10-Q 3T26]. Con NdPr realizado ~$100/kg (3T26) y China ~$109,8/kg (14-dic-2026, Rare Earth Exchanges) el piso muerde: MP no captura premio ex-China y gana ~$34/kg en Materials (1S26, calculado del segmento). Lynas, el comparable occidental sin piso, cotiza ~24,8x EV/EBITDA LTM (agregador, vigencia n
- **Vista propia vs consenso:** Más bajista: mi base 2028 es $240M y 2030 $455M porque el piso muerde (NdPr realizado ~$100 + $8 PPA), el conteo económico es ~228M acciones y no 178M, y el build-out deja la liquidez en ~$450M en 2028 con un covenant que apaga el revolver. Coincido en que 10X contratado y el piso son un activo estratégico real; difiero en cuánto de eso ya está en el precio (E[V] ~$28,3).
- **Consenso que lee:** El consenso (EPS normalizado 2027 $0,28 y 2028 $1,00, tikr 16-dic-2026; PT $63) implica un Adj. EBITDA 2028 de ~$450-500M (derivación mía) y supone NdPr bien sobre el piso y un ramp rápido de imanes; el precio ($39,85) exige EBITDA 2030 ~$620M solo para rendir 0%.
- **Escenarios:** bull p=0.2 → $60.72; base p=0.5 → $30.21; bear p=0.3 → $3.36
- **Exige el precio:** rendir 15% a 4a pide ≤ $16.16; hoy $40.83 (retorno esperado -9%)
- **Balance usado:** deuda neta -357 M$ · caja 1,338 M$ · acciones 178.3M · dilución total 0.03 · cargas de factor {'politica_industrial_us': 1.0, 'precio_commodity': 0.5, 'ciclo_defensa': 0.5}
  - Ajuste pasivo_tipo_deuda 30 M$ (aplicado): Equipment notes (Caterpillar Financial) en otros pasivos, fuera de long-term debt
  - Ajuste pasivo_tipo_deuda 15 M$ (aplicado): Principal de las 2030 Notes por encima del valor en libros (descuento/costos no amortizados)
- **Falsador principal:** Operating income GAAP FY2028 (XBRL OperatingIncomeLoss del 10-K FY2028) menor a −$60M (base ~−$15M; bear ~−$110M; bull ~+$125M). (DURO, SALIDA, vence 2029-03-15) — 4 falsadores en total
- **Notas del Verificador / motor:**
  - calibración bull (D3): ancla 'mega_proc_minerales' no verificada contra la fuente — informa, no gatea
  - respaldo de las probabilidades: bull 20% = tasa base mega_proc_minerales (15%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 30% = juicio fundamentado
  - mid-cycle ebitda $400M SUPERA el récord histórico $346M de la serie — no es normalización sino expansión (revisar)
- **Memo completo:** anexo de memos (data/goteo/cola/MP-56e21b1739ef/memo.md)

### OKLO — RECORTE · VIGENTE · retorno esperado -10.6% a 5a · E[V] $11.66 vs precio $20.39 · clase especulativa · veredicto ingesta pass

- **Tesis:** Desarrollador pre-revenue de reactores rápidos de sodio Aurora (15-75 MWe) con modelo dueño-operador: vende energía por PPA y captura todo el margen de la planta, pero carga todo el riesgo de construcción, combustible y operación; integrado en combustible e isótopos. El revenue de hoy ($1,9M en el 3T26) es de ingenierías adquiridas y no valida la tesis. La ventaja propia es el camino DOE para la primera unidad (NSDA/PDSA aprobados 2026), 5 t de HALEU asignadas y la ejecución de Groves-1; no controla el cuello (HALEU = Centrus/DOE, red = PJM, demanda = Meta). El valor depende de costo/kW × prec
- **Vista propia vs consenso:** La caja no es un piso: está comprometida a capex FOAK y ~$290M/año de overhead (mi base termina 2031 con deuda neta). El consenso 2030 supone calendario en guía (mi base: Aurora COD 2030, revenue 2030 ~$70M). A $7.000/kW la flota no crea valor salvo PPAs ≥$130/MWh: el precio descuenta el bull, no la base.
- **Consenso que lee:** La calle (PT promedio $55, consenso de revenue 2030 ~$217-315M, 2027 $9,45M) y el mercado tratan la acción como 'caja de $16 + una opción barata' (EV ~$0,85B), con la primera planta en 2028-29 y el campus de Meta como camino.
- **Escenarios:** bull p=0.1 → $49.48; base p=0.5 → $12.12; bear p=0.4 → $1.63
- **Exige el precio:** rendir 20% a 5a pide ≤ $4.69; hoy $20.39 (retorno esperado -11%)
- **Balance usado:** deuda neta -3,229 M$ · caja 3,131 M$ · acciones 195.3M · dilución total 0.27 · cargas de factor {'demanda_nuclear': 1.0, 'ai_datacenter_capex': 0.5, 'politica_industrial_us': 0.5}
  - Ajuste caja_adicional 58 M$ (aplicado): Carta de crédito liberada el 13-oct-2026 (caja restringida al 30-sep, ahora disponible para fines generales)
  - Ajuste activo_no_operativo 26 M$ (aplicado): Inversiones en acciones no cotizadas (empresas privadas) a valor contable
  - Ajuste activo_no_operativo 15 M$ (aplicado): Inversiones en acciones cotizadas a valor razonable
- **Falsador principal:** Revenue GAAP FY2030 (XBRL del 10-K FY2030) menor a $45M (base $70M, bull $230M, bear ~$35M): Aurora-ID no vendió energía de forma relevante en 2030. (DURO, SALIDA, vence 2031-03-31) — 4 falsadores en total
- **Notas del Verificador / motor:**
  - calibración bull (D3): ancla 'mega_nuclear' no verificada contra la fuente — informa, no gatea
  - respaldo de las probabilidades: bull 10% = tasa base mega_nuclear (5%, fila sin verificar) + traslado explicado · base 50% = tasa base mega_nuclear (5%, fila sin verificar) + traslado explicado · bear 40% = tasa base mega_nuclear (5%, fila sin verificar) + traslado explicado
- **Memo completo:** anexo de memos (data/goteo/cola/OKLO-d8f6175c1775/memo.md)

### WULF — RECORTE · VIGENTE · retorno esperado -10.6% a 3a · E[V] $7.08 vs precio $9.92 · clase satelite · veredicto ingesta pass

- **Tesis:** Ex-minero de bitcoin reconvertido en desarrollador/arrendador 'power-first' de data centers: controla tierra, interconexión y energía, construye y alquila a 10-20 años (el inquilino pone las GPUs), con margen NOI objetivo ~85%. Cartera contratada de 839 MW: Lake Mariner 438 MW (Core42 + Fluidstack con backstop de Google) y Justified/Hawesville 401 MW con Anthropic a 20 años, ~$27B de revenue contratado [10-Q 3T26 y 8-K de nov/dic-2026]. Es un negocio de spread entre yield-on-cost (~10%) y costo de capital (7,75-10,25%) con inquilinos no-IG; el poder de negociación lo tienen el inquilino y Goog
- **Vista propia vs consenso:** Más cerca del mercado y algo más abajo: mi revenue FY27 ($740M) sale del run-rate de Lake Mariner y queda bajo el consenso; por acción hay que usar ~612M acciones (penny warrants de Google + RSUs); los contratos en su plazo cubren solo 0,38-0,47 del EV y el precio ya paga lo contratado a ~14x. E[V] ~$7,1 (0,71x el precio).
- **Consenso que lee:** Consenso (Yahoo, dic-2026): revenue FY27 ~$858M y FY28 ~$1,74B, precio objetivo promedio ~$24 (mínimo $14); el mercado ($9,92) ya des-rateó el sector (BI −40% en gasto de neoclouds) y le cobra 10,25% a la deuda del proyecto.
- **Escenarios:** bull p=0.15 → $16.13; base p=0.55 → $7.87; bear p=0.3 → $1.12
- **Exige el precio:** rendir 15% a 3a pide ≤ $4.66; hoy $9.92 (retorno esperado -11%)
- **Balance usado:** deuda neta 3,532 M$ · caja 1,602 M$ · acciones 501.5M · dilución total 0.15 · cargas de factor {'ai_datacenter_capex': 1.0, 'costo_de_capital': 0.5}
  - Ajuste pasivo_tipo_deuda 493 M$ (aplicado): descuento no amortizado de la deuda (principal $5.725,0M vs valor contable $5.232,3M)
  - Ajuste pasivo_tipo_deuda 140 M$ (aplicado): pasivos de la compra de Muskie ($50M diferidos + $90M contingentes)
  - Ajuste activo_no_operativo 273 M$ (aplicado): cuenta a cobrar por la venta de Abernathy
  - Ajuste caja_adicional 458 M$ (aplicado): caja restringida que fondea IDC/DSRA/obra de WULF Compute (excluye colateral de LCs de Muskie)
- **Falsador principal:** Revenue FY2027 (XBRL revenue del 10-K FY2027) menor a $620M (base $740M; consenso ~$858M; run-rate de $450M en dic-2026). (DURO, RECORTE_50, vence 2028-03-15) — 5 falsadores en total
- **Notas del Verificador / motor:**
  - calibración bull (D3): ancla 'mega_ontime_onbudget' no verificada contra la fuente — informa, no gatea
  - respaldo de las probabilidades: bull 15% = tasa base mega_ontime_onbudget (8%, fila sin verificar) + traslado explicado · base 55% = juicio fundamentado · bear 30% = juicio fundamentado
- **Memo completo:** anexo de memos (data/goteo/cola/WULF-d5020bfdc6ae/memo.md)

### ASPI — RECORTE · VIGENTE · retorno esperado -11.9% a 5a · E[V] $1.50 vs precio $2.82 · clase especulativa · veredicto ingesta pass

- **Tesis:** Holding de cuatro negocios en etapas distintas: radiofarmacia (PET Labs 51%, ECNP, Numed; único con revenue recurrente, margen bruto 38-44% [10-Q 3T26]), helio+LNG (Renergen, Fase 1 recién a nameplate, margen bruto −96% en el 3T26), isótopos enriquecidos (cero revenue tras 3 años [10-Q 3T26]) y QLE/HALEU (sin permiso para U-235). El valor de 5 años lo definen Renergen y la radiofarmacia, no el cuello SWU del pack; la ventaja de Renergen es un recurso raro (helio >3%) en un pico de precio por shock de oferta (Qatar/Rusia, 2026, vigencia no comprobada). Renergen fue valuada en $125M al adquirirl
- **Vista propia vs consenso:** El precio ya implica P(bull) ≈ 31% y la suma de partes ignora el capital que falta: >$1.000M de Fase 2 más ~$100M/año de quema, financiados con acciones a precios bajos (40,6% de dilución en 12 meses). Mi base FY2027 ($47M) está ~20% bajo el consenso porque no cuento revenue material de isótopos en 2027.
- **Consenso que lee:** El sell-side (Cantor $13 ene-26, Canaccord $11 sep-26, Lucid $15→$5 nov-26) y el consenso de revenue FY2027 ($58,65M) leen ASPI como suma de partes de opciones (helio, isótopos, HALEU) sobre las metas del management (>$300M de EBITDA en 2031); el precio rebotó +182% desde $1,00.
- **Escenarios:** bull p=0.12 → $7.94; base p=0.48 → $1.01 (memo $1.01); bear p=0.4 → $0.15 (memo $0.15)
- **Exige el precio:** rendir 20% a 5a pide ≤ $0.60; hoy $2.82 (retorno esperado -12%)
- **Balance usado:** deuda neta -149 M$ · caja 202 M$ · acciones 155.8M · dilución total 0.2 · cargas de factor {'precio_commodity': 1.0, 'demanda_nuclear': 0.5, 'costo_de_capital': 0.5}
- **Falsador principal:** Revenue GAAP FY2027 (XBRL del 10-K FY2027) menor a $35M (base $47M, bull $60M, bear $30M). (DURO, SALIDA, vence 2028-03-31) — 4 falsadores en total
- **Notas del Verificador / motor:**
  - puente↔memo: el puente difiere >5% del valor del memo en base +9% (puente $1.10 vs memo $1.01), bear +7% (puente $0.16 vs memo $0.15) → la ficha valúa cada escenario con el MENOR de los dos (nunca más optimista que el memo); posible insumo perdido o duplicado en la extracción
  - zona RECORTE (retorno esperado -11.9%) con la lectura conservadora · solo puente: RECORTE (-11.3%) · solo memo: RECORTE (-12.3%) — la diferencia no cambia la zona
  - calibración bull (D3): ancla 'mega_ontime_onbudget' no verificada contra la fuente — informa, no gatea
  - respaldo de las probabilidades: bull 12% = tasa base mega_ontime_onbudget (8%, fila sin verificar) + traslado explicado · base 48% = tasa base mega_ontime_onbudget (8%, fila sin verificar) + traslado explicado · bear 40% = juicio fundamentado
- **Memo completo:** anexo de memos (data/goteo/cola/ASPI-d4bfd80da0f0/memo.md)

### TE — RECORTE · EN_REVISION · retorno esperado -16.8% a 3a · E[V] $0.33 vs precio $0.57 · clase especulativa · veredicto ingesta pass

- **Tesis:** Ensamblador de módulos solares en Texas (G1_Dallas, 5 GW) que construye una fab de celdas TOPCon (G2_Austin, 2,1 GW, $510M, sin financiar); hoy ~99% de las ventas van al Grupo Trina, que además le vende $643M de insumos en 9M26 [10-Q 3T26]. El valor de la cadena está en la celda doméstica y en la elegibilidad al 45X (≈7 c/W por módulo), no en el ensamblado: sin 45X ni reintegros arancelarios el margen bruto 9M26 es ≈ −13,6% y el EBITDA proxy ≈ −$267M/año (cálculo propio sobre 10-Q/EX-99.1). Comparable FSLR: EV/EBITDA TTM 6,07x con margen bruto 49% y núcleo rentable [stockanalysis, 22-dic-2026]
- **Vista propia vs consenso:** Ese EBITDA es ~100% 45X con vencimiento 2030-2033 (múltiplo terminal correcto 1-3x, no 6x), el núcleo ex-subsidio pierde ~$267M/año y la cascada de dilución (warrants full ratchet, preferidas en efectivo dic-2027, brecha de G2 ~$290-340M) se lleva la mayor parte del valor aun si la operación funciona: E[V] ~$0,35.
- **Consenso que lee:** El consenso vendedor (9 analistas, S&P Global al 17-dic-2026: ventas 2026 $976,6M, precio objetivo promedio $6,61, viejo) trata la guía de $375-450M de EBITDA integrado como EBITDA normal; el precio ($0,57, −95%) ya descuenta distress pero todavía implica p(éxito) de 24-46%.
- **Escenarios:** bull p=0.12 → $1.87 (memo $1.98); base p=0.45 → $0.23; bear p=0.43 → $0.00
- **Exige el precio:** rendir 20% a 3a pide ≤ $0.19; hoy $0.57 (retorno esperado -17%)
- **Balance usado:** deuda neta 635 M$ · caja 158 M$ · acciones 453.0M · dilución total 0.075 · cargas de factor {'politica_industrial_us': 1.0, 'costo_de_capital': 0.5}
  - Ajuste caja_adicional 74 M$ (aplicado): Neto de la colocación del 16/18-dic-2026 (52.568.538 acciones + 21.737.037 pre-funded), posterior al balance del pack
  - Ajuste caja_adicional 24 M$ (aplicado): Neto estimado del ATM ($25.238.087 brutos al 15-dic-2026, comisión hasta 3%), posterior al balance del pack
  - Ajuste pasivo_tipo_deuda 36 M$ (aplicado): Descuento y costos de emisión no amortizados de la deuda (principal $739,1M vs contable $703,5M; se paga a la par)
  - Ajuste pasivo_tipo_deuda 47 M$ (aplicado): Fees acumulados a Trina por no haber vendido el negocio europeo ($2M/mes)
  - Ajuste pasivo_tipo_deuda 7 M$ (aplicado): Subsidios gubernamentales a devolver (Coweta County), en pasivos de operaciones discontinuadas
- **Falsador principal:** Utilidad bruta GAAP FY2027 (gross_profit, que incluye el 45X) menor a $130M (base ~$217M, bull ~$297M, bear negativo). (DURO, SALIDA, vence 2028-03-31) — 3 falsadores en total
- **Motivos de EN_REVISION:** conteo de acciones no reconciliado: market_cap/precio implica 360.2M vs 300.6M del conteo (17%; ¿dual-class o conteo XBRL viejo?) → se usó el implícito
- **Notas del Verificador / motor:**
  - puente↔memo: el puente difiere >5% del valor del memo en bull -6% (puente $1.87 vs memo $1.98) → la ficha valúa cada escenario con el MENOR de los dos (nunca más optimista que el memo); posible insumo perdido o duplicado en la extracción
  - zona RECORTE (retorno esperado -16.8%) con la lectura conservadora · solo puente: RECORTE (-16.8%) · solo memo: RECORTE (-15.3%) — la diferencia no cambia la zona
  - calibración bull (D3): ancla 'mega_ontime_onbudget' no verificada contra la fuente — informa, no gatea
  - respaldo de las probabilidades: bull 12% = tasa base mega_ontime_onbudget (8%, fila sin verificar) + traslado explicado · base 45% = juicio fundamentado · bear 43% = juicio fundamentado
- **Memo completo:** anexo de memos (data/goteo/cola/TE-e86ec824c1fc/memo.md)

## 3. Fichas ajustadas SIN deep nuevo (22 y 23-12) — directiva "un dato faltante se ajusta directo"

Detalle en el anexo de cambios §B. Resumen de lo que mueve el universo que ve el PM:

| Ticker | Qué se hizo | Antes | Después |
|---|---|---|---|
| ICHR, MKSI, LMND, BELFB | cargas de factor asignadas a mano (eran de la plantilla vieja, el gate las bloqueaba por fail-closed: B6 de la tanda 3) | bloqueadas por el gate | comprables si están en zona (ICHR en COMPRA) |
| NRG | la venta a LS Power ($3,8B) estaba en `debt_repaid` (neutro en el puente) → a `fcf_cumulative` + dividendos explícitos | EN_REVISION (bear ×3,7 puente↔memo) | VIGENTE / MANTENER 9,1% |
| AG1.DE | bloqueo manual levantado (la regla nueva de caja corrige la reclasificación ABS; la guía €250M vs €262M ≈ 1pp queda anotada) | EN_REVISION manual | VIGENTE / MANTENER 14,1% |
| HIMS | falso positivo de prensa (Hepsiburada "HEPS") | EN_REVISION | VIGENTE / RECORTE |
| **INTR** | conteo por clase verificado en la nota 23.a de los intermedios al 30-9-2026: A 325.822.548 + B 115.720.675 = 441.543.223 = market cap/precio (0,0%). La ficha ya valuaba con ese total; solo se levantó el bloqueo | EN_REVISION / COMPRA | **VIGENTE / COMPRA 16,7%** |

Después de la corrida del PM (23-12 ~15:20Z) se resolvieron las 3 EN_REVISION que quedaban, sin deep (ninguna estaba en
zona de compra; las 58 fichas quedan VIGENTES):

| Ticker | Motivo | Resolución (verificada en la fuente primaria) | Zona |
|---|---|---|---|
| MTZ | 8-K 5.02 del 22-12 posterior a la tesis | leído: se retira un director independiente (Robert J. Dwyer) el 31-12. Gobierno, no toca la tesis | RECORTE 7,6% (sin cambio) |
| ZETA | conteo de acciones (feed 239,3M vs XBRL 510,9M) | portada del 10-Q: A 231.820.551 + B 23.638.426 = 255.458.977 (+~10,2M Tealium) ≈ market cap/precio 262,9M. El 510,9M es el doble conteo de H1 | RECORTE 7,2% (sin cambio) |
| TE | conteo de acciones viejo tras la dilución de diciembre | prospecto 424B5: 413.388.132 acciones post-oferta (con pre-funded, Evervolt en abeyance y ATM). La ficha tenía 453,0M: el feed (360,2M) ya incluía parte de las emisiones y los ajustes del Analista las volvían a sumar | RECORTE −16,8% → −15,2% |


## 4. Qué cazó el Verificador / el motor en los 29 deeps (determinismo informando, no decidiendo)

- **Veredictos de ingesta:** 28 PASS, 1 REVIEW (ZETA: "claim no-central c6 contradice XBRL: 255,5M vs 510,9M" —
  el que está mal es el XBRL del pack, H1). 3 nacieron EN_REVISION (INTR, TE, ZETA), todas por conteo de acciones.
- **Fuente no primaria en claims centrales:** CSU.TO 3 (emisor sin SEC), STRL 2, AVAV, USAR, AAOI, VICR, ZETA 1.
- **"Mid-cycle SUPERA el récord histórico — expansión, no normalización":** 9 de 29 (AVAV, MP, AXTI, AAOI, VICR, STRL,
  ZETA, GNRC, FN). En la tanda 3 eran 8 de 16. El motor marca; no gatea.
- **Tope del memo (puente ≠ memo >5% en algún escenario → la ficha usa el menor):** 6 de 29 (EXE, USAR, TE, ASPI,
  WOLF, APLD). En APLD el puente daba bull $54,40 / base $31,46 y el memo $46,53 / $27,01: la ficha usa el memo y
  APLD queda en COMPRA por 1,6% (solo puente: 19,0%).
- **Probabilidades:** ningún escenario "SIN fundamento" (todos traen `justificacion_prob`). Pero ver §5.3: la
  distribución sigue agrupada.
- **Ajustes de balance:** 25 de 29 deeps declararon ajustes; el Verificador rechazó 2, los dos en CSU.TO
  (`caja_adicional` $663M y $106M por participaciones en Asseco/Topicus: "sube el valor sin respaldo verificable"). Es
  la asimetría que marcó IA2 (g): un ajuste que BAJA valor nunca se rechaza; uno que lo SUBE, sí.
- **Cuello:** las 29 fichas nuevas tienen `cuello = null` (el clasificador de cuellos se retiró; el cuello quedó como
  estructura de búsqueda del discovery). Informativo.

## 5. FOCO DEL OPERADOR — ¿PM conservador o el sistema no ve el alpha futuro?

El operador cree que "no compra nada" significa que el prompt del PM es muy conservador o que el sistema no distingue
el alpha futuro (su foco desde el principio: tesis power-law en industrias del futuro). Caso que le importa: **SHMD**
(RECORTE −9,5%). Lo que sigue son **datos para que las IAs juzguen**, no conclusiones.

### 5.1 Dónde muere cada nombre "de futuro": en el escenario BASE, antes del PM

"P(bull) implícita" = la P(bull) que hace E[V] = precio (retorno 0), moviendo masa entre bear y bull con la P(base)
fija. "P(bull) requerida" = la que hace falta para llegar al hurdle de su clase al horizonte. Ambas con los valores
de escenario de la ficha.

| Ticker | Clase | Horiz. | Ret. esperado | Bull/P | Base/P | Bear/P | P(bull) BORJA | P(bull) implícita en el precio | P(bull) requerida |
|---|---|---|---|---|---|---|---|---|---|
| OKLO | especulativa | 5a | −10,6% | 2,43x | **0,59x** | 0,08x | 10% | 28% | 92% |
| WOLF | especulativa | 5a | −7,1% | 2,24x | **0,71x** | 0,09x | 15% | 29% | 98% |
| USAR | especulativa | 5a | −7,6% | 2,58x | **0,52x** | 0,00x | 15% | 28% | 85% |
| ASPI | especulativa | 5a | −11,9% | 2,81x | **0,36x** | 0,05x | 12% | 29% | 83% |
| TE | especulativa | 3a | −16,8% | 3,28x | **0,41x** | 0,00x | 12% | 25% | 47% |
| SHMD | especulativa | 3a | −9,5% | 2,12x | **0,71x** | 0,00x | 20% | 32% | 67% |
| LEU | satélite | 5a | −7,8% | 1,96x | **0,65x** | 0,13x | 15% | 33% | 88% |
| WULF | satélite | 3a | −10,6% | 1,63x | **0,79x** | 0,11x | 15% | 34% | 68% |
| MP | satélite | 4a | −8,8% | 1,49x | **0,74x** | 0,08x | 20% | 42% | 95% |
| LYC.AX | satélite | 3a | −6,4% | 1,43x | **0,79x** | 0,40x | 20% | 38% | 89% |
| POET | especulativa | 5a | +5,8% | 3,46x | 1,36x | 0,58x | 15% | 4% | 56% |
| GLXY | satélite | 3a | +5,5% | 2,90x | 1,35x | 0,00x | 15% | 9% | 27% |
| IREN | especulativa | 3a | +19,5% | **5,88x** | 1,52x | 0,19x | 15% | 3% | 15% |
| APLD | satélite | 5a | +15,4% | 4,36x | 2,53x | 0,00x | 15% | <0 | 14% |

Lectura (para chequear):
1. **En 10 de los 14 nombres de "futuro", el escenario BASE del Analista vale MENOS que el precio** (0,36x–0,79x). No
   es el hurdle ni la P(bull): con la P(bull) que implica el mercado (25–42%) el retorno sería ~0%. El Analista dice que
   el caso más probable ya está más que pagado. **El PM nunca ve estos nombres como comprables**, por diseño: su prompt
   no puede crear un upside que la ficha no tiene.
2. **El bull está acotado a ~1,4x–3,5x a 3–5 años** en todos salvo IREN (5,9x) y APLD (4,4x). En la mediana de las 58
   fichas, bull/P = 2,14x. Para una tesis power-law (los ganadores hacen 5–10x+) eso es un bull "de compounder", no
   de opcionalidad. Y la regla de la clase especulativa exige **V_bull ≥ 5× el precio** para ser COMPRA → **de 8
   especulativas, solo IREN puede llegar a COMPRA aunque cambien las probabilidades.**
3. **El mercado asigna 25–42% de probabilidad al bull en estos nombres; BORJA, 10–20%.** Puede ser que BORJA tenga razón
   (nuclear/SiC/tierras raras/cripto con precios de burbuja) o que el método no sepa poner masa en la cola derecha. Sin
   track record no se puede saber; la cartera sombra lo va a decir.

### 5.2 El PM y el Auditor son MÁS conservadores que la ficha

Con 2 fichas en COMPRA el 22-12 (ICHR 18,4%, CSU.TO 15,4%) y AG1.DE/IREN a 1–3% de su gatillo, el PM compró solo
CSU.TO 6%.
ICHR quedó afuera porque el **Auditor pidió re-normalizar el EBITDA** y el PM lo aceptó: *"mid-cycle $150M × 10x +
caja neta da ~$40/acción, que desde $28,86 rinde ~11,5%/año, bajo el hurdle"* (la ficha, con EBITDA terminal $165M,
daba 18,4%). En la tanda 3 pasó lo mismo con AG1.DE. Hay **dos capas de conservadurismo apiladas**: (a) escenarios del
Analista (estructural, §5.1) y (b) PM + Auditor que revisan hacia abajo los pocos que pasan. El Auditor no tiene un
espejo: nadie le pide al PM que revise hacia ARRIBA una ficha en RECORTE con evidencia nueva a favor.

### 5.3 Las probabilidades siguen pareciendo de plantilla

En las 58 fichas se usan solo 8 valores de P(bull): **20% en 30 fichas**, 15% en 12, 25% en 7, 22% en 3, 12% en 3, y
4%/10%/23% una vez cada uno. Cada escenario trae su `justificacion_prob` (ninguno "SIN fundamento"), pero la mayoría de
los bull se anclan en la misma tasa base (`margin_expand_5y` 20%, "fila sin verificar") + "traslado explicado".
**Esto NO es un pedido de anclar las probabilidades con reglas (§0):** que sean juicio es el diseño. La pregunta es
la inversa: ¿el Analista tiene espacio (y estímulo en su prompt) para separarse de la plantilla cuando su juicio lo
justifica, en las dos direcciones?

### 5.4 Las preguntas de fondo (para las IAs)

- ¿El cuello está en el **Analista** (base y bull sistemáticamente conservadores en negocios de expansión), en las
  **reglas** (bull ≥ 5× para especulativas; hurdle 15% satélite; T de 3–5 años con múltiplo de salida sobre una métrica
  terminal), o en el **PM** (que solo podría equivocarse en 4 nombres)?
- ¿Cómo le damos al PM (y al Analista) espacio para juzgar la opcionalidad de cola **sin agregar reglas**? La
  respuesta esperada no es una regla nueva de valuación sino sacar o aflojar reglas del §0.1 y mejorar la información
  (hechos verdaderos, lo que exige el precio, falsadores fechados que después se cobran en la cartera sombra).
- SHMD: bull 2,12x, base 0,71x, bear 0 a 3 años. ¿Qué tendría que ser cierto para que valga lo que el operador cree, y
  el memo lo descartó con evidencia o por plantilla? (memo SHMD en el paquete de la tanda 2; ficha en §1).
- La prueba controlada que acordamos (una oportunidad claramente barata con datos limpios → ¿el PM compra?) todavía NO
  se hizo. CSU.TO (base 2,05x, bear 0,90x) es lo más parecido: el PM la compró, pero al 6% y escalonada.


## 6. Bugs del DATA PACK que encontraron los propios deeps (sección "problemas de datos" de cada memo)

Las fichas **en general NO están afectadas**: el Analista corrige con ajustes citados al filing y la ficha los aplica
(p.ej. AAOI: `caja_adicional` +$597M por la caja que el pack no ve → deuda neta −$483M correcta). Sí afectan al
triage, a los screens del discovery y a lo que el PM lee del pack (runway, flags). Excepciones que SÍ llegan a la
ficha: H1 (ZETA) y H2 (EXE).

| # | Bug | Casos (esta tanda) | Efecto |
|---|---|---|---|
| P1' | **Tags de caja/liquidez RANCIOS** (el guard de la tanda 3 cubrió la DEUDA rancia, no la caja) | AAOI (`liquidez` de 2015: $8,2M vs $605M reales), KLIC (2017), IESC (dic-2023), TMDX (2022) | deuda neta y EV del pack errados; la ficha se salva por los ajustes del Analista |
| P2' | **FCF y runway con el FY viejo en vez del TTM** | OKLO (runway 326 meses; real ~45-64), USAR (152 meses; FCF TTM −$463M), AMKR ("no quema caja": FCF TTM −$156M), TMDX, AAOI, WOLF | el runway y el "no quema caja" que lee el PM son FALSOS en nombres que queman caja |
| P3' | **Columna anual equivocada tras fresh start / año fiscal partido** | WOLF (los "anuales" son FY2025; el FY2026 está partido Predecesor/Sucesor) | FCF −$1.983M y runway 6 meses falsos |
| P4' | **Métricas `_q` tomadas de una enmienda 10-Q/A** (solo firma) como último trimestre | OKLO | capex/OCF trimestrales viejos |
| P5' | **Conteo de acciones:** preferidas sumadas como comunes (USAR, 1,22M); split no ajustado en `shares_outstanding_1y` (IESC: "dilución 100%" artefacto); suma de portada con fila combinada (ZETA, H1) | USAR, IESC, ZETA | dilución y valor por acción errados en el pack |
| P6' | **Revenue contaminado / no económico** | VICR (incluye $45M de acuerdo de patentes), GLXY (revenue BRUTO de trading: EV/ventas 0,07x "ganga falsa") | screens de valuación engañados |
| P7' | **Doble conteo de compromisos fuera de balance** | KLIC ($1.217M en el pack; real $608,65M y son órdenes de inventario, no capex) | usos de caja "no opcionales" inflados |
| P8' | **`recompras` = rescates del trust del SPAC** | OKLO ($215,9M, 10-K de AltC) | señal de recompra falsa |
| P9' | **Extranjeras / emisores 20-F-6-K:** sin barrido de eventos, último periódico mal fechado ("2022" en INTR), acciones de una sola clase | INTR, CSU.TO, LYC.AX | flags espurios (`flag_datos_viejos`, `market_cap_no_reconcilia`) que bloquean la ficha (B8 del anexo) |

Pregunta: P1' y P2' son el mismo patrón que se arregló para la deuda y las acciones (un tag más viejo que el último
periódico no puede anclar; FY ≠ TTM). ¿Guard general "ningún tag de balance/flujo más viejo que el último 10-Q/10-K
ancla un número del pack"?


## 7. Decisiones del PM

### 7a. Ciclo diario del 22-12, 21:50-21:56Z (autónomo, scheduler) — **compró CSU.TO 6%, caja 94%**

Disparo: el ciclo diario despertó al PM por deeps nuevos del goteo en COMPRA (CSU.TO). Código: paquete mecánico ya
desplegado (host reiniciado 20:43Z) + prompt caching. Costo: PM 2 llamadas ($1,04 + $0,45: la re-decisión leyó 420K
tokens de caché), Auditor 2 × ~$0,20, verificador ciego $0,03 → **≈ $2,0**.

**Secuencia (ahora completa en el ledger: `auditoria_inicial` + `auditoria_final`):**
1. **1ª decisión del PM:** ICHR 3% + AG1.DE 3% + CSU.TO 10%.
2. **1ª auditoría (2 objeciones medias):**
   - **ICHR [coherencia]:** la caída del 22-12 no "mejora la entrada": la causa es Citi poniéndose defensivo con semis
     (ciclo medio-tardío, controles de exportación, China) — fuentes de Seeking Alpha del 22-12. Pega en el supuesto
     central (run-rate 3T × 11x). Tesis cambiada [SIN dato nuevo], verificador en REVIEW, +81% desde el mínimo. Pide
     recalcular con EBITDA normalizado o esperar al 4T26.
   - **CSU.TO [evento próximo]:** el 4T26 cae en ≤90 días y el PM a la vez compra el 10% entero y deja "aumento si el 4T
     confirma" → incoherente. El 3T mostró orgánico 2% y salud EE.UU. −10%. Pide escalonar.
3. **Re-decisión:** acepta las dos.
   - ICHR afuera: *"Rehíce el puente con EBITDA normalizado: mid-cycle $150M × 10x + caja neta da ~$40/acción, que desde
     $28,86 rinde ~11,5%/año, bajo el hurdle satélite de 15%… El 18,4% de la ficha descansa en un EBITDA terminal de
     $165M, por encima del mid-cycle y del récord de $121M… la vendí el 17-dic a $32,65 y mi condición de recompra no se
     cumplió: recomprar 5 días después sin dato nuevo sería rotación por precio."* Entra si el 4T26 muestra revenue ≥
     $345M, GM non-GAAP ≥ 16% y OCF positivo, o a ≤ ~$25.
   - AG1.DE afuera: subió a $16,68 (+3% sobre el gatillo), ret 14,1% < 15%, y la facility ABS termina su revolving en
     ene-2027 sin renovación confirmada (evento binario a semanas). Entra ≤ $16,14 con la ABS renovada o tras la guía
     del 24-feb.
   - IREN (+1% sobre el gatillo, 19,5% < hurdle especulativa ~20%, bear −81%) y MKSI (+6% sobre el gatillo, 12,7%)
     esperan sus gatillos.
   - **CSU.TO 6% ahora**, el resto tras el 4T26.
4. **Auditoría final (1 objeción media, CSU.TO [omisión material]):** la tesis dice que la evidencia "todavía no
   muestra" la desaceleración, pero el 3T26 ya la muestra (orgánico total 2%, recurrente 4% vs 5-7% histórico, US
   healthcare −10%, FCFA2S −16%); pide explicitar qué CAGR orgánico asume el puente; el 4T sale ~10-mar, no en feb.
   Severidad media → sin demora.
5. **Gate:** sin restricciones. **Fill:** CSU.TO 3 acciones @ USD 1.919,50 (CAD 2.752,75). Caja 94%.

**Lo que quedó en el ledger:** CSU.TO comprar 6% (conv 0,55; P(bull) 22%; falsador duro revenue FY2027 < $14.500M →
SALIDA; checkpoints orgánico 4T26 y 2027). Caja: *"Ningún otro nombre de la mesa supera su hurdle hoy. Los siguientes
(0522.HK 9,7%, TMDX 9,4%, CRDO 9,2%, TLN 9,1%, NRG 9,1%) le ganan a la caja por ~5 pp, pero rinden bajo el hurdle con
bears de −36% a −64%."* Falsador de caja: la canasta sube >10% al 2027-03-31 y al menos dos de ICHR/AG1.DE/MKSI/IREN
rinden >20% sin tocar sus gatillos. Vendidas (ERO, SANM, VST, MP, EXE): ninguna cumple su condición de recompra.
Deeps pedidos: DLO, NVMI, KLAR.

**Para chequear:** (i) el PM revisó ICHR con un método distinto al de la ficha (EBITDA normalizado × 10x vs el
puente del Analista con EBITDA terminal $165M × 11x): ¿quién tiene razón y debería la ficha cambiar?; (ii) CSU.TO
al 6% con un bear de −9,8% y P(bull) implícita negativa: si es la mejor relación riesgo/retorno de la mesa, ¿6% no
es poco para un core (cap 20%)?


### 7b. Corrida del 23-12, 14:50-14:57Z (pedida por el operador) — **CSU.TO 5,6% → 8%, INTR 3%, ICHR 2%; caja ~87%**

Disparo: `ops.correr_semana_v2 --solo-pm`, después del reinicio del host (14:35Z, paquete IPS + filtro de noticias
vivos) y de liberar INTR (§3). El ciclo diario de las 21:50Z la iba a disparar igual (motivo: deep de APLD en COMPRA);
se adelantó. Packet: posición CSU.TO 5,6%, 55 fichas VIGENTES, **4 comprables** (ICHR 18,4%, INTR 16,7%, CSU.TO 15,4%,
APLD 15,4%), 32 eventos materiales post-deep, radar de 172 nombres. El filtro nuevo descartó 2 titulares que no
nombraban a la empresa (SANM ← nota de TTMI, CRDO ← nota de Astera Labs). Costo: PM $1,58 + $0,66 (la re-decisión leyó
633K tokens de caché), Auditor $0,21 + $0,17, verificador ciego $0,03 → **$2,65**. Mes: $160,1 / $200.

**Secuencia (ledger: `auditoria_inicial` + `auditoria_final`):**
1. **1ª decisión del PM:** CSU.TO 5,6% → 8%, INTR 4%, ICHR 2,5%, caja 85,5%. *"Opero ahora por ATRACTIVO, no para
   bajar la caja… Dependen de tres supuestos distintos: IA contra VMS, Brasil/crédito y WFE… si se dan los tres bears a
   la vez, la pérdida es ≈ 4% del NAV."*
   - **APLD afuera aunque está en zona:** *"supera el hurdle por solo 0,4pp, con bear de cero (p=0,30) y la misma
     exposición a CoreWeave/costo de capital que IREN. El 10-Q del 7-ene resuelve justo su falsador (conteo de
     acciones, precio de la Serie G). Esperar dos semanas tiene valor de información mayor que el edge."*
   - IREN (fuera de zona +1%, 19,5% < 20%), AG1.DE (14,1%), MKSI (12,7%), GNRC (9,9% < 12% core): afuera.
   - **ICHR:** *"Plan anterior: ejecuto la compra de ICHR que el gate frenó el 22-dic, ahora a un precio 12% menor."*
     → ver **H8**: ese "plan anterior" es el de las 14:25Z del 22-12; el de las 21:56Z (rechazo con condición "≤ ~$25 o
     4T26 confirmado") el PM no lo vio.
2. **1ª auditoría (2 medias):**
   - **CSU.TO [omisión material]:** el +4% es solo el orgánico de mantenimiento/recurrente; el TOTAL del 3T26 fue 2% y
     salud EE.UU. −10% → la desaceleración YA está en los datos; recalcular el puente con orgánico ~2% y explicar por
     qué el aumento no espera al 4T.
   - **ICHR [evento próximo]:** REVIEW, entrada sub-piso, tesis cambiada; recortes de precio objetivo (B. Riley, Stifel,
     TD Cowen, Oppenheimer) por pausa de capex de memoria/data center; el 4T26 cae en ≤90 días y no figura como
     catalizador → escalonar o esperar al reporte.
3. **Re-decisión:** CSU.TO 8% (*"recalculé el puente con orgánico total 2%: ~14,5%, contra el hurdle core de 12%; no
   amplío más allá de 8%"*), **INTR 3%** (bajó de 4%), **ICHR 2%** (bajó de 2,5%, *"primer tramo, escalonado hasta el
   4T26"*), caja 87%. Bear conjunto ≈ 3,2% del NAV.
4. **Auditoría final (3 medias, ninguna alta → sin demora):**
   - **ICHR [coherencia]:** sigue en REVIEW con la tesis reescrita sin dato nuevo; *"no es el 'comprado 12% debajo de
     mi venta' en un piso: venía de +16% semanal y +81% desde el mínimo"*; GM non-GAAP 3T26 16%; tratar el tramo como
     opción y rehacer el bear con el precio post-rally.
   - **INTR [omisión material]:** el puente compone "patrimonio a ~17% en BRL" pero el hurdle es 15% en USD; el ROE
     reportado es 15,8% (el ~17% es ROTE); *"con una depreciación del BRL de 5-8%/año y ROE ~15,8%, el retorno en USD
     queda en ~9-11%, por debajo del hurdle"*; pide un supuesto de FX explícito. Además: las "novedades post-deep" de
     INTR (Pyxus, BLS, West International) son de OTROS emisores (ruido).
   - **CSU.TO [coherencia]:** ROIC 12,9% (2024) → 11,7% (2025), Mark Leonard dejó el directorio en mayo-2026; pide
     probar el base con ROIC marginal decreciente y poner al sucesor como falsador.
5. **Gate:** sin restricciones. **Fills:** CSU.TO 1 acción @ USD 1.909,26 (CAD 2.749,14), ICHR 72 @ $28,35, INTR 765 @
   $4,035. Caja ≈ 87%.

**Lo que quedó en el ledger:** CSU.TO aumentar 8% (conv 0,55; falsador: orgánico mant.+recurrente <2% y total <0% en
el 4T26, o mant. <0% dos trimestres, o FCFA2S/acción FY27 <$94 con deuda con recurso >2x EBITDA), INTR comprar 3%
(conv 0,42; falsador: ROE <14% dos trimestres, costo del riesgo >7%, mora >90d subiendo >5,6%, emisión de comunes o
Basilea <13%), ICHR comprar 2% (conv 0,35; falsador: revenue 4T26 <$330M, GM non-GAAP <15%, guía 1T27 <$330M, caja +
revolver <$200M o nueva emisión). Caja: espera los gatillos de IREN, AG1.DE, MKSI y GNRC y el 4T26 de ICHR/CSU.
**Deeps pedidos por el PM: ICHR y MKSI** (re-deeps; ver H10 — el operador había cancelado esos dos re-deeps el 22-12).

**Para chequear:** (i) ¿la entrada en ICHR es una decisión o un artefacto de memoria (H8)? (ii) INTR: ¿el puente de
las extranjeras usa FX constante? Si sí, todas las no-USD están sesgadas a favor de su moneda; (iii) ¿APLD afuera con
15,4% en zona y catalizador el 7-ene es buena discreción o el mismo conservadurismo de §5?; (iv) tamaños 2-3%: ¿son
"opciones" coherentes con un piso guía de 5% o ruido que no mueve la cartera?


## 8. Hallazgos de esta tanda (bugs y huecos, para priorizar)

| # | Hallazgo | Evidencia (verificada) | ¿Cambia una decisión? |
|---|---|---|---|
| H8 | **⚠ La memoria del PM pierde sus propios RECHAZOS.** `ledger.memoria_por_ticker` arma "última decisión por nombre" SOLO con registros `decision`. Un "no compro" (con su condición de entrada) vive únicamente en el `razon_timing` del registro `cartera`, que el packet no muestra. ICHR: 22-12 14:25Z "comprar 3%" [frenada por el gate] → 21:56Z el PM la RECHAZA ("entro con el 4T26 confirmado o a ≤ ~$25 sin dato nuevo") → 23-12 el PM ve como última la de las 14:25Z y escribe *"ejecuto la compra de ICHR que el gate frenó el 22-dic"*, a $28,35 y sin dato nuevo. El Auditor marcó "tesis reescrita sin dato nuevo" pero tampoco ve el plan previo | `backend/agentes/ledger_decisiones.py::memoria_por_ticker` (solo `self.decisiones()`); `packet_pm.py` "MEMORIA POR NOMBRE"; ledger 22-12 21:56Z (sin registro `decision` de ICHR) y 23-12 | **Sí: la compra de ICHR 2% de hoy.** ARREGLADO el 23-12 a la tarde (ver anexo 10) |
| H1 | **El conteo de portada suma DOS veces cuando el 10-Q trae una fila combinada de clases.** ZETA: `CommonClassAAndCommonClassBMember` 255.458.977 + `CommonClassAMember` 231.820.551 + `CommonClassBMember` 23.638.426 = 510.917.954. El guard de `edgar._parse_portada_acciones` solo descarta un total SIN dimensión; una fila combinada CON eje de clase pasa | `conteo_portada('ZETA')` sobre el 10-Q accn 0001193125-26-453696; VICR (2 clases, sin fila combinada) sale bien: 46.148.600 | No hoy (ZETA EN_REVISION, RECORTE). Pero cualquier dual-class con fila combinada nace bloqueado o mal contado |
| H2 | **La deuda rancia que el Analista identifica pero no puede declarar queda en la ficha.** EXE: el memo dice que el `debt_current` $875M del pack (10-Q 1T) se pagó en el 2T (notas 6,75% 2029 rescatadas); la ficha conserva deuda neta $5.475M (incluye esos $875M ≈ $3,8/acción). El paquete mecánico decidió "deuda rancia sin reemplazo fresco se MANTIENE y se marca" (conservador) y el schema de ajustes no tiene un tipo para "deuda del pack ya pagada" (el Analista de INTR usó `caja_adicional` como "reclasificación"; el de EXE no) | ficha EXE `deuda_neta` y `ajustes_balance` (solo +$86M de Twin Eagle) vs memo EXE §problemas de datos 1 | No (EXE RECORTE 7,1%; con la corrección quedaría ~8-9%). Sesgo conservador sistemático |
| H3 | **Emisores 20-F/6-K dual-class nacen EN_REVISION y solo se liberan a mano** (INTR, B8 del anexo). La regla automática "conteo por clase de la portada ≈ market cap/precio ±3%" depende de `dei` en el inline XBRL de un 10-Q/10-K | ficha INTR (motivos previos en el historial) | **Sí:** INTR estaba en COMPRA y era invisible para el PM hasta liberarla a mano |
| H4 | **Asimetría del Verificador con los ajustes** (IA2 (g) de la tanda 3, sin cambio): rechazó los 2 ajustes que SUBEN valor en CSU.TO (participaciones cotizadas en Asseco $663M y Topicus $106M, valor de mercado observable) y nunca rechaza uno que baja | ficha CSU.TO `ajustes_balance` (aplicado=false, "sube el valor sin respaldo verificable") | Posible: CSU.TO con esos ajustes rendiría más (≈ +$36/acción sobre E[V] $3.930) |
| H5 | **El Auditor pidió escalonar CSU.TO "tras el 4T26 (feb)" y después corrigió que el 4T se publica ~10-mar** → el 2º tramo no tiene dato antes de marzo. El PM lo aceptó | ledger 22-12 21:56Z `auditoria_inicial` y `auditoria_final` | No |
| H6 | **Google News sigue devolviendo 429** en la corrida del 23-12 (p.ej. "S stock") y el fallo es silencioso (B2 de la tanda 3, no arreglado) | `data/logs/pm_solo_2026-12-23T1450Z.log` | No visible |
| H7 | **Cupo del plan flat al 95% semanal** (renueva el 28-12 00:00Z): el goteo va a frenar con 26 pedidos en cola (SMCI, NBIS, CCJ, RKLB, COHR, LITE, MRVL, MU, DLO, NVMI, KLAR y 10 europeas) | `rate_limit_event` del goteo 13:10Z | Ritmo de deeps, no decisiones |
| H9 | **El log de la corrida imprime la 1ª decisión, no la final.** `correr_semana_v2` muestra "INTR 4%, ICHR 2,5%, caja 85,5%"; el ledger y los fills son la final (3%, 2%, 87%) | `data/logs/pm_solo_2026-12-23T1450Z.log` vs ledger | No (trazabilidad) |
| H10 | **Los pedidos de deep del PM no respetan su "no antes de" ni las cancelaciones del operador.** El PM pidió re-deep de ICHR "después del 10-K/8-K del 4T26 (feb-2027)" y de MKSI; la cola los tomó como P2 PENDIENTE sin fecha → el goteo los habría corrido apenas hubiera cupo (~28-12), antes del dato que el PM quiere. Además el operador había cancelado esos mismos re-deeps el 22-12 ("no quiero un redeep"). **Cancelados por el operador el 23-12**; la cola no tiene una regla que los frene sola | `data/research_queue.json` (ICHR/MKSI PENDIENTE, origen PM, 23-12 14:57Z) | Gasto de cupo + deep prematuro |
| H11 | **El filtro de relevancia de noticias (A7) NO se aplica a las "novedades post-deep" que ven el PM y el Auditor.** `novedades_post_deep` usa `news.get_news_for_ticker` sin `nombra_empresa`; el Auditor marcó como ruido las de INTR (Pyxus, BLS, West International: otros emisores) | `backend/agentes/novedades_post_deep.py` (sin filtro) vs `noticias_monitor.nombra_empresa`; auditoría final 23-12 | No hoy (el Auditor lo detectó); ruido en el packet |

Además, los bugs del pack de §6 (P1'-P9').


## 9. Preguntas para las IAs

> Recordatorio del §0: el PM emite juicio y decide; el determinismo, lo mínimo y necesario. No propongan reglas
> nuevas sobre escenarios, probabilidades, valor, selección o tamaño; si algo del juicio preocupa, propongan cómo
> mostrárselo al PM/Auditor como información.

0. **Inventario de reglas (§0.1), la pregunta principal:** para cada regla R1-R11, ¿se queda, se saca o pasa a ser
   información para el PM? Justificá cada "se queda" que no proteja hechos ni un límite duro. ¿Hay reglas que
   tocan el juicio y no están en la lista? Estimá con los datos de esta tanda qué habría cambiado sin cada una.
1. **Alpha futuro (§5), la pregunta del operador:** con los datos de §5.1, ¿dónde está el cuello? ¿Los escenarios
   base/bull del Analista son sistemáticamente conservadores en negocios de expansión (nuclear, SiC, tierras raras,
   IA/cripto), o BORJA tiene razón y el mercado paga de más? ¿Qué sacarías o aflojarías (reglas del §0.1,
   prompt del Analista/PM) para que el juicio del futuro tenga espacio, **sin** agregar reglas nuevas? Proponé una prueba que distinga las dos hipótesis con lo
   que hay (cartera sombra, falsadores fechados).
2. **¿El PM es conservador?** En dos corridas con 2 y 4 comprables compró CSU.TO 6% → 8%, INTR 3% e ICHR 2%, y dejó
   APLD. ¿Las tres compras y el rechazo de APLD son buena discreción? ¿Los tamaños (2–8%, 87% caja) son coherentes con
   la directiva "estar invertido; la caja se justifica igual que una empresa"?
3. **ICHR (H8):** ¿la compra de hoy es una decisión defendible por sí sola, o hay que revertirla porque nace de una
   memoria rota? ¿Cuál de las dos lecturas de ICHR es correcta: la ficha (EBITDA terminal $165M × 11x → 18,4%) o la del
   PM del 22-12 (mid-cycle $150M × 10x → 11,5%)?
4. **INTR:** ¿es correcta la objeción de FX del Auditor (puente en BRL, hurdle en USD)? ¿El puente de las extranjeras
   usa FX constante en todos los nombres? ¿El ajuste que neutraliza la "deuda neta" del pack ($2.503M) es correcto para un
   banco valuado por P/E?
5. **Calidad de los 29 deeps (4 anexos):** ¿alguno tiene un error de método o de números que cambie su zona?
   Prioridad: los que están en COMPRA o cerca (INTR, CSU.TO, APLD, GNRC, VICR, TMDX, AAOI) y los de "futuro" con base
   < precio (OKLO, LEU, WOLF, USAR, ASPI, MP, LYC.AX, WULF, TE).
6. **APLD:** ficha en COMPRA por 1,6% con tope del memo (solo puente: 19,0%), bear = 0 con p = 0,30, CoreWeave 27% del
   NOI. ¿Es una ficha sana?
7. **Paquete mecánico (anexo 7):** ¿quedó bien lo que pidieron IA1+IA2 en la tanda 3 (dividendos, demora por nombre, 1ª
   auditoría persistida, guards del pack, regla del tope del memo)? ¿Ves bugs nuevos?
8. **Hallazgos H1–H11 y bugs del pack P1'–P9':** ordenalos por impacto en decisiones. En particular: H8 (memoria de
   rechazos), H3 (dual-class extranjeras), H2 (deuda rancia que el Analista no puede declarar), H4 (asimetría del
   Verificador con ajustes que suben valor) y P2' (runway con FCF del FY viejo).
9. **Intervenciones manuales (anexo 6 §B):** ¿alguna esconde un problema? En especial INTR (B8), NRG (B3) y las cargas
   de factor asignadas sin deep (B1).
