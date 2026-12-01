"""Pruebas del validador (TECH-02, HU-06, HU-01, HU-02, HU-03)."""
import unittest
from decimal import Decimal

from parklogic.lector import leer_texto
from parklogic.validador import validar


def validar_texto(texto):
    return validar(leer_texto(texto))


def con_tarifa(linea_tarifa, extra=""):
    return f"ESTACIONAMIENTO CENTRO\n{linea_tarifa}\n{extra}FIN_ESTACIONAMIENTO\n"


class PruebasValidador(unittest.TestCase):
    def test_configuracion_valida(self):
        est, errores = validar_texto(
            "ESTACIONAMIENTO CENTRO\nTARIFA_HORA 20\nTOLERANCIA 15\nFIN_ESTACIONAMIENTO\n")
        self.assertEqual(errores, [])
        self.assertEqual(est.nombre, "CENTRO")
        self.assertEqual(est.tarifa_hora, Decimal("20"))
        self.assertEqual(est.tolerancia, 15)

    def test_tarifa_decimal_valida(self):
        est, errores = validar_texto(con_tarifa("TARIFA_HORA 12.5"))
        self.assertEqual(errores, [])
        self.assertEqual(est.tarifa_hora, Decimal("12.5"))

    def test_tolerancia_por_defecto_es_cero(self):
        est, _ = validar_texto(con_tarifa("TARIFA_HORA 20"))
        self.assertEqual(est.tolerancia, 0)

    def test_clave_desconocida(self):
        _, errores = validar_texto(con_tarifa("TARIFA_HORA 20", "TARIFAX 20\n"))
        self.assertIn("Línea 3: instrucción TARIFAX no reconocida.", errores)

    def test_tarifa_negativa_cero(self):
        for valor in ("-5", "0"):
            _, errores = validar_texto(con_tarifa(f"TARIFA_HORA {valor}"))
            self.assertIn("Línea 2: TARIFA_HORA debe ser un número mayor que cero.", errores)

    def test_tarifa_no_numerica(self):
        _, errores = validar_texto(con_tarifa("TARIFA_HORA abc"))
        self.assertIn("Línea 2: valor abc inválido para TARIFA_HORA, se esperaba un número.", errores)

    def test_tarifa_con_formato_raro(self):
        for valor in ("1e3", "$20", "20,5", "NaN"):
            _, errores = validar_texto(con_tarifa(f"TARIFA_HORA {valor}"))
            self.assertIn(f"Línea 2: valor {valor} inválido para TARIFA_HORA, se esperaba un número.", errores)

    def test_tolerancia_invalida(self):
        mensaje = "TOLERANCIA debe ser un número entero de minutos igual o mayor que cero."
        for valor in ("-5", "7.5", "abc"):
            _, errores = validar_texto(con_tarifa("TARIFA_HORA 20", f"TOLERANCIA {valor}\n"))
            self.assertIn(f"Línea 3: {mensaje}", errores)

    def test_tolerancia_cero_es_valida(self):
        est, errores = validar_texto(con_tarifa("TARIFA_HORA 20", "TOLERANCIA 0\n"))
        self.assertEqual(errores, [])
        self.assertEqual(est.tolerancia, 0)

    def test_falta_nombre(self):
        _, errores = validar_texto("ESTACIONAMIENTO\nTARIFA_HORA 20\nFIN_ESTACIONAMIENTO\n")
        self.assertIn("Línea 1: falta el nombre del estacionamiento.", errores)

    def test_falta_fin(self):
        _, errores = validar_texto("ESTACIONAMIENTO CENTRO\nTARIFA_HORA 20\n")
        self.assertIn("Línea 2: falta FIN_ESTACIONAMIENTO al final del archivo.", errores)

    def test_no_empieza_con_estacionamiento(self):
        _, errores = validar_texto("TARIFA_HORA 20\nFIN_ESTACIONAMIENTO\n")
        self.assertIn("Línea 1: el archivo debe comenzar con ESTACIONAMIENTO.", errores)

    def test_falta_tarifa(self):
        _, errores = validar_texto("ESTACIONAMIENTO CENTRO\nFIN_ESTACIONAMIENTO\n")
        self.assertIn("Error: el archivo no tiene la instrucción TARIFA_HORA.", errores)

    def test_instruccion_repetida(self):
        _, errores = validar_texto(con_tarifa("TARIFA_HORA 20", "TARIFA_HORA 30\n"))
        self.assertIn("Línea 3: TARIFA_HORA ya se declaró en la línea 2.", errores)

    def test_instruccion_despues_del_fin(self):
        _, errores = validar_texto(con_tarifa("TARIFA_HORA 20") + "TOLERANCIA 5\n")
        self.assertIn("Línea 4: no puede haber instrucciones después de FIN_ESTACIONAMIENTO.", errores)

    def test_instruccion_del_sprint_3_no_disponible(self):
        _, errores = validar_texto(con_tarifa("TARIFA_HORA 20", "MAXIMO_DIARIO 150\n"))
        self.assertIn("Línea 3: la instrucción MAXIMO_DIARIO todavía no está disponible en esta versión.", errores)

    def test_junta_todos_los_errores(self):
        _, errores = validar_texto("ESTACIONAMIENTO CENTRO\nTARIFA_HORA -5\nTOLERANCIA 7.5\nFIN_ESTACIONAMIENTO\n")
        self.assertEqual(len(errores), 2)

    def test_archivo_vacio(self):
        _, errores = validar_texto("")
        self.assertEqual(errores, ["Error: el archivo está vacío."])


if __name__ == "__main__":
    unittest.main()
