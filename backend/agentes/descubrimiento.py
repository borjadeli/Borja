"""Discovery — cola de propuestas de empresas (doc 76 §4, la base del motor de alpha).

IA2: "antes del agente, sin LLM, construir la cola `propuestas_empresa` con su esquema y flujo de aprobación
+ el estado OBSERVACIÓN. Cuando llegue el agente, es solo otro productor." Esto es eso: determinista,
append-only, sin API. El agente LLM de discovery (Sonnet+web, tras confiar en las corridas) producirá
propuestas que entran acá; hoy se alimenta a mano.

Flujo (doc 76): propuesta → VALIDADORES DUROS (deterministas) → si pasa, estado `observacion` (se la sigue
con datos/eventos pero NO es investible ni comprable hasta que el humano la promueve); el humano aprueba →
`aprobada` (un op la inserta a nx_empresa como activa). Si no se aprueba en `dias_vigencia` → `vencida`
(NUNCA se acepta por silencio). El filtro NO es el humano nombre-por-nombre: el humano solo promueve; los
validadores deterministas + el pipeline (embudo→IPS→PM→ejecución) son el filtro (decisión del operador).

Liquidez NO es validador (el operador entra con poco capital). El gate duro real del IPS sigue aguas abajo.
"""
from __future__ import annotations

import json
import uuid
from dataclasses import dataclass, field
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, Field

_COLA_PATH = Path(__file__).resolve().parent.parent.parent / "data" / "cola_propuestas_v2.jsonl"

EstadoPropuesta = Literal["observacion", "aprobada", "rechazada", "vencida", "retirada"]


class PropuestaEmpresa(BaseModel):
    """Una empresa candidata a entrar al universo (del agente discovery o del operador a mano)."""
    ticker: str
    cuello: str                                  # nodo/cuello del mapa donde participa (la tesis estructural)
    empresa: str = ""                            # nombre de la empresa que describe la propuesta (lo declara el agente)
    tesis_corta: str
    por_que_ahora: str                           # el catalizador/cambio que la hace relevante HOY
    fuentes: list[str] = Field(default_factory=list)   # ≥1 fuente primaria (filing/comunicado) para el "por qué ahora"
    market_cap: float | None = None
    dias_vigencia: int = 30                      # si el humano no la promueve en N días → vence (no se acepta sola)
    nombre_oficial: str | None = None            # razón social del ticker (SEC/Yahoo), la completa el código


_GENERICAS = {"the", "inc", "corp", "corporation", "co", "company", "holdings", "holding", "group", "ltd", "limited",
              "plc", "sa", "ag", "nv", "se", "spa", "asa", "ab", "oyj", "kk", "llc", "lp", "class", "common",
              # 28-12 (UAMY): geografía genérica — "United States Antimony" se escribe también "U.S. Antimony"
              "united", "states", "us", "usa", "american", "america", "national", "international", "global"}


def _tokens(txt: str) -> list[str]:
    import re
    return [t for t in re.findall(r"[a-z0-9]+", (txt or "").lower()) if t not in _GENERICAS and len(t) > 1]


def emisor_coincide(nombre_oficial: str | None, texto: str) -> bool:
    """¿La propuesta habla del emisor de ese ticker? 24-12 (caso NUCL): el Discovery describió a Standard Nuclear
    (STDN) con el ticker de Eagle Nuclear. Chequeo: la primera palabra distintiva de la razón social del ticker
    ("eagle", "karman", "fujikura") tiene que aparecer en el nombre declarado (`empresa`) o en la tesis/por qué
    ahora. Sin razón social → no se juzga. 28-12: la tesis sola no alcanza (ELMT y UAMY la describían en castellano
    sin nombrarla y se rechazaron con el ticker correcto) → el agente declara el nombre en `empresa`."""
    tok = _tokens(nombre_oficial or "")
    if not tok:
        return True
    return tok[0] in set(_tokens(texto))


def _ticker_valido(tk: str) -> bool:
    tk = (tk or "").strip().upper()
    base = tk.split(".")[0]                       # admite sufijo de bolsa extranjera (3661.TW)
    return 1 <= len(base) <= 6 and base.isalnum()


