# 06 · Funciones y TDD

> Huginn · Semana 2 · ⏱️ 60 min

## 🎯 Objetivos

- Diseñar funciones pequeñas, puras y con un solo propósito
- Usar parámetros por defecto, por nombre, `*args` y `**kwargs`
- Documentar con *docstrings*
- Practicar TDD: **rojo → verde → refactor**
- Usar `pytest.mark.parametrize` y `pytest.raises`

## 📖 Teoría

### Una buena función

```python
def calcular_iva(subtotal: float, tasa: float = 0.16) -> float:
    """Devuelve el IVA de un subtotal.

    Args:
        subtotal: monto antes de impuestos, mayor o igual a 0.
        tasa: tasa de IVA (16 % por defecto en México).

    Raises:
        ValueError: si el subtotal es negativo.
    """
    if subtotal < 0:
        raise ValueError("El subtotal no puede ser negativo")
    return round(subtotal * tasa, 2)
```

- **Nombre = verbo + qué**: `calcular_iva`, `validar_correo`, `cargar_gastos`.
- **Una responsabilidad.** Si la describes con "y", divídela.
- **Pura cuando se pueda**: no lee archivos, no imprime y no modifica nada externo.
  Misma entrada → misma salida. Las funciones puras son triviales de probar.
- Valida al inicio y sal temprano (*guard clauses*), en lugar de anidar `if`.

### Parámetros

```python
calcular_iva(100)                 # posicional
calcular_iva(100, tasa=0.08)      # por nombre: más legible
def sumar(*numeros: float) -> float: return sum(numeros)          # sumar(1, 2, 3)
def crear(**datos: str) -> dict[str, str]: return datos           # crear(a="1")
```

⚠️ **Nunca** uses una lista como valor por defecto (`def f(x=[])`): se comparte entre
llamadas. Usa `None` y créala dentro de la función.

### TDD: el ciclo

```text
🔴 ROJO      Escribe UN test pequeño de lo que quieres. Córrelo: debe FALLAR.
🟢 VERDE     Escribe el código MÍNIMO para que pase. Aunque sea feo.
🔵 REFACTOR  Mejora nombres y estructura. Los tests te cuidan la espalda.
↺            Repite con el siguiente caso.
```

¿Por qué? Te obliga a pensar **qué** quieres antes del **cómo**, produce código fácil de
probar y te deja una red de seguridad para cambiar sin miedo.

### pytest esencial

```python
import pytest

@pytest.mark.parametrize(("entrada", "esperado"), [(100, 16.0), (0, 0.0)])
def test_calcular_iva(entrada, esperado):
    assert calcular_iva(entrada) == esperado

def test_calcular_iva_negativo_lanza_error():
    with pytest.raises(ValueError, match="negativo"):
        calcular_iva(-1)
```

Nombra los tests como frases: `test_<qué>_<condición>_<resultado>`.
Estructura cada test en **Arrange / Act / Assert** (preparar, ejecutar, verificar).

## 🧱 Legos

```bash
cd lego
uv run --with pytest pytest -v
```

`calculadora.py` y `test_calculadora.py` muestran funciones puras, guard clauses,
`parametrize` y `raises`.

## 🏋️ Ejercicio incremental (100 % TDD)

Crea `practica/ejercicio.py`. Los tests de `practica/test_ejercicio.py` ya están escritos:
**descomenta uno a la vez**, míralo fallar (🔴), hazlo pasar (🟢), mejora (🔵), haz commit.

- 🟢 **Base** — `validar_contrasena(texto: str) -> list[str]` devuelve la lista de
  errores (vacía si es válida). Reglas: ≥ 12 caracteres, al menos una mayúscula,
  una minúscula, un dígito y un símbolo.
- 🟡 **Reto** — Agrega tú (con TDD) la regla "no contiene la palabra `password`" sin
  importar mayúsculas.
- 🔴 **Extra** — `fuerza(texto) -> str` que devuelva `"débil"`, `"media"` o `"fuerte"`.

Haz un commit por ciclo: `test: ...` en rojo y `feat: ...` en verde.

## ✅ Checklist "lo domino"

- [ ] Escribo funciones pequeñas, con nombre claro, type hints y docstring
- [ ] Distingo una función pura de una con efectos secundarios
- [ ] Aplico el ciclo rojo → verde → refactor sin saltármelo
- [ ] Uso `parametrize` y `pytest.raises`

## 🔗 Para profundizar

- [pytest: cómo invocar y parametrizar](https://docs.pytest.org/en/stable/how-to/parametrize.html)
- *Test-Driven Development by Example*, Kent Beck (el libro clásico)
