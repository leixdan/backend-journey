"""Lego 05.1 — Tipos básicos, conversión y f-strings."""

edad: int = 30
precio: float = 1234.5
nombre: str = "  daniel  "
activo: bool = True
apodo: str | None = None

print(f"{type(edad)=}, {type(precio)=}, {type(apodo)=}")

# Conversión
print(int("42") + 1, float("3.5") * 2, str(10) + "0")

# Operaciones
print(f"7 // 2 = {7 // 2},  7 % 2 = {7 % 2},  2 ** 10 = {2**10}")

# Strings
limpio = nombre.strip().title()
print(f"'{nombre}' -> '{limpio}'")
print("a,b,c".split(","), " | ".join(["x", "y", "z"]))

# Formato de números
print(f"Precio: ${precio:,.2f}")
print(f"Porcentaje: {0.4567:.1%}")
print(f"|{'izq':<8}|{'centro':^8}|{'der':>8}|")

# Truthy / falsy
for valor in [0, 1, "", "texto", [], [0], None]:
    print(f"{valor!r:>8} es {'truthy' if valor else 'falsy'}")
