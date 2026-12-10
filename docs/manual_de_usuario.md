# Manual de usuario de ParkLogic

ParkLogic permite definir las reglas de cobro de un estacionamiento en un archivo de texto con extensión `.park` y calcular lo que debe pagar una persona según cuánto tiempo estuvo. Para cambiar las reglas solo se edita el archivo, no hace falta saber programar.

## 1. Qué se necesita

- Python 3.9 o más reciente. Se comprueba con `python3 --version` (en Windows, `python --version`).
- La carpeta del proyecto `ParkLogic`. No hay que instalar nada más.
- Un editor de texto, por ejemplo VS Code o el Bloc de notas.

## 2. Cómo escribir un archivo .park

Es un archivo de texto con una instrucción por línea. Empieza con `ESTACIONAMIENTO` y un nombre, y termina con `FIN_ESTACIONAMIENTO`. Lo que va en medio puede ir en cualquier orden.

```text
ESTACIONAMIENTO CENTRO
TARIFA_HORA 20
TOLERANCIA 15
DESCUENTO ESTUDIANTE 20
MAXIMO_DIARIO 150
FIN_ESTACIONAMIENTO
```

Reglas generales:

- Las palabras clave van en mayúsculas: `tarifa_hora 20` no es válido.
- Los valores se separan con espacios. Los números llevan solo dígitos y un punto decimal (`20` o `12.5`), sin `$` ni comas.
- Las categorías (de clientes o de vehículos) van en mayúsculas, sin acentos, y pueden llevar números y guion bajo: `ESTUDIANTE`, `ADULTO_MAYOR`.
- Lo que está después de `#` es un comentario y se ignora. Las líneas vacías también.
- Solo puede haber un estacionamiento por archivo y nada después de `FIN_ESTACIONAMIENTO`.

## 3. Las instrucciones

| Instrucción | Para qué sirve | Sintaxis y ejemplo | Obligatoria |
|---|---|---|---|
| `ESTACIONAMIENTO` | Le pone nombre al estacionamiento | `ESTACIONAMIENTO CENTRO` | Sí |
| `TARIFA_HORA` | Precio por cada hora o fracción. Debe ser mayor que 0 | `TARIFA_HORA 20` | Sí |
| `TOLERANCIA` | Minutos que no se cobran. Entero, 0 o más. Si no se escribe, vale 0 | `TOLERANCIA 15` | No |
| `MAXIMO_DIARIO` | Tope del cobro. Debe ser mayor que 0 | `MAXIMO_DIARIO 150` | No |
| `DESCUENTO` | Porcentaje de descuento (0 a 100) para una categoría de cliente. Una vez por categoría | `DESCUENTO ESTUDIANTE 20` | No |
| `HORARIO` | Hora de inicio y de fin de operación, en formato HH:MM (24 horas). Solo se muestra, no cambia el cobro | `HORARIO 07:00 21:00` | No |
| `TARIFA_VEHICULO` | Tarifa por hora propia de un tipo de vehículo. Una vez por categoría | `TARIFA_VEHICULO MOTO 10` | No |
| `RESTRINGIR` | Impide el acceso a un tipo de vehículo. Una vez por categoría | `RESTRINGIR CAMION` | No |
| `FIN_ESTACIONAMIENTO` | Cierra el archivo | `FIN_ESTACIONAMIENTO` | Sí |

## 4. Cómo ejecutar el programa

Desde la carpeta del proyecto, en la terminal:

```text
python3 main.py ejemplos/validos/centro_basico.park --minutos 180 --cliente ESTUDIANTE
```

| Dato | Qué es | Obligatorio |
|---|---|---|
| `archivo` | La ruta del archivo `.park` | Sí |
| `--minutos` | Cuánto tiempo estuvo, en minutos. Entero de 0 a 1440 | Sí |
| `--cliente` | Categoría del cliente, por ejemplo `ESTUDIANTE`. Si no se escribe, se usa `GENERAL` | No |
| `--vehiculo` | Categoría del vehículo, por ejemplo `MOTO` | No |

## 5. Cómo leer el resultado

```text
Estacionamiento: CENTRO
Duración: 180 minutos
Cliente: ESTUDIANTE
Costo base: $60.00
Descuento (20%): $12.00
Total: $48.00
```

| Línea | Significa |
|---|---|
| Estacionamiento | El nombre que se declaró en el archivo |
| Horario | Solo aparece si el archivo tiene `HORARIO` |
| Duración y Cliente | Los datos que se dieron al ejecutar |
| Vehículo | Solo aparece si se usó `--vehiculo` |
| Costo base | Lo que cuesta la estancia, ya con tolerancia y máximo diario |
| Descuento | El porcentaje que le corresponde al cliente y cuánto dinero es. Si no tiene, muestra 0% |
| Total | Lo que debe pagar: costo base menos descuento |

Si el vehículo está restringido, el programa solo muestra `Acceso no autorizado: el vehículo CAMION está restringido.` y no calcula nada.

## 6. Cómo se calcula el cobro

