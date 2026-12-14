import unittest
from unittest.mock import Mock
from auxiliares.urls import URLS
from auxiliares.validaciones import ValidacionError
from negocio.negocio_recursos import ServicioRecursos
from negocio.cliente_api import ClienteAPI, ErrorAPI
import requests

class TestServicioRecursos(unittest.TestCase):
    def setUp(self):
        self.cliente = Mock()
        self.servicio = ServicioRecursos(self.cliente)

    def test_get_all_six_resources(self):
        for recurso, url in URLS.items():
            with self.subTest(recurso=recurso):
                self.servicio.obtener_todos(recurso)
                self.cliente.solicitar.assert_called_with("GET", url)
                self.cliente.reset_mock()

    def test_get_by_id(self):
        self.servicio.obtener_por_id("posts", 3)
        self.cliente.solicitar.assert_called_once_with("GET", URLS["posts"] + "/3")

    def test_create_post(self):
        datos = {"userId": 1, "title": "Título", "body": "Contenido"}
        self.servicio.crear("posts", datos)
        self.cliente.solicitar.assert_called_once_with("POST", URLS["posts"], datos)

    def test_update_todo_boolean(self):
        datos = {"completed": True}
        self.servicio.actualizar("todos", 2, datos)
        self.cliente.solicitar.assert_called_once_with("PUT", URLS["todos"] + "/2", datos)

    def test_delete_user(self):
        self.servicio.eliminar("users", 4)
        self.cliente.solicitar.assert_called_once_with("DELETE", URLS["users"] + "/4")

    def test_reject_invalid_id(self):
        with self.assertRaises(ValidacionError):
            self.servicio.obtener_por_id("posts", 0)

    def test_reject_unknown_resource(self):
        with self.assertRaises(ValidacionError):
            self.servicio.obtener_todos("invalid")

    def test_reject_missing_fields(self):
        with self.assertRaises(ValidacionError):
            self.servicio.crear("albums", {"title": "Vacaciones"})

    def test_reject_non_boolean_completed(self):
        with self.assertRaises(ValidacionError):
            self.servicio.crear("todos", {"userId": 1, "title": "Tarea", "completed": "false"})

    def test_reject_invalid_nested_user(self):
        with self.assertRaises(ValidacionError):
            self.servicio.crear("users", {"name": "Ana", "username": "ana", "email": "ana@example.com", "address": "Temuco"})

class TestClienteAPI(unittest.TestCase):
    def test_204_returns_none(self):
        session = Mock()
        response = Mock(status_code=204, content=b"")
        session.request.return_value = response
        self.assertIsNone(ClienteAPI(session=session).solicitar("DELETE", "https://example.test"))

    def test_http_error_is_wrapped(self):
        session = Mock()
        response = Mock()
        response.status_code = 404
        response.raise_for_status.side_effect = requests.HTTPError(response=response)
        session.request.return_value = response
        with self.assertRaises(ErrorAPI):
            ClienteAPI(session=session).solicitar("GET", "https://example.test")

if __name__ == "__main__":
    unittest.main()
