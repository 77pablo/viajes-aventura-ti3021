import requests

class ErrorAPI(RuntimeError):
    """Error controlado de comunicación con la API."""

class ClienteAPI:
    def __init__(self, timeout=10, session=None):
        self.timeout = timeout
        self.session = session or requests.Session()

    def solicitar(self, metodo, url, datos=None):
        try:
            respuesta = self.session.request(metodo, url, json=datos, timeout=self.timeout)
            respuesta.raise_for_status()
        except requests.Timeout as exc:
            raise ErrorAPI("Tiempo de espera agotado al consultar la API.") from exc
        except requests.ConnectionError as exc:
            raise ErrorAPI("No fue posible conectar con JSONPlaceholder.") from exc
        except requests.HTTPError as exc:
            codigo = exc.response.status_code if exc.response is not None else "?"
            if codigo == 404:
                raise ErrorAPI("No se encontró el recurso solicitado (HTTP 404).") from exc
            raise ErrorAPI(f"La API respondió con error HTTP {codigo}.") from exc
        except requests.RequestException as exc:
            raise ErrorAPI(f"Error de comunicación: {exc}") from exc
        if respuesta.status_code == 204 or not respuesta.content:
            return None
        try:
            return respuesta.json()
        except ValueError as exc:
            raise ErrorAPI("La API devolvió JSON inválido.") from exc

    def cerrar(self):
        self.session.close()
