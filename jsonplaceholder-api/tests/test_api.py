"""Pruebas unitarias de la API JSONPlaceholder.

No usan Internet: la sesión HTTP se reemplaza por un Mock que devuelve
objetos requests.Response construidos aquí. Así se prueban de verdad el
cliente, el servicio CRUD, los módulos por recurso, las validaciones y el menú.

Ejecutar desde la carpeta jsonplaceholder-api:
    python -m unittest discover -s tests -v
"""
import contextlib
import io
import json
import unittest
from unittest.mock import Mock, patch

import requests

from auxiliares.recursos import CAMPOS, OBLIGATORIOS
from auxiliares.urls import URLS
from auxiliares.validaciones import ValidacionError, validar_datos, validar_id
from negocio import (
    negocio_albums,
    negocio_comments,
    negocio_photos,
    negocio_posts,
    negocio_todos,
    negocio_users,
)
from negocio.cliente_api import ClienteAPI, ErrorAPI
from negocio.negocio_recursos import ServicioRecursos
from presentación import menu_api
from tests.datos_prueba import CAMPOS_PUT, CUERPOS, DIRECCION, EJEMPLOS, EMPRESA

RECURSOS = ("posts", "comments", "albums", "photos", "todos", "users")

# Para cada recurso: módulo de negocio y sus cinco funciones públicas.
MODULOS = {
    "posts": (negocio_posts, "get_posts", "get_post_by_id", "create_post", "update_post", "delete_post"),
    "comments": (negocio_comments, "get_comments", "get_comment_by_id", "create_comment", "update_comment", "delete_comment"),
    "albums": (negocio_albums, "get_albums", "get_album_by_id", "create_album", "update_album", "delete_album"),
    "photos": (negocio_photos, "get_photos", "get_photo_by_id", "create_photo", "update_photo", "delete_photo"),
    "todos": (negocio_todos, "get_todos", "get_todo_by_id", "create_todo", "update_todo", "delete_todo"),
    "users": (negocio_users, "get_users", "get_user_by_id", "create_user", "update_user", "delete_user"),
}


def respuesta(codigo=200, cuerpo=None, texto=None):
    """Construye una respuesta HTTP real de requests (no un Mock)."""
    r = requests.Response()
    r.status_code = codigo
    r.reason = "prueba"
    r.url = "https://jsonplaceholder.test"
    r.encoding = "utf-8"
    if texto is not None:
        r._content = texto.encode("utf-8")
    elif cuerpo is not None:
        r._content = json.dumps(cuerpo).encode("utf-8")
    else:
        r._content = b""
    return r


def servicio_con(respuesta_http=None, error=None):
    """Devuelve (ServicioRecursos, sesion_simulada) listo para usar."""
    sesion = Mock(spec=requests.Session)
    if error is not None:
        sesion.request.side_effect = error
    else:
        sesion.request.return_value = respuesta_http
    return ServicioRecursos(ClienteAPI(session=sesion)), sesion


class TestUrls(unittest.TestCase):
    def test_seis_recursos_con_url_oficial(self):
        self.assertEqual(set(URLS), set(RECURSOS))
        for recurso in RECURSOS:
            with self.subTest(recurso=recurso):
                self.assertEqual(URLS[recurso], f"https://jsonplaceholder.typicode.com/{recurso}")


