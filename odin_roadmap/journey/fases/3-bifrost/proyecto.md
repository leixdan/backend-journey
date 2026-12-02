# 🛠️ Proyecto `bifrost-api` — API REST de la biblioteca

> Tomas la base de datos de Mímir y le construyes un puente al mundo.

## Recursos y endpoints

| Método | Ruta | Auth | Descripción |
|---|---|---|---|
| `POST` | `/auth/token` | — | Login (form OAuth2) → JWT |
| `GET` | `/libros?genero=&q=&limit=&offset=` | — | Lista paginada con filtros |
| `GET` | `/libros/{id}` | — | Detalle + ejemplares disponibles |
| `POST` | `/libros` | 🔒 | Crea un libro |
| `PATCH` | `/libros/{id}` | 🔒 | Actualización parcial |
| `DELETE` | `/libros/{id}` | 🔒 | Borra (409 si tiene préstamos) |
| `GET/POST` | `/autores`, `/socios` | mixto | CRUD básico |
| `POST` | `/prestamos` | 🔒 | Presta (409 si no hay ejemplares) |
| `POST` | `/prestamos/{id}/devolucion` | 🔒 | Devuelve y genera multa si aplica |
| `GET` | `/socios/{id}/prestamos?activos=true` | 🔒 | Préstamos de un socio |
| `GET` | `/reportes/vencidos` | 🔒 | Préstamos vencidos |
| `GET` | `/health` | — | `{"status": "ok", "db": "ok"}` |

🔒 = requiere JWT de un usuario bibliotecario.

## Estructura obligatoria

```text
proyectos/bifrost-api/
├── pyproject.toml
├── .env.example            ← NUNCA el .env real
├── alembic.ini
├── migrations/             ← Alembic
├── docs/
│   ├── adr/                ← decisiones de arquitectura
│   └── CHANGELOG.md
├── src/bifrost/
│   ├── main.py             ← crea la app, registra routers y handlers
│   ├── config.py           ← pydantic-settings
│   ├── db.py               ← engine, sesión, get_session
│   ├── modelos.py          ← SQLAlchemy
│   ├── esquemas/           ← Pydantic (crear / actualizar / leer)
│   ├── repositorios/       ← consultas
│   ├── servicios/          ← reglas de negocio + errores de dominio
│   ├── api/                ← routers (solo HTTP)
│   └── seguridad.py        ← hash y JWT
└── tests/
    ├── conftest.py
    ├── unit/
    └── integracion/
```

## Hitos

### Hito 1 · Semana 6 — CRUD en memoria
- [ ] `/libros` con CRUD completo guardando en un dict en memoria
- [ ] Esquemas Pydantic separados, validaciones (`anio` 800–2100, título no vacío)
- [ ] Códigos correctos: 201, 204, 404, 422
- [ ] Tests con `TestClient` para cada endpoint y cada error

### Hito 2 · Semana 7 — PostgreSQL y capas
- [ ] Modelos SQLAlchemy de toda la biblioteca + migración inicial con Alembic
- [ ] Capas router → servicio → repositorio; errores de dominio mapeados a HTTP
- [ ] Préstamos con transacción y bloqueo (lo que aprendiste en Mímir)
- [ ] Logging estructurado con un *request id* en cada log

### Hito 3 · Semana 8 — Seguridad, pruebas y docs
- [ ] Tabla `usuarios` (bibliotecarios) con contraseñas Argon2 y login con JWT
- [ ] Tests de integración contra PostgreSQL (`bifrost_test`) con aislamiento por test
- [ ] Cobertura ≥ 80 %; ruff + mypy en verde
- [ ] Configuración 100 % por entorno; `.env.example` documentado
- [ ] OpenAPI con tags, descripciones y ejemplos; README; 2 ADRs; CHANGELOG

### 🟡 Reto
- [ ] Paginación con metadatos (`total`, `limit`, `offset`)
- [ ] Rol `admin` vs `bibliotecario` (403 cuando corresponde)

### 🔴 Extra
- [ ] *Rate limiting* en `/auth/token`
- [ ] Endpoint `/reportes/populares` con la consulta de ventanas de Mímir

## Entrega
Tag `bifrost-v1.0.0` · En Asgard lo vas a contenerizar y desplegar, así que déjalo limpio.
