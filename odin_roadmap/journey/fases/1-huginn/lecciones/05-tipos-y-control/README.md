# 05 · Tipos y control de flujo

> Huginn · Semana 2 · ⏱️ 60 min

## 🎯 Objetivos

- Usar los tipos básicos (`int`, `float`, `str`, `bool`, `None`) con *type hints*
- Formatear texto con f-strings
- Controlar el flujo con `if/elif/else`, `for`, `while`, `break` y `continue`
- Reconocer valores *truthy* y *falsy*

## 📖 Teoría

### Tipos básicos y type hints

```python
edad: int = 30
precio: float = 19.99
nombre: str = "Daniel"
activo: bool = True
apodo: str | None = None      # puede ser str o None
```

Los *type hints* **no** cambian cómo se ejecuta Python, pero documentan tu intención y
permiten que herramientas como `mypy` y tu editor detecten errores antes de ejecutar.

### Conversión y operaciones útiles

```python
int("42"), float("3.5"), str(10)      # conversión explícita
7 // 2   # 3   división entera
7 % 2    # 1   residuo (módulo)
2 ** 10  # 1024
round(3.14159, 2)  # 3.14
```

### f-strings

```python
total = 1234.5
print(f"Total: ${total:,.2f}")     # Total: $1,234.50
print(f"{nombre:<10}|")            # alinea a la izquierda en 10 espacios
print(f"{total=}")                 # total=1234.5   (genial para depurar)
```

### Strings: métodos que usarás siempre

`.strip()`, `.lower()`, `.upper()`, `.title()`, `.split(",")`, `", ".join(lista)`,
`.replace("a", "b")`, `.startswith("x")`, `"sub" in texto`. Los strings son **inmutables**:
los métodos devuelven un string nuevo.

### Condicionales

```python
if temperatura > 30:
    estado = "calor"
elif temperatura > 15:
    estado = "templado"
else:
    estado = "frío"

estado = "par" if n % 2 == 0 else "impar"   # expresión condicional (una línea)
```

**Truthy / falsy:** son falsos `False`, `None`, `0`, `0.0`, `""`, `[]`, `{}`, `set()`.
Todo lo demás es verdadero → `if lista:` significa "si la lista no está vacía".

`==` compara valores; `is` compara identidad. Usa `is` **solo** con `None`: `if x is None:`.

### Bucles

```python
for i in range(1, 6):          # 1, 2, 3, 4, 5
    if i == 3:
        continue               # salta a la siguiente vuelta
    print(i)

intentos = 0
while intentos < 3:
    intentos += 1
    if adivino():
        break                  # sale del bucle
```

### `match` (Python 3.10+)

```python
match comando:
    case "agregar":
        ...
    case "listar" | "ls":
        ...
    case _:
        print("Comando desconocido")
```

## 🧱 Legos

```bash
uv run python lego/tipos.py
uv run python lego/control.py
```

## 🏋️ Ejercicio incremental

Crea `practica/ejercicio.py` para que pasen los tests de `practica/test_ejercicio.py`:

```bash
uv run --with pytest pytest practica/ -v
```

- 🟢 **Base**
  1. `clasificar(n: int) -> str` → `"Odin"` si es múltiplo de 3 y de 5, `"Huginn"` si es
     múltiplo de 3, `"Muninn"` si es de 5; si no, el número como texto.
  2. `formatear_monto(monto: float) -> str` → `1234.5` se convierte en `"$1,234.50"`.
  3. `contar_vocales(texto: str) -> int` (sin distinguir mayúsculas; considera también á, é, í, ó, ú).
- 🟡 **Reto** — `es_palindromo(texto: str) -> bool`, que ignore espacios, mayúsculas y acentos.
- 🔴 **Extra** — Un juego de adivinar el número (`random.randint`) con un máximo de 5 intentos,
  pistas "más alto/más bajo" y uso de `while`/`break`.

## ✅ Checklist "lo domino"

- [ ] Uso los tipos básicos y anoto *type hints* en variables y funciones
- [ ] Formateo números y texto con f-strings
- [ ] Escribo `if/elif/else`, `for`, `while` y `match` con fluidez
- [ ] Sé qué valores son falsy y uso `is None` correctamente

## 🔗 Para profundizar

- [Tutorial oficial de Python (en español)](https://docs.python.org/es/3/tutorial/) — caps. 3 y 4
