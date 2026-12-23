"""Persistencia y orquestación de la ficha viva (r9, doc 80 §F · P0).

- `StoreFichas`: store JSON (como el cache de dossiers; son ~200-300 filas → no hace falta SQLite todavía).
- `backfill_fichas`: arma las fichas desde el cache de dossiers ($0). `datos_fn` inyectable (red en real, stub en test).
- `recalcular_todas`: el JOB DIARIO — recalcula el reloj rápido de cada ficha con el precio vivo y emite alertas
  de cambio de zona (COMPRA/RECORTE/SALIDA). 100% determinista, sin LLM.
"""
from __future__ import annotations

import json
import os
from datetime import date
from pathlib import Path
from typing import Callable

from backend.agentes.ficha import (Ficha, backfill_desde_dossier, balance_cubierto_por_deep, evaluar_vigencia,
                                   recalcular)

_FICHAS_PATH = Path(__file__).resolve().parent.parent.parent / "data" / "fichas_v2.json"
# Ubicación REAL de prod, CONGELADA al import (los tests monkeypatchean `_FICHAS_PATH`, no esta). El guard de
# `guardar()` la usa para NO dejar que un test escriba/vacíe el store real — bug del 2026-12-16: un test de alto
# nivel llamó `escribir_ficha_desde_dossier(store=None)` sin aislar el path y clobbereó data/fichas_v2.json ({}),
# por eso el PM corrió con `fichas VIGENTES=[]` y no vio la ficha nueva de ICHR.
_PROD_FICHAS_PATH = _FICHAS_PATH


class StoreFichas:
    def __init__(self, path: Path | str | None = None):
        self.path = Path(path) if path else _FICHAS_PATH
        self._f: dict[str, Ficha] = {}
        self._carga_fallida: str | None = None
        if self.path.exists():
            try:
                data = json.loads(self.path.read_text(encoding="utf-8"))
                self._f = {tk.upper(): Ficha.from_dict(d) for tk, d in data.items()}
            except (OSError, json.JSONDecodeError, TypeError) as e:
                # se sigue leyendo como VACÍO (los lectores no se caen), pero se RECUERDA: `guardar()` no pisa
                # un archivo que no se pudo leer (2026-12-22: un TypeError por campo nuevo → store vacío → el
                # siguiente guardar() del poller borraba todas las fichas).
                self._f = {}
                self._carga_fallida = f"{type(e).__name__}: {e}"

    def guardar(self) -> None:
        if os.environ.get("PYTEST_CURRENT_TEST") and self.path.resolve() == _PROD_FICHAS_PATH.resolve():
            raise RuntimeError(
                "StoreFichas intentó ESCRIBIR el store de PROD (data/fichas_v2.json) bajo pytest. Aislá el path: "
                "pasá `store=`/`path=` con tmp_path, o confiá en el fixture autouse `_aislar_store_fichas` "
                "(tests/conftest.py). Guard del bug 2026-12-16 (clobber del store → PM sin fichas).")
        if self._carga_fallida and self.path.exists():
            raise RuntimeError(
                f"StoreFichas: NO se escribe {self.path} — al abrirlo no se pudo leer ({self._carga_fallida}); "
                "escribir ahora reemplazaría todas las fichas por las de este proceso. Revisá el archivo.")
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(json.dumps({tk: f.to_dict() for tk, f in self._f.items()},
                                        ensure_ascii=False, indent=2), encoding="utf-8")

    def set(self, ficha: Ficha) -> None:
        self._f[ficha.ticker.upper()] = ficha

    def get(self, ticker: str) -> Ficha | None:
        return self._f.get(ticker.upper())

    def todos(self) -> dict[str, Ficha]:
        return dict(self._f)


