"""Validador de instrucciones y valores.

Historias: TECH-02 (validar sintaxis y valores) y HU-06 (mensajes de error).
Devuelve el Estacionamiento y la lista de errores. Junta todos los errores
que encuentre, no se detiene en el primero.
"""
import re
from decimal import Decimal

from parklogic.modelo import Estacionamiento

CLAVES_SPRINT_2 = {"ESTACIONAMIENTO", "TARIFA_HORA", "TOLERANCIA", "FIN_ESTACIONAMIENTO"}
# Instrucciones que existen en el lenguaje pero se implementan en el Sprint 3.
CLAVES_SPRINT_3 = {"MAXIMO_DIARIO", "DESCUENTO", "HORARIO", "TARIFA_VEHICULO", "RESTRINGIR"}


def _numero(texto):
    """Convierte a Decimal un número escrito con dígitos y un punto decimal opcional."""
    if not re.fullmatch(r"-?\d+(\.\d+)?", texto):
        return None
    return Decimal(texto)


def validar(instrucciones):
    """Valida la lista de instrucciones. Devuelve (estacionamiento, errores)."""
    errores = []

    if not instrucciones:
        return None, ["Error: el archivo está vacío."]

    primera = instrucciones[0]
    if primera.clave != "ESTACIONAMIENTO":
        errores.append(f"Línea {primera.linea}: el archivo debe comenzar con ESTACIONAMIENTO.")

    nombre = None
    tarifa = None
    tolerancia = Decimal(0)
    vistas = {}
    cerrado = False

    for ins in instrucciones:
        if cerrado:
            errores.append(
                f"Línea {ins.linea}: no puede haber instrucciones después de FIN_ESTACIONAMIENTO.")
            continue

        if ins.clave not in CLAVES_SPRINT_2 and ins.clave not in CLAVES_SPRINT_3:
            errores.append(f"Línea {ins.linea}: instrucción {ins.clave} no reconocida.")
            continue
        if ins.clave in CLAVES_SPRINT_3:
            errores.append(
                f"Línea {ins.linea}: la instrucción {ins.clave} todavía no está disponible en esta versión.")
            continue

        if ins.clave in vistas and ins.clave != "ESTACIONAMIENTO":
            errores.append(
                f"Línea {ins.linea}: {ins.clave} ya se declaró en la línea {vistas[ins.clave]}.")
            continue
        vistas.setdefault(ins.clave, ins.linea)

        if ins.clave == "ESTACIONAMIENTO":
            if ins is not primera:
                errores.append(f"Línea {ins.linea}: solo puede haber un ESTACIONAMIENTO por archivo.")
            elif not ins.valores:
                errores.append(f"Línea {ins.linea}: falta el nombre del estacionamiento.")
            else:
                nombre = " ".join(ins.valores)

        elif ins.clave == "FIN_ESTACIONAMIENTO":
            if ins.valores:
                errores.append(f"Línea {ins.linea}: FIN_ESTACIONAMIENTO no lleva valores.")
            cerrado = True

        elif ins.clave == "TARIFA_HORA":
            if len(ins.valores) != 1:
                errores.append(f"Línea {ins.linea}: TARIFA_HORA necesita un solo valor.")
                continue
            valor = _numero(ins.valores[0])
            if valor is None:
                errores.append(
                    f"Línea {ins.linea}: valor {ins.valores[0]} inválido para TARIFA_HORA, se esperaba un número.")
            elif valor <= 0:
                errores.append(f"Línea {ins.linea}: TARIFA_HORA debe ser un número mayor que cero.")
            else:
                tarifa = valor

        elif ins.clave == "TOLERANCIA":
            mensaje = f"Línea {ins.linea}: TOLERANCIA debe ser un número entero de minutos igual o mayor que cero."
            if len(ins.valores) != 1:
                errores.append(f"Línea {ins.linea}: TOLERANCIA necesita un solo valor.")
                continue
            texto = ins.valores[0]
            if texto.isdigit():
                tolerancia = Decimal(texto)
            else:
                errores.append(mensaje)

    if not cerrado and instrucciones:
        errores.append(
            f"Línea {instrucciones[-1].linea}: falta FIN_ESTACIONAMIENTO al final del archivo.")
    if tarifa is None and not any("TARIFA_HORA" in e for e in errores):
        errores.append("Error: el archivo no tiene la instrucción TARIFA_HORA.")

    if errores:
        return None, errores
    return Estacionamiento(nombre, tarifa, int(tolerancia)), []
