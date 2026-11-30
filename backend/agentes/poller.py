"""Poller de filings (doc 85 F1) — el corazón del "vigilar". Núcleo PURO (inyectable); el ops hace la red.

Para los nombres vigilados (posiciones + banca), trae filings recientes, los clasifica (event_monitor) y:
- un filing REVISION/periódico POSTERIOR a lo que vio la tesis → marca la ficha EN_REVISION (invalida vigencia);
- junta los eventos materiales (DURO/REVISION/DILUCION) como ALERTAS para el PM.
Marca su corrida en pipeline_estado (el dead-man's-switch). NO llama a LLM.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date

from backend.agentes.event_monitor import EventoClasificado, clasificar_filings


@dataclass
class ResultadoPoll:
    eventos: list[EventoClasificado] = field(default_factory=list)   # materiales (no IGNORAR), por nombre
    en_revision: list[str] = field(default_factory=list)            # tickers que pasaron a EN_REVISION
    duros: list[EventoClasificado] = field(default_factory=list)    # tier DURO (→ regla de salida, F2)
    consultados: int = 0            # fichas que se intentaron pollear
    errores: int = 0               # descargas que fallaron (filings_fn lanzó) — F5: distinguir 'vacío' de 'EDGAR caído'

    def cobertura_ok(self, *, umbral: float = 0.95) -> bool:
        """F5 (2ª IA): ¿se resolvió ≥`umbral` de los tickers? El dead-man's switch solo debe marcar 'fresco' si el
        poller VIO algo — si EDGAR estuvo caído/limitando, `get_recent_filings` devuelve [] y parecería 'sin eventos',
        dejando el candado abierto sobre datos viejos. Con 0 fichas, no hay nada que vigilar → True (no bloquea)."""
        if self.consultados == 0:
            return True
        return (self.consultados - self.errores) / self.consultados >= umbral


def _fecha_de(e: EventoClasificado) -> date | None:
    try:
        return date.fromisoformat(e.fecha) if e.fecha else None
    except Exception:  # noqa: BLE001
        return None


def pollear(fichas: dict, *, filings_fn, hoy: date | None = None) -> ResultadoPoll:
    """Núcleo puro. `fichas` = ticker→Ficha. `filings_fn(ticker)` → lista de filings recientes (inyectable).
    Marca EN_REVISION las fichas con un evento REVISION/periódico POSTERIOR a `conocido_hasta`/`visto_hasta`.
    NO guarda (el caller persiste); muta `ficha.estado` in-place para que el store lo escriba."""
    hoy = hoy or date.today()
    res = ResultadoPoll()
    for tk, f in (fichas or {}).items():
        res.consultados += 1
        try:
            filings = filings_fn(tk)                 # F5: un fallo de descarga LANZA → se cuenta como error (no 'vacío')
        except Exception:  # noqa: BLE001 — EDGAR caído / rate-limit → NO es 'sin eventos'; baja la cobertura
            res.errores += 1
            continue
        eventos = clasificar_filings(tk, filings)
        if not eventos:
            continue
        res.eventos.extend(eventos)
        res.duros.extend([e for e in eventos if e.tier == "DURO"])
        # vigencia: un REVISION posterior a lo que vio la tesis → EN_REVISION (si ya no está VENCIDA/ROTA).
        # REFERENCIA = max(conocido_hasta, fecha_deep): un re-deep (fecha_deep=hoy) frena el loop de un 8-K viejo
        # entre dos 10-Q (triangulación 2ª IA, F1). También da referencia a extranjeros sin XBRL (conocido_hasta=None).
        ref = max(getattr(f, "conocido_hasta", None) or "", getattr(f, "fecha_deep", None) or "")
        # F4 (2ª IA): DILUCION cuenta igual que REVISION — un 424B/ATM/S-3 entre dos 10-Q deja el share count viejo y
        # la zona COMPRA artificialmente barata → EN_REVISION cierra el candado hasta re-deepear con acciones frescas.
        recientes = [e for e in eventos if e.tier in ("REVISION", "DILUCION")
                     and (_fecha_de(e) is None or not ref or (e.fecha or "") > ref)]
        if recientes and getattr(f, "estado", None) == "VIGENTE":
            f.estado = "EN_REVISION"
            res.en_revision.append(tk.upper())
    return res


def revalidaciones_a_encolar(fichas, *, posiciones, cap: int = 3) -> list[str]:
    """Qué NO-tenencias mandar a REVALIDACIÓN (delta-deep barato). Triangulación 2ª IA (F1): se encola por ESTADO, no
    por transición — TODA no-tenencia que ESTÁ en EN_REVISION (no solo las que pasaron en ESTA llamada del poller),
    para cachar las que quedaron trabadas. El dedup de la cola evita duplicados; `fecha_deep` frena el loop. Hasta `cap`
    por corrida, las MÁS VIEJAS primero (por fecha_deep). `fichas` = {ticker: Ficha}. Las tenencias las cubre la salida."""
    pos = {t.upper() for t in (posiciones or set())}
    cand = [(tk.upper(), getattr(f, "fecha_deep", None) or getattr(f, "conocido_hasta", None) or "")
            for tk, f in (fichas or {}).items()
            if tk.upper() not in pos and getattr(f, "estado", None) == "EN_REVISION"]
    cand.sort(key=lambda x: x[1])                 # más viejas (fecha_deep menor) primero
    return [tk for tk, _ in cand[:max(0, cap)]]


def _es_extranjero(ticker: str) -> bool:
    """Heurística: ticker con punto (mercado no-US) o numérico → sin filings SEC → el poller por EVENTO no lo alcanza."""
    t = (ticker or "").upper()
    return ("." in t) or t[:1].isdigit()


def revalidaciones_por_tiempo(fichas, *, posiciones, hoy, dias: int = 30, cap: int = 2) -> list[str]:
    """TTL para los nombres que el poller por EVENTO NO puede ver (EXTRANJEROS sin filings SEC): una ficha VIGENTE
    no-tenencia cuya evidencia (`conocido_hasta`) tiene más de `dias` → revalidar por tiempo. Auditoría 2026-11-27:
    sin esto la ficha de un extranjero nunca se refresca (su vigencia es por evento, y el evento es un filing SEC que
    no existe). ~42% de las altas del operador son extranjeras. Las US las cubre el poller por evento."""
    pos = {t.upper() for t in (posiciones or set())}
    try:
        hoy_d = hoy if hasattr(hoy, "year") else date.fromisoformat(str(hoy)[:10])
    except Exception:  # noqa: BLE001
        return []
    # REFERENCIA = fecha_deep (NO conocido_hasta, que es None en extranjeros → loop eterno sobre los mismos 2, F2 2ª IA).
    cand: list[tuple[str, str]] = []
    for tk, f in (fichas or {}).items():
        tku = tk.upper()
        if tku in pos or not _es_extranjero(tku) or getattr(f, "estado", None) != "VIGENTE":
            continue
        ref = getattr(f, "fecha_deep", None) or getattr(f, "conocido_hasta", None)
        try:
            viejo = ref is None or (hoy_d - date.fromisoformat(str(ref)[:10])).days >= dias
        except Exception:  # noqa: BLE001 — fecha ilegible → tratar como vieja
            viejo = True
        if viejo:
            cand.append((tku, ref or ""))
    cand.sort(key=lambda x: x[1])                 # ROTA por el más viejo (fecha_deep menor) primero
    return [tk for tk, _ in cand[:max(0, cap)]]
