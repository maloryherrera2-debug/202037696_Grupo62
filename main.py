"""Sistema integrado de monitoreo y automatización industrial."""

from Modules.control_bombeo import ejecutar_control_bombeo
from Modules.control_presion import simular_control_presion
from Modules.mpu6050 import consultar_registro
from Modules.sdm630 import consultar_sdm630
from Modules.sobrecorriente import evaluar_sobrecorriente


def ejecutar_presion():
    """Ejecuta el módulo de control de presión."""
    try:
        presion = float(input("Ingrese la presión inicial en bar: "))
    except ValueError:
        print("ERROR: Ingrese un valor numérico.")
        return

    historial = simular_control_presion(presion)

    for registro in historial:
        print(
            f"Lectura {registro['lectura']}: "
            f"{registro['presion']} bar - "
            f"{registro['accion']}"
        )


def ejecutar_mpu6050():
    """Ejecuta la consulta de registros del sensor MPU6050."""
    consulta = input(
        "Ingrese dirección o nombre del registro MPU6050: "
    )

    registro = consultar_registro(consulta)

    if registro is None:
        print("Registro no encontrado.")
        return

    print(f"Dirección: {registro['direccion']}")
    print(f"Registro: {registro['register_name']}")
    print(f"Máscara: {registro['bit_mask']}")
    print(f"Frecuencia: {registro['sampling_rate']} Hz")


def ejecutar_sobrecorriente():
    """Ejecuta el módulo de monitoreo de sobrecorriente."""
    try:
        corriente = float(input("Ingrese la corriente en amperios: "))
    except ValueError:
        print("ERROR: Ingrese un valor numérico.")
        return

    resultado = evaluar_sobrecorriente(corriente)

    print(f"Valor consultado: {resultado['valor']} A")
    print(f"Existe en el historial: {resultado['existe']}")
    print(f"Umbral configurado: {resultado['umbral']} A")

    if resultado["alerta"]:
        print("ALERTA: Sobrecorriente detectada.")
    else:
        print("No se detectó una condición crítica.")


def mostrar_menu():
    """Muestra las opciones del sistema integrado."""
    print("\nSISTEMA INTEGRADO DE AUTOMATIZACIÓN")
    print("1. Control de presión")
    print("2. Consulta de sensor MPU6050")
    print("3. Monitoreo de sobrecorriente")
    print("4. Control de bombeo hidroeléctrico")
    print("5. Analizador eléctrico SDM630")
    print("0. Salir")


def main():
    """Ejecuta el menú principal del sistema."""
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            ejecutar_presion()
        elif opcion == "2":
            ejecutar_mpu6050()
        elif opcion == "3":
            ejecutar_sobrecorriente()
        elif opcion == "4":
            ejecutar_control_bombeo()
        elif opcion == "5":
            consultar_sdm630()
        elif opcion == "0":
            print("Sistema finalizado.")
            break
        else:
            print("Opción no válida.")


if __name__ == "__main__":
    main()
    