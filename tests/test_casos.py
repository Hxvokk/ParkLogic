"""Ejecuta los casos válidos e inválidos de tests/casos.py (TECH-04)."""
import io
import unittest
from contextlib import redirect_stdout

from main import main
from tests.casos import CASOS


class PruebasCasos(unittest.TestCase):
    def test_casos_con_resultado_esperado(self):
        for id_caso, archivo, datos, codigo_esperado, lineas, _ in CASOS:
            with self.subTest(caso=id_caso):
                salida = io.StringIO()
                with redirect_stdout(salida):
                    codigo = main([f"ejemplos/{archivo}"] + datos)
                self.assertEqual(codigo, codigo_esperado)
                mostradas = salida.getvalue().splitlines()
                for linea in lineas:
                    self.assertIn(linea, mostradas)


if __name__ == "__main__":
    unittest.main()
