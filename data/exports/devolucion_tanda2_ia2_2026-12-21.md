# Devolución IA2 — auditoría tanda 2 (2026-12-21)

> Pegada por el operador. La parte de la tanda 2 está COMPLETA. Al final venía pegada la devolución VIEJA del conjunto (18-dic, ICHR/MKSI/LMND/BELFB), cortada en su problema #4: se conserva abajo como anexo; sus problemas #1-#3 ya se procesaron (commits a8e79a7, 1744c3b, 28e25cf, 8d8204b).

Tanda 2: 6 deeps y PM (21-dic)
Es la mejor tanda hasta ahora: los seis memos sostienen el estándar en arquetipos muy distintos, y las seis zonas son defendibles. La decisión del PM es correcta según el IPS y cierra la doble vara. Los problemas ya no están en el análisis sino alrededor de él: el pack obliga a los analistas a meter ajustes dentro del FCF, el candado de EN_REVISION por datos le esconde al PM cuatro de seis fichas (incluida la única en MANTENER), y la probabilidad del bear, que es la que más mueve el E[V], no tiene ancla en ninguno de los seis.
Empresa    Zona del sistema    Retorno (memo)    Zona que defiendo    Lectura
HROW    RECORTE    2,0% a 5 años    RECORTE    Robusta: ninguna variante razonable llega al 8%. Falsador ejemplar (resultado operativo GAAP de FY27 en XBRL).
OSCR    RECORTE (EN_REVISION)    1,2% a 5 años    RECORTE    Robusta: todo favorable junto da 6,7%. Separa bien la caja del holding ($0,5B) del float regulado ($8,6B).
ERO    RECORTE    −0,5% a 3 años    RECORTE    El base usa cobre de $4,75 contra $5,38 spot; al spot da 5,2%, y al spot con 6,5x, 8,6%. Depende de Tucumã más que de cualquier otra cosa.
SHMD    Indeterminada (EN_REVISION)    4,8% a 3 años    Lead, no ficha    Corrige los errores que marqué el 17-dic: ventas FY25 de €66,9M, guía de margen 6–9% y dilución de +68%. Evidencia de 171 días.
HIMS    RECORTE (EN_REVISION)    6,1% a 5 años    RECORTE, en el borde    Con P(bull) de 0,20 queda en 8,1%, justo en MANTENER. La venta se sostiene por la cola de −99%.
IREN    MANTENER (EN_REVISION)    18,3% a 3 años    MANTENER    Aun sacando todo el ajuste R da ~$19,5 y 12,4%: sigue en MANTENER. Lo frágil es el múltiplo del base y el +150% contra lo ya financiado ($9).
Problemas de la tanda 2, rankeados
Los tres primeros cambian lo que el PM ve o cómo pesa el riesgo; ninguno cambia una decisión de hoy.
#    Severidad    Problema    Caso de falla    Arreglo
1    Alta    Ajustes de balance escondidos dentro de fcf_cumulative    OSCR resta $6.578,69M de float regulado, IREN suma R = +$2.565M y HIMS resta $733,9M de pasivos de adquisición, todo dentro del “FCF”. El campo deja de significar FCF, el chequeo de caja terminal pierde sentido y ni el PM ni el Verificador ven el ajuste.    Un campo explícito de ajuste del balance inicial, con componentes y citas, y otro para pasivos tipo deuda. El Verificador chequea cada componente.
2    Alta    EN_REVISION por datos le esconde al PM el análisis    Cuatro de seis fichas quedan EN_REVISION por el pack, no por el deep. OSCR: 275,5M A + 35,2M B = 310,7M, exactamente market cap/precio, y sale igual “conflicted”. IREN, la única en MANTENER, no entra al packet por acciones XBRL de mayo.    La regla de dos clases no bloquea si las clases de la portada suman market cap/precio dentro de 1%. Usar el conteo posterior al cierre del 10-Q. Mostrarle al PM las fichas EN_REVISION como “info, no comprable”.
3    Alta    La probabilidad del bear no tiene ancla, y la del bull tiene ancla solo en palabras    Las seis justifican el bear como “juicio propio”. El bull cita tasas base de 8% a 22%, pero cae siempre en 15–20%: ERO cita 15% y pone 20%; IREN cita 8% y pone 15%. Con bears de −65% a −99%, diez puntos de P(bear) mueven el retorno 2–4 puntos por año.    Anclar también el bear (frecuencia del modo de falla: valle de ciclo a 3 años, dilución forzada en apalancados). El Verificador lo exige, igual que el bull.
4    Media    La reconciliación es circular en compounders y no muerde cuando falla    En HROW y HIMS la métrica obligatoria es el g sostenible “centro = base”: siempre pasa. Cuando falla de verdad (IREN +150%, SHMD +93%), solo baja la convicción.    En compounders, reconciliar contra el valor normalizado a la escala actual. Con brecha mayor a 50%, el PM ve la zona calculada de las dos maneras.
5    Media    Extranjeras sin contraste numérico    ERO y SHMD pasan sin un solo número contrastado.    Los 20-F y 40-F traen XBRL en IFRS (taxonomía ifrs-full): usarlo para los anuales. Para los 6-K, parsear las tablas de los estados del exhibit.
6    Media    Ventas sobre fichas EN_REVISION sin rastro en el ledger    HIMS y OSCR se vendieron con los números del deep nuevo, pero verif_veredicto y dossier_hash quedaron en null.    Las ventas pueden decidirse sobre fichas EN_REVISION, pero el ledger guarda siempre el hash y el veredicto.
7    Media    Fichas de calidad distinta en el mismo packet    POWL viene de un deep pago automático (10 búsquedas, sin leer filings completos ni iterar) y el PM lo ve igual que un deep fiel.    Etiquetar la procedencia y el grado en el packet.
8    Baja    La caja no se mide    “Retorno positivo sin cola” no dice cuánto rinde la caja. El falsador de la caja exige dos condiciones juntas, así que el costo de oportunidad solo no lo dispara.    Poner el rendimiento de la caja en el packet y un falsador de caja solo por costo de oportunidad contra el benchmark.
Decisión del PM
Vender las tres tenencias es la decisión correcta según el IPS, y la justificación es la mejor que vi del PM. Las tres rinden por debajo del 8% que hace falta para mantener, y con posiciones de 2,5–3,2% (debajo del piso de 5%) recortar solo dejaría posiciones todavía más chicas. Da un retorno esperado por tenencia, falsadores con fecha para cada venta y para la caja, y un gatillo de compra previo para ICHR.
• HIMS no pierde contra la caja en valor esperado: 6,1% es más que el rendimiento de la caja. Pierde por la cola (35% de −99%) y por el piso de 8% del IPS. “Ninguna le gana a la caja” hay que decirlo ajustado por riesgo, y con el rendimiento de la caja en números.
• La objeción del Auditor sobre ERO es válida como gatillo faltante, no como razón para mantener. El base ya supone que Tucumã vuelve en el 2T27, y aun así el E[V] ≈ precio.
• ¿Sesgo a caja? Hay 0 COMPRA en 11 nombres analizados, pero los precios explican la mayor parte. Lo que sí inclina hacia abajo es la combinación de P(bear) sin ancla con bears casi totales; conviene medirlo en la sombra antes de tocar el hurdle.
Respuestas a las siete preguntas del export
1.  Calidad y arquetipos. La calidad es pareja y más alta que la de la tanda 1. Ningún arquetipo rompe el método, pero la aseguradora, el telehealth apalancado y la infraestructura de IA necesitan que el motor acepte ajustes de balance explícitos (problema 1).
2.  Probabilidades. Sí hay plantilla disfrazada: 20/50/30 en tres de seis, bulls de 15–20% sin importar la tasa base citada y bears sin ancla en los seis. El Verificador debería exigir la justificación del bear, porque es la que más pesa.
3.  Venta de las tenencias. Es inteligente y consistente con el IPS. Lo que falta es medir la caja (problema 8).
4.  Ajuste R de IREN. La caja del ATM de octubre y el leasing financiero son reconciliaciones limpias. Netear el escrow del USPP contra la deuda que garantiza es defendible; contar las garantías como caja no. Pero aun sacando todo R, el bear cae a ~$0, el base a ~$15,7, el E[V] a ~$19,5 y el retorno a 12,4%: IREN sigue en MANTENER. Lo frágil es el múltiplo del base (a 5x, 11,9%) y P(bear).
5.  Bugs que cambian decisiones, en orden. (a) Deuda que el pack no ve: el EV de HIMS pasa de $2,39B a $4,53B. (b) Liquidez mal armada: caja regulada o restringida mezclada con la del accionista (OSCR, IREN). (c) Conteos de acciones que fuerzan EN_REVISION y le esconden fichas al PM. (d) FCF mal armado: afecta screens y runway más que zonas, porque los analistas lo rehacen. (e) Barrido de eventos (5.02, 10b5-1, Form 144, eventos que solo están en el 10-Q). (f) EX-99.1 como primaria: no es urgente, porque sirve como primaria no auditada para guía y KPIs.
6.  Extranjeras. ERO merece confianza media: leyó los 6-K completos y los números cierran entre sí. SHMD merece confianza baja: evidencia de 171 días, Q3 preliminar y estructura con partes relacionadas. La vara nueva: contrastar los anuales contra el XBRL ifrs-full y parsear los 6-K.
7.  Gatillo de re-compra. Sí hace falta: una ficha condicional con el set de escenarios posterior al evento y un precio de entrada, con vencimiento. Estimación mía, gruesa, para ERO: si Tucumã reanuda, con 25/60/15 y un bear de ~$7, el E[V] ronda $25 y la compra satélite ~$16. El gatillo sería “Tucumã reanuda y precio ≤ ~$16”.
Antes de la tanda 3
1.  Campo explícito de ajuste de balance (y de pasivos tipo deuda) en el esquema, y sacar los ajustes del FCF.
2.  Afinar las reglas de EN_REVISION por dos clases y por conteos viejos, y mostrarle esas fichas al PM como información.
3.  Ancla obligatoria para P(bear).
4.  Reconciliación de compounders contra la escala actual, y doble zona cuando la brecha pase de 50%.
5.  XBRL ifrs-full para extranjeras, hash en el ledger para ventas, etiqueta de procedencia en el packet y rendimiento de la caja en números.
Fuente: paquete de la tanda 2 (commit 77538d2).

