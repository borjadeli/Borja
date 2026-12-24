# Devolución IA1 × IA2 — auditoría de la capa de decisión (PM + Auditor + gate) — 23-12-2026

Paquete auditado: `auditoria_capa_decision_PM_2026-12-23.md` + anexos A/B/C (commit `ea543ad`). Las dos respondieron
por separado y sin ver mi pasada propia (privada, fuera del repo).

## 0. Qué dicen, en un párrafo cada una

**IA1:** "La caja de 85,5% es en buena parte un efecto del armado." La zona sigue decidiendo por tres vías: comprar
fuera de zona exige discutir la ficha y esperar no; el packet presenta solo a las que están en zona; y las guías de
tamaño dejan 2-3%. Hay errores de implementación chicos: el riesgo conjunto no llega al PM, la moneda de AG1.DE está
mal y la objeción ALTA final se pierde. Con las mismas fichas tendría cerca de 72% de caja.

**IA2 (28 hallazgos):** "BORJA todavía tiene un sesgo hacia la inacción" y "hay fallas de implementación que pueden
hacer que la cartera autorizada contradiga la voluntad del propio PM". Reprodujo en pruebas aisladas que una
repropuesta de "no operar" compra, que "mantener" vende o compra, que un peso inválido se vuelve orden y que un flag
genérico libera el límite de otra empresa. Corregiría el gate antes que los prompts. Tendría 76,5% de caja.

## 1. Verificación (contra el código del commit y el anexo B)

| Hallazgo | Quién | Resultado |
|---|---|---|
| La repropuesta pasa por el gate aunque el PM diga `operar_ahora=False` | IA2 6.1 | ✔ `orquestador_decision.py:257-261`. Las otras dos ramas lo respetan; esta no |
| "Mantener" con un peso distinto al actual compra o vende | IA2 6.2a | ✔ el gate decide por diferencia de peso (`:333-341`); evidencia real: INTR −4 acciones bajo "mantener" |
| Peso ausente → 0 (liquida); peso 3 → 1,0 (llega al tope de 20%) | IA2 6.2b | ✔ `pm.py:275` (`_clamp` antes de validar) |
| Una respuesta al flag genérico ("material_weakness") resuelve el de otro ticker | IA2 6.5 | ✔ `orquestador_decision.py:647` (`f not in resueltos`) |
| En `--solo-pm` el packet se arma antes de cargar los factores de las fichas, así que falta el RIESGO CONJUNTO; al Auditor nunca le llega `factores_por_ticker` | IA1 H4 = IA2 4.1 | ✔ `runner_semanal.py:478` contra `:547-550`; la llamada a `procesar` no pasa factores |
| La objeción ALTA de la 2ª ronda (DOJ) no llega a nadie | IA1 H8 | ✔ las alertas que leyó el PM a las 19:41 traen 4 avisos de piso y ninguna objeción |
| El gatillo de AG1.DE está en US$ sin moneda y el PM lo escribió en € | IA1 H3 = IA2 4.3 | ✔ la ficha guarda 16,6774 / 16,1386 en US$; el packet no imprime la moneda |
| `validar_ips` no es el gate (no ve clase, liquidez, factor ni flags) | IA1 H11 = IA2 6.3 | ✔ `pm.py:205` usa `ips.validar` |
| El recorte por banda se deshace cuando `max_por_factor` está activo | IA2 6.6 | ✔ `:444-447` escribe en `cand`, y `:474/:483` lo reconstruye desde `tras_red`. Hoy no afecta a nadie (ninguna posición > 20%) |
| La consola muestra la decisión inicial, no la final | IA2 6.8 | ✔ el runner devuelve `decision` (la 1ª); el log decía "SMCI 3%" con 2% autorizado |
| Las alertas de piso empujan al PM | IA1 H5 = IA2 2.1 | ✔ `:437-439` y el "INVARIANTE POST-TRADE: stubs sub-piso" llegan como alertas al PM y al Auditor |
| IREN: la disponibilidad de GPU 2.0 vence el 31-dic, enterrado en un párrafo; el dossier que ve el PM no imprime catalizadores | IA1 H10 = IA2 4.2/5.2 | ✔ anexo B l.1233; `_render_dossiers` no tiene catalizadores |
| La caja del paper devenga 0% y el packet dice 4,33% | IA2 2.3 | no re-verificado línea a línea (lo cita de `nav_engine.py:7-9`); consistente con lo conocido |

No re-verifiqué las pruebas sintéticas de IA2 corriéndolas; verifiqué el mecanismo en el código, que es el mismo.

