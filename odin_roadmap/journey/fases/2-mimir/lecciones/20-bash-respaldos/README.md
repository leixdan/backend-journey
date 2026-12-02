# 20 · Bash: respaldos automáticos

> Mímir · Semana 5 · ⏱️ 60 min · 🐚 Bash nivel 2: automatización real

## 🎯 Objetivos

- Respaldar y restaurar con `pg_dump` / `pg_restore`
- Escribir un script de respaldo robusto: logs, rotación, bloqueo y códigos de salida
- Programarlo con un *timer* de `systemd` (y conocer `cron`)
- **Probar la restauración**: un respaldo no probado no existe

## 📖 Teoría

### pg_dump y pg_restore

```bash
pg_dump -Fc odin > odin.dump              # formato custom: comprimido y flexible
pg_restore -d odin_restaurada odin.dump   # restaura en otra base
pg_restore -l odin.dump                   # lista el contenido sin restaurar
pg_dump odin > odin.sql                   # texto plano: legible, más grande
```

### Ingredientes de un script de respaldo profesional

| Ingrediente | Para qué | Cómo |
|---|---|---|
| Modo estricto | Fallar fuerte | `set -euo pipefail` |
| Nombre con fecha | Distinguir respaldos | `odin-$(date +%F_%H%M).dump` |
| Escritura atómica | No dejar respaldos a medias | Escribir `.tmp` y luego `mv` |
| Rotación | No llenar el disco | `find ... -mtime +7 -delete` |
| Bloqueo | No correr dos a la vez | `flock` |
| Log | Saber qué pasó a las 3 a. m. | `logger` (journal) o archivo |
| Código de salida | Que systemd sepa si falló | `exit 1` |
| Verificación | Saber que sirve | `pg_restore -l` sobre el archivo |

### `trap`: limpieza garantizada

```bash
tmp="$(mktemp)"
trap 'rm -f "$tmp"' EXIT       # se ejecuta al salir, haya error o no
```

### cron vs systemd timers

```bash
# cron (clásico): crontab -e
30 3 * * * /home/daniel/bin/respaldar.sh

# systemd timer (moderno): logs en journalctl, reintentos, Persistent=true
systemctl --user enable --now respaldo-odin.timer
systemctl --user list-timers
journalctl --user -u respaldo-odin.service
```

Usaremos **timers de usuario** (`~/.config/systemd/user/`): no requieren root.
`Persistent=true` ejecuta el respaldo pendiente si el equipo estaba apagado a la hora programada.
Para que corran sin sesión abierta (en tu servidor): `sudo loginctl enable-linger $USER`.

## 🧱 Legos

```text
lego/
├── respaldar.sh            ← respaldo con rotación, flock, verificación y log
├── restaurar.sh            ← restaura un .dump en una base nueva y compara conteos
├── respaldo-odin.service
└── respaldo-odin.timer
```

```bash
bash lego/respaldar.sh odin ~/respaldos
ls -lh ~/respaldos
bash lego/restaurar.sh ~/respaldos/odin-*.dump odin_prueba
```

## 🏋️ Ejercicio incremental

- 🟢 **Base**
  1. Lee `respaldar.sh` línea por línea; anota en tu DEVLOG lo que no conocías.
  2. Instala el timer:
     ```bash
     mkdir -p ~/.local/bin ~/.config/systemd/user
     cp lego/respaldar.sh ~/.local/bin/ && chmod +x ~/.local/bin/respaldar.sh
     cp lego/respaldo-odin.{service,timer} ~/.config/systemd/user/
     systemctl --user daemon-reload
     systemctl --user enable --now respaldo-odin.timer
     systemctl --user start respaldo-odin.service      # pruébalo ya
     journalctl --user -u respaldo-odin.service -n 20
     ```
  3. Restaura un respaldo en `odin_prueba` con `restaurar.sh` y verifica que los conteos coincidan.
- 🟡 **Reto** — Agrega un aviso cuando el respaldo falla (p. ej., `notify-send` en tu
  escritorio o escribir en un archivo `ERROR` que revises).
- 🔴 **Extra** — Copia cada respaldo a tu Ubuntu Server con `rsync -az` por SSH.

## ✅ Checklist "lo domino"

- [ ] Respaldo y restauro con `pg_dump -Fc` y `pg_restore`
- [ ] Mi script usa fecha, escritura atómica, rotación, `flock` y `trap`
- [ ] Programo tareas con timers de systemd y leo sus logs con `journalctl`
- [ ] Probé una restauración completa

## 🔗 Para profundizar

- [pg_dump (docs oficiales)](https://www.postgresql.org/docs/current/app-pgdump.html)
- [systemd.timer (man page)](https://www.freedesktop.org/software/systemd/man/latest/systemd.timer.html)
