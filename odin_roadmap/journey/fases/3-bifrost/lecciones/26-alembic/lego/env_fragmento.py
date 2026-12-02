"""Lego 26 — Fragmento de migrations/env.py (no es un archivo completo).

Reemplaza en tu env.py generado por `alembic init` las partes equivalentes.
"""

from alembic import context

from bifrost import modelos  # noqa: F401  (registra los modelos en Base.metadata)
from bifrost.config import settings
from bifrost.db import Base

config = context.config

# 1) La URL sale de tu configuración (variables de entorno), NO de alembic.ini
config.set_main_option("sqlalchemy.url", settings.database_url)

# 2) Alembic compara contra los metadatos de tus modelos
target_metadata = Base.metadata

# 3) (opcional) en run_migrations_online(), dentro de context.configure(...):
#    compare_type=True   → detecta cambios de tipo de columna
