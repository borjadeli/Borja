"""Ledger de decisiones del PM (v2 Fase 4, doc 55 §1.4 + §4).

Registro **append-only e inmutable** de cada decisión del PM. Igual patrón que el ledger fiel
(`backend/ledger/core.py`): el log de eventos es la verdad; el estado (si un falsador se cumplió, el
hit-rate, el Brier) es SIEMPRE una **proyección** del log, nunca se guarda mutado.

Eventos (una línea JSON por evento, con `tipo`):
- `decision`            — el PM decidió sobre un nombre: acción, peso objetivo vs resultante, marca
                          "PM+clip" (none/local_simple/agregada), tesis, falsador fechado, convicción,
                          precio, hashes (dossier/IPS), versiones prompt/modelo, veredicto del verificador,
                          y las objeciones del auditor como **predicciones falsables**.
- `resolucion_falsador` — al vencer `fecha_limite`: `disparado` (tesis FALSADA) | `no_disparado` (se
                          sostuvo). El **signo está fijado en el schema** (doc 55 §4.8).
- `resolucion_objecion` — puntuación ex-post de una objeción del auditor (`acertada` | `errada`).

Métricas (proyección): hit-rate de falsadores por bucket de convicción con conteos (doc 55 §4.8:
"alta: 7/12", NO un número único), Brier de calibración, N resueltos (el caller exige N≥20-30 antes de
inyectarlo al PM).
"""
from __future__ import annotations

import json
import uuid
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, Field

from backend.agentes.schemas import AuditReport, PMAccion

_LEDGER_PATH = Path(__file__).resolve().parent.parent.parent / "data" / "ledger_decisiones_v2.jsonl"

# Buckets de convicción para el hit-rate calibrado (doc 55 §4.8: conteos por bucket, no número único).
BUCKETS: tuple[tuple[str, float, float], ...] = (
    ("alta", 0.67, 1.01),
    ("media", 0.34, 0.67),
    ("baja", 0.0, 0.34),
)

ClipTipo = Literal["none", "local_simple", "agregada"]          # "PM+clip" para la atribución (doc 55 §4.1)
EstadoFalsador = Literal["disparado", "no_disparado"]           # disparado = tesis FALSADA; no_disparado = se sostuvo
EstadoObjecion = Literal["acertada", "errada"]
EstadoBull = Literal["materializado", "no_materializado"]       # ¿el escenario bull se dio al horizonte? (doc 74 D1)


# --------------------------------------------------------------------------- eventos (inmutables)

class ObjecionRegistrada(BaseModel):
    """Objeción del auditor como predicción falsable puntuable ex-post (doc 55 §4.4)."""
    tipo: str
    detalle: str
    severidad: str
    horizonte_fecha: str | None = None       # YYYY-MM-DD para puntuarla (si es una predicción con plazo)
    ticker: str | None = None                # tanda 3 (B7): orden a la que apunta (None = cartera/decisión entera)


def _objeciones(auditoria) -> list[ObjecionRegistrada]:
    return [ObjecionRegistrada(tipo=o.tipo, detalle=o.detalle, severidad=o.severidad,
                               ticker=(getattr(o, "ticker", None) or None))
            for o in (auditoria.objeciones if auditoria else [])]


