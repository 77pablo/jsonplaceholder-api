"""Pruebas unitarias del proyecto JSONPlaceholder.

No usan Internet: la sesión HTTP es una SesionFalsa que imita la API.
Las 30 operaciones se prueban recorriendo el menú de consola real, con las
mismas entradas que escribiría el usuario.

Ejecutar desde la carpeta del proyecto:
    python -m unittest discover -s tests -v
"""
import contextlib
import io
import unittest
from unittest.mock import Mock, patch

import requests

from auxiliares.recursos import OBLIGATORIOS, RANGOS_ID
from auxiliares.urls import RECURSOS, URLS
from auxiliares.validaciones import ValidacionError, validar_datos, validar_id
from negocio import sesion
from negocio.cliente_api import ClienteAPI, ErrorAPI
from negocio.negocio_recursos import ServicioRecursos
from presentación import menu_api
from presentación.formularios import pedir_id
from tests.datos_prueba import CUERPOS, DIRECCION, EMPRESA
from tests.sesion_falsa import SesionFalsa, respuesta


def _servicio(sesion_falsa):
    return ServicioRecursos(ClienteAPI(session=sesion_falsa))


def _correr_menu(entradas, sesion_falsa):
    """Ejecuta el menú con entradas simuladas y una sesión HTTP falsa. Devuelve la salida."""
    salida = io.StringIO()
    with patch("builtins.input", side_effect=entradas), \
            patch.object(sesion, "servicio", _servicio(sesion_falsa)), \
            contextlib.redirect_stdout(salida):
        menu_api.menu_principal()
    return salida.getvalue()


# Entradas que escribe el usuario para cada operación, en el orden de los campos.
GUIONES = {
    "posts": {
        "get": [["1"]],
        "get_id": [["2", "7"]],
        "post": [["3", "2", "Título de prueba", "Contenido de prueba"]],
        "put": [["4", "7", "", "Título actualizado", ""]],
        "delete": [["5", "7"]],
    },
    "comments": {
        "get": [["1"]],
        "get_id": [["2", "7"]],
        "post": [["3", "1", "Ana Pérez", "ana@example.com", "Comentario de prueba"]],
        "put": [["4", "7", "", "", "", "Comentario actualizado"]],
        "delete": [["5", "7"]],
    },
    "albums": {
        "get": [["1"]],
        "get_id": [["2", "7"]],
        "post": [["3", "1", "Álbum de prueba"]],
        "put": [["4", "7", "", "Álbum actualizado"]],
        "delete": [["5", "7"]],
    },
    "photos": {
        "get": [["1"]],
        "get_id": [["2", "7"]],
        "post": [["3", "1", "Foto de prueba", "https://via.placeholder.com/600/abc123",
                  "https://via.placeholder.com/150/abc123"]],
        "put": [["4", "7", "", "", "https://via.placeholder.com/600/ffffff", ""]],
        "delete": [["5", "7"]],
    },
    "todos": {
        "get": [["1"]],
        "get_id": [["2", "7"]],
        "post": [["3", "1", "Preparar entrega", "n"]],
        "put": [["4", "7", "", "", "s"]],
        "delete": [["5", "7"]],
    },
    "users": {
        "get": [["1"]],
        "get_id": [["2", "7"]],
        "post": [[
            "3", "Leanne Graham", "Bret", "Sincere@april.biz",
            "s", "Kulas Light", "Apt. 556", "Gwenborough", "92998-3874", "s", "-37.3159", "81.1496",
            "1-770-736-8031 x56442", "hildegard.org",
            "s", "Romaguera-Crona", "Multi-layered client-server neural-net", "harness real-time e-markets",
        ]],
        "put": [["4", "7", "Nombre actualizado", "", "", "n", "", "", "n"]],
        "delete": [["5", "7"]],
    },
}

# Número de grupo en el menú principal.
NUMERO_GRUPO = {recurso: str(i) for i, recurso in enumerate(RECURSOS, 1)}


