from .seguridad import Seguridad
class Servicios:
 def __init__(self,repo): self.repo=repo
 def registrar(self,nombre,email,password):
  if not nombre.strip(): raise ValueError("Nombre obligatorio")
  email=email.strip().lower(); Seguridad.validar_email(email)
  return self.repo.crear_usuario(nombre.strip(),email,Seguridad.hash_password(password))
 def autenticar(self,email,password):
  Seguridad.validar_email(email); u=self.repo.usuario_por_email(email.strip().lower())
  if u is None or not Seguridad.verificar_password(password,u["password_hash"]): raise ValueError("Credenciales incorrectas")
  return u
 def crear_destino(self,nombre,pais,descripcion,costo):
  if not nombre.strip() or not pais.strip() or float(costo)<0: raise ValueError("Datos de destino inválidos")
  return self.repo.crear_destino(nombre,pais,descripcion,float(costo))
 def crear_paquete(self,nombre,inicio,fin,destinos,precio,cupos):
  if float(precio)<0 or int(cupos)<0: raise ValueError("Precio/cupos inválidos")
  return self.repo.crear_paquete(nombre,inicio,fin,destinos,float(precio),int(cupos))
