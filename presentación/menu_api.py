"""Menús de consola: menú principal de grupos y submenú de operaciones."""
from auxiliares.menus import GRUPOS, SUBMENU
from negocio import sesion
from presentación import (
    presentacion_albums,
    presentacion_comments,
    presentacion_photos,
    presentacion_posts,
    presentacion_todos,
    presentacion_users,
)

MODULOS = {
    "posts": presentacion_posts,
    "comments": presentacion_comments,
    "albums": presentacion_albums,
    "photos": presentacion_photos,
    "todos": presentacion_todos,
    "users": presentacion_users,
}

# Opción del submenú -> función del módulo de presentación del grupo.
ACCIONES = {
    "1": "obtener_todos",
    "2": "obtener_por_id",
    "3": "crear",
    "4": "actualizar",
    "5": "eliminar",
}


def menu_principal():
    """Punto de entrada del menú. Al salir siempre cierra la sesión HTTP."""
    try:
        _bucle_principal()
    except (EOFError, KeyboardInterrupt):
        print("\nEntrada cerrada o interrumpida. Hasta luego.")
    finally:
        sesion.cerrar()


def _bucle_principal():
    while True:
        print("\n=== API JSONPlaceholder ===")
        for numero, grupo in GRUPOS.items():
            print(f"{numero}. {grupo}")
        print("0. Salir")
        opcion = input("Seleccione grupo de datos: ").strip()
        if opcion == "0":
            print("Hasta luego.")
            return
        if opcion in GRUPOS:
            _menu_grupo(GRUPOS[opcion])
        else:
            print("Opción inválida. Ingrese un número del menú.")


def _menu_grupo(grupo):
    modulo = MODULOS[grupo]
    while True:
        print(f"\n=== Operaciones de {grupo} ===")
        for numero, texto in SUBMENU.items():
            print(f"{numero}. {texto}")
        opcion = input("Seleccione una operación [1-6]: ").strip()
        if opcion == "6":
            return
        if opcion not in ACCIONES:
            print("Opción inválida. Ingrese un número del menú.")
            continue
        try:
            getattr(modulo, ACCIONES[opcion])()
        except (ValueError, RuntimeError) as exc:
            print(f"Error: {exc}")
        except (EOFError, KeyboardInterrupt):
            raise
        except Exception as exc:
            print(f"Error inesperado ({type(exc).__name__}): {exc}")
