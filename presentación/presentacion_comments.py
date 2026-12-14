"""Interacción con el usuario para el recurso comments."""
from negocio import negocio_comments as negocio
from presentación.formularios import (
    AVISO_SIMULADO,
    Campo,
    mostrar_resultado,
    mostrar_tabla,
    pedir_campos,
    pedir_id,
)

RECURSO = "comments"
ENCABEZADOS = [
    ("Id", "id"),
    ("Id Publicación", "postId"),
    ("Nombre", "name"),
    ("Email", "email"),
    ("Comentario", "body"),
]
CAMPOS = (
    Campo("postId", "ID de publicación [1-100]", "entero", 1, 100),
    Campo("name", "Nombre de quien comenta"),
    Campo("email", "Correo electrónico"),
    Campo("body", "Texto del comentario"),
)


def obtener_todos():
    mostrar_tabla(ENCABEZADOS, negocio.get_comments())


def obtener_por_id():
    mostrar_tabla(ENCABEZADOS, negocio.get_comment_by_id(pedir_id(RECURSO)))


def crear():
    datos = pedir_campos(CAMPOS)
    mostrar_resultado(negocio.create_comment(datos), ENCABEZADOS, "Comentario creado.")
    print(AVISO_SIMULADO)


def actualizar():
    identificador = pedir_id(RECURSO)
    datos = pedir_campos(CAMPOS, parcial=True)
    if not datos:
        print("No se indicó ningún cambio.")
        return
    mostrar_resultado(negocio.update_comment(identificador, datos), ENCABEZADOS, "Comentario actualizado.")
    print(AVISO_SIMULADO)


def eliminar():
    identificador = pedir_id(RECURSO)
    negocio.delete_comment(identificador)
    print(f"Comentario {identificador} eliminado.")
    print(AVISO_SIMULADO)
