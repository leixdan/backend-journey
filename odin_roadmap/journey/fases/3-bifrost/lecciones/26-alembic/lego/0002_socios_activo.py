"""agrega socios.activo (ejemplo de migración de datos)

Revision ID: 0002
Revises: 0001
"""

import sqlalchemy as sa
from alembic import op

revision = "0002"
down_revision = "0001"
branch_labels = None
depends_on = None


def upgrade() -> None:
    # Paso 1: columna que admite NULL (las filas existentes no tienen valor)
    op.add_column("socios", sa.Column("activo", sa.Boolean(), nullable=True))
    # Paso 2: rellenar los datos existentes
    op.execute("UPDATE socios SET activo = true")
    # Paso 3: ahora sí, obligatoria y con valor por defecto para filas nuevas
    op.alter_column("socios", "activo", nullable=False, server_default=sa.true())


def downgrade() -> None:
    op.drop_column("socios", "activo")
