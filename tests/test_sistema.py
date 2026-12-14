import tempfile,unittest
from pathlib import Path
from viajes.base_datos import BaseDatos
from viajes.repositorio import Repositorio
from viajes.servicios import Servicios
class Tests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory(); self.db=BaseDatos(Path(self.tmp.name)/"t.db"); self.db.inicializar(); self.r=Repositorio(self.db); self.s=Servicios(self.r)
  self.u=self.s.registrar("Ana","ana@example.com","ClaveSegura123"); self.d=self.s.crear_destino("Pucón","Chile","Lagos",100); self.p=self.s.crear_paquete("Sur","2027-01-10","2027-01-15",[self.d],250,5)
 def tearDown(self): self.tmp.cleanup()
 def test_hash_y_login(self): self.assertNotEqual(self.r.usuario_por_email("ana@example.com")["password_hash"],"ClaveSegura123"); self.assertEqual(self.s.autenticar("ana@example.com","ClaveSegura123")["id"],self.u)
 def test_reserva_descuenta_cupos(self):
  rid,total=self.r.reservar(self.u,self.p,2); self.assertEqual(total,500); self.assertEqual(self.r.paquetes()[0]["cupos"],3); self.assertEqual(self.r.historial(self.u)[0]["id"],rid)
 def test_no_sobreventa(self):
  with self.assertRaises(ValueError): self.r.reservar(self.u,self.p,6)
if __name__=="__main__": unittest.main()