def escribir_ficha_desde_dossier(ticker: str, dossier, veredicto: str, *, datos: dict | None = None,
                                 notas: list[str] | None = None, central_sin_verificar: bool = False,
                                 store: "StoreFichas | None" = None,
                                 ajustes_rechazados: list[int] | None = None) -> Ficha | None:
    """UN solo camino de creación de ficha (r12 #5), para la cola Y el comité semanal. PASS/REVIEW → backfill +
    set; FAIL → ficha ROTA (si existía una previa, para NO comprometer capital con una tesis que no pasó).
    Devuelve la Ficha resultante (o la ROTA/None en FAIL). Persiste el store."""
    store = store or StoreFichas()
    tk = ticker.upper()
    if (veredicto or "").lower() == "fail":
        prev = store.get(tk)
        if prev is not None:
            prev.estado = "ROTA"
            store.set(prev)
            store.guardar()
        return prev
    datos = datos or {}
    # P0-candado-1 (triangulación núcleo): un dato INDISPENSABLE ausente NO debe tomar un valor ficticio que haga
    # parecer la ficha "limpia". Sin acciones válidas, la ficha EXISTE (placeholder 1.0 para no crashear el backfill)
    # pero queda datos_conflicted=True → el candado la excluye de comprable/admisible (existe incompleta, NO comprable).
    import math
    acc = float(datos.get("acciones") or 0.0)
    # review IA1 #7: exigir acciones FINITAS y > 0 (un NaN no cumple acc<=0 y se colaría como 'limpio').
    acciones_ok = math.isfinite(acc) and acc > 0
    conflicted = bool(datos.get("datos_conflicted")) or not acciones_ok
    motivos_datos = list(datos.get("motivos_conflicted") or [])
    notas_datos = list(datos.get("notas_datos") or [])
    # 2026-12-22 (caso MTZ): balance desactualizado que el deep YA reconcilió (leyó los 8-K posteriores al XBRL) no
    # bloquea. Solo se saca ESE motivo; si quedan otros, la ficha sigue conflicted.
    _mot_bal = "flags del pack: flag_balance_desactualizado"
    if _mot_bal in motivos_datos:
        _cub, _det = balance_cubierto_por_deep(dossier, list(datos.get("balance_8k_posteriores") or []))
        if _cub:
            motivos_datos.remove(_mot_bal)
            notas_datos.append(_det)
            if not motivos_datos:
                conflicted = not acciones_ok
    if not acciones_ok:
        motivos_datos.append("acciones en circulación AUSENTES/inválidas en el pack")
    f = backfill_desde_dossier(tk, dossier, deuda_neta=float(datos.get("deuda_neta") or 0.0),
                               acciones=acc or 1.0, precio=datos.get("precio"),
                               caja=datos.get("caja"), cuello=datos.get("cuello"),
                               # 4b (auditoría 2026-11-27): sin esto la ficha queda con conocido_hasta=None → el poller
                               # la marca EN_REVISION ante cualquier filing (incluido el 10-Q que el dossier acaba de leer).
                               conocido_hasta=datos.get("conocido_hasta"),
                               datos_conflicted=conflicted, motivos_datos=motivos_datos,
                               ajustes_rechazados=ajustes_rechazados)
    # observaciones que NO gatean → viajan al PM como contexto. EXTIENDE (no reemplaza): el backfill puede haber
    # dejado notas (p.ej. puente↔memo pesimista, auditoría IA2) que deben sobrevivir junto a las del Verificador.
    f.notas_verificador = list(getattr(f, "notas_verificador", None) or []) + list(notas or []) + notas_datos
    # Refinamiento IA2 (2026-12-17): un HECHO CENTRAL NUMÉRICO de fuente no-primaria sin contraste XBRL no es
    # verificable → la ficha NO sale VIGENTE (caso SHMD). No bloquea el veredicto (pasa con observación), pero
    # no se la trata como comprable hasta reconciliar contra fuente primaria.
    # overrides de DATOS verificados para ESTE deep (auditoría tanda 4): sin esto `ops.rehacer_fichas` pisaba los
    # arreglos (INTR clases, TE acciones, EXE deuda y dividendos). Un deep nuevo (otra fecha_deep) no los arrastra.
    from backend.agentes.overrides_fichas import aplicar as _aplicar_overrides
    if _aplicar_overrides(f):
        # la nota puente↔memo del backfill usó los datos del PACK: se rehace con los corregidos (bug 23-12, SHMD/EXE)
        from backend.agentes.ficha import refrescar_reconciliacion
        refrescar_reconciliacion(f, dossier)
    if central_sin_verificar:
        f.datos_conflicted = True
        if f.estado == "VIGENTE":
            f.estado = "EN_REVISION"
        f.motivos_revision = list(f.motivos_revision) + [
            "dato CENTRAL numérico de fuente no primaria sin contraste XBRL (Verificador)"]
        f.notas_verificador = f.notas_verificador + [
            "dato CENTRAL numérico de fuente no-primaria sin contraste XBRL → no verificable; ficha no VIGENTE "
            "hasta reconciliar contra fuente primaria (auditoría IA2)"]
    store.set(f)
    store.guardar()
    return f


