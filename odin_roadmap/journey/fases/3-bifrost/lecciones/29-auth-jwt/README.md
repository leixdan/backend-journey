# 29 · Autenticación con JWT

> Bifröst · Semana 8 · ⏱️ 60 min · 🔐 Seguridad: aquí no se improvisa

## 🎯 Objetivos

- Guardar contraseñas correctamente (hash con Argon2, nunca en texto plano)
- Entender qué es un JWT, qué contiene y qué NO protege
- Implementar login con OAuth2 *password flow* en FastAPI
- Proteger endpoints con una dependencia `usuario_actual`

## 📖 Teoría

### Contraseñas: hash, no cifrado

- **Cifrar** es reversible (con la llave). **Hashear** no lo es.
- Las contraseñas se **hashean** con algoritmos lentos a propósito y con *salt*:
  **Argon2** (recomendado) o bcrypt. SHA-256 es demasiado rápido: un atacante prueba
  miles de millones por segundo.

```python
from pwdlib import PasswordHash
hasher = PasswordHash.recommended()          # Argon2
h = hasher.hash("mi-contraseña")             # '$argon2id$v=19$m=65536,...'
hasher.verify("mi-contraseña", h)            # True
```

### JWT (JSON Web Token)

```text
eyJhbGciOiJIUzI1NiJ9 . eyJzdWIiOiJhbmEiLCJleHAiOjE3...} . 4Hb9x...
      header                    payload (claims)            firma
```

- El payload va en **Base64, NO cifrado**: cualquiera puede leerlo. **Nunca** pongas
  datos sensibles dentro.
- La **firma** (con tu `SECRET_KEY`) garantiza que nadie lo modificó.
- Claims típicos: `sub` (quién es), `exp` (cuándo expira), `iat` (cuándo se emitió).
- Tokens de vida corta (15–60 min). Si se filtra, el daño expira solo.

### El flujo

```text
1. POST /auth/token  (form: username, password)
2. Servidor: busca el usuario → verifica el hash → firma un JWT
3. Cliente guarda el token y lo envía en cada petición:
   Authorization: Bearer <token>
4. Endpoint protegido: Depends(usuario_actual) → decodifica, verifica firma y exp → usuario
   ✗ token ausente/inválido/expirado → 401 + header WWW-Authenticate: Bearer
```

### En FastAPI

```python
oauth2 = OAuth2PasswordBearer(tokenUrl="/auth/token")

def usuario_actual(token: Annotated[str, Depends(oauth2)]) -> Usuario: ...

UsuarioDep = Annotated[Usuario, Depends(usuario_actual)]

@router.post("/libros")
def crear(datos: LibroCrear, usuario: UsuarioDep): ...     # ¡protegido!
```

El botón **Authorize** de `/docs` funciona automáticamente con este esquema.

### Reglas de seguridad no negociables

1. `SECRET_KEY` larga y aleatoria (`openssl rand -hex 32`), solo en variables de entorno.
2. El mismo mensaje para "usuario no existe" y "contraseña incorrecta" (no des pistas).
3. Solo HTTPS en producción (el token viaja en cada petición).
4. 401 = no autenticado; 403 = autenticado pero sin permiso.

## 🧱 Legos

```bash
cd lego
uv run --with "fastapi[standard]" --with pyjwt --with "pwdlib[argon2]" --with pytest pytest -v
uv run --with "fastapi[standard]" --with pyjwt --with "pwdlib[argon2]" fastapi dev auth.py
# en /docs: Authorize → usuario "ana", contraseña "valhalla-2026"
```

## 🏋️ Ejercicio incremental — Hito 3

En `bifrost-api`: `uv add pyjwt "pwdlib[argon2]"`.

- 🟢 **Base**
  1. Modelo y migración `usuarios` (`username` único, `password_hash`, `activo`).
  2. `seguridad.py`: hash/verify, `crear_token`, `decodificar_token`.
  3. `POST /auth/token` y la dependencia `usuario_actual`.
  4. Protege todos los endpoints que escriben. Tests: sin token → 401, con token → OK,
     token expirado → 401.
  5. Comando para crear el primer usuario: `uv run python -m bifrost.crear_usuario`.
- 🟡 **Reto** — Rol `admin` vs `bibliotecario`; solo un admin puede borrar libros (403).
- 🔴 **Extra** — Lee sobre *refresh tokens* y explica en un ADR si los usarías y por qué.

## ✅ Checklist "lo domino"

- [ ] Explico hash vs cifrado y por qué Argon2/bcrypt
- [ ] Explico las 3 partes de un JWT y por qué no guardar secretos en él
- [ ] Implemento login y una dependencia que protege endpoints
- [ ] Distingo 401 de 403 y pruebo ambos casos

## 🔗 Para profundizar

- [FastAPI: OAuth2 con JWT](https://fastapi.tiangolo.com/es/tutorial/security/oauth2-jwt/)
- [OWASP Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)
- [jwt.io](https://jwt.io/) — pega un token y mira su contenido
