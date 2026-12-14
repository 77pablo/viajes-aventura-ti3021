# Contrato de operaciones

Cada recurso usa la ruta base `https://jsonplaceholder.typicode.com/{recurso}`.

| Método | Ruta | Operación del menú | Respuesta esperada de JSONPlaceholder |
|---|---|---|---|
| GET | `/{recurso}` | 1. GET todos | `200` con una lista JSON |
| GET | `/{recurso}/{id}` | 2. GET por ID | `200` con un objeto JSON |
| POST | `/{recurso}` | 3. POST | `201` con el objeto creado y un `id` nuevo |
| PUT | `/{recurso}/{id}` | 4. PUT | `200` con el objeto completo actualizado |
| DELETE | `/{recurso}/{id}` | 5. DELETE | `200` con `{}` |

Los ID inexistentes responden `404`. Los errores de la API se convierten en `ErrorAPI` con un mensaje claro.

## Reglas de entrada

- **ID:** entero positivo. Se acepta un `int` o un texto de solo dígitos (los espacios alrededor se ignoran). Se rechazan `0`, negativos, decimales (`2.9`), booleanos, notación científica y texto.
- **Cuerpo POST:** objeto JSON. Debe contener los campos obligatorios del recurso. No se aceptan campos desconocidos, ni `id`.
- **Cuerpo PUT:** objeto JSON no vacío con los campos a modificar. Aplican las mismas reglas de tipo y formato.
- **Tipos:**
  - `userId`, `postId`, `albumId`: entero positivo.
  - `completed`: booleano real (`true` o `false`), no texto ni `1`/`0`.
  - Campos de texto: cadena no vacía; `null` no se acepta.
  - `email`: formato `nombre@dominio.ext`.
  - `url` y `thumbnailUrl`: deben empezar por `http://` o `https://`.
  - `website`: dominio, con o sin esquema (JSONPlaceholder devuelve `hildegard.org`).
  - `address` y `company` (en `users`): objetos. Sus claves deben pertenecer a la estructura real, y sus valores deben ser texto no vacío. `geo.lat` y `geo.lng` deben ser números escritos como texto.

## Esquemas por recurso

| Recurso | Campos permitidos | Obligatorios en POST |
|---|---|---|
| posts | userId, title, body | userId, title, body |
| comments | postId, name, email, body | postId, name, email, body |
| albums | userId, title | userId, title |
| photos | albumId, title, url, thumbnailUrl | albumId, title, url, thumbnailUrl |
| todos | userId, title, completed | userId, title, completed |
| users | name, username, email, address, phone, website, company | name, username, email |

En PUT, los campos obligatorios no se exigen: basta con indicar los que cambian.

## Ejemplos JSON por recurso

### posts

```json
{"userId": 1, "title": "Viaje a Pucón", "body": "Recomendaciones para la temporada."}
```

### comments

```json
{"postId": 1, "name": "Ana Pérez", "email": "ana@example.com", "body": "Muy útil, gracias por la información."}
```

### albums

```json
{"userId": 1, "title": "Fotos del viaje"}
```

### photos

```json
{
  "albumId": 1,
  "title": "Lago Villarrica",
  "url": "https://via.placeholder.com/600/abc123",
  "thumbnailUrl": "https://via.placeholder.com/150/abc123"
}
```

### todos

```json
{"userId": 1, "title": "Preparar entrega", "completed": false}
```

PUT de todos (solo el campo que cambia):

```json
{"completed": true}
```

### users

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

Un `address` o `company` parcial (por ejemplo `{"city": "Temuco"}`) también se acepta, siempre que sus claves pertenezcan a la estructura real.

## Ejemplos de respuesta

GET por ID de `todos/1`:

```json
{"userId": 1, "id": 1, "title": "delectus aut autem", "completed": false}
```

POST de `posts` (la API responde con un `id` nuevo que no se guarda):

```json
{"userId": 1, "title": "Viaje a Pucón", "body": "Recomendaciones para la temporada.", "id": 101}
```

DELETE de `posts/1`:

```json
{}
```

## Manejo de errores

| Situación | Excepción | Mensaje |
|---|---|---|
| ID no válido | `ValidacionError` | `El ID debe ser un entero positivo.` |
| Recurso desconocido | `ValidacionError` | `Recurso no válido: <nombre>` |
| Campo faltante | `ValidacionError` | `Faltan campos obligatorios: ...` |
| Campo no permitido | `ValidacionError` | `Campos no permitidos: ...` |
| Tipo incorrecto | `ValidacionError` | Mensaje según el campo |
| Tiempo de espera | `ErrorAPI` | `Tiempo de espera agotado al consultar la API.` |
| Sin conexión | `ErrorAPI` | `No fue posible conectar con JSONPlaceholder.` |
| 404 | `ErrorAPI` | `No se encontró el recurso solicitado (HTTP 404).` |
| Otro HTTP 4xx/5xx | `ErrorAPI` | `La API respondió con error HTTP <código>.` |
| JSON inválido | `ErrorAPI` | `La API devolvió JSON inválido.` |

Las dos excepciones heredan de `ValueError` (validación) y `RuntimeError` (comunicación); el menú las muestra con el prefijo `Error:`.

## Limitaciones

JSONPlaceholder no persiste mutaciones: las respuestas de POST, PUT y DELETE son demostrativas. Los rangos de IDs de ejemplo y el comportamiento de DELETE sobre IDs inexistentes se describen en el [README](../README.md#limitaciones-de-jsonplaceholder).