---

## ANEXO — devoluciones VIEJAS del 18-dic (conjunto + certificación ICHR v2 + piloto ICHR), pegadas junto

Auditoría del conjunto: 4 deeps y PM relativo (18-dic)
El método aguanta cuatro arquetipos muy distintos en estructura, y la capa determinista se ganó el sueldo: detectó la deuda de General Catalyst, el conteo de acciones con dos clases y la brecha del convertible. Pero el conjunto todavía no es parejo en calidad. Tres exigencias nuevas de la plantilla se aplican a medias, dos memos tienen errores que el motor tuvo que corregir y la corrección del convertible se pasa de rosca. El PM decide bien según las reglas; ninguna zona cambia con los arreglos, salvo ICHR, que queda a un supuesto de COMPRA.
Nombre    Memo: E[V]/precio · retorno    Motor: E[V]/precio · retorno    Zona    Qué la mueve
ICHR    1,45x · 13,3%    1,46x · 13,4%    MANTENER    El bear no se re-chequeó con la regla nueva: 0,375x ventas contra un piso real de ~0,63x. Con ese piso da 14,7%, a $0,23 del gatillo de compra.
MKSI    Tres cifras distintas ($296, $272 y la base de $320 usada como E[V])    1,28x · 8,7%    MANTENER    El motor ignora el capped call por encima del tope: con el tope bien aplicado, ~$280 y ~9,7%.
LMND    1,04x · 1,3%    1,23x · 7,0%    RECORTE (EN_REVISION)    El motor no recibe el crecimiento de la deuda con General Catalyst que el memo sí modela: de ahí el +18%.
BELFB    0,94x · −2%    1,11x · 3,5%    RECORTE (EN_REVISION)    El memo resta deuda neta de $50–100M, aunque su propio §2 dice que la empresa tiene caja neta. Acá el que está bien es el motor.
Problemas del conjunto, rankeados
Ninguno es crítico: ninguno cambia una decisión de hoy. Los tres primeros sesgan las valuaciones a la baja de forma sistemática y conviene cerrarlos antes de sumar nombres.
#    Severidad    Problema    Caso de falla    Arreglo
1    Alta    La “peor valuación real” se calcula con el EBITDA de hoy    MKSI: “a $157,61, ~8,8x” usa el EBITDA de FY26 ($1,53B). Si el mínimo ocurrió con un EBITDA TTM de ~$1,0B, el múltiplo real fue ~14x y el bear a 9x castiga dos veces. Lo mismo en BELFB. ICHR no se re-corrió con la regla.    El pack calcula el múltiplo del mínimo con el EBITDA TTM de esa fecha. Re-chequear los bears.
2    Alta    El capped call se ignora por encima del tope    _shares_efectivas devuelve las 9,07M acciones completas si el valor supera $237,42. Las acciones netas deberían ser N × (V − tope) / V. MKSI: base $292 → ~$302, bull $383 → ~$394, E[V] $272 → ~$280.    Corregir la fórmula y agregar un test con los términos de MKSI.
3    Alta    Exigencias de plantilla aplicadas en la forma, no en los números    Tres de cuatro usan 25/50/25 con una frase de “tasa base” que no mueve nada; el Verificador lo marca en las cuatro. BELFB dice “defensa/datacenter crece mid-teens” y su base crece ~5% anual. LMND y BELFB no tienen la tabla por año y escenario.    Que el Verificador exija la tabla y una probabilidad que difiera del default con su justificación.
4    Media    Memos con incoherencias internas    MKSI tiene tres E[V] y compara el mid-cycle ($230) contra la base ($320) en vez del E[V]: “+39%” debería ser ~+18%. BELFB habla de caja neta y resta deuda neta. LMND cita un piso empírico de EV/prima de 1,7x y usa 0,43x en el bear sin explicarlo.    Una pasada de consistencia antes de extraer: un solo E[V], un solo balance.
5    Media    EN_REVISION no dice quién está mal    LMND: falta un insumo en el motor (deuda que crece). BELFB: el error está en el memo. Las dos salen igual.    Una línea de diagnóstico: qué insumo explica la brecha y de qué lado. Que la extracción llene new_debt y fcf_cumulative.
6    Media    El horizonte no está fijado por arquetipo    LMND a 5 años (BORJA, 17-dic) dio 7,8%; a 3 años (fiel, 18-dic) da 1,3%. Para una aseguradora que recién llega a rentabilidad, 3 años cortan antes de la madurez.    Fijar el horizonte por arquetipo en la plantilla.
7    Media    La convicción que ve el Auditor no es la del Analista    El Auditor cita convicción 0,60 para ICHR y MKSI; los memos dicen 0,40 y 0,42.    Rastrear de dónde sale 0,60 (¿la pone el PM?) y mostrar las dos.
8    Baja    Detalles    BELFB: con caja neta, el EV ronda $2,85B y ~13,6x, no $3,0–3,1B y 14,5x. Los falsadores de MKSI e ICHR siguen en métricas no-GAAP. No verifiqué la compra del 20% de Enercon ni la línea de Hannover Re.    —
Respuestas a las cuatro preguntas
1.  ¿Calidad consistente entre arquetipos? En estructura, sí: los cuatro tienen barrido de eventos, funding por flujo, reverse, reconciliación y falsador con dato público. En ejecución, no: ICHR está por encima de MKSI, y MKSI por encima de LMND y BELFB. LMND y BELFB no tienen las tablas por año, y MKSI quedó parchado a mitad de camino después de pasar por el motor.
2.  ¿Las correcciones deterministas son correctas? Dos clases de acciones: sí (14,44M). General Catalyst: sí como deuda inicial, pero el motor no recibe su crecimiento. Convertible: los términos están bien ($154,32 y tope de $237,42, coherente con una prima de 100% sobre $118,71), pero la fórmula sobrecorrige por encima del tope. Ningún arquetipo rompe el método: la aseguradora entra si la extracción carga los flujos de financiamiento.
3.  ¿Decisión relativa inteligente o sesgo? La decisión respeta las reglas, y la explicación ahora es económica: el arreglo del packet se nota. Pero es relativa solo de nombre: no ordena ICHR (13,4%) contra la caja y contra las tenencias, que no tienen retorno. El amontonamiento de retornos en 6–8% que marqué ayer ya no aparece (ahora van de −2% a 13,4%). Queda un sesgo a la baja en la construcción de los bears (problemas 1 y 2) que no cambia zonas hoy, salvo que deja a ICHR a un supuesto de COMPRA.
4.  ¿La doble vara es el próximo problema? Es real, pero chica: 8,6% de la cartera, y ya tiene fecha (31-ene-2027). Conviene que la salida sea automática por código si llega la fecha sin ficha. El problema más grande es otro: un hurdle absoluto de 15% con 91% en caja, una directiva de “estar invertido” y 4 fichas vivas. Con este embudo, la caja va a seguir en ~90% durante meses. Es una decisión del operador: aceptar esa caja, o definir una regla relativa (por ejemplo, satélite admisible desde 12% con caja > 50% y un tope agregado) y probarla primero en la sombra.
Antes de seguir
1.  Corregir el capped call por encima del tope y agregar un test.
2.  Calcular la “peor valuación real” con el EBITDA TTM de la fecha del mínimo y re-chequear los bears, ICHR incluido.
3.  Hacer que el Verificador exija la tabla por año y una probabilidad justificada, no solo la frase.
4.  Agregar a EN_REVISION una línea que diga qué insumo explica la brecha, y que la extracción cargue new_debt y fcf_cumulative.
5.  Fijar el horizonte por arquetipo y rastrear la convicción de 0,60.
6.  Ampliar la cobertura: los deeps de ERO, HIMS y OSCR antes del 31 de enero, y más nombres nuevos.
Fuentes de esta sección: paquete del conjunto (commit 9b195c1), backend/agentes/ficha.py (_shares_efectivas), términos del convertible de MKS, venta de Ophir Optics a TTM.
Certificación del piloto ICHR v2 (18-dic)
El v2 aprueba: es el primer deep que cumple el método de punta a punta, y el motor reproduce el memo ($47,88 contra $47,75). MANTENER a 13,4% es defendible, pero está en el borde de COMPRA, no lejos. Luz verde para los otros cuatro, con dos agregados a la plantilla y tres arreglos chicos de código.
Qué cerró
• Funding real: ATM agotado, revolver de $100M sin usar, term loan amortizando, y un test de atraso con números (caja más revolver, ~$313M).
• Tablas por año y escenario con FCF, deuda neta y acciones. Reproduzco los valores: $76 / $51 / $13 y E[V] $47,75.
• Bear anclado al piso real de 2023–24 (EBITDA ~$19–22M), con ventas y margen a la baja.
• Reconciliación: la métrica obligatoria da ~$40 contra un E[V] de ~$48 (+19%), y el memo explica la diferencia.
• Las dos métricas de retorno: 13,3% sobre el E[V] y 9,4% de promedio ponderado. Las verifiqué.
• Reverse corregido: run-rate del 3T de ~$120M y una exigencia de +34%, no +100%.
• Variant contra el consenso de ventas FY27 ($1.620–1.630M) y no contra precios objetivo. Convicción bajada a 0,40, coherente con el resultado.
Qué queda, por gravedad
1.  El bear ahora puede estar castigado de más. Aplica 10x, el medio del rango de mid-cycle, a un EBITDA de valle: EV/ventas de 0,375x. El peor precio de los últimos 12 meses ($17,40, con ~34,4M acciones) fue ~0,63x las ventas de FY25. Con ese piso empírico, el bear vale ~$20, el E[V] ~$49,6 y el retorno 14,7%: MANTENER por $0,23 contra el gatillo. “Con el piso real no llega al hurdle” es cierto, pero por muy poco.
2.  Probabilidades todavía sin tasa base. El Verificador lo marca (bull sin ancla empírica). De las cuatro exigencias de la plantilla, es la que no entró.
3.  El test de atraso no mira los covenants. En el bear, con EBITDA de $45–60M, el term loan más el revolver usado superan con holgura los ratios de apalancamiento habituales. El revolver puede no estar disponible justo cuando hace falta.
4.  El mid-cycle de $150M supera el récord de $121M sin un puente con números. El Verificador lo marcó. Falta descomponerlo (crecimiento del WFE, contenido propio, margen), como hizo MKSI.
2.  El falsador sigue en margen no-GAAP. El Verificador lo marca sin vara externa estructurada. Con margen GAAP (15,8% en el 3T, en XBRL) se chequea solo; la regla de dos trimestres seguidos necesita soporte en el código o pasar a BLANDO.
3.  El bloque D1 sigue imprimiendo CAGR por escenario sobre EV y market cap. La etiqueta “se paga de más” se fue, pero esos CAGR ignoran la deuda neta y el FCF. En ICHR casi no cambian nada; en MKSI (deuda neta de $3,2B) y LMND van a diferir de la ficha. Conviene alimentarlo con los valores de la ficha.
4.  Menores. La ficha imprime “convicción None0.40”: el campo no se pobló. c1–c3 citan el 8-K aunque se leyó el 10-Q; confirmar que se contrastaron contra XBRL, porque si no, VIGENTE contradice la regla nueva. Definir si un Verificador en REVIEW deja la ficha comprable. La caja neta final del bear es $54M según la propia tabla, no $64M.
Antes de correr MKSI, LMND, BELFB y SHMD
1.  Agregar a la plantilla las probabilidades ancladas en tasa base y, para cíclicos, el chequeo del bear contra la peor valuación histórica real (EV/ventas o P/B en el valle).
2.  En apalancados, sumar los covenants al test de atraso. Es crítico en MKSI (2,4x).
3.  Corregir en el código: D1 alimentado por la ficha, el campo de convicción y el falsador en GAAP.
4.  Cuidados por nombre: MKSI, tratamiento del convertible en el puente; LMND, saldo de General Catalyst desde XBRL y horizonte de 5 años; BELFB, dos clases de acciones y la compra del 20% de Enercon; SHMD, datos del H1 2026 o dejarlo como lead.
Fuente: certificación del piloto ICHR (commit 85dead4).
Piloto goteo-fiel de ICHR (18-dic)
El piloto pasa el esqueleto del método, pero todavía no tiene el rigor de los memos de BORJA. La COMPRA cuelga de dos supuestos generosos: con cualquiera de los dos corregido, la zona pasa a MANTENER. Seguir con los otros cuatro, pero después de agregar cuatro exigencias a la plantilla.
Qué cerró
• Barrido de eventos: cita la guía del 4T ($345–365M), el ATM (+$195,4M por 2,5M acciones) y descarta recompras y deuda nueva con motivo.
• Funding por flujo: dice que el flujo operativo es negativo (−$47,6M en 9 meses) y que la caja neta viene de la emisión, no de la operación.
• Vara externa verificada: SEMI proyecta WFE +32,0% en 2027 y +15,8% en 2028, y UCTT reportó $759M (+49%) con margen bruto no-GAAP de 17,3%. Lo confirmé.
• Clase satélite justificada, bear con una sola penalidad, falsador sobre margen con dato público y no disparado, y variant nombrada contra los precios objetivo.
• Los números cuadran con el pack: EV $1.140M, caja neta $94,4M, 37,58M acciones y dilución de 9,28%. Los valores por escenario se reproducen: $73 / $55 / $26 y E[V] $52,25.
Qué falta, por gravedad
1.  La zona COMPRA está en el filo y depende de dos supuestos generosos. El gatillo de compra satélite es $34,36 y el precio $32,85: 4,4% de margen.
    ◦ El bear usa un EBITDA de $90M, que es 2 a 3 veces el de los años malos reales (margen operativo de −4% a −1% en FY23–25). Con un valle real de ventas y margen (~$45M × 10x), el bear vale ~$14,5, el E[V] baja a $49,35 y el retorno esperado a 14,5%: MANTENER.
    ◦ El base aplica 11x a un EBITDA FY29 de $180M, que el propio memo ubica sobre su mid-cycle ($150M). Con $150M × 11x, el E[V] baja a $48,3 y el retorno a 13,7%: MANTENER.
    ◦ La métrica obligatoria del propio memo (mid-cycle $150M a 10x, el medio del rango 8–12x) da ~$42 por acción, 8,9% por año. Escenarios y métrica obligatoria difieren ~25% y el memo no lo explica.
