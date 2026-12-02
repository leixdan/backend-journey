# ✅ Checklist de revisión

## Corrección
- [ ] Cumple todos los criterios de aceptación del issue
- [ ] Maneja entradas vacías, nulas, límites y duplicados
- [ ] Los errores devuelven el código HTTP correcto

## Seguridad
- [ ] Todo el SQL está parametrizado
- [ ] Sin secretos en el código, los logs ni el historial
- [ ] Los endpoints que escriben requieren autenticación
- [ ] No se devuelven campos sensibles (hashes, keys)

## Diseño
- [ ] Cada cosa está en su capa (router / servicio / repositorio)
- [ ] Sin duplicación evidente
- [ ] Las funciones hacen una sola cosa

## Tests
- [ ] Hay tests del camino feliz y de los errores principales
- [ ] Los tests son independientes y legibles
- [ ] Si arregla un bug, hay un test de regresión

## Legibilidad
- [ ] Los nombres explican la intención
- [ ] Sin números mágicos
- [ ] Los comentarios explican el *porqué*, no el *qué*

## Operación
- [ ] Migración incluida y reversible (si cambia el esquema)
- [ ] `.env.example` y README actualizados (si cambia la configuración)
- [ ] Los scripts Bash pasan shellcheck
