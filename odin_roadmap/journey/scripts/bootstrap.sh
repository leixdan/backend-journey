#!/usr/bin/env bash
# bootstrap.sh — Prepara un equipo Debian/Ubuntu para el curso Odin.
# Idempotente: puedes correrlo las veces que quieras.
# Uso: bash scripts/bootstrap.sh
set -euo pipefail

readonly PAQUETES_APT=(git curl ca-certificates build-essential shellcheck tree jq make less)

info()  { printf '\033[1;34m[i]\033[0m %s\n' "$*"; }
ok()    { printf '\033[1;32m[✓]\033[0m %s\n' "$*"; }
aviso() { printf '\033[1;33m[!]\033[0m %s\n' "$*"; }

verificar_sistema() {
  if [[ ! -f /etc/os-release ]]; then
    aviso "No encuentro /etc/os-release; este script está pensado para Debian/Ubuntu."
    exit 1
  fi
  # shellcheck disable=SC1091
  source /etc/os-release
  info "Sistema detectado: ${PRETTY_NAME:-desconocido}"
}

instalar_apt() {
  local faltantes=()
  for paquete in "${PAQUETES_APT[@]}"; do
    if ! dpkg -s "$paquete" &>/dev/null; then
      faltantes+=("$paquete")
    fi
  done

  if (( ${#faltantes[@]} == 0 )); then
    ok "Paquetes del sistema ya instalados"
    return
  fi

  info "Instalando: ${faltantes[*]}"
  sudo apt-get update -qq
  sudo apt-get install -y -qq "${faltantes[@]}"
  ok "Paquetes del sistema instalados"
}

instalar_uv() {
  if command -v uv &>/dev/null; then
    ok "uv ya instalado ($(uv --version))"
    return
  fi
  info "Instalando uv (gestor de Python y dependencias)…"
  curl -LsSf https://astral.sh/uv/install.sh | sh
  # El instalador deja uv en ~/.local/bin
  export PATH="$HOME/.local/bin:$PATH"
  ok "uv instalado ($(uv --version))"
}

instalar_python() {
  info "Asegurando Python 3.13 gestionado por uv…"
  uv python install 3.13
  ok "Python 3.13 disponible (uv run python --version)"
}

revisar_git() {
  local nombre correo
  nombre="$(git config --global user.name || true)"
  correo="$(git config --global user.email || true)"
  if [[ -z "$nombre" || -z "$correo" ]]; then
    aviso "Git no tiene identidad configurada. Lo harás en la lección 03:"
    aviso "  git config --global user.name \"Tu Nombre\""
    aviso "  git config --global user.email \"tu@correo.com\""
  else
    ok "Git configurado como: $nombre <$correo>"
  fi
  git config --global init.defaultBranch main
}

resumen() {
  echo
  info "Versiones:"
  printf '  %-10s %s\n' "git" "$(git --version | cut -d' ' -f3)"
  printf '  %-10s %s\n' "uv" "$(uv --version | cut -d' ' -f2)"
  printf '  %-10s %s\n' "bash" "${BASH_VERSION}"
  echo
  ok "¡Listo! Siguiente paso: bash scripts/nuevo-dia.sh"
}

main() {
  verificar_sistema
  instalar_apt
  instalar_uv
  instalar_python
  revisar_git
  resumen
}

main "$@"
