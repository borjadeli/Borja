# PARTE D — La cartera como UNIDAD ECONÓMICA (BORJA, CERRADO 2026-12-09)

> **⚠️ ACTUALIZACIÓN 2026-12-09 (directiva del operador — SUPERA el §2/§3 sobre la canasta).** La "canasta de
> ETFs por defecto" que absorbía el residual **se SACÓ**: el operador no quiere comprar ETFs por inercia ("no
> sé qué hacer con la plata"). **Modelo vigente, simple:** el PM decide TODO — compra EMPRESAS o deja CAJA,
> cada una justificada; **nada automático**. El ETF queda SOLO como **BENCHMARK** (vara de comparación en la
> mesa), NO como algo que el PM compre ni que el código aparque. La "caja deliberada" ya no es un campo: lo que
> el PM no despliega es caja, justificada en `razon_timing`. Donde abajo diga "canasta por defecto / estar
> invertido se cumple con la canasta / el PM compra ETFs", leer esto en su lugar. El resto de la Parte D
> (asignación marginal, mesa, exposición a supuestos, calibración del Analista, etc.) sigue vigente.

> Cerrado tras triangular con IA1 + IA2 (convergieron fuerte; IA2 además revisó el repo en 301e111). Extiende
> Parte C (memoria). **Principio:** el PM deja de elegir acciones de a una y pasa a gestionar una cartera —
> informado, NO gateado. Cero agentes nuevos, cero base nueva; casi todo es RENDER de data que BORJA ya
> genera. **Disciplina obligatoria: una pieza a la vez, de la más barata/valiosa a la más incierta, MIDIENDO.**

## 0. El diagnóstico (las 4 inteligencias de BORJA, IA1 §12)
1. **Empresarial** (valuar una empresa) — existe. 2. **Temporal** (memoria) — Parte C, cerrada.
3. **Sectorial** (cadenas de valor, captura de renta, dependencias) — se diseña acá. 4. **De ASIGNACIÓN**
(convertir oportunidades sueltas en la mejor cartera conjunta) — **la principal pendiente.**
> La preocupación central (IA1, compartida): NO sobre-invertir en la #3 (sectorial) y sub-invertir en la #4
> (asignación). *"BORJA no debería ser el mejor analista de fotónica/energía/defensa/semis; debería ser el
> mejor ASIGNADOR de capital entre esas oportunidades."* Por eso la asignación va ANTES que los sector briefs.
**Evidencia de que el hueco muerde hoy (IA2, repo):** ICHR entró al 5% con convicción 0,35 "porque el mandato
pide ≥5%"; **39/56 fichas tienen P(bull)=tasa base** (sin visión diferenciada); el estacionamiento repartía el
residual por `clusters_peso` (pro-cíclico encubierto) y no se activó en la corrida auditada.

## 1. La función de decisión está mal planteada (el centro — IA1 §4)
Hoy: `empresa atractiva → comprar y sizear`. Debe ser: `cartera actual + oportunidades → mejor cartera
alcanzable`. El PM no evalúa "¿compraría ICHR?" sino **"¿compraría ICHR EN LUGAR DE QUÉ?"** — 4 alternativas
compiten por el mismo dólar: **nueva posición / aumentar una tesis vigente / exposición sistemática (ETF) /
opcionalidad (caja)**. Una empresa puede estar infravalorada y NO merecer lugar (es inferior a lo que ya hay).
Ya hay SEMILLA en el prompt (pm_v1.md §3bis pide "posición en el ranking de valor"), pero es finita: cualitativa,
nombre a nombre, sin ETFs ni caja en la comparación. Se fortalece a una **tabla comparable homogénea** (IA1 §4.2
+ IA2 §4): tenencias + candidatos + ETFs juntos, con retorno esperado por unidad de riesgo, hurdle+margen,
pérdida permanente plausible, calidad de evidencia, catalizadores, factores compartidos, **fuente de
financiamiento** (qué se sacrifica al comprar), liquidez/costos. **SIN score automático — el PM razona.**

## 2. "Estar invertido" = canasta por defecto; la acción entra si le gana a su ETF (IA1 §3 + IA2 §3)
- La **canasta de ETFs con pesos FIJOS que define el OPERADOR** es la cartera por defecto. **NO** el residual
  repartido por `clusters_peso` (eso reintroduce pro-ciclicidad: la atención sigue al calor). → **Cambio de
  código:** reemplazar el reparto `clusters_peso` de `estacionamiento.py` por los pesos fijos del operador.
