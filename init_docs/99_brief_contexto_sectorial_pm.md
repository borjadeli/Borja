# BRIEF para triangular — CONTEXTO SECTORIAL PARA EL PM (BORJA, 2026-12-11)

> Para mandar a IAs independientes. **Pregunta central a validar/diseñar:** ¿Cómo le damos al PM un
> **entendimiento CUALITATIVO del sector/industria y de la POSICIÓN de la empresa en él** —para CUALQUIER
> empresa, no solo las de un "cuello" estructural— sin reintroducir el clasificador determinista pro-cíclico
> que ya refutamos? El PM tiene que poder juzgar "¿es una buena empresa en un buen lugar de su sector?".

## 1. El diagnóstico (qué entiende del sector el PM HOY — poco, y mal enmarcado)
- `ficha.cuello` = una **etiqueta**. `negocio_y_posicion_cuello` = un párrafo en prosa del Analista.
- El Analista SÍ analiza posición competitiva ("por qué ESTA empresa captura el valor y no sus clientes/
  competidores") — **pero TODO enmarcado en el CUELLO.** Para una empresa espectacular que NO es de un cuello
  estructural ni de "industrias del futuro" en sentido estricto, ese marco no encaja → el PM no recibe un
  entendimiento del sector/industria ni de la posición de la empresa en términos genéricos.
- `D3 riesgo conjunto` da exposición/pérdida por SUPUESTO (driver), que es adyacente pero NO es "entender el sector".

## 2. La directiva del operador (lo que dispara esto)
El operador va a mandar empresas que **NO necesariamente son de un cuello estructural ni de industrias del
futuro**, pero son **espectaculares**. Quiere que el PM **entienda el sector, el negocio y la industria, y saque
sus propias conclusiones** — entender la POSICIÓN de la empresa en su sector es clave para saber si es buena.

## 3. La HISTORIA (barandas — NO repitan el error)
Ya construimos un **mapa vivo con un clasificador económico de cuellos** (confirmado/promesa) y lo **RETIRAMOS**
(commit 0d89f32). Por qué: un backtest sobre la serie real de MP lo refutó — era **PRO-CÍCLICO** (decía "evitá"
en el piso del ciclo = la compra, "ok" en el pico = comprar arriba), redundante con `futuro.py`, con datos stale.
**Decisión:** la vista de industria la da el Analista/Opus+web como output ESTRUCTURADO, **no un clasificador
determinista**. Lo que querés AHORA (entendimiento cualitativo para juzgar) **NO es ese clasificador** — es lo
que se difirió y nunca se construyó. Barandas que salen de esa historia:
1. **Descriptivo, NO un score/ranking/gate.** Lo genera el Analista/Macro (Opus+web), no un clasificador determinista.
2. **NO gateado por cuello.** Una empresa fuera de cuello tiene que funcionar igual → el marco pasa de "posición
   en el cuello" a "posición en el **sector/industria/cadena de valor**" genérico.
3. **Anti-pro-cíclico**: incluir "qué ya paga el mercado a nivel sector" (múltiplo agregado vs su historia +
   crecimiento implícito) y "cuándo responde la oferta / se afloja el cuello" — lo que la momentum ignora.
4. **NO un modelo de demanda forward determinista** (ya se decidió no construirlo; el Analista lo razona).

## 4. Lo que YA existe (reusar, no construir de cero)
| Pieza | Estado |
|---|---|
| Análisis de posición competitiva por empresa | Analista, campo `invertibilidad` + `negocio_y_posicion_cuello` (cuello-céntrico) |
| Estructura de sectores/cuellos + transiciones | `nx_nodo` / `nx_nodo_evento` / `nx_empresa_nodo` (quedó como estructura de búsqueda del discovery) |
| Exposición/pérdida por supuesto económico | D3 (`auditoria_cartera`, ya en el packet del PM) |
| Discovery por fuente de señal (Substack/insiders/activismo) | roster + inbox (doc 90) |
| Arquetipos económicos | `underwriting.arquetipo` (compounder/ciclica/infra/pre_revenue) |

## 5. Opciones de diseño (para que las IAs elijan/mejoren)
- **A — Ficha SECTORIAL compartida** (una por sector/industria, ~1 página, baja frecuencia, versionada): dinámica
  del sector, dónde se captura el valor, poder de precio, dificultad estructural (ciclicidad/concentración), qué
  paga el mercado hoy, señales de normalización. Reusada por todas las empresas del sector. La genera el Analista/
  Macro.
- **B — Enriquecer el análisis POR EMPRESA**: generalizar `negocio_y_posicion_cuello` → "negocio y posición en el
  sector" para CUALQUIER empresa (sin exigir cuello): estructura de la industria + moat + posición competitiva +
  qué la hace (o no) espectacular en su contexto.
- **C — Ambas**: ficha sectorial (contexto compartido) + posición de la empresa (específica), enlazadas.

## 6. Preguntas abiertas para la triangulación
1. ¿A (sector), B (empresa) o C (ambas)? ¿El valor está en una vista de SECTOR compartida o en mejor análisis
   de POSICIÓN por empresa?
2. ¿Qué campos mínimos hacen que el PM DECIDA distinto? (no una enciclopedia del sector — solo lo que cambia una
   decisión de cartera). ¿Cuáles son anti-pro-cíclicos de verdad?
3. ¿Cómo se define "sector/industria" para una empresa cualquiera sin un mapa determinista? (SIC/NAICS + el juicio
   del Analista, taxonomía abierta, el propio Analista nombra el sector…)
4. ¿Cada cuánto se refresca una ficha sectorial y qué la invalida? (evento estructural, no precio).
5. ¿Cómo entra al packet del PM sin inflarlo? (resumen en contexto + ficha completa por tool, como la memoria).
6. ¿Riesgo de que "entender el sector" vuelva a empujar a perseguir el sector caliente (pro-cíclico)? ¿Cómo se mide?
7. ¿Esto reemplaza, complementa o se solapa con D3 (riesgo conjunto por supuesto)? ¿Y con el arquetipo?
8. Costo: lo genera el Analista (Opus+web) → ¿cuántas fichas sectoriales, con qué frecuencia, entran en $100/mes?

## 7. Qué NO hacer
- NO resucitar el clasificador económico determinista del cuello (pro-cíclico, refutado).
- NO un score/ranking de atractivo sectorial ni un gate por sector.
- NO gatear la entrada por pertenencia a un cuello (la admisión ya es market cap + whitelist, y debe seguir así).
- NO un modelo de demanda forward determinista.
- NO una enciclopedia: solo lo que cambia una decisión del PM.
