# 22 · FastAPI: primeros pasos

> Bifröst · Semana 6 · ⏱️ 60 min

## 🎯 Objetivos

- Crear una app FastAPI y correrla en modo desarrollo
- Definir rutas con *path params*, *query params* y cuerpo
- Explorar la documentación automática (`/docs`)
- Entender `def` vs `async def` (lo justo)

## 📖 Teoría

### Hola, FastAPI

```bash
uv add "fastapi[standard]"
uv run fastapi dev src/mi_app/main.py     # recarga automática al guardar
```

```python
from fastapi import FastAPI

app = FastAPI(title="Biblioteca")

@app.get("/libros/{libro_id}")
def obtener_libro(libro_id: int, detalle: bool = False) -> dict[str, object]:
    return {"id": libro_id, "detalle": detalle}
```

- `libro_id` está en la ruta → **path param**, convertido a `int` y validado.
- `detalle` no está en la ruta → **query param**: `/libros/3?detalle=true`.
- Si mandas `/libros/abc` → **422** automático, con un mensaje claro.

**Esa es la magia de FastAPI:** los *type hints* que ya escribes se vuelven validación,
conversión y documentación.

### Documentación gratis

Abre `http://127.0.0.1:8000/docs` (Swagger UI) o `/redoc`. Puedes probar cada endpoint
desde el navegador. El esquema crudo está en `/openapi.json`.

### Cuerpo de la petición

```python
from pydantic import BaseModel

class LibroNuevo(BaseModel):
    titulo: str
    anio: int

@app.post("/libros", status_code=201)
def crear_libro(libro: LibroNuevo) -> LibroNuevo:
    return libro
```

Un parámetro cuyo tipo es un modelo Pydantic se lee del **body JSON** (lección 23).

### `def` o `async def`

- Si llamas librerías **síncronas** (SQLAlchemy clásico, psycopg normal) → `def`.
  FastAPI las ejecuta en un pool de hilos.
- Si todo lo que haces es `await` de librerías asíncronas → `async def`.
- Nunca hagas trabajo bloqueante dentro de `async def`: congelas el servidor.

En este curso usamos `def`: es más simple y suficiente para un junior sólido.

## 🧱 Legos

```bash
uv run --with "fastapi[standard]" fastapi dev lego/main.py
# abre http://127.0.0.1:8000/docs
```

Prueba también desde otra terminal:

```bash
curl -s "localhost:8000/libros?genero=cuentos" | jq
curl -s localhost:8000/libros/abc | jq          # 422
```

## 🏋️ Ejercicio incremental

Inicia el proyecto: `cd proyectos && uv init --package bifrost-api && uv add "fastapi[standard]"`.

- 🟢 **Base**
  1. `GET /health` → `{"status": "ok"}`.
  2. `GET /libros` con una lista fija de 5 libros y filtro opcional `genero`.
  3. `GET /libros/{libro_id}` → el libro, o `HTTPException(404)` si no existe.
  4. Revisa `/docs` y prueba todo desde ahí.
- 🟡 **Reto** — Agrega `limit` (1–100, por defecto 20) y `offset` (≥ 0) con
  `Query(ge=..., le=...)`.
- 🔴 **Extra** — Agrega `title`, `version` y `description` a la app y mira cómo cambia `/docs`.

## ✅ Checklist "lo domino"

- [ ] Creo una app FastAPI y la corro con `fastapi dev`
- [ ] Distingo path params, query params y body
- [ ] Uso `HTTPException` con el código correcto
- [ ] Exploro y pruebo mi API desde `/docs`

## 🔗 Para profundizar

- [Tutorial oficial de FastAPI (en español)](https://fastapi.tiangolo.com/es/tutorial/)
