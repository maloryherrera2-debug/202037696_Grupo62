# ESCENARIO 3: Sistema de Bombeo Hidroeléctrico
nivel = 50
monitoreo = True
ciclo = 0
max_ciclos = 50

while monitoreo and ciclo < max_ciclos:
    print(f"Ciclo {ciclo + 1} - Nivel actual: {nivel}%")
    if nivel == 0 or nivel == 100:
        print("ERROR: Falla de lectura del sensor")
        monitoreo = False
    elif nivel < 15:
        print("Control: Bomba encendida - Nivel bajo")
        nivel += 5
    elif nivel >= 15 and nivel <= 85:
        print("Control: Operación hidráulica normal")
        nivel += 2
    else:
        print("Control: Bomba apagada - Tanque lleno")
        nivel -= 4
    ciclo += 1

if ciclo >= max_ciclos:
    print("Simulación finalizada por límite de ciclos de seguridad")
else:
    print("Simulación finalizada por falla del sensor")
