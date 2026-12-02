#!/usr/bin/env bash
# deploy.sh — Despliega bifrost-api a un servidor por SSH, con health check y rollback.
# Uso: deploy.sh [--dry-run] <host_ssh> <tag_git>
#   ej.: deploy.sh lab bifrost-v1.1.0
set -euo pipefail

readonly DIR_REMOTO="bifrost"            # relativo al home del usuario remoto
readonly NOMBRE_IMAGEN="bifrost-api"
readonly PUERTO="${PUERTO_API:-8000}"
AQUI="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
readonly AQUI
DRY_RUN=0

info()  { printf '\033[1;34m[deploy]\033[0m %s\n' "$*"; }
error() { printf '\033[1;31m[deploy]\033[0m %s\n' "$*" >&2; }

ayuda() {
  sed -n '2,4p' "$0" | sed 's/^# \{0,1\}//'
}

ejecutar() {
  if (( DRY_RUN )); then info "(dry-run) $*"; else "$@"; fi
}

remoto() {
  # Ejecuta un comando en el servidor dentro de la carpeta del proyecto
  ejecutar ssh "$HOST" "cd ~/$DIR_REMOTO && $1"
}

verificar_local() {
  [[ -z "$(git status --porcelain)" ]] || { error "Hay cambios sin commit"; exit 1; }
  git rev-parse -q --verify "refs/tags/$TAG" >/dev/null || { error "No existe el tag $TAG"; exit 1; }
  ssh -o BatchMode=yes -o ConnectTimeout=5 "$HOST" true || { error "No hay SSH a $HOST"; exit 1; }
}

construir_y_enviar() {
  local version="$1"
  info "Construyendo $NOMBRE_IMAGEN:$version desde el tag $TAG"
  if (( ! DRY_RUN )); then
    git -c advice.detachedHead=false checkout -q "$TAG"
    trap 'git checkout -q -' EXIT                     # regresa a tu rama pase lo que pase
  fi
  ejecutar docker build -q -t "$NOMBRE_IMAGEN:$version" .
  info "Enviando la imagen al servidor (docker save | docker load)"
  if (( ! DRY_RUN )); then
    docker save "$NOMBRE_IMAGEN:$version" | gzip | ssh "$HOST" 'gunzip | docker load -q'
  fi
  ejecutar ssh "$HOST" "mkdir -p ~/$DIR_REMOTO"
  ejecutar rsync -az compose.yaml "$HOST:~/$DIR_REMOTO/"
}

levantar() {
  local version="$1"
  info "Levantando la versión $version"
  remoto "IMAGEN_API=$NOMBRE_IMAGEN:$version docker compose -f compose.yaml up -d --remove-orphans"
}

main() {
  case "${1:-}" in
    -h|--help) ayuda; exit 0 ;;
    -n|--dry-run) DRY_RUN=1; shift ;;
  esac
  (( $# == 2 )) || { ayuda; exit 2; }

  HOST="$1"
  TAG="$2"
  local version="${TAG#bifrost-}"          # bifrost-v1.1.0 → v1.1.0

  verificar_local
  local anterior
  # shellcheck disable=SC2029  # queremos expandir $DIR_REMOTO localmente
  anterior="$(ssh "$HOST" "cat ~/$DIR_REMOTO/VERSION 2>/dev/null" || true)"
  info "Versión actual en $HOST: ${anterior:-ninguna} → nueva: $version"

  construir_y_enviar "$version"
  levantar "$version"

  if (( DRY_RUN )) || bash "$AQUI/esperar-salud.sh" "http://$HOST:$PUERTO/health" 30 2; then
    remoto "echo $version > VERSION && echo \"\$(date -Is) $version OK\" >> despliegues.log"
    info "✅ $version desplegada en $HOST"
  else
    error "La versión $version no pasó el health check"
    if [[ -n "$anterior" ]]; then
      error "Rollback a $anterior"
      levantar "$anterior"
      remoto "echo \"\$(date -Is) $version FALLÓ → rollback $anterior\" >> despliegues.log"
    fi
    exit 1
  fi
}

main "$@"
