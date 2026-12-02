# 21 · HTTP y REST

> Bifröst · Semana 6 · ⏱️ 60 min

## 🎯 Objetivos

- Entender la anatomía de una petición y una respuesta HTTP
- Usar correctamente los métodos y los códigos de estado
- Diseñar recursos y rutas REST
- Hacer peticiones desde la terminal con `curl`

## 📖 Teoría

### Una petición y su respuesta

```http
POST /libros HTTP/1.1                  ← método + ruta + versión
Host: api.biblioteca.mx                ← headers
Content-Type: application/json
Authorization: Bearer eyJhbGciOi...

{"titulo": "Pedro Páramo", "anio": 1955}   ← cuerpo (body)
```

```http
HTTP/1.1 201 Created                   ← código de estado
Content-Type: application/json
Location: /libros/14

{"id": 14, "titulo": "Pedro Páramo", "anio": 1955}
```

HTTP no guarda estado entre peticiones: cada una lleva todo lo necesario (por ejemplo, el token).

### Métodos

| Método | Uso | Seguro* | Idempotente** |
|---|---|---|---|
| `GET` | Leer | ✅ | ✅ |
| `POST` | Crear / acciones | ❌ | ❌ |
| `PUT` | Reemplazar completo | ❌ | ✅ |
| `PATCH` | Modificar parcial | ❌ | ❌ (en general) |
| `DELETE` | Borrar | ❌ | ✅ |

\* No modifica nada. \*\* Repetirlo N veces deja el mismo estado que hacerlo una vez.

### Códigos de estado que usarás

| Código | Cuándo |
|---|---|
| `200 OK` | Lectura o actualización exitosa |
| `201 Created` | Creaste algo (con header `Location`) |
| `204 No Content` | Éxito sin cuerpo (típico de DELETE) |
| `400 Bad Request` | Petición mal formada |
| `401 Unauthorized` | No sé quién eres (falta el token o es inválido) |
| `403 Forbidden` | Sé quién eres, pero no puedes hacer esto |
| `404 Not Found` | El recurso no existe |
| `409 Conflict` | Choca con el estado actual (duplicado, sin ejemplares) |
| `422 Unprocessable Content` | Los datos no pasan la validación |
| `500 Internal Server Error` | Bug tuyo. Nunca a propósito |

### Diseño REST

- Las rutas son **sustantivos en plural**; el verbo lo pone el método:
  `GET /libros`, `POST /libros`, `GET /libros/14`, `PATCH /libros/14`.
- Relaciones anidadas solo un nivel: `GET /socios/3/prestamos`.
- Filtros, orden y paginación con *query params*: `GET /libros?genero=novela&limit=20&offset=40`.
- Acciones que no son CRUD → un sub-recurso: `POST /prestamos/7/devolucion`.
- ❌ `/obtenerLibros`, `/libros/borrar/14`, `/libro`.

### curl

```bash
curl -s https://httpbin.org/get | jq                          # GET + JSON bonito
curl -i https://httpbin.org/status/404                        # -i: ver headers y código
curl -s -X POST https://httpbin.org/post \
     -H "Content-Type: application/json" \
     -d '{"titulo": "Ficciones"}' | jq .json
curl -s -o /dev/null -w "%{http_code}\n" https://httpbin.org/get   # solo el código
```

## 🧱 Legos

```bash
bash lego/recetas-curl.sh
```

## 🏋️ Ejercicio incremental

- 🟢 **Base**
  1. Corre los legos y cambia métodos, headers y cuerpos.
  2. En `practica/diseno-api.md`, diseña la API de la biblioteca: una tabla con método,
     ruta, cuerpo de entrada, respuesta y códigos posibles para libros, socios y préstamos.
     (Compárala después con la de `proyecto.md`, no antes.)
- 🟡 **Reto** — Usa `curl -v` y explica en tu DEVLOG qué pasa en el *handshake* TLS.
- 🔴 **Extra** — Escribe `practica/sondeo.sh`: recibe una lista de URLs y muestra el
  código y el tiempo de respuesta de cada una (`-w "%{http_code} %{time_total}"`).
  Lo reutilizarás en Asgard.

## ✅ Checklist "lo domino"

- [ ] Describo las partes de una petición y una respuesta HTTP
- [ ] Elijo el método y el código de estado correctos sin dudar
- [ ] Diseño rutas REST limpias para un dominio nuevo
- [ ] Uso curl con métodos, headers y cuerpos JSON

## 🔗 Para profundizar

- [MDN: Visión general de HTTP](https://developer.mozilla.org/es/docs/Web/HTTP/Overview)
- [MDN: Códigos de estado](https://developer.mozilla.org/es/docs/Web/HTTP/Status)