def _tiene_fuente_primaria(fuentes: list[str]) -> bool:
    """≥1 fuente de clase primaria (regulador/filing) o comunicado de la empresa (IR/press). X/Reddit/blogs/
    research pago → media_o_busqueda, NO cuentan (r6 #3: sin humano, la fuente es el filtro)."""
    from backend.agentes.verificador import clase_por_url
    return any(clase_por_url(f) in ("primaria_regulatoria", "company_statement")
               for f in fuentes if (f or "").strip())


def validar_propuesta(p: PropuestaEmpresa, *, ips_cfg: dict, universo_actual: set[str],
                      nodos_conocidos: set[str] | None = None, cap_requerido: bool = False,
                      reingreso_fn=None, hoy: date | None = None) -> tuple[bool, list[str]]:
    """Validadores DUROS deterministas (doc 76 + r6 #3 + r9 P3). Liquidez NO se valida. `nodos_conocidos` → exige
    ENCAJE EN EL MAPA. `cap_requerido` → un market cap sin resolver NO entra. `reingreso_fn(ticker)->(bool,razon)`
    (r9 §J): pre-filtro de LÁPIDA — si el nombre salió y su política de reingreso dice que NO vuelve (descartada
    sin cambio de fundamentals, cuello resuelto), se SUPRIME (no re-investigar; ahorra budget)."""
    motivos: list[str] = []
    if not _ticker_valido(p.ticker):
        motivos.append(f"ticker inválido: '{p.ticker}'")
    if p.ticker.strip().upper() in {t.upper() for t in universo_actual}:
        motivos.append("duplicado: ya está en el universo")
    if reingreso_fn is not None:
        vuelve, razon = reingreso_fn(p.ticker.strip().upper())
        if vuelve is False and razon:
            motivos.append(f"suprimido por lápida: {razon}")
    if nodos_conocidos is not None and p.cuello.strip() not in nodos_conocidos:
        motivos.append(f"sin encaje en el mapa: '{p.cuello[:60]}' no es un cuello conocido")
    mc_min = float(ips_cfg.get("market_cap_min_usd", 0))
    mc_max = float(ips_cfg.get("market_cap_max_usd", 1e18))
    if p.market_cap is None:
        # blando por default (propuesta manual); DURO si cap_requerido (auto-entrada: debe resolver por el feed)
        motivos.append("sin market cap — no entra (auto)" if cap_requerido
                       else "sin market cap (pendiente de verificación, no inelegible)")
    elif 0 < p.market_cap < 1e6:
        # número sospechosamente chico ⇒ casi seguro MAL ESCALADO (5=$5B, 500=$500M), no un cap real <$1M.
        motivos.append(f"market cap sospechoso ({p.market_cap}) — ¿mal escalado?"
                       + ("" if cap_requerido else " pendiente de verificación"))
    elif not (mc_min <= p.market_cap <= mc_max):
        motivos.append(f"market cap {p.market_cap/1e9:.1f}B fuera del rango IPS "
                       f"[{mc_min/1e9:.2f}B, {mc_max/1e9:.0f}B]")
    if not (p.por_que_ahora or "").strip():
        motivos.append("sin 'por qué ahora'")
    if not [f for f in p.fuentes if (f or '').strip()]:
        motivos.append("sin fuente para el 'por qué ahora'")
    elif not _tiene_fuente_primaria(p.fuentes):
        motivos.append("sin fuente PRIMARIA (regulador/filing/IR) — X/Reddit/blogs no cuentan")
    if not (p.cuello or "").strip():
        motivos.append("sin cuello/nodo del mapa (la tesis estructural)")
    if not emisor_coincide(p.nombre_oficial, f"{p.empresa} {p.tesis_corta} {p.por_que_ahora}"):
        motivos.append(f"el ticker {p.ticker.upper()} es «{p.nombre_oficial}», que la propuesta no menciona "
                       f"(¿ticker equivocado?)")
    # "sin market cap" / "mal escalado" son BLANDOS salvo cap_requerido: si son el único motivo, pasa a observación.
    duros = [m for m in motivos if "pendiente de verificación" not in m]
    return (len(duros) == 0), motivos


# --------------------------------------------------------------------------- eventos (append-only)

