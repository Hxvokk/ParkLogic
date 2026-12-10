# Documentación técnica de ParkLogic

Este documento explica cómo está hecho ParkLogic: la gramática del lenguaje, su semántica (qué significa cada instrucción y cómo se calcula el cobro) y la arquitectura del programa en Python.

## 1. Gramática

La gramática final está en EBNF (ISO/IEC 14977) y solo describe cómo se escribe cada línea. Que un valor sea mayor que cero o que una instrucción no se repita lo revisa el validador. Respecto a la v0.1 no cambió su estructura: las pruebas y los casos no mostraron errores de diseño. Solo se aclaró que los dígitos son únicamente del 0 al 9 y que el programa ignora la marca BOM que algunos editores de Windows agregan al inicio del archivo.

```ebnf
(* Archivo .park de ParkLogic, versión 1.0 *)

archivo           = { linea_vacia }, encabezado, { instruccion | linea_vacia }, cierre,
                    { linea_vacia } ;

encabezado        = [ espacio ], "ESTACIONAMIENTO", espacio, nombre, fin_linea ;
cierre            = [ espacio ], "FIN_ESTACIONAMIENTO", fin_linea ;

instruccion       = [ espacio ],
                    ( tarifa | tolerancia | maximo | descuento | horario
                    | tarifa_vehiculo | restriccion ),
                    fin_linea ;

tarifa          = "TARIFA_HORA", espacio, numero ;
tolerancia      = "TOLERANCIA", espacio, entero ;
maximo          = "MAXIMO_DIARIO", espacio, numero ;
descuento       = "DESCUENTO", espacio, categoria, espacio, numero ;
horario         = "HORARIO", espacio, hora, espacio, hora ;
tarifa_vehiculo = "TARIFA_VEHICULO", espacio, categoria, espacio, numero ;
restriccion     = "RESTRINGIR", espacio, categoria ;

nombre          = palabra, { espacio, palabra } ;
palabra         = caracter_nombre, { caracter_nombre } ;
caracter_nombre = letra | digito | "_" | "-" ;
categoria       = ( letra_mayuscula | digito ), { letra_mayuscula | digito | "_" } ;
hora            = digito, digito, ":", digito, digito ;
numero          = [ "-" ], digito, { digito }, [ ".", digito, { digito } ] ;
entero          = [ "-" ], digito, { digito } ;

fin_linea         = [ espacio ], [ comentario ], salto_de_linea ;
linea_vacia       = [ espacio ], [ comentario ], salto_de_linea ;
comentario        = "#", { cualquier_caracter_menos_salto } ;
espacio           = ( " " | tabulador ), { " " | tabulador } ;

letra_mayuscula = "A" | "B" | ... | "Z" ;      (* sin Ñ ni acentos en las categorías *)
letra           = letra_mayuscula | "a" | ... | "z" ;
digito          = "0" | "1" | ... | "9" ;
```

### Ejemplos de la gramática

| Línea | ¿Cumple la gramática? | ¿La acepta el validador? | Por qué |
|---|---|---|---|
| `TARIFA_HORA 20` | Sí | Sí | Es una tarifa con un número |
| `DESCUENTO ESTUDIANTE 20` | Sí | Sí | Categoría en mayúsculas y porcentaje |
| `HORARIO 07:00 21:00` | Sí | Sí | Dos horas con formato HH:MM |
| `TARIFA_HORA -5` | Sí | No | Es un número, pero la tarifa debe ser mayor que 0 |
| `DESCUENTO ESTUDIANTE 120` | Sí | No | Es un número, pero el porcentaje debe estar entre 0 y 100 |
| `HORARIO 25:00 21:00` | Sí | No | Tiene el formato, pero la hora no existe |
| `tarifa_hora 20` | No | No | La palabra clave va en mayúsculas |
| `DESCUENTO estudiante 20` | No | No | La categoría va en mayúsculas |
| `TARIFA_HORA $20` | No | No | Los números no llevan $ |

## 2. Semántica

### Qué significa cada instrucción

| Instrucción | Significado | Efecto en el cálculo |
|---|---|---|
| `ESTACIONAMIENTO` nombre | Le pone nombre a la configuración | Solo se muestra en el resultado |
| `TARIFA_HORA` x | Precio por cada hora o fracción de hora | Es la base del costo |
| `TOLERANCIA` m | Minutos que no se cobran | Si la duración es menor o igual a m, el costo es 0. Si se pasa, se cobra desde el minuto 0 |
| `MAXIMO_DIARIO` x | Tope del cobro | El costo base nunca pasa de x |
| `DESCUENTO` c p | Porcentaje de descuento de la categoría de cliente c | Se aplica al costo base. Sin descuento configurado, p es 0 |
| `HORARIO` a b | Horario de operación | Solo se muestra, no cambia el cobro |
| `TARIFA_VEHICULO` c x | Tarifa por hora del vehículo c | Reemplaza a `TARIFA_HORA` para ese vehículo |
| `RESTRINGIR` c | El vehículo c no puede entrar | El programa muestra Acceso no autorizado y no calcula |

