from hola_odin import saludar


def test_saludo_incluye_nombre_capitalizado():
    assert saludar("daniel") == "Hola, Daniel. Bienvenido a Midgard."


def test_saludo_con_nombre_vacio_usa_viajero():
    assert saludar("   ") == "Hola, Viajero. Bienvenido a Midgard."


def test_saludo_en_otro_reino():
    assert "Asgard" in saludar("thor", reino="Asgard")