class _RegistroPropuesta(BaseModel):
    tipo: Literal["propuesta"] = "propuesta"
    id: str = Field(default_factory=lambda: uuid.uuid4().hex[:16])
    ts: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    propuesta: PropuestaEmpresa
    estado: EstadoPropuesta                      # observacion (validó) | rechazada (no validó)
    motivos: list[str] = Field(default_factory=list)


class _Resolucion(BaseModel):
    tipo: Literal["resolucion"] = "resolucion"
    ts: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    ticker: str
    estado: EstadoPropuesta                      # aprobada | rechazada | retirada | vencida
    nota: str | None = None


class ColaPropuestas:
    """Cola append-only de propuestas (patrón ledger). El estado por ticker es PROYECCIÓN del log."""

    def __init__(self, path: Path | str | None = None):
        self.path = Path(path or _COLA_PATH)

    def _append(self, ev: BaseModel) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.path.open("a", encoding="utf-8") as f:
            f.write(ev.model_dump_json() + "\n")

    def _eventos(self) -> list[dict]:
        if not self.path.exists():
            return []
        return [json.loads(l) for l in self.path.read_text(encoding="utf-8").splitlines() if l.strip()]

    def registrar(self, p: PropuestaEmpresa, *, ips_cfg: dict, universo_actual: set[str],
                  nodos_conocidos: set[str] | None = None, cap_requerido: bool = False,
                  hoy: date | None = None) -> tuple[str, list[str]]:
        """Valida y registra. Devuelve (estado, motivos). Pasa → 'observacion'; falla → 'rechazada'."""
        ok, motivos = validar_propuesta(p, ips_cfg=ips_cfg, universo_actual=universo_actual,
                                        nodos_conocidos=nodos_conocidos, cap_requerido=cap_requerido, hoy=hoy)
        estado: EstadoPropuesta = "observacion" if ok else "rechazada"
        reg = _RegistroPropuesta(propuesta=p, estado=estado, motivos=motivos)
        self._append(reg)
        return estado, motivos

    def resolver(self, ticker: str, estado: EstadoPropuesta, *, nota: str | None = None) -> None:
        """El humano promueve ('aprobada'), rechaza o retira. Append-only."""
        self._append(_Resolucion(ticker=ticker.upper(), estado=estado, nota=nota))

    def _estado_actual(self) -> dict[str, dict]:
        """Proyección: último estado por ticker (el registro + la última resolución)."""
        prop: dict[str, dict] = {}
        for e in self._eventos():
            if e.get("tipo") == "propuesta":
                prop[e["propuesta"]["ticker"].upper()] = {"estado": e["estado"], "propuesta": e["propuesta"],
                                                          "motivos": e.get("motivos", [])}
            elif e.get("tipo") == "resolucion":
                tk = e["ticker"].upper()
                if tk in prop:
                    prop[tk] = {**prop[tk], "estado": e["estado"]}
        return prop

    def en_observacion(self) -> list[dict]:
        """Propuestas que validaron y esperan la decisión del humano (no aprobadas/rechazadas/vencidas)."""
        return [v for v in self._estado_actual().values() if v["estado"] == "observacion"]

    def promover(self, ticker: str, *, alta_fn, nota: str | None = None) -> None:
        """El humano PROMUEVE una propuesta en observación al universo investible: `alta_fn(ticker, propuesta)`
        la inserta en nx_empresa (inyectable → testeable) y se marca 'aprobada' en la cola. Falla si no está
        en observación (no se promueve algo rechazado/vencido)."""
        act = self._estado_actual().get(ticker.upper())
        if not act or act["estado"] != "observacion":
            raise ValueError(f"{ticker}: no está en observación (estado={act.get('estado') if act else 'inexistente'})")
        alta_fn(ticker.upper(), act["propuesta"])
        self.resolver(ticker, "aprobada", nota=nota)

    def vencer_pendientes(self, hoy: date | None = None) -> list[str]:
        """Marca 'vencida' las que pasaron su `dias_vigencia` sin aprobarse (NUNCA se aceptan por silencio).
        Devuelve los tickers vencidos."""
        hoy = hoy or date.today()
        vencidos = []
        for e in self._eventos():
            if e.get("tipo") != "propuesta":
                continue
            tk = e["propuesta"]["ticker"].upper()
            act = self._estado_actual().get(tk, {})
            if act.get("estado") != "observacion":
                continue
            prop_fecha = datetime.fromisoformat(e["ts"]).date()
            if (hoy - prop_fecha).days > int(e["propuesta"].get("dias_vigencia", 30)):
                self.resolver(tk, "vencida", nota="sin promoción en la ventana de vigencia")
                vencidos.append(tk)
        return vencidos


