# BRIEF para triangular — CONTEXTO SECTORIAL Y PROFUNDIDAD DEL PM (BORJA, 2026-12-09)

> Para mandar a IAs independientes. BORJA es un sistema de PM de IA (advisory) para small/mid caps de
> industrias del futuro. Un PM-LLM decide la cartera; el determinismo informa y limita (NO elige nombres ni
> tamaños). Ya cerramos un diseño de MEMORIA del PM (continuidad con sus propias decisiones). Este brief es
> OTRO eje: **¿el PM entiende los SECTORES/industrias en los que invierte, y qué más le falta para decidir
> como un PM worldclass?**

## 1. El hueco (verificado en código)
El PM entiende cada EMPRESA en profundidad (recibe un dossier verificado por nombre: negocio, bull/bear,
catalizadores, red flags, falsador, valuación que exige el precio). Pero **NO recibe un marco SECTORIAL**:
- La única entrada "macro" es una nota que escribe el operador a mano (`nota_macro`), **hoy vacía por default**.
- El agente Macro (Opus+web) se **retiró** (su memo rico se descartaba; re-derivaba un marco que ya es del operador).
- Hay tags de sector/cuello por nombre, pero solo alimentan **caps de concentración**, no el entendimiento.

O sea: nadie le cuenta al PM "la fotónica crece por el capex de datacenters de IA; su cuello es X; el supuesto
clave es Y; la dificultad/riesgo estructural es Z; qué hace falta para que la tesis del sector se cumpla". Tiene
las piezas por empresa, no el marco de industria que un PM de Wall Street lleva en la cabeza.

## 2. La MINA a respetar (importante)
BORJA ya construyó un **clasificador económico de cuellos y lo RETIRÓ**: el backtest lo refutó por
**pro-cíclico** (terminaba comprando lo que ya había subido). Conclusión adoptada: el "cuello" sirve como
ESTRUCTURA DE BÚSQUEDA (discovery), no como señal que rankee/decida. Directiva de fondo del operador: *el PM
JUZGA el futuro y DECIDE; el determinismo solo aporta hechos reales + límites duros. Nada de volver a meter un
score determinista que elija sectores.* Entonces: el contexto sectorial tiene que **informar el juicio del PM**,
no convertirse en una señal que compre sectores calientes.

## 3. Directiva nueva del operador (2026-12-09) — estar invertido
**"Quiero que estemos INVERTIDOS. Si vamos a estar en cash, tiene que ser una DECISIÓN explícita y
JUSTIFICADA", no un residual pasivo.** Matices ya acordados internamente (a validar por ustedes):
- No contradice la filosofía de PACIENCIA (solo se compra con margen de seguridad; NO se fuerzan entradas a
  nombres caros). La reconciliación es el **estacionamiento**: el residual sin margen va a **ETFs temáticos**
  (invertido en el tema), no a cash muerto. El cash PURO alto exige justificación económica escrita, logueada.
- Va como requisito de juicio + registro, NO como cap determinista (un piso de inversión duro contradice el norte).
- Pregunta para la triangulación: ¿cómo se asegura "estar invertido con criterio" sin empujar al PM a comprar
  caro para llenar la cartera? ¿El estacionamiento en ETFs es la respuesta correcta o hay algo mejor?

## 4. Lo que YA tiene el PM (para no proponer reconstruir)
- Dossiers verificados por nombre (Analista Opus+web + Verificador + contraste XBRL).
- Valuación que exige el precio (reverse-DCF/T*, burden, cobertura de backlog, FCF yield, percentil del cuello).
- IPS con caps de concentración (sector 30% / cuello 35% / factor común 30% / peso 20%).
- Registro append-only de todas sus decisiones + objeciones del Auditor + falsadores.
- MEMORIA de sus propias decisiones (diseño recién cerrado: tesis original + track + aprendizaje por mecanismo).

## 5. Preguntas a triangular
1. **Contexto sectorial:** ¿qué marco de industria debería recibir el PM al decidir (crecimiento, necesidades,
   supuestos, cuellos, dificultades/riesgos estructurales de cada sector), y CÓMO entregarlo sin recrear una
   señal pro-cíclica? ¿Determinista desde datos, un agente de contexto, o nota del operador enriquecida?
2. **Diversificación:** hoy es un CAP duro. ¿Debería el PM RAZONAR la diversificación como objetivo de riesgo
   (elegir sectores poco correlacionados), o alcanza con los caps? ¿Cómo sin volverlo un optimizador ciego?
3. **Estar invertido / caja justificada** (§3): ¿la reconciliación con PACIENCIA vía estacionamiento es correcta?
4. **La pregunta abierta que pidió el operador:** más allá de la memoria y el contexto sectorial, **¿qué MÁS le
   falta al PM para decidir bien?** (p.ej.: razonamiento a nivel CARTERA y no solo nombre-a-nombre; correlación
   entre tesis; calendario forward de catalizadores; gestión de tamaño por correlación; manejo de liquidez;
   sensibilidad a régimen macro; algo que no estemos viendo). Queremos el hueco que no nombramos.

## 6. Restricciones de diseño (todas las propuestas deben respetarlas)
- Sin nuevos gates/caps deterministas que le saquen autoridad al PM (informar, no decidir).
- Preferir reusar el sustrato existente (dossiers, XBRL, arquetipos, mapa de cuellos como estructura, IPS) a
  construir agentes/bases nuevas.
- Cuidar el presupuesto LLM ($100/mes en fase de construcción).
- No reintroducir el score de cuello pro-cíclico ya refutado.
