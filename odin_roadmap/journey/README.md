# ᚢ Odin — Ruta de backend junior en 12 semanas

> *"Odín dio un ojo a cambio de beber del pozo de Mímir."*
> Aquí no hace falta dar un ojo: basta con constancia y teclado.

**Odin** es un curso autogestivo, **basado en proyectos**, para pasar de "bases sueltas" a
**programador backend junior completo** en ~3 meses (1 dic 2026 → 1 mar 2027).

| Pilar | Qué vas a dominar |
|---|---|
| 🐍 Python | Tipado, tests, módulos, POO, buenas prácticas (ruff, pytest, mypy) |
| 🗄️ SQL | PostgreSQL: modelado, JOINs, agregaciones, índices, transacciones |
| 🌉 Backend | HTTP/REST con FastAPI, Pydantic, SQLAlchemy 2, Alembic, JWT |
| 🌳 Git | Commits atómicos, ramas, PRs, conflictos, rebase, tags y releases |
| 🐳 DevOps | Docker, Compose, GitHub Actions, despliegue en tu Ubuntu Server |
| 🐚 Bash | Scripts robustos para automatizar: setup, checks, backups, deploy |
| 📝 Docs | README, docstrings, ADRs, OpenAPI y un DEVLOG diario |

## 🗺️ Los nueve reinos (fases)

| # | Fase | Semanas | Proyecto que entregas |
|---|---|---|---|
| 0 | [Midgard](fases/0-midgard/README.md) — el mundo de los humanos | 1 | `runa`: CLI de notas en archivos |
| 1 | [Huginn](fases/1-huginn/README.md) — el cuervo del pensamiento | 2–3 | `draupnir`: CLI de gastos con tests |
| 2 | [Mímir](fases/2-mimir/README.md) — el pozo de la sabiduría | 4–5 | `mimir-biblioteca`: base de datos + reportes + backups |
| 3 | [Bifröst](fases/3-bifrost/README.md) — el puente | 6–8 | `bifrost-api`: API REST completa |
| 4 | [Asgard](fases/4-asgard/README.md) — la fortaleza | 9–10 | `bifrost-api` en contenedores, con CI y desplegada |
| 5 | [Ragnarök](fases/5-ragnarok/README.md) — la prueba final | 11–12 | `heimdall`: monitor de tus equipos (capstone) |

## 🚀 Cómo empezar (hoy)

```bash
# 1. Descomprime el curso y entra
cd odin

# 2. Prepara tu equipo Debian/Ubuntu (idempotente: puedes correrlo varias veces)
bash scripts/bootstrap.sh

# 3. Abre tu primera entrada del diario
bash scripts/nuevo-dia.sh

# 4. Lee la metodología (10 min) y arranca
less METODOLOGIA.md
```

Luego ve a **[Lección 01](fases/0-midgard/lecciones/01-terminal/README.md)**.

## 📂 Estructura

```text
odin/
├── README.md            ← estás aquí
├── METODOLOGIA.md       ← cómo estudiar (léelo primero)
├── ROADMAP.md           ← calendario semana a semana con fechas
├── DEVLOG.md            ← tu diario de aprendizaje (lo escribes tú)
├── GLOSARIO.md          ← términos clave
├── scripts/             ← bootstrap, diario, progreso, checks (Bash)
├── fases/
│   └── N-reino/
│       ├── README.md        ← objetivos, proyecto, repaso semanal
│       └── lecciones/NN-tema/
│           ├── README.md    ← teoría + ejercicio + checklist
│           ├── lego/        ← piezas de código de ejemplo, ejecutables
│           └── practica/    ← AQUÍ escribes tu código del ejercicio
└── proyectos/           ← el código de tus proyectos de fase
```

## 📊 Ver tu progreso

```bash
bash scripts/progreso.sh
```

Cuenta las casillas `- [x]` que vas marcando en cada lección.

## 🪞 Retrospectiva (la llenas al terminar, en la lección 44)

- **Qué funcionó:**
- **Qué no funcionó:**
- **De lo que más me enorgullezco:**
- **Mis próximos 3 meses:**

---
Hecho para Daniel · Diciembre 2026 · Stack: Debian/Ubuntu · Python 3.13 · uv · PostgreSQL · FastAPI · Docker
