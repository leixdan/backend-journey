#!/usr/bin/env bash
# probar-migraciones.sh — Verifica que las migraciones suben, bajan y vuelven a subir.
# Uso (desde la raíz del proyecto): bash probar-migraciones.sh [base_de_prueba]
set -euo pipefail

readonly BASE="${1:-bifrost_migraciones}"

dropdb --if-exists "$BASE"
createdb "$BASE"
trap 'dropdb --if-exists "$BASE"' EXIT

export DATABASE_URL="postgresql+psycopg:///$BASE"

echo "▶ upgrade head";   uv run alembic upgrade head
echo "▶ downgrade base"; uv run alembic downgrade base
echo "▶ upgrade head";   uv run alembic upgrade head
echo "▶ ¿Quedó algo sin migrar? (no debería generar cambios)"
uv run alembic check

echo "✓ Las migraciones son reversibles y están al día"
