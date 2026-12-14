"""Piezas comunes de la presentación: pedir datos al usuario y mostrar tablas."""
import re
from dataclasses import dataclass

from prettytable import HRuleStyle, PrettyTable

from auxiliares.recursos import RANGOS_ID
from auxiliares.validaciones import validar_campo

AVISO_SIMULADO = "Nota: JSONPlaceholder simula esta operación; el cambio no se guarda."

_SI = {"s", "si", "sí", "true", "1"}
_NO = {"n", "no", "false", "0"}
_ENTERO = re.compile(r"[0-9]+")


@dataclass(frozen=True)
class Campo:
    """Describe un campo que se pide al usuario.

    tipo: "texto", "entero", "booleano" u "objeto" (con subcampos).
    obligatorio: en POST, si es False el usuario puede dejarlo vacío.
    """

    campo: str
    etiqueta: str
    tipo: str = "texto"
    minimo: int | None = None
    maximo: int | None = None
    obligatorio: bool = True
    subcampos: tuple = ()


def _leer(mensaje):
    return input(mensaje).strip()


def pedir_si_no(mensaje):
    while True:
        respuesta = _leer(f"{mensaje} (s/n): ").lower()
        if respuesta in _SI:
            return True
        if respuesta in _NO:
            return False
        print("  Responda s o n.")


def pedir_id(recurso, etiqueta="ID"):
    """Pide un ID dentro del rango válido del recurso y lo devuelve como entero."""
    minimo, maximo = RANGOS_ID[recurso]
    while True:
        texto = _leer(f"{etiqueta} [{minimo}-{maximo}]: ")
        if _ENTERO.fullmatch(texto) and minimo <= int(texto) <= maximo:
            return int(texto)
        print(f"  Ingrese un número entero entre {minimo} y {maximo}.")


def _convertir(campo, texto):
    if campo.tipo == "entero":
        if not _ENTERO.fullmatch(texto) or not campo.minimo <= int(texto) <= campo.maximo:
            raise ValueError(f"Ingrese un número entero entre {campo.minimo} y {campo.maximo}.")
        return int(texto)
    if campo.tipo == "booleano":
        if texto.lower() in _SI:
            return True
        if texto.lower() in _NO:
            return False
        raise ValueError("Responda s o n.")
    return texto


def _pedir_valor(campo, parcial, verbo):
    if campo.tipo == "objeto":
        if not pedir_si_no(f"¿{verbo} {campo.etiqueta}?"):
            return None
        return pedir_campos(campo.subcampos, parcial=True, verbo=verbo) or None

    omitible = parcial or not campo.obligatorio
    sufijo = " (Enter para omitir)" if omitible else ""
    while True:
        texto = _leer(f"{campo.etiqueta}{sufijo}: ")
        if texto == "":
            if omitible:
                return None
            print("  Este campo es obligatorio.")
            continue
        try:
            valor = _convertir(campo, texto)
            validar_campo(campo.campo, valor)
            return valor
        except ValueError as exc:
            print(f"  {exc}")


def pedir_campos(definiciones, parcial=False, verbo=None):
    """Pide cada campo y devuelve solo los que se completaron.

    parcial=True (PUT): todos los campos son opcionales.
    verbo: palabra para preguntar por objetos anidados ("Ingresar" o "Modificar").
    """
    if verbo is None:
        verbo = "Modificar" if parcial else "Ingresar"
    datos = {}
    for definicion in definiciones:
        valor = _pedir_valor(definicion, parcial, verbo)
        if valor is not None:
            datos[definicion.campo] = valor
    return datos


def _leer_ruta(fila, ruta):
    valor = fila
    for parte in ruta.split("."):
        valor = valor.get(parte, "") if isinstance(valor, dict) else ""
    return valor


def mostrar_tabla(encabezados, filas):
    """Imprime una tabla. encabezados: lista de (título, ruta), con ruta como "campo" o "campo.subcampo"."""
    if isinstance(filas, dict):
        filas = [filas]
    if not filas:
        print("No hay registros para mostrar.")
        return
    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla.field_names = [titulo for titulo, _ in encabezados]
    tabla.max_width = {titulo: 30 for titulo, _ in encabezados}
    for fila in filas:
        tabla.add_row([_leer_ruta(fila, ruta) for _, ruta in encabezados])
    print(tabla)


def mostrar_resultado(resultado, encabezados, titulo):
    """Muestra el objeto devuelto por la API o avisa si no hubo contenido."""
    if isinstance(resultado, dict) and resultado:
        print(titulo)
        mostrar_tabla(encabezados, resultado)
    else:
        print(f"{titulo} La API no devolvió contenido.")
