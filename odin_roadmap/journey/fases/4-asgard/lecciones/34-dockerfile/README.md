# 34 · Dockerfile de producción

> Asgard · Semana 9 · ⏱️ 60 min

## 🎯 Objetivos

- Escribir un Dockerfile y entender las capas y la caché
- Usar *multi-stage builds* con uv para imágenes pequeñas
- Correr como usuario sin privilegios y declarar un `HEALTHCHECK`
- Excluir basura y secretos con `.dockerignore`

## 📖 Teoría

### Capas y caché

Cada instrucción (`FROM`, `COPY`, `RUN`…) crea una **capa**. Si una capa no cambió, Docker
la reutiliza. Por eso el orden importa:

```dockerfile
COPY pyproject.toml uv.lock ./     # 1. cambia poco
RUN uv sync --locked --no-install-project     # 2. dependencias → se cachea
COPY src ./src                     # 3. cambia en cada commit
RUN uv sync --locked               # 4. instala tu proyecto (rápido)
```

Si copiaras el código antes de instalar dependencias, **cada** cambio de una línea
reinstalaría todo.

### Multi-stage

```text
Etapa "builder": tiene uv, compiladores y cachés  → construye el .venv
Etapa "final":   solo Python + el .venv + tu código  → imagen pequeña y con menos superficie de ataque
```

### Seguridad básica

- Imagen base oficial y con versión fija (`python:3.13-slim-bookworm`).
- **Usuario sin privilegios** (`USER app`): si alguien explota tu app, no es root.
- Nada de secretos en la imagen (ni en `ENV` ni copiados): llegan en tiempo de ejecución.
- `.dockerignore` para no copiar `.git`, `.venv`, `.env`, cachés ni tests.

### Instrucciones clave

| Instrucción | Para qué |
|---|---|
| `FROM imagen AS nombre` | Base de una etapa |
| `WORKDIR /app` | Carpeta de trabajo |
| `COPY --from=etapa origen destino` | Traer archivos de otra etapa |
| `ENV CLAVE=valor` | Variables (NO secretos) |
| `EXPOSE 8000` | Documenta el puerto (no lo publica) |
| `HEALTHCHECK CMD ...` | Docker sabe si la app está sana |
| `CMD [...]` | Comando por defecto (forma JSON) |

## 🧱 Legos

`lego/` contiene un mini proyecto FastAPI listo para contenerizar:

```bash
cd lego
uv lock                                    # genera uv.lock (solo la primera vez)
docker build -t hola-asgard:0.1.0 .
docker run --rm -p 8000:8000 hola-asgard:0.1.0
curl localhost:8000/health
docker images hola-asgard                  # mira el tamaño
docker run --rm hola-asgard:0.1.0 whoami   # → app (no root)
```

## 🏋️ Ejercicio incremental

- 🟢 **Base**
  1. Copia `Dockerfile` y `.dockerignore` a `bifrost-api` y adáptalos (`bifrost.main:app`).
  2. Construye y corre la imagen apuntando a tu PostgreSQL local
     (`--network host` o `-e BIFROST_DATABASE_URL=...host.docker.internal...`).
  3. Cambia una línea de código, reconstruye y observa qué capas se reutilizan.
- 🟡 **Reto** — Compara el tamaño contra una versión de una sola etapa y anótalo.
- 🔴 **Extra** — Escanea la imagen con `docker scout cves` o `trivy image` y comenta el resultado.

## ✅ Checklist "lo domino"

- [ ] Explico capas y caché, y ordeno el Dockerfile para aprovecharlas
- [ ] Escribo un multi-stage con uv
- [ ] Mi contenedor corre sin root y tiene HEALTHCHECK
- [ ] Uso `.dockerignore` y no meto secretos en la imagen

## 🔗 Para profundizar

- [uv en Docker (guía oficial)](https://docs.astral.sh/uv/guides/integration/docker/)
- [FastAPI en contenedores](https://fastapi.tiangolo.com/es/deployment/docker/)
- [Buenas prácticas de Dockerfile](https://docs.docker.com/build/building/best-practices/)
