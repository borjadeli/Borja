# Revisión interna del PM — 28-12-2026

Pedido del operador: "es importantísimo que sigamos auditando esto: la info, lo que el PM ve y sus decisiones; todo
tiene que funcionar 10 puntos". Revisión sobre la decisión del 27-12 23:19 UTC (y las corridas del 23 al 27-12), con
el input que el PM vería hoy (`data/eval/pm_aislado/revision_2026-12-28/`, capturado con `ops.pm_aislado
--solo-captura`, $0). Tres revisiones independientes (subagentes sin mis hipótesis) + verificación propia de lo que
cambia decisiones. Tabla de las 87 fichas vigentes: `data/eval/pm_aislado/revision_2026-12-28/tabla_fichas_vigentes_2026-12-28.md`.

## 1. La información de las empresas — BIEN

- 17 nombres contrastados contra fuente primaria (10-Q/10-K/6-K/RNS/IR): las 9 tenencias (ICHR, CSU.TO, INTR, SMCI,
  IREN, AG1.DE, MKSI, DLO, ITECH.ST) y 8 discutidas (SAVE.PA, WATR.L, ELIX.L, CRWV, ON, EXE, VLX.L, 0522.HK).
  Precio, acciones, caja, deuda y market cap cierran dentro de ±1% (salvo movimiento de precio de un día). Monedas y
  escalas bien (EUR, GBP/peniques, HKD). Retorno esperado, bear y E[V] recalculados con `calcular_puente`: idénticos.
- Sin eventos materiales faltantes en los últimos ~30 días. Fechas de catalizador correctas o plausibles (ELIX 8-ene
  confirmado; SAVE "10-mar" probablemente ~5-mar).
- Las cifras que el PM cita en sus razones coinciden con su input. No inventa números.
- No verificado: caja/ABS de AUTO1 (PDF encriptado), deuda neta ajustada de ELIX, conteo de 0522 contra HKEX.
- Observaciones (no cambian decisiones):
  - Extranjeras: "verif PASS" con "0 números vs filing" → el sello sobrestima lo verificado; la calidad depende del
    Analista (que sí corrigió los rótulos FY/TTM de Yahoo en los 5 memos).
  - Un mismo input trae 2-3 precios por nombre (EXE $84,66 vs $86,14; 0522 $9,86 vs $10,12); el 24-12 la mesa usó
    precios del día anterior (GNRC). Impacto ≤0,3 pp de retorno.
  - MKSI: el convertible de $1,4B es convertible a opción del tenedor en el 4T26 (corto plazo); el input habla de
    "muro 2030". El principal se paga en efectivo y la liquidez alcanza.
  - `conocido_hasta` raro en INTR (2022-05-02) y DLO (2026-03-18); domina `fecha_deep`, sin efecto hoy.
  - Ruido de noticias: "ON" asigna titulares ajenos (palabra común).

## 2. Lo que ve el PM — problemas reales, varios ARREGLADOS hoy

| # | Hallazgo | Estado |
|---|---|---|
| 1 | AVAV fuera de la mesa: el goteo la liberó el 27-12 (titular de opinión) y el monitor de noticias la re-cerró con el MISMO titular; con la firma ya vista, quedaba trabada hasta el próximo deep | ARREGLADO 1e7b7c2 + AVAV re-liberada |
| 2 | "noticia material" no contaba como EVENTO → la revalidación por cadencia iba a DESCARTAR el deep de CARR ("solo por datos") y quedaba trabada para siempre | ARREGLADO 1e7b7c2 |
| 3 | SNG.DE: acciones=1.0 (relleno del pack) → el PM veía ret_esp 39% y bull 20x. Con 8,9M acciones reales: −2,9%, RECORTE | Guarda f8806d1; corrección del dato ESPERA OK del operador (salto >2x) |
| 4 | SMCI: alerta del Auditor (alta) abierta con premisa falsa (~$36/9%); la ficha ya convierte la preferida (E[V] $45,37; con ATM completo $44,43 / 17,1%). El recálculo del PM del 27-12 sí contó la caja dos veces | Nota verificada agregada a las alertas del PM |
| 5 | El input no dice qué instrumentos convierte el puente → PM y Auditor contaron la dilución de SMCI dos veces (en sentidos opuestos) | PROPUESTA: una línea determinista por ficha |
| 6 | Input de 645 KB (406 KB el 23-12): cada ficha aparece 3 veces; 403 líneas "ⓘ Verificador" (121 iguales); FLAGS al final; la alerta alta en la línea 1426 | Diseño de escala (enero) — conviene adelantarlo |
| 7 | Riesgo conjunto sin factor Brasil/EM; "idiosincrático" tratado como un supuesto que falla en bloque | Pendiente |
| 8 | "TUS PEDIDOS DE DEEP" muestra DLO e INTR EN_REVISION mientras están VIGENTE | Pendiente (estado viejo en el packet) |
| 9 | NO_VERIFICABLE "queda para el operador" pero nada se lo avisa (SNG.DE esperaba desde el 25-12) | Pendiente |

