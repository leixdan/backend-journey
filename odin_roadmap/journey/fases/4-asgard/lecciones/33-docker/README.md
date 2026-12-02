# 33 · Docker: conceptos

> Asgard · Semana 9 · ⏱️ 60 min

## 🎯 Objetivos

- Instalar Docker Engine en Debian/Ubuntu
- Entender imagen, contenedor, registro, volumen y red
- Correr, inspeccionar, detener y borrar contenedores
- Persistir datos con volúmenes y pasar configuración con variables de entorno

## 📖 Teoría

### ¿Qué resuelve Docker?

"En mi máquina sí funciona." Un contenedor empaqueta tu app **con** su sistema base, su
Python y sus dependencias. Corre igual en tu laptop, en CI y en tu servidor.

```text
Máquina virtual                       Contenedor
┌──────────────┐                      ┌──────────────┐
│ App          │                      │ App          │
│ Librerías    │                      │ Librerías    │
│ SO invitado  │ ← kernel propio      └──────────────┘
│ Hipervisor   │                      Docker Engine  ← comparte el kernel del host
└──────────────┘                      → arranca en milisegundos, pesa MB y no GB
```

### Vocabulario

| Concepto | Analogía | Ejemplo |
|---|---|---|
| **Imagen** | Clase / plantilla inmutable | `postgres:17-alpine` |
| **Contenedor** | Objeto / proceso en ejecución | `docker run postgres:17-alpine` |
| **Registro** | "PyPI" de imágenes | Docker Hub, GHCR |
| **Volumen** | Disco que sobrevive al contenedor | `-v datos_pg:/var/lib/postgresql/data` |
| **Red** | LAN virtual entre contenedores | Se encuentran por **nombre** |

### Instalación

```bash
bash scripts/instalar-docker.sh     # en la raíz del curso (repositorio oficial de Docker)
newgrp docker                        # o cierra sesión y vuelve a entrar
docker run --rm hello-world
```

### Comandos esenciales

```bash
docker run -d --name web -p 8080:80 nginx:alpine    # -d segundo plano, -p host:contenedor
docker ps                     # contenedores corriendo (-a: todos)
docker logs -f web            # logs en vivo
docker exec -it web sh        # entra a un contenedor que ya corre
docker stop web && docker rm web
docker images                 # imágenes descargadas
docker system df              # espacio usado
docker system prune           # limpia lo que no se usa (⚠️ lee lo que te pregunta)
```

### Datos: el contenedor es desechable

Todo lo que se escribe *dentro* de un contenedor se pierde al borrarlo. Lo que debe
sobrevivir va en un **volumen** (gestionado por Docker) o en un **bind mount** (una carpeta tuya).

```bash
docker volume create datos_pg
docker run -d --name pg \
  -e POSTGRES_PASSWORD=secreto \
  -v datos_pg:/var/lib/postgresql/data \
  -p 5433:5432 \
  postgres:17-alpine
psql -h localhost -p 5433 -U postgres     # contraseña: secreto
```

> Usamos el puerto 5433 en el host para no chocar con tu PostgreSQL de Mímir (5432).

### Etiquetas (*tags*)

`postgres:17-alpine` = imagen `postgres`, etiqueta `17-alpine`. **Fija siempre una versión**
en lo que despliegues; `latest` cambia sin avisar.

## 🧱 Legos

```bash
bash lego/docker-basico.sh
```

Recorre el ciclo de vida completo y demuestra que un volumen conserva los datos aunque
borres el contenedor.

## 🏋️ Ejercicio incremental

- 🟢 **Base**
  1. Instala Docker y corre `hello-world` sin `sudo`.
  2. Corre el lego y explica en tu DEVLOG qué demostró el paso del volumen.
  3. Levanta un PostgreSQL en contenedor, carga la biblioteca de Mímir
     (`psql -h localhost -p 5433 -U postgres -f ...`) y consulta.
- 🟡 **Reto** — Crea una red `docker network create biblio` y conecta dos contenedores: uno
  con PostgreSQL y otro con `psql` (`postgres:17-alpine psql -h pg ...`). Se encuentran por nombre.
- 🔴 **Extra** — Instala Docker también en tu Ubuntu Server con el mismo script.

## ✅ Checklist "lo domino"

- [ ] Explico imagen vs contenedor y contenedor vs VM
- [ ] Uso `run`, `ps`, `logs`, `exec`, `stop`, `rm` e `images` con fluidez
- [ ] Persisto datos con volúmenes y entiendo por qué hacen falta
- [ ] Publico puertos y paso variables de entorno

## 🔗 Para profundizar

- [Docker: Get started](https://docs.docker.com/get-started/)
- [Imagen oficial de PostgreSQL](https://hub.docker.com/_/postgres)
