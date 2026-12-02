#!/usr/bin/env bash
# endurecer-servidor.sh — Endurecimiento básico de un Ubuntu Server de laboratorio.
# Ejecútalo EN EL SERVIDOR: sudo bash endurecer-servidor.sh <usuario_deploy> [puerto_api]
set -euo pipefail

readonly USUARIO="${1:?Uso: sudo bash $0 <usuario_deploy> [puerto_api]}"
readonly PUERTO_API="${2:-8000}"
readonly USUARIO_ACTUAL="${SUDO_USER:?Ejecuta con sudo desde tu usuario normal}"

info() { printf '\033[1;34m[i]\033[0m %s\n' "$*"; }
ok()   { printf '\033[1;32m[✓]\033[0m %s\n' "$*"; }

if [[ "$EUID" -ne 0 ]]; then
  echo "Este script necesita sudo" >&2
  exit 1
fi

cat <<EOF
Este script va a:
  1. Crear el usuario '$USUARIO' (grupo docker) y copiarle tus llaves SSH
  2. Desactivar el login por contraseña y el de root por SSH
  3. Configurar ufw: permitir 22/tcp y $PUERTO_API/tcp, bloquear lo demás
  4. Activar actualizaciones de seguridad automáticas
EOF
read -r -p "¿Continuar? [s/N] " respuesta
[[ "$respuesta" =~ ^[sS]$ ]] || { echo "Cancelado."; exit 0; }

# 1. Usuario de despliegue
if id "$USUARIO" &>/dev/null; then
  ok "El usuario $USUARIO ya existe"
else
  adduser --disabled-password --gecos "" "$USUARIO"
  ok "Usuario $USUARIO creado"
fi
if getent group docker &>/dev/null; then
  usermod -aG docker "$USUARIO"
  ok "$USUARIO agregado al grupo docker"
fi

origen="/home/$USUARIO_ACTUAL/.ssh/authorized_keys"
if [[ ! -s "$origen" ]]; then
  echo "✗ $USUARIO_ACTUAL no tiene llaves en $origen. Usa ssh-copy-id primero." >&2
  exit 1
fi
install -d -m 700 -o "$USUARIO" -g "$USUARIO" "/home/$USUARIO/.ssh"
install -m 600 -o "$USUARIO" -g "$USUARIO" "$origen" "/home/$USUARIO/.ssh/authorized_keys"
ok "Llaves copiadas a $USUARIO"

# 2. SSH: solo llaves, sin root (archivo drop-in, no editamos el original)
cat > /etc/ssh/sshd_config.d/10-odin.conf <<'EOF'
PasswordAuthentication no
KbdInteractiveAuthentication no
PermitRootLogin no
EOF
sshd -t                                    # valida la configuración antes de aplicarla
systemctl reload ssh
ok "SSH: solo llaves, root deshabilitado"

# 3. Firewall
apt-get install -y -qq ufw
ufw default deny incoming
ufw default allow outgoing
ufw allow 22/tcp
ufw allow "$PUERTO_API"/tcp
ufw --force enable
ok "ufw activo: 22 y $PUERTO_API abiertos"

# 4. Actualizaciones automáticas de seguridad
apt-get install -y -qq unattended-upgrades
dpkg-reconfigure -f noninteractive unattended-upgrades
ok "Actualizaciones de seguridad automáticas activadas"

info "⚠️  NO cierres esta sesión. En OTRA terminal prueba: ssh $USUARIO@$(hostname -I | awk '{print $1}')"
info "⚠️  Ojo: Docker publica puertos saltándose ufw; publica solo los que necesites."
