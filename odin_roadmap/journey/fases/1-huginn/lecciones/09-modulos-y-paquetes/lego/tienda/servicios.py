"""Servicios: reglas de negocio puras. No imprimen ni leen archivos."""

import logging

from tienda.modelos import Producto

logger = logging.getLogger(__name__)


def calcular_total(productos: list[Producto], descuento: float = 0.0) -> float:
    subtotal = sum(p.precio * p.cantidad for p in productos)
    logger.debug("Subtotal calculado: %s", subtotal)
    total = round(subtotal * (1 - descuento), 2)
    logger.debug("Total con descuento %s: %s", descuento, total)
    return total
