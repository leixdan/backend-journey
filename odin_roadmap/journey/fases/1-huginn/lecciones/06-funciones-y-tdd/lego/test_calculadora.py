import pytest

from calculadora import agregar_etiqueta, aplicar_descuento, calcular_iva, promedio


@pytest.mark.parametrize(
    ("subtotal", "esperado"),
    [(100, 16.0), (0, 0.0), (99.99, 16.0)],
)
def test_calcular_iva_con_tasa_por_defecto(subtotal, esperado):
    assert calcular_iva(subtotal) == esperado


def test_calcular_iva_con_tasa_frontera():
    assert calcular_iva(100, tasa=0.08) == 8.0


def test_calcular_iva_subtotal_negativo_lanza_error():
    with pytest.raises(ValueError, match="negativo"):
        calcular_iva(-1)


def test_aplicar_descuento():
    # Arrange
    precio, porcentaje = 200.0, 25
    # Act
    final = aplicar_descuento(precio, porcentaje)
    # Assert
    assert final == 150.0


@pytest.mark.parametrize("porcentaje", [-1, 101])
def test_aplicar_descuento_fuera_de_rango(porcentaje):
    with pytest.raises(ValueError):
        aplicar_descuento(100, porcentaje)


def test_promedio():
    assert promedio(1, 2, 3) == 2


def test_promedio_sin_numeros():
    with pytest.raises(ValueError):
        promedio()


def test_agregar_etiqueta_no_comparte_estado():
    primera = agregar_etiqueta("a")
    segunda = agregar_etiqueta("b")
    assert primera == ["a"]
    assert segunda == ["b"]
