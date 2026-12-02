# 37 · SSH y tu servidor

> Asgard · Semana 10 · ⏱️ 60 min · 🐚 Bash + administración

## 🎯 Objetivos

- Usar SSH con llaves y un `~/.ssh/config` cómodo
- Endurecer tu Ubuntu Server: usuario de despliegue, solo llaves, firewall y actualizaciones
- Copiar archivos con `scp` y `rsync`
- Ejecutar comandos remotos desde scripts

## 📖 Teoría

### Llaves SSH

Ya creaste tu llave `ed25519` en la lección 03. La **pública** se instala en el servidor;
la **privada** nunca sale de tu máquina.

```bash
ssh-copy-id daniel@192.168.1.50          # instala tu llave pública en el servidor
ssh daniel@192.168.1.50                  # ya no pide contraseña
```

### ~/.ssh/config: alias para tus equipos

```text
Host lab
    HostName 192.168.1.50
    User deploy
    IdentityFile ~/.ssh/id_ed25519
```

Ahora: `ssh lab`, `scp archivo lab:~/`, `rsync -az carpeta/ lab:~/carpeta/`.

### Endurecimiento mínimo (para un servidor de laboratorio)

| Medida | Por qué |
|---|---|
| Usuario `deploy` con acceso a Docker y sin sudo general | Si se compromete, el daño es limitado |
| `PasswordAuthentication no` | Elimina los ataques de fuerza bruta a contraseñas |
| `PermitRootLogin no` | Nadie entra directo como root |
| `ufw` permitiendo solo 22 y 8000 | Lo que no se usa, no se expone |
| `unattended-upgrades` | Parches de seguridad automáticos |

⚠️ **Regla de oro:** antes de desactivar las contraseñas, verifica en **otra terminal** que
puedes entrar con tu llave. Nunca cierres la sesión desde la que estás cambiando la configuración
de SSH hasta comprobar que puedes abrir una nueva.

### Comandos remotos

```bash
ssh lab 'docker ps'                                   # ejecuta y regresa
ssh lab 'bash -s' < script-local.sh                   # corre un script local en el servidor
rsync -az --delete ./compose.yaml lab:~/bifrost/      # sincroniza archivos
```

## 🧱 Legos

- `lego/ssh-config.ejemplo` — plantilla para tu `~/.ssh/config`.
- `lego/endurecer-servidor.sh` — se ejecuta **en el servidor** con sudo; pide confirmación y
  verifica que el usuario tenga una llave antes de desactivar las contraseñas.

```bash
scp lego/endurecer-servidor.sh daniel@192.168.1.50:~
ssh daniel@192.168.1.50
sudo bash endurecer-servidor.sh deploy
```

## 🏋️ Ejercicio incremental

- 🟢 **Base**
  1. Configura `~/.ssh/config` con alias para tus 3 equipos (2 Debian, 1 Ubuntu Server).
  2. Instala Docker en el servidor y ejecuta `endurecer-servidor.sh`.
  3. Desde tu laptop: `ssh lab 'docker run --rm hello-world'` funciona con el usuario `deploy`.
  4. Comprueba que entrar con contraseña ya **no** funciona:
     `ssh -o PubkeyAuthentication=no deploy@lab` debe fallar.
- 🟡 **Reto** — Retoma el 🔴 de la lección 02: tu script de actualización ahora actualiza
  los 3 equipos por SSH en un solo comando y te da un resumen.
- 🔴 **Extra** — Instala `fail2ban` y revisa `sudo fail2ban-client status sshd`.

## ✅ Checklist "lo domino"

- [ ] Entro a mis equipos con llaves y alias de `~/.ssh/config`
- [ ] Mi servidor tiene usuario de despliegue, solo llaves, ufw y actualizaciones automáticas
- [ ] Copio archivos con `scp`/`rsync` y ejecuto comandos remotos desde scripts

## 🔗 Para profundizar

- [Ubuntu Server: OpenSSH](https://documentation.ubuntu.com/server/how-to/security/openssh-server/)
- [Ubuntu Server: firewall (ufw)](https://documentation.ubuntu.com/server/how-to/security/firewalls/)
