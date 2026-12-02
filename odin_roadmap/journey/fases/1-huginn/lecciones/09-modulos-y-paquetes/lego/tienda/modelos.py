"""Modelos: QUÉ es cada cosa del dominio. Sin lógica de entrada/salida."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Producto:
    nombre: str
    precio: float
    cantidad: int = 1
