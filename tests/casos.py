"""Casos de prueba con resultado esperado (Sprint 3).

Cada caso dice qué archivo y datos se usan, el código de salida esperado y las
líneas que debe mostrar el programa. Los usa test_casos.py y también se copian
a docs/casos_de_prueba.md.
"""

# (id, archivo, datos, código de salida, líneas esperadas, qué prueba)
VALIDOS = [
    ("V1", "validos/basico.park", ["--minutos", "120"], 0,
     ["Costo base: $40.00", "Total: $40.00"], "Cobro básico por horas"),
    ("V2", "validos/basico.park", ["--minutos", "10"], 0,
     ["Costo base: $0.00", "Total: $0.00"], "Estancia dentro de la tolerancia"),
    ("V3", "validos/centro_basico.park", ["--minutos", "180", "--cliente", "ESTUDIANTE"], 0,
     ["Costo base: $60.00", "Descuento (20%): $12.00", "Total: $48.00"], "Descuento por categoría de cliente"),
    ("V4", "validos/centro_basico.park", ["--minutos", "600"], 0,
     ["Costo base: $150.00", "Descuento (0%): $0.00", "Total: $150.00"], "Máximo diario sin descuento"),
    ("V5", "validos/centro_basico.park", ["--minutos", "600", "--cliente", "ESTUDIANTE"], 0,
     ["Costo base: $150.00", "Descuento (20%): $30.00", "Total: $120.00"], "El máximo se aplica antes del descuento"),
    ("V6", "validos/completo.park", ["--minutos", "120", "--vehiculo", "MOTO"], 0,
     ["Horario: 07:00 a 21:00", "Vehículo: MOTO", "Total: $20.00"], "Tarifa por tipo de vehículo y horario"),
    ("V7", "validos/completo.park", ["--minutos", "60", "--vehiculo", "CAMION"], 0,
     ["Acceso no autorizado: el vehículo CAMION está restringido."], "Vehículo restringido"),
]

INVALIDOS = [
    ("I1", "invalidos/01_clave_desconocida.park", ["--minutos", "60"], 1,
     ["Línea 3: instrucción TARIFAX no reconocida."], "Instrucción que no existe"),
    ("I2", "invalidos/05_tarifa_negativa.park", ["--minutos", "60"], 1,
     ["Línea 2: TARIFA_HORA debe ser un número mayor que cero."], "Tarifa negativa"),
    ("I3", "invalidos/07_descuento_mayor_a_100.park", ["--minutos", "60"], 1,
     ["Línea 3: el porcentaje de DESCUENTO debe estar entre 0 y 100."], "Porcentaje fuera de rango"),
    ("I4", "invalidos/08_maximo_cero.park", ["--minutos", "60"], 1,
     ["Línea 3: MAXIMO_DIARIO debe ser un número mayor que cero."], "Máximo igual a cero"),
    ("I5", "invalidos/09_hora_invalida.park", ["--minutos", "60"], 1,
     ["Línea 3: hora 25:00 inválida para HORARIO, usa el formato HH:MM entre 00:00 y 23:59."], "Hora fuera de rango"),
    ("I6", "invalidos/10_tarifa_vehiculo_negativa.park", ["--minutos", "60"], 1,
     ["Línea 3: la tarifa de TARIFA_VEHICULO debe ser un número mayor que cero."], "Tarifa de vehículo negativa"),
    ("I7", "invalidos/11_categoria_minuscula.park", ["--minutos", "60"], 1,
     ["Línea 3: categoría estudiante inválida para DESCUENTO, usa mayúsculas, números o guion bajo."],
     "Categoría en minúsculas"),
    ("I8", "invalidos/12_descuento_repetido.park", ["--minutos", "60"], 1,
     ["Línea 4: DESCUENTO para ESTUDIANTE ya se declaró en la línea 3."], "Categoría repetida"),
    ("I9", "validos/completo.park", ["--minutos", "60", "--vehiculo", "BICI"], 1,
     ["Vehículo BICI no reconocido. Categorías configuradas: AUTO, MOTO."], "Tipo de vehículo no reconocido"),
    ("I10", "validos/basico.park", ["--minutos", "1500"], 1,
     ["Duración inválida: debe estar entre 0 y 1440 minutos."], "Duración fuera de rango"),
]

CASOS = VALIDOS + INVALIDOS
