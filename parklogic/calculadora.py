"""Motor de cálculo: cobro básico y tolerancia.

Historias: HU-04 (duración de la estancia) y TECH-03 (motor de cálculo).
Se usa Decimal y no float para no tener errores de redondeo con dinero.
"""
from decimal import Decimal, ROUND_HALF_UP

DURACION_MAXIMA = 1440
MENSAJE_DURACION = "Duración inválida: debe estar entre 0 y 1440 minutos."


def convertir_duracion(texto):
    """Convierte la duración escrita por el usuario a entero de minutos.

    Devuelve None si no es un entero entre 0 y 1440.
    """
    try:
        minutos = int(texto)
    except (TypeError, ValueError):
        return None
    if minutos < 0 or minutos > DURACION_MAXIMA:
        return None
    return minutos


def calcular_costo_base(estacionamiento, minutos):
    """Calcula el costo base de una estancia.

    1. Si los minutos son menores o iguales a la tolerancia, cuesta 0.
    2. Si se pasa, se cobra desde el minuto 0 y cada hora iniciada cuenta completa.
    """
    if minutos <= estacionamiento.tolerancia:
        return Decimal("0.00")
    horas = -(-minutos // 60)  # redondeo hacia arriba
    costo = horas * estacionamiento.tarifa_hora
    return costo.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def formato_pesos(importe):
    """Muestra un importe como $40.00."""
    return f"${importe:.2f}"
