# 🛠️ Proyecto `draupnir` — CLI de gastos personales

> Draupnir era el anillo de Odín que cada nueve noches producía ocho anillos iguales.
> Tu `draupnir` hará que tu dinero se vea con claridad (no que se multiplique, perdón).

## Qué construyes

```bash
$ uv run draupnir agregar 250.50 comida "Tacos con el equipo"
✓ Gasto #1 registrado: $250.50 · comida · 2026-12-19
$ uv run draupnir agregar 1200 servicios "Internet" --fecha 2026-12-01
$ uv run draupnir listar --mes 2026-12 --categoria comida
#1  2026-12-19  comida      $250.50   Tacos con el equipo
$ uv run draupnir resumen --mes 2026-12
servicios   $1,200.00   82.7%
comida        $250.50   17.3%
TOTAL       $1,450.50
$ uv run draupnir exportar gastos.csv
✓ 2 gastos exportados a gastos.csv
```

## Arquitectura obligatoria

```text
proyectos/draupnir/
├── pyproject.toml
├── README.md
├── src/draupnir/
│   ├── __init__.py
│   ├── modelos.py        ← Gasto (dataclass), Categoria (Enum)       — lección 10
│   ├── servicios.py      ← lógica pura: filtrar, resumir, totalizar   — lecciones 06–07
│   ├── almacenamiento.py ← leer/guardar JSON, exportar CSV           — lección 08
│   └── cli.py            ← argparse; SOLO traduce comandos a llamadas  — lección 09
└── tests/
    ├── test_modelos.py
    ├── test_servicios.py
    └── test_almacenamiento.py
```

**Regla de dependencias:** `cli → servicios → modelos`, y `cli → almacenamiento → modelos`.
`servicios` nunca lee archivos ni imprime nada.

## Requisitos

### 🟢 Base
- [ ] Montos con `Decimal`, nunca `float`. Montos ≤ 0 → `ValueError`
- [ ] Categorías como `Enum`: comida, transporte, servicios, ocio, salud, otros
- [ ] Comandos: `agregar`, `listar` (filtros `--mes`, `--categoria`), `resumen`, `borrar`
- [ ] Persistencia en JSON (`DRAUPNIR_ARCHIVO` o `~/.draupnir/gastos.json`)
- [ ] Un archivo JSON corrupto muestra un error claro (sin traceback) y sale con código 1
- [ ] Tests escritos con TDD; cobertura ≥ 80 % (`pytest --cov`)
- [ ] `ruff`, `mypy --strict` en `src/` y `pytest` en verde vía `pre-commit`
- [ ] README completo con un ejemplo de uso
- [ ] Desarrollado en ramas `feat/...` con al menos 4 PRs

### 🟡 Reto
- [ ] `exportar archivo.csv` y `importar archivo.csv`
- [ ] Presupuesto por categoría y alerta al superarlo
- [ ] `logging` a archivo con nivel configurable (`--verbose`)

### 🔴 Extra
- [ ] Gráfica de barras en la terminal con caracteres `█`
- [ ] Script `backup.sh` que copie el JSON con fecha y conserve solo los últimos 7

## Entrega
`bash scripts/check.sh proyectos/draupnir` en verde · PR final con tag `draupnir-v1.0.0` ·
DEVLOG: ¿qué cambiarías si empezaras de nuevo?
