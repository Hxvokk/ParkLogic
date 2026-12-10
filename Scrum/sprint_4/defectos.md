# Defectos del Sprint 4

Defectos encontrados al probar casos límite de la beta. Cada uno quedó con su prueba, que falla sin la corrección y pasa con ella.

| ID | Qué pasaba | Cómo se corrigió | Prueba | Estado |
|---|---|---|---|---|
| D-01 | Un archivo guardado con BOM (lo hace el Bloc de notas de Windows) fallaba con "instrucción ESTACIONAMIENTO no reconocida", aunque estaba bien escrito | El lector abre el archivo con `utf-8-sig`, que ignora la marca BOM | `test_archivo_con_bom_de_windows` | Corregido |
| D-02 | `--minutos 1_0`, `--minutos +60` y números escritos con dígitos de otros idiomas (por ejemplo arábigos) se aceptaban, también en `TARIFA_HORA`. La gramática solo permite dígitos del 0 al 9 | La duración y los números se validan solo con dígitos del 0 al 9 | `test_duracion_solo_acepta_digitos_normales` y `test_numeros_con_digitos_de_otros_idiomas` | Corregido |

Después de las correcciones se corrieron las 93 pruebas y todas pasan, incluidos los 17 casos válidos e inválidos con su resultado esperado.

Si la validación con usuarios del Sprint 3 (`scrum/sprint_3/validacion_usuarios.md`) o la revisión del docente muestran otro defecto, se agrega a esta tabla con su prueba.