class TestUrls(unittest.TestCase):
    def test_seis_recursos_con_url_oficial(self):
        self.assertEqual(set(URLS), set(RECURSOS))
        for recurso in RECURSOS:
            with self.subTest(recurso=recurso):
                self.assertEqual(URLS[recurso], f"https://jsonplaceholder.typicode.com/{recurso}")


class TestTreintaOperaciones(unittest.TestCase):
    """Las 6 x 5 = 30 combinaciones, usando el menú real y una sesión HTTP falsa."""

    def test_son_treinta_combinaciones(self):
        self.assertEqual(len(RECURSOS) * 5, 30)

    def test_cada_operacion_envia_el_metodo_la_url_y_el_cuerpo_correctos(self):
        casos = [
            ("get", "GET", lambda r: URLS[r], None),
            ("get_id", "GET", lambda r: f"{URLS[r]}/7", None),
            ("post", "POST", lambda r: URLS[r], "POST"),
            ("put", "PUT", lambda r: f"{URLS[r]}/7", "PUT"),
            ("delete", "DELETE", lambda r: f"{URLS[r]}/7", None),
        ]
        cuerpos_esperados = {
            ("posts", "post"): {"userId": 2, "title": "Título de prueba", "body": "Contenido de prueba"},
            ("comments", "post"): {"postId": 1, "name": "Ana Pérez", "email": "ana@example.com",
                                   "body": "Comentario de prueba"},
            ("posts", "put"): {"title": "Título actualizado"},
            ("comments", "put"): {"body": "Comentario actualizado"},
            ("albums", "put"): {"title": "Álbum actualizado"},
            ("photos", "put"): {"url": "https://via.placeholder.com/600/ffffff"},
            ("todos", "post"): {"userId": 1, "title": "Preparar entrega", "completed": False},
            ("todos", "put"): {"completed": True},
            ("users", "post"): CUERPOS["users"],
            ("users", "put"): {"name": "Nombre actualizado"},
        }
        for recurso in RECURSOS:
            for operacion, metodo, url_de, _ in casos:
                with self.subTest(recurso=recurso, operacion=operacion):
                    falsa = SesionFalsa()
                    _correr_menu([NUMERO_GRUPO[recurso], *GUIONES[recurso][operacion][0], "6", "0"], falsa)
                    self.assertEqual(len(falsa.llamadas), 1)
                    llamada_metodo, llamada_url, llamada_cuerpo = falsa.llamadas[0]
                    self.assertEqual(llamada_metodo, metodo)
                    self.assertEqual(llamada_url, url_de(recurso))
                    if metodo == "POST":
                        self.assertEqual(llamada_cuerpo, cuerpos_esperados.get((recurso, "post"), CUERPOS[recurso]))
                    elif metodo == "PUT":
                        self.assertEqual(llamada_cuerpo, cuerpos_esperados[(recurso, "put")])
                    else:
                        self.assertIsNone(llamada_cuerpo)

    def test_las_operaciones_muestran_resultado_sin_errores(self):
        for recurso in RECURSOS:
            for operacion in GUIONES[recurso]:
                with self.subTest(recurso=recurso, operacion=operacion):
                    salida = _correr_menu([NUMERO_GRUPO[recurso], *GUIONES[recurso][operacion][0], "6", "0"],
                                          SesionFalsa())
                    self.assertNotIn("Error", salida)
                    self.assertIn("Hasta luego.", salida)


