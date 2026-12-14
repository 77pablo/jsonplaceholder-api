"""Operaciones de negocio del recurso todos."""
from negocio import sesion


def get_todos():
    return sesion.servicio.obtener_todos("todos")


def get_todo_by_id(identificador):
    return sesion.servicio.obtener_por_id("todos", identificador)


def create_todo(datos):
    return sesion.servicio.crear("todos", datos)


def update_todo(identificador, datos):
    return sesion.servicio.actualizar("todos", identificador, datos)


def delete_todo(identificador):
    return sesion.servicio.eliminar("todos", identificador)
