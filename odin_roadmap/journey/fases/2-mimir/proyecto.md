# 🛠️ Proyecto `mimir-biblioteca` — Sistema de préstamos

> El pozo guarda la memoria del mundo. Tu base de datos guardará la de una biblioteca
> y responderá preguntas que un humano tardaría horas en contestar.

## Qué construyes

1. **Esquema SQL versionado** de una biblioteca, extendido con *reservas* y *multas*.
2. **Vistas de reporte** (`CREATE VIEW`) para las preguntas del negocio.
3. **CLI en Python** (`mimir`) que opera la biblioteca usando transacciones.
4. **Respaldos automáticos** con Bash + `systemd` timer, con restauración probada.

```bash
$ uv run mimir prestar --libro 7 --socio 3
✓ Préstamo #16 creado. Vence el 2027-01-12
$ uv run mimir prestar --libro 12 --socio 3
✗ "Crónica de una muerte anunciada" no tiene ejemplares disponibles
$ uv run mimir devolver 16
✓ Devuelto a tiempo
$ uv run mimir reporte vencidos
socio            libro                          días de retraso
Luis Pérez       Designing Data-Intensive …     47
```

## Estructura

```text
proyectos/mimir-biblioteca/
├── README.md               ← incluye el diagrama ER (Mermaid)
├── pyproject.toml
├── sql/
│   ├── 001_esquema.sql     ← tablas base (parte del esquema de práctica)
│   ├── 002_reservas_multas.sql
│   ├── 003_vistas.sql
│   └── semilla.sql
├── scripts/
│   ├── crear-db.sh         ← crea la base y aplica sql/ en orden
│   ├── respaldar.sh
│   └── restaurar.sh
├── systemd/                ← .service y .timer
├── src/mimir/
│   ├── db.py               ← conexión (DATABASE_URL)
│   ├── repositorio.py      ← TODAS las consultas SQL viven aquí
│   ├── servicios.py        ← reglas: disponibilidad, multas
│   └── cli.py
└── tests/                  ← contra una base mimir_test real
```

## Requisitos

### 🟢 Base
- [ ] `crear-db.sh` crea la base y aplica los `.sql` en orden; es idempotente
- [ ] Restricciones: `NOT NULL`, `UNIQUE`, `CHECK`, FKs con `ON DELETE` pensado
- [ ] Tabla `multas`: $10 MXN por día de retraso, generada al devolver tarde
- [ ] Vistas: `v_prestamos_vencidos`, `v_libros_populares`, `v_socios_morosos`
- [ ] CLI: `prestar`, `devolver`, `reporte <vista>`
- [ ] `prestar` usa **una transacción** y verifica la disponibilidad (ejemplares − préstamos activos)
- [ ] Todas las consultas con parámetros (`%s`); cero f-strings con SQL
- [ ] Tests de integración con una base `mimir_test` (fixture que crea y limpia el esquema)
- [ ] Respaldo diario con rotación de 7 días y **una restauración probada** documentada en el README

### 🟡 Reto
- [ ] Tabla `reservas`: si no hay ejemplares, el socio queda en fila de espera
- [ ] Índices justificados con `EXPLAIN ANALYZE` (antes/después) en `docs/indices.md`
- [ ] `SELECT ... FOR UPDATE` para evitar que dos préstamos simultáneos tomen el último ejemplar

### 🔴 Extra
- [ ] El respaldo se copia a otro equipo (tu laptop → tu lab server) con `rsync` por SSH
- [ ] Reporte mensual con funciones de ventana: ranking de libros por género

## Entrega
PR final · tag `mimir-v1.0.0` · DEVLOG: ¿qué consulta te costó más y por qué?