def backfill_fichas(cache_entries: dict, *, datos_fn: Callable[[str], dict | None],
                    store: StoreFichas | None = None, hoy: date | None = None, **pol) -> list[Ficha]:
    """Arma fichas desde el cache de dossiers (`{ticker: entry}` con `.dossier`/`.hash`). `datos_fn(ticker)` →
    {acciones, deuda_neta, precio, cuello, cobertura, conocido_hasta}. Un nombre sin acciones/escenarios se saltea."""
    fichas: list[Ficha] = []
    for tk, e in cache_entries.items():
        dossier = getattr(e, "dossier", None)
        if dossier is None:
            continue
        datos = datos_fn(tk) or {}
        if not datos.get("acciones"):
            continue
        f = backfill_desde_dossier(
            tk, dossier, deuda_neta=float(datos.get("deuda_neta") or 0.0), acciones=float(datos["acciones"]),
            precio=datos.get("precio"), cuello=datos.get("cuello"), cobertura=datos.get("cobertura", "FULL"),
            conocido_hasta=datos.get("conocido_hasta"), datos_conflicted=bool(datos.get("datos_conflicted")),
            motivos_datos=list(datos.get("motivos_conflicted") or []),
            caja=datos.get("caja"), dossier_id=getattr(e, "hash", None), hoy=hoy,
            ajustes_rechazados=list(getattr(getattr(e, "verif", None), "ajustes_rechazados", None) or []), **pol)
        if store is not None:
            store.set(f)
        fichas.append(f)
    if store is not None:
        store.guardar()
    return fichas


def recalcular_todas(store: StoreFichas, *, precios_fn: Callable[[str], float | None],
                     filings_fn: Callable[[str], str | None] | None = None, hoy: date | None = None,
                     **pol) -> list[dict]:
    """JOB DIARIO: recalcula el reloj rápido de cada ficha con el precio vivo + evalúa vigencia por evento.
    Devuelve las alertas de CAMBIO de zona a COMPRA/RECORTE/SALIDA (lo que el PM mira). Persiste al final."""
    hoy = hoy or date.today()
    alertas: list[dict] = []
    for tk, f in store.todos().items():
        # re-audit IA1 (C.1): evaluar vigencia SIEMPRE, no solo con filings_fn. evaluar_vigencia chequea el
        # tope_duro (expiración por TIEMPO) independientemente del filing → sin esto, el TTL de las extranjeras
        # (tope_duro) nunca disparaba VENCIDA en el job diario (que pasa solo precios) y quedaban comprables.
        nuevo = evaluar_vigencia(f, ultimo_filing=(filings_fn(tk) if filings_fn is not None else None), hoy=hoy)
        if nuevo != f.estado:
            f.estado = nuevo
            f.historial.append({"fecha": hoy.isoformat(), "evento": "vigencia", "motivo_codigo": nuevo})
        precio = precios_fn(tk)
        if precio is None:
            continue
        zona_antes = f.latido.zona if f.latido else None
        recalcular(f, precio=precio, **pol)
        zona = f.latido.zona if f.latido else None
        if zona in ("COMPRA", "RECORTE", "SALIDA") and zona != zona_antes:
            alertas.append({"ticker": tk, "zona": zona, "precio": round(precio, 4), "zona_antes": zona_antes,
                            "estado": f.estado, "datos_conflicted": f.datos_conflicted,
                            # doc 80: solo compra con tesis VIGENTE y datos CONFIABLES (no acciones feed≠XBRL)
                            "comprable": zona == "COMPRA" and f.estado == "VIGENTE" and not f.datos_conflicted})
        store.set(f)
    store.guardar()
    return alertas


def comprable_por_ticker(fichas: dict) -> dict[str, bool]:
    """CANDADO (doc 85): ticker → ¿es comprable PLENO? = ficha VIGENTE en zona COMPRA con datos limpios. El gate
    lo consulta al momento de decidir (no confía en el packet). `fichas` = dict ticker→Ficha (del store)."""
    out: dict[str, bool] = {}
    for tk, f in (fichas or {}).items():
        zona = f.latido.zona if getattr(f, "latido", None) else None
        out[tk.upper()] = (zona == "COMPRA" and getattr(f, "estado", None) == "VIGENTE"
                           and not getattr(f, "datos_conflicted", False))
    return out


def admisible_duro_por_ticker(fichas: dict) -> dict[str, bool]:
    """CANDADO DURO (r10 / doc 80 §H): ticker → ¿ficha VIGENTE con datos limpios? (SIN exigir zona COMPRA). Es el
    requisito INEQUÍVOCO para abrir; la zona COMPRA es BLANDA (el PM puede entrar fuera de zona con peso chico +
    justificación + el Auditor revisa). Sin esto (ficha vencida / datos sucios / sin ficha) → NO se abre ni chico."""
    out: dict[str, bool] = {}
    for tk, f in (fichas or {}).items():
        out[tk.upper()] = (getattr(f, "estado", None) == "VIGENTE" and not getattr(f, "datos_conflicted", False))
    return out
