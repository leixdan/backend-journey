"""Lego 05.2 — Control de flujo: if, for, while, match."""


def estado_temperatura(grados: float) -> str:
    if grados > 30:
        return "calor"
    elif grados > 15:
        return "templado"
    return "frío"


for t in [35, 20, 5]:
    print(f"{t}°C -> {estado_temperatura(t)}")

# for + continue + break
for i in range(1, 10):
    if i % 2 == 0:
        continue  # ignora pares
    if i > 7:
        break  # deja de buscar
    print("impar:", i)

# while con contador
saldo = 1000
meses = 0
while saldo < 1500:
    saldo *= 1.05
    meses += 1
print(f"Con 5% mensual llegas a 1500 en {meses} meses (saldo={saldo:.2f})")


# match
def ejecutar(comando: str) -> str:
    match comando.split():
        case ["agregar", *palabras]:
            return f"Agregando: {' '.join(palabras)}"
        case ["listar" | "ls"]:
            return "Listando…"
        case _:
            return f"Comando desconocido: {comando!r}"


for c in ["agregar comprar pan", "ls", "volar"]:
    print(ejecutar(c))
