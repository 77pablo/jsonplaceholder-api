"""Operaciones de negocio del recurso posts (modelo para los demás recursos)."""
from negocio import sesion


def get_posts():
    return sesion.servicio.obtener_todos("posts")


def get_post_by_id(identificador):
    return sesion.servicio.obtener_por_id("posts", identificador)


def create_post(datos):
    return sesion.servicio.crear("posts", datos)


def update_post(identificador, datos):
    return sesion.servicio.actualizar("posts", identificador, datos)


def delete_post(identificador):
    return sesion.servicio.eliminar("posts", identificador)