2.  El reverse usa mal el run-rate. Dice que el EBITDA run-rate es ~$75–80M y que el precio exige +100%. Ese número es el año 2026 completo. Solo el resultado operativo GAAP del 3T anualizado da $91M antes de amortizaciones, así que el run-rate supera los $100M y la exigencia real ronda +20–50%.
3.  El test de atraso supone un ATM “disponible” que no está verificado. El programa de $200M ya se usó completo. Un ATM nuevo requiere otro suplemento de prospecto.
4.  Probabilidades sin tasa base. 25 / 50 / 25 simétrico, sin el ancla de Mauboussin que sí usaron los memos de MKSI y LMND.
5.  Falta la trayectoria por escenario. El FCF acumulado aparece como “~$120–150M”, “~$130M” o “~$180M” según el párrafo. El bear no tiene ni FCF ni dilución. MKSI traía una tabla por año con FCF, deuda neta y acciones.
6.  Dice publicar las dos métricas de retorno y publica una. El promedio ponderado de los CAGR da ~15,1% (bull 30,5%, base 18,8%, bear −7,5%), justo en el hurdle.
7.  El falsador usa margen bruto no-GAAP, una definición que la empresa cambió en 2026. Con margen GAAP (15,8% en el 3T, en XBRL) el sistema puede chequearlo solo.
8.  El E[V] saltó 33% en un día sin datos nuevos de la empresa: $39,25 en la corrida post-fix y $52,25 acá. Lo explican la referencia de SEMI, +1x de múltiplo y un bear 39% más alto. Es la prueba de que la zona la decide el juicio, y el PM necesita ver la sensibilidad.
Antes de correr MKSI, LMND, BELFB y SHMD
1.  Tabla anual por escenario: ventas, EBITDA, FCF, emisiones, acciones y deuda neta.
2.  Probabilidades ancladas en una tasa base, con el ajuste explicado.
3.  Chequeo de consistencia: valor con la métrica obligatoria contra el E[V] de los escenarios; si difieren más de 20%, explicarlo.
4.  En cíclicos, un bear que toque el valle real de ventas y margen, o que justifique por qué no. Agregar una línea de sensibilidad: E[V] con múltiplo −1x y con el bear en el valle.
Para ICHR, la zona que defiendo es MANTENER, en el borde de COMPRA. Convicción 0,42 coherente.
Fuentes de esta sección: piloto ICHR, pronóstico de SEMI, resultados 3T26 de UCTT, ATM de ICHR completado.
Re-auditoría: corrida post-fix (export de las 19:46)
La corrida post-fix cierra 9 de los 15 hallazgos (y 4 más en parte) y los dos memos de BORJA (MKSI, LMND) son los mejores del set. Todavía no escalaría: aparecieron tres fallas que siguen sesgando las zonas, y el PM repite el error de “VP/precio” porque el packet se lo imprime.
• Clase por defecto “especulativa”. ICHR y BELFB no traen clasificación y ficha.py les asigna especulativa. Su gatillo de compra pasa a ser V_bull/5: $11,95 y $73,33, por debajo de sus propios bear ($17 y $126). COMPRA es imposible e incoherente.
• Dos motores de valuación con veredictos opuestos. El packet del PM incluye el bloque “PUENTE ECONÓMICO” de futuro.py: EV terminal descontado al 15% contra market cap, sin deuda neta ni FCF, con la etiqueta “se paga de más” si da menos de 1. Da 0,76–0,91 en los cuatro valuados, mientras la ficha da E[V]/precio de 1,19–1,45. El prompt nuevo prohíbe la frase; el código la escribe.
• Puente y memo siguen sin coincidir. LMND: el puente da +20% sobre el memo y produce un MANTENER espurio. MKSI: −5%, con la zona exactamente en la frontera (8,0% contra el piso de 8%).
• Las zonas convergen sospechosamente. Los cuatro valuados esperan 6,8–8,0% por año, justo debajo del piso de RECORTE. Puede ser anclaje al precio y conviene testearlo.
Veredicto global: más cerca, todavía no. Antes de escalar: clase obligatoria, un solo motor de valuación en el packet, zona “indeterminada” cuando puente y memo difieren, un test de anclaje y escalar solo con deeps de BORJA.
Estado de los hallazgos de la primera auditoría
Los tres críticos de dato están resueltos; lo que queda abierto está en el PM y en la clase de las fichas.
#    Hallazgo    Estado    Evidencia en la corrida post-fix
1    Conteo de acciones de BELFB    Cerrado    El backfill reconcilia acciones con market cap / precio. El memo usa 14,44M (2,115M A + 12,325M B).
2    Eventos materiales no detectados    En parte    Barrido 8-K/6-K/424B/S-3 en el pack. MKSI cita los ítems 2.02, 5.03, 7.01 y 8.01 y la venta de Ophir; BELFB cita la emisión. SHMD no se re-corrió, y MKSI dejó sin leer el tamaño de la recompra y la guía de EBITDA del 4T, que estaban en el mismo 8-K.
3    Dato central de fuente no primaria    Cerrado    El Verificador marca un central numérico sin contraste y la ficha no sale VIGENTE (SHMD).
4    Guía del 4T “desconocida”    Cerrado    ICHR usa $345–365M y el comentario de 2027; MKSI usa $1.490M.
5    Zona de ICHR no reproducible    Cerrado    La ficha da E[V] $39,48 y el memo ≈ $39,25 (+0,6%).
6    El PM confunde gatillo con valor    Abierto    El prompt se corrigió, pero el packet sigue imprimiendo “se paga de más” desde futuro.py, y el PM escribió “VP/precio <1”.
7    Decisión del PM sobredeterminada    Abierto    Ya no hay watchlist con cap 0 en las vivas, pero ICHR y BELFB quedaron especulativas por defecto, con gatillos de compra inalcanzables.
8    Caja alta estable sin Auditor    Cerrado    _debe_auditar_caja solo exige caja > 50%. El Auditor corrió y objetó.
9    LMND: General Catalyst y “sin deuda”    Cerrado    El memo BORJA lo trata como pasivo tipo deuda y lo resta.
10    Arquetipo y métrica inconsistentes    En parte    Nota determinista nueva; LMND pasa a EV/prima en vigor. Pero el chequeo de mid-cycle de BELFB compara ajustado ($180M) contra un récord GAAP ($138M).
11    Mezcla GAAP / ajustado    Cerrado    BELFB explicita 13x, 17,5x y 20x y agrega un falsador de convergencia.
12    Falsadores autorreferenciales o disparados    En parte    ICHR, BELFB, MKSI y LMND tienen vara pública. SHMD conserva el secundario ya disparado.
13    Variant que repite la guía    Cerrado    ICHR, MKSI y LMND nombran la diferencia con la guía o el consenso y la argumentan.
14    Doble castigo en cíclicos    Cerrado    Regla de una sola penalidad: bear a 9x (ICHR), 11x (MKSI) y 11x (BELFB).
15    Aritmética y unidades    En parte    BELFB cierra. SHMD sigue mezclando € y $. BELFB dice 1,5M acciones emitidas (fueron 1,725M), aunque el total cuadra.
Problemas nuevos o abiertos, rankeados
Los dos críticos son de código, no del Analista: se arreglan sin pagar un solo deep.
#    Severidad    Problema    Caso de falla concreto    Arreglo
1    Crítica    Clase por defecto “especulativa”    ficha.py usa analyst_classification or "especulativa". ICHR: gatillo de compra $11,95 contra un bear de $17. BELFB: $73,33 contra un bear de $126. El PM solo tiene un gatillo real (MKSI $171).    Sin clase explícita, la ficha no sale VIGENTE. La regla V_bull ≥ 5×P solo para pre-revenue o binarias.
2    Crítica    Dos motores de valuación en el packet    futuro.py descuenta el EV terminal al 15% y lo compara con el market cap, sin deuda neta, FCF ni instrumentos. Da ICHR ~0,85, MKSI ~0,91, BELFB ~0,76, LMND ~0,80 (“se paga de más”). La ficha da E[V]/precio 1,22 / 1,26 / 1,19 / 1,45 según los memos.    Sacar el bloque D1 del packet o alimentarlo con el puente de la ficha. Borrar la etiqueta.
3    Alta    La extracción pierde o agrega flujos y la zona igual se publica    LMND: E[V] del puente $72,1 contra $60,1 del memo; se reproduce si se suma el FCF que el memo declara no distribuible → MANTENER espurio. MKSI: $259,7 contra $274; se reproduce si el bono convierte completo (~9,5M acciones) sin acreditar la deuda.    Con una diferencia mayor a 5%, mostrar la zona como indeterminada y las dos cifras al PM.
4    Alta    Convergencia sospechosa de los retornos    ICHR 6,8%, BELFB ~6–7%, LMND 7,8%, MKSI 8,0%: todos justo debajo del piso de 8%. ICHR cambió por completo sus escenarios entre corridas y el E[V] quedó casi igual ($38,9 y $39,3).    Test: armar escenarios sin ver el precio y comparar con los actuales.
5    Alta    Goteo y BORJA no producen lo mismo    Memos BORJA de 22–24 mil caracteres (funding por flujo, tasa base, test de atraso y liquidez bajo estrés) contra 2,5–6 mil del goteo. Las zonas coinciden; la calidad no.    Escalar solo con deeps de BORJA. El goteo sirve para pruebas de código.
6    Media    SHMD no se re-corrió    Memo idéntico: €110M de ventas FY25, guía de margen >12%, deuda ~$93M previa a los swaps y €/$ mezclados. El falsador secundario sigue disparado.    Bajarlo a lead hasta un deep nuevo desde el H1 2026.
7    Media    MKSI no leyó datos que estaban en el 8-K citado    Recompra de $500M y guía de EBITDA ajustado del 4T de $461M ± $29M. Términos del convertible “de memoria”, con un cap de ~$218 casi igual al precio de $217,53.    Que el pack extraiga montos del EX-99.1 y del 8.01, no solo la lista de filings.
8    Media    LMND: pasivo con General Catalyst estimado de memoria    El memo estima ~$300M. A fin de FY2025 era $158M y a fin de FY2024 $83M (no $140M). El pack dice deuda $0 porque no lee la partida “Borrowings under financing agreement”, que sí está en XBRL.    Agregar esa partida al cálculo de deuda del pack.
9    Media    Horizontes distintos comparados por CAGR    LMND a 5 años y el resto a 3. Para LMND, COMPRA como watchlist exige E[V]/precio ≥ 2,49x.    Mostrar al PM el horizonte junto a cada CAGR.
10    Media    Chequeo de mid-cycle con definiciones distintas    BELFB: mid-cycle ajustado $180M contra un récord GAAP-proxy de $138M. Va a disparar siempre en empresas con ajustes grandes.    Comparar contra la misma definición.
11    Baja    Datos menores sin verificar    BELFB: la compra del 20% de Enercon por $117M el 16-dic no la pude confirmar. ICHR y LMND: los precios del 17-dic ($32,24 y $41,30) implican +31% y +19% en una semana.    Citar la fuente del precio y del evento en el memo.
Veredicto por empresa (post-fix)
Cuatro de cinco zonas son defendibles; la de LMND no, porque sale de un puente inflado. Las convicciones (0,30–0,42) son coherentes con la evidencia en los cinco.
Empresa    Vía    Zona del sistema    Zona que defiendo    E[V]/precio (memo)    Retorno esperado    Lectura
ICHR    goteo    RECORTE    RECORTE, en el borde    1,22    6,8% a $32,24    Memo muy mejorado: guía, ciclo de SEMI, variant explícita y falsador de margen. El gatillo de compra de $11,95 es un artefacto de la clase.
MKSI    BORJA    RECORTE    En la frontera MANTENER/RECORTE    1,26    8,0% a $217,53    El mejor memo del set. La zona depende de cómo se trate el convertible. Satélite y 0,40 son razonables.
LMND    BORJA    MANTENER (EN_REVISION)    RECORTE, en el borde    1,45 a 5 años    7,8% a $41,30    Memo serio: aseguradora valuada por prima en vigor, capital estatutario y liquidez bajo estrés. MANTENER sale del puente +20%.
BELFB    goteo    RECORTE    RECORTE    1,19    ~6–7% a $210,54    Emisión, acciones y GAAP vs ajustado corregidos. La clase por defecto rompe el gatillo de compra.
SHMD    goteo    SALIDA (EN_REVISION)    Lead, no ficha    ~0,1 (ficha)    Negativo    Memo sin rehacer, con los errores ya documentados.
PM post-fix
No operar sigue siendo correcto y la justificación mejoró, pero el PM repite el error de valor y todavía no compara la caja con nada.
• Mejoró. Dice que no opera por falta de atractivo y no por el mandato, y da un gatillo de despliegue concreto: MKSI cerca de $171.
• “VP/precio <1, así que ninguna le gana a la caja” es falso. Con las fichas, las tres tienen E[V] mayor al precio (1,19–1,26) y 6–8% esperado. El “VP/precio” es el bloque D1 de futuro.py, descontado al hurdle. Y la caja no tiene retorno esperado en el packet, así que “le gana a la caja” no se puede afirmar.
• El PM y la ficha usan reglas distintas. El PM dice “hurdle de 15%” para las tres; la ficha aplica 20% más V_bull ≥ 5×P a ICHR y BELFB.
• El Auditor acierta. La objeción de doble vara es el mejor razonamiento de la corrida: ERO, HIMS y OSCR (8,8%) se mantienen sin ficha ni retorno esperado. Le agregaría un plazo duro: sin ficha en N días, la tenencia se trata como sin tesis.
• La cobertura sigue siendo el cuello. De los 5 deeps pedidos, 3 son refrescos de tenencias y 2 son nombres nuevos (EXE y CSU.TO).
Respuestas a los seis puntos del export
1.  Goteo vs BORJA. No producen lo mismo: coinciden en zona y convicción, no en profundidad. El EN_REVISION de LMND no es una divergencia de método: es el chequeo optimista detectando que la extracción infló el puente 20%. El goteo anterior salió VIGENTE porque su memo omitía que el FCF no es distribuible, no porque fuera mejor.
2.  MKSI. Probablemente sí se perdió un insumo: el puente se reproduce (~$258) si el bono convierte completo sin acreditar los $1,4B de deuda. Con el memo, la zona queda exactamente en la frontera (8,0% contra 8%).
3.  SHMD. Lead, no ficha. Memo de 2.460 caracteres, datos al 15 de mayo y errores que ya estaban documentados.
4.  ¿Conservador o caro? Ninguno de los dos en bloque. La uniformidad de 6–8% sugiere anclaje al precio; hay que testearla con escenarios armados sin ver el precio. Sobre la doble vara, el Auditor tiene razón.
5.  Fuente no primaria. De acuerdo, con un ajuste: el EX-99.1 de un 8-K y las cartas a accionistas en sec.gov son primarios no auditados y sirven para guía y KPIs. Prensa y resúmenes automáticos son secundarios; un dato central secundario lleva a EN_REVISION, como ya hace el sistema.
6.  Calidad. Los memos BORJA cumplen el método: supuestos con fuente, reverse, falsadores con vara pública y variant argumentada. Los del goteo tienen el esqueleto, pero no el test de atraso cuantificado, la tasa base ni el funding por flujo detallado.
Las secciones siguientes auditan la corrida pre-fix (export de las 16:22). Corrección a esa auditoría: el “VP/precio” que citaba el PM no es el gatillo de compra sobre el precio, sino el bloque D1 de futuro.py (EV terminal descontado al hurdle sobre market cap). La conclusión no cambia: menor a 1 significa “rinde bajo el hurdle”, no “sobrevaluada”.
Resumen y veredicto global
El método todavía no es confiable para escalar. La arquitectura (memo → extracción → puente determinista → zonas) es buena. Pero 4 de los 5 deeps tienen errores de dato que mueven la zona, y el Verificador da PASS en los cinco.
• Datos viejos o mal leídos en 4 de 5. ICHR y MKSI dicen no conocer la guía del 4T26, que está en el mismo comunicado que citan. BELFB omite una emisión de 1,725M acciones (mayo 2026) y valúa con ~12,6M acciones cuando hay ~14,4M. SHMD usa ingresos FY2025 de €110M (reales ≈ €67M) y una guía de margen que la empresa ya había bajado. LMND confunde “agentes sintéticos” (financiamiento de General Catalyst) con IA y dice “sin deuda”.
• Con los números corregidos, las zonas cambian. BELFB pasa a RECORTE (CAGR esperado ~7,7%). SHMD queda en SALIDA: E[V] ≈ $0,55–0,81 contra ~$2,21. ICHR, con las cuentas de su propio memo, es MANTENER (10,9%), no RECORTE. MKSI y LMND siguen en RECORTE.
• El PM acertó en no comprar, pero por la razón equivocada. Las tres fichas tienen E[V] mayor o igual al precio (1,03x a 1,36x). El “VP/precio 0,60–0,75” que cita es gatillo de compra / precio. Además ICHR y MKSI son watchlist, con cap 0 en el IPS: no se podían comprar en ninguna zona.
• La caja de 91% no está justificada como una empresa. No compara retornos esperados, no tiene plan de despliegue y es consecuencia de cobertura (3 fichas vivas), no de un mercado caro.
Veredicto global: no escalar hasta cerrar cuatro cosas. Un barrido de eventos materiales desde el último filing, la conciliación de acciones por clase, un chequeo memo↔puente simétrico y una ficha de caja con Auditor por nivel de caja.
Alcance y cómo verifiqué
• Leí el paquete completo (goteo_5fichas_pm_audit_2026-12-17.md, rama destete-v2-fase3), el cálculo de zonas (backend/agentes/ficha.py, calcular_puente), config/ips.yaml y las auditorías previas en data/exports/.
• Recalculé cada escenario con la fórmula del sistema: (EV − deuda neta + FCF acumulado) / acciones. Las zonas usan los hurdles del IPS a 3 años: watchlist y especulativa 20%, satélite 15%, core 12%, y RECORTE por debajo de 8%.
• Contrasté los números clave contra los comunicados del 3T26, prospectos de emisión y cotizaciones de diciembre de 2026.
• No tengo la ficha persistida (el JSON del puente) ni todas las cotizaciones del 16–17 de diciembre. Donde eso importa, doy la sensibilidad.
• La muestra no es el Analista de producción. LMND y BELFB los escribió el asistente del goteo, en memos de ~5.000 caracteres sin funding por flujo, test de atraso ni cash bridge. ICHR y MKSI chocaron con el tope de búsquedas. Esto audita el goteo, no al Analista Opus con web.
Problemas rankeados por severidad
Los tres problemas críticos son de dato, no de razonamiento: el sistema valúa bien lo que lee, pero lee números viejos o mal contados sin enterarse.
#    Severidad    Problema    Caso de falla concreto    Nombres
1    Crítica    El conteo de acciones de BELFB sigue mal después del fix    El memo valúa con ~12,6M acciones (previas a la emisión). El fix usa ~12,3M, que es solo la Clase B. Real ≈ 14,4M. E[V] baja de $301 a $263 y el CAGR de 12,6% a 7,7%: RECORTE, no MANTENER.    BELFB
2    Crítica    No se detectan eventos materiales posteriores al último filing    BELFB omite la emisión de mayo ($458,9M brutos a $266). SHMD omite el recorte de guía de agosto, el swap con XJ Harbour (+12,5M acciones) y los convertibles a precio variable. El Verificador solo contrasta los claims extraídos contra XBRL.    BELFB, SHMD
3    Crítica    Un dato central de fuente no primaria estaba mal y pasó como observación    SHMD: ingresos FY2025 “€110M (H1 60 / H2 50)”. El H1 2025 real fue €16,9M y el año ≈ €67M. Las ventas quedan sobrestimadas 64%.    SHMD
4    Alta    La guía del 4T26 figura como “desconocida” estando en el comunicado citado    ICHR guió $345–365M y crecimiento secuencial en cada trimestre de 2027: su bull FY27 ($1.400M) queda debajo del 4T26 anualizado (~$1.420M). MKSI guió ventas por $1.490M y EBITDA aj. por $461M, y anunció una recompra de $500M que el memo no menciona.    ICHR, MKSI
5    Alta    La zona de ICHR no se reproduce des

> [CORTADA ACÁ — material del 17/18-dic (auditorías pre-fix y post-fix del 17-dic, conjunto, certificación y piloto ICHR), ya procesado]
