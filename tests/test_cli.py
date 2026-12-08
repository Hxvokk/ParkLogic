"""Pruebas de integración del programa de consola (TECH-04, HU-05, HU-06)."""
import io
import unittest
from contextlib import redirect_stdout

from main import main


def ejecutar(*argumentos):
    salida = io.StringIO()
    with redirect_stdout(salida):
        codigo = main(list(argumentos))
    return codigo, salida.getvalue()


class PruebasCLI(unittest.TestCase):
    def test_archivo_valido(self):
        codigo, texto = ejecutar("ejemplos/validos/basico.park", "--minutos", "90")
        self.assertEqual(codigo, 0)
        self.assertIn("Estacionamiento: CENTRO", texto)
        self.assertIn("Duración: 90 minutos", texto)
        self.assertIn("Costo base: $40.00", texto)

    def test_dentro_de_tolerancia(self):
        codigo, texto = ejecutar("ejemplos/validos/basico.park", "--minutos", "10")
        self.assertEqual(codigo, 0)
        self.assertIn("Costo base: $0.00", texto)

    def test_tarifa_decimal_en_archivo(self):
        _, texto = ejecutar("ejemplos/validos/sin_tolerancia.park", "--minutos", "90")
        self.assertIn("Costo base: $25.00", texto)

    def test_ruta_inexistente_termina_sin_excepcion(self):
        codigo, texto = ejecutar("ejemplos/no_existe.park", "--minutos", "60")
        self.assertEqual(codigo, 1)
        self.assertIn("Error: no se encontró el archivo ejemplos/no_existe.park", texto)

    def test_tarifa_negativa_muestra_error_sin_traza(self):
        codigo, texto = ejecutar("ejemplos/invalidos/05_tarifa_negativa.park", "--minutos", "60")
        self.assertEqual(codigo, 1)
        self.assertIn("Línea 2: TARIFA_HORA debe ser un número mayor que cero.", texto)
        self.assertNotIn("Traceback", texto)

    def test_clave_desconocida(self):
        codigo, texto = ejecutar("ejemplos/invalidos/01_clave_desconocida.park", "--minutos", "60")
        self.assertEqual(codigo, 1)
        self.assertIn("instrucción TARIFAX no reconocida", texto)

    def test_valor_no_numerico(self):
        _, texto = ejecutar("ejemplos/invalidos/04_valor_no_numerico.park", "--minutos", "60")
        self.assertIn("se esperaba un número", texto)

    def test_sin_fin(self):
        _, texto = ejecutar("ejemplos/invalidos/03_sin_fin.park", "--minutos", "60")
        self.assertIn("falta FIN_ESTACIONAMIENTO al final del archivo", texto)

    def test_tolerancia_decimal(self):
        _, texto = ejecutar("ejemplos/invalidos/06_tolerancia_decimal.park", "--minutos", "60")
        self.assertIn("TOLERANCIA debe ser un número entero de minutos", texto)

    def test_duracion_fuera_de_rango(self):
        for minutos in ("1500", "-10"):
            codigo, texto = ejecutar("ejemplos/validos/basico.park", "--minutos", minutos)
            self.assertEqual(codigo, 1)
            self.assertIn("Duración inválida: debe estar entre 0 y 1440 minutos.", texto)

    def test_cambiar_la_tarifa_en_el_archivo_cambia_el_resultado(self):
        import os, tempfile
        with tempfile.TemporaryDirectory() as carpeta:
            ruta = os.path.join(carpeta, "t.park")
            resultados = []
            for tarifa in ("20", "30"):
                with open(ruta, "w", encoding="utf-8") as f:
                    f.write(f"ESTACIONAMIENTO CENTRO\nTARIFA_HORA {tarifa}\nFIN_ESTACIONAMIENTO\n")
                resultados.append(ejecutar(ruta, "--minutos", "60")[1])
        self.assertIn("$20.00", resultados[0])
        self.assertIn("$30.00", resultados[1])


class PruebasCLISprint3(unittest.TestCase):
    def test_desglose_con_descuento(self):
        codigo, texto = ejecutar("ejemplos/validos/centro_basico.park", "--minutos", "180", "--cliente", "ESTUDIANTE")
        self.assertEqual(codigo, 0)
        for linea in ("Cliente: ESTUDIANTE", "Costo base: $60.00", "Descuento (20%): $12.00", "Total: $48.00"):
            self.assertIn(linea, texto)

    def test_cliente_por_defecto_es_general(self):
        _, texto = ejecutar("ejemplos/validos/centro_basico.park", "--minutos", "180")
        self.assertIn("Cliente: GENERAL", texto)
        self.assertIn("Descuento (0%): $0.00", texto)

    def test_vehiculo_restringido_muestra_acceso_no_autorizado(self):
        codigo, texto = ejecutar("ejemplos/validos/completo.park", "--minutos", "60", "--vehiculo", "CAMION")
        self.assertEqual(codigo, 0)
        self.assertIn("Acceso no autorizado", texto)
        self.assertNotIn("Total", texto)

    def test_horario_se_muestra_sin_cambiar_el_cobro(self):
        _, texto = ejecutar("ejemplos/validos/completo.park", "--minutos", "180")
        self.assertIn("Horario: 07:00 a 21:00", texto)
        self.assertIn("Total: $60.00", texto)

    def test_vehiculo_desconocido_da_error_claro(self):
        codigo, texto = ejecutar("ejemplos/validos/completo.park", "--minutos", "60", "--vehiculo", "BICI")
        self.assertEqual(codigo, 1)
        self.assertIn("Vehículo BICI no reconocido", texto)

    def test_cliente_en_minusculas_da_error(self):
        codigo, texto = ejecutar("ejemplos/validos/centro_basico.park", "--minutos", "60", "--cliente", "estudiante")
        self.assertEqual(codigo, 1)
        self.assertIn("Cliente estudiante inválido", texto)

    def test_errores_del_archivo_y_de_la_duracion_juntos(self):
        codigo, texto = ejecutar("ejemplos/invalidos/08_maximo_cero.park", "--minutos", "abc")
        self.assertEqual(codigo, 1)
        self.assertIn("MAXIMO_DIARIO debe ser un número mayor que cero", texto)
        self.assertIn("Duración inválida", texto)


if __name__ == "__main__":
    unittest.main()