# =========================================================================== CUELLOS NUEVOS (write-back al mapa)
# El agente discovery puede proponer un CUELLO que el mapa no tiene. Un agente CURADOR lo valida (es un cuello
# real, no narrativa) y, si pasa, el nodo entra al overlay del mapa (doc 76). El humano NO decide: valida un agente.

class PropuestaNodo(BaseModel):
    """Un cuello de botella candidato a entrar al mapa (lo propone discovery, lo valida el curador-agente)."""
    nombre: str
    cluster: str = "descubierto"
    factor_macro: str | None = None
    subnodos: list[str] = Field(default_factory=list)
    tesis_cuello: str                            # por qué ES un cuello (oferta restringida / pricing power / insumo crítico)
    por_que_ahora: str
    fuentes: list[str] = Field(default_factory=list)
    dias_vigencia: int = 30


def validar_nodo(p: PropuestaNodo, *, nodos_conocidos: set[str]) -> tuple[bool, list[str]]:
    """Validadores duros de un cuello nuevo (previos al curador). Dedup contra el mapa conocido. r6 #3: un NODO
    del mapa es estructural y de largo plazo → necesita ≥2 fuentes PRIMARIAS (regulador/filing/IR), vara más
    alta que una empresa (que pide 1); así no se ensucia el mapa con narrativa."""
    from backend.agentes.verificador import clase_por_url
    motivos: list[str] = []
    if not (p.nombre or "").strip():
        motivos.append("sin nombre de cuello")
    if p.nombre.strip() in nodos_conocidos:
        motivos.append("duplicado: el cuello ya está en el mapa")
    if not (p.tesis_cuello or "").strip():
        motivos.append("sin tesis (por qué es un cuello)")
    if not (p.por_que_ahora or "").strip():
        motivos.append("sin 'por qué ahora'")
    primarias = [f for f in p.fuentes
                 if clase_por_url(f) in ("primaria_regulatoria", "company_statement")]
    if len(primarias) < 2:
        motivos.append(f"un cuello del mapa necesita ≥2 fuentes primarias (tiene {len(primarias)})")
    return (len(motivos) == 0), motivos


class _RegistroNodo(BaseModel):
    tipo: Literal["propuesta_nodo"] = "propuesta_nodo"
    id: str = Field(default_factory=lambda: uuid.uuid4().hex[:16])
    ts: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    propuesta: PropuestaNodo
    estado: EstadoPropuesta
    motivos: list[str] = Field(default_factory=list)


class _ResolucionNodo(BaseModel):
    tipo: Literal["resolucion_nodo"] = "resolucion_nodo"
    ts: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    nombre: str
    estado: EstadoPropuesta
    nota: str | None = None


_COLA_NODOS_PATH = Path(__file__).resolve().parent.parent.parent / "data" / "cola_nodos_v2.jsonl"


class ColaNodos:
    """Cola append-only de cuellos nuevos (mismo patrón que ColaPropuestas; clave = nombre del nodo)."""

    def __init__(self, path: Path | str | None = None):
        self.path = Path(path or _COLA_NODOS_PATH)

    def _append(self, ev: BaseModel) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.path.open("a", encoding="utf-8") as f:
            f.write(ev.model_dump_json() + "\n")

    def _eventos(self) -> list[dict]:
        if not self.path.exists():
            return []
        return [json.loads(l) for l in self.path.read_text(encoding="utf-8").splitlines() if l.strip()]

    def registrar(self, p: PropuestaNodo, *, nodos_conocidos: set[str]) -> tuple[str, list[str]]:
        ok, motivos = validar_nodo(p, nodos_conocidos=nodos_conocidos)
        estado: EstadoPropuesta = "observacion" if ok else "rechazada"
        self._append(_RegistroNodo(propuesta=p, estado=estado, motivos=motivos))
        return estado, motivos

    def resolver(self, nombre: str, estado: EstadoPropuesta, *, nota: str | None = None) -> None:
        self._append(_ResolucionNodo(nombre=nombre, estado=estado, nota=nota))

    def _estado_actual(self) -> dict[str, dict]:
        prop: dict[str, dict] = {}
        for e in self._eventos():
            if e.get("tipo") == "propuesta_nodo":
                prop[e["propuesta"]["nombre"]] = {"estado": e["estado"], "propuesta": e["propuesta"]}
            elif e.get("tipo") == "resolucion_nodo" and e["nombre"] in prop:
                prop[e["nombre"]] = {**prop[e["nombre"]], "estado": e["estado"]}
        return prop

    def en_observacion(self) -> list[dict]:
        return [v for v in self._estado_actual().values() if v["estado"] == "observacion"]

    def promover(self, nombre: str, *, alta_fn, nota: str | None = None) -> None:
        """Agrega el cuello al mapa: `alta_fn(propuesta)` escribe el overlay y se marca 'aprobada'."""
        act = self._estado_actual().get(nombre)
        if not act or act["estado"] != "observacion":
            raise ValueError(f"{nombre}: no está en observación")
        alta_fn(act["propuesta"])
        self.resolver(nombre, "aprobada", nota=nota)


