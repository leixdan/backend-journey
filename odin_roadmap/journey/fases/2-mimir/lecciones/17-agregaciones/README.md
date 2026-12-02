# 17 · Agregaciones, CTEs y funciones de ventana

> Mímir · Semana 5 · ⏱️ 60 min

## 🎯 Objetivos

- Resumir con `COUNT`, `SUM`, `AVG`, `MIN` y `MAX`
- Agrupar con `GROUP BY` y filtrar grupos con `HAVING`
- Escribir subconsultas y CTEs (`WITH`) legibles
- Usar funciones de ventana (`ROW_NUMBER`, `RANK`, `SUM() OVER`)

## 📖 Teoría

### GROUP BY + HAVING

```sql
SELECT genero, count(*) AS libros, sum(ejemplares) AS ejemplares
FROM libros
GROUP BY genero
HAVING count(*) >= 2          -- filtra GRUPOS (WHERE filtra FILAS, antes de agrupar)
ORDER BY libros DESC;
```

Regla: toda columna del SELECT debe estar en el `GROUP BY` o dentro de una función de
agregación.

`count(*)` cuenta filas; `count(columna)` cuenta los valores **no nulos**;
`count(DISTINCT columna)` cuenta los distintos.

Agregación condicional con `FILTER`:

```sql
SELECT count(*) FILTER (WHERE devuelto_el IS NULL) AS activos,
       count(*) FILTER (WHERE devuelto_el > vence_el) AS tardios
FROM prestamos;
```

### CTEs: consultas por pasos

```sql
WITH prestamos_por_libro AS (
    SELECT libro_id, count(*) AS veces
    FROM prestamos
    GROUP BY libro_id
)
SELECT l.titulo, ppl.veces
FROM prestamos_por_libro ppl
JOIN libros l ON l.id = ppl.libro_id
ORDER BY ppl.veces DESC;
```

Una CTE es una "tabla temporal con nombre" que vive durante la consulta. Haz que cada
paso se lea como una frase.

### Funciones de ventana: agregar SIN colapsar filas

```sql
SELECT titulo, genero, anio,
       rank() OVER (PARTITION BY genero ORDER BY anio)  AS orden_en_genero,
       count(*) OVER (PARTITION BY genero)              AS libros_del_genero
FROM libros;
```

`GROUP BY` convierte muchas filas en una; una **ventana** conserva cada fila y le agrega
un cálculo sobre su "grupo". Ideal para rankings, "top N por categoría" y acumulados.

## 🧱 Legos

```bash
psql odin -f lego/agregaciones.sql
```

## 🏋️ Ejercicio incremental

En `practica/respuestas.sql`:

- 🟢 **Base**
  1. Número de libros por género.
  2. Número de préstamos por socio (incluye a los que tienen 0).
  3. Socios con más de 2 préstamos (`HAVING`).
  4. Promedio de días que duran los préstamos devueltos.
  5. Con una CTE: los 3 libros más prestados con su autor.
- 🟡 **Reto**
  6. Por socio: préstamos totales, activos y devueltos tarde (usa `FILTER`).
  7. El libro más prestado **de cada género** (ventana + CTE).
- 🔴 **Extra**
  8. Préstamos por mes de 2026 con un acumulado (`sum() OVER (ORDER BY mes)`).

Guarda la consulta 5 y la 7: serán vistas en tu proyecto.

## ✅ Checklist "lo domino"

- [ ] Uso GROUP BY y HAVING y explico la diferencia con WHERE
- [ ] Uso `count(*)`, `count(col)`, `count(DISTINCT col)` y `FILTER`
- [ ] Estructuro consultas complejas con CTEs
- [ ] Uso funciones de ventana para rankings y acumulados

## 🔗 Para profundizar

- [Funciones de ventana (tutorial oficial)](https://www.postgresql.org/docs/current/tutorial-window.html)
- [Agregados (tutorial oficial)](https://www.postgresql.org/docs/current/tutorial-agg.html)
