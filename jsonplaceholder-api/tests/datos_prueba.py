"""Datos de ejemplo compartidos por las pruebas unitarias y la verificación en vivo.

El nombre no empieza con "test", así que unittest discover no lo carga como prueba.
"""

DIRECCION = {
    "street": "Kulas Light",
    "suite": "Apt. 556",
    "city": "Gwenborough",
    "zipcode": "92998-3874",
    "geo": {"lat": "-37.3159", "lng": "81.1496"},
}

EMPRESA = {
    "name": "Romaguera-Crona",
    "catchPhrase": "Multi-layered client-server neural-net",
    "bs": "harness real-time e-markets",
}

# Cuerpo válido de POST para cada recurso (sin "id", que JSONPlaceholder asigna).
CUERPOS = {
    "posts": {"userId": 1, "title": "Título de prueba", "body": "Contenido de prueba"},
    "comments": {"postId": 1, "name": "Ana Pérez", "email": "ana@example.com", "body": "Comentario"},
    "albums": {"userId": 1, "title": "Álbum de prueba"},
    "photos": {
        "albumId": 1,
        "title": "Foto de prueba",
        "url": "https://via.placeholder.com/600/abc123",
        "thumbnailUrl": "https://via.placeholder.com/150/abc123",
    },
    "todos": {"userId": 1, "title": "Preparar entrega", "completed": False},
    "users": {
        "name": "Leanne Graham",
        "username": "Bret",
        "email": "Sincere@april.biz",
        "address": DIRECCION,
        "phone": "1-770-736-8031 x56442",
        "website": "hildegard.org",
        "company": EMPRESA,
    },
}

# Campos que se envían en PUT (subconjunto no vacío).
CAMPOS_PUT = {
    "posts": {"title": "Título actualizado"},
    "comments": {"body": "Comentario actualizado"},
    "albums": {"title": "Álbum actualizado"},
    "photos": {"url": "https://via.placeholder.com/600/ffffff"},
    "todos": {"completed": True},
    "users": {"name": "Nombre actualizado"},
}

# Objeto que devuelve JSONPlaceholder para el id 1 de cada recurso.
EJEMPLOS = {
    "posts": {"userId": 1, "id": 1, "title": "sunt aut facere", "body": "quia et suscipit"},
    "comments": {"postId": 1, "id": 1, "name": "id labore", "email": "Eliseo@gardner.biz", "body": "laudantium"},
    "albums": {"userId": 1, "id": 1, "title": "quidem molestiae enim"},
    "photos": {
        "albumId": 1,
        "id": 1,
        "title": "accusamus beatae ad",
        "url": "https://via.placeholder.com/600/92c952",
        "thumbnailUrl": "https://via.placeholder.com/150/92c952",
    },
    "todos": {"userId": 1, "id": 1, "title": "delectus aut autem", "completed": False},
    "users": {
        "id": 1,
        "name": "Leanne Graham",
        "username": "Bret",
        "email": "Sincere@april.biz",
        "address": DIRECCION,
        "phone": "1-770-736-8031 x56442",
        "website": "hildegard.org",
        "company": EMPRESA,
    },
}
