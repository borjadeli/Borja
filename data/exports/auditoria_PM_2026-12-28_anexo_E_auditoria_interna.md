# Anexo E — Nuestra auditoría interna (28-12-2026): método, hallazgos, arreglos y conclusiones

> Leer DESPUÉS de hacer su propia pasada (ver §3 del documento principal). Está para que lo confirmen, lo refuten o lo
> completen, no para que lo usen de punto de partida.

## E.1 Método

- **Alcance:** la decisión del PM del 27-12 23:19 UTC y las cinco corridas del 23 al 27-12 (anexo C), con el input
  que el PM leería hoy (anexo B).
- **Tres revisiones separadas**, hechas por agentes que no conocían nuestras hipótesis:
  1. datos de las empresas contra fuente primaria;
  2. lo que ve el PM (armado, orden, duplicados, errores);
  3. calidad de las decisiones (coherencia, tamaños, uso del Auditor, mandato).
- **Verificación propia** de todo lo que cambia una decisión: recálculos con el mismo código del puente, conteos
  sobre `data/fichas_v2.json` y el ledger, y lectura de filings.
- Las tres revisiones corrieron en el plan plano de Claude Code, con $0 de API.

## E.2 Información de las empresas — BIEN

- **17 nombres contrastados contra fuente primaria** (10-Q, 10-K, 6-K, RNS, IR): las 9 tenencias más 8 que el PM
  discutió.
  - Precio, acciones, caja, deuda y market cap cierran dentro de ±1%.
  - Monedas y escalas bien (EUR, GBP en peniques, HKD).
  - Retorno esperado, bear y E[V] recalculados con `calcular_puente`: idénticos.
- **No faltan eventos materiales** en los últimos ~30 días. Las cifras que el PM cita en sus razones coinciden con su
  input; no inventa números.
- **Salvedades:**
  - **Extranjeras.** Dicen "verificación PASS" con "0 números contrastados contra filing", así que el sello sobrestima
    lo verificado. La calidad depende del Analista, que en los 5 memos revisados sí corrigió los rótulos FY/TTM de
    Yahoo.
  - **Precios dispares en un mismo input.** Trae 2-3 precios por nombre (EXE $84,66 contra $86,14). El impacto es de
    0,3 pp de retorno como máximo.
  - **MKSI.** El convertible de $1,4B se puede convertir a opción del tenedor en el 4T26; el input habla de un "muro
    2030". El principal se paga en efectivo y la liquidez alcanza.
  - **Ruido de noticias.** El ticker "ON" recibe titulares ajenos. Hoy dos titulares de comentario de precio cerraron
    fichas (USAR "Jumps 20% in a Week…", HIMS "Down 81% From Its High…").

## E.3 Lo que ve el PM — errores reales, varios arreglados hoy

| # | Hallazgo | Estado |
|---|---|---|
| 1 | **AVAV fuera de la mesa.** El mantenimiento la liberó (titular de opinión) y el monitor de noticias la re-cerró con el MISMO titular; quedaba trabada hasta el próximo deep | Arreglado (1e7b7c2) y AVAV liberada |
| 2 | **"Noticia material" se clasificaba como DATO y no como EVENTO**, así que la revalidación iba a descartar el deep de CARR y la ficha quedaba trabada para siempre | Arreglado (1e7b7c2) |
| 3 | **SNG.DE con acciones = 1,0** (relleno del pack): el PM veía un retorno esperado de 39% y un bull de 20x. Con las 8.896.527 acciones reales da −2,9%, zona RECORTE | Guarda (f8806d1) + dato corregido con OK del operador (b536fba) |
| 4 | **SMCI.** La objeción ALTA del Auditor tenía una premisa falsa ("la ficha no convierte la preferida", ~9%). La ficha sí la convierte: E[V] $45,37 (17,9%); con el ATM completo, ~$44,4 (~17%). El recálculo del PM del 27-12 contó la caja dos veces, en sentido contrario | Nota verificada en las alertas del PM |
| 5 | **El input no decía qué instrumentos convierte el puente en cada escenario**: causa de #4 | Arreglado (b536fba): una línea "⚖" por ficha, calculada por el mismo resolver (45 de 92 fichas) |
| 6 | **Tamaño del input: 666 KB (~170 mil tokens)**, contra 406 KB el 23-12. Cada ficha aparece 3 veces (mesa, dossier resumido, flags); hay 403 líneas "ⓘ Verificador" (121 repetidas); los FLAGS van al final; la alerta ALTA de SMCI quedó en la línea ~1.426 | Pendiente: diseño de escala (índice + `leer_dossier`), previsto para enero |
| 7 | **El riesgo conjunto no tiene factor Brasil/emergentes.** INTR + DLO = ~7,4% del NAV con el mismo riesgo país; "idiosincrático" se trata como un supuesto que falla en bloque | Pendiente |
| 8 | **"TUS PEDIDOS DE DEEP" muestra DLO e INTR como EN_REVISION**, pero están VIGENTE | Pendiente |
| 9 | **Lo NO_VERIFICABLE "queda para el operador", pero nada le avisa.** SNG.DE esperaba desde el 25-12 | Pendiente |

