# Lego 18 — Reproduce la condición de carrera

El libro 8 (*Designing Data-Intensive Applications*) tiene **1** ejemplar.
Abre dos terminales: **A** y **B**, ambas con `psql odin`.

## Parte 1: el problema

| Paso | Terminal A | Terminal B |
|---|---|---|
| 1 | `BEGIN;` | `BEGIN;` |
| 2 | `SELECT ejemplares FROM libros WHERE id = 8;` → 1 | |
| 3 | | `SELECT ejemplares FROM libros WHERE id = 8;` → 1 |
| 4 | `INSERT INTO prestamos (libro_id, socio_id, vence_el) VALUES (8, 1, current_date + 14);` | |
| 5 | | `INSERT INTO prestamos (libro_id, socio_id, vence_el) VALUES (8, 3, current_date + 14);` |
| 6 | `COMMIT;` | `COMMIT;` |

Resultado: dos préstamos para un solo ejemplar. 💥
(Limpia después con `DELETE FROM prestamos WHERE id > 15;`.)

## Parte 2: la solución

Repite, pero en el paso 2 usa `SELECT ... FOR UPDATE`. En el paso 3, B se queda
**esperando** hasta que A haga COMMIT; entonces B ve el préstamo de A y puede decidir
que ya no hay ejemplares.

> En la práctica, el "decidir" lo hace tu código Python (lección 19) dentro de la misma transacción.
