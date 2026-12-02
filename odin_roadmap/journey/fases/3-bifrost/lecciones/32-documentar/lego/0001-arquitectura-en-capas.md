# ADR 0001: Organizar la API en capas router → servicio → repositorio

- **Estado:** Aceptado
- **Fecha:** 2027-01-14

## Contexto

La API crecerá de libros a socios, préstamos, multas y reportes. Con todo en los routers,
las reglas de negocio (disponibilidad, multas) quedarían mezcladas con HTTP y SQL, serían
difíciles de probar y no se podrían reutilizar desde otra interfaz (CLI, tareas programadas).

## Decisión

Separar el código en cuatro capas con dependencias en un solo sentido:
`api/` (HTTP) → `servicios/` (reglas, errores de dominio) → `repositorios/` (SQLAlchemy) → `modelos/`.
Los servicios no importan nada de FastAPI.

## Alternativas consideradas

- **Todo en los routers** — más rápido al inicio, pero acopla HTTP, negocio y datos.
- **Arquitectura hexagonal completa** (puertos y adaptadores) — más flexible, pero excesiva
  para el tamaño del proyecto y para el objetivo de aprendizaje.

## Consecuencias

- ✅ Los servicios se prueban sin HTTP; los routers quedan delgados.
- ✅ Cambiar la persistencia afecta solo a los repositorios.
- ⚠️ Más archivos y algo de código "de paso" en los casos triviales.