### Orden de cálculo

1. Se validan el archivo y los datos de la consulta. Si hay errores, se muestran y el programa termina.
2. Si el vehículo está en `RESTRINGIR`, se muestra Acceso no autorizado y termina.
3. Se elige la tarifa: la de `TARIFA_VEHICULO` si el vehículo la tiene, si no `TARIFA_HORA`.
4. Si los minutos son menores o iguales a la tolerancia, el costo base, el descuento y el total son $0.
5. Costo base = horas iniciadas × tarifa, con horas = redondeo hacia arriba de minutos / 60.
6. Si hay `MAXIMO_DIARIO`, el costo base es el menor entre el costo base y el máximo.
7. Descuento = costo base × porcentaje / 100. Total = costo base − descuento.

Todos los importes usan `Decimal`, no `float`, y se redondean a dos decimales con la mitad hacia arriba. Con dinero, `float` puede dar errores como 0.1 + 0.2 = 0.30000000000000004.

### Casos con resultado

| Caso | Archivo y datos | Resultado |
|---|---|---|
| Cobro básico | Tarifa 20, 120 minutos | $40.00 |
| Fracción de hora | Tarifa 20, 90 minutos | 2 horas, $40.00 |
| Tolerancia | Tolerancia 15, 10 minutos | $0.00 |
| Se pasa de la tolerancia | Tolerancia 15, 16 minutos | 1 hora, $20.00 |
| Máximo diario | Tarifa 20, máximo 150, 600 minutos | $150.00 |
| Máximo y descuento | Lo anterior con descuento de 20% | Base $150.00, descuento $30.00, total $120.00 |
| Tarifa de vehículo | Moto a $10 por hora, 120 minutos | $20.00 |
| Vehículo restringido | CAMION en `RESTRINGIR` | Acceso no autorizado |

## 3. Arquitectura

El programa está dividido en módulos pequeños. Cada uno hace una sola tarea y recibe lo que produce el anterior:

```text
archivo .park --> lector --> validador --> calculadora --> main (imprime)
                  |            |             |
            Instruccion   Estacionamiento   Cobro
```

| Módulo | Qué hace | Recibe | Entrega |
|---|---|---|---|
| `parklogic/modelo.py` | Define las estructuras de datos | - | `Instruccion`, `Estacionamiento`, `Consulta`, `Cobro` |
| `parklogic/lector.py` | Abre el archivo, quita comentarios y líneas vacías, y separa cada línea en clave y valores | La ruta | Lista de `Instruccion` con su número de línea |
| `parklogic/validador.py` | Revisa la estructura, los valores y las categorías. Junta todos los errores | Lista de `Instruccion` | `Estacionamiento` y lista de errores |
| `parklogic/calculadora.py` | Convierte la duración y calcula el desglose en el orden de la semántica | `Estacionamiento` y `Consulta` | `Cobro` |
| `main.py` | Es el programa de consola. Lee los datos, llama a los módulos y muestra el resultado | Los datos de la línea de comandos | Texto en pantalla y código de salida |

### Decisiones de diseño

- **El lector no valida.** Solo convierte texto en instrucciones. Así cada módulo se prueba por separado.
- **El validador junta todos los errores** en una lista, para que la persona corrija todo de una vez.
- **Los errores son controlados.** El programa nunca muestra una traza de Python. Devuelve 0 si todo salió bien y 1 si hubo errores. El acceso restringido no es un error y devuelve 0.
- **Solo biblioteca estándar de Python:** `argparse`, `decimal`, `dataclasses`, `re` y `unittest`. No hay que instalar nada.
- **Las reglas están en el archivo, no en el código.** Cambiar una tarifa no requiere editar Python.

### Estructura de carpetas

```text
ParkLogic/
  main.py
  parklogic/        modelo.py, lector.py, validador.py, calculadora.py
  tests/            pruebas unitarias, de integración y casos de prueba
  ejemplos/         validos/ e invalidos/
  docs/             especificación, casos, manual y documentación técnica
  scrum/            registros de cada sprint
```

### Pruebas

Se ejecutan con `python3 -m unittest` desde la carpeta del proyecto. Cubren cada módulo por separado y el programa completo. Los casos válidos e inválidos con su resultado esperado están en `docs/casos_de_prueba.md`.
