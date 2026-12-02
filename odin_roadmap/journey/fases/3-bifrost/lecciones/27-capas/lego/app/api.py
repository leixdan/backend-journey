"""Router HTTP: traduce peticiones a llamadas de servicio. Sin SQL ni reglas."""

from typing import Annotated

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app import servicios
from app.db import get_session
from app.esquemas import LibroActualizar, LibroCrear, LibroLeer

router = APIRouter(prefix="/libros", tags=["libros"])
SesionDep = Annotated[Session, Depends(get_session)]


@router.get("")
def listar(
    session: SesionDep,
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
    offset: Annotated[int, Query(ge=0)] = 0,
) -> list[LibroLeer]:
    libros = servicios.listar_libros(session, limit, offset)
    return [LibroLeer.model_validate(libro) for libro in libros]


@router.post("", status_code=status.HTTP_201_CREATED)
def crear(datos: LibroCrear, session: SesionDep) -> LibroLeer:
    return LibroLeer.model_validate(servicios.crear_libro(session, datos))


@router.get("/{libro_id}")
def obtener(libro_id: int, session: SesionDep) -> LibroLeer:
    return LibroLeer.model_validate(servicios.obtener_libro(session, libro_id))


@router.patch("/{libro_id}")
def actualizar(libro_id: int, cambios: LibroActualizar, session: SesionDep) -> LibroLeer:
    return LibroLeer.model_validate(servicios.actualizar_libro(session, libro_id, cambios))


@router.delete("/{libro_id}", status_code=status.HTTP_204_NO_CONTENT)
def borrar(libro_id: int, session: SesionDep) -> None:
    servicios.borrar_libro(session, libro_id)
