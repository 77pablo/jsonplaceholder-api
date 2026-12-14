"""Interacción con el usuario para el recurso photos."""
from negocio import negocio_photos as negocio
from presentación.formularios import (
    AVISO_SIMULADO,
    Campo,
    mostrar_resultado,
    mostrar_tabla,
    pedir_campos,
    pedir_id,
)

RECURSO = "photos"
ENCABEZADOS = [
    ("Id", "id"),
    ("Id Álbum", "albumId"),
    ("Título", "title"),
    ("URL", "url"),
    ("URL miniatura", "thumbnailUrl"),
]
CAMPOS = (
    Campo("albumId", "ID de álbum [1-100]", "entero", 1, 100),
    Campo("title", "Título de la foto"),
    Campo("url", "URL de la imagen (http:// o https://)"),
    Campo("thumbnailUrl", "URL de la miniatura (http:// o https://)"),
)


def obtener_todos():
    mostrar_tabla(ENCABEZADOS, negocio.get_photos())


def obtener_por_id():
    mostrar_tabla(ENCABEZADOS, negocio.get_photo_by_id(pedir_id(RECURSO)))


def crear():
    datos = pedir_campos(CAMPOS)
    mostrar_resultado(negocio.create_photo(datos), ENCABEZADOS, "Foto creada.")
    print(AVISO_SIMULADO)


def actualizar():
    identificador = pedir_id(RECURSO)
    datos = pedir_campos(CAMPOS, parcial=True)
    if not datos:
        print("No se indicó ningún cambio.")
        return
    mostrar_resultado(negocio.update_photo(identificador, datos), ENCABEZADOS, "Foto actualizada.")
    print(AVISO_SIMULADO)


def eliminar():
    identificador = pedir_id(RECURSO)
    negocio.delete_photo(identificador)
    print(f"Foto {identificador} eliminada.")
    print(AVISO_SIMULADO)
