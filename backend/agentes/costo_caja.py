"""RENDIMIENTO y COSTO DE OPORTUNIDAD de la caja (auditoría tanda 2, IA2 #8).

Hallazgo: "retorno positivo sin cola" no dice cuánto rinde la caja; la CAJA aparecía en la mesa con ret_esp "—", y el
falsador que escribió el PM el 21-12 exige DOS condiciones juntas ("la canasta sube >10% Y ICHR/MKSI rinden >20%"),
así que el costo de oportunidad solo nunca lo dispara.

Esto es INFORMACIÓN (directiva: la caja se justifica igual que una empresa; el PM decide):
  · cuánto rinde la caja hoy, en números (T-bill 13 semanas, ^IRX; si no hay dato, el supuesto del IPS);
  · desde cuándo la caja es MATERIAL (≥ `caja_revision_umbral`) y cuánto le ganó/perdió la canasta benchmark del IPS
    a la caja en ese lapso;
  · un FALSADOR DE CAJA del código, una sola condición: costo de oportunidad acumulado > `caja_falsador_pp`. Si
    dispara, el packet lo marca y el Auditor lo ve: la caja se RE-JUSTIFICA. No compra nada: un costo realizado no
    prueba que la caja estuviera mal ex ante (eso lo dice la mesa), pero obliga a volver a argumentarla.
"""
from __future__ import annotations

from datetime import date

_TICKER_TASA = "^IRX"            # T-bill 13 semanas (Yahoo cotiza la tasa en %, p.ej. 4.30)


def rendimiento_caja(cfg: dict | None, *, fetch_fn=None) -> dict:
    """{tasa (anual, fracción), fuente}. `fetch_fn(ticker) -> float | None` (inyectable). Sin dato → supuesto del IPS."""
    cfg = cfg or {}
    sym = str(cfg.get("caja_tasa_ticker", _TICKER_TASA))
    if fetch_fn is not None:
        try:
            v = fetch_fn(sym)
            if v is not None and 0 <= float(v) < 25:           # en %, plausibilidad básica
                return {"tasa": round(float(v) / 100.0, 5), "fuente": f"{sym}, T-bill 13 semanas"}
        except Exception:  # noqa: BLE001 — sin red se usa el supuesto del IPS
            pass
    return {"tasa": float(cfg.get("caja_rendimiento_supuesto", 0.04)),
            "fuente": "supuesto del IPS (caja_rendimiento_supuesto; sin dato de mercado)"}


def serie_caja(eventos: list[dict]) -> list[tuple[str, str, float]]:
    """(ts, ciclo, caja) en orden. Preferí la foto de CARTERA (caja real tras el gate); antes de que existiera
    (dic-10), la decisión CAJA del PM (peso_objetivo)."""
    con_cartera = {e.get("ciclo") for e in eventos if e.get("tipo") == "cartera" and e.get("caja") is not None}
    out = []
    for e in eventos:
        ts, ciclo = str(e.get("ts") or ""), str(e.get("ciclo") or "")
        if e.get("tipo") == "cartera" and e.get("caja") is not None:
            out.append((ts, ciclo, float(e["caja"])))
        elif (e.get("tipo") == "decision" and str(e.get("ticker", "")).upper() == "CAJA"
              and ciclo not in con_cartera and e.get("peso_objetivo") is not None):
            out.append((ts, ciclo, float(e["peso_objetivo"])))
    return sorted(out)


def inicio_caja_material(serie: list[tuple[str, str, float]], umbral: float) -> str | None:
    """Ciclo en que arrancó la racha ACTUAL de caja ≥ umbral (None si hoy no es material)."""
    if not serie or serie[-1][2] < umbral:
        return None
    inicio = serie[-1][1]
    for _ts, ciclo, caja in reversed(serie):
        if caja < umbral:
            break
        inicio = ciclo
    return inicio


def _valor_en(curva: list[tuple[str, float]], fecha: str, *, al_final: bool) -> tuple[str, float] | None:
    """Punto de la curva en `fecha`: el último ≤ fecha (al_final) o el primero ≥ fecha (inicio)."""
    if al_final:
        pts = [p for p in curva if p[0] <= fecha]
        return pts[-1] if pts else None
    pts = [p for p in curva if p[0] >= fecha]
    return pts[0] if pts else None


