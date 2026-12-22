# Auditoría del CONJUNTO — tanda 3: 16 deeps nuevos + 10 fichas destrabadas + PM sobre un universo de 29 — 2026-12-22

> **Contexto.** Después de la tanda 2 (6 deeps → el PM vendió ERO/HIMS/OSCR y quedó 100% caja), el **goteo
> autónomo** corrió 16 deeps nuevos de la Research Queue entre el 21-12 21:00Z y el 22-12 11:34Z: MTZ, EME, SANM,
> AG1.DE, 3445.T, CENX, TGB, MOD, TLN, POET, VST, CIEN, UEC, 0522.HK, CRDO, S. Son 5 extranjeras (AG1.DE, 3445.T,
> 0522.HK, TGB, POET) y 11 de EE.UU. El 22-12 además se destrabaron **sin deep nuevo** 10 fichas EN_REVISION por un
> motivo concreto (reglas nuevas, anexo de cambios §16-22). Resultado: el universo pasó de 13 fichas (6 VIGENTES, 7
> EN_REVISION, al 21-12 20:37Z) a **29 fichas, todas VIGENTES**. El PM corrió una vez sobre ese universo.
>
> **Cómo se corrió.** Los 16 deeps en plan flat (Claude Code de Analista, Opus 5.5 effort high, corridas
> desatendidas `goteo_cola_*` lanzadas por el scheduler de BORJA, tandas de 3 retomadas por cupo), con el MISMO
> Verificador, backfill, caché y ficha que el deep pago (`ops.ingestar_dossier`, con citas nativas). Las 10 fichas destrabadas: `ops.rehacer_fichas` ($0, sin LLM). El PM: `ops.correr_semana_v2
> --solo-pm` (API de BORJA) el 22-12 a las ~14:25Z, después de reiniciar el host con el código nuevo.
>
> **Archivos del paquete (4):**
> 1. este documento (resultados, hallazgos, decisión del PM, preguntas);
> 2. `auditoria_tanda3_memos_A_2026-12-22.md`: memos completos de AG1.DE, TLN, 0522.HK, 3445.T, CRDO, MTZ, S, TGB;
> 3. `auditoria_tanda3_memos_B_2026-12-22.md`: memos completos de VST, POET, SANM, CENX, EME, MOD, CIEN, UEC;
> 4. `cambios_post_tanda2_para_auditoria_2026-12-21.md`: el anexo de cambios de código desde la tanda 2 (los que
>    mueven números que ve el PM están en "revisar con atención").
>
> **Qué evaluar:** (1) ¿la calidad de los deeps se sostiene sin supervisión humana, en 16 nombres y 5 extranjeras?
> (2) ¿las reglas que destrabaron las 10 fichas (tope del memo, deuda citada al filing, etc.) son sanas o esconden
> problemas? (3) con 29 fichas, 2 en COMPRA y 3 en MANTENER, ¿el PM despliega bien o sigue sesgado a caja?
> (4) ¿qué bugs del pack arreglar primero?

## 1. El universo al 22-12 — 29 fichas VIGENTES (salida real de la ficha viva)

Ordenado por zona y retorno esperado. "Ret. esperado" = retorno anual ponderado por las probabilidades a ese
horizonte; el hurdle de COMPRA es 15%. "Ajuste balance" = ajustes fuera del FCF que el Analista declaró y el motor
aplicó (signo: + suma valor al accionista, − resta). "Tope memo" = la ficha valúa cada escenario con el MENOR entre
el puente y el valor del memo (regla nueva, anexo §16).

| Ticker | Deep | Clase | Zona | Ret. esperado | Pérdida bear | E[V]/P | Horiz. | P bull/base/bear | Ajuste balance aplicado | Tope memo | Origen |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ICHR | 2026-12-18 | satelite | COMPRA | +16.0% | -58.7% | 1.56x | 3a | 25/50/25 | — | — | anterior |
| AG1.DE | 2026-12-22 | satelite | COMPRA | +15.2% | -55.6% | 1.76x | 4a | 20/55/25 | +1,700 M$ (2) | — | deep nuevo |
| IREN | 2026-12-21 | especulativa | MANTENER | +16.0% | -82.7% | 1.56x | 3a | 15/50/35 | — | — | anterior |
| MKSI | 2026-12-18 | satelite | MANTENER | +10.5% | -41.1% | 1.35x | 3a | 25/50/25 | — | — | anterior |
| TLN | 2026-12-22 | satelite | MANTENER | +9.0% | -55.8% | 1.30x | 3a | 25/55/20 | -1,615 M$ (2) | — | deep nuevo |
| 0522.HK | 2026-12-22 | satelite | RECORTE | +6.9% | -42.2% | 1.22x | 3a | 20/50/30 | +223 M$ (2) | — | deep nuevo |
| 3445.T | 2026-12-22 | satelite | RECORTE | +6.8% | -41.6% | 1.22x | 3a | 20/55/25 | -275 M$ (2) | — | deep nuevo |
| CRDO | 2026-12-22 | satelite | RECORTE | +6.4% | -66.9% | 1.20x | 3a | 15/50/35 | -40 M$ (2) | — | deep nuevo |
| MTZ | 2026-12-21 | satelite | RECORTE | +6.0% | -55.2% | 1.19x | 3a | 20/55/25 | -1,656 M$ (3) | — | deep nuevo + rehecha 22-12 |
| S | 2026-12-22 | satelite | RECORTE | +5.8% | -64.4% | 1.33x | 5a | 20/50/30 | -160 M$ (1) | — | deep nuevo + rehecha 22-12 |
| TGB | 2026-12-22 | satelite | RECORTE | +5.5% | -75.1% | 1.17x | 3a | 20/50/30 | -69 M$ (1) | — | deep nuevo |
| VST | 2026-12-22 | core | RECORTE | +4.9% | -62.7% | 1.15x | 3a | 20/55/25 | -6,998 M$ (6) | — | deep nuevo + rehecha 22-12 |
| POET | 2026-12-22 | especulativa | RECORTE | +4.8% | -44.3% | 1.27x | 5a | 15/40/45 | — | — | deep nuevo + rehecha 22-12 |
| SANM | 2026-12-22 | satelite | RECORTE | +3.0% | -69.2% | 1.09x | 3a | 20/53/27 | -470 M$ (2) | — | deep nuevo |
| CENX | 2026-12-22 | satelite | RECORTE | +3.0% | -62.7% | 1.09x | 3a | 20/50/30 | -84 M$ (3) | — | deep nuevo |
| HROW | 2026-12-18 | satelite | RECORTE | +1.8% | -72.5% | 1.09x | 5a | 20/50/30 | — | — | anterior |
| HIMS | 2026-12-21 | satelite | RECORTE | +1.6% | -100.0% | 1.08x | 5a | 15/50/35 | — | sí | anterior + rehecha 22-12 |
| NRG | 2026-12-18 | satelite | RECORTE | +0.8% | -88.6% | 1.02x | 3a | 20/50/30 | — | sí | anterior + rehecha 22-12 |
| ERO | 2026-12-21 | satelite | RECORTE | +0.7% | -84.0% | 1.02x | 3a | 20/50/30 | — | — | anterior |
| OSCR | 2026-12-21 | satelite | RECORTE | +0.5% | -86.5% | 1.03x | 5a | 20/50/30 | — | — | anterior |
| EME | 2026-12-21 | core | RECORTE | +0.3% | -58.3% | 1.01x | 3a | 23/50/27 | -202 M$ (3) | — | deep nuevo |
| MOD | 2026-12-22 | satelite | RECORTE | +0.2% | -55.2% | 1.00x | 1a | 4/86/10 | +199 M$ (1) | — | deep nuevo |
| LMND | 2026-12-18 | satelite | RECORTE | -0.6% | -77.7% | 0.98x | 3a | 25/45/30 | — | sí | anterior + rehecha 22-12 |
| CIEN | 2026-12-22 | core | RECORTE | -0.9% | -74.9% | 0.97x | 3a | 22/53/25 | -82 M$ (2) | — | deep nuevo |
| POWL | 2026-12-18 | watchlist | RECORTE | -1.3% | -73.7% | 0.96x | 3a | 25/55/20 | — | — | anterior |
| BELFB | 2026-12-18 | satelite | RECORTE | -1.9% | -50.4% | 0.94x | 3a | 25/50/25 | — | sí | anterior + rehecha 22-12 |
| SYM | 2026-12-20 | satelite | RECORTE | -4.3% | -88.0% | 0.80x | 5a | 15/50/35 | — | — | anterior + rehecha 22-12 |
| UEC | 2026-12-22 | satelite | RECORTE | -4.8% | -66.0% | 0.78x | 5a | 12/60/28 | +90 M$ (3) | — | deep nuevo |
| SHMD | 2026-12-21 | especulativa | RECORTE | -11.0% | -100.0% | 0.70x | 3a | 20/45/35 | — | sí | anterior + rehecha 22-12 |

