# API JSONPlaceholder — CRUD en Python

Aplicación de consola que consume la API pública de prueba [JSONPlaceholder](https://jsonplaceholder.typicode.com). Implementa las cinco operaciones CRUD (GET todos, GET por ID, POST, PUT y DELETE) para los seis grupos de datos: `posts`, `comments`, `albums`, `photos`, `todos` y `users`.

El grupo `posts` sirve de ejemplo; los otros cinco siguen el mismo flujo.

> **Importante:** JSONPlaceholder es una API de demostración. POST, PUT y DELETE responden como si hubieran tenido éxito, pero **no guardan ningún cambio**.

## Requisitos

- Python 3.12 (versión con la que se probó el proyecto y que usa la integración continua).
- Dependencias: `requests` y `prettytable` (ver `requirements.txt`).
- Internet para usar el menú o la verificación en vivo. Las pruebas automáticas no lo necesitan.

## Instalación y ejecución en Windows (PowerShell)

Desde la carpeta del proyecto:

```powershell
py -m pip install -r requirements.txt
py main.py
```

También se puede instalar directamente con `py -m pip install requests prettytable`.

## Ejecutar en VS Code

1. **Abrir la carpeta:** `Archivo > Abrir carpeta…` y elegir `jsonplaceholder-api` (la carpeta que contiene `main.py`).
2. **Elegir el intérprete de Python:** `Ctrl+Shift+P` > `Python: Select Interpreter` > la versión 3.12 (o superior).
3. **Instalar dependencias:** `Terminal > Ejecutar tarea…` > `1. Instalar dependencias`.
4. **Ejecutar la API (menú):**
   - Opción A: `Ctrl+F5` o `Ejecutar y depurar` > `API: ejecutar menú (main.py)`.
   - Opción B: `Terminal > Ejecutar tarea…` > `2. Ejecutar API (menú)`.
   Las preguntas del menú aparecen en la terminal integrada, abajo.
5. **Pruebas unitarias:**
   - Panel `Testing` (icono de matraz): las pruebas aparecen agrupadas por clase; `Ejecutar todo` o una por una.
   - O `Terminal > Ejecutar tarea…` > `3. Pruebas unitarias`.
   - O `Ejecutar y depurar` > `Pruebas unitarias`.
6. **Verificar contra la API real (requiere Internet):** `Ejecutar y depurar` > `Verificar API real`, o la tarea `4. Verificar API real`.

Para depurar, pon un punto de quiebre en cualquier línea y usa `Ejecutar y depurar`.

## Uso del menú

El menú principal muestra los grupos:

```
=== API JSONPlaceholder ===
1. posts
2. comments
3. albums
4. photos
5. todos
6. users
0. Salir
```

Al elegir un grupo se abre su submenú:

```
=== Operaciones de posts ===
1. GET (todos)
2. GET por ID
3. POST
4. PUT
5. DELETE
6. Volver al menú principal
```

- **GET (todos)** muestra todos los registros en una tabla.
- **GET por ID** pide un ID dentro del rango del grupo y muestra ese registro.
- **POST** pide cada campo y crea el registro.
- **PUT** pide el ID y luego los campos a modificar. Deje vacío un campo para no cambiarlo.
- **DELETE** pide el ID y elimina el registro.

Para campos de sí o no se responde `s` o `n`. Si un dato no es válido, el programa lo indica y vuelve a pedirlo.

## Pruebas

```powershell
py -m unittest discover -s tests -v
```

Son 52 pruebas que **no dependen de Internet**: la sesión HTTP se reemplaza por una sesión falsa que imita la API. Las 30 operaciones se prueban recorriendo el menú real con las mismas entradas que escribiría el usuario.

Para comprobar las operaciones **contra la API real** (requiere Internet):

```powershell
py -m tests.verificar_en_vivo
```

Este script no corre en la integración continua, porque depende de la red.

## Estructura del proyecto

```
jsonplaceholder-api/
├── main.py                       Punto de entrada (carpeta raíz)
├── requirements.txt
├── auxiliares/                   Funciones de ayuda y textos genéricos
│   ├── urls.py                       URLs de los recursos
│   ├── menus.py                      Opciones numéricas de los menús
│   ├── recursos.py                   Campos, obligatorios y rangos de IDs
│   └── validaciones.py               Validación de IDs y datos
├── negocio/                      Procesamiento de datos y llamadas HTTP
│   ├── cliente_api.py                Cliente requests, timeout y errores
│   ├── negocio_recursos.py           Servicio CRUD genérico
│   ├── sesion.py                     Sesión HTTP compartida
│   └── negocio_posts.py, negocio_comments.py, negocio_albums.py,
│       negocio_photos.py, negocio_todos.py, negocio_users.py
├── presentación/                 Interacción con el usuario
│   ├── menu_api.py                   Menú principal y submenús
│   ├── formularios.py                Pedir datos y mostrar tablas
│   └── presentacion_posts.py, presentacion_comments.py, presentacion_albums.py,
│       presentacion_photos.py, presentacion_todos.py, presentacion_users.py
├── tests/
│   ├── test_api.py                   Pruebas unitarias
│   ├── sesion_falsa.py               Sesión HTTP falsa para las pruebas
│   ├── datos_prueba.py               Datos de ejemplo
│   └── verificar_en_vivo.py          Comprobación contra la API real
└── docs/
    ├── API.md                        Contrato de operaciones y ejemplos JSON
    └── MATRIZ_CUMPLIMIENTO.md        Requisitos del enunciado y evidencia
```

Los módulos `negocio_<grupo>.py` exponen las cinco operaciones de cada grupo y usan el servicio genérico. Los módulos `presentacion_<grupo>.py` piden los datos y muestran los resultados.

## Grupos y campos

| Grupo | Campos | Obligatorios en POST | IDs válidos |
|---|---|---|---|
| `posts` | userId, title, body | userId, title, body | 1 a 100 |
| `comments` | postId, name, email, body | postId, name, email, body | 1 a 500 |
| `albums` | userId, title | userId, title | 1 a 100 |
| `photos` | albumId, title, url, thumbnailUrl | albumId, title, url, thumbnailUrl | 1 a 5000 |
| `todos` | userId, title, completed (sí/no) | userId, title, completed | 1 a 200 |
| `users` | name, username, email, address, phone, website, company | name, username, email | 1 a 10 |

`address` y `company` son objetos anidados que el menú pide por partes. `completed` es un booleano real. El ID del registro nuevo lo asigna JSONPlaceholder y no se envía.

Los rangos de IDs son los registros de ejemplo que la API conserva. Un ID fuera de rango se rechaza antes de llamar a la API.

## Manejo de errores

- **ID fuera de rango o inválido**: se rechaza antes de la consulta, con el rango válido indicado.
- **Dato no válido** (correo, URL, tipo incorrecto, campo vacío): se indica y se vuelve a pedir.
- **Error HTTP**: se informa el código, por ejemplo `No se encontró el recurso solicitado (HTTP 404).`
- **Respuesta fuera del rango 2xx**: se trata como error.
- **Sin conexión o tiempo de espera agotado**: se informa con un mensaje específico.
- **JSON inválido en la respuesta**: se informa.
- **Respuesta sin contenido**: se avisa al usuario.
- **Entrada cerrada o `Ctrl+C`**: el programa termina sin traceback y cierra la sesión HTTP.

## Limitaciones de JSONPlaceholder

- **Escrituras simuladas:** POST, PUT y DELETE no guardan cambios. POST devuelve un `id` nuevo (por ejemplo `101` en `posts`) que después no existe al consultarlo.
- **DELETE:** responde `200` con `{}`, no `204`.
- **Rangos:** solo existen los registros de ejemplo de la tabla. Un ID fuera de ese rango responde `404`.
- **Datos ficticios:** no ingrese datos personales reales.
