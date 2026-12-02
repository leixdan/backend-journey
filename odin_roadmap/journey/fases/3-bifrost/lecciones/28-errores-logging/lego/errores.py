"""Lego 28 — Errores de dominio, formato consistente, logging y request id."""

import logging
import uuid
from collections.abc import Awaitable, Callable
from contextvars import ContextVar

from fastapi import FastAPI, Request, Response
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

# --- Request id disponible en cualquier parte del código ---------------------
request_id_actual: ContextVar[str] = ContextVar("request_id", default="-")


class FiltroRequestId(logging.Filter):
    def filter(self, record: logging.LogRecord) -> bool:
        record.request_id = request_id_actual.get()
        return True


manejador = logging.StreamHandler()
manejador.addFilter(FiltroRequestId())
manejador.setFormatter(
    logging.Formatter("%(asctime)s %(levelname)-7s [%(request_id)s] %(name)s: %(message)s")
)
logging.basicConfig(level=logging.INFO, handlers=[manejador], force=True)
logger = logging.getLogger("biblioteca")


# --- Errores de dominio --------------------------------------------------------
class ErrorDeDominio(Exception):
    status_code = 400
    codigo = "error"


class NoEncontrado(ErrorDeDominio):
    status_code = 404
    codigo = "no_encontrado"


class Conflicto(ErrorDeDominio):
    status_code = 409
    codigo = "conflicto"


class SinEjemplaresError(Conflicto):
    codigo = "sin_ejemplares"


def cuerpo_error(codigo: str, mensaje: str, detalles: object = None) -> dict[str, object]:
    error: dict[str, object] = {
        "codigo": codigo,
        "mensaje": mensaje,
        "request_id": request_id_actual.get(),
    }
    if detalles is not None:
        error["detalles"] = detalles
    return {"error": error}


app = FastAPI(title="Lego 28 · Errores")


@app.middleware("http")
async def agregar_request_id(
    request: Request, call_next: Callable[[Request], Awaitable[Response]]
) -> Response:
    rid = request.headers.get("X-Request-ID") or uuid.uuid4().hex[:12]
    request_id_actual.set(rid)
    logger.info("→ %s %s", request.method, request.url.path)
    response = await call_next(request)
    response.headers["X-Request-ID"] = rid
    logger.info("← %s", response.status_code)
    return response


@app.exception_handler(ErrorDeDominio)
def manejar_dominio(_: Request, exc: ErrorDeDominio) -> JSONResponse:
    logger.warning("Error de dominio: %s", exc)
    return JSONResponse(status_code=exc.status_code, content=cuerpo_error(exc.codigo, str(exc)))


@app.exception_handler(RequestValidationError)
def manejar_validacion(_: Request, exc: RequestValidationError) -> JSONResponse:
    detalles = [{"campo": ".".join(map(str, e["loc"])), "mensaje": e["msg"]} for e in exc.errors()]
    return JSONResponse(
        status_code=422, content=cuerpo_error("validacion", "Datos inválidos", detalles)
    )


@app.exception_handler(Exception)
def manejar_inesperado(_: Request, exc: Exception) -> JSONResponse:
    logger.exception("Error inesperado")  # traceback completo SOLO en el log
    return JSONResponse(
        status_code=500, content=cuerpo_error("interno", "Ocurrió un error inesperado")
    )


# --- Endpoints de demostración ----------------------------------------------------
@app.get("/libros/{libro_id}")
def obtener(libro_id: int) -> dict[str, int]:
    if libro_id != 1:
        raise NoEncontrado(f"Libro {libro_id} no encontrado")
    return {"id": 1}


@app.post("/libros/{libro_id}/prestar")
def prestar(libro_id: int) -> dict[str, str]:
    raise SinEjemplaresError(f"El libro {libro_id} no tiene ejemplares disponibles")


@app.get("/explota")
def explota() -> None:
    raise RuntimeError("detalle interno que el cliente NO debe ver")
