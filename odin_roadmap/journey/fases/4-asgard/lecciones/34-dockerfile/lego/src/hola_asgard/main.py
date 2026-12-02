"""API mínima para el lego de Dockerfile."""

import os
import socket

from fastapi import FastAPI

app = FastAPI(title="Hola Asgard")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def raiz() -> dict[str, str]:
    return {
        "mensaje": "Saludos desde un contenedor",
        "host": socket.gethostname(),  # el id del contenedor
        "usuario": os.environ.get("USER", str(os.getuid())),
    }
