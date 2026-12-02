# Makefile — atajos del proyecto. Ojo: las recetas van con TABULADOR.
.DEFAULT_GOAL := help
.PHONY: help install fmt lint types test check

help:  ## Muestra esta ayuda
	@grep -E '^[a-zA-Z_-]+:.*## ' $(MAKEFILE_LIST) | awk -F':.*## ' '{printf "  \033[36m%-10s\033[0m %s\n", $$1, $$2}'

install:  ## Instala dependencias y hooks
	uv sync
	uvx pre-commit install

fmt:  ## Formatea el código
	uv run ruff format .
	uv run ruff check --fix .

lint:  ## Revisa estilo y errores
	uv run ruff format --check .
	uv run ruff check .

types:  ## Verifica tipos
	uv run mypy

test:  ## Corre tests con cobertura
	uv run pytest --cov=draupnir --cov-report=term-missing

check: lint types test  ## Todo lo anterior (úsalo antes de cada PR)
