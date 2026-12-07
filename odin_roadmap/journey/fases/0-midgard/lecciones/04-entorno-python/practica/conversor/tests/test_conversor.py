from conversor import celsius_a_fahrenheit, fahrenheit_a_celsius


def test_cero_celsius_a_fahrenheit():
    assert celsius_a_fahrenheit(0) == 32.0


def test_menos_cuarenta_iguales():
    assert celsius_a_fahrenheit(-40) == -40.0
    assert fahrenheit_a_celsius(-40) == -40.0


def test_agua_hirviendo():
    assert celsius_a_fahrenheit(100) == 212.0


def test_punto_congelacion_fahrenheit():
    assert fahrenheit_a_celsius(32) == 0.0