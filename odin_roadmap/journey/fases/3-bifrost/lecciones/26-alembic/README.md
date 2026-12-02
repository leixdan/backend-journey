# 26 · Migraciones con Alembic

> Bifröst · Semana 7 · ⏱️ 60 min

## 🎯 Objetivos

- Entender por qué el esquema de la base también se versiona
- Configurar Alembic con tus modelos y tu `DATABASE_URL`
- Generar, **revisar**, aplicar y revertir migraciones
- Escribir una migración de datos a mano

## 📖 Teoría

### El problema

En tu laptop haces `ALTER TABLE` a mano. En el servidor se te olvida. Tres meses después
nadie sabe qué versión del esquema tiene cada base. **Las migraciones** son scripts
numerados y versionados en Git que llevan la base de la versión N a la N+1 (y de vuelta).
Alembic guarda en la tabla `alembic_version` en qué versión está cada base.

### Configuración

```bash
uv add alembic
uv run alembic init migrations
```

En `migrations/env.py` conecta Alembic con tus modelos y tu configuración:

```python
from bifrost.config import settings
from bifrost.db import Base
from bifrost import modelos  # noqa: F401  ← importa los modelos para registrarlos

config.set_main_option("sqlalchemy.url", settings.database_url)
target_metadata = Base.metadata
```

### El ciclo

```bash
uv run alembic revision --autogenerate -m "crea tablas iniciales"   # compara modelos vs base
# 👀 ABRE Y REVISA el archivo generado en migrations/versions/
uv run alembic upgrade head        # aplica todo lo pendiente
uv run alembic current             # ¿en qué versión estoy?
uv run alembic history             # lista de migraciones
uv run alembic downgrade -1        # revierte la última
```

### Revisa SIEMPRE la autogenerada

`--autogenerate` **no detecta** todo: renombrar una columna lo interpreta como "borrar +
crear" (¡pierdes los datos!), y no ve algunos cambios de tipo, restricciones con nombre ni
datos. Es un borrador, no la verdad.

### Reglas de oro

1. Una migración aplicada en otra base **nunca se edita**: se crea una nueva.
2. Cada migración tiene `upgrade()` **y** `downgrade()` funcionales.
3. Pruébalas: `upgrade head` → `downgrade base` → `upgrade head` en una base de prueba.
4. En producción, `create_all()` queda prohibido: solo Alembic toca el esquema.

### Migración de datos

```python
def upgrade() -> None:
    op.add_column("socios", sa.Column("activo", sa.Boolean(), nullable=True))
    op.execute("UPDATE socios SET activo = true")          # rellena los existentes
    op.alter_column("socios", "activo", nullable=False)     # ahora sí, obligatoria
```

Patrón en 3 pasos para agregar una columna obligatoria a una tabla con datos.

## 🧱 Legos

- `lego/env_fragmento.py` — las líneas que cambias en `env.py`.
- `lego/0002_socios_activo.py` — ejemplo de migración de datos con upgrade y downgrade.
- `lego/probar-migraciones.sh` — el ciclo up → down → up automatizado.

## 🏋️ Ejercicio incremental — Hito 2

- 🟢 **Base**
  1. Configura Alembic en `bifrost-api` leyendo la URL de la configuración.
  2. Crea la base `bifrost` y genera la migración inicial a partir de tus modelos. Revísala.
  3. Aplica, revierte y vuelve a aplicar con `probar-migraciones.sh`.
  4. Agrega `socios.activo` con el patrón de 3 pasos como segunda migración.
- 🟡 **Reto** — Agrega los índices de las FKs que justificaste en Mímir como migración.
- 🔴 **Extra** — Renombra una columna con `op.alter_column(..., new_column_name=...)` y
  comprueba que no pierdes datos (a diferencia de lo que habría hecho autogenerate).

## ✅ Checklist "lo domino"

- [ ] Explico qué problema resuelven las migraciones
- [ ] Configuro Alembic con mis modelos y mi URL
- [ ] Genero, reviso, aplico y revierto migraciones
- [ ] Escribo migraciones de datos con el patrón de 3 pasos

## 🔗 Para profundizar

- [Tutorial de Alembic](https://alembic.sqlalchemy.org/en/latest/tutorial.html)
- [Qué detecta autogenerate (y qué no)](https://alembic.sqlalchemy.org/en/latest/autogenerate.html#what-does-autogenerate-detect-and-what-does-it-not-detect)
