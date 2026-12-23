# BORJA · Anexo de auditoría — todo lo que cambió desde la tanda 3 (22-12 14:28Z → 23-12)

23 de diciembre de 2026 · rama `destete-v2-fase3` · ADVISORY · host reiniciado el 23-12 a las 14:35Z con todo esto

Índice: (A) cambios de CÓDIGO, con tres anexos propios que ya existen y se adjuntan; (B) intervenciones manuales sobre
DATOS (fichas, cola), sin código; (C) qué mirar en las corridas reales. Los cambios que **mueven números que ve el PM**
están marcados ⚠.

## A. Cambios de código

| # | Commit | Qué | Anexo / detalle | ¿Mueve números del PM? |
|---|---|---|---|---|
| A1 | `ef52a8f` + `ee91246` | **Paquete mecánico de la tanda 3** (respuesta a IA1+IA2): dividendos en el retorno, `caja_adicional` solo entra a caja con acciones + tipo `activo_no_operativo`, `validar_escenarios`, `_cita_es_filing` exige accession, tope del memo (zona distinta ⇒ NOTA, no bloqueo), Auditor con `ticker` + demora POR NOMBRE, 1ª auditoría persistida, packet saca de BANCA las fichas sin `factores_carga`, pack: capex alternativo + FCF MISSING sin capex + deuda rancia | `cambios_tanda3_paquete_mecanico_2026-12-22.md` (adjunto) | ⚠ Sí (dividendos: 0522.HK, 3445.T, EXE suben; reglas de demora) |
| A2 | `3bb281b` | **Dead-man's-switch:** con el store de fichas vacío el poller ya NO se marca "fresco" (hueco 16→21-12: el candado quedó abierto sin vigilancia y los 8-K de MOD/S/CENX/EXE se vieron con 4-8 días de atraso) | abajo §A2 | No (candado) |
| A3 | `fbc1326` | **B1:** `data/noticias_revisadas.json`: un titular ya revisado y descartado no reabre la ficha (NRG/Trefis) | abajo §A3 | Indirecto (candado) |
| A4 | `b0ef12b` | Consola del dashboard: los pegados largos ya no se truncan | — | No |
| A5 | `3908a75` | **B4:** prompt caching del paquete del PM (bloque estable con `cache_control` + bloque variable después). El contenido del prompt NO cambia | abajo §A5 | No (costo) |
| A6 | `31a1bdd` | Las 7 pantallas del dashboard a la realidad v2. Bug real: Cartera/Inicio valuaban extranjeras con precio NATIVO (CSU.TO en CAD contra costo en USD = +43% falso) | `cambios_pantallas_2026-12-22.md` (adjunto) | No (solo display) |
| A7 | `7a4c13c` | **Filtro de relevancia de noticias:** un titular solo cierra el candado si nombra a la empresa (~20 de 73 alertas eran de OTRA empresa: SPXC bajo CARR, Nvidia bajo SMCI/IREN, Hepsiburada bajo HIMS…) | `cambios_filtro_noticias_2026-12-23.md` (adjunto) | Indirecto (candado) |
| A8 | `7d631d2` | ⚠ **FX en el IPS:** market cap y ADV de las extranjeras llegaban al gate del IPS / embudo en moneda LOCAL como si fueran USD | abajo §A8 | ⚠ Sí (límites de tamaño/liquidez) |
| A9 | `9c3e07a` | ⚠ **IPS:** piso de market cap $150M → $50M + carril MICRO (<$300M → peso máx 5%) + "lo que no se puede comprar no se analiza" + bug: los gigantes (>$60B) eran inadmisibles aunque `gigantes_comprables: true` | abajo §A9 | ⚠ Sí (universo y caps) |

### §A2 — `poller.puede_marcar_fresco(n_fichas, rp)`
- **Antes:** dos caminos marcaban el pipeline "fresco" con 0 fichas (`ops.poller`: "sin fichas que vigilar" → marcar;
  `ciclo_diario`: cobertura 0/0 → True).
- **Regla:** 0 fichas ⇒ NO fresco (la marca previa vence sola a las 26h); con fichas, la cobertura ≥95% de siempre.
- **Tests de circuito** de los dos callers reales (fallan con el código anterior).
- **Pregunta:** ¿hay otro camino que marque fresco sin haber mirado los filings (p.ej. EDGAR devolviendo listas vacías
  con CIK resuelto)?

### §A3 — titulares revisados
- Por ticker, título o URL; compara por URL o por título normalizado (tolera " - Fuente" de Google News). Un titular
  nuevo o de otro ticker sigue marcando. Archivo ausente/roto ⇒ sin efecto.
- **Riesgo a mirar:** que la lista crezca como un "silenciador" manual. Hoy tiene una sola entrada (NRG/Trefis).

### §A5 — prompt caching del PM
- Verificado contra la API real: 2ª vuelta 12.398 tokens leídos de caché. En la corrida del 23-12 mirar `cache_read`
  en `llm_calls` de la re-decisión (debería ser ~el paquete entero).