## 3. Sus decisiones — REGULAR

Lo que hace bien (verificado): lee bien los números, cubre toda la cabeza de la mesa, evita los temáticos que las
fichas valúan caros (OKLO −10,9%, LEU −8,4%, MP −9,2%, RKLB −6,0% de retorno esperado), distingue cartera deseada de
ejecutable (cupo semanal).

Lo que no (hechos del ledger):
- **La vara se mueve sin dato nuevo.** 24-12 dice explícito: entra con ≥5 pp sobre caja y bear ≤−40%, o ≥9 pp con bear
  ≤−60%. 25-12 saca VLX.L (10,9%/−33%), que la pasaba. 27-12 vende 0522.HK (9,8%/−36%), que la pasaba y que había
  comprado el 24-12. AG1: "precio de entrada $16,14" el 23-12, compra a $16,90 el 24-12 sin dato nuevo.
- **Tamaños incoherentes entre sí.** DLO (19,5%/−19%) le gana a INTR (16,5%/−44%) en las dos dimensiones y pesa menos;
  MKSI (13,8%/−36%) le gana a AG1 (13,7%/−58%) y pesa la mitad. CSU: una acción = 1,9% del NAV (11% no es ejecutable).
- **Con el Auditor casi siempre achica** (conteo de la revisión: 10 objeciones bajaron un tamaño o sacaron un nombre,
  2 lo subieron). Cada "vara distinta" se resuelve alineándose a la más dura.
- **Caja ~70%:** ~10 pp son el cupo semanal; sus usos fechados cubren 14-19 pp → el resto es residuo bien redactado.
- **Mandato:** solo ~23% de lo invertido (ICHR, SMCI, IREN, MKSI: 7% del NAV) está en industrias del futuro; el resto es
  software VMS (CSU), banco brasileño (INTR), pagos LatAm (DLO), autos usados (AG1), biocida marino (ITECH); las compras
  deseadas suman quesos (SAVE.PA) y detección de fugas (WATR.L).

Lo que el input le impone (verificado):
- 32 de 92 fichas con la misma terna de probabilidades (bear 30 / base 50 / bull 20); mediana del bull 2,2x el precio;
  máximo entre vigentes 5,3x (IREN). Ni un PM perfecto encuentra ahí una cola de 10x.
- 65 de 92 fichas "satélite" y el prompt pide tamaño "coherente con la clasificación" → empuja al 1,5-3%.

## 4. Decisiones del operador (no son bugs)

1. **Criterio de tamaño.** Hoy el PM filtra por la cola de cada nombre (su vara propia, más dura que la regla de 2%
   que sacamos en B). La revisión propone presupuesto de pérdida a nivel cartera (peso × bear) en lugar de filtro por
   nombre. Es texto del prompt.
2. **Estabilidad del criterio.** Que el PM declare su vara una vez por corrida y el Auditor la haga cumplir en las dos
   direcciones (también cuando un nombre la pasa y no está).
3. **Clase "satélite"** como tope implícito de tamaño (65/92).
4. **Escenarios del Analista** (plantilla 30/50/20, bulls de 2x): la hipótesis "el PM no ve el alpha futuro" empieza en
   la ficha, no en el PM.
5. **Mandato:** ¿la cartera de calidad/valor global (77% fuera de industrias del futuro) es lo que se quiere?

## 5. Verificaciones propias (consola)

- SMCI: E[V] con la preferida $45,37 (17,9%); sin ella $55,34; con ATM completo $44,43 (17,1%), bear −59,7%.
- SNG.DE con 8.896.527 acciones: E[V] $45,14, −2,9%, bear −100%, RECORTE.
- AVAV: firma actual = firma ya liberada (b2e4fbdbce4e) → fuera del mantenimiento; confirmado el bucle.
- Plantilla de probabilidades, clases y múltiplos del bull: recontados sobre `fichas_v2.json`.
