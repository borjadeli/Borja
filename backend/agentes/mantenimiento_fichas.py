"""Mantenimiento de fichas EN_REVISION SIN deep (operador 2026-12-23: "veo que muchas cosas quedan medio colgando…
¿no puede funcionar fluido? que haya reglas que te hagan hacer cosas para que no me tengas que preguntar").

Protocolo (memoria `protocolo-mantenimiento-sin-preguntar`, precedentes del 23-12: INTR, ZETA, TE, MTZ):
- EN_REVISION por DATO (conteo de acciones/clases, deuda, flags del pack) → verificar en la FUENTE PRIMARIA, corregir
  el dato y liberar. Un deep ciego con el mismo método sale igual (ver `politica_redeep`).
- EN_REVISION por EVENTO (filing posterior a la tesis, noticia material, caída de precio) → leer la fuente. Si es
  inmaterial (p.ej. se retira un director), se libera con nota. Si es material (resultados, M&A, financiamiento,
  guía), queda: la revalidación por cadencia encola el deep (`poller.revalidaciones_a_encolar`).

Este módulo da las HERRAMIENTAS, con guardas. El juicio de material/inmaterial y la lectura de la fuente los hace
quien lo corre: la sesión desatendida del goteo (`ops/prompts_programados/goteo_cola.md`, Paso 0) o la consola.
NO toca escenarios, probabilidades, valor ni la decisión de cartera: solo datos de balance (acciones, deuda neta) y el
estado de la ficha. Todo queda en el historial de la ficha + `data/mantenimiento_fichas.jsonl` (append-only) + un
backup del store antes de cada escritura."""
from __future__ import annotations

import hashlib
import json
import re
import shutil
from datetime import date, datetime, timezone
from pathlib import Path

from backend.agentes.politica_redeep import es_motivo_de_evento

REPO = Path(__file__).resolve().parent.parent.parent
LOG_PATH = REPO / "data" / "mantenimiento_fichas.jsonl"

COD_EVENTO = "EVENTO_INMATERIAL"
COD_DATO = ("DATO_CORREGIDO", "CLASES_RECONCILIADAS", "DATO_VERIFICADO")
CODIGOS = (COD_EVENTO, *COD_DATO)
DECISIONES_DEJAR = ("DEEP_POR_EVENTO", "NO_VERIFICABLE")
FACTOR_MAX_ACCIONES = 2.0      # corregir el conteo más de 2x (o menos de la mitad) lo decide el operador
MIN_NOTA = 30                  # una nota de liberación tiene que decir QUÉ se verificó


# motivo que escribe el monitor de noticias: "noticia material (negativo, 2026-12-26): <titular recortado a 120>"
_RE_NOTICIA = re.compile(r"noticia material \([^,()]*, \d{4}-\d{2}-\d{2}\): (.+)$")


def tipo_de_motivo(motivo: str) -> str:
    return "EVENTO" if es_motivo_de_evento(motivo) else "DATO"


def firma(ficha) -> str:
    """Identifica el ESTADO revisado (motivos + fecha del deep): si aparece un motivo nuevo, la ficha vuelve a la lista."""
    base = json.dumps([sorted(getattr(ficha, "motivos_revision", None) or []),
                       str(getattr(ficha, "fecha_deep", "") or "")], ensure_ascii=False)
    return hashlib.sha1(base.encode("utf-8")).hexdigest()[:12]


def _log(path: Path | None) -> list[dict]:
    p = Path(path or LOG_PATH)
    if not p.exists():
        return []
    out = []
    for ln in p.read_text(encoding="utf-8").splitlines():
        try:
            out.append(json.loads(ln))
        except json.JSONDecodeError:
            continue
    return out


def _append_log(entry: dict, path: Path | None) -> None:
    p = Path(path or LOG_PATH)
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(entry, ensure_ascii=False) + "\n")


_RE_FILING = re.compile(r"filing (\S+?)(?: ([\d.,]+))? del (\d{4}-\d{2}-\d{2})")


def filings_citados(motivos: list[str]) -> list[dict]:
    """[{form, items, fecha}] de los motivos del poller ("filing 8-K 5.02 del 2026-12-22 (REVISION) posterior…")."""
    out = []
    for m in motivos or []:
        for g in _RE_FILING.finditer(m or ""):
            out.append({"form": g.group(1), "items": (g.group(2) or "").split(",") if g.group(2) else [],
                        "fecha": g.group(3)})
    return out


