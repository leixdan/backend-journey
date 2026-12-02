-- Lego 16 — JOINs sobre la biblioteca.
\echo '--- INNER: libros con autor (Edda poética NO aparece) ---'
SELECT l.titulo, a.nombre AS autor
FROM libros l
JOIN libro_autor la ON la.libro_id = l.id
JOIN autores a      ON a.id = la.autor_id
ORDER BY l.titulo;

\echo '--- LEFT: todos los libros, con o sin autor ---'
SELECT l.titulo, COALESCE(a.nombre, '(anónimo)') AS autor
FROM libros l
LEFT JOIN libro_autor la ON la.libro_id = l.id
LEFT JOIN autores a      ON a.id = la.autor_id
ORDER BY autor;

\echo '--- Anti-join: autores sin libros ---'
SELECT a.nombre
FROM autores a
LEFT JOIN libro_autor la ON la.autor_id = a.id
WHERE la.libro_id IS NULL;

\echo '--- Préstamos activos con socio y libro ---'
SELECT s.nombre AS socio, l.titulo, p.vence_el,
       GREATEST(current_date - p.vence_el, 0) AS dias_retraso
FROM prestamos p
JOIN socios s ON s.id = p.socio_id
JOIN libros l ON l.id = p.libro_id
WHERE p.devuelto_el IS NULL
ORDER BY dias_retraso DESC;

\echo '--- La trampa: filtro de la tabla derecha en el ON vs en el WHERE ---'
-- En el ON: conserva TODOS los socios; solo "pega" préstamos activos
SELECT s.nombre, p.id AS prestamo_activo
FROM socios s
LEFT JOIN prestamos p ON p.socio_id = s.id AND p.devuelto_el IS NULL
ORDER BY s.nombre;
