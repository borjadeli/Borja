"""Backtest (event study) de las señales de smart money — doc 90 §7. $0 de LLM (solo EDGAR + precios).

¿La compra OPORTUNISTA de insiders / el SC 13D predicen retorno? Reconstruye los eventos point-in-time (fecha del
filing) y mide el retorno forward en EXCESO sobre un benchmark (sector/size) a 30/90/180/365 días. Es la métrica NO
circular que pidieron las 3 IAs (no 'llegó a zona de compra', que mide alineación con BORJA, no alpha).

Limitación v1 (honesta): `get_recent_filings` lee la ventana "recent" de EDGAR (~1 año / últimos ~1000 filings), así
que el estudio cubre esa ventana. Ir más atrás (shards históricos de submissions) es un follow-up. Con 190 nombres y
pocos eventos de 13D, el n inicial es chico → mide utilidad OPERATIVA, no significancia de alpha de largo plazo (IA2).

Uso:
  .venv/bin/python -m ops.backtest_smart_money --sample 40 --anios 2 --benchmark IWM --min-usd 100000
  .venv/bin/python -m ops.backtest_smart_money --todos            # todo el universo (lento: red EDGAR + precios)
"""
from __future__ import annotations

import argparse
import json
from datetime import date
from pathlib import Path

from backend.agentes.event_study import EventoSenal, estudiar_eventos, formatear_resumen
from backend.services import edgar, market_data

_PERIODO = {1: "2y", 2: "2y", 3: "5y", 4: "5y", 5: "5y"}   # precio: cubrir el evento + 365d forward


def _eventos_insider(ticker: str, *, dias: int, min_usd: float) -> list[EventoSenal]:
    """Un evento por Form 4 con compra OPORTUNISTA (discrecional, no 10b5-1) a mercado ≥ `min_usd`. Point-in-time:
    la fecha del evento es la del FILING (cuándo fue público)."""
    out: list[EventoSenal] = []
    for f in edgar.get_recent_filings(ticker, tipos=("4",), dias=dias):
        xml = edgar._fetch_text(edgar._form4_raw_xml_url(f.url))
        if not xml:
            continue
        opp = sum(tx["usd"] for tx in edgar._parse_form4(xml) if tx["usd"] > 0 and not tx.get("planificada"))
        if opp >= min_usd:
            out.append(EventoSenal(ticker.upper(), f.fecha.date(), "insider_oportunista", round(opp, 2),
                                   nota=f"${opp:,.0f} discrecional"))
    return out


def _eventos_activismo(ticker: str, *, dias: int) -> list[EventoSenal]:
    """Un evento por SC 13D/13G (cada filing = un cruce/enmienda). 13D y 13G se estudian por separado. Pide AMBAS
    etiquetas EDGAR ("SC 13.." y "SCHEDULE 13.."): los filings recientes vienen como "SCHEDULE ..." (ver activismo.py)."""
    from backend.agentes.activismo import _TIPOS_EDGAR_13
    out: list[EventoSenal] = []
    for f in edgar.get_recent_filings(ticker, tipos=_TIPOS_EDGAR_13, dias=dias):
        t = (f.tipo or "").upper().replace(" ", "").replace("SCHEDULE", "SC")
        tipo = "sc_13d" if t.startswith("SC13D") else "sc_13g"
        out.append(EventoSenal(ticker.upper(), f.fecha.date(), tipo, 0.0, nota=f.tipo))
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description="Event study de smart money (doc 90 §7)")
    ap.add_argument("--sample", type=int, default=40, help="cuántos nombres del universo tomar (0 = todos)")
    ap.add_argument("--todos", action="store_true", help="todo el universo (equivale a --sample 0)")
    ap.add_argument("--anios", type=int, default=2, help="ventana de filings/precio (1-5)")
    ap.add_argument("--benchmark", default="IWM", help="ETF de control (sector/size); default IWM (small caps)")
    ap.add_argument("--min-usd", type=float, default=100_000, help="piso de compra oportunista para contar evento")
    ap.add_argument("--out", default=None, help="ruta del jsonl de salida (default data/corridas/backtest_smart_money.jsonl)")
    args = ap.parse_args()

    from backend.seleccion.universo import tickers_vivos
    tickers = tickers_vivos()
    if not args.todos and args.sample > 0:
        tickers = tickers[:args.sample]
    dias = max(1, args.anios) * 365
    periodo = _PERIODO.get(max(1, min(5, args.anios)), "2y")
    print(f"Event study smart money · {len(tickers)} nombres · ventana {args.anios}a · control {args.benchmark}")

    control = market_data.historico_diario(args.benchmark, period=periodo)
    if not control:
        print(f"⚠️  sin precios del control {args.benchmark} — no se puede medir exceso. Aborto.")
        return

    eventos: dict[str, list[EventoSenal]] = {"insider_oportunista": [], "sc_13d": [], "sc_13g": []}
    precios_por_tk: dict[str, dict] = {}
    for i, tk in enumerate(tickers, 1):
        try:
            evs = _eventos_insider(tk, dias=dias, min_usd=args.min_usd) + _eventos_activismo(tk, dias=dias)
        except Exception as e:  # noqa: BLE001 — un nombre que falla no frena el barrido
            print(f"  [{i}/{len(tickers)}] {tk}: EDGAR falló ({e})")
            continue
        if not evs:
            continue
        precios = market_data.historico_diario(tk, period=periodo)
        if not precios:
            print(f"  [{i}/{len(tickers)}] {tk}: {len(evs)} eventos pero SIN precios → se descartan")
            continue
        precios_por_tk[tk.upper()] = precios
        for ev in evs:
            eventos[ev.tipo].append(ev)
        print(f"  [{i}/{len(tickers)}] {tk}: {len(evs)} eventos")

    print("\n" + "=" * 70 + "\nRESULTADO — retorno forward en EXCESO sobre el control\n" + "=" * 70)
    resumenes = []
    for tipo, evs in eventos.items():
        if not evs:
            print(f"[{tipo}] 0 eventos en la ventana")
            continue
        r = estudiar_eventos(evs, precios_por_tk, control)
        resumenes.append(r)
        print(formatear_resumen(r) + "\n")

    out = Path(args.out) if args.out else (Path(__file__).resolve().parent.parent / "data" / "corridas"
                                           / "backtest_smart_money.jsonl")
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8") as fh:
        fh.write(json.dumps({"corrida": date.today().isoformat(), "nombres": len(tickers), "anios": args.anios,
                             "benchmark": args.benchmark, "min_usd": args.min_usd}, ensure_ascii=False) + "\n")
        for tipo, evs in eventos.items():
            for ev in evs:
                fh.write(json.dumps({"ticker": ev.ticker, "fecha": ev.fecha.isoformat(), "tipo": ev.tipo,
                                     "monto_usd": ev.monto_usd, "nota": ev.nota}, ensure_ascii=False) + "\n")
    print(f"Eventos guardados en {out}  ·  benchmark={args.benchmark}")
    print("Nota: ventana EDGAR 'recent' (~1a). n chico = utilidad operativa, no significancia de alpha (IA2).")


if __name__ == "__main__":
    main()