## E.4 Sus decisiones — REGULAR

**Lo que hace bien** (verificado):
- lee bien los números;
- recorre toda la cabeza de la mesa;
- no compra los temáticos que las fichas valúan caros (OKLO −10,9%, LEU −8,4%, MP −9,2%, RKLB −6,0% de retorno
  esperado);
- separa la cartera que querría de la que puede ejecutar (cupo semanal).

**Lo que no** (hechos del ledger, anexo C):

1. **La vara se mueve sin dato nuevo.**
   - El 24-12 la escribe explícita: entra con ≥5 pp sobre la caja y bear de hasta −40%, o con ≥9 pp y bear de hasta
     −60%.
   - El 25-12 saca VLX.L (10,9% / −33%), que la pasaba.
   - El 27-12 vende 0522.HK (9,8% / −36%), que la pasaba y que había comprado el 24-12.
   - AG1: el 23-12 dice "precio de entrada $16,14"; el 24-12 compra a $16,90 sin dato nuevo.
2. **Tamaños incoherentes entre sí.**
   - DLO (19,5% / −19%) le gana a INTR (16,5% / −44%) en retorno y en cola, y pesa menos.
   - MKSI (13,8% / −36%) le gana a AG1 (13,7% / −58%) y pesa la mitad.
   - CSU.TO: una acción equivale a 1,9% del NAV del paper, así que el 11% que quería no es ejecutable.
3. **Ante el Auditor casi siempre achica.** De las objeciones que movieron un tamaño, 10 lo bajaron o sacaron el nombre
   y 2 lo subieron. Las objeciones, en cambio, están repartidas: de 24 en cinco corridas, 10 apuntan a compras o
   aumentos, 6 a esperas o caja, 6 a mantener y 2 a ventas. La asimetría está en cómo responde el PM, no en qué objeta
   el Auditor.
4. **Caja de ~70%.** Unos 10 pp son el cupo semanal (el 27-12 quería SAVE.PA 4%, DLO 5%, CSU 11% y WATR 2%, con caja
   ~61%). Los usos fechados que declara cubren 14-19 pp. El resto es un residuo bien redactado, no una decisión
   argumentada como pide el mandato.
5. **Mandato.**
   - Solo ~23% de lo invertido está en industrias del futuro: ICHR, SMCI, IREN y MKSI, que suman ~7% del NAV.
   - El resto: software vertical (CSU.TO), banco brasileño (INTR), pagos en LatAm (DLO), autos usados (AG1.DE) y
     biocida marino (ITECH.ST).
   - Las compras que quería suman quesos (SAVE.PA) y detección de fugas de agua (WATR.L).

## E.5 Lo que el input le impone (verificado, anexo D)

- **Para las fichas, el universo está caro.**
  - Retorno esperado mediano: 5,1% anual. 52 de 92 superan la caja (4,33%) y solo 9 superan 15%.
  - Zonas: 65 fichas en RECORTE, 18 en MANTENER, 8 en COMPRA y 1 en SALIDA.