1. Si el vehículo está en `RESTRINGIR`, se niega el acceso.
2. Se toma la tarifa de `TARIFA_VEHICULO` si el vehículo la tiene. Si no, se usa `TARIFA_HORA`.
3. Si los minutos son menores o iguales a la tolerancia, todo es $0.
4. Cada hora iniciada cuenta como hora completa y se cobra desde el minuto 0. Con tarifa 20, 90 minutos son 2 horas y cuestan $40.
5. Si hay `MAXIMO_DIARIO`, el costo base no puede ser mayor que ese tope.
6. Se calcula el descuento y se resta para obtener el total.

Ejemplo: tarifa 20, máximo 150, descuento de estudiante 20% y 600 minutos. Son 10 horas, o sea $200, que baja a $150 por el máximo. El descuento es $30 y el total es $120.

## 7. Errores comunes y cómo corregirlos

Si algo está mal, el programa muestra todos los errores que encuentra, con el número de línea, y no calcula nada. Las instrucciones aparecen en el mensaje tal como se escriben en el archivo.

| Mensaje | Cómo corregirlo |
|---|---|
| `Línea N: instrucción X no reconocida.` | Revisa cómo escribiste la palabra clave. Debe ser una de la tabla de la sección 3, en mayúsculas |
| `Línea N: el archivo debe comenzar con ESTACIONAMIENTO.` | La primera instrucción del archivo debe ser `ESTACIONAMIENTO` con su nombre |
| `Línea N: falta el nombre del estacionamiento.` | Escribe un nombre después de `ESTACIONAMIENTO` |
| `Línea N: falta FIN_ESTACIONAMIENTO al final del archivo.` | Agrega `FIN_ESTACIONAMIENTO` como última línea |
| `Línea N: no puede haber instrucciones después de FIN_ESTACIONAMIENTO.` | Mueve esa línea arriba de `FIN_ESTACIONAMIENTO` o bórrala |
| `Línea N: X ya se declaró en la línea M.` | Esa instrucción solo se puede escribir una vez. Quita la repetida |
| `Línea N: DESCUENTO para X ya se declaró en la línea M.` | Cada categoría tiene un solo valor. Deja una sola línea para esa categoría |
| `Error: el archivo no tiene la instrucción TARIFA_HORA.` | Agrega `TARIFA_HORA` con un número mayor que 0 |
| `Línea N: TARIFA_HORA debe ser un número mayor que cero.` | La tarifa no puede ser 0 ni negativa |
| `Línea N: valor abc inválido para TARIFA_HORA, se esperaba un número.` | Escribe solo dígitos y un punto decimal, sin `$` ni comas |
| `Línea N: TOLERANCIA debe ser un número entero de minutos igual o mayor que cero.` | Usa un entero, por ejemplo `15`. No uses decimales ni negativos |
| `Línea N: MAXIMO_DIARIO debe ser un número mayor que cero.` | El máximo debe ser mayor que 0 |
| `Línea N: el porcentaje de DESCUENTO debe estar entre 0 y 100.` | Usa un valor de 0 a 100, sin el símbolo % |
| `Línea N: hora X inválida para HORARIO, usa el formato HH:MM entre 00:00 y 23:59.` | Escribe las horas con dos dígitos, por ejemplo `07:00` |
| `Línea N: la tarifa de TARIFA_VEHICULO debe ser un número mayor que cero.` | La tarifa del vehículo debe ser mayor que 0 |
| `Línea N: categoría X inválida para DESCUENTO, usa mayúsculas, números o guion bajo.` | Escribe la categoría en mayúsculas y sin acentos, por ejemplo `ESTUDIANTE` |
| `Línea N: X necesita ...` | A la instrucción le faltan valores o le sobran. Compara con la sintaxis de la sección 3 |
| `Duración inválida: debe estar entre 0 y 1440 minutos.` | En `--minutos` escribe un número entero entre 0 y 1440 |
| `Cliente X inválido: la categoría va en mayúsculas, números o guion bajo.` | Escribe `--cliente` en mayúsculas, por ejemplo `ESTUDIANTE` |
| `Vehículo X no reconocido. Categorías configuradas: AUTO, MOTO.` | Usa una categoría de las que aparecen en el mensaje, o agrega su `TARIFA_VEHICULO` al archivo |
| `Error: no se encontró el archivo RUTA` | Revisa la ruta y que estés en la carpeta del proyecto |
| `Error: no se pudo leer el archivo RUTA` | Guarda el archivo como texto UTF-8 |

## 8. Ejemplo completo

Para una universidad con descuento a estudiantes y profesores, tarifa especial para motos y sin acceso para camiones, se crea `universidad.park`:

```text
# Estacionamiento de la universidad
ESTACIONAMIENTO UNIVERSIDAD
TARIFA_HORA 20
TOLERANCIA 10
MAXIMO_DIARIO 150
DESCUENTO ESTUDIANTE 20
DESCUENTO PROFESOR 10
HORARIO 07:00 21:00
TARIFA_VEHICULO MOTO 10
RESTRINGIR CAMION
FIN_ESTACIONAMIENTO
```

Después se ejecuta con los datos de cada persona, por ejemplo una moto de un estudiante que estuvo 2 horas:

```text
python3 main.py universidad.park --minutos 120 --cliente ESTUDIANTE --vehiculo MOTO
```

Con el archivo `ejemplos/validos/completo.park`, que tiene estas mismas reglas y además una tarifa para AUTO, el resultado es costo base $20.00, descuento (20%) $4.00 y total $16.00.
