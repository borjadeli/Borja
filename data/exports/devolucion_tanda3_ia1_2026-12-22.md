# Devolución IA1 — auditoría tanda 3 (16 deeps, 29 fichas y PM) — 2026-12-22

> Texto de IA1 tal como lo pegó el operador. Sobre el paquete `auditoria_tanda3_16deeps_PM_2026-12-22.md` + memos A/B +
> anexo de cambios (commit 7833ac7).

---

Tanda 3: 16 deeps, 29 fichas y PM (22-dic)
Ninguna de las dos COMPRA se sostiene hoy. AG1.DE usa el punto medio de la guía 2026, pero la gerencia dijo en la llamada del 3T que el EBITDA ajustado irá al extremo bajo. ICHR supera el hurdle por un punto, con una ficha cuyos números nunca se contrastaron. Los 100% en caja son un resultado razonable, al que el sistema llegó por una regla equivocada.
La calidad de los memos se sostiene sin supervisión: los E[V] y retornos de los 16 cierran con sus escenarios, y las brechas están declaradas. El método puede seguir sumando nombres; lo que todavía no está listo es ejecutar compras que pasan el hurdle por décimas.
Alcance: leí completos el documento principal, el anexo de cambios y el memo de AG1.DE. De los otros 15 memos leí las secciones de retorno y reconciliación, y en TLN, 0522.HK, 3445.T y CRDO también los escenarios. No contrasté los 16 contra sus filings.

## Problemas rankeados

| # | Severidad | Problema | Caso de falla | Arreglo |
|---|---|---|---|---|
| 1 | Crítica | AG1.DE parte de una guía mal leída | El memo pone el EBITDA ajustado 2026 en €262M, "punto medio de la guía". En la llamada del 3T la gerencia lo ubicó en el extremo bajo (€250M). Si esa diferencia de −4,6% se traslada a 2030, el retorno pasa de 15,2% a ~14–14,5%: MANTENER. | Corregir la ficha. Lectura obligatoria de la llamada de resultados en cada deep, sobre todo en extranjeras sin barrido de 8-K. |
| 2 | Crítica | El Auditor corrió sin web (B3) | Era el control que podía encontrar el dato anterior. Objetó por "edge dentro del ruido", pero no pudo chequear ningún hecho externo. | Si la búsqueda no devuelve contenido, la auditoría queda incompleta y no se habilitan compras. |
| 3 | Alta | ICHR está en COMPRA sin verificación numérica | Los deeps de la tanda 1 no traían claims estructurados (anexo, 10b), así que no se contrastó ningún número. Tampoco tiene cargas de factor ni fundamento de probabilidades. | Rehacer ICHR y MKSI con la plantilla nueva, juntas. Sin eso, la ficha no debería ser comprable. |
| 4 | Alta | El retorno excluye dividendos y se compara con un mínimo de 8% | 0522.HK: 6,9% en la ficha, 9,7% en retorno total según su propio memo. Pasa de RECORTE a MANTENER. 3445.T: 6,8% más 1,3–1,7% de dividendo, ~8%, justo en el borde. | Sumar los dividendos cobrados al valor terminal. Las recompras ya están bien tratadas (bajan las acciones). |
| 5 | Alta | Una objeción sobre un nombre demora a todos (B7) | La objeción alta era sobre ICHR, que el gate ya había bloqueado. Una orden muerta frenó la de AG1.DE. | Demora por nombre, y solo por objeciones a órdenes que siguen vivas. Demora global solo si la objeción es de cartera. |
| 6 | Alta | El tope del memo tapa errores en vez de resolverlos | Toma el menor valor por escenario, así que solo puede bajar el E[V]. En BELFB el puente tenía razón y el memo no: la regla elige el memo. En NRG cambia la zona (0,8% contra 10,3%). | Si las dos lecturas dan la misma zona, VIGENTE con nota. Si dan zonas distintas, EN_REVISION con el insumo que explica la brecha. |
| 7 | Media | Escenarios muy por encima de la propia normalización | TLN y AG1.DE ~2x, CIEN +95%, SANM +55%. Solo baja la convicción; la zona no se entera. El MANTENER de TLN se apoya en capitalizar como permanente un precio de capacidad con tope político: su valor a mitad de ciclo es $175–314 contra $422. | Con brecha mayor a 50%, mostrarle al PM las dos zonas. |
| 8 | Media | Las probabilidades siguen ancladas en 20% | P(bull) es exactamente 0,20 en 9 de 16. Mejoró el bear: SANM y CIEN usan la frecuencia de caídas de su propia serie. | Pedir ese mismo cálculo (caídas propias en ventanas de 3 años) en todas las que tengan historia. |
| 9 | Media | Un titular puede cerrar una ficha (B1) y un error de búsqueda no se avisa (B2) | Una nota de Trefis dejó a NRG EN_REVISION. Google News falló en 5 nombres sin aviso. | Titular solo como aviso. Estado "búsqueda fallida" visible en el packet. |

