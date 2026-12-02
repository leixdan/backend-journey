# 25 · SQLAlchemy 2

> Bifröst · Semana 7 · ⏱️ 60 min

## 🎯 Objetivos

- Entender engine, conexión y `Session`
- Declarar modelos con `DeclarativeBase`, `Mapped` y `mapped_column`
- Definir relaciones 1:N y N:M con `relationship`
- Consultar con `select()` al estilo 2.0 y evitar el problema N+1

## 📖 Teoría

### ¿Por qué un ORM si ya sé SQL?

El ORM (*Object-Relational Mapper*) traduce entre filas y objetos de Python: menos código
repetitivo, tipos verificables y portabilidad. **Pero no reemplaza saber SQL**: cuando
algo va lento, lo depuras leyendo el SQL que genera (`echo=True`).

### Piezas

```python
from sqlalchemy import ForeignKey, String, create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column, relationship

engine = create_engine("postgresql+psycopg:///odin", echo=True)   # echo: muestra el SQL

class Base(DeclarativeBase):
    pass

class Autor(Base):
    __tablename__ = "autores"
    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(100))
    pais: Mapped[str | None]                       # Optional → columna NULL
    libros: Mapped[list["Libro"]] = relationship(back_populates="autor")

class Libro(Base):
    __tablename__ = "libros"
    id: Mapped[int] = mapped_column(primary_key=True)
    titulo: Mapped[str] = mapped_column(String(200))
    autor_id: Mapped[int] = mapped_column(ForeignKey("autores.id"))
    autor: Mapped[Autor] = relationship(back_populates="libros")
```

`Mapped[str]` → `NOT NULL`; `Mapped[str | None]` → admite NULL. Los type hints también
definen el esquema.

### La Session: unidad de trabajo

```python
with Session(engine) as session:
    autor = Autor(nombre="Juan Rulfo", pais="México")
    session.add(autor)
    session.commit()                         # INSERT real aquí

    stmt = select(Libro).where(Libro.titulo.ilike("%llano%")).order_by(Libro.titulo)
    libros = session.scalars(stmt).all()     # list[Libro]

    libro = session.get(Libro, 3)            # por llave primaria, o None
```

La sesión acumula cambios y los envía en el `commit()`. Si hay una excepción antes, haz
`rollback()` (el `with` cierra la sesión por ti).

⚠️ El estilo viejo `session.query(Libro).filter(...)` es legado. En tutoriales antiguos
lo verás mucho: tú usa `select()`.

### El problema N+1

```python
for libro in session.scalars(select(Libro)):
    print(libro.autor.nombre)   # ¡una consulta EXTRA por cada libro!
```

Solución: carga anticipada.

```python
from sqlalchemy.orm import selectinload
stmt = select(Libro).options(selectinload(Libro.autor))   # 2 consultas en total
```

Con `echo=True` lo ves claramente.

## 🧱 Legos

```bash
uv run --with sqlalchemy python lego/orm.py
```

Usa SQLite en memoria para que corra sin configurar nada; el código es idéntico con PostgreSQL.

## 🏋️ Ejercicio incremental — Hito 2 (inicio)

En `bifrost-api`: `uv add sqlalchemy "psycopg[binary]"`.

- 🟢 **Base**
  1. `db.py` con `engine`, `SessionLocal` y `Base`.
  2. `modelos.py` con `Autor`, `Libro`, `Socio` y `Prestamo` (mismas reglas que en Mímir),
     incluida la relación N:M libro–autor con una tabla de asociación.
  3. Script `scripts/sembrar.py` que inserte datos de prueba con el ORM.
- 🟡 **Reto** — Con `echo=True`, provoca un N+1 y corrígelo con `selectinload`. Anota
  cuántas consultas hubo antes y después.
- 🔴 **Extra** — Agrega una propiedad híbrida o un método `Libro.disponibles(session)`.

## ✅ Checklist "lo domino"

- [ ] Declaro modelos con `Mapped` y `mapped_column`
- [ ] Defino relaciones 1:N y N:M con `relationship` y `back_populates`
- [ ] Consulto con `select()`, `where`, `order_by`, `scalars` y `get`
- [ ] Detecto y corrijo un N+1

## 🔗 Para profundizar

- [Tutorial unificado de SQLAlchemy 2.0](https://docs.sqlalchemy.org/en/20/tutorial/)
- [ORM Quick Start](https://docs.sqlalchemy.org/en/20/orm/quickstart.html)
