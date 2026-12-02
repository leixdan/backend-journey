"""Lego 22 — FastAPI mínimo: path params, query params, validación y 404."""

from typing import Annotated

from fastapi import FastAPI, HTTPException, Query

app = FastAPI(title="Biblioteca Bifröst", version="0.1.0")

LIBROS = [
    {"id": 1, "titulo": "Cien años de soledad", "genero": "novela", "anio": 1967},
    {"id": 2, "titulo": "Ficciones", "genero": "cuentos", "anio": 1944},
    {"id": 3, "titulo": "Pedro Páramo", "genero": "novela", "anio": 1955},
    {"id": 4, "titulo": "El llano en llamas", "genero": "cuentos", "anio": 1953},
]


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/libros")
def listar_libros(
    genero: str | None = None,
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
) -> list[dict[str, object]]:
    resultado = [lib for lib in LIBROS if genero is None or lib["genero"] == genero]
    return resultado[:limit]


@app.get("/libros/{libro_id}")
def obtener_libro(libro_id: int) -> dict[str, object]:
    for libro in LIBROS:
        if libro["id"] == libro_id:
            return libro
    raise HTTPException(status_code=404, detail=f"Libro {libro_id} no encontrado")
