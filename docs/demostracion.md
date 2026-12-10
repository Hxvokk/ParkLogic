# Guion de la demostración

Duración total: 13 minutos, dentro del rango de 10 a 15. Todos los comandos se corren desde la carpeta del proyecto. En Mac o Linux se usa `python3`, y en Windows puede ser `python`.

| Min. | Quién | Tema | Qué se muestra |
|---|---|---|---|
| 0 a 2 | Edgar | Proyecto y proceso Scrum | Qué es ParkLogic, los cuatro sprints, el tablero y el burndown |
| 2 a 5 | Eduardo | El lenguaje y los casos válidos | Archivo `centro_basico.park` y sus resultados |
| 5 a 8 | Abisaid | El cálculo | Tolerancia, máximo diario y orden de cálculo |
| 8 a 11 | Orlando | Lector, vehículos y errores | Vehículos, acceso restringido y casos inválidos |
| 11 a 12 | Eduardo | Pruebas automáticas | 93 pruebas con `unittest` |
| 12 a 13 | Edgar | Cierre | Retrospectiva, commits por integrante y qué aprendimos |

## Parte 1: Edgar (0 a 2 min)

- Explica el problema: las reglas de cobro de un estacionamiento cambian y no queremos editar código cada vez.
- Muestra el tablero de GitHub Projects con las tarjetas en Hecho y el burndown de cada sprint.
- Resume los sprints: 1 especificación, 2 prototipo, 3 beta, 4 producto final.

## Parte 2: Eduardo (2 a 5 min)

Abre `ejemplos/validos/centro_basico.park` y explica cada línea. Luego corre:

```text
python3 main.py ejemplos/validos/centro_basico.park --minutos 180 --cliente ESTUDIANTE
python3 main.py ejemplos/validos/centro_basico.park --minutos 180
```

El primero da base $60.00, descuento $12.00 y total $48.00. El segundo da total $60.00 porque el cliente general no tiene descuento. Cambia el porcentaje en el archivo y vuelve a correrlo para mostrar que no se toca el código.

## Parte 3: Abisaid (5 a 8 min)

```text
python3 main.py ejemplos/validos/basico.park --minutos 10
python3 main.py ejemplos/validos/basico.park --minutos 90
python3 main.py ejemplos/validos/centro_basico.park --minutos 600
python3 main.py ejemplos/validos/centro_basico.park --minutos 600 --cliente ESTUDIANTE
```

Con 10 minutos da $0.00 por la tolerancia. Con 90 minutos son 2 horas y cuestan $40.00. Con 600 minutos serían $200, pero el máximo diario lo deja en $150.00. Con descuento de estudiante da $120.00 porque primero se aplica el máximo y después el descuento.

## Parte 4: Orlando (8 a 11 min)

```text
python3 main.py ejemplos/validos/completo.park --minutos 120 --vehiculo MOTO
python3 main.py ejemplos/validos/completo.park --minutos 60 --vehiculo CAMION
python3 main.py ejemplos/invalidos/07_descuento_mayor_a_100.park --minutos 60
python3 main.py ejemplos/invalidos/09_hora_invalida.park --minutos 60
python3 main.py ejemplos/validos/basico.park --minutos 1500
python3 main.py ejemplos/no_existe.park --minutos 60
```

La moto usa su tarifa de $10 y el total es $20.00. El camión muestra Acceso no autorizado. Los demás son casos inválidos: cada uno muestra un mensaje claro con la línea y el programa no se cae.

## Parte 5: Eduardo (11 a 12 min)

```text
python3 -m unittest
```

Debe decir `Ran 93 tests` y `OK`. Explica que hay pruebas unitarias por módulo, pruebas de integración del programa completo y los 17 casos de `docs/casos_de_prueba.md`.

## Parte 6: Edgar (12 a 13 min)

Muestra los commits de cada integrante con `git shortlog -sn` y la carpeta `scrum/` con los registros de los cuatro sprints. Cierra con lo que aprendió el equipo (retrospectiva final).

## Si algo sale mal

- Si un comando falla, revisa que estés en la carpeta del proyecto y que uses `python3`.
- Si hay poco tiempo, se omite la parte de cambiar el archivo en vivo y se mantienen los casos inválidos.
