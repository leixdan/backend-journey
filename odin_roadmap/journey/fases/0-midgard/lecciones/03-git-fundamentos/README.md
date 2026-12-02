# 03 · Git fundamentos

> Midgard · Semana 1 · ⏱️ 60 min · 🌳 A partir de hoy, todo lo que hagas vive en Git.

## 🎯 Objetivos

- Entender el modelo de Git: working directory → staging → repositorio
- Hacer commits pequeños con Conventional Commits
- Revisar el historial y los cambios (`log`, `diff`, `show`)
- Conectar con GitHub por SSH y publicar este curso como tu repo

## 📖 Teoría

### El modelo mental (lo más importante de la lección)

```text
 Working dir      Staging area        Repositorio local      GitHub (remoto)
 (tus archivos)   (lo que va al       (historial de          (copia en la nube)
                   siguiente commit)   commits)
     │  git add  ──▶  │  git commit ──▶   │   git push ──▶      │
     │ ◀── git restore│                   │ ◀── git pull ───    │
```

Un **commit** es una foto de todo el proyecto, con autor, fecha, mensaje y un
identificador (hash) como `a1b2c3d`. Cada commit apunta a su padre: el historial es una cadena.

### Configuración inicial (una sola vez)

```bash
git config --global user.name "Daniel ..."
git config --global user.email "tu-correo@ejemplo.com"
git config --global init.defaultBranch main
git config --global pull.rebase false
```

### Comandos del día a día

| Comando | Qué hace |
|---|---|
| `git init` | Convierte la carpeta en repositorio |
| `git status` | **Tu mejor amigo.** Úsalo antes y después de todo |
| `git add archivo` / `git add -p` | Pasa cambios al staging (`-p` = elige trozo por trozo) |
| `git commit -m "mensaje"` | Guarda la foto |
| `git log --oneline --graph` | Historial compacto |
| `git diff` / `git diff --staged` | Cambios no agregados / agregados |
| `git restore archivo` | Descarta cambios del working dir (⚠️ se pierden) |
| `git restore --staged archivo` | Saca del staging sin perder cambios |

### `.gitignore`

Lista lo que **nunca** debe versionarse: entornos virtuales, cachés, secretos (`.env`),
bases de datos locales. Este repo ya trae uno; léelo.

### Conventional Commits

```text
<tipo>(<alcance opcional>): <descripción en imperativo, minúsculas>

feat(runa): agrega comando buscar
fix(bash): corrige comillas en ruta del log
docs: actualiza README con instrucciones de instalación
test(draupnir): agrega casos para montos negativos
refactor: extrae función para leer notas
chore: actualiza dependencias
```

**Commit atómico:** un commit = un cambio lógico. Si tu mensaje necesita "y", probablemente
son dos commits.

### SSH con GitHub

```bash
ssh-keygen -t ed25519 -C "tu-correo@ejemplo.com"   # Enter a todo (o pon passphrase)
cat ~/.ssh/id_ed25519.pub                           # cópiala a GitHub → Settings → SSH keys
ssh -T git@github.com                               # debe saludarte por tu usuario
```

## 🧱 Legos

```bash
bash lego/flujo-basico.sh
```

Crea un repo temporal, hace varios commits y te muestra el historial. Léelo paso a paso.

## 🏋️ Ejercicio incremental

- 🟢 **Base**
  1. Configura tu identidad y tu llave SSH en GitHub.
  2. En la raíz de `odin/`: `git init`, `git add .`, primer commit:
     `chore: inicia curso odin`.
  3. Crea un repo **vacío** en GitHub llamado `odin` y súbelo:
     ```bash
     git remote add origin git@github.com:TU-USUARIO/odin.git
     git push -u origin main
     ```
  4. Haz 3 commits atómicos más (tu DEVLOG, tu script de la lección 02, el resumen de la
     lección 01), cada uno con su tipo correcto.
- 🟡 **Reto** — Modifica un archivo, agrégalo con `git add -p` eligiendo solo una parte,
  y haz commit. Verifica con `git diff` y `git diff --staged` qué quedó fuera.
- 🔴 **Extra** — Crea un alias: `git config --global alias.lg "log --oneline --graph --all --decorate"`
  y úsalo a partir de hoy.

## ✅ Checklist "lo domino"

- [ ] Explico working dir, staging y repositorio con un dibujo
- [ ] Uso `status`, `add`, `commit`, `log` y `diff` sin dudar
- [ ] Escribo mensajes en formato Conventional Commits
- [ ] Mi repo `odin` está en GitHub y hago push por SSH
- [ ] Sé qué poner en `.gitignore` y por qué

## 🔗 Para profundizar

- [Pro Git (libro oficial, en español)](https://git-scm.com/book/es/v2) — caps. 1–2
- [Conventional Commits](https://www.conventionalcommits.org/es/v1.0.0/)
- [Learn Git Branching (interactivo)](https://learngitbranching.js.org/?locale=es_ES)
