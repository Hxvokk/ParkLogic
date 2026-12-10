"""Pruebas del lector (TECH-01, HU-05)."""
import os
import tempfile
import unittest

from parklogic.lector import ArchivoNoEncontrado, leer_archivo, leer_texto

BASICO = "ESTACIONAMIENTO CENTRO\nTARIFA_HORA 20\nTOLERANCIA 15\nFIN_ESTACIONAMIENTO\n"


class PruebasLector(unittest.TestCase):
    def test_lectura_correcta(self):
        ins = leer_texto(BASICO)
        self.assertEqual([i.clave for i in ins],
                         ["ESTACIONAMIENTO", "TARIFA_HORA", "TOLERANCIA", "FIN_ESTACIONAMIENTO"])
        self.assertEqual(ins[1].valores, ["20"])

    def test_conserva_numero_de_linea(self):
        ins = leer_texto(BASICO)
        self.assertEqual(ins[2].clave, "TOLERANCIA")
        self.assertEqual(ins[2].linea, 3)

    def test_ignora_comentarios_y_lineas_vacias(self):
        ins = leer_texto("# comentario\n\nESTACIONAMIENTO CENTRO  # nombre\n  TARIFA_HORA   20\n")
        self.assertEqual(len(ins), 2)
        self.assertEqual(ins[0].linea, 3)
        self.assertEqual(ins[1].linea, 4)
        self.assertEqual(ins[1].valores, ["20"])

    def test_nombre_con_varias_palabras(self):
        ins = leer_texto("ESTACIONAMIENTO PLAZA NORTE\n")
        self.assertEqual(ins[0].valores, ["PLAZA", "NORTE"])

    def test_lee_archivo_existente(self):
        with tempfile.TemporaryDirectory() as carpeta:
            ruta = os.path.join(carpeta, "prueba.park")
            with open(ruta, "w", encoding="utf-8") as f:
                f.write(BASICO)
            self.assertEqual(len(leer_archivo(ruta)), 4)

    def test_archivo_ausente(self):
        with self.assertRaises(ArchivoNoEncontrado):
            leer_archivo("ejemplos/no_existe.park")


class PruebasLectorDefectos(unittest.TestCase):
    def test_archivo_con_bom_de_windows(self):
        """D-01: un archivo guardado con BOM se lee igual que uno sin BOM."""
        with tempfile.TemporaryDirectory() as carpeta:
            ruta = os.path.join(carpeta, "bom.park")
            with open(ruta, "wb") as f:
                f.write(b"\xef\xbb\xbf" + BASICO.encode("utf-8"))
            self.assertEqual(leer_archivo(ruta)[0].clave, "ESTACIONAMIENTO")


if __name__ == "__main__":
    unittest.main()
