"""Baseline "Opus+web SOLO" (v2 Fase 5, doc 59 §6b) — la vara que dice si el COMITÉ agrega valor.

Un ÚNICO Opus 5.5 + web elige la cartera directamente, SIN el pipeline (sin Triage/Analista/Bear/
Verificador/contraste XBRL/IPS-gate). Se le dan el universo, los límites del IPS (como texto, para que sea
una comparación justa) y la caja; investiga y emite pesos-objetivo. Sus pesos se registran como la cartera
sombra `opus_solo` y su curva se compara contra la del PM (comité completo). doc 49 midió que el valor es
Opus investigando agénticamente; esto testea si ADEMÁS el comité le gana a ese Opus pelado.
"""
from __future__ import annotations

import json
from datetime import date

from dataclasses import dataclass, field
from pathlib import Path

from sqlalchemy.orm import Session

from backend.agentes.base import Agente
from backend.agentes.ips import IPS, ContextoTicker
from backend.agentes.schemas import AgentMeta
from backend.eval import control_ledger as cl

PROMPT_VERSION = "opus_solo_v1"
CARTERA = "opus_solo"
_PROMPT = (Path(__file__).resolve().parent.parent.parent / "prompts" / "opus_solo_v1.md").read_text()
_MUESTRAS_PATH = Path(__file__).resolve().parent.parent.parent / "data" / "opus_solo_muestras.jsonl"

def _web_tool(max_uses: int) -> dict:
    return {"type": "web_search_20260209", "name": "web_search", "max_uses": max(1, max_uses)}


_S = {"type": "string"}


def _obj(props: dict) -> dict:
    return {"type": "object", "properties": props, "required": list(props), "additionalProperties": False}


EMITIR_CARTERA_TOOL = {
    "name": "emitir_cartera",
    "description": "Emití tu cartera-objetivo final (pesos por nombre). Es tu única salida.",
    "strict": True,
    "input_schema": _obj({
        "posiciones": {"type": "array", "items": _obj({
            "ticker": _S, "peso_objetivo": {"type": "number"}, "tesis": _S})},
        "razon_caja": _S,
    }),
}


@dataclass
class ResultadoOpusSolo:
    pesos: dict[str, float] = field(default_factory=dict)      # ticker → fracción (0-1)
    tesis: dict[str, str] = field(default_factory=dict)        # ticker → tesis corta (para la cartera_previa)
    meta: AgentMeta | None = None


class OpusSolo:
    def __init__(self, agente: Agente):
        self.ag = agente

    def elegir(self, tickers: list[str], *, caps_texto: str = "", peso_max: float = 0.20,
               max_web: int = 6, max_tokens: int = 16384,   # 6144→16384: con effort high (thinking cuenta en max_tokens)
               cartera_previa: dict | None = None) -> ResultadoOpusSolo:
        """`max_web` = presupuesto de búsquedas, para PARIDAD con el comité (r3 #3): el caller lo setea
        proporcional a lo que gastó el comité (~9 búsquedas por nombre analizado).
        `cartera_previa` (spec IA-2 A.2, persistencia): {posiciones: {tk: peso}, caja: frac, tesis: {tk: str}};
        si se pasa, se le muestra lo que YA tiene para que decida en contexto (vender/mantener/aumentar), no
        desde cero cada ciclo."""
        bloque_previo = ""
        if cartera_previa:
            pos = cartera_previa.get("posiciones") or {}
            tesis = cartera_previa.get("tesis") or {}
            lineas = [f"  - {tk}: {w:.1%}" + (f" — {tesis[tk]}" if tesis.get(tk) else "")
                      for tk, w in sorted(pos.items(), key=lambda kv: -kv[1])]
            bloque_previo = (
                f"\nTU CARTERA ACTUAL (la venís gestionando; caja {cartera_previa.get('caja', 0.0):.1%}):\n"
                + ("\n".join(lineas) if lineas else "  (toda en caja)")
                + "\nDecidí tu cartera-objetivo para HOY: podés mantener, aumentar, recortar o salir de lo que "
                  "tenés, y entrar en nombres nuevos. Es la MISMA cartera que seguís, no una nueva.\n")
        user = (
            f"Fecha de hoy: {date.today().isoformat()}\n"
            f"Universo del ciclo: {', '.join(t.upper() for t in tickers)}\n"
            f"Límites del operador (IPS): {caps_texto or f'peso máx {peso_max:.0%}/nombre'}\n"
            f"{bloque_previo}"
            f"Elegí tu cartera-objetivo: investigá con web_search y después llamá a emitir_cartera. "
            f"Podés quedarte parcial o 100% en caja si no hay convicción."
        )
        payload, _fuentes, meta = self.ag.agentico(
            system=_PROMPT, user=user, tools=[_web_tool(max_web), EMITIR_CARTERA_TOOL],
            emisor="emitir_cartera", max_tokens=max_tokens)
        if payload is None:
            return ResultadoOpusSolo(pesos={}, meta=meta)       # no emitió → 100% caja
        pesos: dict[str, float] = {}
        tesis: dict[str, str] = {}
        for a in payload.get("posiciones", []):
            w = max(0.0, min(peso_max, float(a.get("peso_objetivo", 0.0) or 0.0)))   # clamp al cap, comparación justa
            if w > 0 and a.get("ticker"):
                tk = a["ticker"].upper()
                pesos[tk] = w
                if a.get("tesis"):
                    tesis[tk] = str(a["tesis"])[:240]
        return ResultadoOpusSolo(pesos=pesos, tesis=tesis, meta=meta)


