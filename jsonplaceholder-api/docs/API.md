# Contrato de operaciones

Cada recurso usa la misma ruta base de JSONPlaceholder: `https://jsonplaceholder.typicode.com/{recurso}`.

| Método | Ruta | Propósito |
|---|---|---|
| GET | /recurso | Listar |
| GET | /recurso/{id} | Consultar uno |
| POST | /recurso | Crear (simulado) |
| PUT | /recurso/{id} | Actualizar (simulado) |
| DELETE | /recurso/{id} | Eliminar (simulado) |

El servicio valida identificadores positivos, campos permitidos y tipos. Los cuerpos POST requieren los campos principales del recurso. PUT acepta un subconjunto no vacío de campos. Los objetos `address` y `company` de users deben ser diccionarios; `completed` de todos debe ser booleano.

Ejemplo POST todos:
```json
{"userId": 1, "title": "Preparar entrega", "completed": false}
```

Ejemplo POST users:
```json
{"name": "Ana Pérez", "username": "anap", "email": "ana@example.com", "address": {"city": "Temuco"}, "company": {"name": "Ejemplo"}}
```

JSONPlaceholder no persiste mutaciones: las respuestas son demostrativas.
