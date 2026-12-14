"""Funciones CRUD del recurso todos."""
from negocio.negocio_recursos import ServicioRecursos

_servicio = ServicioRecursos()

def get_todos():
    return _servicio.obtener_todos("todos")

def get_todo_by_id(identificador):
    return _servicio.obtener_por_id("todos", identificador)

def create_todo(datos):
    return _servicio.crear("todos", datos)

def update_todo(identificador, datos):
    return _servicio.actualizar("todos", identificador, datos)

def delete_todo(identificador):
    return _servicio.eliminar("todos", identificador)