# --------------------------------------------------------------------------- los AGENTES (Sonnet + web)
# Discovery (motor de alpha) + Curador (valida los cuellos nuevos). Ambos Sonnet+web; salida por tool emisor.

PROMPT_VERSION_DISCOVERY = "discovery_v1"
_PROMPT_DISCOVERY = (Path(__file__).resolve().parent.parent.parent / "prompts" / "discovery_v1.md").read_text()
PROMPT_VERSION_CURADOR = "curador_mapa_v1"
_PROMPT_CURADOR = (Path(__file__).resolve().parent.parent.parent / "prompts" / "curador_mapa_v1.md").read_text()

# Acotado por presupuesto: discovery es el motor de alpha pero debe ser BARATO (Sonnet + pocas búsquedas).
WEB_SEARCH_TOOL = {"type": "web_search_20260209", "name": "web_search", "max_uses": 15}   # 23-12: con 5 se agotaba antes de salir del primer hecho (corrida libre: "se agotó el límite de búsquedas"); el texto nuevo pide seguir el dinero desde el documento primario
WEB_SEARCH_CURADOR = {"type": "web_search_20260209", "name": "web_search", "max_uses": 3}

_S = {"type": "string"}


def _emitir_propuestas_schema() -> dict:
    # empresa que ocupa un cuello EXISTENTE: nodo_ref = el ID del nodo que le doy (encaje determinista).
    prop = {
        "type": "object",
        "properties": {
            "ticker": _S, "empresa": _S, "nodo_ref": _S, "tesis_corta": _S, "por_que_ahora": _S,
            "fuentes": {"type": "array", "items": _S},
            "market_cap": {"type": ["number", "null"]},
        },
        "required": ["ticker", "empresa", "nodo_ref", "tesis_corta", "por_que_ahora", "fuentes", "market_cap"],
        "additionalProperties": False,
    }
    # cuello NUEVO que el mapa no tiene (va al curador, no trae empresas todavía).
    nodo = {
        "type": "object",
        "properties": {
            "nombre": _S, "cluster": _S, "factor_macro": {"type": ["string", "null"]},
            "subnodos": {"type": "array", "items": _S},
            "tesis_cuello": _S, "por_que_ahora": _S, "fuentes": {"type": "array", "items": _S},
        },
        "required": ["nombre", "cluster", "factor_macro", "subnodos", "tesis_cuello", "por_que_ahora", "fuentes"],
        "additionalProperties": False,
    }
    return {"type": "object",
            "properties": {"propuestas": {"type": "array", "items": prop},
                           "cuellos_nuevos": {"type": "array", "items": nodo}},
            "required": ["propuestas", "cuellos_nuevos"], "additionalProperties": False}


EMITIR_PROPUESTAS_TOOL = {
    "name": "emitir_propuestas",
    "description": ("Emití empresas (para cuellos existentes, por nodo_ref) y/o cuellos nuevos que el mapa no "
                    "tiene. Es tu única salida; llamala cuando terminaste de investigar."),
    "input_schema": _emitir_propuestas_schema(),
}

