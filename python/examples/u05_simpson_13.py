# Regla de Simpson 1/3: una parábola cada dos tramos
# Potencia del panel P(t) = sen(π·t/12) kW, de t = 0 h a t = 12 h
import math


def P(t):
    return math.sin(math.pi * t / 12)


def simpson_13(f, a, b, n):
    if n % 2 != 0:
        raise ValueError("Simpson 1/3 necesita un número PAR de tramos")
    h = (b - a) / n  # paso 1: ancho de cada tramo
    suma = f(a) + f(b)
    for i in range(1, n):
        peso = 4 if i % 2 == 1 else 2  # paso 2: pesos 1, 4, 2, 4, 2, …, 4, 1
        suma = suma + peso * f(a + i * h)
    return h / 3 * suma  # paso 3: multiplicar por h/3


print("con 6 tramos:", simpson_13(P, 0, 12, 6), "kWh")
print("valor exacto:", 24 / math.pi, "kWh")
