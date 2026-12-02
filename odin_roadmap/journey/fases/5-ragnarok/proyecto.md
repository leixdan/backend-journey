# 🛡️ Capstone `heimdall` — El guardián de tus equipos

> Heimdall vigila el Bifröst día y noche; ve y oye todo lo que pasa en los nueve reinos.
> Tu `heimdall` vigilará tus equipos: tus dos Debian y tu Ubuntu Server.

Junta **todo**: Bash (agente), API (FastAPI), SQL (PostgreSQL), Docker, CI, despliegue y
documentación. Además, conecta con lo que ya hacías antes del curso: tus scripts de actualización.

## Arquitectura

```text
┌──────── laptop-debian ────────┐   ┌──────── pc-debian ────────┐
│ heimdall-agente.sh (timer 15m)│   │ heimdall-agente.sh        │
└──────────────┬────────────────┘   └──────────────┬────────────┘
               │  POST /reportes  (X-API-Key)      │
               ▼                                   ▼
┌──────────────────────── lab (Ubuntu Server) ─────────────────────────┐
│  docker compose:  heimdall-api (FastAPI)  ◀──▶  db (PostgreSQL)       │
│  heimdall-agente.sh también corre aquí                                │
└───────────────────────────────────────────────────────────────────────┘
               ▲
               │  GET /hosts · GET /alertas  (JWT)
            Tú (curl, /docs o un mini dashboard)
```

## Contrato del reporte (lo que envía el agente)

```json
{
  "hostname": "lab",
  "sistema": "Ubuntu 24.04.3 LTS",
  "kernel": "6.8.0-60-generic",
  "uptime_segundos": 864000,
  "disco_uso_pct": 42,
  "memoria_uso_pct": 63,
  "carga_1m": 0.35,
  "actualizaciones_pendientes": 12,
  "reinicio_requerido": false,
  "ultima_actualizacion": "2027-02-10T21:30:00-06:00"
}
```

## Requisitos

### Agente (Bash)
- [ ] `heimdall-agente.sh` recolecta los datos del contrato con comandos estándar
      (`hostname`, `/etc/os-release`, `df`, `free`, `/proc/loadavg`, `apt list --upgradable`…)
- [ ] Construye el JSON con `jq -n` (nada de concatenar texto a mano)
- [ ] Envía con `curl` y la API key del equipo; si la API no responde, guarda el reporte en
      una cola local y lo reenvía en la siguiente ejecución
- [ ] Opción `--actualizar` que ejecuta tu script de actualización (lección 02) y luego reporta
- [ ] Instalado con un *timer* de systemd en tus 3 equipos mediante un `instalar-agente.sh`
- [ ] Pasa `shellcheck`

### API (FastAPI + PostgreSQL)
- [ ] Tablas: `hosts` (con hash de la API key), `reportes`, `usuarios`; migraciones con Alembic
- [ ] `POST /reportes` — autenticado por `X-API-Key`; crea el host la primera vez
- [ ] `GET /hosts` — estado actual de cada equipo (último reporte) — JWT
- [ ] `GET /hosts/{id}/reportes?desde=&hasta=` — historial paginado — JWT
- [ ] `GET /alertas` — equipos con: disco ≥ 85 %, > 20 actualizaciones pendientes,
      reinicio requerido o **sin reportar en más de 1 hora** (consulta SQL con CTE)
- [ ] `POST /hosts` (admin) — registra un equipo y devuelve su API key **una sola vez**
- [ ] Capas, errores de dominio, logging con request id y `/health`

### Calidad y operación
- [ ] Tests unitarios + integración contra PostgreSQL; cobertura ≥ 80 %
- [ ] Dockerfile + Compose; desplegado en `lab` con tu `deploy.sh`
- [ ] CI completo (Python + shellcheck + build)
- [ ] Respaldo diario de la base

### Documentación
- [ ] README con arquitectura, instalación del agente, despliegue y capturas
- [ ] 3 ADRs (p. ej., autenticación de agentes con API key, cola local, retención de reportes)
- [ ] CHANGELOG y release `heimdall-v1.0.0` en GitHub

### 🟡 Reto
- [ ] Retención: un job borra reportes de más de 30 días (y lo explicas en un ADR)
- [ ] `GET /hosts/{id}/tendencia` — uso de disco promedio por día (funciones de ventana)

### 🔴 Extra
- [ ] Notificación a tu celular (ntfy) cuando aparece una alerta nueva
- [ ] Un mini dashboard HTML servido por la propia API (`/panel`) que consuma `/alertas`

## Plan por sprints

### Sprint 1 · 8–14 feb (MVP)
| Día | Meta |
|---|---|
| Lun | Lección 41: requisitos, issues, milestone y ADR 0001 |
| Mar | Esqueleto del proyecto (copia la estructura de bifrost), modelos y migración |
| Mié | `POST /reportes` con API key + tests |
| Jue | Agente: recolección + JSON con jq + envío |
| Vie | Repaso + DEVLOG semanal |
| Sáb–Dom | `GET /hosts`, `GET /alertas` + agente en tus 3 equipos (aún sin Docker) |

### Sprint 2 · 15–21 feb (Producción)
| Día | Meta |
|---|---|
| Lun | Lección 42: auto-revisión completa del sprint 1 → issues de mejora |
| Mar | JWT para consultas, cola local del agente, `--actualizar` |
| Mié | Docker + Compose + CI |
| Jue | Deploy a `lab`, timers, respaldo |
| Vie | Repaso final |
| Sáb–Dom | Docs, ADRs, release v1.0.0, lecciones 43–44 🎉 |

## Pieza lego de partida (agente)

```bash
#!/usr/bin/env bash
set -euo pipefail
# shellcheck disable=SC1091
source /etc/os-release

disco=$(df --output=pcent / | tail -1 | tr -dc '0-9')
memoria=$(free | awk '/^Mem:/ {printf "%d", $3 / $2 * 100}')
carga=$(cut -d' ' -f1 /proc/loadavg)
pendientes=$(apt list --upgradable 2>/dev/null | grep -c upgradable || true)
reinicio=false; [[ -f /var/run/reboot-required ]] && reinicio=true

jq -n \
  --arg hostname "$(hostname)" \
  --arg sistema "$PRETTY_NAME" \
  --arg kernel "$(uname -r)" \
  --argjson uptime "$(cut -d. -f1 /proc/uptime)" \
  --argjson disco "$disco" \
  --argjson memoria "$memoria" \
  --argjson carga "$carga" \
  --argjson pendientes "$pendientes" \
  --argjson reinicio "$reinicio" \
  '{hostname: $hostname, sistema: $sistema, kernel: $kernel, uptime_segundos: $uptime,
    disco_uso_pct: $disco, memoria_uso_pct: $memoria, carga_1m: $carga,
    actualizaciones_pendientes: $pendientes, reinicio_requerido: $reinicio}'
```

## Entrega final
Release `heimdall-v1.0.0` · Los 3 equipos reportando · Una demo de 3 minutos grabada
(o escrita en el README) explicando el sistema como si fuera una entrevista.