EMITIR_VEREDICTO_TOOL = {
    "name": "emitir_veredicto",
    "description": "Emití tu veredicto sobre si el cuello propuesto es real. Es tu única salida.",
    "input_schema": {
        "type": "object",
        "properties": {"aprobar": {"type": "boolean"}, "motivo": _S},
        "required": ["aprobar", "motivo"], "additionalProperties": False,
    },
}


def _norm_nodos(nodos_mapa) -> list[tuple[str, str]]:
    """Normaliza nodos_mapa a [(nombre_canonico, display)]. Acepta dicts {nombre, info} o strings."""
    out: list[tuple[str, str]] = []
    for n in (nodos_mapa or []):
        if isinstance(n, dict):
            nombre = str(n.get("nombre", "")).strip()
            out.append((nombre, str(n.get("info") or nombre)))
        else:
            out.append((str(n).strip(), str(n).strip()))
    return [(nombre, disp) for nombre, disp in out if nombre]


@dataclass
class ResultadoExploracion:
    """Lo que devuelve una corrida de discovery. `descartes` hace VISIBLE lo que el agente propuso y no pasó
    (ya conocida / nodo_ref inválido / tope) — sin esto, un '0' parece una falla cuando suele ser 'ya cubierto'."""
    empresas: list                       # list[PropuestaEmpresa]
    cuellos_nuevos: list                 # list[PropuestaNodo]
    descartes: list = field(default_factory=list)   # [{ticker, motivo}]
    meta: object = None


class AgenteDiscovery:
    """Sonnet+web: el motor de alpha. Propone EMPRESAS (que ocupan un cuello existente, por nodo_ref) y CUELLOS
    nuevos que el mapa no tiene. No decide: el caller valida/encola; el mapa y los validadores son el filtro."""

    def __init__(self, agente):
        self.ag = agente

    def explorar(self, *, universo_actual, en_observacion=None, nodos_mapa=None, foco: str = "",
                 max_propuestas: int = 6, max_tokens: int = 8192):
        universo = sorted({t.upper() for t in universo_actual})
        obs = sorted({t.upper() for t in (en_observacion or [])})
        norm = _norm_nodos(nodos_mapa)
        id_map = {f"C{i:02d}": nombre for i, (nombre, _) in enumerate(norm, 1)}
        listado = "\n".join(f"{cid}: {disp}" for cid, (nombre, disp) in zip(id_map, norm)) or \
            "(sin mapa explícito)"
        user = (
            f"Fecha de hoy: {date.today().isoformat()}\n"
            f"Proponé HASTA {max_propuestas} empresas nuevas (preferí pocas y buenas) y/o los cuellos que "
            f"el mapa no tenga.\n\n"
            f"=== YA EN EL UNIVERSO / EN OBSERVACIÓN (no las propongas: sus hechos nuevos los cubren el monitoreo "
            f"de eventos y sus deeps) ===\n"
            f"Universo: {', '.join(universo) or '(vacío)'}\nObservación: {', '.join(obs) or '(ninguna)'}\n\n"
            f"=== CUELLOS DEL MAPA (cada empresa va con el nodo_ref del cuello que ocupa) ===\n{listado}\n\n"
            f"=== FOCO DE ESTA RONDA ===\n"
            f"{foco or '(sin foco: explorá donde veas un cambio estructural reciente en los cuellos)'}\n\n"
            f"Para cada empresa, poné nodo_ref = el ID (Cxx) del cuello que ocupa. Si ves un cuello que el mapa "
            f"NO tiene, proponelo en cuellos_nuevos (sin empresas todavía: sus jugadores se mapean cuando el "
            f"cuello se valide). Investigá con web_search y llamá a emitir_propuestas."
        )
        payload, _fuentes, meta = self.ag.agentico(
            system=_PROMPT_DISCOVERY, user=user,
            tools=[WEB_SEARCH_TOOL, EMITIR_PROPUESTAS_TOOL],
            emisor="emitir_propuestas", max_tokens=max_tokens,
        )
        payload = payload or {}
        props: list[PropuestaEmpresa] = []
        descartes: list[dict] = []                      # qué propuso el agente que NO pasó, y por qué (observabilidad)
        vistos: set[str] = set(universo) | set(obs)
        for raw in (payload.get("propuestas") or []):
            tk = str((raw or {}).get("ticker", "")).strip().upper()
            cuello = id_map.get(str((raw or {}).get("nodo_ref", "")).strip())  # ID → nombre canónico del nodo
            if not tk:
                continue
            srcs = [f for f in ((raw or {}).get("fuentes") or []) if (f or "").strip()]
            if tk in vistos:
                # IA1 (23-12): "una oportunidad nueva en una empresa vieja" — no se propone de nuevo, pero la NOVEDAD
                # queda visible (antes desaparecía) para enlazarla con su ficha.
                descartes.append({"ticker": tk, "motivo": "ya conocida (universo/observación) — novedad",
                                  "por_que_ahora": str((raw or {}).get("por_que_ahora", "")).strip(),
                                  "tesis_corta": str((raw or {}).get("tesis_corta", "")).strip(), "fuentes": srcs})
                continue
            if not cuello:
                descartes.append({"ticker": tk, "motivo": f"nodo_ref inválido: {raw.get('nodo_ref')!r}"})
                continue
            if len(props) >= max_propuestas:
                descartes.append({"ticker": tk, "motivo": "por encima del tope del pedido"})
                continue
            if not srcs:     # IA1 (23-12): antes heredaba las 2 primeras fuentes GLOBALES de la búsqueda (atribución falsa)
                descartes.append({"ticker": tk, "motivo": "sin fuente propia"})
                continue
            try:
                p = PropuestaEmpresa(
                    ticker=tk, cuello=cuello, empresa=str(raw.get("empresa") or "").strip(),
                    tesis_corta=str(raw.get("tesis_corta", "")).strip(),
                    por_que_ahora=str(raw.get("por_que_ahora", "")).strip(),
                    fuentes=srcs,
                    market_cap=raw.get("market_cap"),
                )
            except Exception as e:  # noqa: BLE001
                descartes.append({"ticker": tk, "motivo": f"malformada: {e}"})
                continue
            vistos.add(tk)
            props.append(p)
        nodos: list[PropuestaNodo] = []
        for raw in (payload.get("cuellos_nuevos") or []):
            try:
                nodos.append(PropuestaNodo(
                    nombre=str(raw.get("nombre", "")).strip(), cluster=str(raw.get("cluster") or "descubierto"),
                    factor_macro=raw.get("factor_macro"), subnodos=list(raw.get("subnodos") or []),
                    tesis_cuello=str(raw.get("tesis_cuello", "")).strip(),
                    por_que_ahora=str(raw.get("por_que_ahora", "")).strip(),
                    fuentes=[f for f in (raw.get("fuentes") or []) if (f or "").strip()]))   # sin heredar (IA1)
            except Exception:  # noqa: BLE001
                continue
        return ResultadoExploracion(empresas=props, cuellos_nuevos=nodos, descartes=descartes, meta=meta)


