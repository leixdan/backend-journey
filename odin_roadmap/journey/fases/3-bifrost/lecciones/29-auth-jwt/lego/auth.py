"""Lego 29 — Login con OAuth2 password flow, Argon2 y JWT."""

import os
from datetime import UTC, datetime, timedelta
from typing import Annotated

import jwt
from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from pwdlib import PasswordHash
from pydantic import BaseModel

# En un proyecto real: viene de la configuración (lección 31). NUNCA en el código.
SECRET_KEY = os.environ.get("SECRET_KEY", "solo-para-el-lego-cambiame-por-openssl-rand-hex-32")
ALGORITMO = "HS256"
MINUTOS_TOKEN = 30

hasher = PasswordHash.recommended()
oauth2 = OAuth2PasswordBearer(tokenUrl="/auth/token")


class Usuario(BaseModel):
    username: str
    rol: str


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


# "Base de datos" de usuarios: se guarda el HASH, jamás la contraseña
USUARIOS = {
    "ana": {"rol": "bibliotecario", "password_hash": hasher.hash("valhalla-2026")},
}


def crear_token(username: str, minutos: int = MINUTOS_TOKEN) -> str:
    ahora = datetime.now(UTC)
    payload = {"sub": username, "iat": ahora, "exp": ahora + timedelta(minutes=minutos)}
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITMO)


CREDENCIALES_INVALIDAS = HTTPException(
    status_code=status.HTTP_401_UNAUTHORIZED,
    detail="Credenciales inválidas",
    headers={"WWW-Authenticate": "Bearer"},
)


def usuario_actual(token: Annotated[str, Depends(oauth2)]) -> Usuario:
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITMO])  # verifica firma y exp
    except jwt.InvalidTokenError as error:
        raise CREDENCIALES_INVALIDAS from error
    datos = USUARIOS.get(payload.get("sub", ""))
    if datos is None:
        raise CREDENCIALES_INVALIDAS
    return Usuario(username=payload["sub"], rol=datos["rol"])


UsuarioDep = Annotated[Usuario, Depends(usuario_actual)]
app = FastAPI(title="Lego 29 · Auth")


@app.post("/auth/token")
def login(form: Annotated[OAuth2PasswordRequestForm, Depends()]) -> Token:
    datos = USUARIOS.get(form.username)
    # Mismo error si el usuario no existe o la contraseña falla: no damos pistas
    if datos is None or not hasher.verify(form.password, datos["password_hash"]):
        raise CREDENCIALES_INVALIDAS
    return Token(access_token=crear_token(form.username))


@app.get("/publico")
def publico() -> dict[str, str]:
    return {"mensaje": "Cualquiera puede ver esto"}


@app.get("/yo")
def yo(usuario: UsuarioDep) -> Usuario:
    return usuario


@app.delete("/libros/{libro_id}", status_code=204)
def borrar_libro(libro_id: int, usuario: UsuarioDep) -> None:
    if usuario.rol != "admin":
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Solo un admin puede borrar libros")