**Lectura rápida:** 2 en COMPRA (ICHR, AG1.DE), 3 en MANTENER (IREN, MKSI, TLN), 24 en RECORTE. E[V]/precio
mediano ≈ 1,1x. De los 16 deeps nuevos, solo AG1.DE llega a COMPRA, y por 0,6% (ver §5). Durante la corrida
del PM, NRG volvió a EN_REVISION por un titular (ver B1): el PM vio 28 VIGENTES.

## 2. Los 16 deeps nuevos — por nombre (ficha viva)

### AG1.DE — COMPRA · retorno esperado +15.2% a 4a · E[V] $28.23 vs precio $16.04 · clase satelite

- **Tesis:** Plataforma de autos usados más grande de Europa: compra a particulares (C2B, ~760 sucursales) y revende a 54k+ dealers (Merchant, margen adj 3,9% en 9M26) y a consumidores online (Autohero/Retail, todavía en pérdida: −0,8% en 3T26), con financiación cautiva fondeada por ABS sin recurso. La ventaja es de escala, datos de precio (6M+ transacciones) y logística pan-europea en un mercado de €700B fragmentado (cuota 3,1%, top-20 dealers <6% [CME jun-2026]); no hay cuello ni poder de precio. El EBITDA/unidad Merchant saltó de €58-82 (2022-23) a €378 (3T26) y el grupo fue negativo 7 de 9 años: el cre
- **Vista propia vs consenso:** Mi EBITDA 2027 (€303M) está POR DEBAJO del consenso: coincido en que 2027 está alto. Pero a ~11x TTM, con €604M de caja neta corporativa, el precio exige ~17% de CAGR de EBITDA y mi base da ~19% → diferencia chica, sin variant fuerte (beta con algo de asimetría). Hipótesis no verificada: los screens que leen el EV con ABS sobrestiman el apalancamiento.
- **Escenarios:** bull p=0.2 → $50.18; base p=0.55 → $29.84; bear p=0.25 → $7.13
- **Balance usado:** deuda neta $-647M · caja $2,496M · acciones 221.2M · dilución total 0.04
  - Ajuste caja_adicional $1,739M (aplicado): RECLASIFICACIÓN (no es caja nueva): deuda ABS sin recurso que el pack cuenta como deuda corporativa (pasivos financieros €1.635,0M − repo €11M con recurso parcial = €1.624,0M), respaldada solo por inventario y cartera → pasivo operativo (convención floorplan/captive finance). El schema no tiene un tipo 'deuda_sin_recurso'.
  - Ajuste pasivo_tipo_deuda $39M (aplicado): Leasing corriente que no está en la deuda del pack (Yahoo incluye solo ~€56M no corrientes)
- **Falsador principal:** EBIT IFRS (operating_income_loss) FY2027 < €150M (≈$160,6M al fx del pack): el apalancamiento operativo murió con +8-10% de unidades (DURO, SALIDA, vence 2028-03-31)
- **Notas del Verificador / motor:**
  - central c1: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
  - central c2: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
  - central c3: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
  - calibración bull (D3): ancla 'margin_expand_5y' no verificada contra la fuente — informa, no gatea
  - respaldo de las probabilidades: bull 20% = tasa base margin_expand_5y (20%, fila sin verificar) + traslado explicado · base 55% = juicio fundamentado · bear 25% = juicio fundamentado

### TLN — MANTENER · retorno esperado +9.0% a 3a · E[V] $547.44 vs precio $422.12 · clase satelite

- **Tesis:** IPP mercante de ~15,5 GW (~13 GW en PJM): 90% de Susquehanna (nuclear, PPA con AWS de hasta 1.920 MW a precio fijo hasta 2042), ciclos combinados nuevos Freedom/Guernsey y Cornerstone (5,4 GW comprados en 12 meses con deuda), peakers y RMR. Captura la renta de escasez de capacidad firme existente: PJM quedó 6.831 MW bajo el Reliability Requirement en la BRA 2028/29 y sin collar habría liquidado a $554,72/MW-día [PJM, jul-2026], pero el precio lo topa la política (collar extendido a 2029/30; OPSI pide collar o demora para la BRA de mayo-2027). Ventaja de posición/escala y de asignación de capit
- **Vista propia vs consenso:** Sin diferencia en el corto plazo (2027 70% cubierto, guía creíble). Difiero en la vara y en la durabilidad: el Adj FCF/acción no resta la monetización (~$10/acción en 2027 y ~$18 en 2028), el SBC ni el capex de desarrollo, y el EV real es $29.213M; el precio capitaliza como permanente una renta de escasez topada por la política que se renegocia en 2027. Mi valor a mitad de ciclo es $175-314.
- **Escenarios:** bull p=0.25 → $852.78; base p=0.55 → $539.80; bear p=0.2 → $186.76
- **Balance usado:** deuda neta $10,849M · caja $220M · acciones 43.5M · dilución total 0.024
  - Ajuste pasivo_tipo_deuda $1,500M (aplicado): Obligación por la monetización de ingresos de capacidad PJM 2027/28-2028/29 con Citi (adelanto registrado como pasivo; PJM repaga $432M en 2027, $757M en 2028 y $311M en 2029), posterior al balance del 30-sep-2026
  - Ajuste caja_no_disponible $115M (aplicado): Caja usada en el ASR después del cierre: caja no restringida $335M al 30-sep → $220M al 30-oct (el pack ya descuenta las 3,81M acciones retiradas pero no la caja)
- **Falsador principal:** El precio RTO de capacidad que fije PJM para 2030/31 (BRA programada para mayo-2027, posiblemente demorada a mayo-2028) o un diseño de mercado aprobado por FERC para 2030/31 queda por debajo de $250/MW-día. (BLANDO, RECORTE_50, vence 2028-07-31)
- **Notas del Verificador / motor:**
  - calibración bull (D3): bull sin ancla empírica (sin_muestra): juicio del analista, no calibrable
  - respaldo de las probabilidades: bull 25% = juicio fundamentado · base 55% = juicio fundamentado · bear 20% = juicio fundamentado
  - mid-cycle ebitda $2,250M SUPERA el récord histórico $761M de la serie — no es normalización sino expansión (revisar)

### 0522.HK — RECORTE · retorno esperado +6.9% a 3a · E[V] $12.39 vs precio $10.15 · clase satelite

