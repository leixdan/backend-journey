# 16 · JOINs

> Mímir · Semana 4 · ⏱️ 60 min

## 🎯 Objetivos

- Combinar tablas con `INNER JOIN` y `LEFT JOIN`
- Recorrer relaciones N:M a través de la tabla intermedia
- Encontrar "lo que falta" con un *anti-join*
- Evitar el producto cartesiano accidental

## 📖 Teoría

### INNER vs LEFT

```text
libros            libro_autor
id │ titulo       libro_id │ autor_id
 1 │ Cien años        1    │   1
13 │ Edda             (no hay fila para 13)

INNER JOIN → solo filas con pareja en AMBAS tablas      → Edda NO aparece
LEFT JOIN  → todas las de la izquierda, con NULL si no tiene pareja → Edda aparece con NULL
```

```sql
SELECT l.titulo, a.nombre
FROM libros l
JOIN libro_autor la ON la.libro_id = l.id        -- JOIN = INNER JOIN
JOIN autores a      ON a.id = la.autor_id;

SELECT l.titulo, a.nombre
FROM libros l
LEFT JOIN libro_autor la ON la.libro_id = l.id
LEFT JOIN autores a      ON a.id = la.autor_id;   -- Edda poética aparece con nombre NULL
```

Usa **alias cortos** (`l`, `a`, `p`, `s`) y califica todas las columnas (`l.titulo`).

### Anti-join: "los que NO tienen…"

```sql
-- Socios que nunca han pedido un préstamo
SELECT s.nombre
FROM socios s
LEFT JOIN prestamos p ON p.socio_id = s.id
WHERE p.id IS NULL;

-- Equivalente, a menudo más legible:
SELECT s.nombre FROM socios s
WHERE NOT EXISTS (SELECT 1 FROM prestamos p WHERE p.socio_id = s.id);
```

### Trampas comunes

- **Olvidar la condición `ON`** → producto cartesiano (cada fila con todas). Si el número
  de filas "explota", revisa los ON.
- **Filtrar la tabla derecha en el WHERE tras un LEFT JOIN** lo convierte en INNER.
  Si quieres filtrar la derecha conservando todas las izquierdas, pon la condición en el `ON`.
- **Duplicados por N:M:** un libro con 2 autores aparece 2 veces. ¿Es lo que quieres?

### Otros JOINs (para que los reconozcas)

`RIGHT JOIN` (casi nunca: invierte el orden y usa LEFT), `FULL JOIN` (todas de ambos
lados), `CROSS JOIN` (cartesiano a propósito) y *self join* (una tabla consigo misma).

## 🧱 Legos

```bash
psql odin -f lego/joins.sql
```

## 🏋️ Ejercicio incremental

En `practica/respuestas.sql`:

- 🟢 **Base**
  1. Título de cada libro con el nombre de su autor.
  2. Lo mismo, pero incluyendo libros sin autor.
  3. Autores que no tienen libros en el catálogo (anti-join).
  4. Préstamos activos con nombre del socio, título del libro y fecha de vencimiento.
  5. Socios que nunca han pedido un libro.
- 🟡 **Reto**
  6. Libros que **nunca** se han prestado.
  7. Socios que han leído a un autor mexicano (sin duplicados).
- 🔴 **Extra**
  8. Pares de socios que han pedido el mismo libro (self join sobre `prestamos`, sin repetir pares).

## ✅ Checklist "lo domino"

- [ ] Escribo INNER y LEFT JOIN de 3+ tablas con alias
- [ ] Recorro una relación N:M a través de la tabla intermedia
- [ ] Encuentro faltantes con LEFT JOIN + IS NULL o NOT EXISTS
- [ ] Sé por qué un WHERE puede convertir un LEFT en INNER

## 🔗 Para profundizar

- [Joins entre tablas (tutorial oficial)](https://www.postgresql.org/docs/current/tutorial-join.html)
