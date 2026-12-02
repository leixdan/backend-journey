#!/usr/bin/env bash
# vigia.sh — Vigila la API, el disco y los contenedores. Pensado para un timer de systemd.
# Variables opcionales: URL_SALUD, UMBRAL_DISCO (%), NTFY_TOPIC
set -euo pipefail

readonly URL_SALUD="${URL_SALUD:-http://localhost:8000/health}"
readonly UMBRAL_DISCO="${UMBRAL_DISCO:-85}"
readonly NTFY_TOPIC="${NTFY_TOPIC:-}"
problemas=()

log() { logger -t vigia -- "$*" 2>/dev/null || true; echo "$*"; }

alertar() {
  local mensaje="$1"
  log "ALERTA: $mensaje"
  if [[ -n "$NTFY_TOPIC" ]]; then
    curl -fsS --max-time 5 -H "Title: Vigía $(hostname)" -d "$mensaje" \
      "https://ntfy.sh/$NTFY_TOPIC" >/dev/null || log "No pude enviar la notificación"
  fi
}

# 1. Health de la API
if ! respuesta="$(curl -fsS --max-time 5 "$URL_SALUD" 2>&1)"; then
  problemas+=("API sin respuesta sana en $URL_SALUD ($respuesta)")
fi

# 2. Disco
uso_disco="$(df --output=pcent / | tail -1 | tr -dc '0-9')"
if (( uso_disco >= UMBRAL_DISCO )); then
  problemas+=("Disco al ${uso_disco}% (umbral ${UMBRAL_DISCO}%)")
fi

# 3. Contenedores enfermos
if command -v docker &>/dev/null; then
  enfermos="$(docker ps --filter health=unhealthy --format '{{.Names}}' | paste -sd, -)"
  if [[ -n "$enfermos" ]]; then
    problemas+=("Contenedores unhealthy: $enfermos")
  fi
fi

if (( ${#problemas[@]} == 0 )); then
  log "OK: API sana, disco ${uso_disco}%"
  exit 0
fi

for p in "${problemas[@]}"; do alertar "$p"; done
exit 1
