# 39 · Observabilidad básica

> Asgard · Semana 10 · ⏱️ 45 min

## 🎯 Objetivos

- Construir un `/health` útil (que verifique dependencias)
- Leer logs de contenedores y del sistema con eficacia
- Vigilar tu servicio con un *timer* que registre y avise fallos
- Conocer las "señales doradas": latencia, tráfico, errores y saturación

## 📖 Teoría

### Tres preguntas que siempre debes poder responder

1. **¿Está vivo?** → health check.
2. **¿Qué pasó?** → logs (con request id, ya los tienes desde la lección 28).
3. **¿Cómo se comporta?** → métricas: latencia, tráfico, errores y saturación (CPU, RAM, disco).

### Liveness vs readiness

- **Liveness** (`/health`): el proceso responde. Si falla, hay que reiniciarlo.
- **Readiness** (`/health/ready`): puede atender **de verdad** (la base responde). Si falla,
  no le mandes tráfico, pero reiniciarlo quizá no sirva de nada.

Para un junior basta con un `/health` que también verifique la base y responda 503 si falla.

### Leer logs como profesional

```bash
docker compose logs -f --since 10m api
docker compose logs api | grep -i error | tail -20
docker compose logs api | grep "req=3f2a"           # sigue una petición por su request id
journalctl --user -u vigia-bifrost -n 50              # logs de tu timer
docker stats --no-stream                              # CPU y RAM por contenedor
df -h / && docker system df                           # ¿disco lleno?
```

### Políticas de reinicio

`restart: unless-stopped` en Compose → si el contenedor muere, Docker lo levanta otra vez.
Combinado con `HEALTHCHECK`, `docker ps` te muestra `(unhealthy)`.

## 🧱 Legos

- `lego/health.py` — router de `/health` que verifica la base y devuelve 503 si falla.
- `lego/vigia.sh` — revisa el health, el disco y los contenedores `unhealthy`; registra en el
  journal y, opcionalmente, te notifica con ntfy.
- `lego/vigia-bifrost.service` + `.timer` — lo ejecutan cada 5 minutos.

## 🏋️ Ejercicio incremental

- 🟢 **Base**
  1. Integra `health.py` en `bifrost-api`; redespliega.
  2. Instala `vigia.sh` y su timer **en el servidor** (usuario `deploy`) y activa `loginctl enable-linger`.
  3. Detén la base (`docker compose stop db`) y verifica que el vigía lo detecta en el journal.
     Vuelve a levantarla.
- 🟡 **Reto** — Agrega `X-Process-Time` a cada respuesta (middleware) y busca la petición más lenta del día en los logs.
- 🔴 **Extra** — Crea un tema privado en ntfy.sh, instala la app en tu celular y configura
  `NTFY_TOPIC` para recibir las alertas.

## ✅ Checklist "lo domino"

- [ ] Mi `/health` verifica la base y responde 503 si falla
- [ ] Encuentro información en logs con `logs`, `grep`, `journalctl` y `docker stats`
- [ ] Tengo un vigía automático que registra fallos
- [ ] Explico las cuatro señales doradas

## 🔗 Para profundizar

- [Google SRE Book: Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/)
