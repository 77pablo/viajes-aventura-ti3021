import json
from negocio.negocio_recursos import ServicioRecursos
from auxiliares.recursos import CAMPOS

def _leer_json(mensaje):
    try:
        valor = json.loads(input(mensaje))
    except json.JSONDecodeError as exc:
        raise ValueError("JSON inválido. Revise comillas y formato.") from exc
    if not isinstance(valor, dict):
        raise ValueError("Debe ingresar un objeto JSON.")
    return valor

def menu_principal():
    servicio = ServicioRecursos()
    recursos = list(CAMPOS)
    while True:
        print("\n=== API JSONPlaceholder ===")
        for i, recurso in enumerate(recursos, 1):
            print(f"{i}. {recurso}")
        print("0. Salir")
        opcion = input("Seleccione recurso: ").strip()
        if opcion == "0":
            print("Hasta luego.")
            break
        if not opcion.isdigit() or not 1 <= int(opcion) <= len(recursos):
            print("Opción inválida.")
            continue
        recurso = recursos[int(opcion)-1]
        _menu_recurso(servicio, recurso)

def _menu_recurso(servicio, recurso):
    while True:
        print(f"\n--- {recurso.upper()} ---")
        print("1. GET todos  2. GET por ID  3. POST  4. PUT  5. DELETE  0. Volver")
        op = input("Operación: ").strip()
        try:
            if op == "0":
                return
            elif op == "1":
                resultado = servicio.obtener_todos(recurso)
            elif op == "2":
                resultado = servicio.obtener_por_id(recurso, input("ID: "))
            elif op == "3":
                resultado = servicio.crear(recurso, _leer_json("Datos JSON: "))
            elif op == "4":
                identificador = input("ID: ")
                resultado = servicio.actualizar(recurso, identificador, _leer_json("Campos JSON: "))
            elif op == "5":
                resultado = servicio.eliminar(recurso, input("ID: "))
            else:
                print("Operación inválida.")
                continue
            print(json.dumps(resultado, ensure_ascii=False, indent=2))
        except (ValueError, RuntimeError) as exc:
            print(f"Error: {exc}")
        except Exception as exc:
            print(f"Error inesperado: {exc}")
