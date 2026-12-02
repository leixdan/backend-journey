# 09 · Módulos y paquetes

> Huginn · Semana 3 · ⏱️ 60 min · 🧩 Hoy arrancas la estructura de `draupnir`.

## 🎯 Objetivos

- Entender qué es un módulo, un paquete y cómo funcionan los `import`
- Usar `if __name__ == "__main__":` y puntos de entrada en `pyproject.toml`
- Separar el código por **responsabilidades** (dominio, servicios, almacenamiento, CLI)
- Usar `logging` en lugar de `print` para diagnósticos

## 📖 Teoría

### Módulo, paquete, import

- **Módulo:** cualquier archivo `.py`.
- **Paquete:** una carpeta con `__init__.py` que agrupa módulos.

```python
import json                              # módulo de la librería estándar
from pathlib import Path                 # importa un nombre concreto
from draupnir.modelos import Gasto       # import absoluto (recomendado)
from .modelos import Gasto               # import relativo dentro del mismo paquete
```

Orden de imports (ruff con la regla `I` lo hace solo): estándar → terceros → tuyos.

### `__name__`

```python
def main() -> None: ...

if __name__ == "__main__":   # True solo si ejecutas el archivo directamente
    main()                   # si alguien lo importa, NO se ejecuta
```

En proyectos con `uv` el punto de entrada se declara en `pyproject.toml`:

```toml
[project.scripts]
draupnir = "draupnir.cli:main"
```

### Separar responsabilidades (arquitectura en capas, versión mini)

```text
cli.py            ← entrada/salida: argparse, print, códigos de salida
   │
   ├──▶ servicios.py     ← reglas de negocio PURAS (filtrar, totalizar)
   │         │
   │         ▼
   │     modelos.py      ← qué ES un gasto (datos + validación)
   │         ▲
   └──▶ almacenamiento.py ← cómo se GUARDA (JSON hoy, PostgreSQL mañana)
```

¿Por qué importa? Cuando en Bifröst cambies la CLI por una API web y el JSON por
PostgreSQL, `modelos` y `servicios` **no se tocan**. Esa es la recompensa.

### logging

```python
import logging

logger = logging.getLogger(__name__)      # un logger por módulo

logger.debug("Detalle para depurar: %s", valor)
logger.info("Gasto %s guardado", gasto_id)
logger.warning("Presupuesto al 90 %%")
logger.error("No pude escribir %s", ruta)

# Se configura UNA vez, en el punto de entrada:
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
```

`print` es para el **usuario**; `logging` es para **ti** (diagnóstico). Usa `%s` en vez de
f-strings en los logs: el texto solo se construye si el nivel está activo.

## 🧱 Legos

```text
lego/tienda/
├── __init__.py
├── modelos.py       ← Producto
├── servicios.py     ← calcular_total (puro)
└── __main__.py      ← CLI mínima con logging
```

```bash
cd lego
uv run python -m tienda          # ejecuta el paquete (usa __main__.py)
uv run python -m tienda -v       # con logs de depuración
```

## 🏋️ Ejercicio incremental

- 🟢 **Base**
  1. Crea el proyecto: `cd proyectos && uv init --package draupnir`.
  2. Crea los módulos vacíos de la arquitectura (`modelos`, `servicios`,
     `almacenamiento`, `cli`) con un docstring que diga su responsabilidad.
  3. Mueve tus funciones de las lecciones 07 y 08 a `servicios.py` y `almacenamiento.py`,
     con sus tests en `tests/`.
  4. Configura `[project.scripts]` y verifica que `uv run draupnir --help` funcione.
- 🟡 **Reto** — Agrega `--verbose` a la CLI, que cambie el nivel de logging a `DEBUG`.
- 🔴 **Extra** — Dibuja el diagrama de dependencias en el README con un bloque Mermaid.

Trabaja en la rama `feat/draupnir-estructura` y abre tu primer PR del proyecto.

## ✅ Checklist "lo domino"

- [ ] Distingo módulo y paquete, y escribo imports absolutos correctos
- [ ] Sé para qué sirve `__name__ == "__main__"` y `[project.scripts]`
- [ ] Separo entrada/salida, lógica y persistencia en módulos distintos
- [ ] Uso `logging` con niveles en lugar de `print` para diagnóstico

## 🔗 Para profundizar

- [Módulos (tutorial oficial)](https://docs.python.org/es/3/tutorial/modules.html)
- [Logging HOWTO](https://docs.python.org/es/3/howto/logging.html)