class TestTreintaOperaciones(unittest.TestCase):
    """Las 6 x 5 = 30 combinaciones recurso/operación, a través de los módulos de negocio."""

    def test_son_treinta_combinaciones(self):
        self.assertEqual(len(MODULOS) * 5, 30)

    def test_cada_operacion_envia_metodo_url_y_cuerpo_correctos(self):
        for recurso, (modulo, listar, obtener, crear, actualizar, eliminar) in MODULOS.items():
            base = URLS[recurso]
            ejemplo = EJEMPLOS[recurso]
            cuerpo_post = CUERPOS[recurso]
            cuerpo_put = CAMPOS_PUT[recurso]
            casos = [
                ("GET todos", lambda: getattr(modulo, listar)(), "GET", base, None, 200, [ejemplo]),
                ("GET por ID", lambda: getattr(modulo, obtener)(7), "GET", f"{base}/7", None, 200, ejemplo),
                ("POST", lambda: getattr(modulo, crear)(cuerpo_post), "POST", base, cuerpo_post, 201,
                 {**cuerpo_post, "id": 101}),
                ("PUT", lambda: getattr(modulo, actualizar)(1, cuerpo_put), "PUT", f"{base}/1", cuerpo_put, 200,
                 {**ejemplo, **cuerpo_put}),
                ("DELETE", lambda: getattr(modulo, eliminar)(1), "DELETE", f"{base}/1", None, 200, {}),
            ]
            for etiqueta, ejecutar, metodo, url, cuerpo, codigo, esperado in casos:
                with self.subTest(recurso=recurso, operacion=etiqueta):
                    servicio, sesion = servicio_con(respuesta(codigo, esperado))
                    with patch.object(modulo, "_servicio", servicio):
                        resultado = ejecutar()
                    self.assertEqual(resultado, esperado)
                    sesion.request.assert_called_once_with(metodo, url, json=cuerpo, timeout=10)

    def test_operaciones_sin_contenido_devuelven_none(self):
        for recurso, (modulo, _, _, _, _, eliminar) in MODULOS.items():
            with self.subTest(recurso=recurso, codigo=204):
                servicio, _ = servicio_con(respuesta(204))
                with patch.object(modulo, "_servicio", servicio):
                    self.assertIsNone(getattr(modulo, eliminar)(1))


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

    def test_put_usa_el_id_validado_no_el_texto_original(self):
        self.servicio.actualizar("posts", " 3 ", {"title": "x"})
        self.cliente.solicitar.assert_called_once_with("PUT", URLS["posts"] + "/3", {"title": "x"})

    def test_put_rechaza_id_decimal_sin_llamar_a_la_api(self):
        with self.assertRaises(ValidacionError):
            self.servicio.actualizar("posts", 2.9, {"title": "x"})
        self.cliente.solicitar.assert_not_called()

    def test_put_sin_campos_no_llama_a_la_api(self):
        with self.assertRaises(ValueError):
            self.servicio.actualizar("posts", 1, {})
        self.cliente.solicitar.assert_not_called()

    def test_ids_invalidos_no_llaman_a_la_api(self):
        for metodo, args in (
            (self.servicio.obtener_por_id, ("posts", 0)),
            (self.servicio.eliminar, ("posts", -1)),
            (self.servicio.eliminar, ("posts", True)),
        ):
            with self.subTest(args=args):
                with self.assertRaises(ValidacionError):
                    metodo(*args)
        self.cliente.solicitar.assert_not_called()

    def test_recurso_desconocido_en_todas_las_operaciones(self):
        operaciones = (
            lambda: self.servicio.obtener_todos("invalid"),
            lambda: self.servicio.obtener_por_id("invalid", 1),
            lambda: self.servicio.crear("invalid", {"a": 1}),
            lambda: self.servicio.actualizar("invalid", 1, {"a": 1}),
            lambda: self.servicio.eliminar("invalid", 1),
        )
        for operacion in operaciones:
            with self.assertRaises(ValidacionError):
                operacion()
        self.cliente.solicitar.assert_not_called()

    def test_post_con_id_se_rechaza(self):
        with self.assertRaises(ValidacionError):
            self.servicio.crear("posts", {**CUERPOS["posts"], "id": 5})
        self.cliente.solicitar.assert_not_called()


