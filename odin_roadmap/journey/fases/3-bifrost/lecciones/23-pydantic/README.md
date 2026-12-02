# 23 · Pydantic y esquemas

> Bifröst · Semana 6 · ⏱️ 60 min

## 🎯 Objetivos

- Definir modelos con `BaseModel` y restricciones con `Field`
- Separar esquemas por intención: crear, actualizar y leer
- Escribir validadores propios
- Serializar con `model_dump` y validar con `model_validate`

## 📖 Teoría

### BaseModel y Field

```python
from typing import Annotated
from pydantic import BaseModel, EmailStr, Field

class SocioCrear(BaseModel):
    nombre: Annotated[str, Field(min_length=2, max_length=100)]
    email: EmailStr                                   # valida el formato
    edad: Annotated[int, Field(ge=12)] | None = None  # opcional
```

Si los datos no cumplen, Pydantic lanza `ValidationError` con **todos** los errores a la
vez; FastAPI lo convierte en un 422 con el detalle.

### Un esquema por intención

```text
LibroCrear       ← lo que el cliente ENVÍA para crear (sin id)
LibroActualizar  ← todo opcional (para PATCH)
LibroLeer        ← lo que la API DEVUELVE (con id y campos calculados)
```

¿Por qué no un solo modelo? Porque así el cliente **no puede** mandar un `id`, y tú
**no puedes** devolver por error un campo sensible (como `password_hash`). Con
`response_model` (o el tipo de retorno), FastAPI filtra la salida.

### Validadores propios

```python
from pydantic import field_validator, model_validator

class Prestamo(BaseModel):
    dias: int = 14

    @field_validator("dias")
    @classmethod
    def dias_razonables(cls, v: int) -> int:
        if not 1 <= v <= 30:
            raise ValueError("El préstamo debe durar entre 1 y 30 días")
        return v
```

`@model_validator(mode="after")` sirve para reglas que involucran varios campos.

### Ida y vuelta

```python
libro = LibroCrear.model_validate({"titulo": "Ficciones", "anio": 1944})
libro.model_dump()                       # → dict
libro.model_dump(exclude_unset=True)     # solo lo que el cliente envió (clave para PATCH)
libro.model_dump_json()                  # → str JSON
```

Para leer desde objetos ORM (lección 25): `model_config = ConfigDict(from_attributes=True)`.

## 🧱 Legos

```bash
uv run --with "pydantic[email]" python lego/esquemas.py
```

## 🏋️ Ejercicio incremental

En `bifrost-api/src/bifrost/esquemas/`:

- 🟢 **Base**
  1. `LibroCrear`, `LibroActualizar` y `LibroLeer` con: título (1–200 caracteres), año
     (800–2100), género (de una lista cerrada con `Literal` o `Enum`) y ejemplares (≥ 0).
  2. Tests unitarios **sin FastAPI**: datos válidos pasan; cada regla rota lanza `ValidationError`.
  3. Usa los esquemas en tus endpoints de la lección 22.
- 🟡 **Reto** — Un validador que limpie espacios y ponga en mayúscula la primera letra del título.
- 🔴 **Extra** — Agrega `model_config = ConfigDict(json_schema_extra={"examples": [...]})`
  y mira el ejemplo en `/docs`.

## ✅ Checklist "lo domino"

- [ ] Defino modelos con `Field` y tipos como `EmailStr` y `Literal`
- [ ] Separo los esquemas de crear, actualizar y leer, y explico por qué
- [ ] Escribo validadores de campo y de modelo
- [ ] Uso `model_dump(exclude_unset=True)` para PATCH

## 🔗 Para profundizar

- [Documentación de Pydantic](https://docs.pydantic.dev/latest/concepts/models/)