class RegistroDecision(BaseModel):
    tipo: Literal["decision"] = "decision"
    decision_id: str = Field(default_factory=lambda: uuid.uuid4().hex[:16])
    ts: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    ciclo: str                                # fecha del ciclo semanal o id del evento (point-in-time)
    ticker: str
    accion: str                               # schemas.AccionTipo
    peso_objetivo: float
    peso_resultante: float                    # tras el clip del IPS (= objetivo si no hubo clip)
    clip: ClipTipo = "none"
    tesis: str
    falsador_afirmacion: str                  # texto del PM (nota legible; puede diferir del dossier → diff visible)
    falsador_fecha_limite: str                # YYYY-MM-DD
    # 29-12 (corrida 28-12): el PM los escribe en cada acción y se tiraban al registrar → la corrida siguiente no veía
    # su propia condición de venta ni lo que mataría la tesis. None = legacy.
    falsador_que_lo_mataria: str | None = None
    que_me_haria_vender: str | None = None
    # 30-12 (IA1 H1): el porqué del tamaño también se tiraba (salvo en compras fuera de zona). Y el motivo por el que el
    # gate no autorizó lo pedido (IA2 H2: el 24 y el 29-12 ON quedó en 0% sin causa en el ledger; fue la verificación
    # ciega). None = legacy / sin diferencia.
    por_que_ese_tamano: str | None = None
    motivo_gate: str | None = None
    # P0.2 (doc 91) — falsador ESTRUCTURADO del dossier (fuente de verdad, correctamente firmado: lo escribió el
    # Analista con {metrica,operador,umbral,consecuencia,vara_externa}). El PM NO lo reescribe → no se invierte el
    # signo. La resolución ex-post debe evaluar ESTE predicado, no el texto libre del PM. None = legacy.
    falsador_dossier: dict | None = None
    conviccion_0_1: float
    ejecutada: bool = True                     # ¿la acción movió el libro? (False = intención/bloqueada)
    reevaluado_por_auditor: bool = False       # el PM re-decidió tras una objeción media+ del Auditor (modificación vs reconfirmación)
    # r11 P1-4 — entrada fuera de zona COMPRA (doc 80 §H): se MIDE aparte (shadow pm_solo_en_zona).
    zona_al_entrar: str | None = None          # zona de la ficha al entrar (COMPRA/MANTENER/RECORTE/SALIDA)
    fuera_de_zona: bool = False                 # el aumento se admitió NO estando en zona COMPRA
    justificacion_zona: str | None = None       # el por_qué del PM cuando entró fuera de zona
    precio: float | None = None
    dossier_hash: str | None = None
    verif_veredicto: str | None = None        # pass/review/fail
    estado_ficha_al_decidir: str | None = None  # VIGENTE / EN_REVISION / … (auditoría tanda 2: vender sobre una ficha
    #   en revisión es válido, pero queda RASTRO de sobre qué evidencia se decidió)
    ips_hash: str = ""
    prompt_version: str = ""
    metodo_version: str = ""                   # epoch del método (doc 93 §5): separa antes/después al medir
    model: str = ""
    objeciones_auditor: list[ObjecionRegistrada] = Field(default_factory=list)
    # Puente económico (doc 74 D1) — snapshot para puntuar ex-post si Tier B mejora la OPORTUNIDAD, no solo
    # viste de números. prob_bull = P(bull) que asignó el analista (la predicción a puntuar con Brier);
    # prob_bull_implicita = P(bull) que EXIGE el precio (contexto, no se puntúa). Todo opcional = legacy.
    prob_bull: float | None = None
    prob_bull_implicita: float | None = None
    horizonte_bull_fecha: str | None = None   # YYYY-MM-DD en que se resuelve el bull (hoy + años del escenario)
    escenarios: list[dict] = Field(default_factory=list)      # snapshot: nombre/metrica/multiplo/anios/prob


class RegistroCartera(BaseModel):
    """Decisión a nivel CARTERA de una sesión del PM (B5, triangulación 2026-12-09 + directiva del operador 'la
    caja se justifica IGUAL que una empresa'). Persiste el `razon_timing`, el plan (deseada vs autorizada) y los
    deeps pedidos, que antes SOLO vivían en el stdout → se perdían (la memoria por ticker no los veía). Uno por
    ciclo, append-only. Es el registro de la decisión de CAJA tanto como de la de capital."""
    tipo: Literal["cartera"] = "cartera"
    ts: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    ciclo: str
    operar_ahora: bool
    razon_timing: str = ""
    caja_previa: float = 0.0
    caja_final: float = 0.0
    cartera_previa: dict[str, float] = Field(default_factory=dict)      # pesos antes de decidir
    cartera_deseada: dict[str, float] = Field(default_factory=dict)     # lo que propuso el PM (pre-gate)
    cartera_autorizada: dict[str, float] = Field(default_factory=dict)  # lo que pasó el gate (pesos_finales)
    deeps_pedidos: list[str] = Field(default_factory=list)
    clip: str = "none"
    restricciones: list[str] = Field(default_factory=list)             # reglas del IPS que activaron holgura
    metodo_version: str = ""                                           # epoch del método (doc 93 §5)
    # auditoría tanda 3 (B5): las DOS rondas del Auditor. Antes la 1ª se pisaba con la re-auditoría y no quedaba en
    # ningún lado (el 22-12 no se pudo reconstruir qué objetó primero). Vacías = sin auditoría en esa ronda.
    auditoria_inicial: list[ObjecionRegistrada] = Field(default_factory=list)
    auditoria_final: list[ObjecionRegistrada] = Field(default_factory=list)
    demoradas: list[str] = Field(default_factory=list)                  # compras demoradas 1 ciclo por el Auditor
    motivos_gate: dict[str, str] = Field(default_factory=dict)          # 30-12: por qué no pasó lo pedido, por nombre