### §A8 — `market_data.montos_usd(snap, fx_fn)`
- **Antes:** `contexto_de` (gate del IPS, `pct_adv_max`, puente económico del PM) y `_filtros_embudo` usaban
  `market_cap` / `volumen_diario_promedio_30d` en moneda de cotización. El data pack sí convertía, pero inflaba 100× el
  ADV de Londres (peniques × FX de la libra).
- **Impacto medido:** 7 asiáticas (3445.T, 4975.T, 6315.T, 7826.T, 034020.KS, 042700.KS, 3081.TWO) figuraban como
  gigantes >$60B → el embudo las salteaba y el IPS las capeaba al 10%; GENI.ST ($47M) e ITECH.ST ($82M) pasaban el
  piso; el ADV de VLX.L se leía $648M (real $8M).
- **Regla:** unidad menor (GBp/GBX/ZAc/ILA) ⇒ ADV / 100; el marketCap de Yahoo ya viene en la moneda mayor (verificado en
  6 nombres .L) con chequeo contra precio × acciones por si cambia la convención. Sin FX ⇒ None (dato desconocido, no un
  número falso). +13 tests.
- **Pregunta:** ¿algún otro consumidor de `snap.market_cap` en moneda local quedó sin convertir?

### §A9 — banda de market cap y carril micro (decisiones del operador, 23-12)
- **Piso $50M** (antes $150M; nació junto a un ADV mínimo de $3M ya retirado; la liquidez la cubre `pct_adv_max`). Una
  sola regla en `config/ips.yaml` + `ingreso/universo.py` (lo fija un test) + prompt de discovery.
- **Carril MICRO:** <$300M ⇒ peso máximo 5% (espejo de los gigantes al 10%). Una sola función `ips.tope_por_tamano`
  que usan `IPS.validar` (la tool `validar_ips` del PM) y el clip/drift-trim del orquestador.
- **"Si no se puede comprar, ni la analicemos":** `ops.solicitar` no encola fuera de banda (salvo `--forzar`) y el goteo
  DESCARTA sin deep lo que está fuera de banda (`goteo.no_comprable_fn`). Las posiciones quedan exentas. Primer caso:
  SCE.DE (~$26M) descartada de la cola el 23-12.
- **Bug arreglado de paso:** `orquestador_decision._inadmisible` tiraba a TODO gigante aunque
  `gigantes_comprables: true` → LITE/MRVL/MU (en la cola) nunca se habrían podido abrir. Ahora entran con su cap del 10%.
- +11 tests. Suite completa: 1800 verdes.
- **Preguntas:** ¿5% para <$300M es coherente con `pct_adv_max` (en una micro el ADV suele ser el límite real)? ¿El
  descarte "fuera de banda" del goteo puede tirar un nombre que estaba en banda ayer y salió por precio (borde)?

## B. Intervenciones manuales sobre DATOS (sin código) — directiva "un dato faltante se ajusta directo, no con re-deep"

