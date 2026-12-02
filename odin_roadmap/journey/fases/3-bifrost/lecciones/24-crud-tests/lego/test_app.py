import pytest
from fastapi.testclient import TestClient

from app import app, reiniciar

cliente = TestClient(app)
FICCIONES = {"titulo": "Ficciones", "anio": 1944}


@pytest.fixture(autouse=True)
def almacen_limpio():
    reiniciar()


def crear_libro(datos: dict | None = None) -> dict:
    r = cliente.post("/libros", json=datos or FICCIONES)
    assert r.status_code == 201
    return r.json()


def test_lista_vacia():
    assert cliente.get("/libros").json() == []


def test_crear_devuelve_201_y_location():
    r = cliente.post("/libros", json=FICCIONES)
    assert r.status_code == 201
    assert r.json() == {"id": 1, **FICCIONES}
    assert r.headers["location"] == "/libros/1"


@pytest.mark.parametrize(
    "invalido",
    [{"titulo": "", "anio": 1944}, {"titulo": "X", "anio": 3000}, {"anio": 1944}],
)
def test_crear_invalido_devuelve_422(invalido):
    assert cliente.post("/libros", json=invalido).status_code == 422


def test_obtener_existente():
    libro = crear_libro()
    assert cliente.get(f"/libros/{libro['id']}").json() == libro


def test_obtener_inexistente_devuelve_404():
    assert cliente.get("/libros/999").status_code == 404


def test_patch_cambia_solo_lo_enviado():
    libro = crear_libro()
    r = cliente.patch(f"/libros/{libro['id']}", json={"anio": 1956})
    assert r.status_code == 200
    assert r.json() == {"id": libro["id"], "titulo": "Ficciones", "anio": 1956}


def test_borrar_y_ya_no_existe():
    libro = crear_libro()
    assert cliente.delete(f"/libros/{libro['id']}").status_code == 204
    assert cliente.get(f"/libros/{libro['id']}").status_code == 404


def test_borrar_inexistente_devuelve_404():
    assert cliente.delete("/libros/999").status_code == 404
