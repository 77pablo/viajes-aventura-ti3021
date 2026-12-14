import re

from auxiliares.recursos import CAMPOS, OBLIGATORIOS


class ValidacionError(ValueError):
    """Dato de entrada no válido. Se muestra al usuario tal cual."""


# Formatos simples: validan la forma del dato, no su existencia real.
_EMAIL = re.compile(r"[^@\s]+@[^@\s]+\.[^@\s]+")
_URL = re.compile(r"https?://[^\s/]+\S*")
# JSONPlaceholder guarda "website" como dominio sin esquema (p. ej. "hildegard.org").
_DOMINIO = re.compile(r"(https?://)?[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)+(/\S*)?")
_DIGITOS = re.compile(r"[0-9]+")

# Estructura real de los objetos anidados de users en JSONPlaceholder.
CAMPOS_DIRECCION = {"street", "suite", "city", "zipcode", "geo"}
CAMPOS_GEO = {"lat", "lng"}
CAMPOS_EMPRESA = {"name", "catchPhrase", "bs"}

REFERENCIAS = ("userId", "postId", "albumId")


def validar_recurso(recurso):
    if recurso not in CAMPOS:
        raise ValidacionError(f"Recurso no válido: {recurso}")
    return recurso


def validar_id(valor):
    """Devuelve el ID como entero positivo o lanza ValidacionError.

    Acepta int o texto de solo dígitos (con espacios alrededor). Rechaza
    booleanos, decimales (2.9), notación científica, signos y vacíos.
    """
    mensaje = "El ID debe ser un entero positivo."
    if isinstance(valor, bool):
        raise ValidacionError(mensaje)
    if isinstance(valor, int):
        numero = valor
    elif isinstance(valor, str) and _DIGITOS.fullmatch(valor.strip()):
        numero = int(valor.strip())
    else:
        raise ValidacionError(mensaje)
    if numero <= 0:
        raise ValidacionError("El ID debe ser mayor que cero.")
    return numero


def _entero_referencia(campo, valor):
    if isinstance(valor, bool) or not isinstance(valor, int) or valor <= 0:
        raise ValidacionError(f"{campo} debe ser un entero positivo.")


def _texto(campo, valor):
    if not isinstance(valor, str) or not valor.strip():
        raise ValidacionError(f"{campo} debe ser texto no vacío.")


def _objeto(campo, valor, permitidos):
    if not isinstance(valor, dict):
        raise ValidacionError(f"{campo} debe ser un objeto JSON.")
    if not valor:
        raise ValidacionError(f"{campo} no puede estar vacío.")
    extra = set(valor) - permitidos
    if extra:
        raise ValidacionError(f"{campo}: campos no permitidos: {', '.join(sorted(extra))}")


def _direccion(valor):
    _objeto("address", valor, CAMPOS_DIRECCION)
    for campo, dato in valor.items():
        if campo == "geo":
            _objeto("address.geo", dato, CAMPOS_GEO)
            for coordenada, numero in dato.items():
                _texto(f"address.geo.{coordenada}", numero)
                try:
                    float(numero)
                except ValueError as exc:
                    raise ValidacionError(
                        f"address.geo.{coordenada} debe ser un número (p. ej. \"-37.3159\")."
                    ) from exc
        else:
            _texto(f"address.{campo}", dato)


def _empresa(valor):
    _objeto("company", valor, CAMPOS_EMPRESA)
    for campo, dato in valor.items():
        _texto(f"company.{campo}", dato)


def validar_datos(recurso, datos, parcial=False):
    """Valida un cuerpo para POST (parcial=False) o PUT (parcial=True)."""
    validar_recurso(recurso)
    if not isinstance(datos, dict):
        raise ValidacionError("Los datos deben ser un objeto/diccionario.")
    extra = set(datos) - CAMPOS[recurso]
    if extra:
        raise ValidacionError(f"Campos no permitidos: {', '.join(sorted(extra))}")
    faltan = OBLIGATORIOS[recurso] - set(datos)
    if faltan and not parcial:
        raise ValidacionError(f"Faltan campos obligatorios: {', '.join(sorted(faltan))}")
    for campo, valor in datos.items():
        if campo in REFERENCIAS:
            _entero_referencia(campo, valor)
        elif campo == "completed":
            if not isinstance(valor, bool):
                raise ValidacionError("completed debe ser booleano (true/false).")
        elif campo == "address":
            _direccion(valor)
        elif campo == "company":
            _empresa(valor)
        elif campo == "email":
            _texto(campo, valor)
            if not _EMAIL.fullmatch(valor.strip()):
                raise ValidacionError("email no tiene un formato válido (ejemplo: nombre@dominio.cl).")
        elif campo in ("url", "thumbnailUrl"):
            _texto(campo, valor)
            if not _URL.fullmatch(valor.strip()):
                raise ValidacionError(f"{campo} debe ser una URL http:// o https://.")
        elif campo == "website":
            _texto(campo, valor)
            if not _DOMINIO.fullmatch(valor.strip()):
                raise ValidacionError("website debe ser un dominio (ejemplo: ejemplo.org).")
        else:
            _texto(campo, valor)
    return datos
