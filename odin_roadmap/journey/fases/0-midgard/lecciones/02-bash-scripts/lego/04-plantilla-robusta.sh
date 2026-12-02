#!/usr/bin/env bash
# plantilla-robusta.sh — Plantilla base para cualquier script nuevo.
# Uso: plantilla-robusta.sh [-h|--help] [-n|--dry-run] [-v|--verbose]
set -euo pipefail

SCRIPT="$(basename "$0")"
readonly SCRIPT
DRY_RUN=0
VERBOSE=0

info()  { printf '\033[1;34m[info]\033[0m %s\n' "$*"; }
error() { printf '\033[1;31m[error]\033[0m %s\n' "$*" >&2; }
debug() { if (( VERBOSE )); then printf '[debug] %s\n' "$*"; fi; }

ayuda() {
  cat <<EOF
Uso: $SCRIPT [opciones]

Opciones:
  -n, --dry-run   Muestra lo que haría sin ejecutarlo
  -v, --verbose   Más detalle
  -h, --help      Esta ayuda
EOF
}

# Ejecuta un comando, o solo lo muestra en modo dry-run
ejecutar() {
  if (( DRY_RUN )); then
    info "(dry-run) $*"
  else
    debug "ejecutando: $*"
    "$@"
  fi
}

parsear_argumentos() {
  while (( $# > 0 )); do
    case "$1" in
      -n|--dry-run) DRY_RUN=1 ;;
      -v|--verbose) VERBOSE=1 ;;
      -h|--help) ayuda; exit 0 ;;
      *) error "Opción desconocida: $1"; ayuda; exit 2 ;;
    esac
    shift
  done
}

main() {
  parsear_argumentos "$@"
  info "Iniciando $SCRIPT (dry-run=$DRY_RUN)"
  ejecutar mkdir -p /tmp/odin-demo
  ejecutar touch /tmp/odin-demo/ok.txt
  info "Listo"
}

main "$@"
