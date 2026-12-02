"""Lego 25 — SQLAlchemy 2: modelos, relaciones, select() y el problema N+1."""

from sqlalchemy import Column, ForeignKey, String, Table, create_engine, event, select
from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    Session,
    mapped_column,
    relationship,
    selectinload,
)


class Base(DeclarativeBase):
    pass


# Tabla de asociación N:M (no necesita clase propia)
libro_autor = Table(
    "libro_autor",
    Base.metadata,
    Column("libro_id", ForeignKey("libros.id", ondelete="CASCADE"), primary_key=True),
    Column("autor_id", ForeignKey("autores.id"), primary_key=True),
)


class Autor(Base):
    __tablename__ = "autores"
    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(100))
    pais: Mapped[str | None]
    libros: Mapped[list["Libro"]] = relationship(secondary=libro_autor, back_populates="autores")

    def __repr__(self) -> str:
        return f"Autor({self.nombre!r})"


class Libro(Base):
    __tablename__ = "libros"
    id: Mapped[int] = mapped_column(primary_key=True)
    titulo: Mapped[str] = mapped_column(String(200))
    anio: Mapped[int | None]
    autores: Mapped[list[Autor]] = relationship(secondary=libro_autor, back_populates="libros")

    def __repr__(self) -> str:
        return f"Libro({self.titulo!r})"


engine = create_engine("sqlite:///:memory:")

# Contador de consultas para VER el problema N+1
consultas = {"n": 0}


@event.listens_for(engine, "before_cursor_execute")
def contar(*_: object) -> None:
    consultas["n"] += 1


def main() -> None:
    Base.metadata.create_all(engine)

    with Session(engine) as session:
        rulfo = Autor(nombre="Juan Rulfo", pais="México")
        borges = Autor(nombre="Jorge Luis Borges", pais="Argentina")
        session.add_all(
            [
                Libro(titulo="Pedro Páramo", anio=1955, autores=[rulfo]),
                Libro(titulo="El llano en llamas", anio=1953, autores=[rulfo]),
                Libro(titulo="Ficciones", anio=1944, autores=[borges]),
                Libro(titulo="El Aleph", anio=1949, autores=[borges]),
            ]
        )
        session.commit()

    with Session(engine) as session:
        stmt = select(Libro).where(Libro.anio < 1950).order_by(Libro.anio)
        print("Antes de 1950:", session.scalars(stmt).all())

        autor = session.scalars(select(Autor).where(Autor.nombre.like("%Rulfo"))).one()
        print(f"Libros de {autor.nombre}:", autor.libros)

    with Session(engine) as session:
        consultas["n"] = 0
        for libro in session.scalars(select(Libro)):
            _ = [a.nombre for a in libro.autores]  # carga perezosa: 1 consulta por libro
        print(f"\n❌ Sin selectinload: {consultas['n']} consultas (N+1)")

    with Session(engine) as session:
        consultas["n"] = 0
        for libro in session.scalars(select(Libro).options(selectinload(Libro.autores))):
            _ = [a.nombre for a in libro.autores]
        print(f"✅ Con selectinload: {consultas['n']} consultas")


if __name__ == "__main__":
    main()
