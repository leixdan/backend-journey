"""Lego 23 — Esquemas Pydantic por intención, validadores y serialización."""

from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field, ValidationError, field_validator

Genero = Literal["novela", "cuentos", "ensayo", "tecnologia", "mitologia"]


class LibroBase(BaseModel):
    titulo: Annotated[str, Field(min_length=1, max_length=200)]
    anio: Annotated[int, Field(ge=800, le=2100)]
    genero: Genero
    ejemplares: Annotated[int, Field(ge=0)] = 1

    @field_validator("titulo")
    @classmethod
    def limpiar_titulo(cls, v: str) -> str:
        return v.strip()


class LibroCrear(LibroBase):
    pass


class LibroActualizar(BaseModel):
    titulo: Annotated[str, Field(min_length=1, max_length=200)] | None = None
    anio: Annotated[int, Field(ge=800, le=2100)] | None = None
    genero: Genero | None = None
    ejemplares: Annotated[int, Field(ge=0)] | None = None


class LibroLeer(LibroBase):
    model_config = ConfigDict(from_attributes=True)
    id: int


class SocioCrear(BaseModel):
    nombre: Annotated[str, Field(min_length=2, max_length=100)]
    email: EmailStr


if __name__ == "__main__":
    libro = LibroCrear.model_validate({"titulo": "  Ficciones ", "anio": 1944, "genero": "cuentos"})
    print("Válido:", libro.model_dump())

    try:
        LibroCrear.model_validate({"titulo": "", "anio": 3000, "genero": "poesía"})
    except ValidationError as e:
        print(f"\n{e.error_count()} errores:")
        for err in e.errors():
            print(f"  - {err['loc']}: {err['msg']}")

    cambios = LibroActualizar.model_validate({"ejemplares": 5})
    print("\nPATCH, solo lo enviado:", cambios.model_dump(exclude_unset=True))

    try:
        SocioCrear(nombre="Thor", email="no-es-un-correo")
    except ValidationError as e:
        print("\nEmail inválido:", e.errors()[0]["msg"])