class TestValidaciones(unittest.TestCase):
    def test_ids_validos(self):
        self.assertEqual(validar_id(1), 1)
        self.assertEqual(validar_id("7"), 7)
        self.assertEqual(validar_id(" 12 "), 12)

    def test_ids_invalidos(self):
        for valor in (0, -1, True, False, 2.9, 3.0, "abc", "", "   ", "1e3", "-2", "3.5", None, [1]):
            with self.subTest(valor=valor):
                with self.assertRaises(ValidacionError):
                    validar_id(valor)

    def test_cuerpo_valido_de_cada_recurso(self):
        for recurso in RECURSOS:
            with self.subTest(recurso=recurso):
                self.assertEqual(validar_datos(recurso, CUERPOS[recurso]), CUERPOS[recurso])

    def test_campos_obligatorios_de_cada_recurso(self):
        for recurso in RECURSOS:
            for campo in OBLIGATORIOS[recurso]:
                with self.subTest(recurso=recurso, quitado=campo):
                    datos = {k: v for k, v in CUERPOS[recurso].items() if k != campo}
                    with self.assertRaises(ValidacionError):
                        validar_datos(recurso, datos)

    def test_campos_no_permitidos(self):
        for recurso in RECURSOS:
            with self.subTest(recurso=recurso):
                with self.assertRaises(ValidacionError):
                    validar_datos(recurso, {**CUERPOS[recurso], "campo_inventado": 1})

    def test_referencias_enteros_positivos(self):
        casos = (("posts", "userId"), ("comments", "postId"), ("albums", "userId"), ("photos", "albumId"),
                 ("todos", "userId"))
        for recurso, campo in casos:
            for valor in ("1", 0, -3, 1.5, True):
                with self.subTest(recurso=recurso, campo=campo, valor=valor):
                    with self.assertRaises(ValidacionError):
                        validar_datos(recurso, {**CUERPOS[recurso], campo: valor})

    def test_textos_no_vacios(self):
        for valor in ("", "   ", None, 5, ["x"]):
            with self.subTest(valor=valor):
                with self.assertRaises(ValidacionError):
                    validar_datos("posts", {**CUERPOS["posts"], "title": valor})

    def test_completed_debe_ser_booleano(self):
        for valor in ("false", 0, 1, None, "true"):
            with self.subTest(valor=valor):
                with self.assertRaises(ValidacionError):
                    validar_datos("todos", {**CUERPOS["todos"], "completed": valor})
        self.assertEqual(validar_datos("todos", {**CUERPOS["todos"], "completed": True})["completed"], True)

    def test_email_con_formato(self):
        with self.assertRaises(ValidacionError):
            validar_datos("comments", {**CUERPOS["comments"], "email": "no-es-correo"})
        with self.assertRaises(ValidacionError):
            validar_datos("users", {**CUERPOS["users"], "email": "a@b"})
        self.assertTrue(validar_datos("comments", {**CUERPOS["comments"], "email": "x@y.cl"}))

    def test_urls_de_fotos(self):
        for campo in ("url", "thumbnailUrl"):
            for valor in ("ftp://archivo.png", "ejemplo.com/foto.png", "https://", "sin esquema"):
                with self.subTest(campo=campo, valor=valor):
                    with self.assertRaises(ValidacionError):
                        validar_datos("photos", {**CUERPOS["photos"], campo: valor})
            self.assertTrue(validar_datos("photos", {**CUERPOS["photos"], campo: "https://ejemplo.com/a.png"}))

    def test_website_admite_dominio_sin_esquema_como_jsonplaceholder(self):
        self.assertTrue(validar_datos("users", {**CUERPOS["users"], "website": "hildegard.org"}))
        self.assertTrue(validar_datos("users", {**CUERPOS["users"], "website": "https://ejemplo.org/a"}))
        with self.assertRaises(ValidacionError):
            validar_datos("users", {**CUERPOS["users"], "website": "no es un dominio"})

    def test_users_address_y_company_estructura_real(self):
        self.assertTrue(validar_datos("users", CUERPOS["users"]))
        casos = {
            "address como texto": {"address": "Temuco"},
            "address vacio": {"address": {}},
            "address con campo desconocido": {"address": {**DIRECCION, "zip": "1"}},
            "address con valor no texto": {"address": {**DIRECCION, "city": 5}},
            "geo con lat no numerica": {"address": {**DIRECCION, "geo": {"lat": "abc", "lng": "1"}}},
            "geo con campo desconocido": {"address": {**DIRECCION, "geo": {"lat": "1", "alt": "2"}}},
            "geo no objeto": {"address": {**DIRECCION, "geo": "1,2"}},
            "company como texto": {"company": "Romaguera"},
            "company con campo desconocido": {"company": {**EMPRESA, "motto": "x"}},
            "company con valor no texto": {"company": {**EMPRESA, "name": None}},
        }
        for etiqueta, cambio in casos.items():
            with self.subTest(caso=etiqueta):
                with self.assertRaises(ValidacionError):
                    validar_datos("users", {**CUERPOS["users"], **cambio})

    def test_users_admite_subconjunto_de_campos_anidados(self):
        datos = {**CUERPOS["users"], "address": {"city": "Temuco"}, "company": {"name": "Ejemplo"}}
        self.assertTrue(validar_datos("users", datos))

    def test_parcial_para_put(self):
        self.assertEqual(validar_datos("todos", {"completed": True}, parcial=True), {"completed": True})
        with self.assertRaises(ValidacionError):
            validar_datos("todos", {"completed": "si"}, parcial=True)
        self.assertEqual(validar_datos("posts", {"userId": 1}, parcial=True), {"userId": 1})
        with self.assertRaises(ValidacionError):
            validar_datos("posts", {"title": ""}, parcial=True)


