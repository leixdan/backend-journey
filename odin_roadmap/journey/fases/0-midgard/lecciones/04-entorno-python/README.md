# 04 · Entorno Python moderno

> Midgard · Semana 1 · ⏱️ 60 min

## 🎯 Objetivos

- Crear proyectos Python con `uv` (entorno, dependencias y versión de Python)
- Entender `pyproject.toml` y el *lockfile*
- Configurar `ruff` (linter + formateador) y `pytest`
- Escribir tu primera función con su test y un README en Markdown

## 📖 Teoría

### ¿Por qué un entorno por proyecto?

Si instalas todo "global", el proyecto A que necesita `fastapi 0.100` choca con el B que
necesita `fastapi 0.140`. Un **entorno virtual** (`.venv/`) es una carpeta con su propio
Python y sus paquetes. `uv` lo crea y lo gestiona por ti.

### uv en 6 comandos

```bash
uv init --package mi-app      # crea el proyecto (estructura src/)
uv add requests               # agrega dependencia de producción
uv add --dev pytest ruff      # dependencias solo de desarrollo
uv run python                 # ejecuta DENTRO del entorno (no hay que "activarlo")
uv run pytest                 # corre los tests
uv sync                       # instala exactamente lo del lockfile (p. ej., tras clonar)
```

### Estructura `src/` (estándar profesional)

```text
mi-app/
├── pyproject.toml       ← metadatos, dependencias y configuración de herramientas
├── uv.lock              ← versiones exactas (SÍ se versiona en Git)
├── README.md
├── src/mi_app/
│   └── __init__.py      ← tu código
└── tests/
    └── test_algo.py     ← tus tests (archivos test_*.py)
```

### pyproject.toml

```toml
[project]
name = "mi-app"
version = "0.1.0"
requires-python = ">=3.13"
dependencies = []

[dependency-groups]
dev = ["pytest>=8", "ruff>=0.8"]

[tool.ruff]
line-length = 100

[tool.ruff.lint]
select = ["E", "F", "I", "B", "UP"]   # errores, imports ordenados, bugs comunes, sintaxis moderna
```

### Ruff

```bash
uv run ruff check .          # encuentra problemas
uv run ruff check --fix .    # arregla los automáticos
uv run ruff format .         # formatea (como "Prettier" de Python)
```

### Tu primer test

```python
# src/mi_app/__init__.py
def saludar(nombre: str) -> str:
    return f"Hola, {nombre}"

# tests/test_saludo.py
from mi_app import saludar

def test_saludar_incluye_nombre():
    assert saludar("Odin") == "Hola, Odin"
```

`pytest` busca archivos `test_*.py` y funciones `test_*`, y ejecuta cada `assert`.
Si una aserción es falsa, el test falla y te muestra qué esperabas y qué obtuviste.

### Markdown en 30 segundos

`# Título`, `## Subtítulo`, `**negrita**`, `` `código` ``, listas con `-`,
bloques de código con tres comillas invertidas y el lenguaje, enlaces `[texto](url)`.
Todo README debe responder: **qué es, cómo se instala, cómo se usa, cómo se prueba.**

## 🧱 Legos

En `lego/` hay un mini proyecto completo:

```bash
cd lego/hola-odin
uv sync
uv run hola-odin Daniel
uv run pytest -v
uv run ruff check .
```

Rómpelo: cambia el texto del saludo y mira cómo falla el test.

## 🏋️ Ejercicio incremental

En `practica/`:

- 🟢 **Base**
  1. `uv init --package conversor` y `uv add --dev pytest ruff`.
  2. Escribe `celsius_a_fahrenheit(c: float) -> float` y `fahrenheit_a_celsius(f: float) -> float`.
  3. Escribe 4 tests (incluye 0 °C = 32 °F y -40 = -40).
  4. Configura ruff en `pyproject.toml` y deja `check` y `format` en verde.
  5. README con las 4 secciones. Commit: `feat(conversor): agrega conversión de temperatura`.
- 🟡 **Reto** — Agrega un `main()` que lea argumentos: `uv run conversor 100 C` → `212.0 °F`.
- 🔴 **Extra** — Usa `pytest.mark.parametrize` para probar 6 valores con un solo test.

## ✅ Checklist "lo domino"

- [ ] Creo proyectos con `uv init --package` y agrego dependencias con `uv add`
- [ ] Sé qué es `pyproject.toml`, `uv.lock` y `.venv`, y cuáles van a Git
- [ ] Corro `ruff check`, `ruff format` y `pytest` con `uv run`
- [ ] Escribo una función con *type hints* y su test
- [ ] Escribo un README con las 4 secciones básicas

## 🔗 Para profundizar

- [Documentación de uv](https://docs.astral.sh/uv/)
- [Reglas de Ruff](https://docs.astral.sh/ruff/rules/)
- [pytest: primeros pasos](https://docs.pytest.org/en/stable/getting-started.html)
