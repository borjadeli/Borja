# Revisión de pantallas del dashboard — 2026-12-22

Pedido del operador: "¿mis pantallas están todas actualizadas a la realidad?" → "avanza".

## Qué se cambió
| Pantalla | Antes | Ahora |
|---|---|---|
| Barra lateral | Macro v1 (tabla congelada); contador de eventos = tabla `Evento` v1 (siempre 0) | Estado del pipeline (poller / ciclo diario, verde si < 26h = dead-man's-switch); contador = eventos del ledger v2 sin evaluar |
| Banner | "Capital virtual · AUTO-APROBACIÓN ACTIVA" (config v1 que ningún agente v2 lee) | "PAPER TRADING · el PM opera solo el paper · en real es advisory" |
| Inicio (`inicio.html`) | Discovery del 4-nov; "el PM todavía no abrió nada"; flujo con Bear | Fichas vivas + zona COMPRA + en revisión; cola de deeps; último ciclo del PM; posiciones en USD; flujo actual |
| Cartera | Precio NATIVO vs costo USD (CSU.TO: CAD 2.752 vs USD 1.919 = +43% inventado) | Valuación en USD con el mismo borde FX que `paper_pm` (`precios_de`); precio nativo a la vista; último ciclo (caja justificada) |
| Discovery (`descubrimiento_v2.html`) | Solo el agente de propuestas del 4-nov | Research Queue (pendientes + últimos hechos), radar del universo (top 25, rango IPS), inbox X/Substack; el agente viejo queda plegado como histórico |
| Universo | Filtros "Nivel R"/"Score" que no filtraban; botón "+ Nueva Candidata" a ruta inexistente | Filtros reales; indicación `ops.solicitar research TICKER` |
| Decisiones | Digest del ciclo 18-12 abierto arriba (cartera ya vendida); intenciones no ejecutadas mostradas como operaciones | Último ciclo completo (plan, bloqueadas, demoradas, razonamiento, 2 auditorías); "no ejecutada" por nombre; digest plegado y rotulado |
| Eventos (`eventos_v2.html`) | Fuente siempre EDGAR; estado siempre "pendiente"; filtros que no filtraban; botones a rutas v1 inexistentes | Fuente real (EDGAR / Prensa / Reglas); evaluación del ledger de eventos + consecuencia; ficha hoy; noticia revisada/descartada; filtros que filtran; sin botones muertos |
| Costos (`costos_v2.html`) | Sin rastro de los deeps por goteo | Contador de deeps por goteo del mes ($0 medido) + nota del modo |

Código: `backend/ui_v2.py` (lógica testeable), `backend/ui.py` (rutas), `LedgerDecisiones.carteras()` (lectura),
`_ciclo_pm.html` (bloque compartido). Tests: `tests/test_ui_v2.py` (10). Suite: 1764 verdes.

## Por qué hay templates con nombre nuevo
Los templates se leen en vivo, pero `ui.py` recién al reiniciar. Los templates nuevos de 4 pantallas con contexto
nuevo daban 500 en el proceso viejo → se guardaron como `inicio.html`, `descubrimiento_v2.html`, `eventos_v2.html`,
`costos_v2.html`; los viejos (`home.html`, `descubrimiento.html`, `eventos.html`, `costos.html`) siguen sirviendo al
proceso viejo. **Después del reinicio** los 4 viejos quedan sin uso → borrarlos.

## Fuera de pantallas
- HIMS: EN_REVISION por una nota de Hepsiburada (HEPS) que Google News devolvió para "HIMS stock" → titular cargado en
  `data/noticias_revisadas.json` + `ops.rehacer_fichas HIMS --escribir` (backup `fichas_v2.json.bak_20261222_220655_rehacer`)
  → VIGENTE/RECORTE (2,2%), re-verificada con 115 citas del goteo.
- Causa general SIN arreglar (decisión del operador): ~20 de 73 alertas de prensa del log son de OTRA empresa
  (Powell→ENS, Arm→S, Nvidia→NBIS/IREN/CRWV, Marvell→CRDO/COHR/LITE…). Propuesta: aceptar un titular de Google News
  solo si nombra el ticker o el nombre de la empresa.
- Reinicio: `borja.service` no tiene `KillMode` → reiniciar mata el goteo en curso (Popen con start_new_session sigue en
  el cgroup del servicio). Reiniciar con el goteo terminado.

## Qué mirar después del reinicio
1. `/health` → `arranque_proceso` posterior al reinicio.
2. Cartera: CSU.TO con precio en USD (~$1.9k) y "CAD …" debajo; P&L no realizado chico (no +40%).
3. Inicio: "Último ciclo del PM" = el ciclo más reciente del ledger; cola de deeps = pendientes de `research_queue.json`.
4. Decisiones: AG1.DE / ICHR con "no ejecutada"; el digest plegado.
5. Eventos: la fila de HIMS/Hepsiburada como "revisada … descartada, no reabre"; filtro "Pendientes de evaluar" = 14 aprox.
6. Barra lateral: Poller con hora < 1h y punto verde.
7. Borrar `home.html`, `descubrimiento.html`, `eventos.html`, `costos.html` (ya sin uso).
