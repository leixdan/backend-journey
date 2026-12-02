# 12 · Calidad automatizada

> Huginn · Semana 3 · ⏱️ 60 min · 🐚 Incluye Bash: tu propio "pre-vuelo"

## 🎯 Objetivos

- Configurar un `pyproject.toml` profesional (ruff, mypy, pytest, cobertura)
- Verificar tipos con `mypy --strict`
- Medir cobertura con `pytest-cov`
- Automatizar todo con `pre-commit` y un `Makefile`
- Entender y adaptar `scripts/check.sh`

## 📖 Teoría

### La pirámide de calidad

```text
          revisión humana (PR)       ← lo que las máquinas no ven: diseño, nombres
        tests (pytest + cobertura)   ← ¿hace lo que debe?
      tipos (mypy)                   ← ¿los datos encajan?
    lint (ruff check)                ← ¿hay errores o malas prácticas?
  formato (ruff format)              ← ¿se ve igual en todo el proyecto?
```

Todo lo de abajo debe ser **automático**, para que tu atención humana vaya arriba.

### mypy

```bash
uv add --dev mypy
uv run mypy src/
```

```python
def total(gastos: list[Gasto]) -> Decimal:
    return sum(g.monto for g in gastos)      # mypy: devuelve int | Decimal, no Decimal
```

mypy detecta estos errores **sin ejecutar** el código. Con `strict = true` te obliga a
anotar todo: incómodo una semana, invaluable después.

### Cobertura

```bash
uv add --dev pytest-cov
uv run pytest --cov=draupnir --cov-report=term-missing
```

`term-missing` te dice **qué líneas** no se probaron. La meta no es 100 %, es que la
lógica importante esté cubierta (80 % es un buen piso).

### pre-commit: revisa antes de cada commit

```yaml
# .pre-commit-config.yaml
repos:
  - repo: https://github.com/astral-sh/ruff-pre-commit
    rev: v0.8.0          # usa: uvx pre-commit autoupdate
    hooks:
      - id: ruff
        args: [--fix]
      - id: ruff-format
```

```bash
uvx pre-commit install          # instala el hook en .git/hooks
uvx pre-commit run --all-files  # córrelo sobre todo el proyecto
uvx pre-commit autoupdate       # actualiza las versiones de los hooks
```

Si un hook falla, **el commit no se crea**. Arreglas, `git add`, y vuelves a intentar.

### Makefile: atajos del proyecto

```makefile
.PHONY: test lint check
test:  ## Corre los tests con cobertura
	uv run pytest --cov=draupnir --cov-report=term-missing
```

`make test`, `make lint`, `make check`. Es documentación ejecutable: cualquiera que llegue
al proyecto sabe qué comandos importan. (⚠️ Los Makefile exigen **tabuladores**, no espacios.)

### Bash: `scripts/check.sh`

Abre `scripts/check.sh` en la raíz del curso. Ya entiendes cada línea: valida el
argumento, sale con código 2 si no es un proyecto y corre los pasos en orden; gracias a
`set -e`, se detiene en el primero que falle.

## 🧱 Legos

En `lego/` encontrarás: `pyproject.toml` (configuración completa), `.pre-commit-config.yaml`
y `Makefile`. **Cópialos a `draupnir`** y adáptalos.

## 🏋️ Ejercicio incremental

- 🟢 **Base**
  1. Copia la configuración de `lego/` a `proyectos/draupnir`.
  2. Corre `mypy --strict` y arregla **todos** los errores.
  3. Mide la cobertura y sube a ≥ 80 % con tests nuevos.
  4. Instala pre-commit y haz un commit que pase todos los hooks.
- 🟡 **Reto** — Lee el objetivo `help` del Makefile y explica en tu DEVLOG cómo funciona
  (`grep` + `awk`). Luego agrega un objetivo `cov-html` que genere el reporte HTML de cobertura.
- 🔴 **Extra** — Extiende `scripts/check.sh` con un paso que corra `shellcheck` sobre todos
  los `.sh` del proyecto, si existen.

## ✅ Checklist "lo domino"

- [ ] Configuro ruff, mypy y pytest en `pyproject.toml`
- [ ] Leo y corrijo errores de mypy
- [ ] Mido cobertura e identifico líneas sin probar
- [ ] Tengo pre-commit funcionando en mi proyecto
- [ ] Uso un Makefile como punto de entrada de los comandos del proyecto

## 🔗 Para profundizar

- [mypy: guía rápida](https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html)
- [pre-commit](https://pre-commit.com/)
