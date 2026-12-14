from datetime import date
class Repositorio:
 def __init__(self,db): self.db=db
 def crear_usuario(self,nombre,email,hashed):
  with self.db.conectar() as c: return c.execute("INSERT INTO usuarios(nombre,email,password_hash) VALUES(?,?,?)",(nombre,email,hashed)).lastrowid
 def usuario_por_email(self,email):
  with self.db.conectar() as c: return c.execute("SELECT * FROM usuarios WHERE email=?",(email,)).fetchone()
 def crear_destino(self,nombre,pais,descripcion,costo):
  with self.db.conectar() as c: return c.execute("INSERT INTO destinos(nombre,pais,descripcion,costo_base) VALUES(?,?,?,?)",(nombre,pais,descripcion,costo)).lastrowid
 def destinos(self):
  with self.db.conectar() as c: return c.execute("SELECT * FROM destinos WHERE disponible=1").fetchall()
 def crear_paquete(self,nombre,inicio,fin,destinos,precio,cupos):
  if date.fromisoformat(fin)<date.fromisoformat(inicio): raise ValueError("Rango de fechas inválido")
  if not destinos: raise ValueError("Seleccione al menos un destino")
  with self.db.conectar() as c:
   filas=c.execute("SELECT id FROM destinos WHERE disponible=1 AND id IN ("+",".join("?"*len(destinos))+")",destinos).fetchall()
   if len(filas)!=len(set(destinos)): raise ValueError("Destino inexistente/no disponible")
   pid=c.execute("INSERT INTO paquetes(nombre,fecha_inicio,fecha_fin,precio,cupos) VALUES(?,?,?,?,?)",(nombre,inicio,fin,precio,cupos)).lastrowid
   c.executemany("INSERT INTO paquete_destinos VALUES(?,?)",[(pid,x) for x in set(destinos)])
   return pid
 def paquetes(self):
  with self.db.conectar() as c: return c.execute("SELECT * FROM paquetes WHERE disponible=1 AND cupos>0").fetchall()
 def reservar(self,uid,pid,cantidad):
  if cantidad<1: raise ValueError("Cantidad inválida")
  with self.db.conectar() as c:
   p=c.execute("SELECT * FROM paquetes WHERE id=? AND disponible=1",(pid,)).fetchone()
   if p is None or p["cupos"]<cantidad: raise ValueError("Paquete no disponible o cupos insuficientes")
   total=round(p["precio"]*cantidad,2)
   rid=c.execute("INSERT INTO reservas(usuario_id,paquete_id,fecha,cantidad_personas,total) VALUES(?,?,?,?,?)",(uid,pid,date.today().isoformat(),cantidad,total)).lastrowid
   c.execute("UPDATE paquetes SET cupos=cupos-? WHERE id=?",(cantidad,pid)); return rid,total
 def historial(self,uid):
  with self.db.conectar() as c: return c.execute("SELECT r.*,p.nombre paquete FROM reservas r JOIN paquetes p ON p.id=r.paquete_id WHERE r.usuario_id=? ORDER BY r.id DESC",(uid,)).fetchall()
