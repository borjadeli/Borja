# BORJA — Auditoría independiente del PM: información, lo que ve, cómo decide y qué mejorar (28-12-2026)

*Actualizado el 29-12 con la corrida del PM del 28-12 (anexo F), la primera con el cupo semanal libre.*

Repositorio: `github.com/borjadeli/Borja`, rama `destete-v2-fase3`. **Los anexos traen el material exacto y no
dependen del estado del repo.**

## Qué les pedimos

Auditen **todo** lo que lleva a la cartera:
- la información de las empresas;
- lo que el PM ve y cómo está armado;
- cómo decide y qué hace el Auditor;
- el método aguas arriba que produce las fichas.

Después **propongan mejoras concretas, ordenadas por impacto sobre nuestros objetivos (§1)**.

La pregunta de fondo del operador: *"me llaman la atención algunas decisiones del PM, teniendo en cuenta que es un
LLM muy capaz"*. Queremos saber por qué un modelo de primer nivel decide así y qué tiene que cambiar para que decida
como un PM de primer nivel para este mandato.

## 1. Objetivos y restricciones (la vara de toda recomendación)

1. **Mandato.** Small/mid caps de industrias del futuro:
   - temas: AI infra, energía/nuclear, defensa, commodities críticos, espacio, robótica, biotech, fotónica, semis;
   - market cap de $50M a $60B (las gigantes, con tope de 10%; debajo de $300M, tope de 5%);
   - **tesis power-law:** pocos ganadores muy grandes pagan la cartera;
   - modo ADVISORY: el sistema asesora, el humano ejecuta. Se valida con paper trading y carteras sombra.
2. **Quién decide.** Un PM-LLM (Opus 5.5) decide nombres y tamaños, y un Auditor (Opus 5.5) lo cuestiona.
   - El determinismo **informa** (datos con procedencia, calculadoras citadas) y **limita** (el IPS: 20% por nombre,
     30% por sector, 30% por factor, liquidez, 5 sesiones con operaciones por semana, etc.).
   - **No queremos reglas deterministas sobre escenarios, probabilidades, valor, selección ni tamaño.** Las mejoras
     van hacia mejor información y más criterio del PM, no hacia un chaleco.
3. **Estar invertido, con paciencia.**
   - La caja se justifica **igual que comprar una empresa**: es una decisión argumentada, no un residuo.
   - Solo se despliega donde hay margen de seguridad.
   - Los ETF son la vara (benchmark), no se compran.
4. **Nada de código por agregar.** De cada recomendación, lo mínimo que cambie decisiones; reemplazar o sacar antes que
   sumar.
5. **Costo.** API: $200/mes (diciembre lleva $182; una corrida del PM con el Auditor cuesta ~$3-4). Los deeps del
   Analista corren en un plan plano (Claude Code, $0 de API).

## 2. Cómo funciona hoy (resumen)

1. **Deep.** El Analista (Opus 5.5 + web, dos turnos: PENSAR → EXTRAER) investiga un nombre y escribe el dossier:
   - tesis, escenarios bull/base/bear con métrica terminal, múltiplo, horizonte y probabilidad (anclada a una tabla de
     tasas base);
   - falsadores e instrumentos.
2. **Verificador.** Contrasta los números contra XBRL o el filing.
3. **Ficha viva.** El código calcula el puente: valor por escenario, E[V], retorno esperado anual, pérdida del bear y
   zona respecto de la referencia de su clase.
4. **Despertar del PM.** Cada día hábil, después del cierre, el PM recibe el packet (anexo B): cartera, novedades,
   alertas, mesa de fichas, dossiers resumidos y flags. Puede abrir el memo completo de cualquier nombre. Decide la
   cartera y la prueba contra el IPS.
5. **Auditor.** Revisa la decisión (y las 5 mejores fichas que no se compraron) y objeta. El PM re-decide una vez.
6. **Gate y ejecución.** El gate aplica el IPS y el paper ejecuta. Todo queda en el ledger.

## 3. Material y orden de lectura

| Anexo | Contenido | Tamaño |
|---|---|---|
| A | Prompts textuales: PM (sistema y herramientas), Auditor (prompt y código que arma su mensaje), Analista (turnos 1 y 2), IPS | 110 KB |
| B | **Input COMPLETO del PM** como lo leería esta noche (captura del despertar real, cortado antes del modelo) | 667 KB |
| C | Las cinco corridas del PM del 23 al 27-12: razones, carteras previa/deseada/autorizada, objeciones del Auditor y decisiones por nombre | 84 KB |
| D | Las 92 fichas (precio, E[V], retorno, bear, bull, probabilidades, ancla de tasa base, clase, zona) + distribuciones + tabla de tasas base | 15 KB |
| E | **Nuestra auditoría interna**: método, hallazgos, arreglos de hoy, conclusiones y decisiones abiertas; E.9, lo que vemos en la corrida del 28-12 | 15 KB |
| F | **La corrida del 28-12** (la primera con el cupo semanal libre): por qué despertó, qué ejecutó el paper, alertas, deeps posteriores y la corrida textual | 22 KB |