class ResolucionFalsador(BaseModel):
    tipo: Literal["resolucion_falsador"] = "resolucion_falsador"
    ts: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    decision_id: str
    estado: EstadoFalsador
    nota: str | None = None


class ResolucionBull(BaseModel):
    tipo: Literal["resolucion_bull"] = "resolucion_bull"
    ts: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    decision_id: str
    estado: EstadoBull
    nota: str | None = None


class ResolucionObjecion(BaseModel):
    tipo: Literal["resolucion_objecion"] = "resolucion_objecion"
    ts: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    decision_id: str
    objecion_idx: int                         # índice en objeciones_auditor de la decisión
    estado: EstadoObjecion
    nota: str | None = None


# --------------------------------------------------------------------------- proyecciones

class CalibracionBucket(BaseModel):
    bucket: str
    n: int = 0                                # falsadores resueltos en el bucket
    sostenidos: int = 0                       # no_disparado (tesis se sostuvo)
    falsados: int = 0                         # disparado (tesis falsada)


class Metricas(BaseModel):
    n_resueltos: int = 0                      # total de falsadores vencidos y resueltos
    brier: float | None = None                # calibración de convicción (None si no hay resueltos)
    hit_rate_falsadores: float | None = None  # fracción de falsadores que se cumplieron (disparado/resueltos)
    por_bucket: list[CalibracionBucket] = Field(default_factory=list)
    objeciones_resueltas: int = 0
    objeciones_acertadas: int = 0
    # Calibración del puente económico (doc 74 D1): Brier de la P(bull) del analista vs si el bull se dio.
    n_bull_resueltos: int = 0
    brier_bull: float | None = None


def _bucket(conv: float) -> str:
    for nombre, lo, hi in BUCKETS:
        if lo <= conv < hi:
            return nombre
    return "alta" if conv >= 1.0 else "baja"


# --------------------------------------------------------------------------- ledger

