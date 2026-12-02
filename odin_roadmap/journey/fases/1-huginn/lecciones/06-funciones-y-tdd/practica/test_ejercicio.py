"""Especificación TDD del ejercicio 06.

Descomenta UN test a la vez: rojo -> verde -> refactor -> commit.
"""

from ejercicio import validar_contrasena


def test_contrasena_valida_no_tiene_errores():
    assert validar_contrasena("Odin-Valhalla-2026") == []


# def test_contrasena_corta():
#     assert "Debe tener al menos 12 caracteres" in validar_contrasena("Ab1!")


# def test_sin_mayuscula():
#     assert "Debe tener una mayúscula" in validar_contrasena("odin-valhalla-2026")


# def test_sin_minuscula():
#     assert "Debe tener una minúscula" in validar_contrasena("ODIN-VALHALLA-2026")


# def test_sin_digito():
#     assert "Debe tener un dígito" in validar_contrasena("Odin-Valhalla-Asgard")


# def test_sin_simbolo():
#     assert "Debe tener un símbolo" in validar_contrasena("OdinValhalla2026")


# def test_varios_errores_a_la_vez():
#     errores = validar_contrasena("odin")
#     assert len(errores) == 4  # corta, sin mayúscula, sin dígito, sin símbolo
