"""Funciones CRUD del recurso posts."""
from negocio.negocio_recursos import ServicioRecursos

_servicio = ServicioRecursos()

def get_posts():
    return _servicio.obtener_todos("posts")

def get_post_by_id(identificador):
    return _servicio.obtener_por_id("posts", identificador)

def create_post(datos):
    return _servicio.crear("posts", datos)

def update_post(identificador, datos):
    return _servicio.actualizar("posts", identificador, datos)

def delete_post(identificador):
    return _servicio.eliminar("posts", identificador)