class TestClienteAPI(unittest.TestCase):
    def test_204_devuelve_none(self):
        servicio, sesion = servicio_con(respuesta(204))
        self.assertIsNone(servicio.eliminar("posts", 1))

    def test_respuesta_200_sin_contenido_devuelve_none(self):
        servicio, _ = servicio_con(respuesta(200))
        self.assertIsNone(servicio.obtener_todos("posts"))

    def test_json_invalido_se_informa(self):
        servicio, _ = servicio_con(respuesta(200, texto="<html>no es json</html>"))
        with self.assertRaisesRegex(ErrorAPI, "JSON inválido"):
            servicio.obtener_todos("posts")

    def test_timeout_se_informa(self):
        servicio, _ = servicio_con(error=requests.Timeout("lento"))
        with self.assertRaisesRegex(ErrorAPI, "Tiempo de espera"):
            servicio.obtener_todos("posts")

    def test_error_de_conexion_se_informa(self):
        servicio, _ = servicio_con(error=requests.ConnectionError("sin red"))
        with self.assertRaisesRegex(ErrorAPI, "No fue posible conectar"):
            servicio.obtener_todos("posts")

    def test_otro_error_de_requests_se_envuelve(self):
        servicio, _ = servicio_con(error=requests.RequestException("raro"))
        with self.assertRaisesRegex(ErrorAPI, "Error de comunicación"):
            servicio.obtener_todos("posts")

    def test_404_mensaje_claro(self):
        servicio, _ = servicio_con(respuesta(404, {}))
        with self.assertRaisesRegex(ErrorAPI, "No se encontró.*404"):
            servicio.obtener_por_id("posts", 999)

    def test_500_se_informa_con_codigo(self):
        servicio, _ = servicio_con(respuesta(500, {}))
        with self.assertRaisesRegex(ErrorAPI, "HTTP 500"):
            servicio.crear("posts", CUERPOS["posts"])

    def test_errores_inesperados_no_se_ocultan(self):
        servicio, _ = servicio_con(error=KeyError("bug interno"))
        with self.assertRaises(KeyError):
            servicio.obtener_todos("posts")

    def test_timeout_configurable_llega_a_la_sesion(self):
        sesion = Mock(spec=requests.Session)
        sesion.request.return_value = respuesta(200, [])
        ClienteAPI(timeout=3, session=sesion).solicitar("GET", "https://jsonplaceholder.test/posts")
        sesion.request.assert_called_once_with("GET", "https://jsonplaceholder.test/posts", json=None, timeout=3)

    def test_cerrar_cierra_la_sesion(self):
        servicio, sesion = servicio_con(respuesta(200, []))
        servicio.cliente.cerrar()
        sesion.close.assert_called_once()


