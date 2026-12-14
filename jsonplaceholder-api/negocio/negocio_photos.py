"""Funciones CRUD del recurso photos."""
from negocio.negocio_recursos import ServicioRecursos

_servicio = ServicioRecursos()

def get_photos():
    return _servicio.obtener_todos("photos")

def get_photo_by_id(identificador):
    return _servicio.obtener_por_id("photos", identificador)

def create_photo(datos):
    return _servicio.crear("photos", datos)

def update_photo(identificador, datos):
    return _servicio.actualizar("photos", identificador, datos)

def delete_photo(identificador):
    return _servicio.eliminar("photos", identificador)
