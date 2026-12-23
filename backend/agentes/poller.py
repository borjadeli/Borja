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
    consultados: int = 0            # fichas SEC que se intentaron pollear (excluye no-SEC, review IA2 #3)
    errores: int = 0               # descargas que fallaron (filings_fn lanzó TimeoutError/RetryError) — EDGAR caído
    no_sec: int = 0                # fichas sin CIK (extranjeras): NO cuentan como error (no reportan a la SEC)

    def cobertura_ok(self, *, umbral: float = 0.95) -> bool:
        """¿se resolvió ≥`umbral` de las fichas SEC? (review IA2 #3: los extranjeros SIN CIK no reportan a la SEC →
        NO son 'error de EDGAR'; si contaran, con >5% de fichas extranjeras la cobertura daría siempre <95% y el
        candado quedaría cerrado PARA SIEMPRE). El denominador son solo las fichas SEC consultadas. 0 SEC → True."""
        if self.consultados == 0:
            return True
        return (self.consultados - self.errores) / self.consultados >= umbral


def puede_marcar_fresco(n_fichas: int, rp: ResultadoPoll | None = None) -> tuple[bool, str]:
    """Regla ÚNICA del dead-man's-switch (poller horario + ciclo diario): 'fresco' = el poller VIGILÓ de verdad.
    (1) Con 0 fichas no vigiló NADA → NO fresco (incidente 16→21-12: el store vaciado marcaba 'fresco' igual, el
    candado seguía abierto y los 8-K de MOD/S/CENX/EXE aparecieron con 4-8 días de atraso sin que nada avisara).
    (2) Cobertura EDGAR ≥95% de las fichas SEC (`cobertura_ok`). Devuelve (ok, motivo si no)."""
    if n_fichas <= 0:
        return False, "0 fichas en el store: no se vigiló nada (¿store vaciado? revisar data/fichas_v2.json)"
    if rp is not None and not rp.cobertura_ok():
        return False, f"cobertura {rp.consultados - rp.errores}/{rp.consultados} < 95%"
    return True, ""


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
        if _es_extranjero(tk):                       # review IA2 #3: no reporta a la SEC → NO entra en la cobertura
            res.no_sec += 1                          #   (ni como consultado ni como error; lo cubre el TTL)
            continue
        res.consultados += 1
        try:
            filings = filings_fn(tk)                 # un fallo de descarga LANZA → se cuenta como error (no 'vacío')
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
            ev = recientes[-1]
            f.motivos_revision = list(getattr(f, "motivos_revision", None) or []) + [
                f"filing {ev.tipo}{(' ' + ','.join(ev.items)) if ev.items else ''} del {ev.fecha or '?'} "
                f"({ev.tier}) posterior a la tesis → revalidar"]
            res.en_revision.append(tk.upper())
    return res


_CLASE_RANK = {"core": 3, "satelite": 2, "especulativa": 1, "watchlist": 0}


def prioridad_revalidacion(f) -> tuple:
    """Prioridad de revalidación (triangulación: el presupuesto limitado va primero a lo que PODRÍA comprarse, no a
    lo más viejo). Mayor = antes. Orden: (1) CLASE (core>satelite>espec>watchlist), (2) CERCANÍA a la zona de compra
    (dist_a_compra chica/negativa = cerca de comprable), (3) antigüedad de la tesis como desempate (más vieja antes)."""
    clase = _CLASE_RANK.get((getattr(f, "clase_d4", None) or "").lower(), 0)
    lat = getattr(f, "latido", None)
    dist = getattr(lat, "dist_a_compra", None) if lat else None
    cercania = -abs(dist) if dist is not None else -9e9   # cerca de la zona (dist≈0) → más alta; sin dato → la más baja
    antiguedad = getattr(f, "fecha_deep", None) or getattr(f, "conocido_hasta", None) or ""
    return (clase, cercania, _neg_fecha(antiguedad))      # review IA1 #13.2: SIEMPRE una tupla (no mezclar str/tuple)


def _neg_fecha(fecha_iso: str):
    """Para ordenar 'más vieja primero' dentro del mismo nivel de prioridad (fecha menor = más prioritaria). SIEMPRE
    devuelve una tupla de 3 ints (sin fecha → (0,0,0)) → el desempate nunca compara tipos distintos (#13.2)."""
    partes = [int(x) for x in str(fecha_iso)[:10].replace("-", " ").split() if x.isdigit()]
    partes = (partes + [0, 0, 0])[:3]
    return tuple(-x for x in partes)


