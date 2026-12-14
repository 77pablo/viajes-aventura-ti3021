import sqlite3
from pathlib import Path
class BaseDatos:
 def __init__(self,ruta="viajes_aventura.db"): self.ruta=str(ruta)
 def conectar(self):
  c=sqlite3.connect(self.ruta); c.row_factory=sqlite3.Row; c.execute("PRAGMA foreign_keys=ON"); return c
 def inicializar(self):
  esquema=Path(__file__).resolve().parent.parent/"schema.sql"
  with self.conectar() as c: c.executescript(esquema.read_text(encoding="utf-8"))