def _tesis_previas(path: Path) -> dict[str, str]:
    """Las tesis de la última muestra OPERADA (para alimentar la cartera_previa del próximo ciclo)."""
    if not path.exists():
        return {}
    ultima: dict[str, str] = {}
    for l in path.read_text(encoding="utf-8").splitlines():
        if not l.strip():
            continue
        row = json.loads(l)
        if row.get("operada"):
            ultima = row.get("tesis") or {}
    return ultima


def correr_persistente(session: Session, agente: Agente, *, universo: list[str],
                       precios: dict[str, float], contexto: dict[str, ContextoTicker], ips: IPS,
                       fecha: date, caps_texto: str = "", max_web: int = 6,
                       n_muestras: int = 3, muestras_path: Path | None = None) -> dict:
    """Corre la cartera de control `opus_solo` PERSISTENTE un ciclo (spec IA-2 A.2):
      1. lee su estado previo (proyectar_control) → se lo muestra como `cartera_previa`.
      2. corre `n_muestras` llamadas a elegir (default 3: 1 se OPERA, el resto miden varianza del modelo).
      3. OPERA la muestra #0 vía `aplicar_objetivo` (mismo gate IPS + fills + log de rechazos que el PM).
      4. loguea las muestras (append-only) para el tablero de varianza de A.3.
    Devuelve {resumen, muestras}. La muestra #0 que opera es la que define la curva `opus_solo`."""
    path = Path(muestras_path or _MUESTRAS_PATH)
    peso_max = float(ips.cfg.get("peso_max_nombre", 0.20))
    est = cl.proyectar_control(session, CARTERA, precios, hasta=fecha)
    eq = est["equity"]
    previa = None
    if eq > 0:
        previa = {"posiciones": {t: p.shares * precios.get(t, 0.0) / eq for t, p in est["posiciones"].items()},
                  "caja": est["caja"] / eq, "tesis": _tesis_previas(path)}
    os_ = OpusSolo(agente)
    muestras = [os_.elegir(universo, caps_texto=caps_texto, peso_max=peso_max, max_web=max_web,
                           cartera_previa=previa) for _ in range(max(1, n_muestras))]
    resumen = cl.aplicar_objetivo(session, CARTERA, pesos_objetivo=muestras[0].pesos, precios=precios,
                                  contexto=contexto, ips=ips, fecha=fecha)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        for i, m in enumerate(muestras):
            f.write(json.dumps({"fecha": fecha.isoformat(), "cartera": CARTERA, "muestra": i,
                                "operada": i == 0, "pesos": m.pesos, "tesis": m.tesis},
                               ensure_ascii=False) + "\n")
    return {"resumen": resumen, "muestras": [m.pesos for m in muestras]}
