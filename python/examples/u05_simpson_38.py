# Regla de Simpson 3/8: una cúbica cada tres tramos
# Potencia del panel P(t) = sen(π·t/12) kW, de t = 0 h a t = 12 h
import math


def P(t):
    return math.sin(math.pi * t / 12)


def simpson_38(f, a, b, n):
    if n % 3 != 0:
        raise ValueError("Simpson 3/8 necesita un número de tramos múltiplo de 3")
    h = (b - a) / n  # paso 1: ancho de cada tramo
    suma = f(a) + f(b)
    for i in range(1, n):
        peso = 2 if i % 3 == 0 else 3  # paso 2: pesos 1, 3, 3, 2, 3, 3, 2, …, 3, 1
        suma = suma + peso * f(a + i * h)
    return 3 * h / 8 * suma  # paso 3: multiplicar por 3h/8


print("con 3 tramos:", simpson_38(P, 0, 12, 3), "kWh")
print("con 6 tramos:", simpson_38(P, 0, 12, 6), "kWh")
print("valor exacto:", 24 / math.pi, "kWh")
