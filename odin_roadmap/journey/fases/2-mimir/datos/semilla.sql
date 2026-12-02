-- Datos de práctica. Ejecuta después de esquema.sql.

INSERT INTO autores (nombre, pais) VALUES
    ('Gabriel García Márquez', 'Colombia'),   -- 1
    ('Octavio Paz', 'México'),                -- 2
    ('Juan Rulfo', 'México'),                 -- 3
    ('Rosario Castellanos', 'México'),        -- 4
    ('Jorge Luis Borges', 'Argentina'),       -- 5
    ('Isabel Allende', 'Chile'),              -- 6
    ('Robert C. Martin', 'Estados Unidos'),   -- 7
    ('Martin Kleppmann', 'Alemania'),         -- 8
    ('Neil Gaiman', 'Reino Unido'),           -- 9
    ('Snorri Sturluson', 'Islandia');         -- 10 (sin libros en el catálogo)

INSERT INTO libros (codigo, titulo, anio, genero, ejemplares) VALUES
    ('BIB-0001', 'Cien años de soledad', 1967, 'novela', 3),                 -- 1
    ('BIB-0002', 'El laberinto de la soledad', 1950, 'ensayo', 2),           -- 2
    ('BIB-0003', 'Pedro Páramo', 1955, 'novela', 2),                         -- 3
    ('BIB-0004', 'Balún Canán', 1957, 'novela', 1),                          -- 4
    ('BIB-0005', 'Ficciones', 1944, 'cuentos', 2),                           -- 5
    ('BIB-0006', 'La casa de los espíritus', 1982, 'novela', 1),             -- 6
    ('BIB-0007', 'Clean Code', 2008, 'tecnologia', 2),                       -- 7
    ('BIB-0008', 'Designing Data-Intensive Applications', 2017, 'tecnologia', 1), -- 8
    ('BIB-0009', 'Norse Mythology', 2017, 'mitologia', 2),                   -- 9
    ('BIB-0010', 'El llano en llamas', 1953, 'cuentos', 1),                  -- 10
    ('BIB-0011', 'El Aleph', 1949, 'cuentos', 1),                            -- 11
    ('BIB-0012', 'Crónica de una muerte anunciada', 1981, 'novela', 0),      -- 12
    ('BIB-0013', 'Edda poética', 1270, 'mitologia', 1);                      -- 13 (anónimo)

INSERT INTO libro_autor (libro_id, autor_id) VALUES
    (1, 1), (2, 2), (3, 3), (4, 4), (5, 5), (6, 6),
    (7, 7), (8, 8), (9, 9), (10, 3), (11, 5), (12, 1);

INSERT INTO socios (nombre, email, alta) VALUES
    ('Ana Torres', 'ana@ejemplo.mx', '2026-01-10'),          -- 1
    ('Luis Pérez', 'luis@ejemplo.mx', '2026-02-03'),         -- 2
    ('Sofía Ramírez', 'sofia@ejemplo.mx', '2026-03-15'),     -- 3
    ('Carlos Méndez', 'carlos@ejemplo.mx', '2026-04-22'),    -- 4
    ('Valeria Ortiz', 'valeria@ejemplo.mx', '2026-06-01'),   -- 5
    ('Diego Hernández', 'diego@ejemplo.mx', '2026-11-30');   -- 6 (sin préstamos)

INSERT INTO prestamos (libro_id, socio_id, prestado_el, vence_el, devuelto_el) VALUES
    (1, 1, '2026-10-01', '2026-10-15', '2026-10-12'),
    (3, 1, '2026-10-20', '2026-11-03', '2026-11-05'),
    (7, 2, '2026-10-05', '2026-10-19', '2026-10-18'),
    (8, 2, '2026-11-01', '2026-11-15', NULL),
    (5, 3, '2026-11-10', '2026-11-24', '2026-11-20'),
    (9, 3, '2026-11-25', '2026-12-09', NULL),
    (1, 4, '2026-09-01', '2026-09-15', '2026-09-30'),
    (2, 4, '2026-11-15', '2026-11-29', NULL),
    (7, 5, '2026-11-20', '2026-12-04', NULL),
    (9, 5, '2026-08-01', '2026-08-15', '2026-08-14'),
    (1, 3, '2026-07-01', '2026-07-15', '2026-07-10'),
    (11, 1, '2026-11-28', '2026-12-12', NULL),
    (6, 2, '2026-06-10', '2026-06-24', '2026-06-20'),
    (7, 1, '2026-05-01', '2026-05-15', '2026-05-14'),
    (3, 4, '2026-12-01', '2026-12-15', NULL);
