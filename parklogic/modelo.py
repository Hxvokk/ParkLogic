"""Modelo interno: cómo guarda el programa la configuración de un archivo .park.

Historias: HU-01 (declarar un estacionamiento), HU-02 (tarifa por hora) y, desde
el Sprint 3, HU-07 a HU-12 (máximo, descuentos, horario, vehículos, desglose).
"""
from dataclasses import dataclass, field
from decimal import Decimal
from typing import Optional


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
    maximo_diario: Optional[Decimal] = None
    descuentos: dict = field(default_factory=dict)         # categoría -> porcentaje
    horario: Optional[tuple] = None                        # ("07:00", "21:00")
    tarifas_vehiculo: dict = field(default_factory=dict)   # categoría -> tarifa por hora
    restricciones: set = field(default_factory=set)        # categorías no permitidas


@dataclass
class Consulta:
    """Lo que la persona da al ejecutar: duración, cliente y vehículo."""
    minutos: int
    cliente: str = "GENERAL"
    vehiculo: Optional[str] = None


@dataclass
class Cobro:
    """Resultado del cálculo, con el desglose completo."""
    autorizado: bool = True
    tarifa: Decimal = Decimal("0.00")
    costo_base: Decimal = Decimal("0.00")
    porcentaje: Decimal = Decimal("0")
    descuento: Decimal = Decimal("0.00")
    total: Decimal = Decimal("0.00")
