# Ejemplos .park

Archivos de ejemplo. Los inválidos incumplen la gramática o las reglas de validación. Todos los válidos se pueden ejecutar con la versión beta.

| Archivo | Descripción y resultado esperado |
|---|---|
| `validos/centro_basico.park` | Ejemplo base: tolerancia, máximo y descuento de estudiante |
| `validos/basico.park` | Tarifa 20 y tolerancia 15 |
| `validos/sin_tolerancia.park` | Tarifa 12.5 sin tolerancia |
| `validos/completo.park` | Usa todas las instrucciones, con un comentario |
| `invalidos/01_clave_desconocida.park` | Usa TARIFAX, una instrucción que no existe |
| `invalidos/03_sin_fin.park` | Falta cerrar con FIN_ESTACIONAMIENTO |
| `invalidos/04_valor_no_numerico.park` | La tarifa está escrita con letras en vez de número |
| `invalidos/05_tarifa_negativa.park` | TARIFA_HORA con un valor negativo |
| `invalidos/06_tolerancia_decimal.park` | TOLERANCIA con un valor decimal |
| `invalidos/07_descuento_mayor_a_100.park` | DESCUENTO con un porcentaje de 120 |
| `invalidos/08_maximo_cero.park` | MAXIMO_DIARIO igual a cero |
| `invalidos/09_hora_invalida.park` | HORARIO con la hora 25:00 |
| `invalidos/10_tarifa_vehiculo_negativa.park` | TARIFA_VEHICULO con una tarifa negativa |
| `invalidos/11_categoria_minuscula.park` | Categoría escrita en minúsculas |
| `invalidos/12_descuento_repetido.park` | La misma categoría de DESCUENTO dos veces |
