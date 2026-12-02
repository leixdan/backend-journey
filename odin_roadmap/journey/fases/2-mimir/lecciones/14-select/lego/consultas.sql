-- Lego 14 — Consultas SELECT de referencia sobre la biblioteca.
\echo '--- 1. Filtros combinados ---'
SELECT titulo, anio, genero
FROM libros
WHERE genero IN ('novela', 'cuentos')
  AND anio BETWEEN 1950 AND 1970
ORDER BY anio;

\echo '--- 2. Búsqueda de texto ---'
SELECT titulo FROM libros WHERE titulo ILIKE '%el%' ORDER BY titulo LIMIT 5;

\echo '--- 3. NULL: préstamos activos ---'
SELECT id, libro_id, socio_id, vence_el
FROM prestamos
WHERE devuelto_el IS NULL
ORDER BY vence_el;

\echo '--- 4. Expresiones, CASE y COALESCE ---'
SELECT id,
       vence_el - prestado_el                          AS dias_permitidos,
       COALESCE(devuelto_el - prestado_el, -1)         AS dias_usados,
       CASE
           WHEN devuelto_el IS NULL AND vence_el < current_date THEN 'VENCIDO'
           WHEN devuelto_el IS NULL THEN 'activo'
           WHEN devuelto_el > vence_el THEN 'devuelto tarde'
           ELSE 'ok'
       END                                             AS estado
FROM prestamos
ORDER BY id;

\echo '--- 5. Fechas ---'
SELECT nombre,
       to_char(alta, 'DD/MM/YYYY')        AS alta,
       extract(month FROM alta)           AS mes,
       current_date - alta                AS dias_como_socio
FROM socios
ORDER BY alta;

\echo '--- 6. DISTINCT y paginación ---'
SELECT DISTINCT genero FROM libros ORDER BY genero;
SELECT titulo FROM libros ORDER BY id LIMIT 3 OFFSET 3;
