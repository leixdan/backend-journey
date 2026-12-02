# 27 · Arquitectura en capas

> Bifröst · Semana 7 · ⏱️ 60 min · 🏗️ Lección clave: la estructura de tu proyecto

## 🎯 Objetivos

- Separar la API en capas: router → servicio → repositorio → modelo
- Inyectar dependencias (sesión de BD) con `Depends`
- Definir errores de dominio independientes de HTTP
- Sustituir dependencias en los tests con `dependency_overrides`

## 📖 Teoría

### Las capas y sus reglas

```text
api/ (routers)     HTTP: valida la entrada (Pydantic), llama al servicio, elige el código de estado
     │                  NO tiene SQL ni reglas de negocio
     ▼
servicios/         Reglas de negocio: "no prestar sin ejemplares", "multa por retraso"
     │                  NO conoce HTTP (nada de HTTPException ni Request)
     ▼
repositorios/      Acceso a datos: consultas SQLAlchemy
     │                  NO tiene reglas de negocio
     ▼
modelos/           Tablas (SQLAlchemy)
```

¿Por qué? Cada capa tiene **una razón para cambiar**. Si mañana agregas una CLI o un
*worker*, reutilizas los servicios tal cual. Si cambias de base de datos, solo tocas los
repositorios. Y cada capa se prueba por separado.

### Inyección de dependencias con Depends

```python
def get_session() -> Iterator[Session]:
    with SessionLocal() as session:
        yield session                          # se cierra al terminar la petición

SesionDep = Annotated[Session, Depends(get_session)]

@router.get("/{libro_id}")
def obtener(libro_id: int, session: SesionDep) -> LibroLeer:
    return servicios.obtener_libro(session, libro_id)
```

### Errores de dominio → HTTP en un solo lugar

```python
# servicios: habla el idioma del negocio
class LibroNoEncontradoError(Exception): ...

# main.py: traduce a HTTP una sola vez
@app.exception_handler(LibroNoEncontradoError)
def _(request: Request, exc: LibroNoEncontradoError) -> JSONResponse:
    return JSONResponse(status_code=404, content={"detail": str(exc)})
```

### Tests: cambia la base sin tocar el código

```python
app.dependency_overrides[get_session] = lambda: session_de_prueba
```

## 🧱 Legos

`lego/` es una **API de referencia completa** (solo libros), con la estructura que debe
tener tu proyecto. Estúdiala archivo por archivo, en el orden de las capas:

```text
lego/
├── app/
│   ├── db.py            ← engine, sesión, get_session
│   ├── modelos.py       ← Libro (SQLAlchemy)
│   ├── esquemas.py      ← LibroCrear / LibroActualizar / LibroLeer
│   ├── repositorio.py   ← consultas
│   ├── servicios.py     ← reglas + errores de dominio
│   ├── api.py           ← router
│   └── main.py          ← app + handlers de errores
├── conftest.py          ← SQLite en memoria + dependency_overrides
└── tests/test_libros.py
```

```bash
cd lego
uv run --with "fastapi[standard]" --with sqlalchemy --with pytest pytest -v
uv run --with "fastapi[standard]" --with sqlalchemy fastapi dev app/main.py
```

## 🏋️ Ejercicio incremental — Hito 2

- 🟢 **Base** — Reestructura `bifrost-api` siguiendo el lego: mueve el CRUD en memoria a
  router + servicio + repositorio sobre PostgreSQL. Los tests del hito 1 deben seguir pasando
  (ahora con `dependency_overrides`).
- 🟡 **Reto** — Implementa `POST /prestamos` con la regla de disponibilidad en el servicio y
  `SELECT ... FOR UPDATE` en el repositorio (`with_for_update()`).
- 🔴 **Extra** — Agrega `make arquitectura`, que con `grep` falle si algún archivo de
  `servicios/` importa `fastapi`.

## ✅ Checklist "lo domino"

- [ ] Explico qué va en cada capa y qué NO
- [ ] Uso `Depends` con `yield` para la sesión de base de datos
- [ ] Defino errores de dominio y los traduzco a HTTP en un solo lugar
- [ ] Sustituyo dependencias en tests con `dependency_overrides`

## 🔗 Para profundizar

- [FastAPI: Dependencias](https://fastapi.tiangolo.com/es/tutorial/dependencies/)
- [FastAPI: SQL Databases](https://fastapi.tiangolo.com/es/tutorial/sql-databases/)
