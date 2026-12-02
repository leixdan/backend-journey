"""CLI: traduce la terminal a llamadas de servicio. Es la ÚNICA capa que imprime."""

import argparse
import logging

from tienda.modelos import Producto
from tienda.servicios import calcular_total


def main() -> None:
    parser = argparse.ArgumentParser(prog="tienda")
    parser.add_argument("-v", "--verbose", action="store_true", help="Logs de depuración")
    args = parser.parse_args()

    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.WARNING,
        format="%(levelname)s %(name)s: %(message)s",
    )

    carrito = [Producto("café", 45.0, 2), Producto("pan", 12.5, 4)]
    print(f"Total a pagar: ${calcular_total(carrito, descuento=0.1):,.2f}")


if __name__ == "__main__":
    main()