class TestServicioRecursos(unittest.TestCase):
    def setUp(self):
        self.cliente = Mock()
        self.servicio = ServicioRecursos(self.cliente)

    def test_put_usa_el_id_validado_no_el_texto_original(self):
        self.servicio.actualizar("posts", " 3 ", {"title": "x"})
        self.cliente.solicitar.assert_called_once_with("PUT", URLS["posts"] + "/3", {"title": "x"})

    def test_id_fuera_de_rango_no_llama_a_la_api(self):
        with self.assertRaises(ValidacionError):
            self.servicio.obtener_por_id("posts", 101)
        with self.assertRaises(ValidacionError):
            self.servicio.eliminar("users", 11)
        self.cliente.solicitar.assert_not_called()

    def test_put_rechaza_id_decimal(self):
        with self.assertRaises(ValidacionError):
            self.servicio.actualizar("posts", 2.9, {"title": "x"})
        self.cliente.solicitar.assert_not_called()

    def test_put_sin_campos_no_llama_a_la_api(self):
        with self.assertRaises(ValueError):
            self.servicio.actualizar("posts", 1, {})
        self.cliente.solicitar.assert_not_called()

    def test_recurso_desconocido_en_todas_las_operaciones(self):
        operaciones = (
            lambda: self.servicio.obtener_todos("invalid"),
            lambda: self.servicio.obtener_por_id("invalid", 1),
            lambda: self.servicio.crear("invalid", {"a": 1}),
            lambda: self.servicio.actualizar("invalid", 1, {"a": 1}),
            lambda: self.servicio.eliminar("invalid", 1),
        )
        for operacion in operaciones:
            with self.assertRaises(ValidacionError):
                operacion()
        self.cliente.solicitar.assert_not_called()

    def test_post_con_id_se_rechaza(self):
        with self.assertRaises(ValidacionError):
            self.servicio.crear("posts", {**CUERPOS["posts"], "id": 5})
        self.cliente.solicitar.assert_not_called()


