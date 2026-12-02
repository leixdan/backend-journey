# 42 · Revisión de código

> Ragnarök · Semana 12 · ⏱️ 60 min

## 🎯 Objetivos

- Revisar código con una lista de verificación ordenada por importancia
- Reconocer *code smells* comunes y cómo refactorizarlos
- Dar y recibir comentarios de revisión de forma útil
- Leer código ajeno (proyectos open source) como hábito

## 📖 Teoría

### Qué revisar, en orden de importancia

1. **Corrección:** ¿hace lo que dice el issue? ¿Qué pasa con entradas vacías, nulas o enormes?
2. **Seguridad:** ¿SQL parametrizado? ¿Secretos? ¿Endpoints sin auth que deberían tenerla?
3. **Diseño:** ¿cada cosa en su capa? ¿Se puede probar?
4. **Tests:** ¿prueban el comportamiento importante, incluidos los errores?
5. **Legibilidad:** nombres, tamaño de las funciones, comentarios que explican el *porqué*.
6. **Estilo:** ya lo hace ruff. No gastes tu atención en esto.

### Code smells frecuentes en juniors

| Olor | Síntoma | Refactor |
|---|---|---|
| Función larga | > 30 líneas, varios "pasos" comentados | Extraer funciones con nombre |
| Números mágicos | `if disco > 85:` | Constante con nombre: `UMBRAL_DISCO_PCT` |
| Duplicación | El mismo bloque en 3 lugares | Extraer función o fixture |
| Parámetros booleanos | `procesar(datos, True, False)` | Argumentos por nombre o 2 funciones |
| `except Exception: pass` | Errores tragados | Captura específica + log |
| Comentarios que repiten el código | `# suma 1` sobre `x += 1` | Bórralos; comenta el *porqué* |
| Lógica en el router | SQL o reglas dentro del endpoint | Moverla al servicio o repositorio |

### Cómo comentar en una revisión

- Habla del código, no de la persona: "esta función podría…" y no "tú hiciste…".
- Distingue lo obligatorio de lo opcional: **bloqueante:** / **sugerencia:** / **pregunta:**.
- Explica el porqué y, si puedes, propone el cambio.
- Reconoce lo que está bien hecho.

Al recibir revisiones: no es personal. Pregunta lo que no entiendas y agradece; cada
comentario es una lección gratis.

## 🧱 Legos

`lego/checklist-revision.md` — tu checklist para cada PR (cópiala a la plantilla de PR si quieres).

## 🏋️ Ejercicio incremental — Sprint 2, día 1

- 🟢 **Base**
  1. Revisa **todo** el código del sprint 1 de heimdall con la checklist, como si fuera de
     otra persona. Deja comentarios en un PR de revisión.
  2. Convierte cada hallazgo en un issue con la etiqueta `deuda-tecnica`.
  3. Arregla los 3 más importantes hoy.
- 🟡 **Reto** — Lee un PR fusionado reciente del repo de FastAPI o de uv en GitHub. Anota
  3 cosas que aprendiste de cómo escriben, prueban y discuten.
- 🔴 **Extra** — Encuentra un issue `good first issue` en un proyecto de Python que uses y
  coméntalo (aunque no lo resuelvas aún).

## ✅ Checklist "lo domino"

- [ ] Reviso código en orden: corrección, seguridad, diseño, tests, legibilidad
- [ ] Identifico al menos 5 code smells y su refactor
- [ ] Escribo comentarios de revisión útiles y respetuosos
- [ ] Leo código de proyectos open source

## 🔗 Para profundizar

- [Google Engineering Practices: Code Review](https://google.github.io/eng-practices/review/)
- [Refactoring Guru: Code Smells (en español)](https://refactoring.guru/es/refactoring/smells)
