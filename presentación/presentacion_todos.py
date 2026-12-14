"""Interacción con el usuario para el recurso todos."""
from negocio import negocio_todos as negocio
from presentación.formularios import (
    AVISO_SIMULADO,
    Campo,
    mostrar_resultado,
    mostrar_tabla,
    pedir_campos,
    pedir_id,
)

RECURSO = "todos"
ENCABEZADOS = [("Id", "id"), ("Id Usuario", "userId"), ("Título", "title"), ("Completada", "completed")]
CAMPOS = (
    Campo("userId", "ID de usuario [1-10]", "entero", 1, 10),
    Campo("title", "Descripción de la tarea"),
    Campo("completed", "¿Completada?", "booleano"),
)


def obtener_todos():
    mostrar_tabla(ENCABEZADOS, negocio.get_todos())


def obtener_por_id():
    mostrar_tabla(ENCABEZADOS, negocio.get_todo_by_id(pedir_id(RECURSO)))


def crear():
    datos = pedir_campos(CAMPOS)
    mostrar_resultado(negocio.create_todo(datos), ENCABEZADOS, "Tarea creada.")
    print(AVISO_SIMULADO)


def actualizar():
    identificador = pedir_id(RECURSO)
    datos = pedir_campos(CAMPOS, parcial=True)
    if not datos:
        print("No se indicó ningún cambio.")
        return
    mostrar_resultado(negocio.update_todo(identificador, datos), ENCABEZADOS, "Tarea actualizada.")
    print(AVISO_SIMULADO)


def eliminar():
    identificador = pedir_id(RECURSO)
    negocio.delete_todo(identificador)
    print(f"Tarea {identificador} eliminada.")
    print(AVISO_SIMULADO)
