#!/usr/bin/env bash
# check.sh — "¿Está listo para commit?" Corre formato, lint y tests.
# Uso: bash scripts/check.sh proyectos/draupnir
set -euo pipefail

proyecto="${1:-.}"

if [[ ! -f "$proyecto/pyproject.toml" ]]; then
  echo "✗ '$proyecto' no parece un proyecto Python (falta pyproject.toml)" >&2
  exit 2
fi

cd "$proyecto"

paso() { printf '\n\033[1;36m▶ %s\033[0m\n' "$*"; }

paso "Formato (ruff format --check)"
uv run ruff format --check .

paso "Lint (ruff check)"
uv run ruff check .

paso "Tests (pytest)"
uv run pytest -q

printf '\n\033[1;32m✓ Todo en verde. Listo para commit.\033[0m\n'
