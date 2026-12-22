"""Backfill de FICHAS VIVAS desde el cache de dossiers (r9, doc 80 §F · P0). $0 de LLM; hits de red (XBRL +
precio) para los insumos del puente. Lo corre el operador en el server.

    .venv/bin/python -m ops.backfill_fichas            # todas las del cache
    .venv/bin/python -m ops.backfill_fichas OKLO MP    # puntuales (para probar)

Para cada dossier cacheado arma la ficha: reloj lento = escenarios/clase/falsador del dossier; reloj rápido =
puente/zonas calculados con acciones, deuda neta y precio ACTUALES. Escribe `data/fichas_v2.json`.
"""
from __future__ import annotations

import sys
from datetime import date

from backend.agentes import data_pack as dp
from backend.agentes.ficha_store import StoreFichas, backfill_fichas


def _datos_de_pack(ticker: str, *, as_of: date, cuello_fn=None) -> dict | None:
    """Insumos del puente desde el data pack: acciones (XBRL si está), deuda neta (deuda LP − liquidez), precio
    por acción EN USD (para extranjeras se deriva de market_cap/acciones, no el precio local), cuello y
    `conocido_hasta` (known_at más nuevo del XBRL). Best-effort."""
    try:
        pack = dp.ensamblar(ticker, as_of=as_of)
    except Exception:  # noqa: BLE001
        return None
    puntos = pack.puntos

    def _val(metric):
        return next((p.value for p in puntos if p.metric == metric and p.value is not None), None)

    # ACCIONES: normalmente XBRL (verificado), PERO si el feed diverge >25% (split no reflejado / dilución), se
    # usa el FEED (actual, post-split) y se marca datos_conflicted → la ficha NO es comprable sin re-verificar.
    # (El caso IESC: XBRL 19,9M pre-split vs feed 42,4M → la ficha daba falso COMPRA al duplicar el valor/acción.)
    shares = [p for p in puntos if p.metric == "shares_outstanding" and p.value]
    feed_sh = next((p.value for p in shares if "xbrl" not in (p.source.name or "").lower()), None)
    xbrl_sh_pt = next((p for p in shares if "xbrl" in (p.source.name or "").lower()), None)
    xbrl_sh = xbrl_sh_pt.value if xbrl_sh_pt else None
    # Un tag XBRL de acciones AÑEJO (known_at > ~450d) NO valida las acciones de hoy: el `dei:EntityCommonStock
    # SharesOutstanding` se actualiza en CADA 10-Q, así que un valor de hace años es un tag mal elegido (caso BELFB:
    # 2,17M fechado 2011-08-09 vs ~12,3M reales, por su estructura dual-class A/B). Se DESCARTA para no dejar que el
    # "feed_error_extremo" prefiera basura vieja sobre el feed actual y marque un conflicted espurio (operador 2026-12-17).
    if xbrl_sh_pt is not None and getattr(xbrl_sh_pt, "known_at", None):
        try:
            if (as_of - date.fromisoformat(str(xbrl_sh_pt.known_at)[:10])).days > 450:
                xbrl_sh = None
        except (ValueError, TypeError):
            pass
    # XBRL SUPERADO (caso IREN 2026-12-21): el dei:EntityCommonStockSharesOutstanding se actualiza en CADA 10-Q/10-K
    # (~90d + plazo de presentación). Si el último valor de companyfacts tiene >135 días, los filings posteriores lo
    # reportaron de otra forma —típicamente con un eje por CLASE de acción, que companyfacts NO trae (techo
    # estructural conocido)— y el conteo quedó VIEJO. IREN: XBRL 357,4M del 10-Q de may-26 vs 424,4M reales (portada
    # del 10-Q de nov-26, = feed) tras +50% de ATM. Usarlo inventaba un "conteo no reconciliado" y bloqueaba la ficha
    # aunque el deep ya había confirmado el conteo en la fuente primaria. Se descarta como ancla y se usa el feed, que
    # igual se contrasta abajo contra market_cap/precio (un feed de UNA sola clase sigue cayendo en conflicted). NO
    # aplica si la divergencia es absurda (>3x): ahí el feed es basura y manda el XBRL (caso SNDK).
    if xbrl_sh and feed_sh and xbrl_sh_pt is not None and getattr(xbrl_sh_pt, "known_at", None) \
            and max(feed_sh, xbrl_sh) / min(feed_sh, xbrl_sh) <= 3.0:
        try:
            if (as_of - date.fromisoformat(str(xbrl_sh_pt.known_at)[:10])).days > 135:
                xbrl_sh = None
        except (ValueError, TypeError):
            pass
    conflicted = bool(feed_sh and xbrl_sh and abs(feed_sh - xbrl_sh) / max(feed_sh, xbrl_sh) > 0.25)
    motivos: list[str] = []   # POR QUÉ queda conflicted (viaja a la ficha → el PM lo ve; 2026-12-21)
    notas_datos: list[str] = []   # reconciliaciones hechas que NO bloquean (viajan al PM como contexto)
    # CLASES RECONCILIADAS (2026-12-22, caso SYM): si el conteo XBRL es la SUMA DE CLASES de la portada del último
    # periódico y coincide (±3%) con market_cap/precio, el conteo está reconciliado por clase — que es justo lo que
    # pedía la re-audit dual-class del 17-12. Entonces la divergencia con el feed (que reporta UNA sola clase) y el
    # flag market_cap_no_reconcilia (que compara contra ese feed) están EXPLICADOS → no bloquean. SYM: A 130,8M +
    # V-1 71,4M + V-3 403,6M = 605,7M vs implícito 606,3M (0,1%).
    _mc_c = _val("market_cap")
    _p_c = next((p for p in puntos if p.metric == "precio" and p.value is not None), None)
    _impl_c = (_mc_c / _p_c.value if (_mc_c and _p_c and _p_c.value
                                       and getattr(_p_c, "currency", "USD") in (None, "USD")) else None)
    clases_ok = bool(xbrl_sh and xbrl_sh_pt is not None and _impl_c
                     and "suma de clases" in (getattr(xbrl_sh_pt.source, "name", "") or "")
                     and abs(_impl_c - xbrl_sh) / _impl_c <= 0.03)
    if conflicted and clases_ok:
        conflicted = False
        notas_datos.append(f"conteo de acciones reconciliado por CLASE: portada {xbrl_sh/1e6:,.1f}M "
                           f"({(getattr(xbrl_sh_pt, 'note', '') or '').split(' · ', 1)[-1]}) ≈ market cap/precio "
                           f"{_impl_c/1e6:,.1f}M; el feed ({feed_sh/1e6:,.1f}M) reporta una sola clase → se usa la suma")
    if conflicted:
        motivos.append(f"acciones feed ({feed_sh/1e6:,.1f}M) vs XBRL ({xbrl_sh/1e6:,.1f}M) difieren >25%")
    # DIVERGENCIA EXTREMA (>3x): un split normal no mueve las acciones 3-8x → casi seguro es ERROR DE FEED
    # (caso SNDK: feed 1.14B vs XBRL 142M = 8x). Preferir XBRL (auditado) para no valuar 8x mal; sigue conflicted
    # (no comprable hasta reconciliar). Las divergencias de split/dilución reales (IESC 2x) NO entran acá.
    feed_error_extremo = bool(feed_sh and xbrl_sh and max(feed_sh, xbrl_sh) / min(feed_sh, xbrl_sh) > 3.0)
    # Balance desactualizado (8-K 2.01/2.03/1.01 post-XBRL): deuda/acciones del pack posiblemente vencidas
    # (adquisición/deuda fuera de companyfacts) → también NO comprable sin reconciliar (hallazgo IESC/DBM).
    # P0.5 (doc 91): flags de VALUACIÓN ROTA (market cap que no reconcilia con precio×acciones, o escala errada)
    # → datos_conflicted. IA2: la falta de reconciliación del equity debe BLOQUEAR la valuación/compra (caso GLXY).
    _duros = {"flag_balance_desactualizado", "flag_market_cap_no_reconcilia", "flag_market_cap_escala"}
    _flags = sorted({p.metric for p in puntos if p.metric in _duros})
    if clases_ok and "flag_market_cap_no_reconcilia" in _flags:
        _flags.remove("flag_market_cap_no_reconcilia")     # explicado por la reconciliación por clase (arriba)
    # UN motivo por flag (2026-12-22): la ficha puede dar por reconciliado uno (p.ej. balance_desactualizado, si el
    # deep ya leyó esos 8-K) sin tocar los demás.
    for _fl in _flags:
        conflicted = True
        motivos.append(f"flags del pack: {_fl}")
    # 8-K duros posteriores al XBRL, ESTRUCTURADOS ("fecha|accession") → la ficha chequea si el deep ya los cubrió.
    _bal = next((p for p in puntos if p.metric == "flag_balance_desactualizado"), None)
    balance_8k = [{"fecha": r.partition("|")[0], "accn": r.partition("|")[2]}
                  for r in (getattr(_bal, "input_refs", None) or []) if "|" in r]
    if feed_error_extremo or clases_ok:
        # divergencia absurda → el feed es basura, confiar en el XBRL auditado; o conteo reconciliado por clase (SYM)
        # → la suma de la portada es el total, aunque otro flag (p.ej. balance) deje la ficha conflicted.
        acciones = xbrl_sh or feed_sh
    else:
        acciones = feed_sh if conflicted else (xbrl_sh or feed_sh)
    if not acciones:
        return None
    # Conciliación DUAL-CLASS (auditoría 2026-12-17, IA1+IA2): el feed suele reportar shares_outstanding de UNA
    # sola clase (caso BELFB: Clase B 12,3M) mientras que market_cap refleja el TOTAL económico (A+B). Si
    # market_cap/precio (las acciones que implica el propio feed) diverge >3% del conteo elegido, se usa ese total
    # implícito → el EV y el valor/acción dejan de sobreestimar (bug del fix anterior, que dividía por solo la
    # Clase B e inflaba el valor/acción ~17%). Solo aplica a USD con precio de feed real: para extranjeras el precio
    # se DERIVA de market_cap/acciones más abajo, así que ahí la división sería circular y no dispara.
    _mc = _val("market_cap")
    _p0 = next((p for p in puntos if p.metric == "precio" and p.value is not None), None)
    if (_mc and _p0 and _p0.value and getattr(_p0, "currency", "USD") in (None, "USD")):
        _implied = _mc / _p0.value
        if _implied > 0 and abs(_implied - acciones) / _implied > 0.03:
            motivos.append(f"conteo de acciones no reconciliado: market_cap/precio implica {_implied/1e6:,.1f}M vs "
                           f"{acciones/1e6:,.1f}M del conteo ({abs(_implied - acciones) / _implied:.0%}; ¿dual-class "
                           f"o conteo XBRL viejo?) → se usó el implícito")
            acciones = _implied          # total económico implícito (evita sobreestimar el EV/valor-por-acción)
            # Re-audit dual-class (IA1+IA2, 2026-12-17): market_cap/precio es una APROXIMACIÓN del total, NO la
            # reconciliación real por clase (sumar dei:EntityCommonStockSharesOutstanding de cada clase). Que diverja
            # >3% es una SEÑAL de que el conteo no está reconciliado → conflicted (EN_REVISION, no comprable) hasta
            # confirmar las clases, en vez de sustituir en silencio y presentar la ficha como limpia.
            conflicted = True
    # re-audit IA1 §2 (P0): consumir la `deuda_neta` ÚNICA que emite el data pack (misma deuda total que el EV,
    # incluye la corriente). Fallback al cálculo viejo solo si el pack no la trae (datos incompletos / 2ª clase).
    liquidez = _val("liquidez")
    deuda_neta = _val("deuda_neta")
    if deuda_neta is None:
        # re-audit IA2 ronda 3: el fallback usa `deuda_total` (incluye la corriente, misma deuda que el EV), NO
        # long_term_debt (que la omite y reintroduce el bug de B). Último recurso: long_term_debt. Si falta un insumo
        # MATERIAL (deuda o liquidez) se sustituiría por 0 → NO es valuación limpia → conflicted (IA1 ronda 3).
        deuda = _val("deuda_total")
        if deuda is None:
            deuda = _val("long_term_debt")
        if deuda is None or liquidez is None:
            conflicted = True
            motivos.append("deuda o liquidez AUSENTE en el pack (se sustituiría por 0)")
        deuda_neta = (deuda or 0.0) - (liquidez or 0.0)
    # PRECIO EN USD para el puente: el feed deja el precio por acción en MONEDA LOCAL (extranjeras), pero el
    # puente/zona razona en USD (deuda/caja/market_cap ya son USD). Si se comparaba el precio local (p.ej. HKD 83
    # de ASMPT) contra un target por acción en USD (~$14), la zona daba SALIDA ESPURIA. Para no-USD se usa el
    # precio por acción en USD = market_cap(USD)/acciones. Domésticas (USD) quedan idénticas.
    p_precio = next((p for p in puntos if p.metric == "precio" and p.value is not None), None)
    precio = p_precio.value if p_precio else None
    mc_usd = _val("market_cap")
    if p_precio is not None and getattr(p_precio, "currency", "USD") not in (None, "USD") and mc_usd and acciones:
        precio = mc_usd / acciones
    knowns = [p.known_at for p in puntos if p.known_at and "xbrl" in (p.source.name or "").lower()]
    conocido = max(knowns).isoformat() if knowns else None
    return {"acciones": acciones, "deuda_neta": deuda_neta, "caja": liquidez, "precio": precio,
            "datos_conflicted": conflicted, "motivos_conflicted": motivos,
            "notas_datos": notas_datos, "balance_8k_posteriores": balance_8k,
            "cuello": (cuello_fn(ticker) if cuello_fn else None), "conocido_hasta": conocido,
            "cobertura": "PARCIAL" if "." in ticker else "FULL"}


