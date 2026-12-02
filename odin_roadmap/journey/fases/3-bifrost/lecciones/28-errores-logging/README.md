# 28 · Errores y logging

> Bifröst · Semana 7 · ⏱️ 60 min

## 🎯 Objetivos

- Diseñar una jerarquía de errores de dominio con un solo manejador
- Responder errores con un formato consistente
- Configurar logging para una API (niveles, formato, sin datos sensibles)
- Agregar un *request id* a cada petición con un middleware

## 📖 Teoría

### Jerarquía de errores con código HTTP asociado

```python
class ErrorDeDominio(Exception):
    status_code = 400
    codigo = "error"

class NoEncontrado(ErrorDeDominio):
    status_code = 404
    codigo = "no_encontrado"

class Conflicto(ErrorDeDominio):
    status_code = 409
    codigo = "conflicto"

@app.exception_handler(ErrorDeDominio)        # UN handler cubre a todas las subclases
def manejar(request, exc): ...
```

Ahora un nuevo error (`SinEjemplaresError(Conflicto)`) ya sabe qué código devolver.

### Formato de error consistente

Que el cliente pueda programar contra tus errores:

```json
{"error": {"codigo": "sin_ejemplares", "mensaje": "El libro 8 no tiene ejemplares", "request_id": "3f2a…"}}
```

Nunca devuelvas trazas (*tracebacks*) ni detalles internos al cliente: van al log.

### Logging en una API

```python
logger.info("Préstamo creado", extra={"prestamo_id": 16, "socio_id": 3})
logger.exception("Error inesperado")      # dentro de un except: incluye el traceback
```

- `DEBUG` en desarrollo, `INFO` en producción.
- **Nunca** registres contraseñas, tokens o datos personales completos.
- Cada línea de log debe responder: ¿cuándo?, ¿qué tan grave?, ¿dónde?, ¿qué pasó?, ¿en qué petición?

### Middleware: el request id

Un *middleware* envuelve cada petición. Lo usamos para generar un id único, ponerlo en
los logs y devolverlo en el header `X-Request-ID`. Cuando un usuario reporta un error, con
ese id encuentras su petición exacta en los logs.

## 🧱 Legos

```bash
cd lego
uv run --with "fastapi[standard]" --with pytest pytest -v
uv run --with "fastapi[standard]" fastapi dev errores.py
curl -si localhost:8000/libros/8/prestar -X POST      # mira el X-Request-ID y el log
```

## 🏋️ Ejercicio incremental — Hito 2 (cierre)

- 🟢 **Base**
  1. Jerarquía `ErrorDeDominio` en `bifrost/servicios/errores.py` y un único handler.
  2. Formato de error consistente, incluyendo los 422 de validación
     (`RequestValidationError`).
  3. Middleware de request id + logging configurado en `main.py`.
  4. Handler genérico para `Exception`: responde 500 sin detalles y registra el traceback.
- 🟡 **Reto** — Logs en formato JSON (una línea = un objeto JSON) para producción.
- 🔴 **Extra** — Registra la duración de cada petición en milisegundos.

Cierra el hito: PR + tag `bifrost-hito-2`.

## ✅ Checklist "lo domino"

- [ ] Diseño errores de dominio con jerarquía y un handler único
- [ ] Mis errores tienen formato consistente y no filtran detalles internos
- [ ] Configuro logging con niveles y sin datos sensibles
- [ ] Escribo un middleware y uso un request id

## 🔗 Para profundizar

- [FastAPI: Handling Errors](https://fastapi.tiangolo.com/es/tutorial/handling-errors/)
- [RFC 9457: Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457)
