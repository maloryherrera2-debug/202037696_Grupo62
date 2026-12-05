"""Evaluación eficiente de eventos de sobrecorriente."""


HISTORIAL_CORRIENTE = [
    1.5,
    2.0,
    12.8,
    4.5,
    30.2,
    1.1,
] * 5000

VALORES_CORRIENTE = set(HISTORIAL_CORRIENTE)


def evaluar_sobrecorriente(valor, umbral=25.0):
    """Evalúa la existencia y condición crítica de una corriente."""
    existe = valor in VALORES_CORRIENTE

    return {
        "valor": valor,
        "existe": existe,
        "alerta": existe and valor > umbral,
        "umbral": umbral,
    }