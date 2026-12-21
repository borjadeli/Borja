"""Test de anclaje al precio (auditoría tanda 2, punto 10 — IA2): ¿los escenarios del Analista salen pegados al precio?

IA2 vio cuatro fichas esperando 6,8-8,0%/año, justo debajo del piso de 8%, y a ICHR cambiar por completo sus
escenarios entre corridas con el E[V] casi igual → "puede ser anclaje al precio; testearlo con escenarios armados sin
ver el precio". Este harness lo hace DENTRO del sistema:

  preparar  → por ticker, el input EXACTO del Turno 1 del Analista (mismo código que el goteo: `capturar_input_t1`)
              armado con un pack CIEGO: sin precio ni nada que derive de él (market cap, EV, múltiplos, FCF yield,
              rango de 52 semanas, ADV), siguiendo el linaje (`inputs`) de cada DataPoint. + `brief.md` para el agente.
  comparar  → lee `escenarios_ciego.json` de cada carpeta, los pasa por el MISMO motor de la ficha
              (`calcular_puente`, con la deuda/acciones/dilución/instrumentos de la ficha) al precio DEL DÍA DEL DEEP
              original, y compara E[V] ciego vs E[V] de la ficha.

Lectura: si la ficha está anclada, su E[V]/P queda más cerca de 1 (y menos disperso) que el ciego. Si el ciego cae
cerca del original (|Δ log E[V]| chico), no hay evidencia de anclaje. n chico = humo, no prueba.

Uso:  .venv/bin/python -m ops.medir_anclaje preparar --tickers ICHR,MKSI,LMND,BELFB
      .venv/bin/python -m ops.medir_anclaje comparar [--dir data/anclaje/AAAA-MM-DD]
"""
from __future__ import annotations

import argparse
import json
import math
import re
import statistics as st
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent / "data" / "anclaje"

# lo que revela el precio directamente; el resto sale del linaje
_PRECIO = {"precio", "max_52s", "min_52s", "caida_desde_maximo", "adv_30d_usd", "market_cap", "enterprise_value",
           "fcf_yield"}
_PATRON_PRECIO = re.compile(r"^ev_|reverse|t_star|implied|implicit|exige|burden|upside|precio", re.I)


def pack_ciego(pack):
    """Copia del pack SIN el precio ni ningún dato que dependa de él (transitivo por `inputs`)."""
    fuera = {p.metric for p in pack.puntos if p.metric in _PRECIO or _PATRON_PRECIO.search(p.metric)}
    cambio = True
    while cambio:                                     # clausura: un derivado de un derivado del precio también sale
        cambio = False
        for p in pack.puntos:
            if p.metric not in fuera and any(i in fuera for i in (p.inputs or [])):
                fuera.add(p.metric)
                cambio = True
    return pack.model_copy(update={"puntos": [p for p in pack.puntos if p.metric not in fuera]}), sorted(fuera)


_BRIEF = """# Test de anclaje — escenarios SIN ver el precio ({tk})

Sos el Analista de BORJA. Armá los escenarios bull/base/bear de **{tk}** con el método de siempre
(system = `prompts/analista_metodo.md`; user = `input_ciego.md` de esta carpeta), con UNA diferencia:
**no tenés que conocer el precio de la acción ni su capitalización.**

- No busques la cotización, el market cap, el EV, los múltiplos actuales, los precios objetivo de analistas ni
  "lo que descuenta el precio". Si en una página los ves de reojo, NO los uses y anotalo en `notas_ciego.md`.
- Del método, OMITÍ la sección "Valuación que exige el precio" y el chequeo de trayectoria del precio. El chequeo
  del bear contra la peor valuación histórica hacelo con múltiplos históricos PUBLICADOS (EV/ventas o P/B del valle),
  sin la cotización de hoy.
- Sí podés investigar el negocio con web y filings (como en un deep), y anclar el múltiplo de salida en
  COMPARABLES y en la historia del propio negocio (no en el múltiplo al que cotiza hoy).
- No leas el dossier/ficha/memo previos de {tk} (data/cache_dossiers_v2.json, data/fichas_v2.json,
  data/memos_turno1/, data/goteo/, data/corridas/, data/exports/, data/anclaje/ de otros tickers) NI el historial de
  git (`git log`/commits: los mensajes citan retornos de fichas — contaminó el ciego de LMND del 2026-12-21). Los
  ejemplos numéricos de `prompts/analista_metodo.md` son ilustrativos: no los uses como dato de {tk}.
- Salida: `escenarios_ciego.json` en esta carpeta = lista de 3 objetos con el mismo formato de `escenarios` del
  schema del Dossier: nombre, metrica_terminal (USD), tipo_metrica, multiplo_salida, anios, prob,
  fcf_cumulative, new_equity_proceeds, new_equity_shares, new_debt, debt_repaid, distributions,
  buyback_shares. Las tres prob suman 1 y comparten horizonte. + `notas_ciego.md` con el razonamiento breve.
- No edites código, no commitees, no corras la ingesta.
"""


