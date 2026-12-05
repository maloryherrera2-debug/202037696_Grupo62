"""Pruebas del sistema integrado de automatización industrial."""

import unittest
from unittest.mock import patch

from Modules.control_bombeo import ejecutar_control_bombeo
from Modules.control_presion import simular_control_presion
from Modules.mpu6050 import consultar_registro
from Modules.sdm630 import POWER_SDM
from Modules.sobrecorriente import evaluar_sobrecorriente


class TestSistemaIndustrial(unittest.TestCase):
    """Valida los módulos integrados del proyecto."""

    def test_control_presion_critica(self):
        """Comprueba la detección de una presión crítica."""
        historial = simular_control_presion(6.0)

        self.assertEqual(
            historial[0]["accion"],
            "Ruptura inminente. Abortar.",
        )

    def test_registro_mpu6050(self):
        """Comprueba la consulta del sensor MPU6050."""
        registro = consultar_registro("0x3B")

        self.assertIsNotNone(registro)
        self.assertEqual(
            registro["register_name"],
            "ACCEL_XOUT_H",
        )

    def test_sobrecorriente(self):
        """Comprueba una condición de sobrecorriente."""
        resultado = evaluar_sobrecorriente(30.2)

        self.assertTrue(resultado["existe"])
        self.assertTrue(resultado["alerta"])
        self.assertEqual(resultado["umbral"], 25.0)

    def test_control_bombeo(self):
        """Comprueba la detección de falla del sensor."""
        with patch("builtins.print") as salida:
            ejecutar_control_bombeo(100)

        texto = " ".join(
            str(llamada)
            for llamada in salida.call_args_list
        )

        self.assertIn(
            "Falla de lectura del sensor",
            texto,
        )

    def test_registro_sdm630(self):
        """Comprueba un registro del analizador SDM630."""
        self.assertIn("0x00", POWER_SDM)
        self.assertEqual(
            POWER_SDM["0x00"]["phase"],
            "L1",
        )
        self.assertEqual(
            POWER_SDM["0x00"]["alarm_threshold"],
            250,
        )


if __name__ == "__main__":
    unittest.main()
    