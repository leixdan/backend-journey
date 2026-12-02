# ᚺ Fase 1 · Huginn — El cuervo del pensamiento

> **Semanas 2–3 · 7–20 dic** · Huginn volaba cada día por el mundo y regresaba con
> información a Odín. Aquí aprendes a *pensar en Python*: sólido, probado y limpio.

## 🎯 Al terminar esta fase podrás

- Escribir Python idiomático con *type hints*
- Trabajar con TDD: primero el test, luego el código
- Modelar datos con colecciones, dataclasses y enums
- Manejar errores y archivos (JSON, CSV) de forma segura
- Organizar el código en módulos con responsabilidades claras
- Trabajar con ramas, PRs y resolver conflictos de Git
- Automatizar la calidad: ruff, mypy, cobertura y pre-commit

## 📚 Lecciones

| # | Lección | Idea clave |
|---|---|---|
| 05 | [Tipos y control de flujo](lecciones/05-tipos-y-control/README.md) | Los datos tienen tipo; el flujo decide |
| 06 | [Funciones y TDD](lecciones/06-funciones-y-tdd/README.md) | Rojo → verde → refactor |
| 07 | [Colecciones](lecciones/07-colecciones/README.md) | La estructura correcta simplifica el código |
| 08 | [Errores y archivos](lecciones/08-errores-y-archivos/README.md) | Falla fuerte, falla claro |
| 09 | [Módulos y paquetes](lecciones/09-modulos-y-paquetes/README.md) | Cada módulo, una responsabilidad |
| 10 | [POO y dataclasses](lecciones/10-poo-y-dataclasses/README.md) | Modela el dominio, no la base de datos |
| 11 | [Git: ramas y PRs](lecciones/11-git-ramas-prs/README.md) | Main siempre funciona |
| 12 | [Calidad automatizada](lecciones/12-calidad/README.md) | Que las máquinas revisen lo aburrido |

## 🛠️ Proyecto de fase: `draupnir`

Especificación: [proyecto.md](proyecto.md)

## 🧪 Cómo correr los tests de las prácticas

Varias lecciones traen un `practica/test_ejercicio.py` que funciona como **especificación**:
tu trabajo es crear `practica/ejercicio.py` para que pasen.

```bash
cd fases/1-huginn/lecciones/06-funciones-y-tdd
uv run --with pytest pytest practica/ -v
```

## 🧠 Repaso del viernes

**Semana 2**
1. ¿Qué es *truthy* y *falsy*? Da 4 valores falsy.
2. ¿Qué diferencia hay entre `==` e `is`?
3. Describe el ciclo de TDD en tres pasos.
4. ¿Qué es una función pura y por qué es fácil de probar?
5. ¿Cuándo usas lista, tupla, diccionario o conjunto?
6. Escribe una *comprehension* que devuelva los cuadrados de los pares de 1 a 10.
7. ¿Qué hace `with open(...)`? ¿Qué problema evita?
8. ¿Por qué `except Exception:` sin más es mala idea?

**Semana 3**
1. ¿Qué hace `if __name__ == "__main__":`?
2. ¿Por qué usar `Decimal` y no `float` para dinero?
3. ¿Qué te da `@dataclass` gratis? ¿Y `frozen=True`?
4. ¿Qué es composición y por qué se prefiere a la herencia?
5. ¿Qué diferencia hay entre un merge *fast-forward* y un merge commit?
6. Describe cómo resuelves un conflicto de Git, paso a paso.
7. ¿Qué detecta mypy que pytest no?
8. ¿Qué es un hook de pre-commit?
