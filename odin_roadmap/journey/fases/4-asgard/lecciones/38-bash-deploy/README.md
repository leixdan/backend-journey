# 38 · Bash: despliegue

> Asgard · Semana 10 · ⏱️ 60 min · 🐚 Bash nivel 3: tu propio pipeline de despliegue

## 🎯 Objetivos

- Diseñar un despliegue **idempotente**, **verificable** y **reversible**
- Esperar el *health check* con reintentos y *timeout*
- Hacer rollback automático a la versión anterior si algo falla
- Registrar qué versión está desplegada y cuándo

## 📖 Teoría

### Propiedades de un buen despliegue

| Propiedad | Significa | Cómo |
|---|---|---|
| **Idempotente** | Correrlo 2 veces = correrlo 1 vez | `mkdir -p`, `compose up -d`, `rsync` |
| **Verificable** | Sabe si funcionó | Espera a `/health` con reintentos |
| **Reversible** | Puede volver atrás | Guarda la versión anterior y la reaplica |
| **Trazable** | Sabes qué hay desplegado | Archivo `VERSION` + log de despliegues |
| **Aburrido** | Nadie se pone nervioso | Un solo comando, siempre el mismo |

### El flujo de nuestro `deploy.sh`

```text
Laptop                                  Servidor (lab)
──────                                  ──────────────
1. Verifica: rama main, sin cambios, tag existe
2. docker build -t bifrost-api:v1.2.0
3. docker save | ssh lab docker load ──▶ imagen disponible en el servidor
4. rsync compose.yaml ─────────────────▶ ~/bifrost/
5. ssh lab: ─────────────────────────────▶ lee VERSION actual (para rollback)
                                         IMAGEN_API=…:v1.2.0 docker compose up -d
                                         (migraciones + api)
6. Espera /health (máx. 60 s)
   ✓ → escribe VERSION y registra en el log
   ✗ → rollback a la versión anterior y sale con error
```

> Sin registro de imágenes: usamos `docker save | docker load` por SSH. Si hiciste el reto de
> GHCR, cambia ese paso por `docker pull`.

### Esperar con reintentos

```bash
esperar_salud() {
  local url="$1" intentos="${2:-30}"
  for ((i = 1; i <= intentos; i++)); do
    if curl -fsS --max-time 2 "$url" >/dev/null; then return 0; fi
    sleep 2
  done
  return 1
}
```

### ⚠️ Sobre el rollback y las migraciones

Volver a la imagen anterior **no** deshace las migraciones de la base. Por eso las migraciones
deben ser **compatibles hacia atrás** (agrega columnas nullable, no borres ni renombres en el
mismo release). Es la regla que usan los equipos profesionales: *expand → migrate → contract*.

## 🧱 Legos

- `lego/deploy.sh` — el despliegue completo (léelo función por función).
- `lego/esperar-salud.sh` — reutilizable: espera a que una URL responda.

```bash
bash lego/deploy.sh --help
bash lego/deploy.sh --dry-run lab bifrost-v1.1.0
```

## 🏋️ Ejercicio incremental — Deploy a tu Ubuntu Server

- 🟢 **Base**
  1. Copia los scripts a `bifrost-api/scripts/` y pásalos por `shellcheck`.
  2. Crea el tag `bifrost-v1.1.0`, despliega y verifica desde tu laptop:
     `curl http://lab:8000/health`.
  3. Corre el deploy **otra vez** con la misma versión: no debe cambiar nada (idempotencia).
  4. Prueba el rollback: despliega una versión con `/health` roto a propósito y observa
     cómo vuelve a la anterior.
- 🟡 **Reto** — Agrega `--rollback` para volver manualmente a la versión anterior.
- 🔴 **Extra** — Antes de migrar, el script crea un respaldo de la base con `pg_dump` dentro
  del contenedor `db`.

## ✅ Checklist "lo domino"

- [ ] Explico idempotente, verificable, reversible y trazable con ejemplos
- [ ] Mi deploy espera el health check y hace rollback si falla
- [ ] Sé por qué las migraciones deben ser compatibles hacia atrás
- [ ] Despliego mi API a mi servidor con un solo comando

## 🔗 Para profundizar

- [docker save / load](https://docs.docker.com/reference/cli/docker/image/save/)
- [Expand and contract (Martin Fowler: ParallelChange)](https://martinfowler.com/bliki/ParallelChange.html)