def preparar(tickers: list[str], *, hoy: date | None = None, capturar=None) -> Path:
    from backend.agentes import data_pack as dp
    hoy = hoy or date.today()
    base = RAIZ / hoy.isoformat()
    for tk in tickers:
        d = base / tk
        d.mkdir(parents=True, exist_ok=True)
        pack = dp.ensamblar(tk, as_of=hoy)
        ciego, fuera = pack_ciego(pack)
        if capturar is None:
            from unittest import mock

            from backend.agentes import goteo
            with mock.patch.object(dp, "ensamblar", lambda *a, **k: ciego):
                _sys, user = goteo.capturar_input_t1(tk, hoy=hoy)
        else:
            _sys, user = capturar(tk, ciego)
        (d / "input_ciego.md").write_text(user, encoding="utf-8")
        (d / "brief.md").write_text(_BRIEF.format(tk=tk), encoding="utf-8")
        (d / "excluidos.json").write_text(json.dumps(fuera, ensure_ascii=False), encoding="utf-8")
        print(f"{tk}: {d}  ({len(fuera)} datos de precio excluidos)")
    return base


def _precio_al(ticker: str, dia: str, precio_hoy: float, hist_fn=None) -> float | None:
    """Precio del día del deep, en la MISMA unidad que el precio de la ficha (escala por el cierre)."""
    if hist_fn is None:
        from backend.services.market_data import get_price_history as hist_fn
    h = hist_fn(ticker, period="2y") or []
    closes = {str(r["date"].date() if hasattr(r["date"], "date") else r["date"])[:10]: r.get("close")
              for r in h if r.get("date") is not None and r.get("close")}
    if not closes:
        return None
    previos = [d for d in sorted(closes) if d <= dia]
    if not previos:
        return None
    return precio_hoy * closes[previos[-1]] / closes[sorted(closes)[-1]]


def comparar(base: Path, *, fichas=None, hist_fn=None) -> list[dict]:
    from backend.agentes.ficha import EscenarioF, calcular_puente
    if fichas is None:
        from backend.agentes.ficha_store import StoreFichas
        fichas = StoreFichas().todos()
    filas = []
    for d in sorted(p for p in base.iterdir() if p.is_dir()):
        tk, arch = d.name, d / "escenarios_ciego.json"
        f = fichas.get(tk)
        if not arch.exists() or f is None or f.puente is None:
            print(f"{tk}: {'sin escenarios_ciego.json' if not arch.exists() else 'sin ficha con puente'}")
            continue
        p_deep = _precio_al(tk, str(f.fecha_deep)[:10], f.puente.precio, hist_fn)
        if not p_deep:
            print(f"{tk}: sin precio del día del deep")
            continue
        campos = set(EscenarioF.__dataclass_fields__)
        esc = [EscenarioF(**{k: v for k, v in e.items() if k in campos}) for e in json.loads(arch.read_text())]

        def _puente(escenarios):
            r = calcular_puente(escenarios, precio=p_deep, deuda_neta=f.deuda_neta or 0.0, acciones=f.acciones,
                                dilucion_total=f.dilucion_total or 0.0, clase=f.clase_d4 or "sin_clasificar",
                                instrumentos=f.instrumentos or None)
            return r[0] if r else None
        ciego, orig = _puente(esc), _puente(f.escenarios)
        if ciego is None or orig is None:
            print(f"{tk}: el motor no pudo valuar ({'ciego' if ciego is None else 'original'})")
            continue
        filas.append({"ticker": tk, "fecha_deep": str(f.fecha_deep)[:10], "precio_deep": round(p_deep, 4),
                      "ev_orig": round(orig.e_v, 4), "ev_ciego": round(ciego.e_v, 4),
                      "r_orig": round(orig.retorno_esperado, 4), "r_ciego": round(ciego.retorno_esperado, 4),
                      "delta_log_ev": round(math.log(ciego.e_v / orig.e_v), 3) if orig.e_v > 0 and ciego.e_v > 0
                      else None})
    for x in filas:
        print(f"{x['ticker']:8} P_deep {x['precio_deep']:>9.2f} · E[V] ficha {x['ev_orig']:>9.2f} "
              f"(r {x['r_orig'] * 100:5.1f}%) · E[V] ciego {x['ev_ciego']:>9.2f} (r {x['r_ciego'] * 100:5.1f}%) · "
              f"Δlog {x['delta_log_ev']}")
    if len(filas) >= 2:
        lo = [math.log(x["ev_orig"] / x["precio_deep"]) for x in filas if x["ev_orig"] > 0]
        lc = [math.log(x["ev_ciego"] / x["precio_deep"]) for x in filas if x["ev_ciego"] > 0]
        print(f"\nE[V]/P (log): ficha media {st.mean(lo):+.2f} sd {st.pstdev(lo):.2f} · "
              f"ciego media {st.mean(lc):+.2f} sd {st.pstdev(lc):.2f}  (n={len(filas)}: humo, no prueba)")
        print("Anclaje sugerido si el ciego es MÁS disperso y/o está corrido respecto de la ficha.")
    (base / "resultado.json").write_text(json.dumps(filas, ensure_ascii=False, indent=1), encoding="utf-8")
    return filas


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("preparar")
    a.add_argument("--tickers", required=True)
    b = sub.add_parser("comparar")
    b.add_argument("--dir", default=None)
    args = ap.parse_args()
    if args.cmd == "preparar":
        preparar([t.strip().upper() for t in args.tickers.split(",") if t.strip()])
    else:
        base = Path(args.dir) if args.dir else max(p for p in RAIZ.iterdir() if p.is_dir())
        comparar(base)


if __name__ == "__main__":
    main()
