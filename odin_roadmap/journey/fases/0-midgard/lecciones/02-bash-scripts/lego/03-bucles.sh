#!/usr/bin/env bash
# Lego 02.3 — Bucles for, while y lectura de archivos línea por línea.
set -euo pipefail

echo "--- for sobre una lista ---"
for reino in Asgard Midgard Jotunheim; do
  echo "Visitando $reino"
done

echo "--- for con rango ---"
for i in {1..3}; do
  echo "Iteración $i"
done

echo "--- while leyendo un archivo ---"
tmp="$(mktemp)"
trap 'rm -f "$tmp"' EXIT          # limpia el archivo temporal al salir, pase lo que pase
printf "web-01 activo\ndb-01 caído\ncache-01 activo\n" > "$tmp"

caidos=0
while read -r servidor estado; do
  if [[ "$estado" == "caído" ]]; then
    echo "🔴 $servidor"
    caidos=$(( caidos + 1 ))
  else
    echo "🟢 $servidor"
  fi
done < "$tmp"

echo "Servidores caídos: $caidos"
