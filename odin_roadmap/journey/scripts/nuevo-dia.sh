#!/usr/bin/env bash
# nuevo-dia.sh — Agrega la entrada de hoy al DEVLOG.md (si no existe ya).
# Uso: bash scripts/nuevo-dia.sh
set -euo pipefail

# Ubica la raíz del repo sin importar desde dónde se ejecute el script
RAIZ="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
readonly RAIZ
readonly DEVLOG="$RAIZ/DEVLOG.md"
HOY="$(date +%F)"
readonly HOY

if grep -q "^## $HOY" "$DEVLOG"; then
  echo "Ya existe la entrada de hoy ($HOY) en DEVLOG.md"
  exit 0
fi

cat >> "$DEVLOG" <<EOF

## $HOY

**Lección / proyecto:**

**Qué aprendí (explicado simple):**
-

**Qué me trabó y cómo lo resolví:**
-

**Siguiente paso:**
-

**Ánimo (1–5):**
EOF

echo "✓ Entrada $HOY agregada a DEVLOG.md"