class TestValidaciones(unittest.TestCase):
    def test_ids_validos(self):
        self.assertEqual(validar_id(1), 1)
        self.assertEqual(validar_id("7"), 7)
        self.assertEqual(validar_id(" 12 "), 12)

    def test_ids_invalidos(self):
        for valor in (0, -1, True, False, 2.9, 3.0, "abc", "", "   ", "1e3", "-2", "3.5", None, [1]):
            with self.subTest(valor=valor):
                with self.assertRaises(ValidacionError):
                    validar_id(valor)

    def test_rango_por_recurso(self):
        for recurso, (minimo, maximo) in RANGOS_ID.items():
            with self.subTest(recurso=recurso):
                self.assertEqual(validar_id(minimo, recurso), minimo)
                self.assertEqual(validar_id(maximo, recurso), maximo)
                with self.assertRaises(ValidacionError):
                    validar_id(maximo + 1, recurso)

    def test_cuerpo_valido_de_cada_recurso(self):
        for recurso in RECURSOS:
            with self.subTest(recurso=recurso):
                self.assertEqual(validar_datos(recurso, CUERPOS[recurso]), CUERPOS[recurso])

    def test_campos_obligatorios_de_cada_recurso(self):
        for recurso in RECURSOS:
            for campo in OBLIGATORIOS[recurso]:
                with self.subTest(recurso=recurso, quitado=campo):
                    datos = {k: v for k, v in CUERPOS[recurso].items() if k != campo}
                    with self.assertRaises(ValidacionError):
                        validar_datos(recurso, datos)

    def test_campos_no_permitidos(self):
        for recurso in RECURSOS:
            with self.subTest(recurso=recurso):
                with self.assertRaises(ValidacionError):
                    validar_datos(recurso, {**CUERPOS[recurso], "campo_inventado": 1})

    def test_referencias_enteros_positivos(self):
        casos = (("posts", "userId"), ("comments", "postId"), ("albums", "userId"), ("photos", "albumId"),
                 ("todos", "userId"))
        for recurso, campo in casos:
            for valor in ("1", 0, -3, 1.5, True):
                with self.subTest(recurso=recurso, campo=campo, valor=valor):
                    with self.assertRaises(ValidacionError):
                        validar_datos(recurso, {**CUERPOS[recurso], campo: valor})

    def test_textos_no_vacios(self):
        for valor in ("", "   ", None, 5, ["x"]):
            with self.subTest(valor=valor):
                with self.assertRaises(ValidacionError):
                    validar_datos("posts", {**CUERPOS["posts"], "title": valor})

    def test_completed_debe_ser_booleano(self):
        for valor in ("false", 0, 1, None, "true"):
            with self.subTest(valor=valor):
                with self.assertRaises(ValidacionError):
                    validar_datos("todos", {**CUERPOS["todos"], "completed": valor})
        self.assertTrue(validar_datos("todos", {**CUERPOS["todos"], "completed": True})["completed"])

    def test_email_con_formato(self):
        with self.assertRaises(ValidacionError):
            validar_datos("comments", {**CUERPOS["comments"], "email": "no-es-correo"})
        with self.assertRaises(ValidacionError):
            validar_datos("users", {**CUERPOS["users"], "email": "a@b"})

    def test_urls_de_fotos(self):
        for campo in ("url", "thumbnailUrl"):
            for valor in ("ftp://archivo.png", "ejemplo.com/foto.png", "https://", "sin esquema"):
                with self.subTest(campo=campo, valor=valor):
                    with self.assertRaises(ValidacionError):
                        validar_datos("photos", {**CUERPOS["photos"], campo: valor})

    def test_website_admite_dominio_sin_esquema(self):
        self.assertTrue(validar_datos("users", {**CUERPOS["users"], "website": "hildegard.org"}))
        self.assertTrue(validar_datos("users", {**CUERPOS["users"], "website": "https://ejemplo.org/a"}))
        with self.assertRaises(ValidacionError):
            validar_datos("users", {**CUERPOS["users"], "website": "no es un dominio"})

    def test_users_address_y_company_estructura_real(self):
        casos = {
            "address como texto": {"address": "Temuco"},
            "address vacío": {"address": {}},
            "address con campo desconocido": {"address": {**DIRECCION, "zip": "1"}},
            "address con valor no texto": {"address": {**DIRECCION, "city": 5}},
            "geo con lat no numérica": {"address": {**DIRECCION, "geo": {"lat": "abc", "lng": "1"}}},
            "geo con campo desconocido": {"address": {**DIRECCION, "geo": {"lat": "1", "alt": "2"}}},
            "geo no objeto": {"address": {**DIRECCION, "geo": "1,2"}},
            "company como texto": {"company": "Romaguera"},
            "company con campo desconocido": {"company": {**EMPRESA, "motto": "x"}},
            "company con valor nulo": {"company": {**EMPRESA, "name": None}},
        }
        for etiqueta, cambio in casos.items():
            with self.subTest(caso=etiqueta):
                with self.assertRaises(ValidacionError):
                    validar_datos("users", {**CUERPOS["users"], **cambio})

    def test_users_admite_subconjunto_de_campos_anidados(self):
        datos = {**CUERPOS["users"], "address": {"city": "Temuco"}, "company": {"name": "Ejemplo"}}
        self.assertTrue(validar_datos("users", datos))

    def test_parcial_para_put(self):
        self.assertEqual(validar_datos("todos", {"completed": True}, parcial=True), {"completed": True})
        with self.assertRaises(ValidacionError):
            validar_datos("todos", {"completed": "si"}, parcial=True)
        self.assertEqual(validar_datos("posts", {"userId": 1}, parcial=True), {"userId": 1})
        with self.assertRaises(ValidacionError):
            validar_datos("posts", {"title": ""}, parcial=True)


