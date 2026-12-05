"""Mapa simplificado de registros del sensor MPU6050."""


REGISTROS_MPU = {
    "0x3B": {
        "register_name": "ACCEL_XOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000,
    },
    "0x3D": {
        "register_name": "ACCEL_YOUT_L",
        "bit_mask": 0xE0,
        "sampling_rate": 1000,
    },
    "0x6B": {
        "register_name": "PWR_MGMT_1",
        "bit_mask": 0x40,
        "sampling_rate": 100,
    },
}


def consultar_registro(consulta):
    """Consulta un registro por dirección hexadecimal o nombre."""
    consulta = consulta.strip()

    if consulta.lower().startswith("0x"):
        consulta = "0x" + consulta[2:].upper()

    datos = REGISTROS_MPU.get(consulta)
    direccion = consulta

    if datos is None:
        for clave, contenido in REGISTROS_MPU.items():
            nombre = contenido.get("register_name", "")

            if nombre.lower() == consulta.lower():
                direccion = clave
                datos = contenido
                break

    if datos is None:
        return None

    return {
        "direccion": direccion,
        **datos,
    }