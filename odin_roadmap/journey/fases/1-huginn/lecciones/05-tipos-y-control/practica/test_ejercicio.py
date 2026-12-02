"""Especificación del ejercicio 05. Crea ejercicio.py para que todo pase."""

import pytest

from ejercicio import clasificar, contar_vocales, formatear_monto


@pytest.mark.parametrize(
    ("n", "esperado"),
    [(15, "Odin"), (30, "Odin"), (9, "Huginn"), (10, "Muninn"), (7, "7"), (1, "1")],
)
def test_clasificar(n, esperado):
    assert clasificar(n) == esperado


@pytest.mark.parametrize(
    ("monto", "esperado"),
    [(1234.5, "$1,234.50"), (0, "$0.00"), (1_000_000, "$1,000,000.00"), (9.999, "$10.00")],
)
def test_formatear_monto(monto, esperado):
    assert formatear_monto(monto) == esperado


def test_contar_vocales_basico():
    assert contar_vocales("Odin") == 2


def test_contar_vocales_mayusculas_y_acentos():
    assert contar_vocales("MÍMIR está aquí") == 7


def test_contar_vocales_vacio():
    assert contar_vocales("") == 0
