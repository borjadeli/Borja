# BORJA — Auditoría de la CAPA DE DECISIÓN (PM + Auditor + gate) — 23-12-2026

Repositorio: `github.com/borjadeli/Borja`, rama `destete-v2-fase3`. BORJA trabaja en modo ADVISORY: el sistema
asesora y el humano ejecuta. Esta consulta audita **solo la capa que decide**: lo que lee el PM, cómo se le pide que
decida, lo que ve y objeta el Auditor y lo que el código deja pasar. El Analista, los deeps y los datos ya pasaron
por cuatro tandas de auditoría y quedan **fuera de alcance**.

Los tres anexos traen el material exacto. No dependen del estado del repo.
- **Anexo A** — el prompt de sistema del PM, tal como lo recibe el modelo.
- **Anexo B** — el input COMPLETO del PM (unos 100 mil tokens), capturado del despertar real cortando antes de la
  llamada al modelo.
- **Anexo C** — el caso: la decisión del 23-12 a las 19:16 UTC, las dos rondas del Auditor, la corrida anterior del
  mismo día y lo que recibe el Auditor (prompt + armado del mensaje).

Código de referencia en el repo: `backend/agentes/orquestador_decision.py` (gate del IPS y llamada al Auditor),
`backend/agentes/ips.py`, `config/ips.yaml`, `backend/agentes/packet_pm.py` (armado del packet),
`backend/agentes/pm.py` (render de dossiers y tools), `backend/agentes/runner_semanal.py` (orquestación).

## 0. El mandato (restricción para TODAS las recomendaciones)

- **El PM juzga y decide.** El determinismo informa (hechos con procedencia, cálculos citados) y limita (los límites
  del IPS: pesos, concentración, market cap, liquidez). **No queremos reglas sobre escenarios, probabilidades,
  valor, selección ni tamaño.**
- **Estar invertido.** La caja se justifica IGUAL que comprar una empresa: es una decisión argumentada, no un residuo.
  Los ETF son benchmark (la vara), no se compran.
- **Nada de código por agregar.** De cada recomendación, lo mínimo que cambie decisiones. Reemplazar o sacar antes
  que sumar.

## 1. Lo que cambió en esta capa el 23-12 (para que sepan qué versión leen)

- **Reglas de la tanda 4:** el hurdle por clase y el gatillo pasan a ser REFERENCIA. Salen el requisito de bull ≥5×,
  el "menor valor entre memo y puente", el piso de pérdida y la asimetría del Verificador. Una objeción ALTA del
  Auditor ya no demora una compra: vuelve al PM, que re-decide una vez.
- **Un solo cálculo por acción en el packet** (antes el PM leía dos aritméticas distintas del mismo nombre).
- **El Auditor ve las 5 fichas vigentes no compradas de mayor retorno esperado** y puede objetar la espera
  (`ticker` null y el nombre en el detalle).
- **Prompt del PM:** "fuera de zona" y "rinde bajo el hurdle" dejaron de ser motivos de no compra. Rendir menos que
  la referencia es un dato, y el PM tiene que decir qué del downside o de la evidencia no le deja aceptar ese retorno.
  (El anexo A ya trae este texto; la decisión de las 19:16 del anexo C se tomó con el texto anterior.)

## 2. El caso (anexo C)

- **Universo comprable:** 60 fichas vigentes. 32 tienen un retorno esperado mayor que la caja (4,33%) y 5 están en
  zona de compra.
- **Decisión del 23-12, 19:16 UTC:** compra SMCI. La propuso en 3% y la bajó a 2% después de la primera ronda del
  Auditor. Mantiene CSU.TO 7,5%, INTR 3% e ICHR 2%. **Caja 85,5%.**
- **Esperas declaradas por el PM:**
  - IREN: 19,5% contra una referencia de 20%; espera el gatillo de $12,19;
  - APLD: 15,4%, en zona de compra; espera su 10-Q del 7-ene;
  - AG1.DE: 14,1%; MKSI: 12,7%.
- **Auditor:** cuatro objeciones en dos rondas, todas sobre SMCI. Ninguna sobre la espera.

## 3. Preguntas

1. **¿Dónde decide el input por el PM?** Busquen en el prompt (anexo A) y en el packet (anexo B) todo lo que funcione
   como umbral, etiqueta que pre-decide, orden que sesga o sección que filtra, en lugar de informar. Citen la línea o
   la sección y el nombre del caso que afecta.
2. **Tamaño y caja.** Hoy hay cuatro posiciones (2%-7,5%) y 85,5% de caja, con 32 fichas que rinden más que la caja.
   ¿Qué parte del input explica esos tamaños y esa caja? ¿Es lo que pide el mandato o es un efecto del armado? Si es
   del armado, ¿qué es lo mínimo que lo corrige?
3. **Simetría.** ¿Se le pide al PM el mismo estándar para comprar que para no comprar (y para vender que para
   mantener)? ¿Hay algo que empuje a la caja o a comprar sin una razón económica?
4. **Carga y orden.** El PM lee unos 100 mil tokens (packet, novedades, 60 dossiers resumidos, flags) y puede abrir
   el memo completo de cualquier nombre. ¿Qué sobra, qué está duplicado, qué falta para decidir, y qué debería leer
   primero?
5. **El Auditor.** Con lo que recibe (anexo C), ¿puede auditar tanto una compra como una espera? En el caso, la
   objeción ALTA (investigación del DOJ) y la del aumento de acciones autorizadas se refieren a hechos que el dossier
   de SMCI ya trae (red flag de severidad alta y catalizador del 4-feb), y la primera ronda partió de un conteo de
   acciones equivocado. ¿Qué tiene que recibir, qué le sobra, y cómo se evita que gaste objeciones en lo que el
   análisis ya cubre sin volverlo complaciente?
6. **El gate.** En el código de referencia, ¿hay algo que todavía decida nombres o tamaños más allá de los límites
   del IPS?
7. **El caso, en concreto.** Con el mismo input, ¿habrían decidido distinto? ¿Qué nombres, qué tamaños y por qué?
   ¿Qué parte del input llevó al PM a esta decisión?

## 4. Formato de la respuesta

Para cada hallazgo:
- **dónde**: archivo y línea, o sección del packet;
- **qué pasa**;
- **qué decisión cambia**, con un nombre del caso;
- **propuesta mínima**: si es un prompt, el texto exacto que reemplaza al actual; si es código, qué se saca o se
  reemplaza;
- **prioridad**: alta, media o baja.

Cierren con lo que **NO** cambiarían (qué funciona y conviene dejar como está) y con una respuesta directa a la
pregunta 7.
