# 36 · CI con GitHub Actions

> Asgard · Semana 9 · ⏱️ 60 min · 🎯 Hito: API en Compose + CI

## 🎯 Objetivos

- Entender *workflows*, *jobs*, *steps*, *runners* y *triggers*
- Correr lint, tipos y tests con PostgreSQL real en cada push y PR
- Validar scripts Bash y construir la imagen de Docker en CI
- Proteger `main` para que solo entren cambios con CI en verde

## 📖 Teoría

### Integración continua

Cada `push` dispara una máquina limpia que clona tu repo y corre **todo** lo que verifica
calidad. Si algo falla, te enteras en minutos y no en producción. "En mi máquina funciona"
deja de ser excusa: la máquina de CI es la que manda.

### Anatomía

```yaml
name: CI                                 # nombre visible
on:                                      # TRIGGERS: cuándo corre
  push: { branches: [main] }
  pull_request:
jobs:
  tests:                                 # JOB: corre en su propia máquina (runner)
    runs-on: ubuntu-latest
    services:                            # contenedores auxiliares (¡tu PostgreSQL!)
      postgres: { image: postgres:17-alpine, ... }
    steps:                               # STEPS: en orden; si uno falla, el job falla
      - uses: actions/checkout@v5        # acción reutilizable
      - run: uv run pytest               # comando de shell
```

Los jobs corren **en paralelo** salvo que declares `needs:`.

### Monorepo: correr solo lo que cambió

Tu repo `odin` tiene varios proyectos. Con `paths:` el workflow de `bifrost-api` solo corre
cuando cambia algo dentro de esa carpeta, y `defaults.run.working-directory` evita repetir `cd`.

### Proteger main

GitHub → Settings → Branches → *Add rule* para `main`:
✅ Require a pull request · ✅ Require status checks to pass (elige tus jobs).
A partir de ahí, ni tú puedes saltarte el CI. Así se trabaja en un equipo real.

### Secretos en CI

Settings → Secrets and variables → Actions. Se usan como `${{ secrets.NOMBRE }}` y GitHub
los oculta en los logs. Para los tests, valores de prueba directamente en el YAML están bien.

## 🧱 Legos

`lego/bifrost-ci.yml` → cópialo a **`.github/workflows/bifrost-ci.yml` en la raíz del repo**
(no dentro del proyecto). Contiene tres jobs: calidad + tests, shellcheck y build de Docker.

## 🏋️ Ejercicio incremental — Hito semana 9

- 🟢 **Base**
  1. Instala el workflow, haz push y abre un PR. Mira cada job en la pestaña *Actions*.
  2. Rompe a propósito un test en una rama: el PR debe quedar en rojo.
  3. Activa la protección de `main` con tus checks obligatorios.
  4. Agrega la insignia de CI al README de `bifrost-api`.
- 🟡 **Reto** — Agrega un job que publique la imagen en GHCR cuando crees un tag `bifrost-v*`
  (pista: `docker/login-action`, `docker/build-push-action` y `permissions: packages: write`).
- 🔴 **Extra** — Agrega `concurrency` para cancelar ejecuciones viejas de la misma rama.

## ✅ Checklist "lo domino"

- [ ] Explico workflow, job, step, runner y trigger
- [ ] Mi CI corre ruff, mypy y pytest contra PostgreSQL real
- [ ] Mi CI valida los scripts Bash y construye la imagen
- [ ] `main` está protegida y solo acepta PRs con CI en verde

## 🔗 Para profundizar

- [Documentación de GitHub Actions](https://docs.github.com/es/actions)
- [uv en GitHub Actions](https://docs.astral.sh/uv/guides/integration/github/)
