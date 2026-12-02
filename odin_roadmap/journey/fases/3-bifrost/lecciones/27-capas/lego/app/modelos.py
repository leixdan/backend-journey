"""Modelos SQLAlchemy: la forma de las tablas."""

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.db import Base


class Libro(Base):
    __tablename__ = "libros"

    id: Mapped[int] = mapped_column(primary_key=True)
    titulo: Mapped[str] = mapped_column(String(200), unique=True)
    anio: Mapped[int]
    ejemplares: Mapped[int] = mapped_column(default=1)
