# 24 · CRUD y tests de API

> Bifröst · Semana 6 · ⏱️ 60 min · 🎯 Hito 1 del proyecto

## 🎯 Objetivos

- Implementar un CRUD completo con códigos de estado correctos
- Organizar rutas con `APIRouter`
- Probar endpoints con `TestClient`
- Probar los casos felices **y** los errores

## 📖 Teoría

### CRUD con APIRouter

```python
from fastapi import APIRouter, HTTPException, Response, status

router = APIRouter(prefix="/libros", tags=["libros"])

@router.post("", status_code=status.HTTP_201_CREATED)
def crear(datos: LibroCrear, response: Response) -> LibroLeer:
    libro = ...  # guardar
    response.headers["Location"] = f"/libros/{libro.id}"
    return libro

@router.patch("/{libro_id}")
def actualizar(libro_id: int, cambios: LibroActualizar) -> LibroLeer:
    datos = cambios.model_dump(exclude_unset=True)   # solo lo enviado
    ...

@router.delete("/{libro_id}", status_code=status.HTTP_204_NO_CONTENT)
def borrar(libro_id: int) -> None: ...
```

En `main.py`: `app.include_router(router)`.

### TestClient

```python
from fastapi.testclient import TestClient
from app import app

cliente = TestClient(app)

def test_crear_libro_devuelve_201():
    r = cliente.post("/libros", json={"titulo": "Ficciones", "anio": 1944, "genero": "cuentos"})
    assert r.status_code == 201
    assert r.json()["id"] > 0
    assert r.headers["location"] == f"/libros/{r.json()['id']}"
```

`TestClient` llama a tu app **en memoria**, sin servidor ni red: los tests son rápidos.

### ¿Qué probar en cada endpoint?

| Endpoint | Casos mínimos |
|---|---|
| `POST` | 201 con datos válidos · 422 con datos inválidos |
| `GET /{id}` | 200 si existe · 404 si no |
| `GET` lista | Vacía · con datos · con filtros |
| `PATCH` | Cambia solo lo enviado · 404 · 422 |
| `DELETE` | 204 · 404 · ya no aparece en GET |

### Aislamiento

Cada test debe poder correr **solo y en cualquier orden**. Si guardas en memoria, reinicia
el almacén con una fixture `autouse`.

## 🧱 Legos

```bash
uv run --with "fastapi[standard]" --with pytest pytest lego/ -v
uv run --with "fastapi[standard]" fastapi dev lego/app.py
```

## 🏋️ Ejercicio incremental — Hito 1

- 🟢 **Base** — En `bifrost-api`: CRUD de `/libros` en memoria con router, esquemas de la
  lección 23 y **un test por fila de la tabla de arriba**.
- 🟡 **Reto** — CRUD de `/socios` con email único (409 si se repite).
- 🔴 **Extra** — `GET /libros` con paginación y header `X-Total-Count`.

Cierra el hito con un PR `feat: hito 1 crud en memoria` y el tag `bifrost-hito-1`.

## ✅ Checklist "lo domino"

- [ ] Escribo un CRUD con APIRouter y los códigos 200/201/204/404/422
- [ ] Implemento PATCH con `exclude_unset`
- [ ] Pruebo endpoints con TestClient, incluyendo los errores
- [ ] Mis tests son independientes entre sí

## 🔗 Para profundizar

- [FastAPI: Testing](https://fastapi.tiangolo.com/es/tutorial/testing/)
- [FastAPI: Bigger Applications](https://fastapi.tiangolo.com/es/tutorial/bigger-applications/)
