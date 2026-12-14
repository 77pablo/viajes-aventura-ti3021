CAMPOS = {
    "posts": {"userId", "title", "body"},
    "comments": {"postId", "name", "email", "body"},
    "albums": {"userId", "title"},
    "photos": {"albumId", "title", "url", "thumbnailUrl"},
    "todos": {"userId", "title", "completed"},
    "users": {"name", "username", "email", "address", "phone", "website", "company"},
}
OBLIGATORIOS = {
    "posts": {"userId", "title", "body"},
    "comments": {"postId", "name", "email", "body"},
    "albums": {"userId", "title"},
    "photos": {"albumId", "title", "url", "thumbnailUrl"},
    "todos": {"userId", "title", "completed"},
    "users": {"name", "username", "email"},
}
