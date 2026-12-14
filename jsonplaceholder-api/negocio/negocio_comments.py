"""Funciones CRUD del recurso comments."""
from negocio.negocio_recursos import ServicioRecursos

_servicio = ServicioRecursos()

def get_comments():
    return _servicio.obtener_todos("comments")

def get_comment_by_id(identificador):
    return _servicio.obtener_por_id("comments", identificador)

def create_comment(datos):
    return _servicio.crear("comments", datos)

def update_comment(identificador, datos):
    return _servicio.actualizar("comments", identificador, datos)

def delete_comment(identificador):
    return _servicio.eliminar("comments", identificador)