## AG1.DE: el ajuste ABS está bien, la COMPRA no

- La reclasificación es correcta. El ABS es sin recurso y financia inventario y cartera. El memo es consistente: resta el interés del ABS de inventario del EBITDA, y del FCF los tramos propios que exige el crecimiento. No hay doble conteo.
- Queda un hueco: parte de los €707M de caja está en las sociedades del ABS como colateral y el monto no se publica. El memo la cuenta entera como corporativa.
- La COMPRA depende de tres elecciones. Con la guía correcta da ~14–14,5%. A 3 años en vez de 4, con el mismo modelo, 13,5%. Con Retail en equilibrio en 2030, y no ganando €350 por unidad, 12,6%; Retail nunca fue rentable.
- Zona que defiendo: MANTENER. El próximo dato es la guía 2027, el 24 de febrero.

## Por qué BORJA prefiere ICHR a MKSI

BORJA ordena por retorno esperado contra un hurdle fijo, y en esa medida ICHR le ganó a MKSI en todas las corridas menos una (la post-fix del 17-dic: 6,8% contra 8,0%). Que MKSI sea mejor negocio, algo que sus propios memos dicen, no entra en el orden: solo aparece en la convicción (0,42 contra 0,40).

| Medida | ICHR | MKSI |
|---|---|---|
| Retorno esperado, 17-dic (primera corrida) | 10,9% | 4,3% |
| Retorno esperado, 22-dic | 16,0% | 10,5% |
| Promedio ponderado de los CAGR, 22-dic | ~12% | ~9% |
| Pérdida en el bear | −59% | −41% |
| Margen bruto 3T26 | 16% | 47% |
| Flujo libre, 9 meses de 2026 | −$73M | +$460M |
| Resultado operativo GAAP 2023, 2024 y 2025 | Negativo los tres años | — |
| Múltiplo de salida del base | 11x | 11x |
| Probabilidades | 25/50/25 | 25/50/25 |

Qué cambió desde el 17 de diciembre. No hubo noticias de la empresa. El E[V] de ICHR subió de $38,9 a $47,9 por dos cambios de supuestos: el base pasó de $145M a 9x a $165M a 11x (~$6 por acción) y las probabilidades, de 20/50/30 a 25/50/25 (~$3). MKSI subió casi lo mismo ($232 a ~$280). Después el precio de ICHR bajó de $32,85 a ~$30,7 y cruzó el gatillo de $31,48. Con el E[V] del 17 de diciembre, hoy rendiría 8,2%.

Qué tan firme es la COMPRA de ICHR (a ~$30,7, hurdle 15%):

| Cambio | Retorno | Zona |
|---|---|---|
| Ficha actual | 16,0% | COMPRA |
| P(bear) 33%, el ajuste del PM | 13,5% | MANTENER |
| Base a 10x | 14,4% | MANTENER |
| Base a 9x, como el 17-dic | 12,6% | MANTENER |
| P(bear) 33% y base a 9x | 10,5% | MANTENER, igual que MKSI |
| Bear en el piso real de EV/ventas ($20) | 17,5% | COMPRA |
| P(bear) 33% y bear a $20 | 15,5% | COMPRA |

- El punto débil es P(bear). ICHR recibe el mismo 25% que MKSI, aunque tuvo margen operativo GAAP de −1,3% en 2023, −0,9% en 2024 y −4,1% en 2025.
- A favor de ICHR: su bear quizás castiga de más, y para igualar a MKSI hacen falta dos correcciones juntas. El orden por retorno esperado es bastante firme; lo frágil es que supere el hurdle.
- Conclusión: MKSI es mejor negocio y tiene menos riesgo; ICHR ofrece más retorno esperado con más formas de salir mal. A estos precios, ninguna de las dos es una COMPRA clara. Zona que defiendo para ICHR: MANTENER, en el borde.
- Cómo resolverlo: un deep conjunto con las mismas definiciones de EBITDA, probabilidades de bear sacadas de la historia de cada una y múltiplos justificados por separado. Y que el packet muestre retorno, pérdida en el bear y nivel de verificación en la misma línea.

## Respuestas a las nueve preguntas

