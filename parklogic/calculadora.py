"""Motor de cálculo: cobro básico, tolerancia, máximo, descuento y desglose.

Historias: HU-04 (duración), TECH-03 (motor de cálculo básico), TECH-13 (máximo y descuentos), HU-07 (descuentos),
HU-08 (máximo diario), HU-10 (desglose), HU-11 (tarifas por vehículo) y
HU-12 (restricciones).
Se usa Decimal y no float para no tener errores de redondeo con dinero.
"""
import re
from decimal import Decimal, ROUND_HALF_UP

from parklogic.modelo import Cobro

DURACION_MAXIMA = 1440
MENSAJE_DURACION = "Duración inválida: debe estar entre 0 y 1440 minutos."


def convertir_duracion(texto):
    """Convierte la duración escrita por el usuario a entero de minutos.

    Devuelve None si no es un entero entre 0 y 1440.
    """
    # Solo dígitos del 0 al 9: int() también acepta "1_0", "+5" y dígitos de otros idiomas.
    if not isinstance(texto, str) or not re.fullmatch(r"[0-9]+", texto.strip()):
        return None
    minutos = int(texto)
    if minutos > DURACION_MAXIMA:
        return None
    return minutos


def redondear(importe):
    """Redondea a dos decimales, la mitad hacia arriba."""
    return importe.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def calcular_costo_base(estacionamiento, minutos, tarifa=None):
    """Calcula el costo base de una estancia, sin máximo ni descuento.

    1. Si los minutos son menores o iguales a la tolerancia, cuesta 0.
    2. Si se pasa, se cobra desde el minuto 0 y cada hora iniciada cuenta completa.
    Si no se da una tarifa, se usa TARIFA_HORA.
    """
    if tarifa is None:
        tarifa = estacionamiento.tarifa_hora
    if minutos <= estacionamiento.tolerancia:
        return Decimal("0.00")
    horas = -(-minutos // 60)  # redondeo hacia arriba
    return redondear(horas * tarifa)


def calcular_cobro(estacionamiento, consulta):
    """Aplica las reglas en el orden de la semántica y devuelve el desglose.

    Restricción, tarifa, tolerancia, costo base, máximo, descuento y total.
    """
    if consulta.vehiculo in estacionamiento.restricciones:
        return Cobro(autorizado=False)

    tarifa = estacionamiento.tarifas_vehiculo.get(consulta.vehiculo, estacionamiento.tarifa_hora)
    costo_base = calcular_costo_base(estacionamiento, consulta.minutos, tarifa)

    # El máximo se aplica antes del descuento.
    if estacionamiento.maximo_diario is not None:
        costo_base = min(costo_base, redondear(estacionamiento.maximo_diario))

    porcentaje = estacionamiento.descuentos.get(consulta.cliente, Decimal("0"))
    descuento = redondear(costo_base * porcentaje / 100)
    total = costo_base - descuento
    return Cobro(True, tarifa, costo_base, porcentaje, descuento, total)


def formato_pesos(importe):
    """Muestra un importe como $40.00."""
    return f"${importe:.2f}"
