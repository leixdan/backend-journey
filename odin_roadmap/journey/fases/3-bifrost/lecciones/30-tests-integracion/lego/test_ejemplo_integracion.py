"""Lego 30 — Ejemplos de tests de integración que usan la plantilla de conftest."""

import pytest

pytestmark = pytest.mark.integracion


def test_listar_libros_vacio(cliente):
    assert cliente.get("/libros").json() == []


def test_crear_libro_requiere_auth(cliente):
    r = cliente.post("/libros", json={"titulo": "X", "anio": 2000, "genero": "novela"})
    assert r.status_code == 401


def test_prestar_ultimo_ejemplar(cliente_autenticado, crear_libro, crear_socio):
    libro = crear_libro(ejemplares=1)
    socio = crear_socio()
    primero = cliente_autenticado.post(
        "/prestamos", json={"libro_id": libro.id, "socio_id": socio.id}
    )
    segundo = cliente_autenticado.post(
        "/prestamos", json={"libro_id": libro.id, "socio_id": socio.id}
    )
    assert primero.status_code == 201
    assert segundo.status_code == 409
    assert segundo.json()["error"]["codigo"] == "sin_ejemplares"
