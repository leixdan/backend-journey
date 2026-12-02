"""Lego 07 — Colecciones aplicadas a un caso real: gastos."""

from collections import Counter, defaultdict

gastos = [
    {"id": 1, "monto": 250.5, "categoria": "comida", "fecha": "2026-12-03"},
    {"id": 2, "monto": 1200.0, "categoria": "servicios", "fecha": "2026-12-01"},
    {"id": 3, "monto": 89.0, "categoria": "transporte", "fecha": "2026-12-03"},
    {"id": 4, "monto": 430.0, "categoria": "comida", "fecha": "2026-11-28"},
]

# Comprehensions
montos = [g["monto"] for g in gastos]
caros = [g for g in gastos if g["monto"] > 200]
por_id = {g["id"]: g for g in gastos}
categorias = {g["categoria"] for g in gastos}
print(f"{montos=}\n{len(caros)=}\n{por_id[3]['categoria']=}\n{categorias=}")

# Ordenar y resumir
top2 = sorted(gastos, key=lambda g: g["monto"], reverse=True)[:2]
print("Top 2:", [g["id"] for g in top2])
print("Total:", sum(g["monto"] for g in gastos))

# Agrupar
totales: defaultdict[str, float] = defaultdict(float)
for g in gastos:
    totales[g["categoria"]] += g["monto"]
print("Por categoría:", dict(totales))
print("Más frecuente:", Counter(g["categoria"] for g in gastos).most_common(1))

# Filtrar por mes con startswith
diciembre = [g for g in gastos if g["fecha"].startswith("2026-12")]
print("Diciembre:", len(diciembre))

# enumerate, zip, any, all
for i, g in enumerate(sorted(gastos, key=lambda g: g["fecha"]), start=1):
    print(f"{i}. {g['fecha']} {g['categoria']:<11} ${g['monto']:>8,.2f}")
print("¿Alguno > 1000?", any(g["monto"] > 1000 for g in gastos))
print("¿Todos positivos?", all(g["monto"] > 0 for g in gastos))
for nombre, edad in zip(["Odin", "Thor"], [5000, 1500], strict=True):
    print(nombre, edad)

# La trampa de la mutabilidad
a = [1, 2]
b = a
b.append(3)
print(f"{a=} (¡cambió!)  ", f"{a is b=}")
c = a.copy()
c.append(4)
print(f"{a=}  {c=}  {a is c=}")
