from fastapi.testclient import TestClient

from errores import app

cliente = TestClient(app, raise_server_exceptions=False)


def test_no_encontrado_formato_consistente():
    r = cliente.get("/libros/5")
    assert r.status_code == 404
    assert r.json()["error"]["codigo"] == "no_encontrado"
    assert r.json()["error"]["request_id"] == r.headers["x-request-id"]


def test_subclase_hereda_codigo_http():
    r = cliente.post("/libros/8/prestar")
    assert r.status_code == 409
    assert r.json()["error"]["codigo"] == "sin_ejemplares"


def test_validacion_mismo_formato():
    r = cliente.get("/libros/abc")
    assert r.status_code == 422
    assert r.json()["error"]["detalles"][0]["campo"] == "path.libro_id"


def test_error_inesperado_no_filtra_detalles():
    r = cliente.get("/explota")
    assert r.status_code == 500
    assert "detalle interno" not in r.text


def test_respeta_request_id_del_cliente():
    r = cliente.get("/libros/1", headers={"X-Request-ID": "abc123"})
    assert r.headers["x-request-id"] == "abc123"
