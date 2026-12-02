# 18 · Índices y transacciones

> Mímir · Semana 5 · ⏱️ 60 min

## 🎯 Objetivos

- Leer un plan de ejecución con `EXPLAIN ANALYZE`
- Crear índices cuando hacen falta (y no crearlos cuando no)
- Entender ACID y usar `BEGIN / COMMIT / ROLLBACK`
- Evitar condiciones de carrera con `SELECT ... FOR UPDATE`

## 📖 Teoría

### Índices: el índice de un libro

Sin índice, PostgreSQL lee **toda** la tabla (*Seq Scan*). Con un índice B-tree encuentra
las filas en pocos saltos (*Index Scan*).

```sql
EXPLAIN ANALYZE SELECT * FROM prestamos WHERE socio_id = 42;
CREATE INDEX idx_prestamos_socio ON prestamos (socio_id);
EXPLAIN ANALYZE SELECT * FROM prestamos WHERE socio_id = 42;   -- compara el tiempo
```

**Cuándo indexar:** columnas en WHERE, JOIN y ORDER BY frecuentes, sobre tablas grandes.
⚠️ PostgreSQL **no** crea índices automáticos en las llaves foráneas: casi siempre conviene
crearlos tú. Las PK y los UNIQUE sí tienen índice automático.

**Cuándo NO:** tablas pequeñas (un Seq Scan es más rápido), columnas con pocos valores
distintos (booleanos) o tablas con muchísimas escrituras: cada índice hace más lentos los
INSERT y UPDATE. **Mide antes y después.**

Variantes útiles: índice compuesto `(socio_id, prestado_el)` (el orden importa) e índice
parcial `WHERE devuelto_el IS NULL` (solo indexa los préstamos activos).

### Transacciones y ACID

| Letra | Significa | En la práctica |
|---|---|---|
| **A**tomicidad | Todo o nada | Si falla un paso, se revierte todo |
| **C**onsistencia | Las reglas siempre se cumplen | Las restricciones se respetan al final |
| **I**slamiento | Las transacciones no se pisan | Otro usuario no ve tus cambios a medias |
| **D**urabilidad | Lo confirmado no se pierde | Ni aunque se vaya la luz |

```sql
BEGIN;
UPDATE cuentas SET saldo = saldo - 500 WHERE id = 1;
UPDATE cuentas SET saldo = saldo + 500 WHERE id = 2;
COMMIT;        -- o ROLLBACK; si algo salió mal
```

### La condición de carrera del último ejemplar

Dos personas piden al mismo tiempo el único ejemplar:

```text
Sesión A: SELECT disponibles → 1          Sesión B: SELECT disponibles → 1
Sesión A: INSERT préstamo                  Sesión B: INSERT préstamo   ← ¡2 préstamos, 1 libro!
```

Solución: bloquear la fila del libro mientras decides.

```sql
BEGIN;
SELECT ejemplares FROM libros WHERE id = 8 FOR UPDATE;   -- B espera aquí hasta que A termine
-- contar préstamos activos, decidir, INSERT…
COMMIT;
```

## 🧱 Legos

```bash
psql odin -f lego/indices.sql          # genera 200 mil préstamos ficticios y compara planes
```

Para ver el bloqueo, abre **dos terminales** con `psql odin` y sigue
`lego/carrera.md` paso a paso.

## 🏋️ Ejercicio incremental

- 🟢 **Base**
  1. Corre `lego/indices.sql` y anota en `practica/indices.md` los tiempos con y sin índice.
  2. Crea índices para todas las FKs de la biblioteca y justifica cada uno.
  3. Reproduce la condición de carrera con dos `psql` y luego evítala con `FOR UPDATE`.
- 🟡 **Reto** — Crea un índice parcial para préstamos activos y demuestra con `EXPLAIN`
  que se usa en la consulta de vencidos.
- 🔴 **Extra** — Lee sobre niveles de aislamiento y prueba `SET TRANSACTION ISOLATION
  LEVEL SERIALIZABLE` con dos sesiones.

## ✅ Checklist "lo domino"

- [ ] Leo un `EXPLAIN ANALYZE` y distingo Seq Scan de Index Scan (o Bitmap Index Scan)
- [ ] Decido cuándo un índice ayuda y cuándo estorba
- [ ] Explico ACID con un ejemplo bancario
- [ ] Uso transacciones y `FOR UPDATE` para evitar condiciones de carrera

## 🔗 Para profundizar

- [Use The Index, Luke (gratuito)](https://use-the-index-luke.com/es)
- [EXPLAIN (docs oficiales)](https://www.postgresql.org/docs/current/using-explain.html)
