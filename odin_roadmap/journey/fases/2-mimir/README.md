# ᛗ Fase 2 · Mímir — El pozo de la sabiduría

> **Semanas 4–5 · 21 dic – 3 ene** · Odín dio un ojo por beber del pozo de Mímir.
> Tú vas a beber de PostgreSQL: los datos son la memoria de todo backend.

## 🎯 Al terminar esta fase podrás

- Instalar y administrar PostgreSQL en tu Debian/Ubuntu con `psql`
- Consultar datos con `SELECT`, filtros, JOINs, agregaciones, CTEs y funciones de ventana
- Diseñar un esquema normalizado con restricciones que protejan los datos
- Usar índices con criterio (`EXPLAIN ANALYZE`) y transacciones
- Conectar Python a PostgreSQL de forma segura (sin inyección SQL)
- Automatizar respaldos con Bash y `systemd`

## 📚 Lecciones

| # | Lección | Idea clave |
|---|---|---|
| 13 | [PostgreSQL y psql](lecciones/13-postgresql/README.md) | Un servidor, muchas bases, roles con permisos |
| 14 | [SELECT a fondo](lecciones/14-select/README.md) | Pides *qué* quieres, no *cómo* |
| 15 | [Modelado y DDL](lecciones/15-modelado/README.md) | Las restricciones son reglas de negocio |
| 16 | [JOINs](lecciones/16-joins/README.md) | Las relaciones se reconstruyen al consultar |
| 17 | [Agregaciones, CTEs y ventanas](lecciones/17-agregaciones/README.md) | Resumir sin perder el detalle |
| 18 | [Índices y transacciones](lecciones/18-indices-transacciones/README.md) | Rápido y consistente |
| 19 | [Python + SQL](lecciones/19-python-sql/README.md) | Parámetros, nunca concatenar |
| 20 | [Bash: respaldos automáticos](lecciones/20-bash-respaldos/README.md) | Un respaldo no probado no existe |

## 🗄️ Base de datos de práctica

`datos/esquema.sql` + `datos/semilla.sql` crean una **biblioteca**: autores, libros,
socios y préstamos. La cargas en la lección 13 y la usas toda la fase.

```mermaid
erDiagram
    AUTORES ||--o{ LIBRO_AUTOR : escribe
    LIBROS  ||--o{ LIBRO_AUTOR : "es escrito por"
    LIBROS  ||--o{ PRESTAMOS : "se presta en"
    SOCIOS  ||--o{ PRESTAMOS : pide
```

## 🛠️ Proyecto de fase: `mimir-biblioteca`

Especificación: [proyecto.md](proyecto.md)

## 🧠 Repaso del viernes

**Semana 4**
1. ¿Qué diferencia hay entre un rol y una base de datos en PostgreSQL?
2. ¿En qué orden se *evalúa* un SELECT (FROM, WHERE, SELECT, ORDER BY…)?
3. ¿Por qué `WHERE x = NULL` nunca devuelve filas?
4. ¿Qué es una llave foránea y qué hace `ON DELETE CASCADE`?
5. Explica 1FN, 2FN y 3FN con un ejemplo.
6. ¿Cómo modelas una relación muchos a muchos?
7. ¿Qué diferencia hay entre INNER JOIN y LEFT JOIN?
8. ¿Cómo encuentras "autores sin libros"?

**Semana 5**
1. ¿Qué diferencia hay entre WHERE y HAVING?
2. ¿Qué es una CTE y cuándo la prefieres a una subconsulta?
3. ¿Qué diferencia hay entre `GROUP BY` y una función de ventana?
4. ¿Qué significa cada letra de ACID?
5. ¿Cuándo un índice NO ayuda (o incluso estorba)?
6. ¿Qué es la inyección SQL y cómo la evitas en psycopg?
7. ¿Qué hace `pg_dump -Fc` y cómo restauras ese archivo?
8. ¿Por qué un respaldo que no has restaurado "no existe"?
