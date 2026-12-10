"""Pruebas del cálculo (TECH-03, HU-04, HU-02, HU-03)."""
import unittest
from decimal import Decimal

from parklogic.calculadora import calcular_costo_base, convertir_duracion, formato_pesos
from parklogic.modelo import Estacionamiento


def est(tarifa="20", tolerancia=0):
    return Estacionamiento("CENTRO", Decimal(tarifa), tolerancia)


class PruebasCalculadora(unittest.TestCase):
    def test_cobro_basico_120_minutos(self):
        self.assertEqual(calcular_costo_base(est(), 120), Decimal("40.00"))

    def test_fraccion_cuenta_como_hora_completa(self):
        self.assertEqual(calcular_costo_base(est(), 90), Decimal("40.00"))

    def test_hora_iniciada_61_minutos(self):
        self.assertEqual(calcular_costo_base(est(), 60), Decimal("20.00"))
        self.assertEqual(calcular_costo_base(est(), 61), Decimal("40.00"))

    def test_dentro_de_tolerancia(self):
        self.assertEqual(calcular_costo_base(est(tolerancia=15), 10), Decimal("0.00"))

    def test_limite_de_tolerancia_no_se_cobra(self):
        self.assertEqual(calcular_costo_base(est(tolerancia=15), 15), Decimal("0.00"))

    def test_al_pasar_la_tolerancia_se_cobra_desde_el_minuto_cero(self):
        self.assertEqual(calcular_costo_base(est(tolerancia=15), 16), Decimal("20.00"))

    def test_duracion_cero(self):
        self.assertEqual(calcular_costo_base(est(), 0), Decimal("0.00"))

    def test_cambiar_la_tarifa_cambia_el_costo(self):
        self.assertEqual(calcular_costo_base(est("20"), 60), Decimal("20.00"))
        self.assertEqual(calcular_costo_base(est("30"), 60), Decimal("30.00"))

    def test_tarifa_decimal(self):
        self.assertEqual(calcular_costo_base(est("12.5"), 90), Decimal("25.00"))

    def test_duracion_valida(self):
        for texto, esperado in (("0", 0), ("90", 90), ("1440", 1440)):
            self.assertEqual(convertir_duracion(texto), esperado)

    def test_duracion_invalida(self):
        for texto in ("1500", "-10", "abc", "7.5", ""):
            self.assertIsNone(convertir_duracion(texto))

    def test_duracion_solo_acepta_digitos_normales(self):
        """D-02: no se aceptan guion bajo, signo más ni dígitos de otros idiomas."""
        for texto in ("1_0", "+60", "٦٠", "6 0"):
            self.assertIsNone(convertir_duracion(texto))
        self.assertEqual(convertir_duracion(" 60 "), 60)

    def test_formato_de_pesos(self):
        self.assertEqual(formato_pesos(Decimal("40")), "$40.00")


if __name__ == "__main__":
    unittest.main()
