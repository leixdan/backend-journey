#!/usr/bin/env bash
# restaurar.sh — Restaura un .dump en una base NUEVA y compara conteos con la original.
# Uso: restaurar.sh <archivo.dump> <base_nueva> [base_original]
set -euo pipefail

if (( $# < 2 )); then
  echo "Uso: $0 <archivo.dump> <base_nueva> [base_original]" >&2
  exit 2
fi

readonly DUMP="$1"
readonly NUEVA="$2"
readonly ORIGINAL="${3:-odin}"

[[ -f "$DUMP" ]] || { echo "✗ No existe $DUMP" >&2; exit 1; }

if psql -lqt | cut -d'|' -f1 | grep -qw "$NUEVA"; then
  echo "✗ La base '$NUEVA' ya existe. Bórrala con: dropdb $NUEVA" >&2
  exit 1
fi

createdb "$NUEVA"
pg_restore --no-owner -d "$NUEVA" "$DUMP"
echo "✓ Restaurado en '$NUEVA'"

contar() {
  psql -tA -d "$1" -c "SELECT string_agg(relname || '=' || n_live_tup, ' ' ORDER BY relname)
                       FROM pg_stat_user_tables;"
}

# Las estadísticas se actualizan con ANALYZE
psql -q -d "$NUEVA" -c 'ANALYZE;'
psql -q -d "$ORIGINAL" -c 'ANALYZE;'

echo "Original : $(contar "$ORIGINAL")"
echo "Restaurada: $(contar "$NUEVA")"
