"""Lego 24 — CRUD en memoria con APIRouter y códigos de estado correctos."""

from itertools import count
from typing import Annotated

from fastapi import APIRouter, FastAPI, HTTPException, Response, status
from pydantic import BaseModel, Field


class LibroCrear(BaseModel):
    titulo: Annotated[str, Field(min_length=1, max_length=200)]
    anio: Annotated[int, Field(ge=800, le=2100)]


class LibroActualizar(BaseModel):
    titulo: Annotated[str, Field(min_length=1, max_length=200)] | None = None
    anio: Annotated[int, Field(ge=800, le=2100)] | None = None


class LibroLeer(LibroCrear):
    id: int


# "Base de datos" en memoria
LIBROS: dict[int, LibroLeer] = {}
_ids = count(1)


def reiniciar() -> None:
    global _ids
    LIBROS.clear()
    _ids = count(1)


def _obtener_o_404(libro_id: int) -> LibroLeer:
    libro = LIBROS.get(libro_id)
    if libro is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, f"Libro {libro_id} no encontrado")
    return libro


router = APIRouter(prefix="/libros", tags=["libros"])


@router.get("")
def listar() -> list[LibroLeer]:
    return list(LIBROS.values())


@router.post("", status_code=status.HTTP_201_CREATED)
def crear(datos: LibroCrear, response: Response) -> LibroLeer:
    libro = LibroLeer(id=next(_ids), **datos.model_dump())
    LIBROS[libro.id] = libro
    response.headers["Location"] = f"/libros/{libro.id}"
    return libro


@router.get("/{libro_id}")
def obtener(libro_id: int) -> LibroLeer:
    return _obtener_o_404(libro_id)


@router.patch("/{libro_id}")
def actualizar(libro_id: int, cambios: LibroActualizar) -> LibroLeer:
    actual = _obtener_o_404(libro_id)
    nuevo = actual.model_copy(update=cambios.model_dump(exclude_unset=True))
    LIBROS[libro_id] = nuevo
    return nuevo


@router.delete("/{libro_id}", status_code=status.HTTP_204_NO_CONTENT)
def borrar(libro_id: int) -> None:
    _obtener_o_404(libro_id)
    del LIBROS[libro_id]


app = FastAPI(title="Lego 24 · CRUD")
app.include_router(router)