**Hagan primero su propia pasada con A-D y F, y recién después lean E.** En E queremos que nos digan qué confirman, qué
refutan y qué se nos escapó. Si lo leen antes, se anclan en nuestras hipótesis.

## 4. Qué auditar

**A. Información de las empresas.**
- Contrasten una muestra contra fuente primaria (web): las 9 tenencias y los nombres que el PM más discute.
- ¿Precio, acciones, caja, deuda, instrumentos y eventos recientes son correctos?
- ¿Hay algo material que el input no tenga?

**B. Lo que ve el PM.**
- **Armado del input.** El input pesa ~170 mil tokens y cada ficha aparece tres veces.
  - ¿Qué sobra, qué está duplicado, qué falta y qué debería leer primero?
  - ¿Qué parte del armado funciona como umbral, etiqueta que pre-decide, orden que sesga o filtro, en lugar de
    informar? Citen la sección del anexo B o la línea del prompt (anexo A).
  - Propongan el formato mínimo que escale a 300-500 fichas sin perder lo que decide.
- **Instrumentos (SMCI).** ¿La línea nueva "⚖ acciones e instrumentos YA incluidos…" alcanza para que el PM y el
  Auditor no cuenten la dilución dos veces?

**C. Sus decisiones (anexos C y F).**
- **Por qué decide así.** Con el input que tuvo, ¿sus decisiones son razonables? ¿Dónde se equivoca y por qué? ¿El
  origen está en el prompt, en el armado del input, en las fichas, en el Auditor o en el propio modelo (deriva entre
  corridas, falta de memoria de su criterio)?
- **Tamaños y caja.** ¿Son coherentes entre nombres? ¿La caja de ~70% es una decisión argumentada o un residuo? ¿Qué
  es lo mínimo que haría que dimensione bien?
- **Mandato.** ¿Por qué ~77% de lo invertido termina fuera de industrias del futuro? ¿Es correcto dado el input o es un
  sesgo?
- **Ustedes, con el mismo input.** Con el anexo B, ¿qué cartera armarían hoy (nombres, tamaños, caja) y por qué?
  Sean concretos: es la comparación que más nos sirve.

**D. El Auditor.**
- ¿Agrega valor o empuja sistemáticamente hacia la caja?
- ¿Recibe lo que necesita para auditar tanto una compra como una espera?
- ¿Cómo se logra que el PM sostenga una decisión bien argumentada sin volverse complaciente?

**E. El método aguas arriba (las fichas).**
- **¿El universo está caro o lo valúa caro el método?** El retorno esperado mediano es 5,1% anual y el bull mediano es
  2,2x el precio.
- **¿El método puede ver la cola power-law?** Hoy el bull "promedia" la cola, P(bull) se ancla a la tasa base del buen
  caso y los horizontes son de 3-5 años. Si no puede, ¿cuál es el cambio mínimo que respete la restricción 2 (el
  determinismo no fija escenarios ni probabilidades)?
- **Prueben dos o tres nombres** del anexo D con su propio análisis y comparen.

**F. Cómo medir.** Propongan cómo saber, barato y pronto, si un cambio mejora las decisiones. Tenemos:
- un entorno aislado que corre el PM N veces sobre el mismo input congelado (~$3 por corrida);
- el ledger de decisiones;
- carteras sombra.

## 5. Formato de la respuesta

1. **Hallazgos.** Para cada uno:
   - **dónde:** sección del anexo, línea del prompt o archivo del repo;
   - **qué pasa**, con la evidencia;
   - **qué decisión cambia** (nombre y tamaño, si aplica);
   - **severidad:** alta = cambia la cartera; media = cambia el tamaño o el timing; baja = cosmética;
   - **propuesta mínima;**
   - **cómo verificamos que funcionó.**
2. **Las 5 mejoras de mayor impacto sobre los objetivos de §1, en orden.** Para cada una: costo de implementación,
   riesgo y si toca alguna restricción.
3. **Su cartera con el input del anexo B** (nombres, tamaños, caja y la razón de cada uno), y en qué difiere de la del
   PM.
4. **Sobre el anexo E:** qué confirman, qué refutan (con evidencia) y qué agregan.
5. **Lo que no pudieron verificar** o donde no están seguros. Decirlo vale más que completar.
