"""Anti-regresión del schema del tool del Analista (piloto Gate 1, 2026-12-02).

El Analista emite el dossier vía el tool `EMITIR_DOSSIER_TOOL`; si un campo NO está en el `input_schema` del
tool, el modelo NO puede emitirlo (sale None) por más que el prompt lo pida y el modelo pydantic lo tenga.
Eso pasó con `underwriting` y `falsador.id`: el commit e7247d3 tocó prompt+pydantic pero NO el tool → contra la
API real el bloque salía None SIEMPRE, y los tests no lo veían por construir el Dossier en Python (circular).
Estos tests atan el tool al modelo pydantic para que no vuelva a driftar.
"""
from __future__ import annotations

from backend.agentes.analista import EMITIR_DOSSIER_TOOL, _finalizar, _render_previo
from backend.agentes.arquetipo import ARQUETIPOS
from backend.agentes.schemas import AgentMeta, Underwriting


def _dossier_min(underwriting: dict | None = None):
    """Construye un Dossier mínimo válido (vía _finalizar) para probar el render del delta."""
    meta = AgentMeta(agent="analista", prompt_version="test", model="test", created_at="2026-12-02")
    payload = {
        "negocio_y_posicion_cuello": "x", "claims": [], "tesis_claims_soporte": [],
        "valuacion_que_exige_el_precio": "x",
        "bull": {"tesis": "b", "supuestos": [], "contraste_con_calculadoras": ""},
        "bear": {"tesis": "b", "supuestos": [], "contraste_con_calculadoras": ""},
        "catalizadores": [], "red_flags": [],
        "falsador": {"afirmacion": "a", "fecha_limite": "2027-06-30", "que_lo_mataria": "q",
                     "metrica": "m", "operador": "<", "umbral": 1.0},
        "escenarios": [], "instrumentos": [], "factores_carga": [], "conviccion_0_1": 0.5,
    }
    if underwriting is not None:
        payload["underwriting"] = underwriting
    return _finalizar(payload, [], meta, "EME").dossier


def _props(schema: dict) -> dict:
    return schema.get("input_schema", schema).get("properties", {})


def test_tool_emite_underwriting():
    props = _props(EMITIR_DOSSIER_TOOL)
    assert "underwriting" in props, "el tool DEBE exponer 'underwriting' o el modelo no puede emitirlo"
    uw = props["underwriting"]["properties"]
    # CONTRATO: todo campo del modelo pydantic Underwriting tiene que existir en el schema del tool.
    faltan = [f for f in Underwriting.model_fields if f not in uw]
    assert not faltan, f"el tool no cubre campos de Underwriting: {faltan}"


def test_tool_arquetipo_enum_matchea_canonicos():
    uw = _props(EMITIR_DOSSIER_TOOL)["underwriting"]["properties"]
    enum = uw["arquetipo_confirmado"]["enum"]
    for a in ARQUETIPOS:
        assert a in enum, f"arquetipo canónico {a!r} ausente del enum del tool"
    assert None in enum, "el enum debe permitir null (arquetipo sin confirmar)"


def test_tool_falsador_id_y_operador():
    fz = _props(EMITIR_DOSSIER_TOOL)["falsador"]["properties"]
    assert "id" in fz, "falsador.id debe estar en el tool (el harness lo usa como falsador_id)"
    assert set(fz["operador"]["enum"]) == {"<", "<=", ">", ">=", "==", "!=", None}, \
        "operador debe estar enum-constrainado + null (pre_revenue), para que el modelo no emita ''"


def test_finalizar_coerce_operador_vacio_a_none():
    """El operador '' (que pydantic rechaza) se coacciona a None antes de validar → el dossier no se pierde."""
    meta = AgentMeta(agent="analista", prompt_version="test", model="test", created_at="2026-12-02")
    payload = {
        "negocio_y_posicion_cuello": "x",
        "claims": [], "tesis_claims_soporte": [],
        "valuacion_que_exige_el_precio": "x",
        "bull": {"tesis": "b", "supuestos": [], "contraste_con_calculadoras": ""},
        "bear": {"tesis": "b", "supuestos": [], "contraste_con_calculadoras": ""},
        "catalizadores": [], "red_flags": [],
        "falsador": {"afirmacion": "a", "fecha_limite": "2027-06-30", "que_lo_mataria": "q",
                     "metrica": "funding_gap", "operador": "", "umbral": None},
        "escenarios": [], "instrumentos": [], "factores_carga": [],
        "conviccion_0_1": 0.5,
    }
    r = _finalizar(payload, [], meta, "OKLO")
    assert r.dossier is not None, "con la coerción ''→None el dossier debe validar (antes se perdía entero)"
    assert r.dossier.falsador.operador is None


def test_render_previo_incluye_underwriting_para_el_delta():
    """El delta debe VER el underwriting previo para arrastrar lo lento (arquetipo/métrica) y refrescar el precio."""
    uw = {"arquetipo_confirmado": "compounder", "metrica_obligatoria_nombre": "incremental_roic",
          "metrica_obligatoria_bajo": 0.04, "metrica_obligatoria_alto": 0.10,
          "banda_inputs": {"g_exigido": 0.05}, "precio_referencia": 690.42, "status": "COMPLETE"}
    d = _dossier_min(uw)
    render = _render_previo(d)
    assert "Underwriting previo" in render
    assert "compounder" in render and "incremental_roic" in render and "690.42" in render


def test_render_previo_sin_underwriting_pide_derivar():
    d = _dossier_min(None)
    assert "derivalo de cero" in _render_previo(d)