class LedgerDecisiones:
    """Wrapper del log JSONL append-only. Inyectá `path` para tests (ej. tmp_path)."""

    def __init__(self, path: Path | str | None = None):
        self.path = Path(path or _LEDGER_PATH)

    # --- escritura (solo append; nunca reescribe ni muta) ---

    def _append(self, evento: BaseModel) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.path.open("a", encoding="utf-8") as f:
            f.write(evento.model_dump_json() + "\n")

    def registrar_decision(self, accion: PMAccion, *, ciclo: str,
                            peso_resultante: float | None = None, ejecutada: bool = True,
                            clip: ClipTipo = "none", precio: float | None = None,
                            verif_veredicto: str | None = None, ips_hash: str = "",
                            prompt_version: str = "", metodo_version: str = "", model: str = "",
                            auditoria: AuditReport | None = None, bull: dict | None = None,
                            fuera_de_zona: bool = False, zona_al_entrar: str | None = None,
                            reevaluado: bool = False, falsador_dossier: dict | None = None,
                            estado_ficha: str | None = None, motivo_gate: str | None = None) -> str:
        """Append de una decisión del PM. Devuelve `decision_id`. `peso_resultante` = objetivo si no hubo clip.

        La convicción (P tesis se sostiene, insumo del Brier) la lleva la propia `PMAccion`. `bull` = snapshot
        del puente económico (doc 74 D1): {prob, prob_implicita, horizonte_fecha, escenarios}.
        """
        objeciones = _objeciones(auditoria)
        b = bull or {}
        reg = RegistroDecision(
            ciclo=ciclo, ticker=accion.ticker.upper(), accion=accion.accion,
            peso_objetivo=accion.peso_objetivo,
            peso_resultante=accion.peso_objetivo if peso_resultante is None else peso_resultante,
            clip=clip, ejecutada=ejecutada, reevaluado_por_auditor=reevaluado, tesis=accion.tesis,
            falsador_afirmacion=accion.falsador.afirmacion,
            falsador_fecha_limite=accion.falsador.fecha_limite,
            falsador_que_lo_mataria=(getattr(accion.falsador, "que_lo_mataria", "") or "").strip() or None,
            que_me_haria_vender=(getattr(accion, "que_me_haria_vender", "") or "").strip() or None,
            por_que_ese_tamano=(getattr(accion, "por_que_ese_tamano", "") or "").strip() or None,
            motivo_gate=motivo_gate, falsador_dossier=falsador_dossier,
            conviccion_0_1=accion.conviccion_0_1, precio=precio, dossier_hash=accion.dossier_hash,
            zona_al_entrar=zona_al_entrar, fuera_de_zona=fuera_de_zona,
            justificacion_zona=(accion.por_que_ese_tamano if fuera_de_zona else None),
            verif_veredicto=verif_veredicto, estado_ficha_al_decidir=estado_ficha, ips_hash=ips_hash,
            prompt_version=prompt_version, metodo_version=metodo_version, model=model, objeciones_auditor=objeciones,
            prob_bull=b.get("prob"), prob_bull_implicita=b.get("prob_implicita"),
            horizonte_bull_fecha=b.get("horizonte_fecha"), escenarios=b.get("escenarios") or [])
        self._append(reg)
        return reg.decision_id

    def registrar_cartera(self, *, ciclo: str, operar_ahora: bool, razon_timing: str,
                          cartera_previa: dict[str, float], cartera_deseada: dict[str, float],
                          cartera_autorizada: dict[str, float], caja_final: float,
                          deeps_pedidos: list[str] | None = None, clip: str = "none",
                          restricciones: list[str] | None = None, metodo_version: str = "",
                          auditoria_inicial: AuditReport | None = None, auditoria_final: AuditReport | None = None,
                          demoradas: list[str] | None = None,
                          motivos_gate: dict[str, str] | None = None) -> RegistroCartera:
        """B5: persiste la decisión a nivel CARTERA (razon_timing + plan + deeps) de una sesión del PM."""
        prev = {t.upper(): float(w) for t, w in (cartera_previa or {}).items() if w}
        reg = RegistroCartera(
            ciclo=ciclo, operar_ahora=operar_ahora, razon_timing=razon_timing or "",
            caja_previa=round(1.0 - sum(prev.values()), 6), caja_final=round(float(caja_final), 6),
            cartera_previa=prev,
            cartera_deseada={t.upper(): float(w) for t, w in (cartera_deseada or {}).items() if w},
            cartera_autorizada={t.upper(): float(w) for t, w in (cartera_autorizada or {}).items() if w},
            deeps_pedidos=[t.upper() for t in (deeps_pedidos or [])], clip=clip,
            restricciones=list(restricciones or []), metodo_version=metodo_version,
            auditoria_inicial=_objeciones(auditoria_inicial), auditoria_final=_objeciones(auditoria_final),
            demoradas=[t.upper() for t in (demoradas or [])],
            motivos_gate={t.upper(): str(m) for t, m in (motivos_gate or {}).items() if m})
        self._append(reg)
        return reg

    def ultima_cartera(self) -> RegistroCartera | None:
        """La última decisión de cartera registrada (para dar continuidad al PM: su propio plan previo)."""
        cs = [e for e in self._eventos() if e.get("tipo") == "cartera"]
        return RegistroCartera.model_validate(cs[-1]) if cs else None

    def carteras(self) -> list[RegistroCartera]:
        """Todas las decisiones de cartera, en orden de append (viejo→nuevo). Lectura para el dashboard."""
        return [RegistroCartera.model_validate(e) for e in self._eventos() if e.get("tipo") == "cartera"]

    def resolver_falsador(self, decision_id: str, estado: EstadoFalsador, *, nota: str | None = None) -> None:
        self._append(ResolucionFalsador(decision_id=decision_id, estado=estado, nota=nota))

    def resolver_bull(self, decision_id: str, estado: EstadoBull, *, nota: str | None = None) -> None:
        self._append(ResolucionBull(decision_id=decision_id, estado=estado, nota=nota))

    def resolver_objecion(self, decision_id: str, objecion_idx: int, estado: EstadoObjecion, *,
                          nota: str | None = None) -> None:
        self._append(ResolucionObjecion(decision_id=decision_id, objecion_idx=objecion_idx,
                                         estado=estado, nota=nota))

    # --- lectura / proyección ---

    def _eventos(self) -> list[dict]:
        if not self.path.exists():
            return []
        out: list[dict] = []
        for linea in self.path.read_text(encoding="utf-8").splitlines():
            linea = linea.strip()
            if linea:
                out.append(json.loads(linea))
        return out

    def decisiones(self) -> list[RegistroDecision]:
        return [RegistroDecision.model_validate(e) for e in self._eventos() if e.get("tipo") == "decision"]

    def resoluciones_falsador(self) -> dict[str, str]:
        """{decision_id: estado} de los falsadores RESUELTOS (disparado=tesis falsada / no_disparado=se sostuvo).
        Para Parte C §4.C (matriz hipótesis correcta/incorrecta × retorno). Puro, deriva del log."""
        return {e["decision_id"]: e["estado"] for e in self._eventos()
                if e.get("tipo") == "resolucion_falsador" and e.get("decision_id")}

    def memoria_por_ticker(self, hoy: date | None = None,
                           tenencias: set[str] | None = None) -> dict[str, dict]:
        """Memoria activa Capa 1 (Parte C §2, triangulación IA1+IA2). Por ticker:
        - `original`: tesis de ENTRADA del EPISODIO vigente = primer comprar/aumentar EJECUTADO; se RESETEA tras
          una salida total EJECUTADA (r13 B3/#4: una venta NO ejecutada ya NO cierra el episodio).
        - `ultima`: última decisión, marcando si se EJECUTÓ (el PM no debe creer que compró algo que el gate frenó).
        - `falsador`: el de la última decisión; `vencido` SOLO si pasó su fecha (parseada ISO) y NO está resuelto;
          `resuelto` si ya tiene resolución (r13 #5: antes un falsador resuelto quedaba "VENCIDO" para siempre, y
          una fecha no-ISO nunca vencía por comparar texto).
        SIN precio de entrada ni PnL (anti-disposición, §3). Orden: las TENENCIAS actuales primero (r13 #8: que no
        se caigan del recorte del packet), después por RECENCIA. NO incluye objeciones del Auditor: hoy no están
        atribuidas por ticker (AuditObjecion sin campo ticker) y mostrarlas pegaba la objeción al nombre equivocado
        (r13 B2); vuelven cuando el Auditor emita la objeción con su ticker. INFORMA, no obliga."""
        hoy = hoy or date.today()
        tenencias = {t.upper() for t in (tenencias or set())}
        resueltos = {e["decision_id"] for e in self._eventos() if e.get("tipo") == "resolucion_falsador"}
        out: dict[str, dict] = {}
        for d in self.decisiones():                     # orden cronológico (append-only)
            tk = d.ticker.upper()
            m = out.setdefault(tk, {"ticker": tk, "original": None})
            # r13 #4: solo una salida EJECUTADA cierra el episodio (una venta bloqueada/no operada NO).
            cerrada = d.ejecutada and (d.accion in ("vender", "caja")
                                       or (d.peso_resultante is not None and d.peso_resultante <= 1e-9))
            if cerrada:
                m["original"] = None                    # episodio cerrado → la próxima entrada es un original nuevo
                m.pop("_fals_umbral", None)
                m.pop("vender", None)
            elif m["original"] is None and d.accion in ("comprar", "aumentar") and d.ejecutada:
                m["original"] = {"ciclo": d.ciclo, "tesis": d.tesis}
                m.pop("_fals_umbral", None)             # el falsador de la ESPERA ("esperar fue un error si…") no es
                m.pop("vender", None)                   # el de la posición que se abre ahora
            m["ultima"] = {"ciclo": d.ciclo, "accion": d.accion, "tesis": d.tesis,
                           "conviccion": d.conviccion_0_1, "ejecutada": d.ejecutada, "motivo_gate": d.motivo_gate}
            resuelto = d.decision_id in resueltos
            vencido = False
            if d.falsador_fecha_limite and not resuelto:
                try:
                    vencido = date.fromisoformat(d.falsador_fecha_limite) <= hoy    # r13 #5: parseo ISO real
                except ValueError:
                    vencido = False
            fals = {"afirmacion": d.falsador_afirmacion, "fecha": d.falsador_fecha_limite,
                    "vencido": vencido, "resuelto": resuelto, "ciclo": d.ciclo,
                    "mataria": d.falsador_que_lo_mataria}
            # 29-12 (corrida 28-12): el PM reescribió en prosa ("el margen vuelve al valle") los falsadores con métrica
            # y umbral de sus 10 posiciones, y la memoria mostraba solo el último → la corrida siguiente perdía el
            # umbral. Dentro del episodio se muestra el último CON umbral y, al lado, la reescritura (sus palabras).
            if cerrada:
                m["falsador"] = fals                    # la salida cierra el episodio: el próximo no hereda nada
            elif tiene_umbral(d.falsador_afirmacion, d.falsador_que_lo_mataria):
                m["_fals_umbral"] = fals
                m["falsador"] = fals
            elif m.get("_fals_umbral"):
                m["falsador"] = {**m["_fals_umbral"], "reescrito": {"ciclo": d.ciclo,
                                                                     "afirmacion": d.falsador_afirmacion}}
            else:
                m["falsador"] = fals
            if d.que_me_haria_vender and not cerrada:
                m["vender"] = {"ciclo": d.ciclo, "texto": d.que_me_haria_vender}
            m["_ts"] = d.ts
        # H8 (auditoría tanda 4, caso ICHR 22/23-12): un rechazo del PM NO genera registro `decision` (vive solo en
        # el razon_timing de la cartera). Si la última decisión de un nombre quedó SIN ejecutar y después hubo otras
        # corridas del PM que no lo operaron, la "última" NO es la última palabra: el PM la leía como una orden
        # pendiente y la "ejecutaba" sin dato nuevo. Se agrega cuántas corridas vinieron después y lo que el PM
        # escribió de ese nombre en la más reciente que lo menciona (sus palabras, sin interpretar).
        carteras = [(c.ts if c.ts.tzinfo else c.ts.replace(tzinfo=timezone.utc), c.razon_timing or "")
                    for c in self.carteras()]
        for tk, m in out.items():
            ult = m.get("ultima") or {}
            if ult.get("ejecutada", True) or ult.get("accion") not in _ACCIONES_QUE_OPERAN or "_ts" not in m:
                continue                            # caja/mantener nunca "se ejecutan": no es una orden frenada
            t0 = m["_ts"] if m["_ts"].tzinfo else m["_ts"].replace(tzinfo=timezone.utc)
            despues = [(ts, txt) for ts, txt in carteras if ts > t0 + timedelta(seconds=60)]
            if not despues:
                continue
            menciona = [(ts, txt) for ts, txt in despues if _extracto_ticker(txt, tk)]
            ts_m, txt_m = menciona[-1] if menciona else (None, "")
            m["despues"] = {"corridas": len(despues), "ultima_corrida": despues[-1][0].strftime("%Y-%m-%d %H:%MZ"),
                            "mencion": ts_m.strftime("%Y-%m-%d %H:%MZ") if ts_m else None,
                            "extracto": _extracto_ticker(txt_m, tk) if ts_m else None}
            if ts_m is not None:
                m["_ts"] = max(t0, ts_m)            # lo discutido hace poco no se cae del recorte del packet
        # r13 #8: tenencias primero (no se caen del recorte del packet); dentro de cada grupo, recientes primero.
        ordenado = dict(sorted(out.items(),
                               key=lambda kv: (0 if kv[0] in tenencias else 1, -kv[1]["_ts"].timestamp())))
        for m in ordenado.values():
            m.pop("_ts", None)
            m.pop("_fals_umbral", None)
        return ordenado

    def sesiones_ops_en_semana(self, hoy: date, *, excluir_ciclo: str | None = None) -> int:
        """Cantidad de SESIONES (ciclos distintos) con al menos una operación EJECUTADA en la SEMANA
        CALENDARIO (ISO) de `hoy` — es lo que mide `max_ops_semana` del IPS (sesiones con ops, no órdenes;
        no cuenta intenciones ni bloqueadas → sólo `ejecutada=True`). Auditoría P0 r2 (1a, 2).
        `excluir_ciclo`: las sesiones que ya había ANTES de ese ciclo (lo que vio esa corrida al decidir)."""
        wk = hoy.isocalendar()[:2]
        mueven = {"comprar", "vender", "aumentar", "recortar"}
        ciclos = {d.ciclo for d in self.decisiones()
                  if d.ejecutada and d.accion in mueven and d.ts.date().isocalendar()[:2] == wk
                  and d.ciclo != excluir_ciclo}
        return len(ciclos)

    def rotacion_en_semana(self, hoy: date, *, excluir: set[str] | None = None) -> float:
        """30-12 (IA2, A5): rotación ya autorizada en la SEMANA ISO de `hoy` — Σ por corrida que operó de
        min(Σaumentos, Σreducciones) entre la cartera previa y la autorizada. El IPS dice `turnover_max_semana` y el
        gate lo medía por corrida: tres corridas en la semana podían rotar 25% cada una."""
        wk = hoy.isocalendar()[:2]
        ex = {t.upper() for t in (excluir or set())}
        total = 0.0
        for c in self.carteras():
            if not c.operar_ahora or c.ts.date().isocalendar()[:2] != wk:
                continue
            prev, aut = c.cartera_previa or {}, c.cartera_autorizada or {}
            tks = (set(prev) | set(aut)) - ex
            inc = sum(max(0.0, aut.get(t, 0.0) - prev.get(t, 0.0)) for t in tks)
            dec = sum(max(0.0, prev.get(t, 0.0) - aut.get(t, 0.0)) for t in tks)
            total += min(inc, dec)
        return round(total, 6)

    def pendientes(self, hoy: date | None = None) -> list[RegistroDecision]:
        """Falsadores VENCIDOS (fecha_limite <= hoy) y aún sin resolver — insumo del monitor de eventos."""
        hoy = hoy or date.today()
        resueltos = {e["decision_id"] for e in self._eventos() if e.get("tipo") == "resolucion_falsador"}
        out = []
        for d in self.decisiones():
            if d.decision_id in resueltos:
                continue
            try:
                vence = date.fromisoformat(d.falsador_fecha_limite)
            except ValueError:
                continue
            if vence <= hoy:
                out.append(d)
        return out

    def pendientes_bull(self, hoy: date | None = None) -> list[RegistroDecision]:
        """Predicciones de bull VENCIDAS (horizonte_bull_fecha <= hoy) y sin resolver (doc 74 D1)."""
        hoy = hoy or date.today()
        resueltos = {e["decision_id"] for e in self._eventos() if e.get("tipo") == "resolucion_bull"}
        out = []
        for d in self.decisiones():
            if d.decision_id in resueltos or not d.horizonte_bull_fecha or d.prob_bull is None:
                continue
            try:
                if date.fromisoformat(d.horizonte_bull_fecha) <= hoy:
                    out.append(d)
            except ValueError:
                continue
        return out

    def metricas(self) -> Metricas:
        """Proyección: Brier + hit-rate de falsadores calibrado por bucket (doc 55 §4.8)."""
        eventos = self._eventos()
        decisiones = {d.decision_id: d for d in self.decisiones()}
        resoluciones = [e for e in eventos if e.get("tipo") == "resolucion_falsador"]

        buckets = {nombre: CalibracionBucket(bucket=nombre) for nombre, _, _ in BUCKETS}
        suma_brier = 0.0
        n = disparados = 0
        for r in resoluciones:
            d = decisiones.get(r["decision_id"])
            if d is None:                       # resolución sin decisión conocida: se ignora
                continue
            sostenido = r["estado"] == "no_disparado"
            outcome = 1.0 if sostenido else 0.0  # convicción = P(tesis se sostiene)
            suma_brier += (d.conviccion_0_1 - outcome) ** 2
            b = buckets[_bucket(d.conviccion_0_1)]
            b.n += 1
            b.sostenidos += int(sostenido)
            b.falsados += int(not sostenido)
            disparados += int(not sostenido)
            n += 1

        # Brier del puente económico (doc 74 D1): P(bull) del analista vs si el bull se materializó.
        suma_bull = 0.0
        n_bull = 0
        for r in (e for e in eventos if e.get("tipo") == "resolucion_bull"):
            d = decisiones.get(r["decision_id"])
            if d is None or d.prob_bull is None:
                continue
            outcome = 1.0 if r["estado"] == "materializado" else 0.0
            suma_bull += (d.prob_bull - outcome) ** 2
            n_bull += 1

        obj_res = [e for e in eventos if e.get("tipo") == "resolucion_objecion"]
        return Metricas(
            n_resueltos=n,
            brier=round(suma_brier / n, 4) if n else None,
            hit_rate_falsadores=round(disparados / n, 4) if n else None,
            por_bucket=[buckets[nombre] for nombre, _, _ in BUCKETS],
            objeciones_resueltas=len(obj_res),
            objeciones_acertadas=sum(1 for e in obj_res if e.get("estado") == "acertada"),
            n_bull_resueltos=n_bull,
            brier_bull=round(suma_bull / n_bull, 4) if n_bull else None)