def pendientes(fichas: dict, *, log_path: Path | None = None, tenencias: set[str] | None = None) -> list[dict]:
    """Fichas EN_REVISION cuyo estado actual (firma) todavía no se revisó. Una ficha que se dejó a propósito
    (DEEP_POR_EVENTO / NO_VERIFICABLE) no vuelve a la lista hasta que cambien sus motivos."""
    vistos = {(e.get("ticker"), e.get("firma")) for e in _log(log_path) if e.get("tipo") in ("libera", "deja")}
    ten = {t.upper() for t in (tenencias or set())}
    out = []
    for tk, f in sorted((fichas or {}).items()):
        if getattr(f, "estado", None) != "EN_REVISION":
            continue
        fi = firma(f)
        if (tk.upper(), fi) in vistos:
            continue
        motivos = list(getattr(f, "motivos_revision", None) or [])
        if getattr(f, "datos_conflicted", False) and not any(tipo_de_motivo(m) == "DATO" for m in motivos):
            motivos.append("datos_conflicted (sin motivo escrito)")
        lat = getattr(f, "latido", None)
        out.append({"ticker": tk.upper(), "firma": fi, "tenencia": tk.upper() in ten,
                    "fecha_deep": getattr(f, "fecha_deep", None), "zona": getattr(lat, "zona", None) if lat else None,
                    "acciones": getattr(f, "acciones", None), "deuda_neta": getattr(f, "deuda_neta", None),
                    "motivos": [{"texto": m, "tipo": tipo_de_motivo(m)} for m in motivos],
                    "filings": filings_citados(motivos)})
    return out


def _snap(f) -> dict:
    p = getattr(f, "puente", None)
    lat = getattr(f, "latido", None)
    return {"estado": f.estado, "zona": getattr(lat, "zona", None) if lat else None,
            "retorno_esperado": getattr(p, "retorno_esperado", None) if p else None,
            "acciones": f.acciones, "deuda_neta": f.deuda_neta, "datos_conflicted": f.datos_conflicted}


