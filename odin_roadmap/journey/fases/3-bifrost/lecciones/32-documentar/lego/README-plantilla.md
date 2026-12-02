# Bifröst API

> API REST para gestionar el catálogo y los préstamos de una biblioteca.

![CI](https://github.com/TU-USUARIO/odin/actions/workflows/ci.yml/badge.svg)

## Ejemplo rápido

```bash
curl -s localhost:8000/libros?genero=cuentos | jq
```

## Requisitos

- Python 3.13 y [uv](https://docs.astral.sh/uv/)
- PostgreSQL 15+

## Instalación y ejecución local

```bash
git clone git@github.com:TU-USUARIO/odin.git
cd odin/proyectos/bifrost-api
uv sync
cp .env.example .env            # y edita los valores
createdb bifrost
uv run alembic upgrade head
uv run python -m bifrost.crear_usuario admin
uv run fastapi dev src/bifrost/main.py
```

Documentación interactiva: http://127.0.0.1:8000/docs

## Configuración

| Variable | Descripción | Por defecto |
|---|---|---|
| `BIFROST_DATABASE_URL` | URL de PostgreSQL | — |
| `BIFROST_SECRET_KEY` | Clave para firmar JWT (≥ 32 caracteres) | — |
| `BIFROST_MINUTOS_TOKEN` | Vida del token | `30` |
| `BIFROST_LOG_LEVEL` | Nivel de log | `INFO` |

## Tests

```bash
createdb bifrost_test
make test
```

## Arquitectura

Capas `api → servicios → repositorios → modelos`. Ver [docs/adr](docs/adr/).

## Despliegue

Ver la sección de Docker y despliegue (se agrega en la fase Asgard).
