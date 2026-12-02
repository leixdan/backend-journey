# 35 · Docker Compose

> Asgard · Semana 9 · ⏱️ 60 min

## 🎯 Objetivos

- Describir un sistema completo (API + base de datos + migraciones) en `compose.yaml`
- Ordenar el arranque con *health checks* y `depends_on`
- Separar desarrollo y producción con archivos *override*
- Operar el sistema: `up`, `down`, `logs`, `exec`, `ps`

## 📖 Teoría

### De 3 comandos `docker run` a un archivo

```yaml
services:
  db:          # nombre del servicio = nombre de host en la red interna
    image: postgres:17-alpine
    volumes: [datos_pg:/var/lib/postgresql/data]
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U $${POSTGRES_USER} -d $${POSTGRES_DB}"]
  api:
    build: .
    depends_on:
      db: { condition: service_healthy }     # espera a que la BD esté LISTA, no solo creada
volumes:
  datos_pg:
```

Compose crea una red para el proyecto: la API se conecta a `db:5432`, no a `localhost`.

### Migraciones como servicio de una sola ejecución

```yaml
  migraciones:
    build: .
    command: ["alembic", "upgrade", "head"]
    depends_on: { db: { condition: service_healthy } }
    restart: "no"
  api:
    depends_on:
      migraciones: { condition: service_completed_successfully }
```

### Desarrollo vs producción

```text
compose.yaml            ← la base: lo que es igual en todos lados (producción)
compose.override.yaml   ← se aplica SOLO en tu máquina (automático con `docker compose up`)
                          recarga automática, código montado, puertos de la BD abiertos
```

En el servidor: `docker compose -f compose.yaml up -d` (ignora el override).

### Comandos del día a día

```bash
docker compose up -d --build        # construye y levanta todo
docker compose ps                   # estado y salud
docker compose logs -f api          # logs de un servicio
docker compose exec db psql -U biblio biblio
docker compose run --rm migraciones # ejecuta de nuevo el one-off
docker compose down                 # apaga (conserva volúmenes)
docker compose down -v              # ⚠️ apaga y BORRA volúmenes (adiós datos)
```

### Variables y secretos

`env_file: .env` carga variables desde un archivo que **no** está en Git. Compose también
interpola `${VARIABLE}` dentro del YAML.

## 🧱 Legos

`lego/compose.yaml` y `lego/compose.override.yaml` son plantillas pensadas para
`bifrost-api`. Léelas comentario por comentario.

## 🏋️ Ejercicio incremental — Hito de la semana 9

- 🟢 **Base**
  1. Copia las plantillas a `bifrost-api`, crea tu `.env` y levanta todo con
     `docker compose up -d --build`.
  2. Verifica: `docker compose ps` muestra `healthy` y `curl localhost:8000/health` responde.
  3. Crea un usuario con `docker compose exec api python -m bifrost.crear_usuario admin` y
     prueba el login.
  4. `docker compose down` + `up`: los datos siguen ahí.
- 🟡 **Reto** — Agrega un servicio `adminer` (o `pgadmin`) **solo** en el override.
- 🔴 **Extra** — Usa `docker compose watch` para sincronizar el código en desarrollo.

## ✅ Checklist "lo domino"

- [ ] Escribo un `compose.yaml` con servicios, volúmenes, health checks y `depends_on`
- [ ] Ejecuto migraciones como servicio de una sola vez
- [ ] Separo desarrollo y producción con un override
- [ ] Opero el sistema con `up`, `down`, `logs`, `exec` y `ps`

## 🔗 Para profundizar

- [Referencia de Compose](https://docs.docker.com/reference/compose-file/)
- [Orden de arranque en Compose](https://docs.docker.com/compose/how-tos/startup-order/)
