"""Operaciones de negocio del recurso comments."""
from negocio import sesion


def get_comments():
    return sesion.servicio.obtener_todos("comments")


def get_comment_by_id(identificador):
    return sesion.servicio.obtener_por_id("comments", identificador)


def create_comment(datos):
    return sesion.servicio.crear("comments", datos)


def update_comment(identificador, datos):
    return sesion.servicio.actualizar("comments", identificador, datos)


def delete_comment(identificador):
    return sesion.servicio.eliminar("comments", identificador)