| # | Cuándo | Qué | Por qué | Backup |
|---|---|---|---|---|
| B1 | 22-12 17:39Z | **Cargas de factor asignadas SIN deep** a ICHR (semis 1, ai 0,5), MKSI (semis 1, ai 0,5, capital 0,5), LMND (idiosincrático 1, capital 0,5), BELFB (defensa 1, ai 0,5), en ficha + dossier cacheado | B6 de la tanda 3: deeps de la plantilla vieja sin `factores_carga` → incomprables por fail-closed | `*.bak_20261222_173928_cargas` |
| B2 | 22-12 17:45Z | **Re-deeps P1 de AG1.DE/ICHR/MKSI CANCELADOS** por el operador ("no quiero un redeep") | los arreglos se aplican rehaciendo la ficha; el método no cambió | `research_queue.json.bak_20261222_cancelar_redeeps` |
| B3 | 22-12 ~20:15Z | **NRG:** la venta a LS Power ($3,8B) estaba solo en `debt_repaid` (neutro en el puente) → sumada a `fcf_cumulative` en el dossier cacheado (+ `dividends` $1,32B explícitos) y `rehacer`. Resultado: VIGENTE/MANTENER 9,4%. El gap restante vs el memo (bear $33 vs $45,5) es deuda RANCIA del memo (LP 1T26 $19,8B vs 10-Q 3T26 $23,05B): el puente está bien | hueco del schema: NO hay campo para venta de activos (el Analista la mete en `debt_repaid`) | `cache_dossiers_v2.json.bak_20261222_nrg_venta` |
| B4 | 22-12 ~20:15Z | **AG1.DE liberada** (bloqueo manual levantado): VIGENTE/MANTENER 14,1%. El ABS sin recurso como pasivo operativo es CONSISTENTE con la métrica post-floorplan del memo (no hay doble conteo); residual chico anotado (guía €250M vs €262M ≈ 1pp) | la regla nueva de caja (A1) corrige la reclasificación ABS | fichas `*_rehacer` |
| B5 | 22-12 22:06Z | **HIMS liberada** (falso positivo de prensa: Hepsiburada "HEPS") → VIGENTE/RECORTE | lo que después generalizó A7 | — |
| B6 | 22-12 ~19:50Z | **32 re-deeps encolados** (P2 OPERADOR) de los nombres que perdieron ficha en el vaciado del 16-12; la ficha vieja (legacy) "no sirve" según el operador. 29 deeps de este paquete salen de acá y de la cola previa | — | `research_queue.json.bak_20261222_redeep35` |
| B7 | 23-12 | **11 europeas encoladas** (lista del operador: SNG.DE, SCE.DE, MRO.L, ELIX.L, XFAB.PA, ITECH.ST, SAVE.PA, WATR.L, VLX.L, ALESE.PA + re-alta KLIN.SW). SCE.DE descartada por A9 | — | `research_queue.json.bak_20261223_lista_europa`, `..._sce` |
| B8 | 23-12 14:50Z | ⚠ **INTR liberada** (EN_REVISION → VIGENTE/COMPRA 16,7%). Motivo del bloqueo: "market cap no reconcilia" + "conteo no reconciliado: 441,5M implícito vs 325,8M". Verificado por mí en la fuente primaria: nota 23.a de los estados intermedios al 30-9-2026 (`sec.gov/Archives/edgar/data/1864163/000207097926000296/a092026_en-isa.htm`): **Clase A 325.822.548 + Clase B 115.720.675 = 441.543.223** (mismos derechos económicos) ≈ market cap/precio 441.543.231 (0,0%). El feed trae solo la Clase A y el XBRL (228,5M) es de 2022. La ficha YA valuaba con 441,5M: solo se levantó el bloqueo; los números no cambiaron | Inter&Co presenta 20-F/6-K: companyfacts no trae el conteo por clase → la regla automática de "conteo por clase de la portada ±3%" (que destrabó SYM) no puede dispararse para emisores extranjeros | `fichas_v2.json.bak_20261223_intr_clases` |
| B10 | 23-12 ~15:20Z | **MTZ, ZETA y TE liberadas** (EN_REVISION → VIGENTE, todas en RECORTE): MTZ 8-K 5.02 leído (retiro de un director); ZETA conteo por clase de la portada ≈ market cap/precio (el XBRL de 510,9M es el doble conteo de H1); TE conteo corregido a 413.388.132 según el prospecto 424B5 (la ficha tenía 453,0M por doble suma) | un dato se arregla en el dato; un evento se lee | `fichas_v2.json.bak_20261223_en_revision_mtz_zeta_te` |
| B11 | 23-12 | **Re-deeps de ICHR y MKSI pedidos por el PM, cancelados** por el operador ("los re-deeps ya habíamos dicho que no") | sin cambio de método ni dato nuevo (deeps del 18-12); el 4T26 lo dispara la cadencia | `research_queue.json.bak_20261223_cancelar_redeeps_pm` |
| B9 | 22-12 | Mails apagados (`SMTP_HOST` comentado; el SMTP fallaba desde ≥21-12: contraseña de aplicación revocada o SMTP deshabilitado) | ningún aviso salía igual | — |

**Preguntas sobre B:**
1. B8: ¿el bloqueo de INTR debería resolverse con una regla general para emisores extranjeros (conteo por clase citado
   a un filing primario en el dossier + ≈ market cap/precio ±3%) en vez de a mano? Hoy cualquier dual-class 20-F/6-K
   va a nacer EN_REVISION.
2. B3: ¿el schema del dossier necesita un campo `venta_activos` (entrada de caja no operativa)? Tocar el prompt del
   Analista cambia su hash; medirlo antes.
3. B1: ¿las cargas asignadas a mano (sin deep) son razonables? Son clasificación, no valuación.

## C. Qué mirar en las corridas reales

- **Demora por nombre (A1):** una objeción ALTA sobre un nombre demora solo ese nombre (`tickers_demorados`). En la
  corrida del 22-12 21:56Z no hubo ALTA; mirar la del 23-12.
- **1ª auditoría persistida (A1):** el registro `cartera` del ledger trae `auditoria_inicial` y `auditoria_final`
  (verificado en la corrida del 22-12 21:56Z: 2 objeciones iniciales, 1 final).
- **Web del Auditor (A1, B3 de la tanda 3):** las objeciones del 22-12 citan URLs del 16 al 22-12 (Seeking Alpha,
  kalkine, csisoftware) → el Auditor SÍ tuvo web efectiva.
- **Caching del PM (A5):** `cache_read` en `llm_calls` de la re-decisión.
- **IPS (A8/A9):** que ninguna extranjera aparezca como gigante por FX; que una micro <$300M quede capeada al 5% en
  `validar_ips`.
- **Noticias (A7):** que no aparezcan alertas de prensa de otra empresa en el packet ni en `data/eventos_v2.jsonl`.
