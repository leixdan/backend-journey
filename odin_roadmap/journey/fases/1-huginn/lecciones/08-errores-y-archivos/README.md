# 08 · Errores y archivos

> Huginn · Semana 2 · ⏱️ 60 min

## 🎯 Objetivos

- Manejar excepciones con `try/except/else/finally` y lanzar las tuyas
- Crear excepciones propias del dominio
- Leer y escribir archivos con `pathlib` y `with`
- Serializar a JSON y CSV
- Probar código que usa archivos con la fixture `tmp_path`

## 📖 Teoría

### Excepciones

```python
try:
    monto = float(texto)
except ValueError:
    print(f"'{texto}' no es un número")
else:
    print("Se ejecuta solo si NO hubo error")
finally:
    print("Se ejecuta SIEMPRE (limpieza)")
```

**Reglas profesionales**

1. Captura excepciones **específicas** (`ValueError`, `FileNotFoundError`), nunca un
   `except:` desnudo; `except Exception` solo en el borde más externo de la app.
2. No silencies errores (`except: pass`). Si capturas algo, haz algo útil con eso.
3. Lanza errores con mensajes que ayuden: `raise ValueError(f"Monto inválido: {monto}")`.
4. Encadena con `raise NuevoError(...) from error` para conservar la causa original.

### Excepciones propias

```python
class DraupnirError(Exception):
    """Error base de la aplicación."""

class ArchivoCorruptoError(DraupnirError):
    pass
```

Así la CLI puede capturar `DraupnirError` y mostrar un mensaje limpio, sin traceback.

### pathlib + with

```python
from pathlib import Path

ruta = Path.home() / ".draupnir" / "gastos.json"   # el / une rutas
ruta.parent.mkdir(parents=True, exist_ok=True)
ruta.exists(); ruta.suffix; ruta.name; ruta.stem

texto = ruta.read_text(encoding="utf-8")
ruta.write_text("hola", encoding="utf-8")

with ruta.open("a", encoding="utf-8") as f:       # 'with' cierra el archivo aunque haya error
    f.write("línea\n")
```

### JSON y CSV

```python
import json
datos = json.loads(ruta.read_text(encoding="utf-8"))
ruta.write_text(json.dumps(datos, indent=2, ensure_ascii=False), encoding="utf-8")

import csv
with ruta.open("w", newline="", encoding="utf-8") as f:
    escritor = csv.DictWriter(f, fieldnames=["monto", "categoria"])
    escritor.writeheader()
    escritor.writerows(filas)
```

### Escritura segura (atómica)

Si el programa muere a mitad de un `write`, puedes corromper el archivo. Patrón seguro:
escribe en un temporal y luego **reemplaza** (`Path.replace` es atómico en Linux).

### Probar con archivos: `tmp_path`

```python
def test_guardar_y_cargar(tmp_path):
    ruta = tmp_path / "gastos.json"     # carpeta temporal única por test
    guardar(ruta, [{"monto": 10}])
    assert cargar(ruta) == [{"monto": 10}]
```

## 🧱 Legos

```bash
uv run python lego/archivos.py
```

## 🏋️ Ejercicio incremental

En `practica/ejercicio.py` (tests en `practica/test_ejercicio.py`):

- 🟢 **Base**
  - `class ArchivoCorruptoError(Exception)`
  - `cargar_gastos(ruta: Path) -> list[dict]` → lista vacía si el archivo no existe;
    `ArchivoCorruptoError` si el JSON es inválido.
  - `guardar_gastos(ruta: Path, gastos: list[dict]) -> None` → crea las carpetas si
    hace falta y escribe de forma atómica.
- 🟡 **Reto** — `exportar_csv(ruta, gastos)` e `importar_csv(ruta) -> list[dict]` (con
  `monto` convertido a `float`).
- 🔴 **Extra** — Si el JSON está corrupto, haz una copia `gastos.json.corrupto-<fecha>`
  antes de lanzar el error.

## ✅ Checklist "lo domino"

- [ ] Uso `try/except/else/finally` y capturo excepciones específicas
- [ ] Creo jerarquías de excepciones propias y uso `raise ... from ...`
- [ ] Leo y escribo archivos con `pathlib` y `with`
- [ ] Serializo y deserializo JSON y CSV
- [ ] Pruebo código con archivos usando `tmp_path`

## 🔗 Para profundizar

- [Errores y excepciones (tutorial oficial)](https://docs.python.org/es/3/tutorial/errors.html)
- [pathlib](https://docs.python.org/es/3/library/pathlib.html)
