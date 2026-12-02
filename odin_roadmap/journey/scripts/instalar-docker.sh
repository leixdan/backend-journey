#!/usr/bin/env bash
# instalar-docker.sh — Instala Docker Engine desde el repositorio oficial.
# Basado en https://docs.docker.com/engine/install/ (Debian y Ubuntu).
# Uso: bash scripts/instalar-docker.sh
set -euo pipefail

if command -v docker &>/dev/null; then
  echo "✓ Docker ya está instalado: $(docker --version)"
  exit 0
fi

# shellcheck disable=SC1091
source /etc/os-release
case "$ID" in
  debian|ubuntu) ;;
  *) echo "✗ Distribución no soportada por este script: $ID" >&2; exit 1 ;;
esac

echo "→ Agregando la llave GPG y el repositorio de Docker para $ID ($VERSION_CODENAME)"
sudo apt-get update -qq
sudo apt-get install -y -qq ca-certificates curl
sudo install -m 0755 -d /etc/apt/keyrings
sudo curl -fsSL "https://download.docker.com/linux/$ID/gpg" -o /etc/apt/keyrings/docker.asc
sudo chmod a+r /etc/apt/keyrings/docker.asc

echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.asc] \
https://download.docker.com/linux/$ID $VERSION_CODENAME stable" \
  | sudo tee /etc/apt/sources.list.d/docker.list >/dev/null

echo "→ Instalando Docker Engine y el plugin de Compose"
sudo apt-get update -qq
sudo apt-get install -y -qq docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin

echo "→ Agregando a $USER al grupo docker (para no usar sudo)"
sudo usermod -aG docker "$USER"

echo "✓ Docker instalado. Cierra sesión y vuelve a entrar (o ejecuta: newgrp docker)."
echo "  Prueba: docker run --rm hello-world"
