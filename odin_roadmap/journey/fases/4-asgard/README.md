# ᚨ Fase 4 · Asgard — La fortaleza

> **Semanas 9–10 · 25 ene – 7 feb** · Asgard es donde viven los dioses, protegida y
> siempre en pie. Tu API vivirá en tu Ubuntu Server: empaquetada, probada y desplegada sola.

## 🎯 Al terminar esta fase podrás

- Explicar y usar imágenes, contenedores, volúmenes y redes de Docker
- Escribir Dockerfiles de producción (multi-stage, usuario sin privilegios, caché)
- Orquestar API + PostgreSQL con Docker Compose
- Tener CI en GitHub Actions: lint, tipos, tests y build en cada push
- Administrar tu servidor por SSH de forma segura
- Desplegar con un script Bash idempotente, con *health check* y *rollback*
- Usar Git avanzado: rebase, reflog, bisect, tags y releases

## 📚 Lecciones

| # | Lección | Idea clave |
|---|---|---|
| 33 | [Docker: conceptos](lecciones/33-docker/README.md) | Imagen = plantilla; contenedor = proceso |
| 34 | [Dockerfile de producción](lecciones/34-dockerfile/README.md) | Pequeño, cacheable, sin root |
| 35 | [Docker Compose](lecciones/35-compose/README.md) | Todo el sistema en un archivo |
| 36 | [CI con GitHub Actions](lecciones/36-github-actions/README.md) | Ningún merge sin luz verde |
| 37 | [SSH y tu servidor](lecciones/37-ssh-servidor/README.md) | Llaves, no contraseñas |
| 38 | [Bash: despliegue](lecciones/38-bash-deploy/README.md) | Desplegar debe ser aburrido |
| 39 | [Observabilidad básica](lecciones/39-observabilidad/README.md) | Si no lo ves, no lo controlas |
| 40 | [Git avanzado](lecciones/40-git-avanzado/README.md) | El historial también se cuida |

## 🛠️ Proyecto de fase: `bifrost-api` en producción

Especificación: [proyecto.md](proyecto.md)

## 🧠 Repaso del viernes

**Semana 9**
1. ¿Qué diferencia hay entre una imagen y un contenedor? ¿Y entre un contenedor y una VM?
2. ¿Qué pasa con los datos de un contenedor cuando lo borras? ¿Cómo lo evitas?
3. ¿Por qué copiar `pyproject.toml` y `uv.lock` antes que el código en el Dockerfile?
4. ¿Por qué no correr el contenedor como root?
5. ¿Para qué sirve `depends_on` con `condition: service_healthy`?
6. ¿Qué es un *job* y un *step* en GitHub Actions? ¿Qué es un *service container*?

**Semana 10**
1. ¿Por qué desactivar el login por contraseña en SSH?
2. ¿Qué hace `ufw` y qué puertos abrirías en tu servidor?
3. ¿Qué significa que un script de despliegue sea idempotente?
4. ¿Cómo sabe tu script si el despliegue funcionó? ¿Y qué hace si no?
5. ¿Qué diferencia hay entre `merge` y `rebase`? ¿Cuándo NO hacer rebase?
6. ¿Cómo recuperas un commit "perdido"?
