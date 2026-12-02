"""Lego 06 — Funciones puras, guard clauses y docstrings."""


def calcular_iva(subtotal: float, tasa: float = 0.16) -> float:
    """Devuelve el IVA de un subtotal redondeado a 2 decimales.

    Raises:
        ValueError: si el subtotal o la tasa son negativos.
    """
    if subtotal < 0:
        raise ValueError("El subtotal no puede ser negativo")
    if tasa < 0:
        raise ValueError("La tasa no puede ser negativa")
    return round(subtotal * tasa, 2)


def aplicar_descuento(precio: float, porcentaje: float) -> float:
    """Aplica un descuento porcentual (0–100) y devuelve el precio final."""
    if not 0 <= porcentaje <= 100:
        raise ValueError("El porcentaje debe estar entre 0 y 100")
    return round(precio * (1 - porcentaje / 100), 2)


def promedio(*numeros: float) -> float:
    """Promedio de N números. Lanza ValueError si no se pasa ninguno."""
    if not numeros:
        raise ValueError("Se necesita al menos un número")
    return sum(numeros) / len(numeros)


def agregar_etiqueta(etiqueta: str, etiquetas: list[str] | None = None) -> list[str]:
    """Ejemplo del patrón correcto para valores por defecto mutables."""
    resultado = list(etiquetas) if etiquetas is not None else []
    resultado.append(etiqueta)
    return resultado
