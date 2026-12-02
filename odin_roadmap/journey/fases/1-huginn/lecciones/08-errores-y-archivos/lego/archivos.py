"""Lego 08 — Excepciones propias, pathlib, JSON y escritura atómica."""

import json
import tempfile
from pathlib import Path


class AlmacenError(Exception):
    """Error base del almacén."""


class ArchivoCorruptoError(AlmacenError):
    """El archivo existe pero su contenido no es JSON válido."""


def cargar(ruta: Path) -> list[dict]:
    if not ruta.exists():
        return []
    try:
        return json.loads(ruta.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        raise ArchivoCorruptoError(f"No pude leer {ruta}: JSON inválido") from error


def guardar(ruta: Path, datos: list[dict]) -> None:
    """Escritura atómica: escribe en un temporal y luego lo renombra."""
    ruta.parent.mkdir(parents=True, exist_ok=True)
    temporal = ruta.with_suffix(ruta.suffix + ".tmp")
    temporal.write_text(json.dumps(datos, indent=2, ensure_ascii=False), encoding="utf-8")
    temporal.replace(ruta)


def main() -> None:
    with tempfile.TemporaryDirectory() as carpeta:
        ruta = Path(carpeta) / "sub" / "datos.json"

        print("1) Cargar archivo inexistente ->", cargar(ruta))

        guardar(ruta, [{"monto": 250.5, "categoria": "comida", "nota": "¡tacos!"}])
        print("2) Contenido guardado:\n", ruta.read_text(encoding="utf-8"))
        print("3) Cargado ->", cargar(ruta))

        ruta.write_text("{esto no es json", encoding="utf-8")
        try:
            cargar(ruta)
        except AlmacenError as error:  # capturamos la clase base
            print(f"4) Error controlado: {error}")
            print(f"   Causa original: {error.__cause__!r}")
        finally:
            print("5) finally siempre se ejecuta")


if __name__ == "__main__":
    main()
