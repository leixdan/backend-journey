#!/usr/bin/env bash
# setup-db.sh — Crea tu rol de PostgreSQL y la base "odin" con la biblioteca de práctica.
# Idempotente. Uso: bash setup-db.sh [nombre_base]
set -euo pipefail

readonly BASE="${1:-odin}"
DATOS="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../../datos" && pwd)"
readonly DATOS

if ! command -v psql &>/dev/null; then
  echo "✗ PostgreSQL no está instalado. Ejecuta: sudo apt install postgresql" >&2
  exit 1
fi

# 1) Rol con tu mismo nombre de usuario (autenticación peer)
if sudo -u postgres psql -tAc "SELECT 1 FROM pg_roles WHERE rolname = '$USER'" | grep -q 1; then
  echo "✓ El rol '$USER' ya existe"
else
  sudo -u postgres createuser --createdb "$USER"
  echo "✓ Rol '$USER' creado (puede crear bases)"
fi

# 2) Base de datos
if psql -lqt | cut -d'|' -f1 | grep -qw "$BASE"; then
  echo "✓ La base '$BASE' ya existe"
else
  createdb "$BASE"
  echo "✓ Base '$BASE' creada"
fi

# 3) Esquema y datos (re-ejecutable: el esquema hace DROP ... IF EXISTS)
psql -q -v ON_ERROR_STOP=1 -d "$BASE" -f "$DATOS/esquema.sql"
psql -q -v ON_ERROR_STOP=1 -d "$BASE" -f "$DATOS/semilla.sql"
echo "✓ Biblioteca cargada en '$BASE'"

psql -d "$BASE" -c "SELECT 'libros' AS tabla, count(*) FROM libros
                    UNION ALL SELECT 'prestamos', count(*) FROM prestamos;"
