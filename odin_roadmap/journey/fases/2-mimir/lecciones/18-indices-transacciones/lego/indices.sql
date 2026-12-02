-- Lego 18 — Índices medidos. Crea una tabla de pruebas aparte (no toca tus datos).
\timing on
DROP TABLE IF EXISTS prestamos_masivos;

CREATE TABLE prestamos_masivos AS
SELECT g                                        AS id,
       (random() * 5000)::int + 1               AS socio_id,
       (random() * 13)::int + 1                 AS libro_id,
       date '2020-01-01' + (random() * 2500)::int AS prestado_el
FROM generate_series(1, 200000) AS g;

ANALYZE prestamos_masivos;

\echo '=== SIN índice ==='
EXPLAIN ANALYZE SELECT * FROM prestamos_masivos WHERE socio_id = 1234;

CREATE INDEX idx_pm_socio ON prestamos_masivos (socio_id);
ANALYZE prestamos_masivos;

\echo '=== CON índice ==='
EXPLAIN ANALYZE SELECT * FROM prestamos_masivos WHERE socio_id = 1234;

\echo '=== Índice compuesto: filtro + orden ==='
CREATE INDEX idx_pm_socio_fecha ON prestamos_masivos (socio_id, prestado_el);
EXPLAIN ANALYZE
SELECT * FROM prestamos_masivos WHERE socio_id = 1234 ORDER BY prestado_el DESC LIMIT 5;

\echo '=== Tamaño de la tabla vs sus índices ==='
SELECT pg_size_pretty(pg_relation_size('prestamos_masivos')) AS tabla,
       pg_size_pretty(pg_indexes_size('prestamos_masivos'))  AS indices;

DROP TABLE prestamos_masivos;
