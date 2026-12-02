# 30 · Tests de integración

> Bifröst · Semana 8 · ⏱️ 60 min

## 🎯 Objetivos

- Distinguir tests unitarios, de integración y de punta a punta
- Probar contra **PostgreSQL real** (no SQLite) con aislamiento por test
- Organizar fixtures en `conftest.py` y crear datos de prueba con *factories*
- Medir cobertura y decidir qué vale la pena probar

## 📖 Teoría

### La pirámide de tests

```text
        /\         E2E: pocos, lentos, frágiles (navegador, sistema completo)
       /  \
      /----\       Integración: API + base de datos real
     /      \
    /--------\     Unitarios: muchos, rápidos (servicios y esquemas sin BD)
```

### ¿Por qué PostgreSQL y no SQLite en los tests?

SQLite es genial para legos, pero se comporta distinto: tipos, `FOR UPDATE`, `ILIKE`,
restricciones, fechas. Un test que pasa en SQLite y falla en producción es peor que no
tener test. **Prueba con el mismo motor que usas en producción.**

### Aislamiento: cada test en una transacción que se revierte

```text
sesión de pytest:  crear esquema una vez
  test 1:  BEGIN → (el test hace commits = savepoints) → ROLLBACK   ← la base queda limpia
  test 2:  BEGIN → ...                                  → ROLLBACK
```

Es rápido (no recrea tablas) y cada test empieza con la base vacía. SQLAlchemy 2 lo soporta
con `join_transaction_mode="create_savepoint"`.

### Factories: datos de prueba legibles

```python
def crear_libro(session, **cambios) -> Libro:
    datos = {"titulo": f"Libro {uuid4().hex[:6]}", "anio": 2000, "ejemplares": 1} | cambios
    libro = Libro(**datos)
    session.add(libro)
    session.flush()
    return libro

def test_prestar_ultimo_ejemplar(session, cliente_autenticado):
    libro = crear_libro(session, ejemplares=1)     # solo importa lo relevante al test
    ...
```

### ¿Qué probar? Prioriza

1. Reglas de negocio (servicios) → unitarios.
2. Cada endpoint: camino feliz + errores principales → integración.
3. Lo que ya se rompió una vez → test de regresión **antes** de arreglarlo.
4. No pruebes el framework (que FastAPI devuelva JSON) ni getters triviales.

## 🧱 Legos

`lego/conftest.py` es la **plantilla** de fixtures para tu proyecto (PostgreSQL, sesión con
rollback, cliente con `dependency_overrides`, cliente autenticado y factories). Cópiala a
`bifrost-api/tests/conftest.py` y ajusta los imports.

```bash
createdb bifrost_test
export TEST_DATABASE_URL="postgresql+psycopg:///bifrost_test"
uv run pytest -v --cov=bifrost --cov-report=term-missing
```

## 🏋️ Ejercicio incremental — Hito 3

- 🟢 **Base**
  1. `tests/unit/` (servicios y esquemas) y `tests/integracion/` (API + PostgreSQL).
  2. `conftest.py` basado en el lego; todos los tests de integración usan `bifrost_test`.
  3. Tests de integración para préstamos: éxito, sin ejemplares (409), devolución tarde → multa.
  4. Cobertura ≥ 80 %.
- 🟡 **Reto** — Marca los tests de integración con `@pytest.mark.integracion` y permite
  correr solo los unitarios: `pytest -m "not integracion"`.
- 🔴 **Extra** — Un test de concurrencia: dos hilos intentan prestar el último ejemplar; solo
  uno debe lograrlo.

## ✅ Checklist "lo domino"

- [ ] Explico la pirámide de tests y dónde va cada tipo
- [ ] Pruebo contra PostgreSQL real con rollback por test
- [ ] Uso fixtures en `conftest.py` y factories para datos de prueba
- [ ] Interpreto el reporte de cobertura y decido qué falta

## 🔗 Para profundizar

- [SQLAlchemy: unir una sesión a una transacción externa (recetas de tests)](https://docs.sqlalchemy.org/en/20/orm/session_transaction.html#joining-a-session-into-an-external-transaction-such-as-for-test-suites)
- [pytest: fixtures](https://docs.pytest.org/en/stable/how-to/fixtures.html)
