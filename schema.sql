PRAGMA foreign_keys=ON;
CREATE TABLE IF NOT EXISTS usuarios(id INTEGER PRIMARY KEY,nombre TEXT NOT NULL,email TEXT UNIQUE NOT NULL,password_hash TEXT NOT NULL,rol TEXT NOT NULL DEFAULT 'CLIENTE');
CREATE TABLE IF NOT EXISTS destinos(id INTEGER PRIMARY KEY,nombre TEXT NOT NULL,pais TEXT NOT NULL,descripcion TEXT DEFAULT '',costo_base REAL NOT NULL CHECK(costo_base>=0),disponible INTEGER NOT NULL DEFAULT 1);
CREATE TABLE IF NOT EXISTS paquetes(id INTEGER PRIMARY KEY,nombre TEXT NOT NULL,fecha_inicio TEXT NOT NULL,fecha_fin TEXT NOT NULL,precio REAL NOT NULL CHECK(precio>=0),cupos INTEGER NOT NULL CHECK(cupos>=0),disponible INTEGER NOT NULL DEFAULT 1);
CREATE TABLE IF NOT EXISTS paquete_destinos(paquete_id INTEGER REFERENCES paquetes(id) ON DELETE CASCADE,destino_id INTEGER REFERENCES destinos(id),PRIMARY KEY(paquete_id,destino_id));
CREATE TABLE IF NOT EXISTS reservas(id INTEGER PRIMARY KEY,usuario_id INTEGER REFERENCES usuarios(id),paquete_id INTEGER REFERENCES paquetes(id),fecha TEXT NOT NULL,cantidad_personas INTEGER NOT NULL CHECK(cantidad_personas>0),total REAL NOT NULL,estado TEXT NOT NULL DEFAULT 'CONFIRMADA');
CREATE INDEX IF NOT EXISTS idx_reservas_usuario ON reservas(usuario_id);