class AgenteCurador:
    """Sonnet+web: valida que un cuello propuesto sea REAL (oferta restringida / pricing power / insumo
    crítico), no narrativa. Reemplaza el ok humano para agregar un nodo al mapa."""

    def __init__(self, agente):
        self.ag = agente

    def validar(self, nodo: PropuestaNodo):
        user = (
            f"Fecha de hoy: {date.today().isoformat()}\n"
            f"Cuello propuesto: {nodo.nombre}\nCluster: {nodo.cluster}\n"
            f"Tesis (por qué sería un cuello): {nodo.tesis_cuello}\n"
            f"Por qué ahora: {nodo.por_que_ahora}\nFuentes: {', '.join(nodo.fuentes)}\n\n"
            f"Verificá con web_search y emití el veredicto (aprobar solo si es un cuello económico real)."
        )
        payload, _fuentes, meta = self.ag.agentico(
            system=_PROMPT_CURADOR, user=user, tools=[WEB_SEARCH_CURADOR, EMITIR_VEREDICTO_TOOL],
            emisor="emitir_veredicto", max_tokens=4096,
        )
        payload = payload or {}
        return bool(payload.get("aprobar", False)), str(payload.get("motivo", "")), meta


# --------------------------------------------------------------------------- encolado (auto, sin humano)

