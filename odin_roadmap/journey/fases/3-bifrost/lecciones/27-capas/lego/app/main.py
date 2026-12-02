"""Punto de entrada: arma la app y traduce errores de dominio a HTTP."""

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse

from app import modelos  # noqa: F401  (registra las tablas)
from app.api import router
from app.db import Base, engine
from app.servicios import LibroNoEncontradoError, TituloDuplicadoError


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncIterator[None]:
    # SOLO para el lego. En tu proyecto real el esquema lo crea Alembic.
    Base.metadata.create_all(engine)
    yield


app = FastAPI(title="Lego 27 · Capas", lifespan=lifespan)
app.include_router(router)


@app.exception_handler(LibroNoEncontradoError)
def no_encontrado(_: Request, exc: LibroNoEncontradoError) -> JSONResponse:
    return JSONResponse(status_code=status.HTTP_404_NOT_FOUND, content={"detail": str(exc)})


@app.exception_handler(TituloDuplicadoError)
def duplicado(_: Request, exc: TituloDuplicadoError) -> JSONResponse:
    return JSONResponse(status_code=status.HTTP_409_CONFLICT, content={"detail": str(exc)})
