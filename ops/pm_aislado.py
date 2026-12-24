"""PM AISLADO — el mismo PM, sobre el mismo input del despertar, N veces, SIN efectos operativos.

Para medir (no decide nada): ¿cuánto varía el PM con las mismas fichas? Es la base de la prueba de repetibilidad
(enero 2027) y del experimento de formato para escalar (propuesta del 24-12, `data/exports/propuesta_escalar_pm_...`).

Cómo funciona: corre el despertar real (`ops.correr_semana_v2 --solo-pm`) hasta la llamada al PM; ahí llama al PM N
veces con exactamente los mismos argumentos (cada una es una conversación nueva) y CORTA antes del gate. No llega a
`procesar` → no escribe ledger de decisiones, paper, alertas, cola de deeps ni memoria. Lo único que persiste es el
costo de cada llamada (llm_calls, como cualquier llamada) y lo que se guarda en --out.

  .venv/bin/python -m ops.pm_aislado --solo-captura --out data/eval/pm_aislado/prueba   # $0: guarda el input y sale
  .venv/bin/python -m ops.pm_aislado --n 3 --out data/eval/pm_aislado/2027-01-xx        # ~$3 por decisión
  .venv/bin/python -m ops.pm_aislado --comparar data/eval/pm_aislado/2027-01-xx
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

_DATA = Path("data")
_IGNORAR = ("logs", "goteo", "eval", "cache")       # escrituras esperables o propias de la medición


class _Fin(BaseException):
    """Corta el despertar antes del gate (BaseException: no la atrapa ningún `except Exception` del runner)."""


def _huellas() -> dict[str, str]:
    h = {}
    for p in _DATA.rglob("*"):
        if p.is_file() and "bak" not in p.name and not (set(p.parts) & set(_IGNORAR)):
            try:
                h[str(p)] = hashlib.md5(p.read_bytes()).hexdigest()
            except OSError:
                pass
    return h


def pesos_de_decision(decision: dict, cartera: dict[str, float]) -> dict[str, float]:
    """Cartera que pidió el PM (misma semántica que el gate: mantener/caja conservan) + la línea CAJA."""
    pesos = {t.upper(): float(w) for t, w in (cartera or {}).items() if w}
    for a in decision.get("acciones", []):
        tk, acc = str(a.get("ticker", "")).upper(), a.get("accion")
        if tk == "CAJA" or acc in ("mantener", "caja"):
            continue
        w = float(a.get("peso_objetivo") or 0.0)
        if acc == "vender" or w <= 0:
            pesos.pop(tk, None)
        else:
            pesos[tk] = w
    pesos["CAJA"] = round(1.0 - sum(pesos.values()), 6)
    return pesos


def distancia(a: dict[str, float], b: dict[str, float]) -> float:
    """Mitad de la suma de diferencias absolutas de pesos, caja incluida (0 = idénticas, 1 = nada en común)."""
    return 0.5 * sum(abs(a.get(t, 0.0) - b.get(t, 0.0)) for t in set(a) | set(b))


def comparar(out: Path) -> str:
    meta = json.loads((out / "meta.json").read_text())
    cartera = meta.get("cartera_actual", {})
    decs = [json.loads(p.read_text()) for p in sorted(out.glob("decision_*.json"))]
    if not decs:
        return "(sin decisiones en el directorio)"
    carteras = [pesos_de_decision(d, cartera) for d in decs]
    tickers = sorted({t for c in carteras for t in c if t != "CAJA"})
    L = [f"{len(decs)} decisiones sobre el mismo input ({meta.get('capturado')})", "",
         "ticker  " + "  ".join(f"#{i + 1:>5}" for i in range(len(decs)))]
    for t in tickers + ["CAJA"]:
        L.append(f"{t:7s} " + "  ".join(f"{c.get(t, 0.0):6.1%}" for c in carteras))
    L.append("")
    for i in range(len(carteras)):
        for j in range(i + 1, len(carteras)):
            L.append(f"distancia #{i + 1}↔#{j + 1}: {distancia(carteras[i], carteras[j]):.1%}")
    L.append("")
    L.append("costo: " + " · ".join(f"#{i + 1} ${d.get('meta', {}).get('cost_usd', 0):.2f}" for i, d in enumerate(decs)))
    return "\n".join(L)


def correr(n: int, out: Path, solo_captura: bool) -> int:
    out.mkdir(parents=True, exist_ok=True)
    antes = _huellas()
    from backend.agentes import base
    from backend.agentes.pm import PM

    _orig_conv = base.Agente.conversacion_tools
    _orig_decidir = PM.decidir

    def _conv(self, *, system, user, tools, emisor, **kw):
        if emisor == "emitir_decision" and not (out / "pm_user.md").exists():
            txt = user if isinstance(user, str) else "\n\n".join(b.get("text", "") for b in user)
            (out / "pm_system.md").write_text(system)
            (out / "pm_user.md").write_text(txt)
            (out / "pm_tools.json").write_text(json.dumps([t.get("name") for t in tools]))
            if solo_captura:
                raise _Fin()
        return _orig_conv(self, system=system, user=user, tools=tools, emisor=emisor, **kw)

    def _decidir(self, **kw):
        (out / "meta.json").write_text(json.dumps({
            "capturado": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "n": n, "cartera_actual": kw.get("cartera_actual"), "caja_actual": kw.get("caja_actual")},
            ensure_ascii=False, indent=1))
        for i in range(n):
            d = _orig_decidir(self, **kw)
            (out / f"decision_{i + 1}.json").write_text(d.model_dump_json(indent=1))
            print(f"decisión #{i + 1}: {len(d.acciones)} acciones · operar={d.operar_ahora} · ${d.meta.cost_usd:.2f}")
        raise _Fin()

    base.Agente.conversacion_tools = _conv
    PM.decidir = _decidir
    import ops.correr_semana_v2 as R
    sys.argv = ["correr_semana_v2", "--solo-pm"]
    try:
        R.main()
        print("⚠ el PM no se llamó (¿no hay posiciones ni fichas vigentes?)")
    except _Fin:
        pass
    finally:
        base.Agente.conversacion_tools, PM.decidir = _orig_conv, _orig_decidir
    despues = _huellas()
    cambios = sorted(k for k in set(antes) | set(despues) if antes.get(k) != despues.get(k))
    esperables = ("pipeline_estado.json", "latido.json", "borja.db", "libro.json")
    raros = [c for c in cambios if not c.endswith(esperables) and "borja.db" not in c]
    print(f"input guardado en {out}/ · archivos de data/ que cambiaron: {cambios or 'ninguno'}")
    if raros:
        print(f"⚠ cambios NO esperados (revisar antes de confiar en el aislamiento): {raros}")
    if not solo_captura and (out / "decision_1.json").exists():
        print("\n" + comparar(out))
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--n", type=int, default=3, help="decisiones sobre el mismo input (default 3)")
    ap.add_argument("--out", type=Path, help="directorio de salida (default data/eval/pm_aislado/<ts>)")
    ap.add_argument("--solo-captura", action="store_true", help="guarda el input del PM y sale ($0)")
    ap.add_argument("--comparar", type=Path, help="solo compara las decisiones de un directorio ya corrido")
    a = ap.parse_args()
    if a.comparar:
        print(comparar(a.comparar))
        return 0
    out = a.out or _DATA / "eval" / "pm_aislado" / datetime.now(timezone.utc).strftime("%Y-%m-%dT%H%MZ")
    return correr(max(1, a.n), out, a.solo_captura)


if __name__ == "__main__":
    raise SystemExit(main())
