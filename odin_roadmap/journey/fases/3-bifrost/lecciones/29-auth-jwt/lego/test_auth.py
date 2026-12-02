from fastapi.testclient import TestClient

from auth import app, crear_token

cliente = TestClient(app)


def login(username: str = "ana", password: str = "valhalla-2026"):
    return cliente.post("/auth/token", data={"username": username, "password": password})


def test_login_correcto_devuelve_token():
    r = login()
    assert r.status_code == 200
    assert r.json()["token_type"] == "bearer"


def test_login_incorrecto_mismo_mensaje():
    assert login(password="mal").json() == login(username="nadie").json()
    assert login(password="mal").status_code == 401


def test_endpoint_protegido_sin_token_401():
    assert cliente.get("/yo").status_code == 401


def test_endpoint_protegido_con_token():
    token = login().json()["access_token"]
    r = cliente.get("/yo", headers={"Authorization": f"Bearer {token}"})
    assert r.json() == {"username": "ana", "rol": "bibliotecario"}


def test_token_expirado_401():
    token = crear_token("ana", minutos=-1)
    assert cliente.get("/yo", headers={"Authorization": f"Bearer {token}"}).status_code == 401


def test_token_alterado_401():
    token = login().json()["access_token"]
    alterado = token[:-2] + ("AA" if token[-2:] != "AA" else "BB")
    assert cliente.get("/yo", headers={"Authorization": f"Bearer {alterado}"}).status_code == 401


def test_sin_permiso_403():
    token = login().json()["access_token"]
    r = cliente.delete("/libros/1", headers={"Authorization": f"Bearer {token}"})
    assert r.status_code == 403
