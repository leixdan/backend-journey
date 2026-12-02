"""Servicios: reglas de negocio. No saben nada de HTTP."""

from collections.abc import Sequence

from sqlalchemy.orm import Session

from app.esquemas import LibroActualizar, LibroCrear
from app.modelos import Libro
from app.repositorio import LibroRepositorio


class LibroNoEncontradoError(Exception):
    def __init__(self, libro_id: int) -> None:
        super().__init__(f"Libro {libro_id} no encontrado")


class TituloDuplicadoError(Exception):
    def __init__(self, titulo: str) -> None:
        super().__init__(f"Ya existe un libro con el título {titulo!r}")


def listar_libros(session: Session, limit: int, offset: int) -> Sequence[Libro]:
    return LibroRepositorio(session).listar(limit, offset)


def obtener_libro(session: Session, libro_id: int) -> Libro:
    libro = LibroRepositorio(session).obtener(libro_id)
    if libro is None:
        raise LibroNoEncontradoError(libro_id)
    return libro


def crear_libro(session: Session, datos: LibroCrear) -> Libro:
    repo = LibroRepositorio(session)
    if repo.por_titulo(datos.titulo):
        raise TituloDuplicadoError(datos.titulo)
    libro = repo.agregar(datos.model_dump())
    session.commit()
    return libro


def actualizar_libro(session: Session, libro_id: int, cambios: LibroActualizar) -> Libro:
    libro = obtener_libro(session, libro_id)
    for campo, valor in cambios.model_dump(exclude_unset=True).items():
        setattr(libro, campo, valor)
    session.commit()
    return libro


def borrar_libro(session: Session, libro_id: int) -> None:
    libro = obtener_libro(session, libro_id)
    LibroRepositorio(session).borrar(libro)
    session.commit()
