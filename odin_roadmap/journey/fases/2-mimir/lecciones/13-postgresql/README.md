# 13 · PostgreSQL y psql

> Mímir · Semana 4 · ⏱️ 60 min · 🐚 Incluye un script de setup

## 🎯 Objetivos

- Instalar PostgreSQL en Debian/Ubuntu y entender el servicio
- Crear tu rol y tu base de práctica
- Moverte en `psql` con sus meta-comandos
- Cargar la base de práctica de la biblioteca

## 📖 Teoría

### Modelo de PostgreSQL

```text
Servidor (servicio postgresql, puerto 5432)
 ├── Rol "postgres"   (superusuario)
 ├── Rol "daniel"     (tú)
 ├── Base "odin"      ← tu práctica
 │    └── Esquema "public"
 │         └── Tablas: autores, libros, ...
 └── Base "mimir_test"
```

Un **rol** es un usuario (o grupo); una **base** contiene esquemas, y los esquemas
contienen tablas. Por defecto en Linux funciona la autenticación *peer*: si tu usuario
del sistema se llama `daniel` y existe el rol `daniel`, entras sin contraseña.

### Instalación (Debian/Ubuntu)

```bash
sudo apt install postgresql postgresql-contrib
sudo systemctl status postgresql        # ¿está corriendo?
psql --version
```

> La versión del repositorio de tu distro es suficiente. Si quieres la última (18),
> usa el repositorio oficial PGDG: https://www.postgresql.org/download/linux/debian/

### psql: meta-comandos esenciales

| Comando | Qué hace |
|---|---|
| `\l` | Lista bases |
| `\c odin` | Conecta a una base |
| `\dt` | Lista tablas |
| `\d libros` | Describe una tabla (columnas, índices, FKs) |
| `\du` | Lista roles |
| `\x auto` | Modo expandido automático para filas anchas |
| `\timing on` | Muestra cuánto tarda cada consulta |
| `\i archivo.sql` | Ejecuta un archivo |
| `\e` | Abre el editor para escribir una consulta larga |
| `\q` | Salir |

Toda sentencia SQL termina en `;`. Los meta-comandos (`\`) no.

### Convenciones que seguiremos

- Palabras clave en MAYÚSCULAS, nombres en `snake_case` y en minúsculas.
- Tablas en plural (`libros`), columnas en singular (`titulo`).
- Llave primaria `id`; llaves foráneas `<tabla_singular>_id` (`libro_id`).

## 🧱 Legos

```bash
bash lego/setup-db.sh            # crea tu rol + la base "odin" y carga la biblioteca
psql odin -c '\dt'
```

## 🏋️ Ejercicio incremental

- 🟢 **Base**
  1. Instala PostgreSQL y corre `lego/setup-db.sh`.
  2. Entra con `psql odin` y describe cada tabla con `\d`. Anota en
     `practica/notas.md` qué columnas son obligatorias y qué llaves foráneas hay.
  3. Ejecuta `SELECT count(*) FROM libros;` y el mismo conteo para cada tabla.
  4. Crea `~/.psqlrc` con `\x auto`, `\timing on` y `\set PROMPT1 '%n@%/%R%# '`.
- 🟡 **Reto** — Crea un rol de solo lectura `lector` con contraseña y dale `SELECT` sobre
  todas las tablas de `odin` (`GRANT`). Conéctate con `psql -h localhost -U lector odin` y
  verifica que no pueda hacer `DELETE`.
- 🔴 **Extra** — Instala PostgreSQL también en tu Ubuntu Server y conéctate desde tu
  laptop (pista: `listen_addresses` en `postgresql.conf` y una línea en `pg_hba.conf` solo
  para la IP de tu laptop).

## ✅ Checklist "lo domino"

- [ ] Instalo PostgreSQL y reviso el servicio con `systemctl`
- [ ] Explico la diferencia entre rol, base, esquema y tabla
- [ ] Me muevo en `psql` con `\l`, `\c`, `\dt`, `\d`, `\i` y `\x`
- [ ] Cargo archivos `.sql` en una base

## 🔗 Para profundizar

- [Tutorial oficial de PostgreSQL](https://www.postgresql.org/docs/current/tutorial.html)
- [Documentación de psql](https://www.postgresql.org/docs/current/app-psql.html)
