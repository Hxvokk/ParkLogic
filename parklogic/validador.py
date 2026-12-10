"""Validador de instrucciones y valores.

Historias: TECH-02 (validar sintaxis y valores), HU-06 (mensajes de error) y,
desde el Sprint 3, HU-07, HU-08, HU-09, HU-11 y HU-12 (instrucciones nuevas).
Devuelve el Estacionamiento y la lista de errores. Junta todos los errores
que encuentre, no se detiene en el primero.
"""
import re
from decimal import Decimal

from parklogic.modelo import Estacionamiento

CLAVES = {"ESTACIONAMIENTO", "TARIFA_HORA", "TOLERANCIA", "MAXIMO_DIARIO", "DESCUENTO",
          "HORARIO", "TARIFA_VEHICULO", "RESTRINGIR", "FIN_ESTACIONAMIENTO"}
# Estas se pueden repetir, pero solo una vez por categoría.
POR_CATEGORIA = {"DESCUENTO", "TARIFA_VEHICULO", "RESTRINGIR"}
CATEGORIA = re.compile(r"[A-Z0-9][A-Z0-9_]*")
HORA = re.compile(r"([01]\d|2[0-3]):[0-5]\d")


def _numero(texto):
    """Convierte a Decimal un número escrito con dígitos y un punto decimal opcional."""
    if not re.fullmatch(r"-?[0-9]+(\.[0-9]+)?", texto):
        return None
    return Decimal(texto)


def _categoria_valida(categoria, clave, linea, errores):
    """Revisa que la categoría tenga mayúsculas, números o guion bajo."""
    if CATEGORIA.fullmatch(categoria):
        return True
    errores.append(
        f"Línea {linea}: categoría {categoria} inválida para {clave}, usa mayúsculas, números o guion bajo.")
    return False


