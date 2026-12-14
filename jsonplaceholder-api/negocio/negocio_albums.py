"""Funciones CRUD del recurso albums."""
from negocio.negocio_recursos import ServicioRecursos

_servicio = ServicioRecursos()

def get_albums():
    return _servicio.obtener_todos("albums")

def get_album_by_id(identificador):
    return _servicio.obtener_por_id("albums", identificador)

def create_album(datos):
    return _servicio.crear("albums", datos)

def update_album(identificador, datos):
    return _servicio.actualizar("albums", identificador, datos)

def delete_album(identificador):
    return _servicio.eliminar("albums", identificador)
