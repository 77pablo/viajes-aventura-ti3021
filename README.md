# Viajes Aventura — TI3021 ES4

Sistema de gestión para una agencia de viajes, desarrollado en Python con orientación a objetos, persistencia de datos y autenticación segura.

## Alcance exigido

- Gestión CRUD de destinos turísticos.
- Creación y administración de paquetes que combinan múltiples destinos.
- Fechas, costos, disponibilidad y cálculo de precios de paquetes.
- Registro y autenticación de usuarios.
- Creación de reservas de paquetes turísticos.
- Persistencia de destinos, paquetes y reservas en base de datos.
- Consulta del historial de reservas.
- Validación de entradas y protección de credenciales y datos sensibles.

## Criterios de evaluación abordados

| Criterio | Evidencia prevista |
|---|---|
| 4.1.1 Requerimientos | Requerimientos funcionales/no funcionales priorizados y trazables |
| 4.1.2 UML y BPMN | Casos de uso, clases y procesos de reserva/gestión |
| 4.1.3 Metodología ágil | Roles, Product Backlog, Sprint Backlog y entregables |
| 4.1.4 Python y persistencia | Aplicación POO, CRUD y base de datos |
| 4.1.5 Acceso seguro | Hash de contraseñas, validaciones y gestión segura de configuración |

## Estructura prevista

La estructura definitiva se documentará junto con la implementación. La solución separará dominio, persistencia, servicios y presentación para mantener responsabilidades claras.

## Ejecución

Se completará cuando se defina e implemente la configuración de base de datos y dependencias.

## Estado

En desarrollo. Este repositorio corresponde exclusivamente al proyecto Viajes Aventura.


## Proyecto adicional: API JSONPlaceholder

En la carpeta [jsonplaceholder-api/](./jsonplaceholder-api/) se encuentra un proyecto nuevo e independiente para consumir JSONPlaceholder. Incluye operaciones CRUD (GET, GET por ID, POST, PUT y DELETE) para posts, comments, albums, photos, todos y users, con validaciones, manejo de errores HTTP, menú de consola y pruebas unitarias.

Consulta su [README de instalación y ejecución](./jsonplaceholder-api/README.md). Las operaciones de escritura de JSONPlaceholder son simuladas y no persisten cambios.
