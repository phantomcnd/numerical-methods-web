# Polinomio de Taylor de cos(x) alrededor de 0, evaluado en x = π/3 (cos(π/3) = 0.5)
import math


def taylor_cos(x, terminos):
    suma = 0.0
    for k in range(terminos):
        signo = (-1) ** k  # paso 1: los signos se alternan: +, −, +, ...
        termino = x ** (2 * k) / math.factorial(2 * k)  # paso 2: solo potencias pares
        suma = suma + signo * termino  # paso 3: acumular
    return suma


x = math.pi / 3
for terminos in range(1, 6):
    aprox = taylor_cos(x, terminos)
    grado = 2 * (terminos - 1)
    print(f"grado {grado}: {aprox:.6f}   error {abs(aprox - 0.5):.1e}")
