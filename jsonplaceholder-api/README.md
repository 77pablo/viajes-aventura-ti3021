# API JSONPlaceholder — CRUD completo

Proyecto nuevo e independiente dentro del repositorio académico. Implementa operaciones CRUD para seis recursos de JSONPlaceholder mediante Python.

## Recursos
| Recurso | GET todos | GET por ID | POST | PUT | DELETE |
|---|---:|---:|---:|---:|---:|
| posts | Sí | Sí | Sí | Sí | Sí |
| comments | Sí | Sí | Sí | Sí | Sí |
| albums | Sí | Sí | Sí | Sí | Sí |
| photos | Sí | Sí | Sí | Sí | Sí |
| todos | Sí | Sí | Sí | Sí | Sí |
| users | Sí | Sí | Sí | Sí | Sí |

## Requisitos
Python 3.10 o superior. Instalar dependencias con `pip install -r requirements.txt`.

## Ejecutar
Desde esta carpeta: `python main.py`

## Probar
`python -m unittest discover -s tests -v`

Las pruebas son unitarias y no dependen de Internet.

## Organización
- `auxiliares/`: URLs, esquema de campos y validaciones.
- `negocio/`: cliente HTTP y operaciones CRUD.
- `presentación/`: menú de consola para probar los servicios.
- `tests/`: pruebas automatizadas.

## Esquemas
- posts: userId, title, body
- comments: postId, name, email, body
- albums: userId, title
- photos: albumId, title, url, thumbnailUrl
- todos: userId, title, completed (booleano)
- users: name, username, email y campos opcionales address/company como objetos JSON.

## Consideración de JSONPlaceholder
POST, PUT y DELETE son simulados por JSONPlaceholder; la API devuelve respuestas de ejemplo, pero no persiste los cambios.

Este proyecto es un consumidor de API con menú de consola de demostración. No incluye una aplicación cliente gráfica.
