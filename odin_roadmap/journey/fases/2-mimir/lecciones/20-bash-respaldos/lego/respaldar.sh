#!/usr/bin/env bash
# respaldar.sh — Respaldo de PostgreSQL con rotación, bloqueo y verificación.
# Uso: respaldar.sh [base] [carpeta_destino] [dias_a_conservar]
set -euo pipefail

readonly BASE="${1:-odin}"
readonly DESTINO="${2:-$HOME/respaldos}"
readonly DIAS="${3:-7}"
MARCA="$(date +%F_%H%M%S)"
readonly MARCA
readonly ARCHIVO="$DESTINO/$BASE-$MARCA.dump"
readonly CANDADO="/tmp/respaldar-$BASE.lock"
readonly TMP="$ARCHIVO.tmp"

log() {
  # A la terminal y al journal del sistema (consúltalo con: journalctl -t respaldar)
  echo "[$(date +%T)] $*"
  logger -t respaldar -- "$*" 2>/dev/null || true
}

fallar() {
  log "ERROR: $*"
  exit 1
}

main() {
  # flock: si ya hay un respaldo de esta base corriendo, sal sin hacer nada
  exec 9>"$CANDADO"
  flock -n 9 || fallar "Ya hay un respaldo de '$BASE' en curso"

  command -v pg_dump &>/dev/null || fallar "pg_dump no está instalado"
  mkdir -p "$DESTINO"

  trap 'rm -f "$TMP"' EXIT                     # borra el temporal si algo falla

  log "Respaldando '$BASE' → $ARCHIVO"
  pg_dump -Fc "$BASE" > "$TMP" || fallar "pg_dump falló"

  # Verificación: ¿pg_restore puede leer el archivo?
  pg_restore -l "$TMP" > /dev/null || fallar "El respaldo no es legible"

  mv "$TMP" "$ARCHIVO"                       # escritura atómica
  log "OK: $(du -h "$ARCHIVO" | cut -f1)"

  # Rotación: borra respaldos de esta base con más de N días
  local borrados
  borrados=$(find "$DESTINO" -name "$BASE-*.dump" -type f -mtime +"$DIAS" -print -delete | wc -l)
  log "Rotación: $borrados respaldo(s) con más de $DIAS días eliminados"
}

main "$@"
