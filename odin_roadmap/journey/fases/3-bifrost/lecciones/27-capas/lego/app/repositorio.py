"""Repositorio: TODAS las consultas a la tabla libros. Sin reglas de negocio."""

from collections.abc import Sequence
from typing import Any

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modelos import Libro


class LibroRepositorio:
    def __init__(self, session: Session) -> None:
        self.session = session

    def listar(self, limit: int = 20, offset: int = 0) -> Sequence[Libro]:
        stmt = select(Libro).order_by(Libro.id).limit(limit).offset(offset)
        return self.session.scalars(stmt).all()

    def obtener(self, libro_id: int) -> Libro | None:
        return self.session.get(Libro, libro_id)

    def por_titulo(self, titulo: str) -> Libro | None:
        return self.session.scalars(select(Libro).where(Libro.titulo == titulo)).first()

    def agregar(self, datos: dict[str, Any]) -> Libro:
        libro = Libro(**datos)
        self.session.add(libro)
        self.session.flush()  # asigna el id sin cerrar la transacción
        return libro

    def borrar(self, libro: Libro) -> None:
        self.session.delete(libro)