def _repetida(categoria, vistas, clave, linea, errores):
    """Avisa si la categoría ya se declaró para esa instrucción."""
    if categoria in vistas:
        errores.append(
            f"Línea {linea}: {clave} para {categoria} ya se declaró en la línea {vistas[categoria][1]}.")
        return True
    return False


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
    maximo = None
    horario = None
    descuentos = {}
    tarifas_vehiculo = {}
    restricciones = {}
    vistas = {}
    cerrado = False

    for ins in instrucciones:
        if cerrado:
            errores.append(
                f"Línea {ins.linea}: no puede haber instrucciones después de FIN_ESTACIONAMIENTO.")
            continue

        if ins.clave not in CLAVES:
            errores.append(f"Línea {ins.linea}: instrucción {ins.clave} no reconocida.")
            continue

        if ins.clave in vistas and ins.clave != "ESTACIONAMIENTO" and ins.clave not in POR_CATEGORIA:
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

        elif ins.clave == "MAXIMO_DIARIO":
            if len(ins.valores) != 1:
                errores.append(f"Línea {ins.linea}: MAXIMO_DIARIO necesita un solo valor.")
                continue
            valor = _numero(ins.valores[0])
            if valor is None:
                errores.append(
                    f"Línea {ins.linea}: valor {ins.valores[0]} inválido para MAXIMO_DIARIO, se esperaba un número.")
            elif valor <= 0:
                errores.append(f"Línea {ins.linea}: MAXIMO_DIARIO debe ser un número mayor que cero.")
            else:
                maximo = valor

        elif ins.clave == "DESCUENTO":
            if len(ins.valores) != 2:
                errores.append(f"Línea {ins.linea}: DESCUENTO necesita una categoría y un porcentaje.")
                continue
            categoria, texto = ins.valores
            if not _categoria_valida(categoria, "DESCUENTO", ins.linea, errores):
                continue
            if _repetida(categoria, descuentos, "DESCUENTO", ins.linea, errores):
                continue
            valor = _numero(texto)
            if valor is None:
                errores.append(
                    f"Línea {ins.linea}: valor {texto} inválido para DESCUENTO, se esperaba un porcentaje.")
            elif valor < 0 or valor > 100:
                errores.append(f"Línea {ins.linea}: el porcentaje de DESCUENTO debe estar entre 0 y 100.")
            else:
                descuentos[categoria] = (valor, ins.linea)

        elif ins.clave == "HORARIO":
            if len(ins.valores) != 2:
                errores.append(f"Línea {ins.linea}: HORARIO necesita hora de inicio y hora de fin.")
                continue
            malas = [h for h in ins.valores if not HORA.fullmatch(h)]
            for hora in malas:
                errores.append(
                    f"Línea {ins.linea}: hora {hora} inválida para HORARIO, usa el formato HH:MM entre 00:00 y 23:59.")
            if not malas:
                horario = tuple(ins.valores)

        elif ins.clave == "TARIFA_VEHICULO":
            if len(ins.valores) != 2:
                errores.append(f"Línea {ins.linea}: TARIFA_VEHICULO necesita una categoría y una tarifa.")
                continue
            categoria, texto = ins.valores
            if not _categoria_valida(categoria, "TARIFA_VEHICULO", ins.linea, errores):
                continue
            if _repetida(categoria, tarifas_vehiculo, "TARIFA_VEHICULO", ins.linea, errores):
                continue
            valor = _numero(texto)
            if valor is None:
                errores.append(
                    f"Línea {ins.linea}: valor {texto} inválido para TARIFA_VEHICULO, se esperaba un número.")
            elif valor <= 0:
                errores.append(f"Línea {ins.linea}: la tarifa de TARIFA_VEHICULO debe ser un número mayor que cero.")
            else:
                tarifas_vehiculo[categoria] = (valor, ins.linea)

        elif ins.clave == "RESTRINGIR":
            if len(ins.valores) != 1:
                errores.append(f"Línea {ins.linea}: RESTRINGIR necesita una categoría de vehículo.")
                continue
            categoria = ins.valores[0]
            if not _categoria_valida(categoria, "RESTRINGIR", ins.linea, errores):
                continue
            if not _repetida(categoria, restricciones, "RESTRINGIR", ins.linea, errores):
                restricciones[categoria] = (None, ins.linea)

    if not cerrado and instrucciones:
        errores.append(
            f"Línea {instrucciones[-1].linea}: falta FIN_ESTACIONAMIENTO al final del archivo.")
    if tarifa is None and not any("TARIFA_HORA" in e for e in errores):
        errores.append("Error: el archivo no tiene la instrucción TARIFA_HORA.")

    if errores:
        return None, errores
    return Estacionamiento(
        nombre, tarifa, int(tolerancia),
        maximo_diario=maximo,
        descuentos={c: v for c, (v, _) in descuentos.items()},
        horario=horario,
        tarifas_vehiculo={c: v for c, (v, _) in tarifas_vehiculo.items()},
        restricciones=set(restricciones),
    ), []


def validar_consulta(estacionamiento, cliente, vehiculo):
    """Valida --cliente y --vehiculo contra el estacionamiento. Devuelve la lista de errores."""
    errores = []
    if not CATEGORIA.fullmatch(cliente):
        errores.append(
            f"Cliente {cliente} inválido: la categoría va en mayúsculas, números o guion bajo.")
    if vehiculo is not None:
        if not CATEGORIA.fullmatch(vehiculo):
            errores.append(
                f"Vehículo {vehiculo} inválido: la categoría va en mayúsculas, números o guion bajo.")
        elif (estacionamiento.tarifas_vehiculo
              and vehiculo not in estacionamiento.tarifas_vehiculo
              and vehiculo not in estacionamiento.restricciones):
            conocidas = ", ".join(sorted(estacionamiento.tarifas_vehiculo))
            errores.append(f"Vehículo {vehiculo} no reconocido. Categorías configuradas: {conocidas}.")
    return errores
