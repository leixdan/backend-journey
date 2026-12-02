# /// script
# requires-python = ">=3.13"
# dependencies = ["psycopg[binary]"]
# ///
"""Lego 19 — Inyección SQL en vivo. Solo lectura: no modifica nada.

Uso: uv run inyeccion.py
"""

import os

import psycopg

DATABASE_URL = os.environ.get("DATABASE_URL", "postgresql:///odin")
ATAQUE = "nadie@ejemplo.mx' OR '1'='1"

with psycopg.connect(DATABASE_URL) as conn:
    # ❌ Vulnerable: el texto del usuario se vuelve parte del SQL
    sql_peligroso = f"SELECT nombre FROM socios WHERE email = '{ATAQUE}'"
    print("SQL construido:", sql_peligroso)
    filtrados = conn.execute(sql_peligroso).fetchall()  # noqa: S608 (ejemplo intencional)
    print(f"❌ Con f-string: {len(filtrados)} socios filtrados (¡todos!)")

    # ✅ Seguro: el valor viaja aparte y se compara literalmente
    seguros = conn.execute("SELECT nombre FROM socios WHERE email = %s", (ATAQUE,)).fetchall()
    print(f"✅ Con parámetros: {len(seguros)} socios (correcto: nadie tiene ese email)")
