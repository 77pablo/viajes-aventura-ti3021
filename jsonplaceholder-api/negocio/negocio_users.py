"""Funciones CRUD del recurso users."""
from negocio.negocio_recursos import ServicioRecursos

_servicio = ServicioRecursos()

def get_users():
    return _servicio.obtener_todos("users")

def get_user_by_id(identificador):
    return _servicio.obtener_por_id("users", identificador)

def create_user(datos):
    return _servicio.crear("users", datos)

def update_user(identificador, datos):
    return _servicio.actualizar("users", identificador, datos)

def delete_user(identificador):
    return _servicio.eliminar("users", identificador)
