"""Lego 39 — /health que verifica dependencias. Intégralo en bifrost/api/health.py."""

import logging
from typing import Annotated

from fastapi import APIRouter, Depends, Response, status
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from bifrost.db import get_session  # ← ajusta a tu proyecto

logger = logging.getLogger(__name__)
router = APIRouter(tags=["salud"])


@router.get("/health")
def health(response: Response, session: Annotated[Session, Depends(get_session)]) -> dict[str, str]:
    """Liveness + verificación de la base. 200 si todo está bien, 503 si algo falla."""
    estado = {"status": "ok", "db": "ok"}
    try:
        session.execute(text("SELECT 1"))
    except SQLAlchemyError:
        logger.exception("Health check: la base de datos no responde")
        estado = {"status": "degradado", "db": "error"}
        response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
    return estado
