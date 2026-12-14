"""Interacción con el usuario para el recurso users (incluye objetos anidados)."""
from negocio import negocio_users as negocio
from presentación.formularios import (
    AVISO_SIMULADO,
    Campo,
    mostrar_resultado,
    mostrar_tabla,
    pedir_campos,
    pedir_id,
)

RECURSO = "users"
ENCABEZADOS = [
    ("Id", "id"),
    ("Nombre", "name"),
    ("Usuario", "username"),
    ("Email", "email"),
    ("Ciudad", "address.city"),
    ("Empresa", "company.name"),
]
CAMPOS = (
    Campo("name", "Nombre completo"),
    Campo("username", "Nombre de usuario"),
    Campo("email", "Correo electrónico"),
    Campo(
        "address",
        "Dirección",
        tipo="objeto",
        obligatorio=False,
        subcampos=(
            Campo("street", "Calle"),
            Campo("suite", "Depto. u oficina"),
            Campo("city", "Ciudad"),
            Campo("zipcode", "Código postal"),
            Campo(
                "geo",
                "Coordenadas",
                tipo="objeto",
                subcampos=(Campo("lat", "Latitud (ej. -37.3159)"), Campo("lng", "Longitud (ej. 81.1496)")),
            ),
        ),
    ),
    Campo("phone", "Teléfono", obligatorio=False),
    Campo("website", "Sitio web (dominio, ej. ejemplo.org)", obligatorio=False),
    Campo(
        "company",
        "Empresa",
        tipo="objeto",
        obligatorio=False,
        subcampos=(
            Campo("name", "Nombre de la empresa"),
            Campo("catchPhrase", "Frase de la empresa"),
            Campo("bs", "Rubro o descripción"),
        ),
    ),
)


def obtener_todos():
    mostrar_tabla(ENCABEZADOS, negocio.get_users())


def obtener_por_id():
    mostrar_tabla(ENCABEZADOS, negocio.get_user_by_id(pedir_id(RECURSO)))


def crear():
    datos = pedir_campos(CAMPOS)
    mostrar_resultado(negocio.create_user(datos), ENCABEZADOS, "Usuario creado.")
    print(AVISO_SIMULADO)


def actualizar():
    identificador = pedir_id(RECURSO)
    datos = pedir_campos(CAMPOS, parcial=True)
    if not datos:
        print("No se indicó ningún cambio.")
        return
    mostrar_resultado(negocio.update_user(identificador, datos), ENCABEZADOS, "Usuario actualizado.")
    print(AVISO_SIMULADO)


def eliminar():
    identificador = pedir_id(RECURSO)
    negocio.delete_user(identificador)
    print(f"Usuario {identificador} eliminado.")
    print(AVISO_SIMULADO)
