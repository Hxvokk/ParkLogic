# Casos de prueba

Casos válidos e inválidos con su resultado esperado. Se ejecutan automáticamente con `python -m unittest` (archivo `tests/test_casos.py`). Los válidos terminan con código 0 y los inválidos con código 1, sin traza de excepción.

## Casos válidos

| ID | Comando | Qué prueba | Resultado esperado |
|---|---|---|---|
| V1 | `main.py ejemplos/validos/basico.park --minutos 120` | Cobro básico por horas | Costo base: $40.00 \| Total: $40.00 |
| V2 | `main.py ejemplos/validos/basico.park --minutos 10` | Estancia dentro de la tolerancia | Costo base: $0.00 \| Total: $0.00 |
| V3 | `main.py ejemplos/validos/centro_basico.park --minutos 180 --cliente ESTUDIANTE` | Descuento por categoría de cliente | Costo base: $60.00 \| Descuento (20%): $12.00 \| Total: $48.00 |
| V4 | `main.py ejemplos/validos/centro_basico.park --minutos 600` | Máximo diario sin descuento | Costo base: $150.00 \| Descuento (0%): $0.00 \| Total: $150.00 |
| V5 | `main.py ejemplos/validos/centro_basico.park --minutos 600 --cliente ESTUDIANTE` | El máximo se aplica antes del descuento | Costo base: $150.00 \| Descuento (20%): $30.00 \| Total: $120.00 |
| V6 | `main.py ejemplos/validos/completo.park --minutos 120 --vehiculo MOTO` | Tarifa por tipo de vehículo y horario | Horario: 07:00 a 21:00 \| Vehículo: MOTO \| Total: $20.00 |
| V7 | `main.py ejemplos/validos/completo.park --minutos 60 --vehiculo CAMION` | Vehículo restringido | Acceso no autorizado: el vehículo CAMION está restringido. |

## Casos inválidos

| ID | Comando | Qué prueba | Mensaje esperado |
|---|---|---|---|
| I1 | `main.py ejemplos/invalidos/01_clave_desconocida.park --minutos 60` | Instrucción que no existe | Línea 3: instrucción TARIFAX no reconocida. |
| I2 | `main.py ejemplos/invalidos/05_tarifa_negativa.park --minutos 60` | Tarifa negativa | Línea 2: TARIFA_HORA debe ser un número mayor que cero. |
| I3 | `main.py ejemplos/invalidos/07_descuento_mayor_a_100.park --minutos 60` | Porcentaje fuera de rango | Línea 3: el porcentaje de DESCUENTO debe estar entre 0 y 100. |
| I4 | `main.py ejemplos/invalidos/08_maximo_cero.park --minutos 60` | Máximo igual a cero | Línea 3: MAXIMO_DIARIO debe ser un número mayor que cero. |
| I5 | `main.py ejemplos/invalidos/09_hora_invalida.park --minutos 60` | Hora fuera de rango | Línea 3: hora 25:00 inválida para HORARIO, usa el formato HH:MM entre 00:00 y 23:59. |
| I6 | `main.py ejemplos/invalidos/10_tarifa_vehiculo_negativa.park --minutos 60` | Tarifa de vehículo negativa | Línea 3: la tarifa de TARIFA_VEHICULO debe ser un número mayor que cero. |
| I7 | `main.py ejemplos/invalidos/11_categoria_minuscula.park --minutos 60` | Categoría en minúsculas | Línea 3: categoría estudiante inválida para DESCUENTO, usa mayúsculas, números o guion bajo. |
| I8 | `main.py ejemplos/invalidos/12_descuento_repetido.park --minutos 60` | Categoría repetida | Línea 4: DESCUENTO para ESTUDIANTE ya se declaró en la línea 3. |
| I9 | `main.py ejemplos/validos/completo.park --minutos 60 --vehiculo BICI` | Tipo de vehículo no reconocido | Vehículo BICI no reconocido. Categorías configuradas: AUTO, MOTO. |
| I10 | `main.py ejemplos/validos/basico.park --minutos 1500` | Duración fuera de rango | Duración inválida: debe estar entre 0 y 1440 minutos. |
