"""Modelo interno: cómo guarda el programa la configuración de un archivo .park.

Historias: HU-01 (declarar un estacionamiento) y HU-02 (tarifa por hora).
"""
from dataclasses import dataclass
from decimal import Decimal


@dataclass
class Instruccion:
    """Una línea del archivo, ya separada en clave y valores."""
    clave: str
    valores: list
    linea: int


@dataclass
class Estacionamiento:
    """Configuración de un estacionamiento ya validada."""
    nombre: str
    tarifa_hora: Decimal
    tolerancia: int = 0
