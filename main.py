from viajes.base_datos import BaseDatos
from viajes.repositorio import Repositorio
from viajes.servicios import Servicios
def main():
 db=BaseDatos(); db.inicializar(); repo=Repositorio(db); svc=Servicios(repo); sesion=None
 while True:
  print("\\n=== VIAJES AVENTURA ===\\n1 Registrarse\\n2 Iniciar sesión\\n3 Ver destinos\\n4 Ver paquetes\\n5 Reservar\\n6 Historial\\n0 Salir")
  op=input("Opción: ").strip()
  try:
   if op=="1": print("Usuario creado:",svc.registrar(input("Nombre: "),input("Email: "),input("Contraseña: ")))
   elif op=="2": sesion=svc.autenticar(input("Email: "),input("Contraseña: ")); print("Sesión iniciada:",sesion["nombre"])
   elif op=="3": [print(dict(x)) for x in repo.destinos()]
   elif op=="4": [print(dict(x)) for x in repo.paquetes()]
   elif op=="5":
    if not sesion: print("Inicie sesión primero"); continue
    rid,total=repo.reservar(sesion["id"],int(input("ID paquete: ")),int(input("Personas: "))); print("Reserva",rid,"total",total)
   elif op=="6":
    if not sesion: print("Inicie sesión primero"); continue
    [print(dict(x)) for x in repo.historial(sesion["id"])]
   elif op=="0": break
   else: print("Opción inválida")
  except (ValueError,TypeError) as e: print("Error:",e)
if __name__=="__main__": main()
