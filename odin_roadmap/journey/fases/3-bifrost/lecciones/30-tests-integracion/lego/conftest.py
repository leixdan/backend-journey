"""Lego 30 — Plantilla de conftest.py para tests de integración con PostgreSQL.

Cópiala a bifrost-api/tests/conftest.py y ajusta los imports a tu proyecto.
Requiere: createdb bifrost_test
"""

import os
from collections.abc import Iterator
from typing import Any
from uuid import uuid4

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import Engine, create_engine
from sqlalchemy.orm import Session

from bifrost.db import Base, get_session  # ← ajusta a tu proyecto
from bifrost.main import app
from bifrost.modelos import Libro, Socio, Usuario
from bifrost.seguridad import crear_token, hashear

TEST_DATABASE_URL = os.environ.get("TEST_DATABASE_URL", "postgresql+psycopg:///bifrost_test")


@pytest.fixture(scope="session")
def engine() -> Iterator[Engine]:
    """Crea el esquema UNA vez por corrida de tests."""
    engine = create_engine(TEST_DATABASE_URL)
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    yield engine
    Base.metadata.drop_all(engine)
    engine.dispose()


@pytest.fixture
def session(engine: Engine) -> Iterator[Session]:
    """Cada test corre dentro de una transacción que se revierte al final.

    Los session.commit() del código se convierten en SAVEPOINTs: la base queda limpia.
    """
    conexion = engine.connect()
    transaccion = conexion.begin()
    sesion = Session(bind=conexion, join_transaction_mode="create_savepoint")
    yield sesion
    sesion.close()
    transaccion.rollback()
    conexion.close()


@pytest.fixture
def cliente(session: Session) -> Iterator[TestClient]:
    app.dependency_overrides[get_session] = lambda: session
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()


@pytest.fixture
def usuario(session: Session) -> Usuario:
    u = Usuario(username="ana", password_hash=hashear("valhalla-2026"), rol="bibliotecario")
    session.add(u)
    session.flush()
    return u


@pytest.fixture
def cliente_autenticado(cliente: TestClient, usuario: Usuario) -> TestClient:
    cliente.headers["Authorization"] = f"Bearer {crear_token(usuario.username)}"
    return cliente


# --- Factories -----------------------------------------------------------------
@pytest.fixture
def crear_libro(session: Session):  # type: ignore[no-untyped-def]
    def _crear(**cambios: Any) -> Libro:
        datos: dict[str, Any] = {
            "titulo": f"Libro {uuid4().hex[:6]}",
            "anio": 2000,
            "genero": "novela",
            "ejemplares": 1,
        } | cambios
        libro = Libro(**datos)
        session.add(libro)
        session.flush()
        return libro

    return _crear


@pytest.fixture
def crear_socio(session: Session):  # type: ignore[no-untyped-def]
    def _crear(**cambios: Any) -> Socio:
        sufijo = uuid4().hex[:6]
        datos: dict[str, Any] = {
            "nombre": f"Socio {sufijo}",
            "email": f"socio-{sufijo}@ejemplo.mx",
        } | cambios
        socio = Socio(**datos)
        session.add(socio)
        session.flush()
        return socio

    return _crear