class TestMenu(unittest.TestCase):
    """Recorre el menú con entradas simuladas. Nunca lee el teclado real."""

    def correr(self, entradas, servicio=None):
        servicio = servicio or Mock()
        salida = io.StringIO()
        with patch("builtins.input", side_effect=entradas), \
                patch.object(menu_api, "ServicioRecursos", return_value=servicio), \
                contextlib.redirect_stdout(salida):
            menu_api.menu_principal()
        return salida.getvalue(), servicio

    def test_salir_de_inmediato_cierra_la_sesion(self):
        salida, servicio = self.correr(["0"])
        self.assertIn("Hasta luego.", salida)
        servicio.cliente.cerrar.assert_called_once()

    def test_muestra_y_selecciona_los_seis_recursos(self):
        for indice, recurso in enumerate(CAMPOS, 1):
            with self.subTest(recurso=recurso):
                salida, _ = self.correr([str(indice), "0", "0"])
                self.assertIn(f"--- {recurso.upper()} ---", salida)

    def test_get_todos_y_volver(self):
        servicio = Mock()
        servicio.obtener_todos.return_value = [{"id": 1, "title": "x"}]
        salida, _ = self.correr(["1", "1", "0", "0"], servicio)
        servicio.obtener_todos.assert_called_once_with("posts")
        self.assertIn('"id": 1', salida)

    def test_opcion_de_recurso_invalida(self):
        salida, _ = self.correr(["9", "²", "0"])
        self.assertEqual(salida.count("Opción inválida"), 2)

    def test_operacion_invalida(self):
        salida, _ = self.correr(["1", "9", "0", "0"])
        self.assertIn("Operación inválida", salida)

    def test_post_con_json_invalido_no_llama_al_servicio(self):
        salida, servicio = self.correr(["1", "3", "{sin comillas", "0", "0"])
        self.assertIn("JSON inválido", salida)
        servicio.crear.assert_not_called()

    def test_post_envia_el_objeto(self):
        servicio = Mock()
        servicio.crear.return_value = {"id": 101}
        self.correr(["1", "3", json.dumps(CUERPOS["posts"]), "0", "0"], servicio)
        servicio.crear.assert_called_once_with("posts", CUERPOS["posts"])

    def test_json_que_no_es_objeto(self):
        salida, servicio = self.correr(["1", "3", "[1, 2]", "0", "0"])
        self.assertIn("Debe ingresar un objeto JSON", salida)
        servicio.crear.assert_not_called()

    def test_id_invalido_con_servicio_real_no_consulta_la_red(self):
        servicio, sesion = servicio_con(respuesta(200, {}))
        salida, _ = self.correr(["1", "2", "2.9", "0", "0"], servicio)
        self.assertIn("Error: El ID debe ser un entero positivo.", salida)
        sesion.request.assert_not_called()

    def test_error_http_se_informa_y_el_menu_sigue(self):
        servicio, sesion = servicio_con(respuesta(404, {}))
        salida, _ = self.correr(["1", "2", "99", "0", "0"], servicio)
        self.assertIn("Error: No se encontró el recurso solicitado (HTTP 404).", salida)
        self.assertIn("Hasta luego.", salida)
        sesion.close.assert_called_once()

    def test_delete_sin_contenido_avisa_en_vez_de_mostrar_null(self):
        servicio, _ = servicio_con(respuesta(200, {}))
        salida, _ = self.correr(["1", "5", "1", "0", "0"], servicio)
        self.assertIn("La API no devolvió contenido", salida)
        self.assertNotIn("null", salida)

    def test_entrada_cerrada_sale_limpio(self):
        salida, servicio = self.correr(["1", EOFError()])
        self.assertIn("Hasta luego", salida)
        servicio.cliente.cerrar.assert_called_once()

    def test_ctrl_c_sale_limpio(self):
        salida, servicio = self.correr(["1", KeyboardInterrupt()])
        self.assertIn("Hasta luego", salida)
        servicio.cliente.cerrar.assert_called_once()


if __name__ == "__main__":
    unittest.main()
