"""Overrides de DATOS de las fichas (auditoría tanda 4, IA1+IA2: "resolverlo en el extractor, no a mano"; riesgo
detectado 23-12: `ops.rehacer_fichas` reconstruye desde el dossier + pack y PISABA los arreglos verificados).

Un override corrige un dato de UN deep concreto (ticker + fecha_deep): acciones, deuda neta, campos de un escenario
(dividendos, claims senior). Cuando la ficha se reconstruye desde ESE mismo dossier, se re-aplica. Un deep NUEVO
(otra fecha_deep) lo ignora: re-extrae todo y el arreglo viejo no se arrastra a datos nuevos.

NO toca juicio (escenarios, probabilidades, múltiplos): solo hechos con fuente. Archivo `data/overrides_fichas.json`
(gitignored, como el store). Lo escriben `mantenimiento_fichas.liberar` y la consola; lo lee `escribir_ficha_desde_dossier`.
"""
from __future__ import annotations

import json
from datetime import date
from pathlib import Path

PATH = Path(__file__).resolve().parent.parent.parent / "data" / "overrides_fichas.json"
CAMPOS = ("acciones", "deuda_neta", "caja", "factores_carga")   # 30-12: cargas de factor (dependencia económica)
CAMPOS_ESC = ("dividends", "senior_claims")


def _cargar(path: Path | None) -> dict:
    p = Path(path or PATH)
    return json.loads(p.read_text()) if p.exists() else {}


def registrar(ticker: str, fecha_deep: str, *, campos: dict | None = None, escenarios: dict | None = None,
              motivos_resueltos: list[str] | None = None, nota: str, fuente: str, actor: str,
              path: Path | None = None, hoy: date | None = None) -> dict:
    """Agrega (o actualiza) el override de `ticker` para el deep de `fecha_deep`. Devuelve la entrada."""
    campos = {k: v for k, v in (campos or {}).items() if k in CAMPOS and v is not None}
    escenarios = {n: {k: v for k, v in (c or {}).items() if k in CAMPOS_ESC}
                  for n, c in (escenarios or {}).items()}
    if not campos and not any(escenarios.values()) and not motivos_resueltos:
        raise ValueError("override vacío")
    if len((nota or "").strip()) < 20 or not (fuente or "").strip():
        raise ValueError("override sin nota o sin fuente")
    p = Path(path or PATH)
    data = _cargar(p)
    tk = ticker.upper()
    ent = data.get(tk) if (data.get(tk) or {}).get("fecha_deep") == fecha_deep else None
    ent = ent or {"fecha_deep": fecha_deep, "campos": {}, "escenarios": {}, "motivos_resueltos": [], "registro": []}
    ent["campos"].update(campos)
    for n, c in escenarios.items():
        ent["escenarios"].setdefault(n, {}).update(c)
    ent["motivos_resueltos"] = list(dict.fromkeys(list(ent["motivos_resueltos"]) + list(motivos_resueltos or [])))
    ent["registro"].append({"fecha": (hoy or date.today()).isoformat(), "actor": actor, "nota": nota.strip(),
                            "fuente": fuente.strip(), "campos": campos, "escenarios": escenarios})
    data[tk] = ent
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=1))
    tmp.replace(p)
    return ent


def registrar_nota(ticker: str, fecha_deep: str, *, nota: str, fuente: str, actor: str,
                   path: Path | None = None, hoy: date | None = None) -> dict:
    """30-12 (devoluciones IA1+IA2): una NOTA de datos sin cambiar ningún número (p.ej. "el EV/EBITDA del texto mezcla
    perímetros", "enero sin anuncio no es falla"). Se re-aplica cuando la ficha se rehace desde el MISMO deep, igual que
    un override; un deep nuevo la ignora. Devuelve la entrada."""
    if len((nota or "").strip()) < 20 or not str(fuente or "").lower().startswith(("http://", "https://")):
        raise ValueError("nota sin texto suficiente o sin URL de fuente")
    p = Path(path or PATH)
    data = _cargar(p)
    tk = ticker.upper()
    ent = data.get(tk) if (data.get(tk) or {}).get("fecha_deep") == fecha_deep else None
    ent = ent or {"fecha_deep": fecha_deep, "campos": {}, "escenarios": {}, "motivos_resueltos": [], "registro": []}
    ent.setdefault("notas", []).append({"fecha": (hoy or date.today()).isoformat(), "actor": actor,
                                        "nota": nota.strip(), "fuente": fuente.strip()})
    data[tk] = ent
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=1))
    tmp.replace(p)
    return ent


def texto_nota(n: dict) -> str:
    return f"nota de datos ({n.get('fecha', '')}): {n.get('nota', '')} [fuente: {n.get('fuente', '')}]"


def aplicar(ficha, *, path: Path | None = None) -> list[str]:
    """Re-aplica el override de la ficha si es del MISMO deep. Muta `ficha` (recalcula el puente al precio que ya
    tiene). Devuelve lo aplicado (vacío si no hay override o si es de otro deep)."""
    from backend.agentes.ficha import recalcular
    ent = _cargar(path).get((ficha.ticker or "").upper())
    if not ent or ent.get("fecha_deep") != ficha.fecha_deep:
        return []
    hecho = []
    for k, v in (ent.get("campos") or {}).items():
        setattr(ficha, k, v)
        hecho.append(f"{k}={v:,.0f}" if isinstance(v, (int, float)) else f"{k}={v}")
    for e in ficha.escenarios or []:
        for k, v in ((ent.get("escenarios") or {}).get(e.nombre) or {}).items():
            setattr(e, k, v)
            hecho.append(f"{e.nombre}.{k}={v:,.0f}" if isinstance(v, (int, float)) else f"{e.nombre}.{k}={v}")
    resueltos = ent.get("motivos_resueltos") or []
    if resueltos and ficha.motivos_revision:
        quedan = [m for m in ficha.motivos_revision if not any(r in m for r in resueltos)]
        if len(quedan) < len(ficha.motivos_revision):
            hecho.append(f"{len(ficha.motivos_revision) - len(quedan)} motivo(s) ya resuelto(s)")
            ficha.motivos_revision = quedan
            if not quedan:
                ficha.datos_conflicted = False
                if ficha.estado == "EN_REVISION":
                    ficha.estado = "VIGENTE"
    if hecho and ficha.puente is not None and ficha.puente.precio:
        recalcular(ficha, precio=ficha.puente.precio)
    if hecho:
        ult = (ent.get("registro") or [{}])[-1]
        ficha.notas_verificador = list(ficha.notas_verificador or []) + [
            f"override de datos re-aplicado ({', '.join(hecho)}): {ult.get('nota', '')} [fuente: {ult.get('fuente', '')}]"]
    previas = set(ficha.notas_verificador or [])
    for n in ent.get("notas") or []:           # notas sin dato: se re-agregan (sin duplicar), no recalculan nada
        t = texto_nota(n)
        if t not in previas:
            ficha.notas_verificador = list(ficha.notas_verificador or []) + [t]
            previas.add(t)
    return hecho
