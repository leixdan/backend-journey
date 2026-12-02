"""Especificación del ejercicio 07 (nivel base)."""

import pytest

from ejercicio import filtrar_por_categoria, top_n, total, totales_por_categoria


@pytest.fixture
def gastos():
    return [
        {"monto": 250.5, "categoria": "comida", "fecha": "2026-12-03"},
        {"monto": 1200.0, "categoria": "servicios", "fecha": "2026-12-01"},
        {"monto": 89.0, "categoria": "transporte", "fecha": "2026-12-03"},
        {"monto": 430.0, "categoria": "comida", "fecha": "2026-11-28"},
    ]


def test_total(gastos):
    assert total(gastos) == pytest.approx(1969.5)


def test_total_lista_vacia():
    assert total([]) == 0


def test_filtrar_por_categoria(gastos):
    resultado = filtrar_por_categoria(gastos, "comida")
    assert len(resultado) == 2
    assert all(g["categoria"] == "comida" for g in resultado)


def test_filtrar_no_modifica_original(gastos):
    filtrar_por_categoria(gastos, "comida")
    assert len(gastos) == 4


def test_totales_por_categoria(gastos):
    assert totales_por_categoria(gastos) == {
        "comida": pytest.approx(680.5),
        "servicios": 1200.0,
        "transporte": 89.0,
    }


def test_top_n(gastos):
    resultado = top_n(gastos, 2)
    assert [g["monto"] for g in resultado] == [1200.0, 430.0]


def test_top_n_mayor_que_lista(gastos):
    assert len(top_n(gastos, 10)) == 4
