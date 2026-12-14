"""Interacción con el usuario para el recurso posts (modelo para los demás recursos)."""
from negocio import negocio_posts as negocio
from presentación.formularios import (
    AVISO_SIMULADO,
    Campo,
    mostrar_resultado,
    mostrar_tabla,
    pedir_campos,
    pedir_id,
)

RECURSO = "posts"
ENCABEZADOS = [("Id", "id"), ("Id Usuario", "userId"), ("Título", "title"), ("Contenido", "body")]
CAMPOS = (
    Campo("userId", "ID de usuario [1-10]", "entero", 1, 10),
    Campo("title", "Título de la publicación"),
    Campo("body", "Contenido de la publicación"),
)


def obtener_todos():
    mostrar_tabla(ENCABEZADOS, negocio.get_posts())


def obtener_por_id():
    mostrar_tabla(ENCABEZADOS, negocio.get_post_by_id(pedir_id(RECURSO)))


def crear():
    datos = pedir_campos(CAMPOS)
    mostrar_resultado(negocio.create_post(datos), ENCABEZADOS, "Publicación creada.")
    print(AVISO_SIMULADO)


def actualizar():
    identificador = pedir_id(RECURSO)
    datos = pedir_campos(CAMPOS, parcial=True)
    if not datos:
        print("No se indicó ningún cambio.")
        return
    mostrar_resultado(negocio.update_post(identificador, datos), ENCABEZADOS, "Publicación actualizada.")
    print(AVISO_SIMULADO)


def eliminar():
    identificador = pedir_id(RECURSO)
    negocio.delete_post(identificador)
    print(f"Publicación {identificador} eliminada.")
    print(AVISO_SIMULADO)
