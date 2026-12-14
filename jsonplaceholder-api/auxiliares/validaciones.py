from auxiliares.recursos import CAMPOS, OBLIGATORIOS

class ValidacionError(ValueError):
    pass

def validar_recurso(recurso):
    if recurso not in CAMPOS:
        raise ValidacionError(f"Recurso no válido: {recurso}")
    return recurso

def validar_id(valor):
    if isinstance(valor, bool):
        raise ValidacionError("El ID debe ser un entero positivo.")
    try:
        numero = int(valor)
    except (TypeError, ValueError) as exc:
        raise ValidacionError("El ID debe ser un entero positivo.") from exc
    if numero <= 0:
        raise ValidacionError("El ID debe ser mayor que cero.")
    return numero

def validar_datos(recurso, datos, parcial=False):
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
        if campo in ("userId", "postId", "albumId"):
            if isinstance(valor, bool) or not isinstance(valor, int) or valor <= 0:
                raise ValidacionError(f"{campo} debe ser un entero positivo.")
        elif campo == "completed":
            if not isinstance(valor, bool):
                raise ValidacionError("completed debe ser booleano (true/false).")
        elif campo in ("address", "company"):
            if not isinstance(valor, dict):
                raise ValidacionError(f"{campo} debe ser un objeto JSON.")
        elif not isinstance(valor, str) or not valor.strip():
            raise ValidacionError(f"{campo} debe ser texto no vacío.")
    return datos
