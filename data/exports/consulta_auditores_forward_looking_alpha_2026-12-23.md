# BORJA — Consulta a los auditores: mirar hacia adelante y descubrir alpha (23-12-2026)

Repositorio: `github.com/borjadeli/Borja`, rama `destete-v2-fase3` (última versión). BORJA trabaja en modo ADVISORY:
el sistema asesora y el humano ejecuta.

## Contexto

**Mandato vigente (§0 del paquete de la tanda 4).** El PM emite juicio y decide. El determinismo es el mínimo
indispensable: hechos con procedencia y los límites del IPS. No queremos reglas sobre escenarios, probabilidades,
valor, selección ni tamaño.

**Lo que ya se decidió con sus devoluciones de la tanda 4** (APLICADO en esta rama el 23-12; detalle y preguntas de control en `data/exports/devolucion_tanda4_ia1_ia2_2026-12-23.md` §7):
- **Salen:**
  - el requisito de bull ≥5× (R2);
  - el "menor valor entre memo y puente" como valuación central (R4; queda como contraste informativo);
  - el piso de pérdida (R5);
  - la asimetría del Verificador (R6);
  - la línea del Analista "P(bull) ≤ 2× la tasa base".
- **Pasan a ser información:** el hurdle por clase (R1) y el gatillo (R3).
- **R9 se parte:** una objeción ALTA por una discrepancia de inversión ya no demora la compra; una auditoría
  incompleta o sin web sí la demora.
- **Otros ajustes:**
  - se suaviza la frase del PM "el futuro solo cuenta si tiene fecha, financiación y evidencia";
  - el radar deja de ordenarse por cercanía al gatillo;
  - el vencimiento de las fichas extranjeras se ata a sus resultados;
  - se aplica el límite del 10% del volumen diario promedio;
  - un ajuste de balance nuevo para deuda que el pack cuenta y ya se pagó (`deuda_ya_cancelada`, caso EXE);
  - los datos corregidos a mano se guardan como override del deep (`backend/agentes/overrides_fichas.py`): un
    rehacer de la ficha ya no los pisa, y un deep nuevo no los arrastra.
- **Efecto medido sobre las 60 fichas:** ninguna cambia de zona. Suben BELFB y LMND (−0,3% → +5,4% y −0,2% → +5,4%:
  el puente suma caja y FCF que el memo excluye; queda la nota "no conciliado"), WOLF (−7,1% → −5,6%), ASPI y
  034020.KS (ajustes favorables aplicados con el mismo estándar que los pasivos). APLD concilia con el memo al
  cargar la participación de MAM en TopCo 2. **Sacar los límites no generó candidatos nuevos:** sigue habiendo 5
  fichas en zona de compra. Eso refuerza la pregunta de esta consulta.

**Lo que ustedes diagnosticaron:**
- **IA1 §1:** en los nombres de futuro, el cuello de botella está en la *magnitud económica* de los escenarios, no en
  las probabilidades.
  - La P(bull) "necesaria" con el base fijo es inviable en 9 de 10 casos.
  - En OKLO, WOLF, LEU, MP y LYC.AX, ni con 100% de bull se llega al hurdle.
  - Hay que "buscar el mecanismo que cambia el beneficio atribuible por acción y su fecha".
- **IA2:** "en los nombres de futuro el cuello está sobre todo en los escenarios, no en el PM", y "falta la cola (el
  5% mejor)". El 87% de caja se explica sobre todo por la falta de candidatos.

**La percepción del operador.** El análisis de la empresa (negocio, balance, financiación, riesgos, consenso) ya está
muy bien. Lo que falta es la capacidad de mirar hacia adelante: ver un futuro que el precio todavía no reconoce y
descubrir el alpha de las industrias del futuro (tesis power-law). Queremos saber si comparten este diagnóstico y qué
cambiarían.

## Preguntas

1. **¿Dónde se pierde el futuro?** Recorran la cadena completa:
   - discovery y triage;
   - el Analista: cómo arma bull y base, con tasas base, el "peor valle", un horizonte de 3 a 5 años y un múltiplo de
     salida sobre un año terminal;
   - el puente: horizonte único y valor terminal;
   - el packet y el PM;
   - el Auditor.

   Señalen en qué eslabones se recorta el futuro, con casos de los memos de la tanda 4: OKLO, LEU, WULF, WOLF, SHMD,
   APLD, IREN y CSU.TO, con VICR como control. Distingan un futuro *mal representado* de un futuro que *no vale el
   precio*.
