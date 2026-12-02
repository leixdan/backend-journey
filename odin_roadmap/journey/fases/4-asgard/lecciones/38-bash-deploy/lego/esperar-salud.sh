#!/usr/bin/env bash
# esperar-salud.sh — Espera a que una URL responda 2xx. Sale 0 si responde, 1 si agota intentos.
# Uso: esperar-salud.sh <url> [intentos=30] [segundos_entre_intentos=2]
set -euo pipefail

readonly URL="${1:?Uso: $0 <url> [intentos] [pausa]}"
readonly INTENTOS="${2:-30}"
readonly PAUSA="${3:-2}"

for ((i = 1; i <= INTENTOS; i++)); do
  if curl -fsS --max-time 2 "$URL" >/dev/null 2>&1; then
    echo "✓ $URL respondió (intento $i/$INTENTOS)"
    exit 0
  fi
  printf '… esperando %s (%d/%d)\r' "$URL" "$i" "$INTENTOS"
  sleep "$PAUSA"
done

echo -e "\n✗ $URL no respondió tras $INTENTOS intentos" >&2
exit 1
