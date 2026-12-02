# Changelog

Todos los cambios notables de este proyecto se documentan aquí.
Formato: [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/) ·
Versionado: [SemVer](https://semver.org/lang/es/).

## [Sin publicar]

## [1.0.0] - 2027-01-24

### Agregado
- Autenticación con JWT y contraseñas Argon2.
- Préstamos con verificación de disponibilidad y bloqueo de fila.
- Multas automáticas por devolución tardía.
- Endpoint `/health` con verificación de base de datos.

### Cambiado
- Persistencia migrada de memoria a PostgreSQL con Alembic.

## [0.1.0] - 2027-01-10

### Agregado
- CRUD de libros en memoria con tests.
