# 14 · SELECT a fondo

> Mímir · Semana 4 · ⏱️ 60 min

## 🎯 Objetivos

- Escribir consultas con `SELECT`, `WHERE`, `ORDER BY`, `LIMIT` y `DISTINCT`
- Filtrar con `AND/OR`, `IN`, `BETWEEN`, `LIKE/ILIKE` e `IS NULL`
- Calcular columnas con expresiones, `CASE` y funciones de fecha y texto
- Entender el **orden lógico** de evaluación de una consulta

## 📖 Teoría

### Anatomía y orden de evaluación

```sql
SELECT   titulo, anio                 -- 5. qué columnas
FROM     libros                       -- 1. de dónde
WHERE    genero = 'novela'            -- 2. qué filas
-- GROUP BY / HAVING                  -- 3-4. (lección 17)
ORDER BY anio DESC                    -- 6. en qué orden
LIMIT    5;                           -- 7. cuántas
```

Por eso **no puedes usar un alias del SELECT en el WHERE**: el WHERE se evalúa antes.

### Filtros

```sql
WHERE anio >= 1950 AND genero <> 'ensayo'
WHERE genero IN ('cuentos', 'novela')
WHERE anio BETWEEN 1950 AND 1960              -- incluye ambos extremos
WHERE titulo ILIKE '%soledad%'                -- ILIKE: sin distinguir mayúsculas
WHERE devuelto_el IS NULL                     -- ¡nunca "= NULL"!
```

**NULL significa "desconocido"**: cualquier comparación con NULL da NULL (ni verdadero ni
falso). Usa `IS NULL`, `IS NOT NULL` o `COALESCE(columna, valor_por_defecto)`.

### Expresiones, alias y CASE

```sql
SELECT titulo,
       2026 - anio                        AS antiguedad,
       upper(genero)                      AS genero,
       CASE WHEN ejemplares = 0 THEN 'agotado'
            WHEN ejemplares = 1 THEN 'último'
            ELSE 'disponible' END        AS estado
FROM libros;
```

### Fechas

```sql
current_date
vence_el - prestado_el                  -- días entre dos fechas (integer)
prestado_el + 14                        -- suma días
prestado_el + interval '2 weeks'
extract(month FROM prestado_el)
date_trunc('month', prestado_el)
to_char(prestado_el, 'DD/MM/YYYY')
```

### Ordenar y paginar

```sql
ORDER BY genero ASC, anio DESC NULLS LAST
LIMIT 5 OFFSET 10            -- página 3 de 5 en 5
SELECT DISTINCT genero FROM libros;
```

## 🧱 Legos

```bash
psql odin -f lego/consultas.sql
```

## 🏋️ Ejercicio incremental

Escribe tus respuestas en `practica/respuestas.sql` (una consulta por pregunta, con
comentario `-- P1`, `-- P2`…). Pruébalas con `psql odin -f practica/respuestas.sql`.

- 🟢 **Base**
  1. Títulos y año de todos los libros, del más nuevo al más antiguo.
  2. Libros de género `cuentos` publicados antes de 1950.
  3. Libros cuyo título contenga "soledad" (sin importar mayúsculas).
  4. Géneros distintos, ordenados alfabéticamente.
  5. Préstamos aún no devueltos.
  6. Préstamos devueltos **tarde** (`devuelto_el > vence_el`).
  7. Para cada préstamo: id, días que duró (o `NULL` si no se ha devuelto).
- 🟡 **Reto**
  8. Libros con columna `estado` (agotado / último / disponible) usando `CASE`.
  9. Préstamos vencidos a hoy, con los días de retraso.
- 🔴 **Extra**
  10. Los socios dados de alta en el primer semestre de 2026, con la fecha en formato `DD/MM/YYYY`.

## ✅ Checklist "lo domino"

- [ ] Escribo SELECT con filtros combinados sin consultar apuntes
- [ ] Manejo NULL correctamente (`IS NULL`, `COALESCE`)
- [ ] Uso CASE, alias y funciones de fecha
- [ ] Explico el orden lógico de evaluación de una consulta

## 🔗 Para profundizar

- [SELECT (docs oficiales)](https://www.postgresql.org/docs/current/sql-select.html)
- [Funciones de fecha y hora](https://www.postgresql.org/docs/current/functions-datetime.html)
- [pgexercises.com](https://pgexercises.com/) — ejercicios interactivos excelentes
