#!/usr/bin/env bash
# Lego 02.1 — Variables, argumentos y sustitución de comandos.
# Uso: bash 01-variables.sh [nombre]
set -euo pipefail

nombre="${1:-viajero}"            # primer argumento o "viajero" por defecto
readonly REINO="Midgard"
hoy="$(date +%F)"
archivos_aqui="$(find . -maxdepth 1 -type f | wc -l)"

echo "Hola, $nombre. Bienvenido a $REINO."
echo "Hoy es $hoy y en esta carpeta hay $archivos_aqui archivos."
echo "Este script se llama: $0 y recibió $# argumento(s)."

# Comillas simples = texto literal
# shellcheck disable=SC2016  # aquí queremos el texto literal
echo 'Esto no se expande: $nombre'

# Aritmética
dias_curso=84
semanas=$(( dias_curso / 7 ))
echo "El curso dura $semanas semanas."