- Con la canasta por defecto, "estar invertido" **ya se cumple** → una acción entra **solo si le gana a su ETF**
  (hurdle incremental, IA1 §3.3: retorno de la acción − retorno del ETF que venderías × peso). Mata el error ICHR.
- **3 sleeves (IA1 §3.2):** alpha (acciones con ventaja) / beta (ETFs, exposición sistemática sin edge) /
  liquidez (caja = opcionalidad/reducción deliberada). El PM decide el mix; SIN pisos/caps nuevos.
- **Disciplina simétrica (IA2 §3):** justificar por escrito NO solo mucha caja (qué riesgo cubre + qué la haría
  invertir + fecha de revisión) sino también mucha exposición a un sector. Benchmark del PM = la canasta; su
  valor agregado = cuánto se desvía de ella. OJO: los ETFs temáticos tienen beta alta — estar en la canasta es
  decisión del MANDATO (operador), no del PM. Considerar la composición del ETF (SMH + nombres de semis =
  doble exposición) y, si el mandato lo permite, renta fija corta vs caja sin rendimiento. Confirmar `activo`.

## 3. Diversificación por SUPUESTOS, no por etiqueta de sector (IA1 §2 + IA2 §2)
Los caps engañan: ICHR (equipos semis) + SANM (EMS) = dos "sectores", un supuesto (capex de IA); MOD+VST mismo
driver. Al PM se le da (determinista, reusa `factores_carga` + bears de los dossiers):
- **Mapa de exposición a SUPUESTOS:** % del NAV que depende de cada supuesto (vocabulario del campo 4 de las
  fichas de cuello). Medir la cartera **PROPUESTA**, no solo la actual.
- **Correlación empírica** de las tenencias a 60/120d (sin LLM, gratis). Económica > estadística, pero ambas.
- **Pregunta de estrés por supuesto:** "si el capex de IA cae 20%, ¿qué parte de la cartera entra en su bear?"
NO es optimizar mínima-varianza ni un objetivo de diversificación (el power-law NECESITA concentración). La
pregunta correcta: *"¿cuánto retorno esperado sacrifico para bajar una dependencia que ya tengo en exceso?"* —
juicio, no cap. Los caps quedan como PISO.

## 4. Calibración del Analista (IA2 §4 — el hueco que nadie había nombrado, alto valor/bajo costo)
El PM confía en los números del dossier sin saber si están sesgados. Cada trimestre, al salir el reporte, se
compara lo reportado contra el **camino base del dossier** → el PM ve *"los bases del Analista sobreestimaron
el revenue X% en N reportes"*. Reusa el chequeo XBRL + los escenarios; **sin LLM**; es el feedback más rápido
sobre la calidad del análisis. Se corta por arquetipo/mecanismo (conecta con el aprendizaje transferible de Parte C §8).

## 5. Variant perception (IA2 §4 — subir prioridad)
**39/56 fichas: P(bull)=tasa base → sin visión diferenciada.** Un marco sectorial SIN esto EMPEORA el problema
(todos saben que "la fotónica crece por capex de IA"). Un campo por posición: **qué cree el mercado / qué creo
yo / qué evidencia lo resuelve / cuándo**. Costo marginal (un campo más en una salida que ya existe).

## 6. Fichas de cuello = marco sectorial (IA1 §1 + IA2 §1) — estructural, NO direccional
Una ficha por cuello, 1 página, 7 campos (IA2): (1) qué impulsa la demanda y cuánto depende de un solo comprador ·
(2) dónde queda la captura de valor / quién tiene poder de precio · (3) cuál es el cuello y **cuánto tarda la
OFERTA en responder** (lead times — el agregado más filoso de IA1: "el sector puede tener razón y la inversión
estar equivocada") · (4) supuesto clave + observables · (5) dificultad estructural (ciclicidad, concentración,
qué pasa cuando el cuello se resuelve) · (6) **qué ya paga el mercado a nivel sector** (múltiplo agregado vs su
historia + crecimiento implícito) · (7) señales de que el cuello se afloja.
**Anti-pro-cíclico (campos 6+7 son la clave):** el clasificador retirado medía CALOR; esto obliga a mirar qué
está ya en el precio y cuándo se resuelve — lo que la momentum ignora. Descriptivo, sin score/ranking. Lento
(trimestral o ante transición de `nx_nodo`, versionado — reusa `nx_nodo_evento` + ingesta Substack/RSS que ya
existe, lo arma el curador). Resumen siempre en contexto + ficha completa por tool (igual que la memoria).
**Regla de oro:** el sector informa los supuestos de valuación; la valuación informa la oportunidad; el PM decide.
**Cada dossier declara de qué supuesto sectorial depende** (conecta empresa↔sector). Único consumo de LLM real
(~15 cuellos/trimestre → holgado en $100/mes). **Medición obligatoria:** termómetro de pro-ciclicidad = correlación
entre los cambios de peso sectorial del PM y el retorno del sector en los 3-6 meses previos. Si sube tras introducir
el marco, el marco empuja a perseguir → se corrige.

