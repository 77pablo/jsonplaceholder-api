"""Opciones numéricas de los menús de la aplicación."""

# Menú principal: número -> grupo de datos.
GRUPOS = {
    "1": "posts",
    "2": "comments",
    "3": "albums",
    "4": "photos",
    "5": "todos",
    "6": "users",
}

# Submenú de cada grupo. La opción 6 vuelve al menú principal.
SUBMENU = {
    "1": "GET (todos)",
    "2": "GET por ID",
    "3": "POST",
    "4": "PUT",
    "5": "DELETE",
    "6": "Volver al menú principal",
}
