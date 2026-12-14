"""Sesión HTTP falsa que imita a JSONPlaceholder, para probar sin Internet."""
import json

import requests

from auxiliares.urls import BASE_URL
from tests.datos_prueba import EJEMPLOS


def respuesta(codigo=200, cuerpo=None, texto=None):
    """Construye una respuesta HTTP real de requests."""
    r = requests.Response()
    r.status_code = codigo
    r.reason = "prueba"
    r.url = BASE_URL
    r.encoding = "utf-8"
    if texto is not None:
        r._content = texto.encode("utf-8")
    elif cuerpo is not None:
        r._content = json.dumps(cuerpo).encode("utf-8")
    else:
        r._content = b""
    return r


class SesionFalsa:
    """Registra cada llamada y responde como JSONPlaceholder.

    respuesta_fija: si se indica, se devuelve siempre (para probar errores HTTP o JSON).
    fallo: si se indica, se lanza esa excepción en cada llamada (timeout, conexión...).
    """

    def __init__(self, respuesta_fija=None, fallo=None):
        self.llamadas = []
        self.cerrada = False
        self._respuesta_fija = respuesta_fija
        self._fallo = fallo

    def request(self, metodo, url, json=None, timeout=None):
        self.llamadas.append((metodo, url, json))
        if self._fallo is not None:
            raise self._fallo
        if self._respuesta_fija is not None:
            return self._respuesta_fija
        recurso, _, identificador = url[len(BASE_URL) + 1:].partition("/")
        if metodo == "GET" and not identificador:
            return respuesta(200, [EJEMPLOS[recurso]])
        if metodo == "GET":
            return respuesta(200, {**EJEMPLOS[recurso], "id": int(identificador)})
        if metodo == "POST":
            return respuesta(201, {**json, "id": 101})
        if metodo == "PUT":
            return respuesta(200, {**EJEMPLOS[recurso], **json, "id": int(identificador)})
        return respuesta(200, {})

    def close(self):
        self.cerrada = True
