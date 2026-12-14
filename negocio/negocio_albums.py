"""Operaciones de negocio del recurso albums."""
from negocio import sesion


def get_albums():
    return sesion.servicio.obtener_todos("albums")


def get_album_by_id(identificador):
    return sesion.servicio.obtener_por_id("albums", identificador)


def create_album(datos):
    return sesion.servicio.crear("albums", datos)


def update_album(identificador, datos):
    return sesion.servicio.actualizar("albums", identificador, datos)


def delete_album(identificador):
    return sesion.servicio.eliminar("albums", identificador)