class TestClienteAPI(unittest.TestCase):
    def _cliente(self, falsa):
        return ClienteAPI(session=falsa)

    def test_204_devuelve_none(self):
        falsa = SesionFalsa(respuesta_fija=respuesta(204))
        self.assertIsNone(self._cliente(falsa).solicitar("DELETE", URLS["posts"] + "/1"))

    def test_respuesta_200_sin_contenido_devuelve_none(self):
        self.assertIsNone(self._cliente(SesionFalsa(respuesta_fija=respuesta(200))).solicitar("GET", URLS["posts"]))

    def test_exito_2xx_distinto_de_200_se_acepta(self):
        self.assertEqual(self._cliente(SesionFalsa(respuesta_fija=respuesta(201, {"id": 1})))
                         .solicitar("POST", URLS["posts"], {}), {"id": 1})

    def test_json_invalido_se_informa(self):
        cliente = self._cliente(SesionFalsa(respuesta_fija=respuesta(200, texto="<html>no es json</html>")))
        with self.assertRaisesRegex(ErrorAPI, "JSON inválido"):
            cliente.solicitar("GET", URLS["posts"])

    def test_timeout_se_informa(self):
        cliente = self._cliente(SesionFalsa(fallo=requests.Timeout("lento")))
        with self.assertRaisesRegex(ErrorAPI, "Tiempo de espera"):
            cliente.solicitar("GET", URLS["posts"])

    def test_error_de_conexion_se_informa(self):
        cliente = self._cliente(SesionFalsa(fallo=requests.ConnectionError("sin red")))
        with self.assertRaisesRegex(ErrorAPI, "No fue posible conectar"):
            cliente.solicitar("GET", URLS["posts"])

    def test_otro_error_de_requests_se_envuelve(self):
        cliente = self._cliente(SesionFalsa(fallo=requests.RequestException("raro")))
        with self.assertRaisesRegex(ErrorAPI, "Error de comunicación"):
            cliente.solicitar("GET", URLS["posts"])

    def test_404_mensaje_claro(self):
        cliente = self._cliente(SesionFalsa(respuesta_fija=respuesta(404, {})))
        with self.assertRaisesRegex(ErrorAPI, "No se encontró.*404"):
            cliente.solicitar("GET", URLS["posts"] + "/999")

    def test_500_se_informa_con_codigo(self):
        cliente = self._cliente(SesionFalsa(respuesta_fija=respuesta(500, {})))
        with self.assertRaisesRegex(ErrorAPI, "HTTP 500"):
            cliente.solicitar("POST", URLS["posts"], CUERPOS["posts"])

    def test_errores_inesperados_no_se_ocultan(self):
        cliente = self._cliente(SesionFalsa(fallo=KeyError("bug interno")))
        with self.assertRaises(KeyError):
            cliente.solicitar("GET", URLS["posts"])

    def test_timeout_configurable_llega_a_la_sesion(self):
        falsa = SesionFalsa(respuesta_fija=respuesta(200, []))
        ClienteAPI(timeout=3, session=falsa).solicitar("GET", URLS["posts"])
        self.assertEqual(falsa.llamadas, [("GET", URLS["posts"], None)])

    def test_cerrar_cierra_la_sesion(self):
        falsa = SesionFalsa()
        ClienteAPI(session=falsa).cerrar()
        self.assertTrue(falsa.cerrada)


