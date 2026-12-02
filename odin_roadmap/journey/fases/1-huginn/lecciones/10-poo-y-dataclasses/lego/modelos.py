"""Lego 10 — Dataclass inmutable con validación, Enum y Decimal."""

from dataclasses import dataclass, field
from datetime import date
from decimal import Decimal
from enum import StrEnum
from typing import Any

CENTAVOS = Decimal("0.01")


class Categoria(StrEnum):
    COMIDA = "comida"
    TRANSPORTE = "transporte"
    SERVICIOS = "servicios"


@dataclass(frozen=True)
class Gasto:
    monto: Decimal
    categoria: Categoria
    descripcion: str = ""
    fecha: date = field(default_factory=date.today)

    def __post_init__(self) -> None:
        if self.monto <= 0:
            raise ValueError(f"El monto debe ser positivo, recibí {self.monto}")
        # En una dataclass frozen no se puede asignar normal; este es el truco aceptado:
        object.__setattr__(self, "monto", self.monto.quantize(CENTAVOS))

    @property
    def es_grande(self) -> bool:
        return self.monto > Decimal("1000")

    def a_dict(self) -> dict[str, Any]:
        return {
            "monto": str(self.monto),
            "categoria": self.categoria.value,
            "descripcion": self.descripcion,
            "fecha": self.fecha.isoformat(),
        }

    @classmethod
    def desde_dict(cls, datos: dict[str, Any]) -> "Gasto":
        return cls(
            monto=Decimal(datos["monto"]),
            categoria=Categoria(datos["categoria"]),
            descripcion=datos.get("descripcion", ""),
            fecha=date.fromisoformat(datos["fecha"]),
        )


@dataclass
class Presupuesto:
    limite: Decimal
    gastos: list[Gasto] = field(default_factory=list)

    def agregar(self, gasto: Gasto) -> None:
        self.gastos.append(gasto)

    @property
    def disponible(self) -> Decimal:
        return self.limite - sum((g.monto for g in self.gastos), start=Decimal("0"))


if __name__ == "__main__":
    print("float:", 0.1 + 0.2, "| Decimal:", Decimal("0.1") + Decimal("0.2"))
    tacos = Gasto(Decimal("250.5"), Categoria.COMIDA, "Tacos")
    print(tacos)
    print("Serializado:", tacos.a_dict())
    print("Ida y vuelta igual:", Gasto.desde_dict(tacos.a_dict()) == tacos)

    p = Presupuesto(limite=Decimal("1000"))
    p.agregar(tacos)
    print("Disponible:", p.disponible)

    try:
        Gasto(Decimal("-5"), Categoria.COMIDA)
    except ValueError as e:
        print("Rechazado:", e)
