-- Lego 17 — Agregaciones, CTEs y funciones de ventana.
\echo '--- GROUP BY + HAVING ---'
SELECT genero, count(*) AS libros, sum(ejemplares) AS ejemplares
FROM libros
GROUP BY genero
HAVING count(*) >= 2
ORDER BY libros DESC;

\echo '--- Agregación condicional con FILTER, por socio ---'
SELECT s.nombre,
       count(p.id)                                      AS total,
       count(p.id) FILTER (WHERE p.devuelto_el IS NULL) AS activos,
       count(p.id) FILTER (WHERE p.devuelto_el > p.vence_el) AS tardios
FROM socios s
LEFT JOIN prestamos p ON p.socio_id = s.id
GROUP BY s.id, s.nombre
ORDER BY total DESC;

\echo '--- CTE: libros más prestados ---'
WITH veces_prestado AS (
    SELECT libro_id, count(*) AS veces
    FROM prestamos
    GROUP BY libro_id
)
SELECT l.titulo, vp.veces
FROM veces_prestado vp
JOIN libros l ON l.id = vp.libro_id
ORDER BY vp.veces DESC, l.titulo
LIMIT 3;

\echo '--- Ventana: ranking por género sin colapsar filas ---'
SELECT genero, titulo, anio,
       rank() OVER (PARTITION BY genero ORDER BY anio) AS orden_en_genero,
       count(*) OVER (PARTITION BY genero)             AS libros_del_genero
FROM libros
ORDER BY genero, orden_en_genero;

\echo '--- Ventana: préstamos por mes con acumulado ---'
WITH por_mes AS (
    SELECT date_trunc('month', prestado_el)::date AS mes, count(*) AS prestamos
    FROM prestamos
    GROUP BY 1
)
SELECT mes, prestamos, sum(prestamos) OVER (ORDER BY mes) AS acumulado
FROM por_mes
ORDER BY mes;
