"""Sesión HTTP compartida por todos los módulos de negocio."""
from negocio.negocio_recursos import ServicioRecursos

servicio = ServicioRecursos()


def cerrar():
    """Cierra la sesión HTTP. Se llama al salir de la aplicación."""
    servicio.cliente.cerrar()