def _deep_reciente(f, hoy: date, min_dias: int) -> bool:
    """¿La ficha se (re)escribió con un deep hace MENOS de `min_dias`? fecha_deep ausente/ilegible → no reciente."""
    fd = getattr(f, "fecha_deep", None)
    if not fd or min_dias <= 0:
        return False
    try:
        return (hoy - date.fromisoformat(str(fd)[:10])).days < min_dias
    except (ValueError, TypeError):
        return False


def revalidaciones_a_encolar(fichas, *, posiciones, cap: int = 3, hoy: date | None = None,
                             min_dias_desde_deep: int = 7) -> list[str]:
    """Qué NO-tenencias mandar a REVALIDACIÓN (delta-deep barato). Por ESTADO (F1): TODA no-tenencia EN_REVISION, no
    solo las de esta llamada → cacha las trabadas; el dedup de la cola evita duplicados. Hasta `cap` por corrida,
    ordenadas por PRIORIDAD (clase × cercanía a zona; antigüedad desempata) — la obligación de las que no entran
    PERSISTE (siguen EN_REVISION → el ciclo siguiente las toma). `fichas` = {ticker: Ficha}. Tenencias → la salida.

    EXCLUYE las que tuvieron un deep hace < `min_dias_desde_deep` (incidente 2026-12-21): una ficha que sale de un
    deep FRESCO todavía EN_REVISION no se arregla con OTRO deep idéntico (p.ej. la regla dual-class de OSCR/HIMS es
    estructural) → re-encolarla cada día era un gasto diario sin fin. El PM las VE igual (sección de fichas no
    comprables del packet) y puede pedir SOLICITAR_DEEP explícito; un evento material las re-encola por su lado."""
    hoy = hoy or date.today()
    pos = {t.upper() for t in (posiciones or set())}
    cand = [(tk.upper(), prioridad_revalidacion(f))
            for tk, f in (fichas or {}).items()
            if tk.upper() not in pos and getattr(f, "estado", None) == "EN_REVISION"
            and not _deep_reciente(f, hoy, min_dias_desde_deep)]
    cand.sort(key=lambda x: x[1], reverse=True)   # mayor prioridad primero
    return [tk for tk, _ in cand[:max(0, cap)]]


def _es_extranjero(ticker: str) -> bool:
    """Heurística: ticker con punto (mercado no-US) o numérico → sin filings SEC → el poller por EVENTO no lo alcanza."""
    t = (ticker or "").upper()
    return ("." in t) or t[:1].isdigit()


def revalidaciones_por_tiempo(fichas, *, posiciones, hoy, dias: int | None = None, cap: int = 2) -> list[str]:
    """TTL para los nombres que el poller por EVENTO NO puede ver (EXTRANJEROS sin filings SEC): una ficha VIGENTE
    no-tenencia cuya evidencia (`conocido_hasta`) tiene más de `dias` → revalidar por tiempo. Auditoría 2026-11-27:
    sin esto la ficha de un extranjero nunca se refresca (su vigencia es por evento, y el evento es un filing SEC que
    no existe). ~42% de las altas del operador son extranjeras. Las US las cubre el poller por evento."""
    # auditoría tanda 4 (IA2, operador 23-12): el plazo es el MISMO TTL de la ficha (≈ un trimestre: la ficha vive hasta
    # los resultados siguientes) y las TENENCIAS entran (antes quedaban afuera: una tenencia extranjera vencía y nadie
    # la re-deepeaba). Tenencias primero; VIGENTE o ya VENCIDA.
    from backend.agentes.ficha import _TTL_EXTRANJERO_DIAS
    dias = _TTL_EXTRANJERO_DIAS if dias is None else dias
    pos = {t.upper() for t in (posiciones or set())}
    try:
        hoy_d = hoy if hasattr(hoy, "year") else date.fromisoformat(str(hoy)[:10])
    except Exception:  # noqa: BLE001
        return []
    # REFERENCIA = fecha_deep (NO conocido_hasta, que es None en extranjeros → loop eterno sobre los mismos 2, F2 2ª IA).
    cand: list[tuple[str, str]] = []
    for tk, f in (fichas or {}).items():
        tku = tk.upper()
        if not _es_extranjero(tku) or getattr(f, "estado", None) not in ("VIGENTE", "VENCIDA"):
            continue
        ref = getattr(f, "fecha_deep", None) or getattr(f, "conocido_hasta", None)
        try:
            viejo = ref is None or (hoy_d - date.fromisoformat(str(ref)[:10])).days >= dias
        except Exception:  # noqa: BLE001 — fecha ilegible → tratar como vieja
            viejo = True
        if viejo:
            cand.append((tku, ref or ""))
    cand.sort(key=lambda x: (x[0] not in pos, x[1]))   # tenencias primero; después ROTA por el más viejo
    return [tk for tk, _ in cand[:max(0, cap)]]
