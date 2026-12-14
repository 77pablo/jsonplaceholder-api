"""Operaciones de negocio del recurso users."""
from negocio import sesion


def get_users():
    return sesion.servicio.obtener_todos("users")


def get_user_by_id(identificador):
    return sesion.servicio.obtener_por_id("users", identificador)


def create_user(datos):
    return sesion.servicio.crear("users", datos)


def update_user(identificador, datos):
    return sesion.servicio.actualizar("users", identificador, datos)


def delete_user(identificador):
    return sesion.servicio.eliminar("users", identificador)
