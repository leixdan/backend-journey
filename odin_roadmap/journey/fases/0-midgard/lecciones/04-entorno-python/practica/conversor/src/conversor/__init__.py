
import sys

def celsius_a_fahrenheit(c: float) -> float:
    return (c * 9 / 5) + 32
    
def fahrenheit_a_celsius(f: float) -> float:
    return (f - 32) * 5 /9


def main() -> None:
    grados_input = float(sys.argv[1]) #if len(sys.argv) > 1 else "")
    medida = (sys.argv[2] if len(sys.argv) > 2 else "").strip().title()

    match medida.upper():
        case "C":
            resultado = celsius_a_fahrenheit(grados_input)
            print(resultado)
        case "F":
            resultado = fahrenheit_a_celsius(grados_input)
            print(resultado)           
