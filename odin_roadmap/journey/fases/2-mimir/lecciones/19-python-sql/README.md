# 19 · Python + SQL con psycopg

> Mímir · Semana 5 · ⏱️ 60 min

## 🎯 Objetivos

- Conectar Python a PostgreSQL con psycopg 3
- Usar consultas **parametrizadas** y entender la inyección SQL
- Manejar transacciones desde Python
- Leer la configuración de conexión desde variables de entorno
- Probar código de base de datos contra una base real de pruebas

## 📖 Teoría

### Conexión

```python
import os
import psycopg
from psycopg.rows import dict_row

DATABASE_URL = os.environ.get("DATABASE_URL", "postgresql:///odin")   # /// = socket local

with psycopg.connect(DATABASE_URL, row_factory=dict_row) as conn:
    filas = conn.execute("SELECT id, titulo FROM libros LIMIT 3").fetchall()
    # [{'id': 1, 'titulo': 'Cien años de soledad'}, ...]
```

Formato de URL: `postgresql://usuario:contraseña@host:5432/base`. **Nunca** escribas
contraseñas en el código: van en variables de entorno.

### Inyección SQL: el error más caro de la historia web

```python
# ❌ NUNCA
conn.execute(f"SELECT * FROM socios WHERE email = '{email}'")
# si email = "x' OR '1'='1" → devuelve TODOS los socios

# ✅ SIEMPRE: parámetros. psycopg envía el valor por separado; jamás se mezcla con el SQL
conn.execute("SELECT * FROM socios WHERE email = %s", (email,))
conn.execute("SELECT * FROM socios WHERE email = %(email)s", {"email": email})
```

Ojo: `(email,)` con coma, porque es una tupla de un elemento.

### Transacciones en psycopg 3

```python
with psycopg.connect(DATABASE_URL) as conn:      # al salir sin error → COMMIT
    with conn.transaction():                     # bloque atómico explícito
        conn.execute("UPDATE ...")
        conn.execute("INSERT ...")
    # si hubo excepción dentro del with → ROLLBACK automático
```

### Patrón repositorio

Concentra **todo** el SQL en un módulo (`repositorio.py`) con funciones que reciben una
conexión y devuelven datos de Python. El resto del código no sabe que existe SQL. Así se
prueba fácil y se cambia fácil.

### Scripts autocontenidos con uv (PEP 723)

```python
# /// script
# requires-python = ">=3.13"
# dependencies = ["psycopg[binary]"]
# ///
```

Con ese encabezado, `uv run script.py` instala las dependencias en un entorno temporal. Ideal
para scripts sueltos de automatización.

## 🧱 Legos

```bash
uv run lego/reportes.py                # consultas parametrizadas y transacción
uv run lego/inyeccion.py               # ve la inyección SQL en vivo (y cómo se evita)
```

## 🏋️ Ejercicio incremental

Arranca el proyecto: `cd proyectos && uv init --package mimir-biblioteca && uv add "psycopg[binary]"`.

- 🟢 **Base**
  1. `db.py`: función `conectar()` que lee `DATABASE_URL`.
  2. `repositorio.py`: `buscar_libros(conn, texto)`, `prestamos_activos(conn)`,
     `crear_prestamo(conn, libro_id, socio_id, dias=14) -> int`.
  3. `crear_prestamo` dentro de una transacción: bloquea el libro (`FOR UPDATE`), cuenta
     préstamos activos y lanza `SinEjemplaresError` si no hay disponibles.
  4. Tests contra una base `mimir_test`: una fixture que carga el esquema y la semilla
     antes de cada test.
- 🟡 **Reto** — `devolver(conn, prestamo_id)` que genere la multa si se devuelve tarde, en
  la misma transacción.
- 🔴 **Extra** — Usa un `ConnectionPool` (`psycopg_pool`) y explica en tu DEVLOG para qué sirve.

## ✅ Checklist "lo domino"

- [ ] Conecto con psycopg usando `DATABASE_URL`
- [ ] Explico la inyección SQL y siempre uso parámetros
- [ ] Manejo transacciones con `conn.transaction()`
- [ ] Separo el SQL en un repositorio y lo pruebo contra una base real

## 🔗 Para profundizar

- [psycopg 3: uso básico](https://www.psycopg.org/psycopg3/docs/basic/usage.html)
- [OWASP: SQL Injection](https://owasp.org/www-community/attacks/SQL_Injection)