2. **¿Cómo piensa hacia adelante un buen PM de estas industrias?** Qué preguntas se hace y qué marco usa:
   - la percepción variante;
   - el mecanismo;
   - quién captura el valor por acción;
   - cuándo lo reconoce el mercado;
   - la opcionalidad y cómo se financia;
   - el tamaño de las posiciones tipo opción en una cartera power-law.

   Escríbanlo como juicio, no como regla.
3. **¿Qué debería producir el Analista** para que el PM vea la cola sin inflar todo? Dos ejemplos:
   - una sección de "mecanismo de la cola": qué tiene que pasar, cuándo, quién lo financia, cuánto queda por acción y
     qué lo prueba primero;
   - el historial del management: qué prometió, qué logró por acción y cuánto capital necesitó.

   ¿Hace falta un cuarto escenario? ¿Un horizonte más largo para las pre-revenue? ¿Un múltiplo de salida que dependa
   del crecimiento en el año terminal?
4. **¿Qué debería ver el PM en el packet?** Por ejemplo:
   - lo que exige el precio frente a lo que ve el Analista ("qué hay que creer para ganar X% por año");
   - las alternativas que rechazó y el costo de esperar;
   - la distancia entre la cola y el valor esperado.

   ¿Cómo dimensionar las posiciones de opción? ¿Cómo evitar que el bear domine la decisión?
5. **El Auditor.** ¿Debería cuestionar también el upside omitido? ¿Cómo hacerlo sin obligar a escribir tesis
   alcistas?
6. **El riesgo inverso.** ¿Cómo evitamos caer en un optimismo sistemático (hype)? ¿Qué medición lo detecta?
   - checkpoints a 6, 12 y 24 meses contra los hitos ya escritos;
   - cartera sombra;
   - calibración;
   - réplicas ciegas.

   Diseñen la prueba controlada que distinga "el sistema no ve la cola" de "la cola no vale el precio". Como punto de
   partida:
   - IA2 propuso repetir OKLO, LEU, WULF y SHMD sin la tabla de tasas base ni la línea del 2×, con VICR como control;
   - IA1 propuso CSU.TO a un precio 20% menor, con réplicas ciegas.
7. **Discovery.** ¿El alpha forward-looking está más en encontrar los nombres antes (fuentes de señal, momento de
   entrada) que en valuarlos mejor? ¿Qué cambiarían del embudo (`prompts/discovery_v1.md`, `prompts/triage_v1.md`,
   doc 90)?
8. **Prioridad.** Los 3 cambios de mayor impacto y menor determinismo, en orden. ¿Qué NO harían, y por qué?

## Condiciones
- Nada de reglas sobre escenarios, probabilidades, valor, selección ni tamaño.
- Lo que propongan tiene que ser implementable: texto de prompt, campos de salida, contenido del packet o una
  medición. Citen archivo y línea.
- Separen lo verificable (aritmética, código, documentos) de lo que es juicio.
- Si algo del diagnóstico del operador les parece equivocado, díganlo.

## Archivos
- **Prompts:** `prompts/analista_v1.md`, `prompts/analista_metodo.md`, `prompts/pm_v1.md`, `prompts/auditor_v1.md`,
  `prompts/discovery_v1.md`, `prompts/triage_v1.md`.
- **Código:** `backend/agentes/ficha.py` (`calcular_puente` y las zonas), `backend/agentes/packet_pm.py`,
  `config/ips.yaml`.
- **Evidencia:** `data/exports/auditoria_tanda4_29deeps_PM_2026-12-23.md`, los memos A–D de la tanda 4 y
  `data/exports/devolucion_tanda4_ia1_ia2_2026-12-23.md`.
- **Diseño:** `init_docs/51_prompt_pm_ia.md`, `init_docs/53_estado_v2.md`, `init_docs/29_carril_especulativo.md`,
  `init_docs/31_analisis_pre_revenue.md`, `init_docs/90_diseno_cerrado_discovery.md`.
