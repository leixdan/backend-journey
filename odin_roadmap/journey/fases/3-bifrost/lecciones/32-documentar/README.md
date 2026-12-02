# 32 · Documentar la API

> Bifröst · Semana 8 · ⏱️ 60 min · 📝 Cierre de Bifröst

## 🎯 Objetivos

- Enriquecer la documentación OpenAPI (tags, descripciones, ejemplos, respuestas de error)
- Escribir un README de proyecto profesional
- Registrar decisiones con ADRs (*Architecture Decision Records*)
- Mantener un CHANGELOG y versionar con SemVer

## 📖 Teoría

### Los 4 niveles de documentación

| Nivel | Para quién | Dónde |
|---|---|---|
| Código | Quien lo mantiene | Nombres claros, docstrings, type hints |
| API | Quien la consume | OpenAPI (`/docs`) |
| Proyecto | Quien llega nuevo | README, `.env.example`, Makefile |
| Decisiones | Tú en 6 meses | ADRs, CHANGELOG |

### OpenAPI más rico

```python
app = FastAPI(
    title="Bifröst API",
    version="1.0.0",
    description="API de la biblioteca. Autentícate en **/auth/token**.",
    openapi_tags=[{"name": "libros", "description": "Catálogo"}],
)

@router.post(
    "",
    summary="Presta un libro",
    responses={409: {"description": "Sin ejemplares disponibles"}},
)
def prestar(...):
    """Crea un préstamo de 14 días si hay ejemplares disponibles."""   # ← aparece en /docs
```

### README de proyecto (estructura)

1. Nombre + una línea de qué es + insignias (CI, cobertura)
2. Captura o ejemplo de uso
3. Requisitos
4. Instalación y ejecución local (copiar y pegar, de verdad)
5. Configuración (tabla de variables de entorno)
6. Tests
7. Arquitectura (diagrama + enlace a los ADRs)
8. Despliegue (en Asgard)

**Prueba de fuego:** clónalo en una carpeta nueva y sigue tu README al pie de la letra. Si
te atoras, el README está incompleto.

### ADR

Documento corto (1 página) que registra **una decisión importante**: contexto, decisión,
alternativas y consecuencias. Se numera y **no se edita**: si cambias de opinión, escribes un
ADR nuevo que reemplaza al anterior. Ejemplos de ADRs para tu proyecto: "Usar arquitectura en
capas", "JWT sin refresh tokens", "PostgreSQL en tests en lugar de SQLite".

### CHANGELOG + SemVer

`MAYOR.MENOR.PARCHE` → `1.4.2`. MAYOR rompe compatibilidad, MENOR agrega funciones,
PARCHE corrige errores. El CHANGELOG sigue el formato *Keep a Changelog*.

## 🧱 Legos

- `lego/adr-plantilla.md` y `lego/0001-arquitectura-en-capas.md` (ejemplo real)
- `lego/CHANGELOG.md` (formato Keep a Changelog)
- `lego/README-plantilla.md`

## 🏋️ Ejercicio incremental — Cierre de Bifröst

- 🟢 **Base**
  1. Tags, summaries, docstrings y `responses` de error en todos los endpoints.
  2. README completo con la plantilla; haz la prueba de fuego en una carpeta limpia.
  3. Dos ADRs: capas y PostgreSQL en tests.
  4. CHANGELOG con la versión `1.0.0`.
  5. PR final y tag `bifrost-v1.0.0`. 🎉
- 🟡 **Reto** — Diagrama de arquitectura en Mermaid dentro del README.
- 🔴 **Extra** — Exporta `openapi.json` y genera un cliente con `openapi-python-client`.

## ✅ Checklist "lo domino"

- [ ] Mi `/docs` explica cada endpoint, sus errores y trae ejemplos
- [ ] Mi README pasa la prueba de fuego
- [ ] Escribo ADRs y sé cuándo vale la pena uno
- [ ] Mantengo un CHANGELOG y aplico SemVer

## 🔗 Para profundizar

- [ADR (adr.github.io)](https://adr.github.io/)
- [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/)
- [Semantic Versioning](https://semver.org/lang/es/)
