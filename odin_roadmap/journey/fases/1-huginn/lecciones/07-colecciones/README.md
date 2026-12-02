# 07 · Colecciones

> Huginn · Semana 2 · ⏱️ 60 min · 🧩 Esta lección construye el corazón de `draupnir`.

## 🎯 Objetivos

- Elegir la colección correcta: `list`, `tuple`, `dict` o `set`
- Escribir *comprehensions* legibles
- Ordenar, agrupar y resumir datos (`sorted`, `key`, `defaultdict`, `Counter`)
- Usar `enumerate`, `zip`, `any`, `all`, `sum`, `min` y `max`

## 📖 Teoría

### ¿Cuál uso?

| Colección | Ejemplo | Ordenada | Mutable | Duplicados | Úsala para… |
|---|---|---|---|---|---|
| `list` | `[1, 2, 2]` | ✅ | ✅ | ✅ | Secuencias que cambian |
| `tuple` | `(19.4, -99.1)` | ✅ | ❌ | ✅ | Registros fijos, claves de dict |
| `dict` | `{"comida": 250}` | ✅ (inserción) | ✅ | claves únicas | Buscar por clave en O(1) |
| `set` | `{"a", "b"}` | ❌ | ✅ | ❌ | Unicidad y "¿está en…?" rápido |

### Operaciones clave

```python
gastos = [250, 1200, 80]
gastos.append(99); gastos[0]; gastos[-1]; gastos[1:3]; len(gastos)

precios = {"cafe": 45, "pan": 12}
precios["te"] = 30
precios.get("leche", 0)         # 0 si no existe (no lanza KeyError)
for producto, precio in precios.items(): ...

vistos = {"a", "b"}; "a" in vistos; vistos | {"c"}; vistos & {"b", "z"}
```

### Comprehensions

```python
cuadrados = [n**2 for n in range(10)]
pares = [n for n in numeros if n % 2 == 0]
por_id = {g["id"]: g for g in gastos}            # dict comprehension
categorias = {g["categoria"] for g in gastos}    # set comprehension
```

Si una comprehension no cabe en una línea legible, usa un `for` normal.

### Ordenar y resumir

```python
sorted(gastos, key=lambda g: g["monto"], reverse=True)[:3]   # top 3
sum(g["monto"] for g in gastos)                              # generador: sin lista intermedia
max(gastos, key=lambda g: g["monto"])

from collections import Counter, defaultdict
Counter(g["categoria"] for g in gastos).most_common(2)

totales: defaultdict[str, float] = defaultdict(float)
for g in gastos:
    totales[g["categoria"]] += g["monto"]
```

### Iterar como profesional

```python
for i, nombre in enumerate(nombres, start=1): print(i, nombre)
for nombre, edad in zip(nombres, edades): ...
any(g["monto"] > 1000 for g in gastos)     # ¿alguno?
all(g["monto"] > 0 for g in gastos)        # ¿todos?
```

### Mutabilidad: la trampa clásica

```python
a = [1, 2]; b = a; b.append(3)   # ¡a también cambió! Son el MISMO objeto
b = a.copy()                      # o list(a): copia superficial
```

## 🧱 Legos

```bash
uv run python lego/colecciones.py
```

## 🏋️ Ejercicio incremental

Implementa en `practica/ejercicio.py` funciones **puras** sobre una lista de gastos
(`list[dict]` con `monto`, `categoria` y `fecha` en formato `"AAAA-MM-DD"`):

```bash
uv run --with pytest pytest practica/ -v
```

- 🟢 **Base**
  - `total(gastos) -> float`
  - `filtrar_por_categoria(gastos, categoria) -> list[dict]`
  - `totales_por_categoria(gastos) -> dict[str, float]`
  - `top_n(gastos, n) -> list[dict]` (los n más caros, de mayor a menor)
- 🟡 **Reto** — `filtrar_por_mes(gastos, "2026-12")` y `categorias_unicas(gastos) -> set[str]`.
- 🔴 **Extra** — `porcentajes_por_categoria(gastos) -> dict[str, float]` redondeados a 1 decimal.

Estas funciones pasarán casi tal cual a `draupnir/servicios.py`.

## ✅ Checklist "lo domino"

- [ ] Elijo entre list, tuple, dict y set y explico por qué
- [ ] Escribo comprehensions de lista, diccionario y conjunto
- [ ] Ordeno con `sorted(..., key=...)` y agrupo con `defaultdict` o `Counter`
- [ ] Entiendo la mutabilidad y cuándo copiar

## 🔗 Para profundizar

- [Estructuras de datos (tutorial oficial)](https://docs.python.org/es/3/tutorial/datastructures.html)
- [collections](https://docs.python.org/es/3/library/collections.html)
