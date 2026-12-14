# API JSONPlaceholder — CRUD en Python

Proyecto independiente dentro del repositorio **Viajes Aventura** (TI3021). Consume la API pública de prueba [JSONPlaceholder](https://jsonplaceholder.typicode.com) y ejecuta las cinco operaciones CRUD (GET todos, GET por ID, POST, PUT y DELETE) sobre seis recursos: `posts`, `comments`, `albums`, `photos`, `todos` y `users`.

El alcance es el **lado de consumo de la API**: cliente HTTP, validaciones, operaciones y pruebas. El menú de consola es una herramienta de demostración; no hay aplicación gráfica.

> **Importante:** JSONPlaceholder es una API de demostración. Las operaciones POST, PUT y DELETE responden como si hubieran tenido éxito, pero **no guardan ningún cambio**. Una respuesta exitosa no implica persistencia.

## Requisitos

- Python 3.12 (versión con la que se probó el proyecto y que usa la CI).
- Dependencia: `requests` (ver `requirements.txt`).
- Internet solo para usar el menú o la verificación en vivo. Las pruebas automáticas no lo necesitan.

## Instalación y ejecución en Windows (PowerShell)

Este proyecto está en una subcarpeta. **Entre primero en ella** para no ejecutar el proyecto Viajes Aventura de la raíz:

```powershell
cd .\jsonplaceholder-api
py -m pip install -r requirements.txt
py main.py
```

El menú principal muestra:

```
=== API JSONPlaceholder ===
1. posts
2. comments
3. albums
4. photos
5. todos
6. users
0. Salir
```

Dentro de cada recurso aparecen las operaciones:

```
1. GET todos  2. GET por ID  3. POST  4. PUT  5. DELETE  0. Volver
```

## Pruebas

```powershell
py -m unittest discover -s tests -v
```

Son 49 pruebas unitarias con `unittest.mock`. **No dependen de Internet**: la sesión HTTP se reemplaza por respuestas simuladas. Cubren las 30 combinaciones recurso/operación, las validaciones de todos los esquemas, errores HTTP, timeout, error de conexión, JSON inválido, respuestas 204 y vacías, objetos anidados de `users`, booleanos de `todos` y el recorrido del menú.

Para comprobar las 30 operaciones **contra la API real** (requiere Internet):

```powershell
py -m tests.verificar_en_vivo
```

Ese script no corre en la integración continua, porque depende de la red.

## Estructura de carpetas

```
jsonplaceholder-api/
├── auxiliares/              URLs, campos permitidos/obligatorios y validaciones
│   ├── urls.py
│   ├── recursos.py
│   └── validaciones.py
├── negocio/                 Cliente HTTP y operaciones CRUD
│   ├── cliente_api.py           Sesión requests, timeout y errores (ErrorAPI)
│   ├── negocio_recursos.py      Servicio CRUD genérico
│   └── negocio_posts.py, negocio_comments.py, negocio_albums.py,
│       negocio_photos.py, negocio_todos.py, negocio_users.py
├── presentación/            Menú de consola
│   └── menu_api.py
├── tests/                   Pruebas unitarias y verificación en vivo
│   ├── test_api.py
│   ├── datos_prueba.py
│   └── verificar_en_vivo.py
├── docs/
│   ├── API.md               Contrato de operaciones, esquemas y ejemplos
│   └── MATRIZ_CUMPLIMIENTO.md
├── main.py                  Punto de entrada
├── requirements.txt
└── README.md
```

Cada módulo `negocio_<recurso>.py` expone las cinco funciones de su recurso y delega en el servicio CRUD genérico. El menú usa directamente el servicio genérico, que mantiene una sola sesión HTTP.

## Recursos

| Recurso | Campos | Obligatorios en POST | IDs de ejemplo existentes |
|---|---|---|---|
| `posts` | userId, title, body | userId, title, body | 1 a 100 |
| `comments` | postId, name, email, body | postId, name, email, body | 1 a 500 |
| `albums` | userId, title | userId, title | 1 a 100 |
| `photos` | albumId, title, url, thumbnailUrl | albumId, title, url, thumbnailUrl | 1 a 5000 |
| `todos` | userId, title, completed (booleano) | userId, title, completed | 1 a 200 |
| `users` | name, username, email, address, phone, website, company | name, username, email | 1 a 10 |

`address` y `company` son objetos JSON anidados. El campo `id` no se envía en POST ni en PUT: lo asigna JSONPlaceholder.

## Operaciones CRUD

| Recurso | GET todos | GET por ID | POST | PUT | DELETE |
|---|---|---|---|---|---|
| posts | `GET /posts` | `GET /posts/{id}` | `POST /posts` | `PUT /posts/{id}` | `DELETE /posts/{id}` |
| comments | `GET /comments` | `GET /comments/{id}` | `POST /comments` | `PUT /comments/{id}` | `DELETE /comments/{id}` |
| albums | `GET /albums` | `GET /albums/{id}` | `POST /albums` | `PUT /albums/{id}` | `DELETE /albums/{id}` |
| photos | `GET /photos` | `GET /photos/{id}` | `POST /photos` | `PUT /photos/{id}` | `DELETE /photos/{id}` |
| todos | `GET /todos` | `GET /todos/{id}` | `POST /todos` | `PUT /todos/{id}` | `DELETE /todos/{id}` |
| users | `GET /users` | `GET /users/{id}` | `POST /users` | `PUT /users/{id}` | `DELETE /users/{id}` |

En el menú, PUT pide el ID y luego un objeto JSON con **solo los campos que se quieren modificar**, por ejemplo `{"completed": true}`.

## Ejemplos JSON

POST de `todos`:

```json
{"userId": 1, "title": "Preparar entrega", "completed": false}
```

PUT de `todos` (solo los campos a modificar):

```json
{"completed": true}
```

POST de `users`, con la estructura real de JSONPlaceholder:

```json
{
  "name": "Leanne Graham",
  "username": "Bret",
  "email": "Sincere@april.biz",
  "address": {
    "street": "Kulas Light",
    "suite": "Apt. 556",
    "city": "Gwenborough",
    "zipcode": "92998-3874",
    "geo": {"lat": "-37.3159", "lng": "81.1496"}
  },
  "phone": "1-770-736-8031 x56442",
  "website": "hildegard.org",
  "company": {
    "name": "Romaguera-Crona",
    "catchPhrase": "Multi-layered client-server neural-net",
    "bs": "harness real-time e-markets"
  }
}
```

Más ejemplos de todos los recursos en [docs/API.md](docs/API.md).

## Manejo de errores

- **ID inválido** (0, negativos, decimales como `2.9`, booleanos, texto): se rechaza antes de llamar a la API, con `El ID debe ser un entero positivo.`
- **Datos inválidos** (campos faltantes o no permitidos, tipos incorrectos, `completed` que no es booleano, correos o URLs mal formados, objetos anidados con estructura incorrecta): se rechazan antes de enviar la solicitud.
- **Error HTTP**: `No se encontró el recurso solicitado (HTTP 404).` o `La API respondió con error HTTP <código>.`
- **Tiempo de espera agotado**, **sin conexión** o error de comunicación: mensaje específico para cada caso.
- **JSON inválido** en la respuesta: `La API devolvió JSON inválido.`
- **Respuesta 204 o sin contenido**: la operación se considera correcta y el menú informa que la API no devolvió contenido.
- Los errores inesperados no se ocultan: el menú muestra su tipo y su mensaje, y sigue funcionando.
- En el menú, `Ctrl+C` o el cierre de la entrada terminan el programa sin traceback y cierran la sesión HTTP.

## Limitaciones de JSONPlaceholder

- **Escrituras simuladas:** POST, PUT y DELETE no persisten. Un POST devuelve un `id` nuevo (por ejemplo `101` en `posts`, `501` en `comments`) que después no existe al consultarlo.
- **DELETE:** responde `200` con `{}`, no `204`. Esto se comprobó con `DELETE /posts/1` y con `DELETE /posts/101`, un ID que no existe, que también responde `200`. En cambio, `PUT /posts/101` responde `404`.
- **Rango de IDs:** solo existen los registros de ejemplo listados en la tabla de recursos. Un ID fuera de ese rango responde `404`.
- **`website` sin esquema:** la API devuelve dominios como `hildegard.org`, por eso el campo acepta un dominio sin `https://`.
- **Coordenadas como texto:** `geo.lat` y `geo.lng` son cadenas numéricas, como las devuelve la API.
- **Sin autenticación ni datos reales:** no envíe datos personales reales.

## Documentación adicional

- [docs/API.md](docs/API.md): contrato de operaciones, validaciones y ejemplos.
- [docs/MATRIZ_CUMPLIMIENTO.md](docs/MATRIZ_CUMPLIMIENTO.md): requisitos, estado y evidencia.
