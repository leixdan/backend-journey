-- Esquema de práctica: biblioteca.
-- Re-ejecutable: borra y recrea todo. Úsalo SOLO en tu base de práctica.

SET client_min_messages = warning;  -- oculta avisos de "no existe" la primera vez
DROP TABLE IF EXISTS prestamos, libro_autor, socios, libros, autores CASCADE;

CREATE TABLE autores (
    id      integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nombre  text NOT NULL,
    pais    text
);

CREATE TABLE libros (
    id          integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    codigo      text NOT NULL UNIQUE,
    titulo      text NOT NULL,
    anio        smallint CHECK (anio BETWEEN 800 AND 2100),
    genero      text NOT NULL,
    ejemplares  smallint NOT NULL DEFAULT 1 CHECK (ejemplares >= 0)
);

-- Relación muchos a muchos: un libro puede tener varios autores y viceversa
CREATE TABLE libro_autor (
    libro_id  integer NOT NULL REFERENCES libros (id) ON DELETE CASCADE,
    autor_id  integer NOT NULL REFERENCES autores (id) ON DELETE RESTRICT,
    PRIMARY KEY (libro_id, autor_id)
);

CREATE TABLE socios (
    id      integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nombre  text NOT NULL,
    email   text NOT NULL UNIQUE,
    alta    date NOT NULL DEFAULT current_date
);

CREATE TABLE prestamos (
    id           integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    libro_id     integer NOT NULL REFERENCES libros (id),
    socio_id     integer NOT NULL REFERENCES socios (id),
    prestado_el  date NOT NULL DEFAULT current_date,
    vence_el     date NOT NULL,
    devuelto_el  date,
    CHECK (vence_el > prestado_el),
    CHECK (devuelto_el IS NULL OR devuelto_el >= prestado_el)
);
