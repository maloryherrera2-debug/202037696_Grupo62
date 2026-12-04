# ESCENARIO 4: Analizador de Redes Eléctricas Trifásicas (Eastron SDM630)
power_sdm = {
    "0x00": {"phase": "L1", "data_format": "Float32", "alarm_threshold": 250},
    "0x06": {"phase": "L1", "data_format": "Float32", "alarm_threshold": 100},
    "0x46": {"phase": "System", "data_format": "Float32", "alarm_threshold": 52}
}

intentos = 0
max_intentos = 5

while intentos < max_intentos:
    registro = input("Ingrese la dirección del registro (ej: 0x00) o 'salir' para terminar: ")
    if registro == "salir":
        print("Consulta finalizada por el usuario.")
        break
    datos = power_sdm.get(registro)
    if datos is not None:
        print(f"Registro: {registro}")
        print(f"  Fase: {datos['phase']}")
        print(f"  Formato de dato: {datos['data_format']}")
        print(f"  Límite de alarma: {datos['alarm_threshold']}")
    else:
        print("ERROR: Ese registro no existe en el mapa de memoria.")
    intentos += 1

if intentos >= max_intentos:
    print("Se alcanzó el número máximo de consultas permitidas.")