## 2. Mi pasada propia contra las dos

| Mi hallazgo (privado) | IA1 | IA2 |
|---|---|---|
| H1: la referencia "bear ≤ ~2% del NAV" fija tamaños de 2-4% | ✔ lo encontró sola (H5) | ✔ (2.1), con un matiz válido: MKSI podía pesar 5% dentro de las dos guías → el tamaño no explica TODA la caja |
| H2: el packet presenta como "candidatas" solo a las que están en zona | ✔ (H2) | ✔ (1.2/1.3) |
| H3: convicciones del Analista uniformes y bajas | — | — → se descarta |
| H4: carga y novedades | ✔ (H10) | ✔ (4.2) |
| H5: el Auditor no ve el dossier | ✔ (H7) | ✔ (5.1/5.2) |
| H6: el piso de 5% contradice al 2% | ✔ | ✔ |

Lo que yo no vi: los bugs del gate (6.1, 6.2, 6.5, 6.6), el riesgo conjunto ausente, la moneda y la objeción perdida.

## 3. Dónde convergen (las dos, por separado)

1. **La zona sigue decidiendo.** Comprar fuera de zona exige "decir qué supuesto de la ficha está equivocado"; se
   puede aceptar la ficha y comprar a ese retorno. Esperar viene con un precio (el gatillo) que no se justifica.
2. **Una sola mesa**, sin partir en BANCA/RADAR, sin "[bajo 8%]" ni "ENTRAR", y sin la sensibilidad que aparece solo
   si cruza la zona.
3. **Las guías de tamaño funcionan como tabla** (2% de bear, 5% de piso, carril de 1,5-2,5%, REVIEW = no grande, más
   las alertas de piso del gate). Se reemplazan por: declarar cuánto cuesta el bear y por qué se acepta, y comparar con
   un peso menor y uno mayor.
4. **La caja no paga el mismo estándar.** El cierre "si no lo es, mantené" hace de la cartera actual el punto de
   partida. Mantener tiene que ser una alternativa más, y cada espera tiene que decir qué espera.
5. **El riesgo conjunto no llega** (bug).
6. **El Auditor** necesita el falsador, el porqué del tamaño, las red flags, los catalizadores y los escenarios de lo
   operado, más el contexto de la mejor alternativa. Tiene que mirar primero si el dossier ya trae el riesgo, objetar
   el número y no la omisión, y buscar en las dos direcciones.
7. **`validar_ips` tiene que ser el gate.**
8. **Carga:** catalizadores con fecha en lugar de observaciones repetidas; en las novedades, primero los filings.
9. **El caso:** las dos invertirían más y coinciden en lo grueso: CSU.TO de 7,5% a 10-11%, abrir MKSI 4%, SMCI 2%
   bien, ICHR quieto, APLD en 0 hasta el 10-Q. Difieren en IREN (IA1: esperar al 31-dic; IA2: 1,5%), AG1.DE (IA1 3%)
   y GNRC (IA1 3%). Y las dos ven que esperar a IREN por $0,155 ignora la fecha de la financiación.

**Solo IA1:** la objeción final perdida (H8); el Auditor solo empuja hacia abajo (H9: en las tres re-decisiones
documentadas el capital invertido bajó). **Solo IA2:** los bugs del gate que traducen mal la voluntad del PM; la caja
del paper al 0%; la asimetría de cuándo vuelve una objeción al PM (3.3); los falsadores que mezclan plazos (3.2).

## 4. Propuesta (criterio: lo mínimo que cambie decisiones; reemplazar antes que sumar)

**A. Bugs: el código no hace lo que decidió el PM o lo que le promete el prompt.** Chicos, con test cada uno:
1. La repropuesta respeta `operar_ahora=False` (6.1).
2. "Mantener", y "caja" sobre un ticker, conservan la posición exacta; solo comprar, aumentar, recortar o vender
   mueven el peso (6.2a).
3. Un peso ausente o fuera de rango en una orden que mueve capital deja la decisión incompleta (no se reinterpreta)
   (6.2b).
4. Los flags solo se resuelven con el identificador completo TICKER:flag (6.5).
5. Riesgo conjunto: las cargas de las fichas se cargan antes del packet y llegan como factores al Auditor (H4/4.1).
6. Las objeciones media y alta de la ronda final quedan en las alertas de la próxima corrida (H8).
7. Precios en US$ explícitos en el packet, y una alerta puntual al PM sobre el "€16,14" de AG1.DE (H3).
8. El runner devuelve la decisión final (6.8) y el recorte por banda no se deshace (6.6).

