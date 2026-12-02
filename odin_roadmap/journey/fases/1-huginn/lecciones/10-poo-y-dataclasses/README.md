# 10 · POO y dataclasses

> Huginn · Semana 3 · ⏱️ 60 min

## 🎯 Objetivos

- Entender clases, objetos, atributos y métodos
- Modelar datos con `@dataclass` (y `frozen=True` para inmutabilidad)
- Validar en `__post_init__` y usar `Enum` para valores cerrados
- Usar `Decimal` para dinero
- Preferir composición sobre herencia

## 📖 Teoría

### Clases en 1 minuto

```python
class Cuenta:
    def __init__(self, titular: str, saldo: float = 0) -> None:
        self.titular = titular        # atributo de instancia
        self.saldo = saldo

    def depositar(self, monto: float) -> None:   # método
        if monto <= 0:
            raise ValueError("El depósito debe ser positivo")
        self.saldo += monto

cuenta = Cuenta("Daniel")    # objeto (instancia)
cuenta.depositar(100)
```

`self` es el objeto sobre el que se llama el método. Una clase agrupa **datos + comportamiento**.

### dataclasses: clases de datos sin código repetitivo

```python
from dataclasses import dataclass, field
from datetime import date
from decimal import Decimal

@dataclass(frozen=True)              # frozen: inmutable y "hasheable"
class Gasto:
    monto: Decimal
    categoria: Categoria
    descripcion: str = ""
    fecha: date = field(default_factory=date.today)   # valor por defecto calculado

    def __post_init__(self) -> None:                   # validación al crear
        if self.monto <= 0:
            raise ValueError("El monto debe ser positivo")
```

Te genera `__init__`, `__repr__` y `__eq__` gratis. Un objeto **inválido no debería poder existir**.

### Enum: valores cerrados

```python
from enum import StrEnum

class Categoria(StrEnum):
    COMIDA = "comida"
    TRANSPORTE = "transporte"

Categoria("comida")        # Categoria.COMIDA
Categoria("pizza")         # ValueError → typos imposibles
```

### Decimal para dinero

```python
0.1 + 0.2                          # 0.30000000000000004  😱
Decimal("0.1") + Decimal("0.2")    # Decimal('0.3')       ✅
Decimal("250.5").quantize(Decimal("0.01"))   # 250.50
```

Crea `Decimal` siempre **desde string**, nunca desde float: `Decimal(0.1)` arrastra el error.
En banca esto no es opcional. 🏦

### Métodos especiales y propiedades

```python
@property
def es_grande(self) -> bool:       # se usa como atributo: gasto.es_grande
    return self.monto > 1000

@classmethod
def desde_dict(cls, datos: dict) -> "Gasto":   # constructor alternativo
    return cls(monto=Decimal(datos["monto"]), categoria=Categoria(datos["categoria"]))
```

### Composición > herencia

```python
@dataclass
class Presupuesto:          # Presupuesto TIENE gastos (composición)
    limite: Decimal
    gastos: list[Gasto] = field(default_factory=list)
```

La herencia (`class A(B)`) crea un acoplamiento fuerte; úsala solo cuando de verdad
"A **es un** B". Para jerarquías de excepciones es perfecta; para casi todo lo demás,
compón.

## 🧱 Legos

```bash
cd lego
uv run --with pytest pytest -v
uv run python modelos.py
```

## 🏋️ Ejercicio incremental

En `proyectos/draupnir/src/draupnir/modelos.py` (rama `feat/draupnir-modelos`):

- 🟢 **Base**
  - `Categoria(StrEnum)` con: comida, transporte, servicios, ocio, salud, otros.
  - `Gasto` como dataclass `frozen` con `id: int | None`, `monto: Decimal`, `categoria`,
    `descripcion` y `fecha`. Debe rechazar montos ≤ 0 y descripciones de más de 100 caracteres.
  - `Gasto.a_dict()` y `Gasto.desde_dict()` para serializar a JSON (montos como string).
  - Tests con TDD de todo lo anterior.
- 🟡 **Reto** — Refactoriza `servicios.py` para trabajar con `list[Gasto]` en vez de `list[dict]`.
- 🔴 **Extra** — `Presupuesto` con método `excedido_por(gastos) -> dict[Categoria, Decimal]`.

## ✅ Checklist "lo domino"

- [ ] Explico clase, objeto, atributo, método y `self`
- [ ] Modelo datos con `@dataclass`, `field(default_factory=...)` y `__post_init__`
- [ ] Uso `Enum` para valores cerrados y `Decimal` para dinero
- [ ] Sé cuándo usar composición y cuándo herencia

## 🔗 Para profundizar

- [dataclasses](https://docs.python.org/es/3/library/dataclasses.html)
- [decimal](https://docs.python.org/es/3/library/decimal.html)