def liberar(ticker: str, *, codigos: list[str], nota: str, fuente: str, actor: str, overrides_path=None,
            acciones: float | None = None, deuda_neta: float | None = None,
            store=None, log_path: Path | None = None, hoy: date | None = None, backup: bool = True,
            revisadas_path: Path | None = None) -> dict:
    """Libera una ficha EN_REVISION (→ VIGENTE) después de verificar en la fuente primaria. Guardas (lanza ValueError):
    - la ficha existe y está EN_REVISION (no se tocan VIGENTE/ROTA/VENCIDA);
    - `codigos` cubren TODOS los tipos de motivo presentes: EVENTO → EVENTO_INMATERIAL; DATO (o datos_conflicted) →
      uno de DATO_CORREGIDO / CLASES_RECONCILIADAS / DATO_VERIFICADO;
    - nota de ≥ MIN_NOTA caracteres y fuente http(s);
    - DATO_CORREGIDO trae el dato (acciones y/o deuda_neta); acciones dentro de [1/2x, 2x] de las actuales;
      |Δ deuda neta| ≤ la capitalización (precio × acciones).
    Escribe: backup del store, recalcula el puente si cambió un dato, historial `mantenimiento_libera`, nota del
    Verificador con la fuente, y una línea en el log. Devuelve {ticker, antes, despues}."""
    from backend.agentes.ficha import recalcular
    from backend.agentes.ficha_store import StoreFichas
    store = store or StoreFichas()
    tk = ticker.upper()
    f = store.get(tk)
    if f is None:
        raise ValueError(f"{tk}: no hay ficha")
    if f.estado != "EN_REVISION":
        raise ValueError(f"{tk}: está {f.estado}, no EN_REVISION — el mantenimiento solo libera fichas en revisión")
    cods = [str(c).upper() for c in (codigos or [])]
    malos = [c for c in cods if c not in CODIGOS]
    if not cods or malos:
        raise ValueError(f"{tk}: códigos inválidos {malos or cods}; válidos: {', '.join(CODIGOS)}")
    tipos = {tipo_de_motivo(m) for m in (f.motivos_revision or [])}
    if f.datos_conflicted:
        tipos.add("DATO")
    if "EVENTO" in tipos and COD_EVENTO not in cods:
        raise ValueError(f"{tk}: hay un motivo de EVENTO — leé la fuente y, si es inmaterial, sumá {COD_EVENTO}")
    if "DATO" in tipos and not any(c in COD_DATO for c in cods):
        raise ValueError(f"{tk}: hay un motivo de DATO — verificá el dato y sumá uno de {', '.join(COD_DATO)}")
    if len((nota or "").strip()) < MIN_NOTA:
        raise ValueError(f"{tk}: la nota tiene que decir qué se verificó (≥{MIN_NOTA} caracteres)")
    if not str(fuente or "").lower().startswith(("http://", "https://")):
        raise ValueError(f"{tk}: la fuente tiene que ser una URL de la fuente primaria")
    if "DATO_CORREGIDO" in cods and acciones is None and deuda_neta is None:
        raise ValueError(f"{tk}: DATO_CORREGIDO sin dato (pasá acciones y/o deuda_neta)")
    precio = getattr(getattr(f, "puente", None), "precio", None)
    if acciones is not None:
        if not f.acciones or acciones <= 0:
            raise ValueError(f"{tk}: conteo de acciones inválido ({acciones}) o ficha sin conteo previo")
        r = acciones / f.acciones
        # 28-12 (SNG.DE): si el conteo actual es un RELLENO del pack (acciones=1.0), no hay referencia contra la cual
        # medir el salto: el dato verificado en la fuente primaria lo reemplaza (antes quedaba esperando al operador).
        from backend.agentes.ficha import ACCIONES_MIN
        if f.acciones >= ACCIONES_MIN and not (1 / FACTOR_MAX_ACCIONES <= r <= FACTOR_MAX_ACCIONES):
            raise ValueError(f"{tk}: el conteo cambia {r:.2f}x ({f.acciones:,.0f} → {acciones:,.0f}): más de "
                             f"{FACTOR_MAX_ACCIONES:g}x lo decide el operador")
    if deuda_neta is not None:
        mcap = (precio or 0) * (acciones or f.acciones or 0)
        if mcap <= 0 or abs(deuda_neta - (f.deuda_neta or 0.0)) > mcap:
            raise ValueError(f"{tk}: el cambio de deuda neta supera la capitalización (o falta precio): lo decide "
                             "el operador")
    if (acciones is not None or deuda_neta is not None) and not precio:
        raise ValueError(f"{tk}: la ficha no tiene precio para recalcular el puente")

    antes = _snap(f)
    fi = firma(f)
    motivos_previos = list(f.motivos_revision or [])
    if backup and getattr(store, "path", None) and Path(store.path).exists():
        sello = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
        shutil.copy2(store.path, Path(str(store.path) + f".bak_mant_{sello}_{tk}"))
    if acciones is not None or deuda_neta is not None:
        recalcular(f, precio=precio, acciones=acciones, deuda_neta=deuda_neta)
    # bug 23-12 (MTZ): liberar un EVENTO no dejaba registro de que ese filing ya se revisó → el poller horario lo
    # volvía a marcar (ref = max(conocido_hasta, fecha_deep)). Se avanza `conocido_hasta` a la fecha del filing
    # revisado: la ficha "conoce" hasta ahí. Funciona también con el poller del host sin reiniciar.
    if "EVENTO_INMATERIAL" in cods:
        fechas = [c["fecha"] for c in filings_citados(motivos_previos) if c.get("fecha")]
        if fechas and max(fechas) > (f.conocido_hasta or ""):
            f.conocido_hasta = max(fechas)
    # bug 28-12 (AVAV): lo mismo con una NOTICIA — el monitor la volvía a cerrar con el MISMO titular y, como su firma
    # ya estaba vista, la ficha quedaba trabada fuera de la mesa del PM hasta el próximo deep. El titular queda revisado.
    if "EVENTO_INMATERIAL" in cods:
        from backend.agentes.noticias_monitor import registrar_revisada
        for m in motivos_previos:
            g = _RE_NOTICIA.search(m or "")
            if g:
                registrar_revisada(tk, g.group(1), motivo=f"liberada por mantenimiento ({actor}): {nota.strip()[:160]}",
                                   por=actor, hoy=hoy, path=revisadas_path)
    # un DATO corregido se guarda como override del deep → sobrevive a `ops.rehacer_fichas` (riesgo tanda 4)
    if acciones is not None or deuda_neta is not None or "CLASES_RECONCILIADAS" in cods or "DATO_VERIFICADO" in cods:
        from backend.agentes import overrides_fichas as ov
        try:
            ov.registrar(tk, f.fecha_deep, campos={"acciones": acciones, "deuda_neta": deuda_neta},
                         motivos_resueltos=[m.split(":")[0][:60] for m in motivos_previos if m], nota=nota,
                         fuente=fuente, actor=actor, path=overrides_path)
        except ValueError:
            pass
    f.datos_conflicted = False
    f.motivos_revision = []
    f.estado = "VIGENTE"
    f.notas_verificador = list(f.notas_verificador or []) + [f"mantenimiento ({actor}, {', '.join(cods)}): "
                                                            f"{nota.strip()} [fuente: {fuente}]"]
    hoy_s = (hoy or date.today()).isoformat()
    f.historial.append({"fecha": hoy_s, "evento": "mantenimiento_libera", "actor": actor, "codigos": cods,
                        "fuente": fuente, "detalle": "motivos previos: " + " | ".join(motivos_previos)})
    store.set(f)
    store.guardar()
    despues = _snap(f)
    _append_log({"ts": datetime.now(timezone.utc).isoformat(timespec="seconds"), "tipo": "libera", "ticker": tk,
                 "firma": fi, "actor": actor, "codigos": cods, "nota": nota.strip(), "fuente": fuente,
                 "motivos_previos": motivos_previos, "antes": antes, "despues": despues}, log_path)
    return {"ticker": tk, "antes": antes, "despues": despues}


