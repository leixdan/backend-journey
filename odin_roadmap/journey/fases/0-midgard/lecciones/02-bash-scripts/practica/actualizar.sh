#!/usr/bin/env bash
# actualizar.sh Actualiza el sistema operativo y paquetes de la distribución elegida
set -euo pipefail

# Constantes de logs
LOG="logs/registro.log"
mkdir -p logs

info()  { printf '\033[1;34m[info]\033[0m %s\n' "$*"; }
error() { printf '\033[1;31m[error]\033[0m %s\n' "$*" >&2; }

distro="$1"

update_debian() {
    # 1. Actualización profunda del sistema y kernel
    sudo apt update && sudo apt full-upgrade -y

    # 2. Eliminar kernels viejos, dependencias huérfanas y caché de paquetes
    sudo apt autoremove --purge -y && sudo apt autoclean && sudo apt clean

    # 3. Limpiar registros (logs) del sistema mayores a 7 días
    sudo journalctl --vacuum-time=7d
}

update_ubuntus() {
    # 1. Actualización profunda (equivalente a dist-upgrade)
    sudo apt update && sudo apt full-upgrade -y

    # 2. Purgar kernels antiguos, configuraciones residuales y caché
    sudo apt autoremove --purge -y && sudo apt clean

    # 3. Limitar logs del sistema a un máximo de 100MB
    sudo journalctl --vacuum-size=100M  
}

update_lubuntu() {
    # 1. Actualización profunda y limpieza de kernels/paquetes
    sudo apt update && sudo apt full-upgrade -y && sudo apt autoremove --purge -y && sudo apt clean

    # 2. Limpiar caché de miniaturas y archivos temporales del usuario
    rm -rf ~/.cache/thumbnails/*

    # 3. Limpiar logs del sistema
    sudo journalctl --vacuum-time=3d    
}

decidir () {
    if [[ "$distro" == "debian" ]]; then
        info "Actializando Debian..."
        update_debian
    elif [[ "$distro" == "ubuntus" ]]; then
        info "Actualizando Ubuntu Server..."
        update_ubuntus
    elif [[ "$distro" == "lubuntu" ]]; then
        info "Actualizando Lubuntu..."
        update_lubuntu
    else
        error "Opción inválida"
        exit 1
    fi
}

main () {
    echo "$(date) - Iniciando el script..." >> "$LOG"
    echo "$(date) - Carpeta creada correctamente." >> "$LOG"
    decidir "$@"
    echo "$(date) - Script terminado, se actualizó ${distro}." >> "$LOG"
}

main "$@"


# Modo estricto, función main y mensajes con funciones info/error.
# Verifica que se ejecute con privilegios (EUID) o usa sudo dentro.
# Ejecuta apt-get update y apt-get upgrade -y.
# Guarda un log con fecha en ~/logs/actualizar-AAAA-MM-DD.log (crea la carpeta si no existe).
# Pasa shellcheck sin advertencias.