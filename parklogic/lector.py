"""Lector de archivos .park.

Historias: HU-05 (leer archivo) y TECH-01 (leer y analizar).
El lector convierte cada línea en una Instruccion con su número de línea.
No revisa si los valores son correctos; eso lo hace el validador.
"""
from parklogic.modelo import Instruccion


class ArchivoNoEncontrado(Exception):
    """La ruta indicada no existe o no es un archivo."""


class ArchivoIlegible(Exception):
    """El archivo existe pero no se pudo leer."""


def leer_archivo(ruta):
    """Lee un archivo .park y devuelve la lista de instrucciones."""
    try:
        with open(ruta, encoding="utf-8-sig") as f:  # utf-8-sig ignora la marca BOM de Windows
            texto = f.read()
    except (FileNotFoundError, IsADirectoryError):
        raise ArchivoNoEncontrado(ruta)
    except (OSError, UnicodeDecodeError):
        raise ArchivoIlegible(ruta)
    return leer_texto(texto)


def leer_texto(texto):
    """Convierte el texto de un archivo en instrucciones.

    Se ignoran las líneas vacías y los comentarios (desde # hasta el final).
    """
    instrucciones = []
    for numero, linea in enumerate(texto.splitlines(), start=1):
        linea = linea.split("#", 1)[0].strip()
        if not linea:
            continue
        partes = linea.split()
        instrucciones.append(Instruccion(partes[0], partes[1:], numero))
    return instrucciones
