"""Programa de consola de ParkLogic.

Uso:
    python main.py ejemplos/validos/centro_basico.park --minutos 180 --cliente ESTUDIANTE
"""
import argparse
import sys

from parklogic.calculadora import MENSAJE_DURACION, calcular_cobro, convertir_duracion, formato_pesos
from parklogic.lector import ArchivoIlegible, ArchivoNoEncontrado, leer_archivo
from parklogic.modelo import Consulta
from parklogic.validador import validar, validar_consulta


def main(argumentos=None):
    """Ejecuta el programa y devuelve 0 si todo salió bien, 1 si hubo errores."""
    parser = argparse.ArgumentParser(description="ParkLogic: cobro de estacionamiento a partir de un archivo .park")
    parser.add_argument("archivo", help="ruta del archivo .park")
    parser.add_argument("--minutos", required=True, help="duración de la estancia en minutos (0 a 1440)")
    parser.add_argument("--cliente", default="GENERAL", help="categoría del cliente (por defecto GENERAL)")
    parser.add_argument("--vehiculo", default=None, help="categoría del vehículo (opcional)")
    try:
        args = parser.parse_args(argumentos)
    except SystemExit as salida:
        return int(salida.code or 0)

    try:
        instrucciones = leer_archivo(args.archivo)
    except ArchivoNoEncontrado:
        print(f"Error: no se encontró el archivo {args.archivo}")
        return 1
    except ArchivoIlegible:
        print(f"Error: no se pudo leer el archivo {args.archivo}")
        return 1

    estacionamiento, errores = validar(instrucciones)
    minutos = convertir_duracion(args.minutos)
    if minutos is None:
        errores.append(MENSAJE_DURACION)
    if estacionamiento is not None:
        errores += validar_consulta(estacionamiento, args.cliente, args.vehiculo)
    if errores:
        for error in errores:
            print(error)
        return 1

    consulta = Consulta(minutos, args.cliente, args.vehiculo)
    cobro = calcular_cobro(estacionamiento, consulta)

    print(f"Estacionamiento: {estacionamiento.nombre}")
    if estacionamiento.horario:
        print(f"Horario: {estacionamiento.horario[0]} a {estacionamiento.horario[1]}")
    if not cobro.autorizado:
        print(f"Acceso no autorizado: el vehículo {consulta.vehiculo} está restringido.")
        return 0
    print(f"Duración: {minutos} minutos")
    print(f"Cliente: {consulta.cliente}")
    if consulta.vehiculo:
        print(f"Vehículo: {consulta.vehiculo}")
    print(f"Costo base: {formato_pesos(cobro.costo_base)}")
    print(f"Descuento ({cobro.porcentaje.normalize():f}%): {formato_pesos(cobro.descuento)}")
    print(f"Total: {formato_pesos(cobro.total)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