1. Calidad. Se sostiene. Cambian de zona AG1.DE (a MANTENER, por la guía) y 0522.HK (a MANTENER, en retorno total). 3445.T queda en el borde. TLN merece doble zona. CRDO queda igual.
2. AG1.DE. El ajuste ABS y el FCF son consistentes. No merece entrar al 3% hasta corregir la guía.
3. ICHR. La primera decisión del PM era la correcta. Para corregir la doble vara había que sacar también AG1.DE, que con 10 puntos más de P(bear) cae a 12,8%, no agregar ICHR. La objeción de EBITDA terminal contra run-rate es un riesgo válido, pero no es de severidad alta: crecer 25–35% en tres años es lo que cualquier base cíclico supone. Lo grave es la falta de verificación.
4. ¿Caja o sesgo? Disciplina en el resultado, proceso trabado. La demora debe ser por nombre. Y con posiciones de 3% que esperan 15–16%, el aporte es de ~0,7% del NAV por año: la caja no la resuelven compras en el borde, sino más cobertura.
5. Reglas de destrabe. Las de acciones por clase, 8-K ya leídos y deuda citada al filing son sanas. El contraste documental debería verificar también la fila, no solo el número. El umbral de 10x para errores de escala es muy alto: entre 2x y 10x pediría confirmación. El tope del memo hay que cambiarlo (problema 6). NRG debería quedar EN_REVISION, porque las dos lecturas dan zonas distintas.
6. Mid-cycle sobre el récord. En general es expansión real (compras, capacidad nueva), pero no probada en un ciclo. Además el chequeo compara contra un EBITDA GAAP deformado: en TLN y CENX el récord ajustado es bastante mayor que el del pack.
7. Probabilidades. La justificación es real en los bears de SANM y CIEN. En los bulls, la cuenta casi siempre vuelve a 20%.
8. MOD. Carril aparte. Una fusión en efectivo se mide por spread anualizado contra probabilidad de ruptura, no contra un hurdle de 15%.
9. Prioridades. Primero lo que cambia decisiones: Auditor sin web (B3), lectura de la llamada de resultados, dividendos en el retorno, ICHR y MKSI con plantilla nueva (B6), demora por nombre (B7) y tope del memo. Después P1 y P2 con el guard general que proponen: sí a los dos. Luego B1, B2, B5 y P3 a P6. B4 es solo costo. Sobre B8, usar un modelo distinto en el Auditor ayuda a la independencia; lo que falta es que tenga web.

Fuentes: documento principal, memos A, memos B, anexo de cambios (commit 7833ac7). El precio de ICHR y el de MKSI del 22-dic son los implícitos en las fichas.

---

## Agregado de IA1 (mismo día): reglas para que la preferencia no dependa de quién la mire

La preferencia entre ICHR y MKSI se invierte, ajustada por riesgo, si la P(bear) de ICHR pasa de 25% a 33%. Medido como exceso de retorno sobre la caja a 3 años dividido por la dispersión de los escenarios, ICHR pasa de 0,58 a 0,41 y MKSI queda en 0,46. Cinco reglas reducen ese margen de juicio:

1. Supuestos congelados. Entre corridas, el múltiplo, la métrica terminal y las probabilidades solo cambian con un dato nuevo citado o un error corregido. La ficha guarda valor anterior, valor nuevo y motivo. El paso de 9x a 11x en ICHR habría quedado marcado.
2. P(bear) con punto de partida calculado. Sale de la historia de la empresa: frecuencia de años con pérdida operativa o caídas fuertes de ventas. El Analista puede apartarse, pero explicando por qué.
3. Compra robusta. Para comprar, el retorno tiene que superar el hurdle también con 10 puntos más de P(bear). Hoy no pasan ni ICHR (~13%) ni AG1.DE (12,8%).
4. Riesgo en el orden. El packet muestra, junto al retorno esperado, el retorno ajustado por dispersión y la pérdida en el bear.
5. Prueba de repetición. Tres deeps del mismo nombre, con los mismos datos y sin ver los anteriores. Si la zona cambia, es indeterminada.

Las reglas se fijan antes de ver a quién favorecen, se aplican a las 29 fichas y se prueban en la cartera sombra. Diseñarlas para que gane MKSI sería el mismo error con otro signo.

> Nota del armado (22-12): los ratios de IA1 se reproducen con las fichas (ICHR 0,58 → 0,41 con P(bear) 33%; MKSI
> 0,45). Ya existe en el packet: la pérdida en el bear junto al retorno (regla 4, parcial) y la sensibilidad ±10pp de
> P(bear) como información "⚖" (regla 3, sin gate).
