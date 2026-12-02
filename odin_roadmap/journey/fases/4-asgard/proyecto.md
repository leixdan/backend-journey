# 🛠️ Proyecto: `bifrost-api` en Asgard

> Tu API sale de tu laptop y vive en tu Ubuntu Server de laboratorio.

## Objetivo

```text
git push ──▶ GitHub Actions: lint + mypy + tests (con PostgreSQL) + build de imagen
                │ verde
                ▼
           tag v1.x.y ──▶ bash deploy.sh lab-server v1.x.y
                                │
                                ▼
           Ubuntu Server: docker compose (api + db) · migraciones · health check · rollback
```

## Requisitos

### 🟢 Base
- [ ] `Dockerfile` multi-stage con uv, usuario no root, `HEALTHCHECK` y `.dockerignore`
- [ ] `compose.yaml`: `db` (PostgreSQL con volumen), `migraciones` (Alembic, una sola vez) y `api`
- [ ] `compose.override.yaml` para desarrollo (recarga automática y puertos locales)
- [ ] CI: ruff, mypy, pytest con PostgreSQL como *service*, `shellcheck` y `docker build`
- [ ] Protección de `main`: solo merge con CI en verde
- [ ] Servidor endurecido: usuario `deploy`, solo llaves SSH, `ufw` (22 y el puerto de la API)
- [ ] `scripts/deploy.sh`: idempotente, corre migraciones, espera al health check y hace
      rollback a la versión anterior si falla
- [ ] `/health` verifica la base de datos; un *timer* en el servidor la vigila y registra fallos
- [ ] README: sección de despliegue y diagrama

### 🟡 Reto
- [ ] La imagen se publica en GitHub Container Registry (GHCR) al crear un tag
- [ ] Respaldos diarios de la base del servidor (reutiliza `respaldar.sh` de Mímir con `docker exec`)

### 🔴 Extra
- [ ] Caddy como *reverse proxy* con HTTPS (aunque sea con certificado interno en tu LAN)
- [ ] Notificación al celular cuando falle el health check (p. ej., ntfy.sh)

## Entrega
Tag `bifrost-v1.1.0` desplegado en tu servidor · DEVLOG: ¿qué fue lo que más te costó del despliegue?
