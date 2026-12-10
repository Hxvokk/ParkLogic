"""Pruebas de las instrucciones del Sprint 3 en el validador (HU-07, HU-08, HU-09, HU-11, HU-12)."""
import unittest
from decimal import Decimal

from parklogic.lector import leer_texto
from parklogic.modelo import Estacionamiento
from parklogic.validador import validar, validar_consulta


def validar_con(extra):
    return validar(leer_texto(f"ESTACIONAMIENTO CENTRO\nTARIFA_HORA 20\n{extra}FIN_ESTACIONAMIENTO\n"))


class PruebasInstruccionesNuevas(unittest.TestCase):
    def test_configuracion_completa(self):
        est, errores = validar_con(
            "MAXIMO_DIARIO 150\nDESCUENTO ESTUDIANTE 20\nDESCUENTO PROFESOR 10\nHORARIO 07:00 21:00\n"
            "TARIFA_VEHICULO MOTO 10\nRESTRINGIR CAMION\n")
        self.assertEqual(errores, [])
        self.assertEqual(est.maximo_diario, Decimal("150"))
        self.assertEqual(est.descuentos, {"ESTUDIANTE": Decimal("20"), "PROFESOR": Decimal("10")})
        self.assertEqual(est.horario, ("07:00", "21:00"))
        self.assertEqual(est.tarifas_vehiculo, {"MOTO": Decimal("10")})
        self.assertEqual(est.restricciones, {"CAMION"})

    def test_valores_por_defecto(self):
        est, _ = validar_con("")
        self.assertIsNone(est.maximo_diario)
        self.assertEqual(est.descuentos, {})
        self.assertIsNone(est.horario)
        self.assertEqual(est.restricciones, set())

    def test_maximo_invalido(self):
        _, errores = validar_con("MAXIMO_DIARIO 0\n")
        self.assertIn("Línea 3: MAXIMO_DIARIO debe ser un número mayor que cero.", errores)
        _, errores = validar_con("MAXIMO_DIARIO abc\n")
        self.assertIn("Línea 3: valor abc inválido para MAXIMO_DIARIO, se esperaba un número.", errores)

    def test_descuento_fuera_de_rango(self):
        for valor in ("120", "-5"):
            _, errores = validar_con(f"DESCUENTO ESTUDIANTE {valor}\n")
            self.assertIn("Línea 3: el porcentaje de DESCUENTO debe estar entre 0 y 100.", errores)

    def test_descuento_limites_validos(self):
        est, errores = validar_con("DESCUENTO A 0\nDESCUENTO B 100\n")
        self.assertEqual(errores, [])
        self.assertEqual(est.descuentos["B"], Decimal("100"))

    def test_descuento_no_numerico(self):
        _, errores = validar_con("DESCUENTO ESTUDIANTE mucho\n")
        self.assertIn("Línea 3: valor mucho inválido para DESCUENTO, se esperaba un porcentaje.", errores)

    def test_descuento_con_valores_de_menos(self):
        _, errores = validar_con("DESCUENTO ESTUDIANTE\n")
        self.assertIn("Línea 3: DESCUENTO necesita una categoría y un porcentaje.", errores)

    def test_categoria_en_minusculas(self):
        _, errores = validar_con("DESCUENTO estudiante 20\n")
        self.assertIn(
            "Línea 3: categoría estudiante inválida para DESCUENTO, usa mayúsculas, números o guion bajo.", errores)

    def test_categoria_repetida(self):
        _, errores = validar_con("DESCUENTO ESTUDIANTE 20\nDESCUENTO ESTUDIANTE 30\n")
        self.assertIn("Línea 4: DESCUENTO para ESTUDIANTE ya se declaró en la línea 3.", errores)

    def test_categorias_distintas_no_son_repetidas(self):
        _, errores = validar_con("DESCUENTO ESTUDIANTE 20\nDESCUENTO PROFESOR 10\n")
        self.assertEqual(errores, [])

    def test_horario_invalido(self):
        for hora in ("25:00", "7:00", "12:60", "abc"):
            _, errores = validar_con(f"HORARIO {hora} 21:00\n")
            self.assertIn(
                f"Línea 3: hora {hora} inválida para HORARIO, usa el formato HH:MM entre 00:00 y 23:59.", errores)

    def test_horario_con_una_sola_hora(self):
        _, errores = validar_con("HORARIO 07:00\n")
        self.assertIn("Línea 3: HORARIO necesita hora de inicio y hora de fin.", errores)

    def test_horario_repetido(self):
        _, errores = validar_con("HORARIO 07:00 21:00\nHORARIO 08:00 20:00\n")
        self.assertIn("Línea 4: HORARIO ya se declaró en la línea 3.", errores)

    def test_tarifa_vehiculo_invalida(self):
        _, errores = validar_con("TARIFA_VEHICULO MOTO -10\n")
        self.assertIn("Línea 3: la tarifa de TARIFA_VEHICULO debe ser un número mayor que cero.", errores)

    def test_restringir_sin_categoria(self):
        _, errores = validar_con("RESTRINGIR\n")
        self.assertIn("Línea 3: RESTRINGIR necesita una categoría de vehículo.", errores)

    def test_maximo_repetido(self):
        _, errores = validar_con("MAXIMO_DIARIO 100\nMAXIMO_DIARIO 200\n")
        self.assertIn("Línea 4: MAXIMO_DIARIO ya se declaró en la línea 3.", errores)


class PruebasDefectos(unittest.TestCase):
    def test_numeros_con_digitos_de_otros_idiomas(self):
        """D-02: la gramática solo permite los dígitos del 0 al 9."""
        _, errores = validar_con("MAXIMO_DIARIO ١٥٠\n")
        self.assertIn("Línea 3: valor ١٥٠ inválido para MAXIMO_DIARIO, se esperaba un número.", errores)


class PruebasConsulta(unittest.TestCase):
    def setUp(self):
        self.est = Estacionamiento("C", Decimal("20"), tarifas_vehiculo={"MOTO": Decimal("10")},
                                   restricciones={"CAMION"})

    def test_consulta_valida(self):
        self.assertEqual(validar_consulta(self.est, "ESTUDIANTE", "MOTO"), [])
        self.assertEqual(validar_consulta(self.est, "GENERAL", None), [])

    def test_vehiculo_restringido_es_reconocido(self):
        self.assertEqual(validar_consulta(self.est, "GENERAL", "CAMION"), [])

    def test_vehiculo_no_reconocido(self):
        errores = validar_consulta(self.est, "GENERAL", "BICI")
        self.assertEqual(errores, ["Vehículo BICI no reconocido. Categorías configuradas: MOTO."])

    def test_sin_tarifas_de_vehiculo_cualquier_vehiculo_vale(self):
        est = Estacionamiento("C", Decimal("20"))
        self.assertEqual(validar_consulta(est, "GENERAL", "BICI"), [])

    def test_categoria_con_formato_invalido(self):
        self.assertEqual(len(validar_consulta(self.est, "estudiante", None)), 1)
        self.assertEqual(len(validar_consulta(self.est, "GENERAL", "moto")), 1)


if __name__ == "__main__":
    unittest.main()
