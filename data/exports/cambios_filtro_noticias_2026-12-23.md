# Filtro de relevancia del monitor de noticias — 2026-12-23

Pedido del operador (22-12, respuesta "dale" a: "aceptar un titular solo si nombra el ticker o el nombre de la empresa").

## El problema
De las 73 alertas de prensa del log (`data/eventos_v2.jsonl`, hasta el 22-12) unas 20 eran de **otra empresa** y cada una
cerraba el candado de una ficha sana (EN_REVISION). La fuente principal del ruido NO era Google News sino el **RSS de Yahoo
por ticker**, que mezcla notas "relacionadas": SPXC bajo CARR, ERock bajo VST, Nvidia bajo SMCI/IREN/NBIS/CRWV, Marvell
bajo COHR/CRDO/LITE, Powell Industries bajo ENS. Google aportaba los parecidos (Hepsiburada para "HIMS stock").

Segundo hallazgo: **las fichas no tienen campo `nombre`**, así que el monitor siempre buscaba en Google "TICKER stock"
(nunca por nombre, aunque el código lo preveía).

## Qué cambió
| Dónde | Cambio |
|---|---|
| `backend/agentes/noticias_monitor.py` | `nombra_empresa`: un titular material cuenta solo si nombra el ticker (con mayúsculas; los de 1 letra exigen forma de ticker: `(S)`, `$S`, `NYSE: S`) o el nombre sin forma legal ("Ichor Holdings, Ltd." → "ichor"), o la primera palabra del nombre si es distintiva (≥4 letras y no genérica: "Marvell", "Centrus", "Hims"; NO "Powell", "Constellation", "Applied", "Super"). A los de Google se les saca el " - Fuente" final. Aplica a las DOS fuentes. |
| idem | `cargar_nombres`: nombre de cada ficha desde `nx_empresa` (borja.db) + razón social de la SEC + Yahoo para las que no tienen ninguno (extranjeras), con cache en `data/cache/nombres_empresa.json` (refresco a 30 días). Fuente caída ⇒ menos nombres, nunca error. |
| idem | `noticias_materiales(..., nombres=, descartados=)`: Google ahora busca `"Nombre" OR TICKER stock`. |
| `backend/services/news.py` | La consulta de Google se codifica (`quote_plus`): un nombre con "&" (Hims & Hers, Kulicke & Soffa) cortaba el parámetro. |
| `backend/services/edgar.py` | `get_company_title(ticker)` (mismo JSON cacheado que `get_cik`). |
| `backend/services/market_data.py` | `nombre_yahoo(ticker)` (meta del chart, sin crumb). |
| `ops/poller.py` | Pasa los nombres; imprime los titulares descartados y las fichas sin nombre. |

Tests: +12 en `tests/test_noticias_monitor.py` (5 existentes ajustados: usaban titulares que no nombran a la empresa; uno
—VST con un titular de NRG— afirmaba justamente el comportamiento corregido). Suite: 1776 verdes.

## Medición
**Sobre las 73 alertas del log:** 23 descartadas, 50 pasan. Descartadas (todas de otra empresa o sin nombrar a ninguna):
CARR←SPXC · CCJ←Centrus · COHR/CRDO/LITE←Marvell · CRWV/IREN/NBIS←Nvidia 10-Q · ENS←Powell · HIMS←Hepsiburada ·
LITE←"5 Crowded Hedge Fund Stocks" · MKSI←"Robust orders and new design wins" (Quantisnow, sin nombre) · MOD←ingeniero
de Boeing · MRVL←Semtech · MU←Sandisk · S←Arm y ←Kazakh billionaire · SMCI←Nvidia ×3 · VST←ERock · WOLF←informe de
mercado SiC · AVAV←"Eight regional companies named to Air Force propulsion contract" (sin nombre).
Todas las que pasan nombran a su empresa.

**En vivo (23-12 13:45Z, 58 fichas, sin escribir):** 0 pasan, 2 descartadas — SANM←TTM Technologies y CRDO←Astera Labs.
Sin el filtro ambas fichas habrían ido a EN_REVISION.

## Lo que se pierde (a sabiendas)
- Un titular material que NO nombra a la empresa (p.ej. "Eight regional companies named to Air Force propulsion contract")
  ya no cierra el candado. El 8-K por EDGAR sigue cubriendo lo material propio.
- Nombres de una sola palabra genérica ("Inter" de INTR, "Nova" de NVMI) siguen contando solos: el feed es por ticker y
  el riesgo es bajo; si aparecen falsos positivos, se agrega la regla.
- La lista de primeras palabras genéricas es una heurística: si una falta, el costo es un falso positivo como antes.

## Preguntas para auditar
1. ¿Alguna alerta descartada hoy era material para SU ficha? (mirar la lista de "descartado(s)" en el log del poller)
2. ¿Aparecen en /eventos alertas NOTICIA de otra empresa después del reinicio?
3. ¿Alguna ficha quedó "sin nombre de empresa" en el log? (hoy: ninguna de las 58)

## Qué mirar después del reinicio
1. Log del poller (corrida horaria): línea `📰 N titular(es) material(es) descartado(s) por no nombrar a la empresa` con la
   lista; NO debe aparecer `aviso: sin nombre de empresa`.
2. `/eventos`: las NOTICIA nuevas nombran a su empresa.
3. `data/cache/nombres_empresa.json`: AG1.DE, 3445.T, CSU.TO, LYC.AX con nombre (ya poblado en la corrida en seco).
