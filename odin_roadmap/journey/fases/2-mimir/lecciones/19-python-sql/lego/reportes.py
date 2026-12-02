# /// script
# requires-python = ">=3.13"
# dependencies = ["psycopg[binary]"]
# ///
"""Lego 19 — psycopg 3: conexión, parámetros, transacción y FOR UPDATE.

Uso: DATABASE_URL=postgresql:///odin uv run reportes.py
"""

import os
from datetime import date, timedelta
from typing import Any

import psycopg
from psycopg.rows import dict_row

DATABASE_URL = os.environ.get("DATABASE_URL", "postgresql:///odin")


class SinEjemplaresError(Exception):
    pass


def buscar_libros(conn: psycopg.Connection[Any], texto: str) -> list[dict[str, Any]]:
    return conn.execute(
        "SELECT id, titulo, anio FROM libros WHERE titulo ILIKE %s ORDER BY titulo",
        (f"%{texto}%",),  # el % del LIKE va en el VALOR, no en el SQL
    ).fetchall()


def disponibles(conn: psycopg.Connection[Any], libro_id: int) -> int:
    fila = conn.execute(
        """
        SELECT l.ejemplares - count(p.id) AS disponibles
        FROM libros l
        LEFT JOIN prestamos p ON p.libro_id = l.id AND p.devuelto_el IS NULL
        WHERE l.id = %(libro_id)s
        GROUP BY l.id
        """,
        {"libro_id": libro_id},
    ).fetchone()
    if fila is None:
        raise ValueError(f"No existe el libro {libro_id}")
    return int(fila["disponibles"])


def crear_prestamo(conn: psycopg.Connection[Any], libro_id: int, socio_id: int) -> int:
    with conn.transaction():
        # Bloquea la fila del libro: otra transacción que quiera prestarlo espera
        conn.execute("SELECT id FROM libros WHERE id = %s FOR UPDATE", (libro_id,))
        if disponibles(conn, libro_id) <= 0:
            raise SinEjemplaresError(f"El libro {libro_id} no tiene ejemplares disponibles")
        fila = conn.execute(
            "INSERT INTO prestamos (libro_id, socio_id, vence_el) VALUES (%s, %s, %s) RETURNING id",
            (libro_id, socio_id, date.today() + timedelta(days=14)),
        ).fetchone()
        assert fila is not None
        return int(fila["id"])


def main() -> None:
    with psycopg.connect(DATABASE_URL, row_factory=dict_row) as conn:
        print("Libros con 'sol':")
        for libro in buscar_libros(conn, "sol"):
            print(f"  #{libro['id']} {libro['titulo']} ({libro['anio']})")

        print("\nDisponibles del libro 12:", disponibles(conn, 12))
        try:
            crear_prestamo(conn, libro_id=12, socio_id=1)
        except SinEjemplaresError as e:
            print("Rechazado:", e)

        # Creamos un préstamo y luego lo deshacemos para no ensuciar la base
        with conn.transaction(force_rollback=True):
            nuevo = crear_prestamo(conn, libro_id=1, socio_id=6)
            print(f"\nPréstamo #{nuevo} creado (y revertido al final del bloque)")


if __name__ == "__main__":
    main()