def anotar(ticker: str, *, nota: str, fuente: str, actor: str, overrides_path=None, store=None,
           log_path: Path | None = None, hoy: date | None = None, backup: bool = True) -> dict:
    """30-12: deja una NOTA de datos verificada en la fuente primaria en una ficha (cualquier estado), sin tocar números
    ni estado. El PM la ve como observación; queda en el registro de overrides para sobrevivir a `ops.rehacer_fichas`."""
    from backend.agentes import overrides_fichas as ov
    from backend.agentes.ficha_store import StoreFichas
    store = store or StoreFichas()
    tk = ticker.upper()
    f = store.get(tk)
    if f is None:
        raise ValueError(f"{tk}: no hay ficha")
    if len((nota or "").strip()) < MIN_NOTA:
        raise ValueError(f"{tk}: la nota tiene que decir qué se verificó (≥{MIN_NOTA} caracteres)")
    hoy = hoy or date.today()
    ent = ov.registrar_nota(tk, f.fecha_deep, nota=nota, fuente=fuente, actor=actor, path=overrides_path, hoy=hoy)
    if backup and getattr(store, "path", None) and Path(store.path).exists():
        sello = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
        shutil.copy2(store.path, Path(str(store.path) + f".bak_mant_{sello}_{tk}"))
    t = ov.texto_nota(ent["notas"][-1])
    if t not in (f.notas_verificador or []):
        f.notas_verificador = list(f.notas_verificador or []) + [t]
    f.historial.append({"fecha": hoy.isoformat(), "evento": "mantenimiento_nota", "actor": actor, "fuente": fuente,
                        "detalle": nota.strip()[:300]})
    store.set(f)
    store.guardar()
    _append_log({"ts": datetime.now(timezone.utc).isoformat(timespec="seconds"), "tipo": "nota", "ticker": tk,
                 "actor": actor, "nota": nota.strip(), "fuente": fuente}, log_path)
    return {"ticker": tk, "nota": t}


def dejar(ticker: str, *, decision: str, nota: str, actor: str, fichas: dict | None = None,
          log_path: Path | None = None) -> dict:
    """Registra que se revisó y se DEJA en revisión: DEEP_POR_EVENTO (evento material → la revalidación por cadencia
    encola el deep) o NO_VERIFICABLE (no se pudo confirmar el dato en una fuente primaria → queda para el operador).
    No toca la ficha. La ficha no vuelve a la lista hasta que cambien sus motivos."""
    from backend.agentes.ficha_store import StoreFichas
    tk = ticker.upper()
    dec = str(decision).upper()
    if dec not in DECISIONES_DEJAR:
        raise ValueError(f"{tk}: decisión inválida {dec}; válidas: {', '.join(DECISIONES_DEJAR)}")
    if len((nota or "").strip()) < MIN_NOTA:
        raise ValueError(f"{tk}: la nota tiene que decir por qué (≥{MIN_NOTA} caracteres)")
    fichas = fichas if fichas is not None else {k.upper(): v for k, v in StoreFichas().todos().items()}
    f = fichas.get(tk)
    if f is None or getattr(f, "estado", None) != "EN_REVISION":
        raise ValueError(f"{tk}: no está EN_REVISION")
    entry = {"ts": datetime.now(timezone.utc).isoformat(timespec="seconds"), "tipo": "deja", "ticker": tk,
             "firma": firma(f), "actor": actor, "decision": dec, "nota": nota.strip(),
             "motivos": list(getattr(f, "motivos_revision", None) or [])}
    _append_log(entry, log_path)
    return entry


def recientes(*, dias: int = 7, log_path: Path | None = None, ahora: datetime | None = None) -> list[dict]:
    """Lo hecho en los últimos `dias` (para el resumen al operador y el anexo de la auditoría)."""
    ahora = ahora or datetime.now(timezone.utc)
    out = []
    for e in _log(log_path):
        try:
            t = datetime.fromisoformat(str(e.get("ts")))
        except ValueError:
            continue
        if (ahora - (t if t.tzinfo else t.replace(tzinfo=timezone.utc))).days <= dias:
            out.append(e)
    return out