def retorno_canasta(curvas: dict[str, list[tuple[str, float]]], canasta: dict[str, float], desde: str,
                    hasta: str) -> dict | None:
    """Retorno de la canasta benchmark (pesos FIJOS del IPS) entre `desde` y `hasta`, desde las curvas sombra de
    cada ETF (que ya descartan prints implausibles). Renormaliza si falta algún ETF y lo dice."""
    tot, wsum, faltan, f0s, f1s = 0.0, 0.0, [], [], []
    for sym, w in (canasta or {}).items():
        c = curvas.get(str(sym).upper()) or []
        a, b = _valor_en(c, desde, al_final=False), _valor_en(c, hasta, al_final=True)
        if not a or not b or a[0] >= b[0] or not a[1]:
            faltan.append(str(sym).upper())
            continue
        tot += float(w) * (b[1] / a[1] - 1.0)
        wsum += float(w)
        f0s.append(a[0])
        f1s.append(b[0])
    if wsum <= 0:
        return None
    return {"ret": round(tot / wsum, 5), "desde": min(f0s), "hasta": max(f1s), "faltan": faltan}


def costo_oportunidad_caja(eventos: list[dict], curvas: dict[str, list[tuple[str, float]]], cfg: dict | None, *,
                           tasa: dict, hoy: date) -> dict:
    """Núcleo puro. Devuelve el bloque que ve el PM/Auditor: tasa + (si la caja es material) ventana, retorno de la
    canasta, retorno de la caja, diferencia y si dispara el falsador de caja del código."""
    cfg = cfg or {}
    umbral = float(cfg.get("caja_revision_umbral", 0.50))
    pp = float(cfg.get("caja_falsador_pp", 0.05))
    out = {"tasa": tasa["tasa"], "fuente_tasa": tasa["fuente"], "umbral_material": umbral, "falsador_pp": pp,
           "desde": None, "dispara": False}
    serie = serie_caja(eventos)
    desde = inicio_caja_material(serie, umbral)
    if not desde:
        return out
    canasta = ((cfg.get("estacionamiento") or {}).get("canasta_default") or {})
    rc = retorno_canasta(curvas, canasta, desde, hoy.isoformat())
    out["desde"] = desde
    out["caja_hoy"] = serie[-1][2]
    if rc is None:
        out["sin_benchmark"] = True
        return out
    dias = (date.fromisoformat(rc["hasta"]) - date.fromisoformat(rc["desde"])).days
    ret_caja = round(tasa["tasa"] * dias / 365.0, 5)
    dif = round(rc["ret"] - ret_caja, 5)
    out.update({"desde": rc["desde"], "hasta": rc["hasta"], "dias": dias, "ret_canasta": rc["ret"],
                "ret_caja": ret_caja, "diferencia": dif, "faltan": rc["faltan"], "dispara": dif > pp})
    return out


def render_caja(info: dict | None) -> list[str]:
    """Líneas para el packet (y la traza del Auditor)."""
    if not info:
        return []
    L = [f"CAJA: rinde {info['tasa']:.2%} anual ({info['fuente_tasa']}) — ese es su ret_esp, con downside ~0."]
    if not info.get("desde"):
        return L
    if info.get("sin_benchmark"):
        L.append(f"  caja material (≥{info['umbral_material']:.0%}) desde {info['desde']}; sin curva del benchmark "
                 "para medir el costo de oportunidad.")
        return L
    # IA1 H6 (auditoría capa de decisión, 23-12): el costo PASADO (canasta vs caja en N días) solo se muestra cuando
    # dispara el falsador de caja; el dato de todos los días es el de ADELANTE (packet_pm._linea_cartera_adelante).
    if info.get("dispara"):
        falt = f" (sin {', '.join(info['faltan'])}; renormalizado)" if info.get("faltan") else ""
        L.append(f"  Costo de oportunidad desde que la caja es material (≥{info['umbral_material']:.0%}, desde "
                 f"{info['desde']}, {info['dias']} días): canasta benchmark {info['ret_canasta']:+.2%}{falt} vs caja "
                 f"{info['ret_caja']:+.2%} → {info['diferencia'] * 100:+.1f} pp.")
        L.append(f"  ⚠ FALSADOR DE CAJA (código, una sola condición): la canasta le ganó a la caja por más de "
                 f"{info['falsador_pp'] * 100:.0f} pp desde que la caja es material. Re-justificá la caja: qué "
                 "esperás comprar, a qué precio, y por qué eso vale más que este costo. No te obliga a comprar: un "
                 "costo realizado no prueba que la caja estuviera mal ex ante.")
    return L


def costo_caja_real(cfg: dict | None, eventos: list[dict], *, hoy: date | None = None) -> dict:
    """Caller real: ^IRX de Yahoo ($0) + curvas sombra de los ETFs de la canasta."""
    from backend.agentes.carteras_sombra import ETFS_DEFAULT, LedgerSombras
    from backend.services.market_data import get_price_snapshot

    def _fetch(sym):
        s = get_price_snapshot(sym)
        return s.precio_actual if s else None
    led = LedgerSombras()
    curvas = {sym.upper(): led.curva(nombre) for nombre, sym in ETFS_DEFAULT.items()}
    return costo_oportunidad_caja(eventos, curvas, cfg, tasa=rendimiento_caja(cfg, fetch_fn=_fetch),
                                  hoy=hoy or date.today())
