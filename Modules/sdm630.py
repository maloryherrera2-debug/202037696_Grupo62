"""Módulo de consulta del analizador Eastron SDM630 (Escenario 4)."""

POWER_SDM = {
    "0x00": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 250,
    },
    "0x06": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 100,
    },
    "0x46": {
        "phase": "System",
        "data_format": "Float32",
        "alarm_threshold": 52,
    },
}

MAX_INTENTOS = 5


def consultar_sdm630():
    """Permite consultar registros del mapa de memoria del SDM630."""
    intentos = 0
    mensaje = (
        "Ingrese la dirección del registro (ej: 0x00) "
        "o 'salir' para terminar: "
    )

    while intentos < MAX_INTENTOS:
        registro = input(mensaje)
        if registro == "salir":
            print("Consulta finalizada por el usuario.")
            break
        datos = POWER_SDM.get(registro)
        if datos is not None:
            print(f"Registro: {registro}")
            print(f"  Fase: {datos['phase']}")
            print(f"  Formato de dato: {datos['data_format']}")
            print(f"  Límite de alarma: {datos['alarm_threshold']}")
        else:
            print("ERROR: Ese registro no existe en el mapa de memoria.")
        intentos += 1

    if intentos >= MAX_INTENTOS:
        print("Se alcanzó el número máximo de consultas permitidas.")


if __name__ == "__main__":
    consultar_sdm630()
