# 🧭 Metodología Odin

Eres "más de hacer". Este curso está diseñado para eso, apoyado en cinco técnicas con
buena evidencia en aprendizaje:

1. **Aprendizaje basado en proyectos** — cada fase termina en algo que funciona y que
   puedes mostrar. La teoría es la mínima necesaria para construir.
2. **Práctica incremental** — cada ejercicio crece sobre el anterior (como piezas de Lego)
   y desemboca en el proyecto de la fase.
3. **Práctica de recuperación** — cada viernes respondes un repaso *sin ver apuntes*.
   Recordar cuesta, y ese esfuerzo es lo que fija el conocimiento.
4. **Repetición espaciada** — Git, Bash, SQL y tests reaparecen en todas las fases,
   cada vez a un nivel más alto.
5. **Explicar con tus palabras (técnica Feynman)** — tu `DEVLOG.md` diario te obliga a
   explicar lo que aprendiste. Si no lo puedes explicar simple, aún no lo entiendes.

## 📅 Ritmo semanal (pensado para tiempo variable)

| Día | Qué haces | Tiempo |
|---|---|---|
| Lun–Jue | **1 lección por día**: teoría → lego → ejercicio → checklist | 45–60 min |
| Viernes | **Repaso** de la fase (sin apuntes) + DEVLOG semanal | 20–30 min |
| Sáb–Dom | **Proyecto de la fase** (o el hito de la semana) | 3–4 h |

¿Un día no pudiste? No pasa nada: **no se salta, se recorre**. El calendario tiene
una semana colchón al final y las fiestas de diciembre ya están consideradas.

## 🔁 El ciclo de cada lección

```text
1. Lee los objetivos         (2 min)   → sabes a qué vas
2. Lee la teoría             (10 min)  → sin memorizar, entendiendo
3. Corre y rompe los legos   (10 min)  → cambia valores, provoca errores
4. Haz el ejercicio          (25 min)  → en practica/, con commits pequeños
5. Marca el checklist        (3 min)   → solo lo que REALMENTE dominas
6. Escribe en el DEVLOG      (5 min)   → qué aprendí, qué me trabó, qué sigue
```

**Rompe los legos a propósito.** Ver un error y entender por qué apareció enseña más
que ver código que funciona.

## 🧱 Niveles del ejercicio

Cada ejercicio tiene tres niveles:

- 🟢 **Base** — obligatorio. Es lo que necesitas para el proyecto.
- 🟡 **Reto** — recomendado si te sobra tiempo.
- 🔴 **Extra** — opcional; para cuando quieras ir más profundo.

## 🧗 Regla de los 20 minutos (cuando te atoras)

1. **20 min** intentándolo solo: lee el error completo, aísla el problema, usa `print`.
2. Busca en la **documentación oficial** (enlaces en cada lección).
3. Pregúntale a una IA, pero **pide pistas, no la solución**:
   > "Estoy en la lección X. Mi código es este. El error es este. No me des la
   > solución, dame una pista de dónde buscar."
4. Anota en tu DEVLOG qué te atoró y cómo lo resolviste.

**Regla de oro con IA:** nunca hagas commit de código que no puedas explicar línea por línea.

## 🌳 Flujo de Git del curso (desde la lección 03)

Este mismo repo es tu práctica de Git diaria:

```bash
git switch -c leccion/05-tipos          # una rama por lección o tarea
# ...trabajas y haces commits pequeños...
git commit -m "feat(huginn): agrega conversor de temperatura"
git push -u origin leccion/05-tipos
# abres un PR en GitHub, te auto-revisas con la plantilla y haces merge
```

Usas **Conventional Commits**: `feat`, `fix`, `docs`, `test`, `refactor`, `chore`.

## ✅ Definición de "terminado" (para cada proyecto)

- [ ] Funciona según la especificación del README de la fase
- [ ] Tiene tests y pasan (`uv run pytest`)
- [ ] Pasa el linter (`uv run ruff check .`) y el formateador
- [ ] README del proyecto: qué es, cómo instalar, cómo usar, cómo probar
- [ ] Historial de Git limpio, con mensajes claros
- [ ] Lo puedes explicar en 2 minutos, como en una entrevista

## 📈 Cómo saber si vas bien

- Puedes rehacer el ejercicio base **sin mirar** al día siguiente.
- El repaso del viernes te sale en ≥ 70 %.
- Tu DEVLOG tiene entradas casi diarias (la constancia gana a la intensidad).
