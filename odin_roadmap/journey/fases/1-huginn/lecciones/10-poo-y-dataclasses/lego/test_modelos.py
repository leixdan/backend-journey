import dataclasses
from datetime import date
from decimal import Decimal

import pytest

from modelos import Categoria, Gasto, Presupuesto


def test_gasto_redondea_a_centavos():
    assert Gasto(Decimal("10.456"), Categoria.COMIDA).monto == Decimal("10.46")


@pytest.mark.parametrize("monto", ["0", "-1"])
def test_gasto_rechaza_montos_no_positivos(monto):
    with pytest.raises(ValueError):
        Gasto(Decimal(monto), Categoria.COMIDA)


def test_gasto_es_inmutable():
    gasto = Gasto(Decimal("1"), Categoria.COMIDA)
    with pytest.raises(dataclasses.FrozenInstanceError):
        gasto.monto = Decimal("2")  # type: ignore[misc]


def test_categoria_invalida():
    with pytest.raises(ValueError):
        Categoria("pizza")


def test_ida_y_vuelta_dict():
    gasto = Gasto(Decimal("99.90"), Categoria.SERVICIOS, "Internet", date(2026, 12, 1))
    assert Gasto.desde_dict(gasto.a_dict()) == gasto


def test_presupuesto_disponible():
    p = Presupuesto(Decimal("500"))
    p.agregar(Gasto(Decimal("120.50"), Categoria.COMIDA))
    assert p.disponible == Decimal("379.50")
