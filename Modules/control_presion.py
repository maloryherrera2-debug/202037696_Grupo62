"""Control de presión para una red industrial."""


def simular_control_presion(presion_inicial, max_lecturas=10):
    """Simula el control de presión y retorna las acciones realizadas."""
    presion = float(presion_inicial)
    historial = []

    for lectura in range(1, max_lecturas + 1):
        if presion >= 6.0:
            historial.append(
                {
                    "lectura": lectura,
                    "presion": round(presion, 2),
                    "accion": "Ruptura inminente. Abortar.",
                }
            )
            break

        if presion < 2.0:
            accion = "Inyectando presión a la red"
            variacion = 0.5
        elif presion <= 4.5:
            accion = "Flujo nominal estabilizado"
            variacion = 0.1
        else:
            accion = "Purga de emergencia abierta"
            variacion = -0.8

        historial.append(
            {
                "lectura": lectura,
                "presion": round(presion, 2),
                "accion": accion,
            }
        )

        presion += variacion

    return historial