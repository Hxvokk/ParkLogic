"""Pruebas del desglose del cobro (TECH-03, HU-07, HU-08, HU-10, HU-11, HU-12)."""
import unittest
from decimal import Decimal

from parklogic.calculadora import calcular_cobro
from parklogic.modelo import Consulta, Estacionamiento

D = Decimal


def estacionamiento(**cambios):
    datos = dict(nombre="CENTRO", tarifa_hora=D("20"), tolerancia=15, maximo_diario=D("150"),
                 descuentos={"ESTUDIANTE": D("20")}, tarifas_vehiculo={"MOTO": D("10")},
                 restricciones={"CAMION"})
    datos.update(cambios)
    return Estacionamiento(**datos)


class PruebasCobro(unittest.TestCase):
    def test_descuento_de_estudiante(self):
        cobro = calcular_cobro(estacionamiento(), Consulta(180, "ESTUDIANTE"))
        self.assertEqual((cobro.costo_base, cobro.descuento, cobro.total), (D("60.00"), D("12.00"), D("48.00")))

    def test_cliente_sin_descuento_paga_completo(self):
        cobro = calcular_cobro(estacionamiento(), Consulta(180, "GENERAL"))
        self.assertEqual((cobro.descuento, cobro.total), (D("0.00"), D("60.00")))

    def test_categoria_desconocida_paga_completo(self):
        cobro = calcular_cobro(estacionamiento(), Consulta(180, "VIP"))
        self.assertEqual(cobro.total, D("60.00"))

    def test_maximo_limita_el_costo_base(self):
        cobro = calcular_cobro(estacionamiento(), Consulta(600))
        self.assertEqual(cobro.total, D("150.00"))

    def test_el_maximo_se_aplica_antes_del_descuento(self):
        cobro = calcular_cobro(estacionamiento(), Consulta(600, "ESTUDIANTE"))
        self.assertEqual((cobro.costo_base, cobro.descuento, cobro.total), (D("150.00"), D("30.00"), D("120.00")))

    def test_sin_maximo_no_hay_limite(self):
        cobro = calcular_cobro(estacionamiento(maximo_diario=None), Consulta(600))
        self.assertEqual(cobro.total, D("200.00"))

    def test_estancia_menor_al_maximo_no_cambia(self):
        cobro = calcular_cobro(estacionamiento(), Consulta(60))
        self.assertEqual(cobro.total, D("20.00"))

    def test_dentro_de_tolerancia_todo_es_cero(self):
        cobro = calcular_cobro(estacionamiento(), Consulta(10, "ESTUDIANTE"))
        self.assertEqual((cobro.costo_base, cobro.descuento, cobro.total), (D("0.00"), D("0.00"), D("0.00")))

    def test_tarifa_de_vehiculo_reemplaza_la_general(self):
        cobro = calcular_cobro(estacionamiento(), Consulta(120, vehiculo="MOTO"))
        self.assertEqual((cobro.tarifa, cobro.total), (D("10"), D("20.00")))

    def test_vehiculo_sin_tarifa_usa_la_general(self):
        cobro = calcular_cobro(estacionamiento(), Consulta(120, vehiculo="AUTO"))
        self.assertEqual(cobro.total, D("40.00"))

    def test_vehiculo_restringido_no_se_cobra(self):
        cobro = calcular_cobro(estacionamiento(), Consulta(120, vehiculo="CAMION"))
        self.assertFalse(cobro.autorizado)

    def test_vehiculo_no_restringido_continua(self):
        self.assertTrue(calcular_cobro(estacionamiento(), Consulta(120, vehiculo="MOTO")).autorizado)

    def test_redondeo_de_la_mitad_hacia_arriba(self):
        # 10% de 12.50 = 1.25; 50% de 0.05 = 0.025, que sube a 0.03
        est = estacionamiento(tarifa_hora=D("12.5"), tolerancia=0, maximo_diario=None,
                              descuentos={"X": D("10")})
        cobro = calcular_cobro(est, Consulta(60, "X"))
        self.assertEqual((cobro.descuento, cobro.total), (D("1.25"), D("11.25")))
        est = estacionamiento(tarifa_hora=D("0.05"), tolerancia=0, maximo_diario=None,
                              descuentos={"X": D("50")})
        self.assertEqual(calcular_cobro(est, Consulta(60, "X")).descuento, D("0.03"))

    def test_descuento_de_100_deja_total_cero(self):
        est = estacionamiento(descuentos={"BECA": D("100")})
        self.assertEqual(calcular_cobro(est, Consulta(180, "BECA")).total, D("0.00"))

    def test_horario_no_cambia_el_cobro(self):
        sin = calcular_cobro(estacionamiento(), Consulta(180))
        con = calcular_cobro(estacionamiento(horario=("07:00", "21:00")), Consulta(180))
        self.assertEqual(sin, con)


if __name__ == "__main__":
    unittest.main()
