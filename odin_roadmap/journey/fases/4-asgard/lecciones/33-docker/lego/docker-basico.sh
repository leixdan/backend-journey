#!/usr/bin/env bash
# Lego 33 — Ciclo de vida de un contenedor y persistencia con volúmenes.
set -euo pipefail

readonly NOMBRE="lego33-pg"
readonly VOLUMEN="lego33-datos"
readonly IMAGEN="postgres:17-alpine"

paso() { printf '\n\033[1;36m▶ %s\033[0m\n' "$*"; }

limpiar() {
  docker rm -f "$NOMBRE" &>/dev/null || true
}

esperar_pg() {
  for _ in {1..30}; do
    if docker exec "$NOMBRE" pg_isready -U postgres &>/dev/null; then return 0; fi
    sleep 1
  done
  echo "PostgreSQL no respondió" >&2
  return 1
}

levantar() {
  docker run -d --name "$NOMBRE" \
    -e POSTGRES_PASSWORD=lego \
    -v "$VOLUMEN":/var/lib/postgresql/data \
    "$IMAGEN" >/dev/null
  esperar_pg
}

trap limpiar EXIT
limpiar

paso "1. Creo un contenedor con un volumen y escribo datos"
levantar
docker exec "$NOMBRE" psql -U postgres -c \
  "CREATE TABLE IF NOT EXISTS runas (texto text); INSERT INTO runas VALUES ('ᚢ sigo aquí');"

paso "2. BORRO el contenedor por completo"
docker rm -f "$NOMBRE" >/dev/null
docker ps -a --filter "name=$NOMBRE" --format '{{.Names}}' | grep -q . || echo "   (ya no existe)"

paso "3. Creo un contenedor NUEVO con el mismo volumen"
levantar
docker exec "$NOMBRE" psql -U postgres -c "SELECT * FROM runas;"
echo "   → Los datos sobrevivieron: vivían en el volumen, no en el contenedor."

paso "4. Inspección"
docker ps --filter "name=$NOMBRE" --format 'table {{.Names}}\t{{.Image}}\t{{.Status}}'
docker volume inspect "$VOLUMEN" --format 'Volumen en el host: {{.Mountpoint}}'
docker logs --tail 3 "$NOMBRE"

paso "Para borrar también el volumen: docker volume rm $VOLUMEN"
