# 41 · Diseño y planificación

> Ragnarök · Semana 11 · ⏱️ 60 min

## 🎯 Objetivos

- Convertir una idea en requisitos e historias de usuario con criterios de aceptación
- Definir un MVP y dejar fuera lo que no es esencial
- Organizar el trabajo con GitHub Issues, Milestones y Projects
- Dibujar la arquitectura y el modelo de datos antes de programar

## 📖 Teoría

### De idea a historia de usuario

```text
Como <rol>, quiero <acción>, para <beneficio>.

Como administrador de mis equipos,
quiero ver cuáles no han reportado en la última hora,
para enterarme si alguno se apagó o perdió la red.

Criterios de aceptación:
- [ ] GET /alertas incluye un host cuyo último reporte tiene más de 60 minutos
- [ ] La alerta indica el tipo "sin_reporte" y los minutos transcurridos
- [ ] Un host que reporta de nuevo desaparece de las alertas
```

Los criterios de aceptación **son tus tests**. Si no puedes escribirlos, la historia aún no
está clara.

### MVP: lo mínimo que entrega valor

Pregúntate de cada función: "si no existiera, ¿el sistema seguiría siendo útil?". Si la
respuesta es sí, va al sprint 2 o a "algún día". El *scope creep* (seguir agregando cosas) es
la razón número uno por la que los proyectos personales no se terminan.

### GitHub como tablero

- **Issue** = una historia o tarea, con sus criterios de aceptación.
- **Labels**: `historia`, `bug`, `deuda-tecnica`, `docs`.
- **Milestone** = un sprint con fecha.
- **Project** (tablero) = columnas Por hacer / En progreso / Hecho.
- Vincula los PRs con `Closes #12` en la descripción: el issue se cierra al hacer merge.

```bash
gh issue create --title "Alertas por host sin reportar" --label historia --milestone "Sprint 1"
gh issue list --milestone "Sprint 1"
```

### Diseña antes de programar (30 minutos que ahorran días)

1. Diagrama de componentes (quién habla con quién).
2. Modelo de datos (`erDiagram`).
3. Contrato de la API (tabla de endpoints).
4. ADR de cualquier decisión no obvia.

## 🧱 Legos

`lego/.github/ISSUE_TEMPLATE/` incluye plantillas de *historia* y *bug*. Cópialas a la raíz
de tu repo (`.github/ISSUE_TEMPLATE/`) y GitHub las ofrecerá al crear issues.

## 🏋️ Ejercicio incremental — Sprint 1, día 1

- 🟢 **Base**
  1. Escribe las historias de usuario de `heimdall` (mínimo 8) con criterios de aceptación.
  2. Clasifícalas: MVP (sprint 1), sprint 2 o "algún día".
  3. Crea los issues, milestones y un Project con las 3 columnas.
  4. En `proyectos/heimdall/docs/`: diagrama de componentes, `erDiagram` y ADR 0001.
- 🟡 **Reto** — Estima cada issue en horas y compara al final del sprint (¿qué tan bueno eres estimando?).
- 🔴 **Extra** — Configura una automatización del Project que mueva el issue a *Hecho* al cerrarse.

## ✅ Checklist "lo domino"

- [ ] Escribo historias de usuario con criterios de aceptación verificables
- [ ] Defino un MVP y defiendo lo que dejé fuera
- [ ] Organizo el trabajo con issues, milestones y un tablero
- [ ] Diseño componentes, datos y API antes de programar

## 🔗 Para profundizar

- [GitHub Issues](https://docs.github.com/es/issues/tracking-your-work-with-issues/about-issues)
- [GitHub Projects](https://docs.github.com/es/issues/planning-and-tracking-with-projects)
