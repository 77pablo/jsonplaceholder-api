"""Interacción con el usuario para el recurso albums."""
from negocio import negocio_albums as negocio
from presentación.formularios import (
    AVISO_SIMULADO,
    Campo,
    mostrar_resultado,
    mostrar_tabla,
    pedir_campos,
    pedir_id,
)

RECURSO = "albums"
ENCABEZADOS = [("Id", "id"), ("Id Usuario", "userId"), ("Título", "title")]
CAMPOS = (
    Campo("userId", "ID de usuario [1-10]", "entero", 1, 10),
    Campo("title", "Título del álbum"),
)


def obtener_todos():
    mostrar_tabla(ENCABEZADOS, negocio.get_albums())


def obtener_por_id():
    mostrar_tabla(ENCABEZADOS, negocio.get_album_by_id(pedir_id(RECURSO)))


def crear():
    datos = pedir_campos(CAMPOS)
    mostrar_resultado(negocio.create_album(datos), ENCABEZADOS, "Álbum creado.")
    print(AVISO_SIMULADO)


def actualizar():
    identificador = pedir_id(RECURSO)
    datos = pedir_campos(CAMPOS, parcial=True)
    if not datos:
        print("No se indicó ningún cambio.")
        return
    mostrar_resultado(negocio.update_album(identificador, datos), ENCABEZADOS, "Álbum actualizado.")
    print(AVISO_SIMULADO)


def eliminar():
    identificador = pedir_id(RECURSO)
    negocio.delete_album(identificador)
    print(f"Álbum {identificador} eliminado.")
    print(AVISO_SIMULADO)
