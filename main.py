"""Programa de consola de ParkLogic.

Uso:
    python main.py ejemplos/validos/basico.park --minutos 90
"""
import argparse
import sys

from parklogic.calculadora import MENSAJE_DURACION, calcular_costo_base, convertir_duracion, formato_pesos
from parklogic.lector import ArchivoIlegible, ArchivoNoEncontrado, leer_archivo
from parklogic.validador import validar


def main(argumentos=None):
    """Ejecuta el programa y devuelve 0 si todo salió bien, 1 si hubo errores."""
    parser = argparse.ArgumentParser(description="ParkLogic: cobro de estacionamiento a partir de un archivo .park")
    parser.add_argument("archivo", help="ruta del archivo .park")
    parser.add_argument("--minutos", required=True, help="duración de la estancia en minutos (0 a 1440)")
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
    if errores:
        for error in errores:
            print(error)
        return 1

    costo = calcular_costo_base(estacionamiento, minutos)
    print(f"Estacionamiento: {estacionamiento.nombre}")
    print(f"Duración: {minutos} minutos")
    print(f"Costo base: {formato_pesos(costo)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
