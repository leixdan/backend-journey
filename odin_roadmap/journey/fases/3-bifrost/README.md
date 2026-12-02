# ᛒ Fase 3 · Bifröst — El puente

> **Semanas 6–8 · 4–24 ene** · El Bifröst une Midgard con Asgard. Tu API unirá
> tu base de datos con el mundo: cualquier app podrá hablar con ella por HTTP.

## 🎯 Al terminar esta fase podrás

- Diseñar APIs REST con buenos recursos, métodos y códigos de estado
- Construir APIs con FastAPI + Pydantic, validadas y autodocumentadas
- Persistir con SQLAlchemy 2 y versionar el esquema con Alembic
- Organizar el código en capas (router → servicio → repositorio)
- Proteger endpoints con contraseñas *hasheadas* y JWT
- Probar la API de punta a punta y configurarla con variables de entorno

## 📚 Lecciones

| # | Lección | Idea clave |
|---|---|---|
| 21 | [HTTP y REST](lecciones/21-http-rest/README.md) | Recursos + verbos + códigos |
| 22 | [FastAPI: primeros pasos](lecciones/22-fastapi/README.md) | Type hints = validación + docs |
| 23 | [Pydantic y esquemas](lecciones/23-pydantic/README.md) | Un esquema por intención |
| 24 | [CRUD y tests de API](lecciones/24-crud-tests/README.md) | Cada endpoint, su test |
| 25 | [SQLAlchemy 2](lecciones/25-sqlalchemy/README.md) | El ORM habla SQL por ti |
| 26 | [Migraciones con Alembic](lecciones/26-alembic/README.md) | El esquema también se versiona |
| 27 | [Arquitectura en capas](lecciones/27-capas/README.md) | Cada capa, una razón para cambiar |
| 28 | [Errores y logging](lecciones/28-errores-logging/README.md) | Errores predecibles, logs útiles |
| 29 | [Autenticación con JWT](lecciones/29-auth-jwt/README.md) | Nunca guardes contraseñas |
| 30 | [Tests de integración](lecciones/30-tests-integracion/README.md) | Prueba como en producción |
| 31 | [Configuración y secretos](lecciones/31-configuracion/README.md) | Config en el entorno, no en el código |
| 32 | [Documentar la API](lecciones/32-documentar/README.md) | Si no está escrito, no existe |

## 🛠️ Proyecto de fase: `bifrost-api`

Especificación: [proyecto.md](proyecto.md) · Se construye en 3 hitos (uno por semana).

## ▶️ Cómo correr los legos de esta fase

Sin crear proyecto, con dependencias temporales de uv:

```bash
uv run --with "fastapi[standard]" fastapi dev lego/main.py
uv run --with "fastapi[standard]" --with pytest pytest lego/ -v
```

Cada lección indica el comando exacto.

## 🧠 Repaso del viernes

**Semana 6**
1. ¿Qué diferencia hay entre PUT y PATCH? ¿Cuáles métodos son idempotentes?
2. ¿Qué código devuelves al crear? ¿Y si falla la validación? ¿Y si no existe?
3. Diseña las rutas REST para "los préstamos de un socio".
4. ¿Qué hace FastAPI con los type hints de una función?
5. ¿Por qué separar `LibroCrear` de `LibroLeer`?
6. ¿Qué es `TestClient` y por qué no necesita un servidor corriendo?

**Semana 7**
1. ¿Qué es una `Session` de SQLAlchemy y cuándo se hace commit?
2. ¿Por qué no usar `create_all()` en producción?
3. ¿Qué debes revisar en una migración autogenerada antes de aplicarla?
4. Dibuja las capas de tu API y qué puede importar cada una.
5. ¿Qué es `Depends` y cómo ayuda a los tests?
6. ¿Por qué un servicio no debería lanzar `HTTPException`?

**Semana 8**
1. ¿Qué diferencia hay entre *hashear* y cifrar? ¿Por qué Argon2/bcrypt y no SHA-256?
2. ¿Qué contiene un JWT? ¿Está cifrado?
3. ¿Qué diferencia hay entre 401 y 403?
4. ¿Cómo aíslas cada test de integración para que no se afecten entre sí?
5. ¿Qué es la metodología *12-factor* respecto a la configuración?
6. ¿Qué es un ADR y cuándo escribes uno?
