"""Narrativa por decisión (Parte C §10, doc 93) — render en prosa del diario. Puro, sin API/DB."""
from backend.agentes.ledger_decisiones import ObjecionRegistrada, RegistroCartera, RegistroDecision
from backend.agentes.narrativa import narrativa_cartera, narrativa_decision


def _dec(**kw):
    base = dict(ciclo="2026-12-10", ticker="OKLO", accion="comprar", peso_objetivo=0.05,
                peso_resultante=0.05, tesis="SMR con PPA firmado; captura el cuello de energía nuclear.",
                falsador_afirmacion="si al 2027-06-30 no tiene cliente firme, la tesis cae",
                falsador_fecha_limite="2027-06-30", conviccion_0_1=0.7)
    base.update(kw)
    return RegistroDecision(**base)


def test_narrativa_decision_secciones():
    txt = narrativa_decision(_dec(prob_bull=0.3, prob_bull_implicita=0.5))
    assert "OKLO — Compré (5%, convicción 70%)" in txt
    assert "Tesis: SMR con PPA" in txt
    assert "el analista asigna P(bull)=30%" in txt and "el precio exige 50%" in txt and "caro" in txt
    assert "Qué me haría estar equivocado:" in txt and "2027-06-30" in txt


def test_narrativa_decision_clip_y_auditor():
    txt = narrativa_decision(_dec(peso_objetivo=0.12, peso_resultante=0.10,
                                  objeciones_auditor=[ObjecionRegistrada(tipo="concentracion", detalle="x",
                                                                         severidad="alta")]))
    assert "el gate del IPS recortó 12%→10%" in txt
    assert "El Auditor objetó: concentracion (alta)" in txt


def test_narrativa_decision_fuera_de_zona_y_no_ejecutada():
    txt = narrativa_decision(_dec(fuera_de_zona=True, zona_al_entrar="MANTENER",
                                  justificacion_zona="ancla propia fuerte", ejecutada=False))
    assert "Entré FUERA de zona de compra (zona MANTENER): ancla propia fuerte" in txt
    assert "el gate/Auditor la frenó" in txt


def test_narrativa_cartera_rotacion_y_caja():
    regc = RegistroCartera(ciclo="2026-12-10", operar_ahora=True, razon_timing="roté a mejor asimetría",
                           caja_previa=0.4, caja_final=0.2,
                           cartera_previa={"MP": 0.1, "RKLB": 0.05},
                           cartera_autorizada={"MP": 0.1, "OKLO": 0.05},
                           deeps_pedidos=["ACHR"])
    txt = narrativa_cartera(regc, decisiones=[_dec()])
    assert "Ciclo 2026-12-10 — Operé" in txt
    assert "Entré/aumenté: OKLO." in txt and "Recorté/salí: RKLB." in txt
    assert "Timing y caja (40%→20%): roté" in txt
    assert "Pedí profundizar: ACHR." in txt
    assert "OKLO — Compré" in txt           # incluye el detalle por nombre