- **Tesis:** Equipos de back-end (SEMI: wire/die bond, flip chip, TCB, hybrid bonding, fotónica; 3T26 GM aj. 46,6%) y SMT para placas (GM 38,2%); venta transaccional y cíclica, clientes dispersos (top-5 ≈19%, 1S26) y China 42% del revenue. Es PARTICIPANTE del cuello TSV/TCB, no su dueño: lidera TCB chip-to-substrate según la empresa, pero TCB-HBM está postergado y en hybrid bonding el líder es Besi (TAM TCB >US$1,6B a 2028 vs ~US$2,5B de revenue del grupo). La caída de −67% es sectorial (KLIC −55%, Besi −58%, Hanmi −61% desde máximos) y el crecimiento actual es sobre todo del sector (bookings +138% con pul
- **Vista propia vs consenso:** Mi base queda entre los dos: coincido con el consenso en 2027 pero veo normalización en 2028-29 (EBITDA 2029 HK$3,5B, no >HK$5B), y soy algo más alcista que el precio en el mid-cycle (HK$3,2B vs ~HK$2,9B que descuenta). Diferencia chica que no alcanza el hurdle: casi beta del ciclo de AI packaging.
- **Escenarios:** bull p=0.2 → $23.89; base p=0.5 → $11.71; bear p=0.3 → $5.86
- **Balance usado:** deuda neta $-466M · caja $973M · acciones 419.4M · dilución total 0.015
  - Ajuste caja_no_disponible $52M (aplicado): Dividendo interino 2026 (HK$0,97/acción, HK$406,8M) pagado ~31-ago-2026, posterior al balance del 30-jun-2026 que usa el pack: caja que ya no está
  - Ajuste caja_adicional $275M (aplicado): Participación de 18,99% en 603991.SH (asociada recibida por la venta de AAMI) a valor libros: activo no operativo cotizado que NO es caja (posible lock-up no verificado) y cuyo resultado está debajo del operating profit (fuera del EBITDA). El schema no tiene un tipo 'activo no operativo'.
- **Falsador principal:** Operating profit HKFRS (operating_income_loss) FY2027 < HK$2,8B (US$357.434.000): en el año que el consenso ve como el mejor del ciclo, el pico ya pasó (DURO, SALIDA, vence 2028-03-31)
- **Notas del Verificador / motor:**
  - central c1: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
  - central c2: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
  - central c6: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
  - central c7: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
  - calibración bull (D3): ancla 'gr_sales_20_3y' no verificada contra la fuente — informa, no gatea
  - respaldo de las probabilidades: bull 20% = tasa base gr_sales_20_3y (22%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 30% = juicio fundamentado

### 3445.T — RECORTE · retorno esperado +6.8% a 3a · E[V] $32.65 vs precio $26.77 · clase satelite

- **Tesis:** Holding operativo: (1) wafer reclaim 100% propio, #1 mundial ~31% [estimación de la empresa sobre SEMI, 2026, vigencia no comprobada], margen operativo 34-40,6% en 2016-25 y una sola caída de ventas (2019), ROA pre-impuesto ~31%; (2) prime wafers en China vía GRITEK (STAR 688432), del que RST tiene 39,1% económico — cíclico, con presión de precio y subsidios; (3) equipos/materiales/energía de bajo margen. La ventaja real es la escala y calidad en reclaim; la oferta responde (capacidad china/taiwanesa) mientras RST suma +70% de capacidad a 2028; ROIC grupo 10,8% vs WACC 9,0%.
- **Vista propia vs consenso:** Difiero de la lectura 'barata' del screen, no del mercado: el EV/ventas 0,32x es artefacto (35% de la caja consolidada es de minoritarios y falta deuda); el reclaim es gran negocio pero 2026-28 consume caja en capex y el plan 2027 no incluye la pérdida de SGRS; el valor de mercado de GRITEK (3,5x el market cap) es una opción restringida, no un piso. Sin diferencia material a favor.
- **Escenarios:** bull p=0.2 → $53.75; base p=0.55 → $32.70; bear p=0.25 → $15.63
- **Balance usado:** deuda neta $-272M · caja $395M · acciones 26.6M · dilución total 0.006
  - Ajuste caja_no_disponible $216M (aplicado): Porción de los minoritarios (60,9%) de la caja neta de GRITEK (caja RMB 666,9M + activos financieros CP RMB 1.910,3M − leasing RMB 5,5M = RMB 2.571,6M → RMB 1.566M ≈ ¥35,0B al ¥22,36): consolidada en la liquidez del pack pero no es del accionista de RST
  - Ajuste pasivo_tipo_deuda $58M (aplicado): Deuda con intereses que el pack no cuenta: ¥19.869M reportados (corriente ¥3.518M + no corriente ¥16.351M) − ¥10.440M de 借入金 en el pack = ¥9.429M (en 'otros pasivos', sin desglose)
- **Falsador principal:** Operating income consolidado FY2027 < ¥10.000M (≈ $61,82M): el camino base/bull queda descartado (DURO, SALIDA, vence 2028-02-29)
- **Notas del Verificador / motor:**
  - central c4: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
  - central c5: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
  - central c6: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
  - central c7: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
  - calibración bull (D3): ancla 'gr_sales_20_3y' no verificada contra la fuente — informa, no gatea
  - respaldo de las probabilidades: bull 20% = tasa base gr_sales_20_3y (22%, fila sin verificar) + traslado explicado · base 55% = juicio fundamentado · bear 25% = juicio fundamentado
  - ajuste de balance 'Porción de los minoritarios (60,9%) de la caja neta de GRITEK (caja RM' aplicado (es conservador) pero sin respaldo pleno: fuente media_o_busqueda
  - ajuste de balance 'Deuda con intereses que el pack no cuenta: ¥19.869M reportados (corrie' aplicado (es conservador) pero sin respaldo pleno: fuente media_o_busqueda

### CRDO — RECORTE · retorno esperado +6.4% a 3a · E[V] $121.50 vs precio $100.83 · clase satelite

- **Tesis:** Fabless de conectividad para data centers de IA: vende el cable AEC completo con su DSP/SerDes (>90% del aumento de revenue del 2T27), más retimers, IP y ópticos (DustPhotonics). Ventaja de costo (n-1 node) + confiabilidad; ~93-99% del mercado AEC según MaxLinear [prensa oct-2026, vigencia no comprobada] y márgenes de dueño de IP (MB non-GAAP 67,6%, op. non-GAAP 48,6% [EX-99.1 2T27]). Desde ~95% de cuota solo puede perder: entran MaxLinear, Marvell(+Lumentum) y AEC desagregados (Cisco), y un cliente final es ~51% del revenue (xAI). Reinvierte en working capital y M&A óptico, no devuelve capita
- **Vista propia vs consenso:** Sin diferencia material con el precio: con mis probabilidades el E[V] ($121,51) queda 20% arriba en 3 años (6,4%/año). Soy más bajista que el sell-side en durabilidad (cuota desde ~95% solo puede bajar, margen bruto en descenso, un cliente al 50%) y más alcista que el precio en el base ($3,7B FY28).
- **Escenarios:** bull p=0.15 → $254.26; base p=0.5 → $143.34; bear p=0.35 → $33.40
- **Balance usado:** deuda neta $-832M · caja $873M · acciones 189.1M · dilución total 0.09
  - Ajuste pasivo_tipo_deuda $10M (aplicado): Contingente en caja (earn-out) de la adquisición de DustPhotonics, a valor razonable
  - Ajuste pasivo_tipo_deuda $30M (aplicado): Obligaciones por licencias de tecnología (pagos clasificados en financiación)
- **Falsador principal:** Revenue FY2028 (XBRL Revenues del 10-K FY2028, ejercicio a abr-2028) menor a $3.000M: el base exige $3.700M, el bull $4.300M, el bear $2.400M; consenso FY28 ~$4.000M. (DURO, REVISION, vence 2028-06-30)
- **Notas del Verificador / motor:**
  - central c4: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
  - calibración bull (D3): ancla 'gr_sales_20_3y' no verificada contra la fuente — informa, no gatea
  - respaldo de las probabilidades: bull 15% = tasa base gr_sales_20_3y (22%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 35% = juicio fundamentado
  - mid-cycle ebitda $1,100M SUPERA el récord histórico $480M de la serie — no es normalización sino expansión (revisar)

### MTZ — RECORTE · retorno esperado +6.0% a 3a · E[V] $227.93 vs precio $191.11 · clase satelite

- **Tesis:** Contratista E&C de infraestructura en EE.UU. (Power Delivery/T&D + large load, Clean Energy, Pipeline, Communications): vende ejecución y mano de obra calificada escasa; el poder de precio lo tiene el dueño del proyecto, MTZ captura un margen de servicio (Adj EBITDA 8-9%), no una renta. Ventaja = escala, oficios, precalificaciones y balance para avalar; comparable directo Quanta (PWR, mejor mix y gran premio), con PRIM/MYRG/DY en el mismo cuello. El crecimiento 2026 es mayormente inorgánico con deuda (~$3,3B de M&A: McKee, Superior, Murphy) y su ROIC incremental no está demostrado. Backlog 18m
- **Vista propia vs consenso:** No difiero en la demanda: difiero en (a) el costo de crecer con deuda (intereses ~$300M/año, earn-outs sin tope, recompra en pico de deuda) que separa el EPS ajustado del flujo del accionista, (b) la durabilidad del margen 9%+ fuera del mix adquirido y (c) la severidad del bear con leverage ~2,8x. Mi base 2028 ($2,09B) queda ~20% debajo de lo implícito por management.
- **Escenarios:** bull p=0.2 → $362.18; base p=0.55 → $243.84; bear p=0.25 → $85.52
- **Balance usado:** deuda neta $5,343M · caja $482M · acciones 80.3M · dilución total 0.01
  - Ajuste pasivo_tipo_deuda $1,250M (aplicado): Préstamo de 364 días por $1.250M para comprar Murphy (refinanciado con las notas 2030/2034), posterior al XBRL del pack
  - Ajuste pasivo_tipo_deuda $259M (aplicado): Earn-outs estimados de adquisiciones (sin tope; rango no descontado $18-383M)
  - Ajuste pasivo_tipo_deuda $147M (aplicado): Interés minoritario (valor libro) que reclama parte del EBITDA consolidado
- **Falsador principal:** Operating income GAAP FY2027 (XBRL OperatingIncomeLoss, 10-K) < $950M (base ~$1.135M, bull ~$1.290M, bear ~$885M; FY2026E ~$870M): el camino base/bull queda descartado. (DURO, SALIDA, vence 2028-03-15)
- **Notas del Verificador / motor:**
  - central c2: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
  - calibración bull (D3): ancla 'margin_expand_5y' no verificada contra la fuente — informa, no gatea
  - respaldo de las probabilidades: bull 20% = tasa base margin_expand_5y (20%, fila sin verificar) + traslado explicado · base 55% = juicio fundamentado · bear 25% = juicio fundamentado
  - balance: el pack tiene 8-K posteriores a su último XBRL (2026-11-20, 2026-12-07), pero el deep del 2026-12-21 los leyó y los reconcilió (citados en el memo/fuentes; ver ajustes de balance) → no bloquea

### S — RECORTE · retorno esperado +5.8% a 5a · E[V] $45.20 vs precio $34.05 · clase satelite

- **Tesis:** Plataforma de ciberseguridad con IA (endpoint/XDR, cloud, SIEM/datos, seguridad de IA) vendida por suscripción casi toda vía canal; ARR $1.276M (+21%) y 1.754 clientes ≥$100K [10-Q 3T FY27]. Es #2-#4 detrás de CrowdStrike (comparable directo) y Microsoft: crece menos que el líder (pronóstico 3a 18,7% vs 24,8%, StockAnalysis dic-2026, estimación) y el margen bruto bajó 120 pb (77,3% non-GAAP). El NRR dejó de publicarse en número y el SBC es 27,6% del revenue, así que la ventaja tecnológica todavía no se traduce en ganancia para el accionista; en 2026 además desplegó capital fuera del core ($100
- **Vista propia vs consenso:** El crecimiento converge más rápido hacia los billings (+11%), la dilución por SBC (~20% en 5 años) se come buena parte de la expansión de margen, y el múltiplo de salida de un grower de 11% con 25% de FCF está cerca de 7x, no de 10x.
- **Escenarios:** bull p=0.2 → $91.59; base p=0.5 → $46.49; bear p=0.3 → $12.13
- **Balance usado:** deuda neta $-357M · caja $1,955M · acciones 346.9M · dilución total 0.2
  - Ajuste pasivo_tipo_deuda $160M (aplicado): Pasivo fiscal con la Autoridad Tributaria de Israel (acuerdo de evaluación ITA), devenga 7% anual, cuotas hasta FY2031
- **Falsador principal:** Si el revenue FY2028 (ejercicio que cierra 2028-01-31) es menor a $1.380M (+14%), el camino base ($1.427M) queda descartado (DURO, RECORTE_50, vence 2028-03-31)
- **Notas del Verificador / motor:**
  - deuda del inventario del Analista ($1,438M) >20% sobre la del pack ($0M): los instrumentos citan el filing → se usó la del filing (la mayor, conservadora); el pack estaba atrasado
  - calibración bull (D3): ancla 'gr_sales_20_5y' no verificada contra la fuente — informa, no gatea
  - respaldo de las probabilidades: bull 20% = tasa base gr_sales_20_5y (12%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 30% = juicio fundamentado
  - mid-cycle revenue $2,257M SUPERA el récord histórico $1,001M de la serie — no es normalización sino expansión (revisar)

### TGB — RECORTE · retorno esperado +5.5% a 3a · E[V] $7.12 vs precio $6.07 · clase satelite

- **Tesis:** Productor de cobre (ex Taseko, hoy Trekor Metals) con dos activos 100% propios: Gibraltar (BC, open pit de baja ley, ≥19 años de vida, C1 US$2,72/lb en el 3T26) y Florence (Arizona, ISR que produce cátodo, 85 Mlb/año, en ramp-up a nameplate 'early 2027'), más el pipeline Yellowhead (C$2,0B de capex, en evaluación ambiental). Es tomador de precio sin cuello que capture: el diferencial depende casi todo del precio del cobre y, en segundo término, de que Florence llegue a nameplate a C1 ~US$2,0. Comparables del mismo motor: HBM ~4,5-5,9x y ERO ~7,0x EV/EBITDA (agregadores, vigencia no comprobada)
- **Vista propia vs consenso:** No difiero en Florence (el ramp avanza). Difiero en el precio de referencia del cobre (uso US$4,75-5,00, debajo de todos los bancos, por el superávit ICSG de 368 kt en 2027, el recorte de JPM y la devolución del stockbuilding arancelario) y en la gordura de la cola bear (B3 + pared de refinanciación 2029-30): E[V] US$7,12, ~5,4%/año.
- **Escenarios:** bull p=0.2 → $13.11; base p=0.5 → $8.10; bear p=0.3 → $1.51
- **Balance usado:** deuda neta $444M · caja $150M · acciones 366.8M · dilución total 0.03
  - Ajuste pasivo_tipo_deuda $69M (aplicado): Cariboo consideration payable (pagos mínimos y contingentes a Sojitz, Dowa y Furukawa por la compra del 25% de Gibraltar)
- **Falsador principal:** Revenue FY2027 (XBRL revenue del 40-F FY2027, convertido a USD) menor a US$830M (base ~US$970M; bear ~US$810M; TTM hoy US$803M sin Florence a capacidad). (DURO, RECORTE_50, vence 2028-03-31)
- **Notas del Verificador / motor:**
  - calibración bull (D3): bull sin ancla empírica (sin_muestra): juicio del analista, no calibrable
  - respaldo de las probabilidades: bull 20% = juicio fundamentado · base 50% = juicio fundamentado · bear 30% = tasa base mega_proc_minerales (15%, fila sin verificar) + traslado explicado

### VST — RECORTE · retorno esperado +4.9% a 3a · E[V] $171.82 vs precio $148.90 · clase core

- **Tesis:** IPP integrado con retail (~48 GW tras Cogentrix: ~6,4 GW nucleares, ~30+ GW de gas, retail TXU como cobertura natural); captura dos rentas: ~5,3 GW nucleares contratados a 20 años con Meta/AWS/Amazon [10-Q 3T26; 8-K 2026-12-21] y una renta MERCHANT de gas/capacidad/retail cíclica y política, que es la que mueve el valor. Ventaja: escala, integración, M&A a ~$730/kW (muy bajo el costo de construir) y grado de inversión; EV/EBITDA 2027E de pares al 14-may-2026: CEG 12,5x, NRG 10,6x, Talen 8,8x, VST 8,5x [J.P. Morgan/FactSet en 8-K de Dominion; márgenes/ROIC de pares no verificados]. La respuesta
- **Vista propia vs consenso:** No difiero en 2027 (98% cubierto). Difiero en 2028-29: mi base (EBITDA 2029 $9.000M) es más bajista que la trayectoria de la gerencia porque el régimen político texano cambió el 3-nov justo cuando cae la cobertura, y la nuclear contratada es solo ~13% de los MW; con un bear anclado al piso real, el E[V] ($171,8) rinde ~4,9%/año.
- **Escenarios:** bull p=0.2 → $260.70; base p=0.55 → $192.33; bear p=0.25 → $55.59
- **Balance usado:** deuda neta $25,401M · caja $0M · acciones 339.4M · dilución total 0.01
  - Ajuste caja_no_disponible $2,200M (aplicado): Contraprestación en efectivo de Cogentrix pagada después del cierre del balance
  - Ajuste pasivo_tipo_deuda $1,700M (aplicado): Deuda asumida de Cogentrix repagada con caja y líneas de cuentas a cobrar
  - Ajuste caja_no_disponible $1,000M (aplicado): Redención de la preferida Serie A
  - Ajuste caja_no_disponible $1,000M (aplicado): Redención notificada de la preferida Serie B (ejecución no verificada; si no se ejecutó, claim senior por el mismo monto)
  - Ajuste pasivo_tipo_deuda $476M (aplicado): Preferida Serie C remanente (no convertible, 8,875%), senior al común
  - Ajuste pasivo_tipo_deuda $622M (aplicado): Obligación de recompra a plazo del minoritario de Vistra Vision (Nuveen)
- **Falsador principal:** Flujo de caja operativo GAAP FY2028 (XBRL NetCashProvidedByUsedInOperatingActivities del 10-K FY2028) menor a $4.800M (base ~$6.450M, bull ~$7.500M, bear ~$4.600M; TTM hoy $5.762M). (BLANDO, REVISION, vence 2029-03-15)
- **Notas del Verificador / motor:**
  - las salidas de caja declaradas ($4,200M) superan la caja del pack: el excedente ($1,457M) se financió con deuda → entra como deuda neta
  - calibración bull (D3): bull sin ancla empírica (sin_muestra): juicio del analista, no calibrable
  - respaldo de las probabilidades: bull 20% = juicio fundamentado · base 55% = juicio fundamentado · bear 25% = juicio fundamentado
  - mid-cycle ebitda $7,000M SUPERA el récord histórico $5,924M de la serie — no es normalización sino expansión (revisar)

### POET — RECORTE · retorno esperado +4.8% a 5a · E[V] $5.17 vs precio $4.08 · clase especulativa

- **Tesis:** Diseñador fab-light de optical engines (800G/1.6T) y fuentes de luz externas sobre su Optical Interposer (integración a nivel de oblea sin alineación activa); vende a fabricantes de módulos (Lessengers, LITEON, Lumilens), no a hyperscalers. Pre-revenue comercial: ventas FY2025 $1,07M [20-F] y TTM $2,4M [3T26] contra un mercado de óptica Ethernet para IA de $26.000M en 2026 [LightCounting vía MD&A, vigencia no comprobada] → no se puede determinar la posición relativa: margen bruto y precio por engine NO publicados (IFRS sin costo de ventas). Ventaja tecnológica (81 patentes) no probada en volum
- **Vista propia vs consenso:** Sin diferencia material en las ventas 2027 (mi base $30M). Difiero en el piso: la caja por acción (~$4,25 a dic-2026) NO es un piso, porque la gerencia tiene mandato y antecedentes de gastarla (capacidad, préstamo a un tercero no identificado, M&A, honorarios) y la dilución la reparte: E[V] $5,16, solo 1,26x el precio (~4,8%/año).
- **Escenarios:** bull p=0.15 → $13.48; base p=0.4 → $5.30; bear p=0.45 → $2.27
- **Balance usado:** deuda neta $-766M · caja $774M · acciones 174.2M · dilución total 0.15
- **Falsador principal:** Revenue FY2027 (US GAAP, 10-K FY2027) menor a $18M (base 2027 $30M, bull $45M, bear $15M; consenso $28,6M). (DURO, RECORTE_50, vence 2028-03-31)
- **Notas del Verificador / motor:**
  - c2: match NO confirma — la referencia del pack (2025-12-31) es anterior al último filing (2026-03-31)
  - central c2: contrastado contra el documento presentado en la SEC ('774,372,772' textual en ex99-2.htm) — no contra XBRL
  - central c2: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
  - central c3: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
  - central c4: contrastado contra el documento presentado en la SEC ('33,669,803' textual en ex99-2.htm) — no contra XBRL
  - central c4: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
  - central c7: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
  - calibración bull (D3): ancla 'tech_leader_captura' no verificada contra la fuente — informa, no gatea
  - respaldo de las probabilidades: bull 15% = tasa base tech_leader_captura (25%, fila sin verificar) + traslado explicado · base 40% = juicio fundamentado · bear 45% = juicio fundamentado

### SANM — RECORTE · retorno esperado +3.0% a 3a · E[V] $200.02 vs precio $183.08 · clase satelite

- **Tesis:** EMS grande (IMS $12,4B con margen bruto 9,6%; CPS $2,2B con 12,3%) que desde oct-2025 integra racks de IA tras comprar el negocio de manufactura de ZT Systems a AMD ($1,62B + earn-out de hasta $450M; ZT aportó $5B en FY26 [10-K FY26]). Captura valor por escala, footprint en EE.UU./México/India e integración vertical, y es socio preferido de NPI de AMD con un MSA de 5 años. Pero no es un cuello: AMD nombró cuatro ODMs para Helios (Sanmina, Wiwynn, Wistron, Inventec [AMD, may-2026]) y el poder de precio lo tienen el silicio y el hyperscaler. Margen operativo GAAP 4,7% vs Jabil 5,2%, Flex 5,3% y 
- **Vista propia vs consenso:** No difiero en que haya ramp; mi base FY28 ($19,8B) queda ~9% debajo del consenso por el reparto de Helios entre cuatro ODMs, el ramp lento y el margen de rack-scale. Difiero en la durabilidad: ZT ya perdió ~50% en un año y el bear real es −69%, así que a $182,72 (sobre el mid-cycle alto de $165) no hay margen de seguridad.
- **Escenarios:** bull p=0.2 → $343.14; base p=0.53 → $219.17; bear p=0.27 → $56.43
- **Balance usado:** deuda neta $882M · caja $1,676M · acciones 52.8M · dilución total 0.055
  - Ajuste pasivo_tipo_deuda $261M (aplicado): Earn-out de ZT Systems (contingent consideration a valor razonable; máximo $450M)
  - Ajuste pasivo_tipo_deuda $209M (aplicado): Interés minoritario del JV de India (Reliance 50,1%), a valor libro
- **Falsador principal:** Ventas FY2027 (10-K, XBRL Revenues) menores a $16.500M (guía $17,5–19,5B; consenso $18,49B; base $18,0B; bear $15,0B). (DURO, RECORTE_50, vence 2027-11-30)
- **Notas del Verificador / motor:**
  - calibración bull (D3): ancla 'gr_sales_20_3y' no verificada contra la fuente — informa, no gatea
  - respaldo de las probabilidades: bull 20% = tasa base gr_sales_20_3y (22%, fila sin verificar) + traslado explicado · base 53% = juicio fundamentado · bear 27% = juicio fundamentado
  - mid-cycle ebitda $1,100M SUPERA el récord histórico $863M de la serie — no es normalización sino expansión (revisar)

### CENX — RECORTE · retorno esperado +3.0% a 3a · E[V] $30.54 vs precio $27.97 · clase satelite

- **Tesis:** Productor commodity de aluminio primario (770 kt/a: Grundartangi/Islandia, Sebree y Mt. Holly en EE.UU.; 55% de Jamalco) tomador de precio LME + prima regional; ~51% de las ventas a Glencore (30,0% del capital) [10-Q 3T26]. No tiene ventaja de costo propia: lo que captura es una RENTA POLÍTICA (arancel 232 al 50% → MWP de $436/t en 4T24 a $2.411/t promedio 9M26), que si el arancel cae para Canadá va a los importadores y consumidores. La oferta ya respondió (reinicios de Mt. Holly, New Madrid, Golfo, Indonesia) y el mercado paga ~2,5x el EBITDA TTM, igual que a Alcoa (~2,7x), tratándolo como pi
- **Vista propia vs consenso:** Sin diferencia material con el precio: mi base ($29,6) coincide con él. Difiero del sell-side (más bajista) y de la lectura de "2,5x = barato": es 2,5x de una renta política en desarme, no de ganancias normalizadas; el E[V] ($30,7) rinde ~3%/año.
- **Escenarios:** bull p=0.2 → $63.29; base p=0.5 → $29.50; bear p=0.3 → $10.44
- **Balance usado:** deuda neta $-115M · caja $745M · acciones 99.0M · dilución total 0.03
  - Ajuste caja_adicional $32M (aplicado): Caja restringida de la venta de Hawesville (solo capex o inversión en el negocio)
  - Ajuste pasivo_tipo_deuda $34M (aplicado): Pasivo de recompra de créditos de carbono
  - Ajuste pasivo_tipo_deuda $82M (aplicado): Pensiones y beneficios post-retiro devengados (no corriente)
- **Falsador principal:** Operating income GAAP FY2027 (XBRL OperatingIncomeLoss del 10-K FY2027) menor a $300M (base ~$425M; bear ~$220M; bull ~$850M). (DURO, RECORTE_50, vence 2028-03-15)
- **Notas del Verificador / motor:**
  - calibración bull (D3): ancla 'margin_expand_5y' no verificada contra la fuente — informa, no gatea
  - respaldo de las probabilidades: bull 20% = tasa base margin_expand_5y (20%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 30% = juicio fundamentado
  - mid-cycle ebitda $394M SUPERA el récord histórico $250M de la serie — no es normalización sino expansión (revisar)

### EME — RECORTE · retorno esperado +0.3% a 3a · E[V] $696.35 vs precio $690.30 · clase core

- **Tesis:** Mayor contratista de especialidades eléctricas y mecánicas de EE.UU. (+ building services recurrente), 100% EE.UU. tras vender el RU; gana por mano de obra calificada sindicalizada, prefabricación y capacidad de fianzas ($4,36B de exposición, 23% del RPO), con capex ~0,6% de ventas y ROIC ~40%. Los data centers (N&C) pasaron de 10,7% de ventas en FY2023 a 36,7% en el 3T26 y 47% del RPO ($8,74B según el call); el margen EBITDA ajustado está en el récord de la serie (~11% vs 6,3% pre-boom 2018-22, 7,5% promedio 2018-25), uplift casi todo de margen bruto (14,8%→20,0%), ~0,7pp atribuible a mix est
- **Vista propia vs consenso:** Sin diferencia material en 2027 (mi base $23,3B, ~2% debajo, orgánico). Difiero en 2028-29: el capex hyperscaler desacelera de +50% a +12%, la oferta responde (M&A, GMP/cost-plus en geografías nuevas) y aparece riesgo de moratorias → margen hacia 9,6% y valor a mitad de ciclo $421-586 vs precio $689.
- **Escenarios:** bull p=0.23 → $1,075.75; base p=0.5 → $742.36; bear p=0.27 → $287.96
- **Balance usado:** deuda neta $-573M · caja $625M · acciones 43.8M · dilución total 0.004
  - Ajuste pasivo_tipo_deuda $46M (aplicado): Earn-outs de adquisiciones (contingent consideration a valor razonable)
  - Ajuste pasivo_tipo_deuda $6M (aplicado): Leasing financiero
  - Ajuste caja_no_disponible $150M (aplicado): Caja usada en recompras entre el 30-sep y el 23-oct-2026 (~210.765 acciones; el pack usa las acciones del 23-oct con la caja del 30-sep) — monto estimado
- **Falsador principal:** Operating income GAAP FY2027 (XBRL OperatingIncomeLoss del 10-K FY2027) menor a $1.900M (base ~$2.270M; FY2026E ~$2.050M; TTM subyacente ~$1.926M; bear ~$1.610M). (DURO, RECORTE_50, vence 2028-03-15)
- **Notas del Verificador / motor:**
  - calibración bull (D3): ancla 'margin_expand_5y' no verificada contra la fuente — informa, no gatea
  - respaldo de las probabilidades: bull 23% = tasa base margin_expand_5y (20%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 27% = juicio fundamentado
  - mid-cycle ebitda $1,785M SUPERA el récord histórico $928M de la serie — no es normalización sino expansión (revisar)

### MOD — RECORTE · retorno esperado +0.2% a 1a · E[V] $253.03 vs precio $252.40 · clase satelite

- **Tesis:** Tras escindir Performance Technologies (1-oct-2026), Modexus (ex Modine) es un pure-play de enfriamiento: Data Centers (~$1.108M FY26; chillers con free cooling, AHU, CRAH, CDU) y Commercial HVAC (~$974M); FY26 continuo ~$2.100M de ventas y $301M de EBITDA ajustado (14,7%) [Investor Day, 18-nov-2026]. Captura valor por capacidad y velocidad de entrega para pocos hyperscalers (un cliente ~11% de ventas FY26; acuerdo de >$4.000M en 2027-29 con depósito de $165M [10-K FY26]), no por un cuello propietario: el margen bruto de Data Centers cayó 470 pb a 19,7% en el 2T FY27 por supply chain mientras 
- **Vista propia vs consenso:** Sin diferencia material con el mercado (estimo ~90% de cierre en términos o mejor). Matiz: el bear es peor que el target standalone de $160 que se menciona (no afectado $106; valor a mitad de ciclo $101-129) y el riesgo regulatorio no es trivial (CFIUS + lista extranjera no pública).
- **Escenarios:** bull p=0.04 → $295.00; base p=0.86 → $267.35; bear p=0.1 → $113.12
- **Balance usado:** deuda neta $372M · caja $349M · acciones 53.2M · dilución total 0.0196
  - Ajuste caja_adicional $199M (aplicado): Pagos en efectivo de SpinCo (Performance Technologies) a Modexus el 1-oct-2026, posteriores al balance del 30-sep: distribución $156,0M + transferencia $42,6M, usados para repagar el revolver
- **Falsador principal:** El Merger Agreement con Samsung se termina (8-K ítem 1.02), o el voto no llega a 2/3 de las acciones en circulación, o CFIUS/una autoridad antitrust o de inversión extranjera lo bloquea, o al 2027-12-08 (End Date) no cerró sin extensión regulatoria. (BLANDO, SALIDA, vence 2027-12-08)
- **Notas del Verificador / motor:**
  - central c7: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
  - calibración bull (D3): bull sin ancla empírica (sin_muestra): juicio del analista, no calibrable
  - respaldo de las probabilidades: bull 4% = juicio fundamentado · base 86% = juicio fundamentado · bear 10% = juicio fundamentado
  - mid-cycle ebitda $485M SUPERA el récord histórico $422M de la serie — no es normalización sino expansión (revisar)

### CIEN — RECORTE · retorno esperado -0.9% a 3a · E[V] $285.97 vs precio $293.56 · clase core

- **Tesis:** Proveedor puro de sistemas ópticos de mayor escala (módem coherente WaveLogic, line systems RLS, Waveserver, pluggables); cloud providers = 49% del revenue FY2026 (+74%) [EX-99.2]. Captura valor por liderazgo coherente (1,6T, 'ventaja de 2 años' según la empresa) y escala de I+D ($944M), en un mercado concentrado (Huawei, Ciena, Nokia y ZTE >80% [Dell'Oro vía Lightwave, may-2026; cuota individual no publicada]); gana posición: +36% vs mercado ~+16% en 2026 (proyección Dell'Oro). Riesgos de captura: un cliente es ~26% del revenue y los 5 mayores 57% [10-K FY2026], sustitución por IPoDWDM (Marve
- **Vista propia vs consenso:** Sin diferencia material con el consenso en valor: con mis probabilidades el E[V] ($286,0) ≈ precio. Mi base FY2028 es más bajista (revenue $9.900M, EPS ajustado ~$14,7) por digestión y por el 'funding gap' del capex de IA, y el mercado no cobra el costo real del SBC ni el riesgo de los compromisos firmes; eso no alcanza para un variant con alpha.
- **Escenarios:** bull p=0.22 → $528.51; base p=0.53 → $285.44; bear p=0.25 → $73.66
- **Balance usado:** deuda neta $678M · caja $2,636M · acciones 141.8M · dilución total 0.07
  - Ajuste pasivo_tipo_deuda $43M (aplicado): Diferencia nominal−contable de la deuda (costos de emisión diferidos de las notas 2031 y 2030)
  - Ajuste pasivo_tipo_deuda $39M (aplicado): Pasivos por leasing financiero
- **Falsador principal:** Revenue FY2028 (XBRL Revenues del 10-K FY2028) menor a $8.600M, es decir sin crecimiento sobre la guía FY2027 (base $9.900M, bull $11.400M, bear $7.400M; FY2026 real $6.466,5M). (DURO, REVISION, vence 2028-12-31)
- **Notas del Verificador / motor:**
  - calibración bull (D3): ancla 'gr_sales_20_3y' no verificada contra la fuente — informa, no gatea
  - respaldo de las probabilidades: bull 22% = tasa base gr_sales_20_3y (22%, fila sin verificar) + traslado explicado · base 53% = juicio fundamentado · bear 25% = juicio fundamentado

### UEC — RECORTE · retorno esperado -4.8% a 5a · E[V] $4.41 vs precio $5.63 · clase satelite

- **Tesis:** Emisor en etapa de exploración (sin reservas S-K 1300) que extrae uranio por ISR en Wyoming (Christensen Ranch/Irigaray, Ludeman en construcción) y Texas (Burke Hollow/Hobson), con Sweetwater, Roughrider (Athabasca) y UR&C (conversión) en desarrollo; vende 100% a spot. Su ventaja está en los recursos (230,1M lb M&I + 100,0M lb inferidas [10-K FY2026], el mayor portafolio de EE.UU.) y en la caja sin deuda, no en la producción: produjo 229.294 lb en FY2026 y 80.399 lb en el 1T FY27, ~4% de los '~12M lb/año' de capacidad licenciada que declara [8-K dic-2026]. Su comparable directo Ur-Energy produ
- **Vista propia vs consenso:** No difiero en el uranio (spot de $89,78 y largo plazo de $98,50, firmes); difiero en la velocidad y la economía del ramp. Mi base de ventas FY28 es ~40% más baja ($99M), por la evidencia de los tres reiniciadores ISR de EE.UU. y porque, con ~$180M/año de gasto, incluso 2,5M lb en FY2031 apenas llevan el FCF a cero. E[V] $4,44 < precio.
- **Escenarios:** bull p=0.12 → $12.95; base p=0.6 → $3.86; bear p=0.28 → $1.91
- **Balance usado:** deuda neta $-505M · caja $569M · acciones 495.7M · dilución total 0.03
  - Ajuste caja_adicional $97M (aplicado): Participación en Uranium Royalty Corp (URC) a valor razonable
  - Ajuste caja_adicional $37M (aplicado): Inversión en acciones de empresas cotizadas (Anfield y otras)
  - Ajuste pasivo_tipo_deuda $44M (aplicado): Obligación de retiro de activos (ARO, remediación)
- **Falsador principal:** Revenue FY2028 (XBRL Revenues del 10-K FY2028, año al 31-jul-2028) menor a $70.000.000: nivel donde el camino base ($99M) y el bull ($163M) quedan descartados (bear $49M; consenso FY28 $165,5M). (DURO, REVISION, vence 2028-10-31)
- **Notas del Verificador / motor:**
  - calibración bull (D3): ancla 'mega_proc_minerales' no verificada contra la fuente — informa, no gatea
  - respaldo de las probabilidades: bull 12% = tasa base mega_proc_minerales (15%, fila sin verificar) + traslado explicado · base 60% = juicio fundamentado · bear 28% = juicio fundamentado

## 3. Las 10 fichas destrabadas SIN deep nuevo (22-12, `ops.rehacer_fichas`, $0)

Directiva del operador: una ficha EN_REVISION por un motivo CONCRETO se arregla sin re-correr el deep. Mismo camino
que la ingesta (pack de hoy → Verificador → ficha); se re-verificó con las citas nativas cuando existían (goteo) y se
reusó el veredicto guardado cuando no (deeps pagos viejos: BELFB, LMND, NRG, SYM). Detalle de las reglas en el anexo
de cambios §16-22.

| Ticker | Motivo de EN_REVISION | Antes | Después | Regla que lo destrabó |
|---|---|---|---|---|
| BELFB | puente↔memo: el puente valúa el bull 14% por encima del memo | RECORTE 3,6% | RECORTE −1,9% | tope del memo (min por escenario) |
| HIMS | puente↔memo: bear $0,00 vs memo $0,20 ("100% por debajo") | RECORTE 1,6% | RECORTE 1,6% | tope del memo |
| LMND | puente↔memo: bull 10% por encima del memo | RECORTE 5,0% | RECORTE −0,6% | tope del memo |
| MTZ | balance desactualizado (8-K posteriores al último XBRL) | RECORTE 6,0% | RECORTE 6,0% | el deep es posterior a los 8-K y los cita |
| NRG | puente↔memo: bear 46% por debajo del memo | RECORTE 4,5% | RECORTE 0,8% | tope del memo — **solo memo = MANTENER 10,3%** |
| POET | dato central de fuente no primaria sin contraste XBRL | RECORTE 4,8% | RECORTE 4,8% | contraste documental: número textual en el ex99-2 presentado en la SEC |
| S | deuda del Analista $1.438M vs pack $0 | RECORTE 5,8% | RECORTE 5,8% | deuda citada al filing → se usa la del filing (la mayor) |
| SHMD | puente↔memo: bear $0,00 vs memo $0,80 | RECORTE −11,0% | RECORTE −11,0% | tope del memo |
| SYM | market cap no reconcilia (conteo de una sola clase) | RECORTE −4,3% | RECORTE −4,3% | conteo por CLASE de la portada ≈ mcap/precio ±3% |
| VST | caja no disponible declarada $4.200M > caja del pack $2.743M | RECORTE 7,5% | RECORTE 4,9% | caja a 0 + excedente $1.457M como deuda |

Ninguna cambió de zona: las 10 siguen en RECORTE. El efecto es que el PM las ve como VIGENTES (antes las veía en
"FICHAS NO COMPRABLES HOY"). NRG es la única donde la zona depende de la lectura (conservadora RECORTE / solo memo
MANTENER): la ficha lo dice explícitamente.

## 4. Qué cazó el Verificador / el motor (determinismo informando, no decidiendo)

- **Veredictos de ingesta:** 14 PASS, 2 REVIEW (AG1.DE, POET). Ningún FAIL. 4 quedaron EN_REVISION al ingerir (MTZ,
  POET, VST, S) y se destrabaron el 22-12 (§3).
- **Fuente no primaria en claims centrales:** AG1.DE 3, 0522.HK 4, 3445.T 4, POET 4 (las 4 extranjeras sin SEC o con
  20-F/6-K), MTZ 1, CRDO 1, MOD 1. En las extranjeras el Verificador no puede contrastar contra XBRL: el nivel de
  verificación es "solo documental" o menos.
- **"Mid-cycle EBITDA SUPERA el récord histórico de la serie — no es normalización sino expansión":** 8 de 16
  (TLN, CRDO, S, VST, SANM, CENX, EME, MOD). El motor lo marca; no gatea.
- **Probabilidades:** el motor clasifica el respaldo de cada probabilidad (tasa base / juicio fundamentado / SIN
  fundamento). Los 16 deeps nuevos traen `justificacion_prob` por escenario; las únicas "SIN fundamento" son de
  fichas viejas rehechas (HIMS, SHMD).
- **Ajustes de balance (punto 1 de la tanda 2, nuevo en esta tanda):** 15 de 16 deeps (todos menos POET) declararon ajustes fuera del
  FCF; ninguno fue rechazado por el Verificador. Los más grandes: VST −$7.000M (6 ajustes), MTZ −$1.656M, TLN −$1.615M
  y **AG1.DE +$1.739M** (reclasificar deuda ABS sin recurso como pasivo operativo; ver §5).

## 5. Observaciones del armado (para que las IAs las chequeen, no conclusiones)

1. **AG1.DE está en COMPRA por el ajuste ABS.** Retorno esperado 15,2% vs hurdle 15% (0,6% del gatillo). El ajuste
   `caja_adicional` de +$1.739M (≈ $7,9/acción sobre E[V] $28,2) saca de la deuda neta la deuda ABS sin recurso
   (convención floorplan/captive finance). Sin ese ajuste la ficha estaría lejos de COMPRA. Además los 3 claims
   centrales son `company_statement` (sin SEC), veredicto REVIEW. **Pregunta clave:** ¿es correcto sacar el ABS de la
   deuda y, si se lo saca, el FCF de los escenarios es consistente (el crecimiento del inventario/cartera que fondea el
   ABS no debería contarse dos veces)?
2. **MOD es un arbitraje de fusión**, no una tesis: Samsung la compra a $267,35 en efectivo. El Analista lo modeló
   bien (horizonte 1 año, base 86% = complemento de la tasa de ruptura, bear = standalone a 11x), pero la estructura
   queda rara en la ficha (bull y base con la misma métrica, bear con métrica MAYOR). ¿Un target con oferta en
   efectivo debería seguir en el universo invertible?
3. **Expansión vs normalización:** en 8 de 16 el mid-cycle supera el récord histórico. ¿Es optimismo sistemático del
   Analista o es correcto para negocios en expansión estructural (data centers, potencia)? Aun así, solo 1 de 16 llega
   a COMPRA.
4. **Probabilidades:** siguen agrupadas (20/50/30, 20/55/25, 15/50/35), ahora con justificación por escenario. ¿La
   justificación es real o racionalización de la plantilla?
5. **El cuello sigue siendo el precio, no la calidad del análisis:** 24 de 29 en RECORTE, E[V]/P mediano ≈ 1,1x. Las
   IAs de la tanda 2 dijeron que el PM no demostró que sabe desplegar; con este universo, ¿la caja es la decisión
   correcta o el hurdle de 15% es demasiado alto para el mercado actual?

## 6. Bugs del DATA PACK confirmados (re-chequeados el 22-12 contra el pack vivo)

Encontrados por los propios deeps (cada memo tiene su sección "problemas de datos del pack") y verificados hoy
ejecutando `data_pack.ensamblar`. **Las fichas NO están afectadas** (usan el inventario del Analista citado al
filing, regla §16-22), pero sí el triage, los screens del discovery y lo que el PM lee del pack.

| # | Bug | Casos | Efecto |
|---|---|---|---|
| P1 | `deuda_total` usa un tag de deuda LP **rancio** (known_at 2022/2014/2020) aunque haya deuda más nueva; el punto `convertible_debt` existe pero no se suma | S (LP=0 de 2022; convertible $1.408M del 10-Q de dic-26 ignorada → deuda neta −$1.955M), EME (LP de 2014), UEC (LP de 2020) | caja neta sobrestimada; en S, ≈$1.400M |
| P2 | `fcf` = flujo operativo − capex con **capex ausente = 0** | TGB (FCF +$153M vs real ≈ −C$200M), EME | fcf_yield inválido (TGB 6,9% cuando es negativo) |
| P3 | métricas trimestrales `_q` rancias (de un trimestre anterior) | CIEN, MOD | lecturas de tendencia erradas |
| P4 | extranjeras: sin barrido de eventos; TTM rotulado como FY; acciones de la portada vieja del 20-F; `known_at` mal rotulado | 0522.HK, 3445.T, POET | el Analista corrige a mano; el screen no |
| P5 | el pack no ve participaciones cotizadas en asociadas | 0522.HK (603991.SH), UEC (URC $97M) | valor no operativo omitido |
| P6 | `cash_runway_months` dice "falta insumo: liquidez" aunque `liquidez` existe | 0522.HK | ruido |

Pregunta: ¿P1/P2 merecen un guard general (un tag de balance más viejo que el último 10-Q/10-K no puede anclar; capex
ausente ⇒ FCF desconocido, no OCF)? Es el mismo patrón que se arregló para el conteo de acciones (XBRL de >135 días
deja de ser ancla).

## 7. Decisión del PM (solo-pm 2026-12-22, 14:21-14:26Z) — resultado: 100% caja

`ops.correr_semana_v2 --solo-pm` con el universo de §1. El packet: 0 posiciones, 28 fichas VIGENTES (NRG volvió a
EN_REVISION en esta misma corrida, ver B1), radar de 172 nombres, 11 filings post-deep. PM = Opus 5.5 (effort
high, prompt `pm_v2-e17c4501`); Auditor = Sonnet 5.5 (`auditor_v1`). Costo: PM 2 × ~$1,55 + Auditor 2 × ~$0,10 ≈
**$3,3**. Mes: $155,3 / $200.

**La secuencia (reconstruida del log + ledger; la 1ª auditoría NO queda persistida, ver B5):**

1. **Primera decisión del PM:** 3% AG1.DE + 97% caja. ICHR afuera: *"no entra por el motivo (b), rinde bajo el
   hurdle con mi ajuste… el supuesto que objeto es la P(bear) de 25%… con P(bear) 33% el ret_esp baja a ~13%…
   entraría cerca de $28,5"*. MKSI e IREN fuera de zona (gatillos $183,8 y $12,19); el resto con ret_esp entre −11%
   y 9%. Sobre AG1.DE: *"suma un ret_esp de 15,2% contra 4,33% de la caja con un supuesto económico (ciclo de usados
   europeo) que no comparte con nada más de la mesa. Su costo en el bear es acotado (~1,7% del NAV)"*.
2. **Primera auditoría** (texto no persistido): objeción(es) media+, entre ellas una de **vara inconsistente** — lo
   sabemos porque la decisión revisada dice *"corrige la incoherencia de vara que señaló el Auditor"* (AG1.DE entra
   a 15,2% mientras ICHR, a 16%, queda afuera).
3. **Re-decisión del PM:** resolvió la incoherencia **agregando ICHR 3%** (no sacando AG1.DE): *"dos compras… cada
   una con ret_esp ≥ hurdle según su ficha (16,0% y 15,2% contra 4,33%)… excedente esperado de ~0,7% del NAV/año
   sobre la caja… No es una mejora grande: es el despliegue marginal que el mandato pide cuando algo supera el
   hurdle, aunque sea por poco."* Cartera deseada: AG1.DE 3%, ICHR 3%, caja 94%.
4. **Gate determinista:** ICHR bloqueada — *"sin cargas de factor — fail-closed, no se aumenta hasta clasificar el
   driver"* (ver B6). Cartera autorizada: AG1.DE 3%.
5. **Auditoría final** (persistida), 3 objeciones:
   - **[alta] verificación fallida — ICHR:** abre sobre un dossier REVIEW con el fail-closed de factores disparado,
     sin mencionarlo; el precio exige ~$148-161M de EBITDA terminal contra un run-rate de ~$120M y esa brecha no está
     cubierta por evidencia verificada. *"Nota: no pude verificar eventos externos, porque la búsqueda web no estuvo
     disponible en esta corrida"* (ver B3).
   - **[media] rotación — ICHR:** cambio de tesis "SIN dato nuevo: cambió de lectura", entrada después de +81% desde
     el mínimo; el recorte de múltiplos sectoriales de los analistas sí toca el múltiplo de salida.
   - **[media] coherencia — ambas:** edge dentro del ruido (15,2% y 16,0% vs 15%), ambas en REVIEW, ambas por debajo
     del piso guía de 5% (stub 3%); el excedente de ~0,7% NAV/año es menor que el error de estimación y la fricción
     (spread, FX EUR/USD); *"el 'costo de oportunidad de la caja' de −7,4 pp… es presión de deployment, no evidencia
     nueva de asimetría"*.
6. **Regla de demora:** una objeción ALTA en la auditoría final demora **todos** los aumentos de la decisión →
   AG1.DE e ICHR demoradas 1 ciclo → **sin fills; la cartera sigue 100% caja.** La alta era sobre ICHR; AG1.DE quedó
   demorada por arrastre (ver B7).

**Lo que quedó en el ledger:** AG1.DE comprar 3% (conv 0,40; P(bull) 20% vs implícita en el precio 9,8%; falsador
EBIT IFRS FY2027 < €150M, checkpoints guía 24-feb-2027, GPU Merchant, renovación de facilities), ICHR comprar 3%
(conv 0,40; falsador GM non-GAAP < 14% dos trimestres), CAJA 94% (conv 0,55; falsador: la canasta sube >10% al
2027-03-31 Y MKSI o IREN rinden >20% sin tocar sus gatillos). Deeps pedidos: **EXE** (ya preparado en la cola, el
goteo de las 15:00Z lo corre) y **KLIC**.

**La tesis del PM sobre AG1.DE trata el punto del ABS:** *"sin deuda corporativa (caja neta corporativa €604M, ABS
sin recurso según el AR auditado de KPMG), comprada a ~9x el EBITDA NTM tras caer −52%. El precio exige ~17% de CAGR
de EBITDA y el base da ~19%: entra chica en el borde del hurdle."*

## 8. Hallazgos de la corrida de hoy (bugs y huecos, para priorizar)

| # | Hallazgo | Evidencia | ¿Cambió una decisión hoy? |
|---|---|---|---|
| B1 | **Un titular de Trefis puso a NRG en EN_REVISION.** El clasificador de noticias tomó *"What Would A Short Seller Say About NRG Energy?"* (Trefis, 21-12) como noticia material negativa y la corrida persistió la ficha en EN_REVISION (16 minutos después de destrabarla). | log de la corrida; `data/fichas_v2.json` NRG `motivos_revision` | No (NRG en RECORTE). Pero contradice "determinismo al mínimo": un clickbait cierra el candado de una ficha. |
| B2 | **Google News devolvió 429 en 5 nombres** (HIMS, MTZ, CENX, CIEN, BELFB) y `fetch_google_news` devuelve `[]` en silencio. Esos nombres tuvieron solo titulares de Yahoo; el packet no avisa que la búsqueda falló. | log; `backend/services/news.py` | No visible. Ausencia de dato ≠ ausencia de evento. |
| B3 | **El Auditor auditó sin web.** `llm_calls` registra 5 búsquedas en cada llamada del Auditor pero con solo ~2.300-2.800 tokens de entrada (las búsquedas no devolvieron contenido), y el propio Auditor escribió que la web no estuvo disponible. | `llm_calls` ids 4972/4974 | Posible: el Auditor no pudo chequear eventos externos de AG1.DE/ICHR. A investigar (¿error de la herramienta? ¿cuota?). |
| B4 | **La re-decisión del PM no usa prompt caching:** 2 llamadas de ~336.000 tokens de entrada cada una, `cache_read=0`. Con cache, la 2ª costaría ~$0,3 en vez de ~$1,55 (lectura al 5% + el output). | `llm_calls` ids 4971/4973 | No (costo). |
| B5 | **La 1ª auditoría no queda persistida:** el ledger guarda solo la auditoría FINAL. La objeción que hizo cambiar la decisión del PM (vara inconsistente) no está en ningún lado. | ledger `objeciones_auditor` = solo la final | No, pero rompe la trazabilidad que pide el operador. |
| B6 | **ICHR, MKSI, LMND y BELFB no tienen `factores_carga`** (los 4 deeps de la tanda 1 del goteo, plantilla vieja) → el gate las bloquea por diseño (fail-closed). ICHR es la ficha mejor rankeada (16%, en COMPRA). | `data/fichas_v2.json` | **Sí:** el gate bloqueó ICHR. Sin re-deep o clasificación, ICHR es incomprable. |
| B7 | **Una objeción ALTA sobre un nombre demora las compras de TODOS los nombres.** La alta era sobre ICHR; AG1.DE (objetada solo en media) quedó demorada por arrastre. | `orquestador_decision.py`: `demoradas = [todos los aumentos]` | **Sí.** ¿Es el diseño querido o la demora debería ser por nombre? |
| B8 | El Auditor corre en **Sonnet 5.5** (commit 81c4a6b7, 2-nov), mientras la documentación (CONTEXT.md §6) dice Opus para el Auditor. | `ops/correr_semana_v2.py:317` | — Pregunta de diseño. |

Además, los bugs del pack de §6 (P1-P6).

## 9. Preguntas para las IAs

1. **Calidad sin supervisión:** ¿los 16 memos (2 anexos) sostienen el estándar de las tandas 1-2? ¿Alguno tiene un
   error de método o de números que cambie su zona? Prioridad: los que están cerca de un gatillo (AG1.DE, TLN,
   0522.HK, 3445.T, CRDO).
2. **AG1.DE:** ¿es correcto sacar el ABS sin recurso de la deuda neta (+$1.739M)? Si se saca, ¿el FCF de los
   escenarios es consistente con eso (inventario/cartera fondeados por el ABS)? Con 3 claims centrales de
   `company_statement` y veredicto REVIEW, ¿merece entrar al 3%?
3. **ICHR:** el PM la descartó por P(bear) (33% en vez de 25%) y después la agregó para corregir la vara. ¿Cuál de las
   dos decisiones es la correcta? ¿La objeción alta del Auditor (EBITDA terminal $148-161M vs run-rate $120M) es
   válida?
4. **¿Sesgo a caja o disciplina?** Con 29 fichas, el PM quiso desplegar 3-6% y el sistema terminó en 100% caja por la
   regla de demora. ¿El proceso (PM → Auditor → re-decisión → demora global) es sano o está trabado? ¿La demora
   debería ser por nombre (B7)?
5. **Reglas que destrabaron las 10 fichas (§3 + anexo §16-22):** ¿el tope del memo (min por escenario) es
   conservador en el sentido correcto o esconde errores de extracción? ¿NRG debería leerse con el memo (MANTENER
   10,3%)?
6. **Mid-cycle > récord en 8 de 16:** ¿optimismo sistemático del Analista o lectura correcta de expansión
   estructural?
7. **Probabilidades:** ahora con justificación por escenario, siguen agrupadas en 20/50/30 y 20/55/25. ¿La
   justificación es real?
8. **MOD (arbitraje de fusión):** ¿un target con oferta en efectivo pendiente debería salir del universo invertible
   o quedarse como carril aparte?
9. **Prioridad de arreglos:** de P1-P6 y B1-B8, ¿cuáles cambian decisiones y van primero?
