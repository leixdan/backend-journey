# 🛠️ Proyecto `runa` — CLI de notas

> Las runas eran la escritura de los nórdicos. `runa` será tu forma de dejar notas
> rápidas desde la terminal.

## Qué construyes

```bash
$ uv run runa agregar "Repasar git rebase"
✓ Nota 1 guardada
$ uv run runa agregar "Comprar café"
✓ Nota 2 guardada
$ uv run runa listar
1. Repasar git rebase
2. Comprar café
$ uv run runa buscar git
1. Repasar git rebase
$ uv run runa borrar 2
✓ Nota 2 borrada
```

## Requisitos

### 🟢 Base

- [ ] Proyecto creado con `uv init --package runa` dentro de `proyectos/`
- [ ] Comandos `agregar`, `listar`, `buscar`, `borrar` usando `argparse`
- [ ] Las notas se guardan en un archivo de texto (una por línea)
- [ ] La ruta del archivo sale de la variable de entorno `RUNA_ARCHIVO`; si no existe,
      se usa `~/.runa/notas.txt`
- [ ] La lógica está en **funciones puras** separadas de la lectura/escritura del archivo
- [ ] Al menos 5 tests con `pytest` (para las funciones puras)
- [ ] `ruff check` y `ruff format --check` pasan
- [ ] README con: descripción, instalación, uso y cómo correr los tests

### 🟡 Reto

- [ ] Script `install.sh` que instale `runa` como herramienta global con `uv tool install .`
      y verifique que quedó en el `PATH`
- [ ] `buscar` no distingue mayúsculas de minúsculas
- [ ] Mensajes de error claros (p. ej., borrar una nota que no existe) y código de salida ≠ 0

### 🔴 Extra

- [ ] Las notas guardan la fecha: `2026-12-05 | Comprar café`
- [ ] Comando `exportar` que genera un `notas.md` con formato de lista

## Pieza lego de partida

Crea el proyecto:

```bash
cd proyectos
uv init --package runa
cd runa
uv add --dev pytest ruff
```

Esqueleto sugerido para `src/runa/__init__.py`:

```python
import argparse


def agregar_nota(notas: list[str], texto: str) -> list[str]:
    """Devuelve una lista NUEVA con la nota agregada (función pura)."""
    return [*notas, texto]


def main() -> None:
    parser = argparse.ArgumentParser(prog="runa", description="Notas rápidas")
    sub = parser.add_subparsers(dest="comando", required=True)

    p_agregar = sub.add_parser("agregar", help="Agrega una nota")
    p_agregar.add_argument("texto")

    sub.add_parser("listar", help="Muestra todas las notas")

    args = parser.parse_args()
    if args.comando == "agregar":
        ...  # lee el archivo, llama a agregar_nota, guarda
    elif args.comando == "listar":
        ...
```

`uv init --package` ya registra `runa = "runa:main"` en `[project.scripts]` de
`pyproject.toml`; por eso funciona `uv run runa`.

## Entrega

1. Rama `proyecto/runa` → PR → auto-revisión con la plantilla → merge.
2. `bash scripts/check.sh proyectos/runa` en verde.
3. Marca `runa` como ✅ en `proyectos/README.md`.
4. Entrada en DEVLOG: ¿qué fue lo más difícil?
