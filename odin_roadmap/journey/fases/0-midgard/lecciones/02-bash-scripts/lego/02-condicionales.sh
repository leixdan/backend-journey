#!/usr/bin/env bash
# Lego 02.2 — Condicionales y pruebas sobre archivos.
# Uso: bash 02-condicionales.sh <ruta>
set -euo pipefail

if (( $# < 1 )); then
  echo "Uso: $0 <ruta>" >&2
  exit 2
fi

ruta="$1"

if [[ -d "$ruta" ]]; then
  echo "📁 '$ruta' es una carpeta con $(find "$ruta" -maxdepth 1 | wc -l) elementos"
elif [[ -f "$ruta" ]]; then
  echo "📄 '$ruta' es un archivo de $(wc -c < "$ruta") bytes"
  if [[ -x "$ruta" ]]; then
    echo "   y es ejecutable"
  fi
else
  echo "❓ '$ruta' no existe" >&2
  exit 1
fi

# ¿Existe un comando?
for herramienta in git uv docker; do
  if command -v "$herramienta" &>/dev/null; then
    echo "✓ $herramienta instalado"
  else
    echo "✗ $herramienta NO instalado"
  fi
done
