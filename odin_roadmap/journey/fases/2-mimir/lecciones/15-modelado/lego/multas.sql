-- Lego 15 — Restricciones en acción. Todo dentro de una transacción que se revierte.
\set ON_ERROR_STOP off
BEGIN;

CREATE TABLE multas (
    id           integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    prestamo_id  integer NOT NULL UNIQUE REFERENCES prestamos (id) ON DELETE CASCADE,
    monto        numeric(10, 2) NOT NULL CHECK (monto > 0),
    pagada       boolean NOT NULL DEFAULT false,
    creada_en    timestamptz NOT NULL DEFAULT now()
);

\echo '✓ Insert válido: multa para el préstamo 2 (devuelto 2 días tarde)'
INSERT INTO multas (prestamo_id, monto) VALUES (2, 20.00) RETURNING *;

SAVEPOINT antes_de_errores;

\echo '✗ Monto negativo (CHECK):'
INSERT INTO multas (prestamo_id, monto) VALUES (7, -5);
ROLLBACK TO SAVEPOINT antes_de_errores;

\echo '✗ Segunda multa para el mismo préstamo (UNIQUE):'
INSERT INTO multas (prestamo_id, monto) VALUES (2, 10);
ROLLBACK TO SAVEPOINT antes_de_errores;

\echo '✗ Préstamo que no existe (FOREIGN KEY):'
INSERT INTO multas (prestamo_id, monto) VALUES (9999, 10);
ROLLBACK TO SAVEPOINT antes_de_errores;

\echo '✗ Sin monto (NOT NULL):'
INSERT INTO multas (prestamo_id) VALUES (7);
ROLLBACK TO SAVEPOINT antes_de_errores;

\d multas
ROLLBACK;
\echo 'Transacción revertida: tu base quedó como estaba.'
