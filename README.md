# ParkLogic

Metalenguaje de dominio específico para definir reglas de cobro de estacionamientos mediante archivos `.park`. Un programa de consola en Python lee el archivo, lo valida y calcula el importe de una estancia.

**Equipo:** Orlando Medina Guzmán, Edgar Gael Reyes Quevedo, Abisaid Guadalupe Angulo Munguia y Eduardo Borquez Navarrete.

**Metodología:** Scrum. **Estado:** Sprint 2, prototipo funcional. Lee un archivo `.park`, lo valida y calcula el costo base de una estancia. Las instrucciones `MAXIMO_DIARIO`, `DESCUENTO`, `HORARIO`, `TARIFA_VEHICULO` y `RESTRINGIR` se agregan en el Sprint 3.

## Contenido

| Carpeta | Contenido |
|---|---|
| `parklogic/` | Código: lector, validador, modelo y cálculo |
| `tests/` | Pruebas unitarias y de integración |
| `docs/` | Especificación v0.1: investigación, sintaxis concreta, sintaxis abstracta y semántica |
| `ejemplos/` | Archivos `.park` válidos e inválidos |
| `scrum/` | Planning, backlog del sprint, tablero, daily, burndown, review y retrospectiva de cada sprint |

## Cómo ejecutar

Requiere Python 3.9 o más reciente. No hay que instalar nada más.

```
python main.py ejemplos/validos/basico.park --minutos 90
```

`--minutos` es la duración de la estancia, de 0 a 1440.

## Pruebas

```
python -m unittest
```
