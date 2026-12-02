#!/usr/bin/env bash
# Lego 21 — Recetas de curl contra httpbin.org (un servicio de pruebas HTTP).
set -euo pipefail

readonly BASE="https://httpbin.org"
titulo() { printf '\n\033[1;36m▶ %s\033[0m\n' "$*"; }

command -v jq &>/dev/null || { echo "Instala jq: sudo apt install jq" >&2; exit 1; }

titulo "GET con query params"
curl -s "$BASE/get?genero=novela&limit=5" | jq '.args'

titulo "POST con JSON"
curl -s -X POST "$BASE/post" \
  -H "Content-Type: application/json" \
  -d '{"titulo": "Pedro Páramo", "anio": 1955}' | jq '.json'

titulo "Header de autorización"
curl -s "$BASE/bearer" -H "Authorization: Bearer token-de-prueba" | jq

titulo "Solo el código de estado"
for codigo in 200 201 404 422 500; do
  printf '%s → ' "$codigo"
  curl -s -o /dev/null -w "%{http_code}\n" "$BASE/status/$codigo"
done

titulo "Headers de la respuesta (-I)"
curl -sI "$BASE/get" | head -5