_ACCIONES_QUE_OPERAN = ("comprar", "aumentar", "recortar", "vender")


def tiene_umbral(*textos: str | None) -> bool:
    """¿El falsador trae un número (umbral, fecha, monto)? El prompt del PM lo pide con métrica + umbral + fecha;
    sin ningún dígito es prosa ("el margen vuelve al valle") y no se puede resolver. Chequeo de FORMATO, no de
    contenido: no juzga si el umbral es bueno."""
    return any(ch.isdigit() for t in textos if t for ch in t)


def _extracto_ticker(texto: str, ticker: str, max_chars: int = 700) -> str:
    """Las oraciones del texto que nombran a `ticker` (palabra entera; para 'CSU.TO' también 'CSU') más las dos que
    siguen a cada una, hasta `max_chars`. Copia literal: no resume ni interpreta. '' si no lo menciona."""
    import re
    if not texto or not ticker:
        return ""
    tk = ticker.upper()
    nombres = {tk}
    base = tk.split(".")[0]
    if "." in tk and len(base) >= 3:
        nombres.add(base)
    patron = re.compile(r"(?<![A-Z0-9])(" + "|".join(re.escape(n) for n in sorted(nombres, key=len, reverse=True))
                        + r")(?![A-Z0-9])")
    oraciones = [o.strip() for o in re.split(r"(?<=[.!?])\s+(?=[A-ZÁÉÍÓÚÑ¿¡(\-•0-9])|\n+", texto) if o.strip()]
    elegidas: list[int] = []
    for i, o in enumerate(oraciones):
        if patron.search(o):
            for j in (i, i + 1, i + 2):
                if j < len(oraciones) and j not in elegidas:
                    elegidas.append(j)
    out = ""
    for j in elegidas:
        cand = (out + " " + oraciones[j]).strip()
        if len(cand) > max_chars:
            out = (cand[:max_chars - 1] + "…") if not out else out + " …"
            break
        out = cand
    return out
