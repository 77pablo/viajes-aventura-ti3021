"""Comprobación manual de las 30 operaciones contra JSONPlaceholder REAL.

Requiere Internet. No forma parte de las pruebas automáticas (la CI no la ejecuta
porque depende de la red). Ejecutar desde la carpeta jsonplaceholder-api:

    py -m tests.verificar_en_vivo

Recuerde: POST, PUT y DELETE son simulados; la API no guarda los cambios.
Devuelve código 0 si todo coincide y 1 si alguna comprobación falla.
"""
import sys

from auxiliares.validaciones import ValidacionError
from negocio.cliente_api import ClienteAPI, ErrorAPI
from negocio.negocio_recursos import ServicioRecursos
from tests.datos_prueba import CAMPOS_PUT, CUERPOS

RECURSOS = ("posts", "comments", "albums", "photos", "todos", "users")


def _contiene(objeto, esperado):
    return isinstance(objeto, dict) and all(objeto.get(k) == v for k, v in esperado.items())


def _comprobar(etiqueta, operacion, verificar):
    try:
        resultado = operacion()
        ok = verificar(resultado)
        detalle = f"{len(resultado)} elementos" if isinstance(resultado, list) else str(resultado)[:90]
    except (ErrorAPI, ValidacionError) as exc:
        ok, detalle = False, f"{type(exc).__name__}: {exc}"
    print(f"[{'OK   ' if ok else 'FALLO'}] {etiqueta}: {detalle}")
    return ok


def _debe_fallar(etiqueta, operacion, tipo_error):
    """Comprobación negativa: se considera correcta si la operación lanza tipo_error."""
    try:
        operacion()
    except tipo_error as exc:
        print(f"[OK   ] {etiqueta}: {type(exc).__name__}: {exc}")
        return True
    except Exception as exc:
        print(f"[FALLO] {etiqueta}: error inesperado {type(exc).__name__}: {exc}")
        return False
    print(f"[FALLO] {etiqueta}: no lanzó error")
    return False


def main():
    cliente = ClienteAPI(timeout=10)
    servicio = ServicioRecursos(cliente)
    resultados = []
    try:
        for recurso in RECURSOS:
            cuerpo_post = CUERPOS[recurso]
            cuerpo_put = CAMPOS_PUT[recurso]
            resultados += [
                _comprobar(f"{recurso} GET todos", lambda: servicio.obtener_todos(recurso),
                           lambda r: isinstance(r, list) and len(r) > 0 and all("id" in x for x in r)),
                _comprobar(f"{recurso} GET id=1", lambda: servicio.obtener_por_id(recurso, 1),
                           lambda r: isinstance(r, dict) and r.get("id") == 1),
                _comprobar(f"{recurso} POST", lambda: servicio.crear(recurso, cuerpo_post),
                           lambda r: isinstance(r, dict) and isinstance(r.get("id"), int)
                           and _contiene(r, cuerpo_post)),
                _comprobar(f"{recurso} PUT id=1", lambda: servicio.actualizar(recurso, 1, cuerpo_put),
                           lambda r: _contiene(r, {"id": 1, **cuerpo_put})),
                _comprobar(f"{recurso} DELETE id=1", lambda: servicio.eliminar(recurso, 1),
                           lambda r: r in (None, {})),
            ]
        resultados.append(_debe_fallar(
            "posts GET id inexistente 999999 (debe fallar con 404)",
            lambda: servicio.obtener_por_id("posts", 999999),
            ErrorAPI,
        ))
        resultados.append(_debe_fallar(
            "posts GET id=0 (debe rechazarse antes de llamar a la red)",
            lambda: servicio.obtener_por_id("posts", 0),
            ValidacionError,
        ))
    finally:
        cliente.cerrar()

    total, ok = len(resultados), sum(1 for r in resultados if r)
    print(f"\nResultado: {ok} de {total} comprobaciones correctas.")
    return 0 if ok == total else 1


if __name__ == "__main__":
    sys.exit(main())
