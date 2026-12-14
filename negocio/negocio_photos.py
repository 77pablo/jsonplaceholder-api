"""Operaciones de negocio del recurso photos."""
from negocio import sesion


def get_photos():
    return sesion.servicio.obtener_todos("photos")


def get_photo_by_id(identificador):
    return sesion.servicio.obtener_por_id("photos", identificador)


def create_photo(datos):
    return sesion.servicio.crear("photos", datos)


def update_photo(identificador, datos):
    return sesion.servicio.actualizar("photos", identificador, datos)


def delete_photo(identificador):
    return sesion.servicio.eliminar("photos", identificador)
