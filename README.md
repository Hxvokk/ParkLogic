# ParkLogic

Metalenguaje de dominio específico para definir reglas de cobro de estacionamientos mediante archivos `.park`. Un programa de consola en Python lee el archivo, lo valida y calcula el importe de una estancia.

**Equipo:** Orlando Medina Guzmán, Edgar Gael Reyes Quevedo, Abisaid Guadalupe Angulo Munguia y Eduardo Borquez Navarrete.

**Metodología:** Scrum. **Estado:** Sprint 4, producto final. Lee un archivo `.park`, lo valida y calcula el cobro de una estancia con máximo diario, descuento, tarifa por vehículo y restricciones, y muestra el desglose.

## Contenido

| Carpeta | Contenido |
|---|---|
| `parklogic/` | Código: lector, validador, modelo y cálculo |
| `tests/` | Pruebas unitarias, de integración y casos de prueba |
| `docs/` | Especificación v0.1, casos de prueba, manual de usuario, documentación técnica y guion de la demostración |
| `ejemplos/` | Archivos `.park` válidos e inválidos |
| `scrum/` | Planning, backlog del sprint, tablero, daily, burndown, review y retrospectiva de cada sprint |

## Cómo ejecutar

Requiere Python 3.9 o más reciente. No hay que instalar nada más.

```
python main.py ejemplos/validos/centro_basico.park --minutos 180 --cliente ESTUDIANTE
```

Resultado:

```
Estacionamiento: CENTRO
Duración: 180 minutos
Cliente: ESTUDIANTE
Costo base: $60.00
Descuento (20%): $12.00
Total: $48.00
```

| Dato | Qué es |
|---|---|
| `--minutos` | Duración de la estancia, de 0 a 1440 (obligatorio) |
| `--cliente` | Categoría del cliente, por ejemplo `ESTUDIANTE`. Si no se da, es `GENERAL` |
| `--vehiculo` | Categoría del vehículo, por ejemplo `MOTO` (opcional) |

## Pruebas

```
python -m unittest
```

Los casos válidos e inválidos con su resultado esperado están en `docs/casos_de_prueba.md`.

Para usar el programa, consulta `docs/manual_de_usuario.md`. Para entender cómo está hecho, `docs/documentacion_tecnica.md`.
