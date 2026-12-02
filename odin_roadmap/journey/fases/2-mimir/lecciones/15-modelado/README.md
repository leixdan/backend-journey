# 15 · Modelado y DDL

> Mímir · Semana 4 · ⏱️ 60 min

## 🎯 Objetivos

- Elegir tipos de datos correctos en PostgreSQL
- Proteger los datos con restricciones (`PRIMARY KEY`, `FOREIGN KEY`, `UNIQUE`, `CHECK`, `NOT NULL`)
- Modelar relaciones 1:N y N:M
- Normalizar hasta 3FN y reconocer cuándo romper la regla
- Modificar datos (`INSERT`, `UPDATE`, `DELETE` con `RETURNING`) y esquemas (`ALTER TABLE`)

## 📖 Teoría

### Tipos que usarás el 95 % del tiempo

| Necesitas | Usa | Evita |
|---|---|---|
| Identificador | `integer GENERATED ALWAYS AS IDENTITY` | `serial` (legado) |
| Texto | `text` (+ `CHECK` de longitud si hace falta) | `varchar(n)` arbitrario |
| Dinero | `numeric(12, 2)` | `float`, `money` |
| Fecha / instante | `date` / `timestamptz` | `timestamp` sin zona |
| Sí/No | `boolean` | `char(1)` |
| Datos semiestructurados | `jsonb` (con moderación) | Meter todo en JSON |

### Restricciones = reglas de negocio que la base garantiza

```sql
CREATE TABLE multas (
    id           integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    prestamo_id  integer NOT NULL UNIQUE REFERENCES prestamos (id) ON DELETE CASCADE,
    monto        numeric(10, 2) NOT NULL CHECK (monto > 0),
    pagada       boolean NOT NULL DEFAULT false,
    creada_en    timestamptz NOT NULL DEFAULT now()
);
```

Aunque tu app tenga bugs, la base **no** dejará entrar un monto negativo ni una multa
huérfana. Valida en la app (para dar buenos mensajes) **y** en la base (como red de seguridad).

`ON DELETE` en las llaves foráneas: `RESTRICT` (no deja borrar el padre), `CASCADE`
(borra también los hijos), `SET NULL`. Elige de forma consciente.

### Relaciones

- **1:N** → la FK va en el lado "muchos": `prestamos.socio_id → socios.id`.
- **N:M** → tabla intermedia con PK compuesta: `libro_autor (libro_id, autor_id)`.
- **1:1** → FK con `UNIQUE` (como `multas.prestamo_id`).

### Normalización (versión práctica)

- **1FN:** un valor por celda. Nada de `autores = 'Paz, Rulfo'`.
- **2FN:** todo depende de la llave **completa** (importa en llaves compuestas).
- **3FN:** nada depende de algo que no sea la llave. Si guardas `socio_email` dentro de
  `prestamos`, ese dato depende de `socio_id`, no del préstamo → va en `socios`.

Regla de oro: **cada dato vive en un solo lugar.** Se desnormaliza solo por rendimiento
medido, nunca "por si acaso".

### DML con RETURNING

```sql
INSERT INTO socios (nombre, email) VALUES ('Thor', 'thor@asgard.mx') RETURNING id;
UPDATE prestamos SET devuelto_el = current_date WHERE id = 4 RETURNING *;
DELETE FROM socios WHERE id = 99 RETURNING nombre;
```

⚠️ Un `UPDATE` o `DELETE` sin `WHERE` afecta **toda** la tabla. Escribe primero el
`SELECT` con el mismo `WHERE`, revisa las filas y luego cambia la palabra.

### ALTER TABLE

```sql
ALTER TABLE socios ADD COLUMN telefono text;
ALTER TABLE socios ADD CONSTRAINT email_valido CHECK (email LIKE '%@%');
ALTER TABLE libros RENAME COLUMN anio TO anio_publicacion;
```

En producción estos cambios se versionan como **migraciones** (lo verás con Alembic en Bifröst).

## 🧱 Legos

```bash
psql odin -f lego/multas.sql
```

Agrega la tabla `multas`, inserta datos válidos e intenta insertar datos inválidos para
ver cómo la base los rechaza (dentro de una transacción que se revierte al final).

## 🏋️ Ejercicio incremental

En `practica/`:

- 🟢 **Base**
  1. Dibuja en `practica/modelo.md` (con Mermaid `erDiagram`) el modelo de la biblioteca
     **más** las tablas `multas` y `reservas` (socio, libro, fecha, estado).
  2. Escribe `practica/002_reservas_multas.sql` con ambas tablas y todas sus restricciones.
  3. Escribe 3 INSERT que **deberían fallar** y comprueba que fallan por la razón correcta.
- 🟡 **Reto** — Diseña el esquema SQL de `draupnir` (gastos y categorías) en 3FN.
  Lo usarás si algún día migras el proyecto a PostgreSQL.
- 🔴 **Extra** — Agrega a `reservas` una restricción para que un socio no pueda tener dos
  reservas *pendientes* del mismo libro (pista: índice único parcial
  `CREATE UNIQUE INDEX ... WHERE estado = 'pendiente'`).

## ✅ Checklist "lo domino"

- [ ] Elijo tipos correctos (`numeric` para dinero, `timestamptz` para instantes)
- [ ] Uso PK, FK, UNIQUE, CHECK y NOT NULL para expresar reglas
- [ ] Modelo relaciones 1:N, N:M y 1:1
- [ ] Explico 1FN, 2FN y 3FN con ejemplos
- [ ] Hago INSERT/UPDATE/DELETE seguros con `RETURNING`

## 🔗 Para profundizar

- [Restricciones (docs oficiales)](https://www.postgresql.org/docs/current/ddl-constraints.html)
- [Don't Do This (wiki de PostgreSQL)](https://wiki.postgresql.org/wiki/Don%27t_Do_This)