- **Ninguna ficha tiene una cola de 10x.**
  - Bull mediano de 2,18x el precio; p90 de 3,3x; máximo de 5,3x (IREN).
  - El método le pide al Analista que, si los buenos resultados tienen cola larga, el bull la promedie (anexo A.5).
    Con tres escenarios, la cola power-law no aparece nunca como escenario.
- **Probabilidades plantilla.**
  - 32 de 92 fichas tienen exactamente 20/50/30 (bull/base/bear), y el prompt del Analista dice "NO uses 25/50/25 ni
    20/50/30 por default".
  - No es pereza: los 79 dossiers del goteo traen fundamento y ancla en las tres probabilidades.
  - El 20% del bull sale de la tabla de tasas base: "expansión de margen 5 años" (20%) en 23 dossiers y "≥20% de
    crecimiento 3 años" (22%) en 17.
  - Es decir, el bull se define como "el buen caso del camino base" y se ancla a una tasa base de ese buen caso.
- **Clase como tope.** 65 de 92 fichas son "satélite", y el prompt del PM pide un tamaño "coherente con la
  clasificación": una especulativa no lleva tamaño de core. En la práctica empuja a 1,5-3%.

## E.6 Arreglos aplicados hoy (commits locales; se publican con el push)

- **6cb1f75:**
  - el chequeo de emisor del Discovery ya no rechaza el ticker correcto (ELMT, UAMY);
  - el PM se despierta cuando se renueva el cupo semanal y la corrida anterior decidió con el cupo agotado.
- **1e7b7c2:** las fichas en revisión por noticias no se re-cierran con el mismo titular, y "noticia material"
  cuenta como evento.
- **f8806d1:** un conteo de acciones de relleno no da puente.
- **b536fba:**
  - la línea de instrumentos por ficha;
  - el mantenimiento puede reemplazar un conteo de relleno sin el tope de 2x;
  - SNG.DE corregida.
- **Suite:** 1.884 tests verdes, sin contar el test de red contra EDGAR.

## E.7 Conclusiones

1. **Los datos no son el problema.** Lo que el PM recibe es correcto y está bien citado.
2. **El armado del input tenía errores puntuales que cambiaban decisiones** (SNG.DE, SMCI, AVAV, CARR). Los arreglamos
   uno por uno. El problema estructural sigue: 170 mil tokens con cada ficha tres veces. Un modelo muy capaz rinde peor
   con un input largo y repetido, y es probable que parte de la deriva de criterio venga de ahí.
3. **Las decisiones son coherentes con su input, no con el mandato.** Con un universo que, según las fichas, rinde
   5,1% mediano con bears de −40% a −100% y bulls de 2x, un PM prudente termina en caja y en nombres de calidad/valor de
   menor cola, que no son de industrias del futuro. El PM hace lo que el input premia.
4. **Lo que sí es del PM:**
   - no sostiene su propia vara entre corridas (cada corrida la re-deriva; nada se la muestra como compromiso);
   - dimensiona por la cola de cada nombre y no por un presupuesto de pérdida de la cartera;
   - ante el Auditor, cede casi siempre hacia abajo.
5. **Hipótesis central (sin probar):** para que el sistema encuentre ganadores power-law, el cambio está aguas arriba,
   en cómo el Analista construye los escenarios (bull que promedia la cola, P(bull) anclada a la tasa base del buen
   caso, horizontes de 3-5 años). Tocar solo el prompt del PM movería tamaños, pero no aparecerían nombres nuevos.

## E.8 Decisiones que quedan del lado del operador

1. Criterio de tamaño: presupuesto de pérdida a nivel cartera (Σ peso × bear) en lugar de un filtro de cola por
   nombre.
2. Estabilidad del criterio: que el PM declare su vara y que el Auditor la haga cumplir en las dos direcciones, también
   cuando un nombre la pasa y no está en cartera.
3. La clase "satélite" como tope implícito de tamaño.
4. Cómo construye escenarios el Analista: bull que promedia la cola, anclas de tasa base y la terna 20/50/30.
5. Mandato: ¿una cartera de calidad/valor global con 77% fuera de industrias del futuro es lo que se quiere?
