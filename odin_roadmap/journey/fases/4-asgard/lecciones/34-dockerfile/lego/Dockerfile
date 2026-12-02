# syntax=docker/dockerfile:1
# Lego 34 — Dockerfile de producción: multi-stage con uv, sin root y con HEALTHCHECK.

# ---------- Etapa 1: construir el entorno virtual ----------
FROM python:3.13-slim-bookworm AS builder

# uv como binario estático, copiado desde su imagen oficial
COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv

ENV UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    UV_PYTHON_DOWNLOADS=never

WORKDIR /app

# 1) Solo dependencias (capa cacheada mientras no cambie el lockfile)
COPY pyproject.toml uv.lock ./
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --locked --no-install-project --no-dev

# 2) Ahora el código y el propio proyecto
COPY src ./src
COPY README.md ./
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --locked --no-dev --no-editable


# ---------- Etapa 2: imagen final mínima ----------
FROM python:3.13-slim-bookworm AS final

RUN groupadd --system app && useradd --system --gid app --no-create-home app

WORKDIR /app
COPY --from=builder --chown=app:app /app/.venv /app/.venv

ENV PATH="/app/.venv/bin:$PATH" \
    PYTHONUNBUFFERED=1

USER app
EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=3s --start-period=10s --retries=3 \
    CMD ["python", "-c", "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health', timeout=2)"]

CMD ["uvicorn", "hola_asgard.main:app", "--host", "0.0.0.0", "--port", "8000"]
