"""Módulo de control de bombeo hidroeléctrico (Escenario 3)."""

MAX_CICLOS = 50


def ejecutar_control_bombeo(nivel_inicial=50):
    """Simula el control de nivel del tanque hidroeléctrico."""
    nivel = nivel_inicial
    monitoreo = True
    ciclo = 0

    while monitoreo and ciclo < MAX_CICLOS:
        print(f"Ciclo {ciclo + 1} - Nivel actual: {nivel}%")
        if nivel == 0 or nivel == 100:
            print("ERROR: Falla de lectura del sensor")
            monitoreo = False
        elif nivel < 15:
            print("Control: Bomba encendida - Nivel bajo")
            nivel += 5
        elif 15 <= nivel <= 85:
            print("Control: Operación hidráulica normal")
            nivel += 2
        else:
            print("Control: Bomba apagada - Tanque lleno")
            nivel -= 4
        ciclo += 1

    if ciclo >= MAX_CICLOS:
        print("Simulación finalizada por límite de ciclos de seguridad")
    else:
        print("Simulación finalizada por falla del sensor")


if __name__ == "__main__":
    ejecutar_control_bombeo()