class TestMenu(unittest.TestCase):
    def test_salir_de_inmediato_cierra_la_sesion(self):
        falsa = SesionFalsa()
        salida = _correr_menu(["0"], falsa)
        self.assertIn("Hasta luego.", salida)
        self.assertTrue(falsa.cerrada)

    def test_muestra_y_selecciona_los_seis_grupos(self):
        for recurso, numero in NUMERO_GRUPO.items():
            with self.subTest(recurso=recurso):
                salida = _correr_menu([numero, "6", "0"], SesionFalsa())
                self.assertIn(f"=== Operaciones de {recurso} ===", salida)

    def test_opcion_de_grupo_invalida(self):
        for entrada in ("9", "²", "x"):
            with self.subTest(entrada=entrada):
                salida = _correr_menu([entrada, "0"], SesionFalsa())
                self.assertIn("Opción inválida", salida)

    def test_opcion_de_operacion_invalida(self):
        salida = _correr_menu(["1", "9", "6", "0"], SesionFalsa())
        self.assertIn("Opción inválida", salida)

    def test_id_fuera_de_rango_vuelve_a_pedir(self):
        falsa = SesionFalsa()
        salida = _correr_menu(["1", "2", "150", "7", "6", "0"], falsa)
        self.assertIn("Ingrese un número entero entre 1 y 100.", salida)
        self.assertEqual(falsa.llamadas, [("GET", URLS["posts"] + "/7", None)])

    def test_correo_invalido_vuelve_a_pedir_el_campo(self):
        falsa = SesionFalsa()
        entradas = ["2", "3", "1", "Ana", "correo-malo", "ana@example.com", "Texto", "6", "0"]
        salida = _correr_menu(entradas, falsa)
        self.assertIn("email no tiene un formato válido", salida)
        self.assertEqual(falsa.llamadas[0][2]["email"], "ana@example.com")

    def test_respuesta_no_booleana_vuelve_a_pedir(self):
        falsa = SesionFalsa()
        salida = _correr_menu(["5", "3", "1", "Tarea", "tal vez", "s", "6", "0"], falsa)
        self.assertIn("Responda s o n.", salida)
        self.assertIs(falsa.llamadas[0][2]["completed"], True)

    def test_put_sin_cambios_no_llama_a_la_api(self):
        falsa = SesionFalsa()
        salida = _correr_menu(["1", "4", "7", "", "", "", "6", "0"], falsa)
        self.assertIn("No se indicó ningún cambio.", salida)
        self.assertEqual(falsa.llamadas, [])

    def test_alta_de_usuario_pregunta_ingresar_no_modificar(self):
        # Las preguntas llegan a input(); se comprueba el texto que se les pasó.
        with patch("builtins.input", side_effect=["6", "3", "A", "b", "a@b.cl", "n", "", "", "n", "6", "0"]) as entrada, \
                patch.object(sesion, "servicio", _servicio(SesionFalsa())), \
                contextlib.redirect_stdout(io.StringIO()):
            menu_api.menu_principal()
        preguntas = [c.args[0] for c in entrada.call_args_list]
        self.assertIn("¿Ingresar Dirección? (s/n): ", preguntas)
        self.assertFalse(any("Modificar" in p for p in preguntas))

    def test_error_http_se_informa_y_el_menu_sigue(self):
        falsa = SesionFalsa(respuesta_fija=respuesta(404, {}))
        salida = _correr_menu(["1", "2", "7", "6", "0"], falsa)
        self.assertIn("Error: No se encontró el recurso solicitado (HTTP 404).", salida)
        self.assertIn("Hasta luego.", salida)
        self.assertTrue(falsa.cerrada)

    def test_delete_sin_contenido_avisa(self):
        salida = _correr_menu(["1", "5", "7", "6", "0"], SesionFalsa(respuesta_fija=respuesta(200, {})))
        self.assertIn("Publicación 7 eliminada.", salida)
        self.assertNotIn("Error", salida)

    def test_timeout_se_muestra_como_error(self):
        salida = _correr_menu(["1", "1", "6", "0"], SesionFalsa(fallo=requests.Timeout()))
        self.assertIn("Error: Tiempo de espera agotado", salida)

    def test_entrada_cerrada_sale_limpio(self):
        falsa = SesionFalsa()
        salida = _correr_menu(["1", EOFError()], falsa)
        self.assertIn("Hasta luego", salida)
        self.assertTrue(falsa.cerrada)

    def test_ctrl_c_sale_limpio(self):
        falsa = SesionFalsa()
        salida = _correr_menu(["1", KeyboardInterrupt()], falsa)
        self.assertIn("Hasta luego", salida)
        self.assertTrue(falsa.cerrada)


class TestFormularios(unittest.TestCase):
    def test_pedir_id_repite_hasta_un_valor_valido(self):
        with patch("builtins.input", side_effect=["abc", "0", "101", "100"]), \
                contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(pedir_id("posts"), 100)


if __name__ == "__main__":
    unittest.main()
