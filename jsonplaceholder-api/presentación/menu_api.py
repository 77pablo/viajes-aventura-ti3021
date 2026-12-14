import json

from auxiliares.recursos import CAMPOS
from negocio.negocio_recursos import ServicioRecursos

OPERACIONES = {
    "1": "GET todos",
    "2": "GET por ID",
    "3": "POST",
    "4": "PUT",
    "5": "DELETE",
}


def _leer_json(mensaje):
    try:
        valor = json.loads(input(mensaje))
    except json.JSONDecodeError as exc:
        raise ValueError("JSON inválido. Revise comillas, comas y formato.") from exc
    if not isinstance(valor, dict):
        raise ValueError("Debe ingresar un objeto JSON, por ejemplo {\"campo\": valor}.")
    return valor


def _mostrar(resultado, operacion):
    """Imprime la respuesta; avisa cuando la API no devolvió contenido."""
    if resultado is None or resultado == {}:
        print(f"{operacion} realizada. La API no devolvió contenido.")
        return
    print(json.dumps(resultado, ensure_ascii=False, indent=2))


def menu_principal():
    """Punto de entrada del menú. Siempre cierra la sesión HTTP al salir."""
    servicio = ServicioRecursos()
    try:
        _bucle_principal(servicio)
    except (EOFError, KeyboardInterrupt):
        print("\nEntrada cerrada o interrumpida. Hasta luego.")
    finally:
        servicio.cliente.cerrar()


def _bucle_principal(servicio):
    recursos = list(CAMPOS)
    while True:
        print("\n=== API JSONPlaceholder ===")
        for i, recurso in enumerate(recursos, 1):
            print(f"{i}. {recurso}")
        print("0. Salir")
        opcion = input("Seleccione recurso: ").strip()
        if opcion == "0":
            print("Hasta luego.")
            return
        if opcion not in {str(i) for i in range(1, len(recursos) + 1)}:
            print("Opción inválida. Ingrese un número del menú.")
            continue
        _menu_recurso(servicio, recursos[int(opcion) - 1])


def _menu_recurso(servicio, recurso):
    while True:
        print(f"\n--- {recurso.upper()} ---")
        print("1. GET todos  2. GET por ID  3. POST  4. PUT  5. DELETE  0. Volver")
        op = input("Operación: ").strip()
        if op == "0":
            return
        if op not in OPERACIONES:
            print("Operación inválida. Ingrese un número del menú.")
            continue
        try:
            if op == "1":
                resultado = servicio.obtener_todos(recurso)
            elif op == "2":
                resultado = servicio.obtener_por_id(recurso, input("ID: "))
            elif op == "3":
                resultado = servicio.crear(recurso, _leer_json("Datos JSON: "))
            elif op == "4":
                identificador = input("ID: ")
                resultado = servicio.actualizar(recurso, identificador, _leer_json("Campos JSON a modificar: "))
            else:
                resultado = servicio.eliminar(recurso, input("ID: "))
            _mostrar(resultado, OPERACIONES[op])
        except (ValueError, RuntimeError) as exc:
            print(f"Error: {exc}")
        except (EOFError, KeyboardInterrupt):
            raise
        except Exception as exc:
            print(f"Error inesperado ({type(exc).__name__}): {exc}")
