"""Lego 04: saludo con type hints, función pura y punto de entrada."""

import sys


def saludar(nombre: str, reino: str = "Midgard") -> str:
    """Devuelve un saludo. Es una función pura: misma entrada, misma salida."""
    nombre_limpio = nombre.strip().title() or "Viajero"
    return f"Hola, {nombre_limpio}. Bienvenido a {reino}."


def main() -> None:
    """Punto de entrada: lee argumentos de la terminal e imprime el saludo."""
    nombre = sys.argv[1] if len(sys.argv) > 1 else ""
    print(saludar(nombre))
