"""Especificación del ejercicio 08 (nivel base)."""

import pytest

from ejercicio import ArchivoCorruptoError, cargar_gastos, guardar_gastos


def test_cargar_archivo_inexistente_devuelve_lista_vacia(tmp_path):
    assert cargar_gastos(tmp_path / "no-existe.json") == []


def test_guardar_y_cargar_ida_y_vuelta(tmp_path):
    ruta = tmp_path / "gastos.json"
    gastos = [{"monto": 99.5, "categoria": "ocio", "descripcion": "Película"}]
    guardar_gastos(ruta, gastos)
    assert cargar_gastos(ruta) == gastos


def test_guardar_crea_carpetas_intermedias(tmp_path):
    ruta = tmp_path / "a" / "b" / "gastos.json"
    guardar_gastos(ruta, [])
    assert ruta.exists()


def test_guardar_no_deja_temporales(tmp_path):
    ruta = tmp_path / "gastos.json"
    guardar_gastos(ruta, [{"monto": 1}])
    assert [p.name for p in tmp_path.iterdir()] == ["gastos.json"]


def test_json_corrupto_lanza_error_propio(tmp_path):
    ruta = tmp_path / "gastos.json"
    ruta.write_text("{roto", encoding="utf-8")
    with pytest.raises(ArchivoCorruptoError):
        cargar_gastos(ruta)
