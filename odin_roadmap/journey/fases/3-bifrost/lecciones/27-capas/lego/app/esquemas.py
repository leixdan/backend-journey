"""Esquemas Pydantic: el contrato de la API."""

from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field

Titulo = Annotated[str, Field(min_length=1, max_length=200)]
Anio = Annotated[int, Field(ge=800, le=2100)]
Ejemplares = Annotated[int, Field(ge=0)]


class LibroCrear(BaseModel):
    titulo: Titulo
    anio: Anio
    ejemplares: Ejemplares = 1


class LibroActualizar(BaseModel):
    titulo: Titulo | None = None
    anio: Anio | None = None
    ejemplares: Ejemplares | None = None


class LibroLeer(LibroCrear):
    model_config = ConfigDict(from_attributes=True)
    id: int