def main() -> int:
    from backend.agentes.orquestador import CacheDossiers, _CACHE_PATH
    cache = CacheDossiers(path=_CACHE_PATH).todos()
    pedidos = [t.upper() for t in sys.argv[1:]]
    if pedidos:
        cache = {tk: e for tk, e in cache.items() if tk.upper() in pedidos}
    if not cache:
        print("nada en el cache de dossiers (o los tickers pedidos no están)")
        return 1

    cuello_fn = None
    try:
        from backend.agentes.universo import cuello_primario
        from backend.database import session_scope
        _s = session_scope().__enter__()
        cuello_fn = lambda tk: cuello_primario(_s, tk)  # noqa: E731
    except Exception:  # noqa: BLE001 — sin mapa igual se arma la ficha (cuello None)
        pass

    hoy = date.today()
    print(f"backfill de fichas desde {len(cache)} dossiers (hits de red para el puente)…")
    store = StoreFichas()
    fichas = backfill_fichas(cache, store=store,
                             datos_fn=lambda tk: _datos_de_pack(tk, as_of=hoy, cuello_fn=cuello_fn), hoy=hoy)
    print(f"escritas {len(fichas)} fichas en data/fichas_v2.json\n")
    print(f"{'ticker':10}{'clase':14}{'precio':>9}{'compra':>9}{'zona':>10}  estado")
    for f in sorted(fichas, key=lambda x: x.ticker):
        g = f.gatillos
        lat = f.latido
        print(f"{f.ticker:10}{f.clase_d4:14}{(f.puente.precio if f.puente else 0):>9.2f}"
              f"{(g.compra if g and g.compra else 0):>9.2f}{(lat.zona if lat else '—'):>10}  {f.estado}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
