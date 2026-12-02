# 44 · Entrevistas y siguientes pasos

> Ragnarök · Semana 12 · ⏱️ 60 min · 🎉 Última lección

## 🎯 Objetivos

- Prepararte para las entrevistas técnicas de un puesto backend junior
- Practicar con un banco de preguntas basado en lo que construiste
- Diseñar tu plan de estudio *después* de Odin

## 📖 Teoría

### Formatos de entrevista junior más comunes

| Formato | Qué evalúan | Cómo prepararte |
|---|---|---|
| Preguntas conceptuales | HTTP, SQL, Git, POO, tests | El banco de preguntas de abajo |
| *Live coding* | Razonar en voz alta, resolver algo pequeño | Ejercicios fáciles/medios, hablando mientras programas |
| Prueba para casa | Calidad de un proyecto pequeño | ¡Ya lo haces! README, tests, commits, Docker |
| Revisión de tu proyecto | Que entiendas lo que hiciste | Tu historia STAR y tus ADRs |
| SQL en vivo | JOINs, GROUP BY | Las respuestas de Mímir, otra vez y de memoria |

### Cómo responder cuando no sabes

"No lo sé con certeza, pero lo razonaría así…" vale mucho más que inventar.
Un junior que razona en voz alta y sabe dónde buscar es exactamente lo que buscan.

### Live coding: un método

1. Repite el problema con tus palabras y pregunta por los casos límite.
2. Propón un enfoque simple **antes** de escribir.
3. Escribe código claro (nombres, funciones pequeñas).
4. Pruébalo con un ejemplo y con un caso límite.
5. Menciona qué mejorarías si tuvieras más tiempo.

### Después de Odin: hacia dónde crecer

No lo hagas todo a la vez. Elige **un** frente por mes:

| Tema | Por qué | Primer paso |
|---|---|---|
| Async en Python | APIs con muchas peticiones de E/S | `async def` + `httpx.AsyncClient` |
| Redis y colas | Caché y tareas en segundo plano | Cachear `/alertas` de heimdall |
| Nube (AWS, GCP o Azure) | Donde corre casi todo | Desplegar heimdall en una VM de la capa gratuita |
| Kubernetes | Orquestación a escala | Después de dominar Compose, con `kind` local |
| Estructuras de datos y algoritmos | Entrevistas y criterio | 2–3 problemas fáciles por semana |
| Open source | Experiencia real en equipo | Tu primer PR a un proyecto que uses |

### Mantén lo aprendido (repetición espaciada)

- 1 vez por semana: un ejercicio de SQL de memoria y uno de Bash.
- 1 vez al mes: relee tu DEVLOG de hace 2 meses; vas a notar cuánto avanzaste.
- Sigue escribiendo en el DEVLOG: es tu memoria y tu evidencia.

## 🧱 Legos

`lego/banco-preguntas.md` — 40 preguntas reales de entrevista junior, agrupadas por tema.

## 🏋️ Ejercicio final

- 🟢 **Base**
  1. Responde por escrito el banco de preguntas, **sin apuntes**. Marca las que fallaste y
     repásalas en la lección correspondiente.
  2. Haz una entrevista simulada: pídele a una IA que te entreviste para un puesto backend
     junior, con preguntas una por una y retroalimentación al final.
  3. Escribe en tu DEVLOG tu plan de los próximos 3 meses usando la tabla de arriba.
  4. Llena la sección "Retrospectiva" del README raíz de `odin`: qué funcionó, qué no y qué sigue.
- 🟡 **Reto** — Postúlate a 3 vacantes junior (aunque sea para practicar el proceso).
- 🔴 **Extra** — Comparte tu repo `odin`: puede ayudarle a alguien más que también perdió el hilo.

## ✅ Checklist "lo domino"

- [ ] Respondo el 80 % del banco de preguntas sin apuntes
- [ ] Hice al menos una entrevista simulada completa
- [ ] Tengo un plan concreto para los próximos 3 meses
- [ ] Terminé Odin 🛡️

## 🎉 Felicidades

Hace 12 semanas tenías bases sueltas. Hoy tienes tres proyectos desplegados, tests, CI,
scripts en producción y un diario que demuestra cómo llegaste aquí.
**Eso es ser un programador backend junior.** Ahora a seguir construyendo.