def elegir_a_archivar(universo: list[dict], *, posiciones: set[str], hoy: date | None = None) -> str | None:
    """Uno-entra-uno-sale (r6 #2 + r7a #2): con el universo lleno, ¿a quién se archiva para que entre uno nuevo?
    `universo`: [{ticker, cuello_prio (0-2), dossier_fecha (date|None), descartado (bool), tiene_valor (bool),
    alta_nueva (bool)}]. ORDEN DE ARCHIVO (r7a #2 — primero el peor):
      (a) analizado y DESCARTADO por el PM o con dossier FAIL;
      (b) analizado hace >180 días SIN señal de valor;
      (c) recién al final, nunca analizado.
    Una POSICIÓN nunca se archiva, y una ALTA NUEVA no es archivable hasta su primer análisis (ya está adentro,
    no esperando afuera). Devuelve el ticker a archivar o None. Reemplazo DIRECTO: nada espera afuera."""
    hoy = hoy or date.today()
    pos = {p.upper() for p in posiciones}

    def _rank(u: dict) -> int:
        dfecha = u.get("dossier_fecha")
        analizado = u.get("analizado", dfecha is not None)
        if analizado and u.get("descartado", False):
            return 0                                                   # (a) descartado / FAIL → primero
        if analizado and dfecha is not None and (hoy - dfecha).days > 180 and not u.get("tiene_valor", False):
            return 1                                                   # (b) analizado viejo sin señal de valor
        if not analizado:
            return 2                                                   # (c) nunca analizado → recién después
        return 3                                                       # analizado y vigente/con valor → el más protegido

    # Candidatos archivables: ni posiciones ni altas nuevas sin su primer análisis.
    cand = [u for u in universo
            if u["ticker"].upper() not in pos
            and not (u.get("alta_nueva", False) and u.get("dossier_fecha") is None)]
    if not cand:
        return None
    # peor primero: rank asc; a igualdad, menor prioridad de cuello y el más frío/viejo.
    cand.sort(key=lambda u: (_rank(u), u.get("cuello_prio", 0), u.get("dossier_fecha") or date.min))
    return cand[0]["ticker"]


def encolar_propuestas(cola: ColaPropuestas, props, *, ips_cfg: dict, universo_actual: set[str],
                       nodos_conocidos: set[str] | None = None, alta_fn=None) -> list[dict]:
    """Registra cada empresa (valida facts + ENCAJE EN EL MAPA + fuente primaria). Si pasa y hay `alta_fn`,
    ENTRA SOLA al universo (el mapa valida, no el humano) — y ahí el market cap es REQUERIDO (r6 #3: sin cap
    resuelto no entra). Sin alta_fn, queda en observación con cap blando. Devuelve el resumen por ticker."""
    out = []
    for p in props:
        estado, motivos = cola.registrar(p, ips_cfg=ips_cfg, universo_actual=universo_actual,
                                         nodos_conocidos=nodos_conocidos, cap_requerido=alta_fn is not None)
        if estado == "observacion" and alta_fn is not None:
            alta_fn(p.ticker, p)
            cola.resolver(p.ticker, "aprobada", nota="auto: validada + encaje en el mapa")
            estado = "aprobada"
        out.append({"ticker": p.ticker, "cuello": p.cuello, "estado": estado, "motivos": motivos})
    return out


def encolar_nodos(cola: ColaNodos, nodos, curador: "AgenteCurador", *, nodos_conocidos: set[str],
                  alta_fn) -> tuple[list[dict], float]:
    """Registra cada cuello nuevo (valida facts + dedup) y lo manda al CURADOR; si aprueba, entra al mapa
    (overlay) vía alta_fn. Devuelve (resumen por nodo, costo total del curador)."""
    out, costo = [], 0.0
    for n in nodos:
        estado, motivos = cola.registrar(n, nodos_conocidos=nodos_conocidos)
        veredicto = ""
        if estado == "observacion":
            aprobar, veredicto, meta = curador.validar(n)
            costo += meta.cost_usd
            if aprobar:
                cola.promover(n.nombre, alta_fn=alta_fn, nota=f"curador: {veredicto}")
                estado = "aprobada"
            else:
                cola.resolver(n.nombre, "rechazada", nota=f"curador: {veredicto}")
                estado = "rechazada"
        out.append({"nombre": n.nombre, "estado": estado, "motivos": motivos, "veredicto": veredicto})
    return out, round(costo, 6)
