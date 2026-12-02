import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app import servicios
from app.esquemas import LibroCrear

FICCIONES = {"titulo": "Ficciones", "anio": 1944, "ejemplares": 2}


# --- Tests de servicio (sin HTTP) ---------------------------------------------
def test_servicio_crear_y_obtener(session: Session):
    libro = servicios.crear_libro(session, LibroCrear(**FICCIONES))
    assert servicios.obtener_libro(session, libro.id).titulo == "Ficciones"


def test_servicio_titulo_duplicado(session: Session):
    servicios.crear_libro(session, LibroCrear(**FICCIONES))
    with pytest.raises(servicios.TituloDuplicadoError):
        servicios.crear_libro(session, LibroCrear(**FICCIONES))


# --- Tests de API (de punta a punta) -----------------------------------------
def test_api_crear_201(cliente: TestClient):
    r = cliente.post("/libros", json=FICCIONES)
    assert r.status_code == 201
    assert r.json()["id"] == 1


def test_api_duplicado_409(cliente: TestClient):
    cliente.post("/libros", json=FICCIONES)
    assert cliente.post("/libros", json=FICCIONES).status_code == 409


def test_api_no_encontrado_404(cliente: TestClient):
    r = cliente.get("/libros/42")
    assert r.status_code == 404
    assert r.json() == {"detail": "Libro 42 no encontrado"}


def test_api_patch_y_delete(cliente: TestClient):
    libro_id = cliente.post("/libros", json=FICCIONES).json()["id"]
    assert cliente.patch(f"/libros/{libro_id}", json={"ejemplares": 5}).json()["ejemplares"] == 5
    assert cliente.delete(f"/libros/{libro_id}").status_code == 204
    assert cliente.get(f"/libros/{libro_id}").status_code == 404


def test_api_paginacion(cliente: TestClient):
    for i in range(5):
        cliente.post("/libros", json={"titulo": f"Libro {i}", "anio": 2000})
    pagina = cliente.get("/libros?limit=2&offset=2").json()
    assert [lib["titulo"] for lib in pagina] == ["Libro 2", "Libro 3"]
