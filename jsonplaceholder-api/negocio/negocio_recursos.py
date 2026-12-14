from auxiliares.urls import URLS
from auxiliares.validaciones import validar_datos, validar_id, validar_recurso
from negocio.cliente_api import ClienteAPI

class ServicioRecursos:
    def __init__(self, cliente=None):
        self.cliente = cliente or ClienteAPI()

    def obtener_todos(self, recurso):
        validar_recurso(recurso)
        return self.cliente.solicitar("GET", URLS[recurso])

    def obtener_por_id(self, recurso, identificador):
        validar_recurso(recurso)
        return self.cliente.solicitar("GET", f"{URLS[recurso]}/{validar_id(identificador)}")

    def crear(self, recurso, datos):
        validar_datos(recurso, datos)
        return self.cliente.solicitar("POST", URLS[recurso], datos)

    def actualizar(self, recurso, identificador, datos):
        validar_recurso(recurso)
        identificador = validar_id(identificador)
        validar_datos(recurso, datos, parcial=True)
        if not datos:
            raise ValueError("Debe indicar al menos un campo para actualizar.")
        return self.cliente.solicitar("PUT", f"{URLS[recurso]}/{identificador}", datos)

    def eliminar(self, recurso, identificador):
        validar_recurso(recurso)
        return self.cliente.solicitar("DELETE", f"{URLS[recurso]}/{validar_id(identificador)}")
