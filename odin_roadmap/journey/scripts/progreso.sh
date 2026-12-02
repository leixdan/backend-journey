#!/usr/bin/env bash
# progreso.sh — Muestra el avance por fase contando checklists marcados.
# Uso: bash scripts/progreso.sh
set -euo pipefail

RAIZ="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
readonly RAIZ

barra() {
  local hechas=$1 total=$2 ancho=20 llenas
  if (( total == 0 )); then
    llenas=0
  else
    llenas=$(( hechas * ancho / total ))
  fi
  printf '['
  printf '%*s' "$llenas" '' | tr ' ' '#'
  printf '%*s' "$(( ancho - llenas ))" '' | tr ' ' '.'
  printf ']'
}

total_hechas=0
total_items=0

printf '\n%-14s %-22s %s\n' "FASE" "AVANCE" "CHECKS"
printf '%s\n' "------------------------------------------------"

for fase_dir in "$RAIZ"/fases/*/; do
  fase="$(basename "$fase_dir")"
  # grep -c devuelve 1 si no hay coincidencias; "|| true" evita que set -e aborte
  hechas=$(cat "$fase_dir"lecciones/*/README.md 2>/dev/null | grep -c '^- \[x\]' || true)
  pendientes=$(cat "$fase_dir"lecciones/*/README.md 2>/dev/null | grep -c '^- \[ \]' || true)
  items=$(( hechas + pendientes ))
  total_hechas=$(( total_hechas + hechas ))
  total_items=$(( total_items + items ))
  printf '%-14s %s %3d/%-3d\n' "$fase" "$(barra "$hechas" "$items")" "$hechas" "$items"
done

printf '%s\n' "------------------------------------------------"
porcentaje=0
if (( total_items > 0 )); then
  porcentaje=$(( total_hechas * 100 / total_items ))
fi
printf '%-14s %s %d%%\n\n' "TOTAL" "$(barra "$total_hechas" "$total_items")" "$porcentaje"