## 7. Lo que se construye y mide después (payoff menos cierto)
- **Escenarios a nivel cartera (IA1 §6):** stress-test de shocks comunes ("¿qué tendría que pasar para que varias
  fracasen a la vez?"). Info, NO gate. Reusa los bears de los dossiers.
- **Reconciliación de hipótesis compartidas (IA1 §5):** cada dossier es razonable solo, pero el conjunto puede ser
  incoherente (supuestos contradictorios; el éxito de una amenaza el margen de otra). Mapa de hipótesis comunes
  desde tesis/falsadores/arquetipos/`factores_carga`.
- **Crowding/posicionamiento (IA2):** short interest, % en ETFs, concentración retail — riesgo de cola de flujos
  (OKLO/RGTI) que el dossier no ve. Datos baratos.
- **Calendario forward orientado al VALOR de la información (IA1 §7 + IA2):** cuándo se resuelve una incertidumbre,
  qué posiciones dependen del mismo evento, cuánto capital expuesto, comprar antes/después. Un earnings de
  hyperscaler puede pesar más que el de varias tenencias. NO pre-earnings trading. Agrega catalizadores+falsadores.
- **Ventana de financiamiento (IA2):** NO régimen macro completo (el agente Macro se retiró con razón) — solo si el
  mercado está abierto a emisiones; define la dilución de las pre-revenue. Macro = contexto de VULNERABILIDAD
  (qué parte de la cartera sufre con tasas/crédito/energía), NUNCA risk-on/risk-off (market timing no demostrado).

## 8. Contexto ideal del PM en 7 bloques (IA1 §9)
1. Mandato e IPS (+ cartera estratégica de referencia) · 2. Estado de cartera (posiciones+ETFs+liquidez+exposiciones) ·
3. Memoria del PM (Parte C) · 4. Contexto sectorial y macro · 5. Oportunidades comparables (fichas) · 6. Riesgo
prospectivo conjunto (dependencias, escenarios, calendario) · 7. Asignación marginal (el razonamiento del PM:
cartera objetivo conjunta, no suma de recomendaciones). Preguntas finales al PM (IA1 §9.7): ¿mejores oportunidades
desde hoy? ¿qué supuestos dominan la cartera propuesta? ¿qué sacrificás para financiar cada entrada? ¿la caja es
decisión o capital sin asignar? **¿por qué la cartera propuesta es superior a mantener la actual?**

## 9. Orden de implementación (fusión IA1+IA2; una a la vez, midiendo)
1. **Canasta por defecto con pesos fijos del operador** (config + reemplazar el reparto `clusters_peso`) — trivial,
   arregla pro-ciclicidad encubierta + presión de "estar invertido". Vuelve la canasta el benchmark del PM.
2. **Competencia entre ideas / asignación marginal** (tabla comparable homogénea; "¿en lugar de qué?") — el centro.
3. **Mapa de exposición a SUPUESTOS + correlación 60/120d** (determinista, reusa `factores_carga`).
4. **Calibración del Analista** (determinista, reusa XBRL).
5. **Variant perception** (un campo por posición).
6. **Fichas de cuello** (Analista baja frecuencia + termómetro de pro-ciclicidad).
7. **Crowding + calendario forward + ventana de financiamiento.**
Pasos 1-5 = config + render determinista + un campo de salida → casi cero LLM nuevo. Solo el 6 gasta LLM (acotado).
`opus_solo` recibe EL MISMO contexto sectorial y las mismas herramientas de cartera que el PM — si no, el factorial
(Parte C §11) mide dos cambios a la vez. **Cada pieza se mide antes de dar la próxima por buena.**

## 10. Lo que NO se hace
Nuevos gates/caps que saquen autoridad al PM · nuevos agentes · nueva base de datos · resucitar el score de cuello
pro-cíclico · ranking agregado de atractivo sectorial · recomendación macro risk-on/risk-off · optimizador de
mínima-varianza. Más contexto NO es automáticamente mejor → se mide si ayuda o solo agrega ruido.
