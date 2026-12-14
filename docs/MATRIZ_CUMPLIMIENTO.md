# Matriz de cumplimiento — API JSONPlaceholder

Fuente: documento «Proyecto: API JSONPlaceholder» (Indicaciones_Eva04.pdf), entregado por el docente.
Verificación: 14-dic-2026, Windows 11, PowerShell, Python 3.12.10, requests 2.32.5, prettytable 3.18.0.

| Requisito del documento | Implementación | Evidencia | Estado | Acción necesaria |
|---|---|---|---|---|
| Instalar `requests` y `prettytable` | `requirements.txt` | `py -m pip install -r requirements.txt` | Completo | — |
| Ejecutar con `python main.py` desde la carpeta del proyecto | `main.py` en la raíz | Ejecución en PowerShell | Completo | — |
| Menú principal con los seis grupos | `auxiliares/menus.py`, `presentación/menu_api.py` | `TestMenu.test_muestra_y_selecciona_los_seis_grupos` | Completo | — |
| Submenú de `posts` con 1 a 5 y 6 para salir | `auxiliares/menus.py` (`SUBMENU`) | Ejecución manual y pruebas del menú | Completo | — |
| `posts` 1: GET de todas las publicaciones | `presentacion_posts.obtener_todos` | `test_cada_operacion_envia_el_metodo_la_url_y_el_cuerpo_correctos` | Completo | — |
| `posts` 2: GET por ID entre 1 y 100 | Rango en `auxiliares/recursos.py` | `test_id_fuera_de_rango_vuelve_a_pedir` | Completo | — |
| `posts` 3: POST de una publicación | `presentacion_posts.crear` | Prueba de operaciones y verificación en vivo | Completo | — |
| `posts` 4: PUT con ID entre 1 y 100 | `presentacion_posts.actualizar` | `test_put_sin_cambios_no_llama_a_la_api` y pruebas de operaciones | Completo | — |
| `posts` 5: DELETE por ID | `presentacion_posts.eliminar` | Prueba de operaciones | Completo | — |
| Estructura: `auxiliares/` (urls, menús, validaciones) | Carpeta `auxiliares/` | Árbol en el README | Completo | — |
| Estructura: `negocio/negocio_<grupo>.py` | Seis módulos | `TestTreintaOperaciones` | Completo | — |
| Estructura: `presentación/menu_api.py` y `presentacion_<grupo>.py` | Seis módulos de presentación | Prueba de operaciones | Completo | — |
| `main.py` en la raíz | `main.py` | Ejecución | Completo | — |
| Cada grupo tiene GET, GET por ID, POST, PUT y DELETE | Seis módulos `negocio` y `presentacion` | 30 combinaciones en el menú (`TestTreintaOperaciones`) y `verificar_en_vivo` (32 de 32) | Completo | — |
| Cada grupo usa su URL de `auxiliares/urls.py` | `URLS` | `TestUrls` | Completo | — |
| Campos de cada grupo según la tabla | `auxiliares/recursos.py` | `test_campos_obligatorios_de_cada_recurso`, `test_campos_no_permitidos` | Completo | — |
| `users`: `address` y `company` como objetos anidados | `presentacion_users.py` pide las partes | `test_alta_de_usuario_pregunta_ingresar_no_modificar` y prueba de POST de users | Completo | — |
| `todos`: `completed` booleano | `presentacion_todos.py` pide sí/no | `test_respuesta_no_booleana_vuelve_a_pedir` | Completo | — |
| Módulos de negocio con `requests` y validación 2xx | `cliente_api.py` (`_exitosa`) | `test_exito_2xx_distinto_de_200_se_acepta`, `test_500_se_informa_con_codigo` | Completo | — |
| Presentación: pedir campos, validar IDs y mostrar resultados | `formularios.py`, `presentacion_<grupo>.py` | `test_id_fuera_de_rango_vuelve_a_pedir`, `test_correo_invalido_vuelve_a_pedir_el_campo` | Completo | — |
| Conectar cada grupo desde el menú principal | `MODULOS` en `menu_api.py` | `test_muestra_y_selecciona_los_seis_grupos` | Completo | — |
| Exportar funciones en `negocio/__init__.py` y `presentación/__init__.py` | `negocio/__init__.py` exporta los módulos; `presentación/__init__.py` solo documenta | Importación en el menú y las pruebas | Completo | — |
| Probar GET, POST, PUT y DELETE con entradas inválidas y códigos HTTP | Pruebas unitarias y verificación en vivo | `py -m unittest discover -s tests` → 52 OK; `py -m tests.verificar_en_vivo` → 32 de 32 | Completo | — |
| Repositorio nuevo en GitHub con el proyecto en la raíz | Carpeta local `Proyectos\jsonplaceholder-api` con `git init` | Pendiente de creación remota | Pendiente | Crear el repositorio en GitHub y confirmar nombre y visibilidad |
| URL del repositorio, rama disponible y acceso del docente | — | — | Pendiente | Pegar la URL en la evaluación; el docente debe tener acceso |
| Workflow de GitHub Actions | `.github/workflows/tests.yml` | Pendiente de ejecución en el repositorio remoto | Pendiente | Confirmar tras el push |

## Pendientes y decisiones

1. **Repositorio:** el documento pide un repositorio nuevo. El proyecto no está en el repositorio de Viajes Aventura. Falta crear el remoto y decidir si es público o privado. Si es privado, hay que invitar al docente.
2. **Viajes Aventura:** la carpeta `jsonplaceholder-api/` dentro de ese repositorio sigue con la versión anterior. No se borra sin confirmación.
3. **`null` en campos de texto:** se rechaza. Confirmar si el docente lo quiere aceptar.