**B. Textos y packet (las dos convergen; son prompts y reglas de tamaño = decisión del operador):**
1. Zona = dato: se puede aceptar la ficha y comprar; si se espera, decir qué hecho con fecha o qué precio propio
   (texto de IA1 H1).
2. Tamaño: salen el ~2% de bear por nombre, el piso de 5%, el carril y "REVIEW no grande", con sus alertas en el
   gate. Entra "declarar el costo del bear y comparar con menos y con más" (IA1 H5 + IA2 2.1). `peso_min_nombre` lo
   decide el operador.
3. Caja: cerrar con "mantener es una alternativa más", y cada espera como acción propia con su falsador (IA1 H6).
4. Una sola mesa en el packet (menos código que hoy).
5. Auditor: el contexto de lo operado y de la mejor alternativa; "mirá primero si el dossier lo trae"; buscar en las
   dos direcciones (IA1 H7/H9 + IA2 5.1/5.2).
6. Catalizadores con fecha en el dossier que ve el PM; en novedades, filings primero y hasta 2 titulares.
7. `validar_ips` = el gate real (requiere reordenar el runner igual que A5).

**C. Medir:** repetir el PM con las fichas congeladas después de A+B (~$3) y ver si cambian las esperas (IREN, MKSI,
AG1.DE) y los tamaños. No se ejecuta la cartera de ninguna IA: decide el PM.

**Diferido:** el tope por clase que usa la etiqueta del Analista (decisión del operador), la caja del paper al 0%,
la exención residual de ETF (hoy la bloquea el candado), los controles de verificación por verbo (6.4), los datos
ausentes (6.7), las sesiones y la rotación (6.8) y los rótulos de "sin acción" (6.9).

## 5. Aplicado y medido (24-12)

- **A = a268564** (8 bugs, con test) y **B = 56a00e4** (zona = dato, sin guías de tamaño ni piso, una sola mesa, caja
  hacia adelante, esperas como acción con falsador, Auditor con contexto y en las dos direcciones, catalizadores en el
  dossier, validar_ips = gate real). El piso de 5% (`peso_min_nombre`) salió del IPS. Suite 1863 verde.
- El despertar automático del 23-12 21:58 UTC ya corrió con A en disco (sin el US$): CSU 7,5→10%, IREN 1,5%, "mantener"
  de INTR sin vender; las objeciones de la ronda final quedaron en alertas.
- **C (24-12 20:12 UTC, --solo-pm real, $3,2):**

  | | 23-12 21:58 (A) | 24-12 20:12 (A+B) |
  |---|---|---|
  | Caja autorizada | 81,5% | 71,4% (72,9% ejecutada, ver CSU) |
  | Compras / aumentos | CSU 10%, IREN 1,5% | INTR 3→4,5%, AG1.DE 3%, GNRC 2,5%, 0522.HK 2%, CSU 11% (sin ejecutar) |
  | Esperas declaradas como acción | 1 (AG1.DE) | 4 (EXE, TMDX, APLD, MKSI) |
  | Auditor | 3 objeciones contra lo comprado | 1ª ronda: 1 contra una ESPERA (0522.HK, el PM la aceptó) + 2 contra compras; final: 3 media (AG1/GNRC/CSU: esperar el dato de ene-mar) → alertas |

  Lo que funcionó: el PM usó la línea de caja hacia adelante (~7,4% vs 6,5%), validar_ips coincidió con el gate
  (deseada = autorizada), ninguna alerta de piso, el Auditor objetó en las dos direcciones.
  A vigilar: el PM se armó su propia vara ("prima ≥5 pp con bear ≤−40%, ≥9 pp con bear ~−60%"). Es juicio del PM, no
  código, pero puede volverse una tabla si se repite en su memoria; GNRC entró en 4,97 pp, en el borde de su propia vara.
- **Hallazgos nuevos de C (sin aplicar, esperan OK):**
  1. **CSU no se ejecutó:** una acción de CSU.TO = ~1,9% del NAV y el paper redondea para abajo (acciones enteras) →
     autorizado 11%, queda 9,5% (lo mismo anoche con el 10%). Nadie le avisa al PM, que escribió "ejecuto CSU a 11%".
  2. **MKSI bloqueada por un falso positivo de la verificación ciega:** `adquisicion_posterior` es FAIL (material)
     salvo que la referencia traiga `adquisicion_conocida`, y ese campo **nunca se completa** (`referencia_de_ficha`).
     El dossier de MKSI ya modela la venta de Ophir ($650M) en su tesis. Era el nombre que el PM eligió primero (y el
     que IA1 e IA2 compraban).
