"""Campos, campos obligatorios y rangos de IDs de cada recurso.

Los rangos son los registros de ejemplo que JSONPlaceholder conserva. Comprobados
con GET en la API real (14-dic-2026): el ID 100 de posts existe y el 101 da 404.
"""

CAMPOS = {
    "posts": {"userId", "title", "body"},
    "comments": {"postId", "name", "email", "body"},
    "albums": {"userId", "title"},
    "photos": {"albumId", "title", "url", "thumbnailUrl"},
    "todos": {"userId", "title", "completed"},
    "users": {"name", "username", "email", "address", "phone", "website", "company"},
}

OBLIGATORIOS = {
    "posts": {"userId", "title", "body"},
    "comments": {"postId", "name", "email", "body"},
    "albums": {"userId", "title"},
    "photos": {"albumId", "title", "url", "thumbnailUrl"},
    "todos": {"userId", "title", "completed"},
    "users": {"name", "username", "email"},
}

# Rango válido (mínimo, máximo) de los IDs de cada recurso.
RANGOS_ID = {
    "posts": (1, 100),
    "comments": (1, 500),
    "albums": (1, 100),
    "photos": (1, 5000),
    "todos": (1, 200),
    "users": (1, 10),
}
