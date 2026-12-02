# Descripciones de proyectos para tu CV

Ajusta las cifras a TUS resultados reales. Nunca inventes números.

**Heimdall — Monitoreo de infraestructura personal** · *Python, FastAPI, PostgreSQL, Bash, Docker*
- Desarrollé un agente en Bash con systemd timers que reporta el estado de 3 servidores Linux
  (disco, memoria, actualizaciones pendientes) a una API REST.
- Implementé alertas con consultas SQL (CTEs) para equipos sin reportar o con recursos críticos.
- Automaticé pruebas, análisis estático y build de imágenes con GitHub Actions (cobertura XX %).

**Bifröst API — Sistema de préstamos de biblioteca** · *FastAPI, SQLAlchemy, Alembic, PostgreSQL*
- Diseñé una API REST en capas (router / servicio / repositorio) con autenticación JWT y Argon2.
- Prevení condiciones de carrera en préstamos simultáneos con transacciones y `SELECT … FOR UPDATE`.
- Desplegué con Docker Compose y un script de despliegue con health check y rollback automático.

**Mímir — Modelado y reportes SQL** · *PostgreSQL, psycopg, Bash*
- Modelé una base de datos normalizada (3FN) con restricciones de integridad y vistas de reporte.
- Automaticé respaldos diarios con rotación y restauración verificada (Bash + systemd).
