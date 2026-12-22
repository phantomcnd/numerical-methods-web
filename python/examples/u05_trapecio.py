# Regla del trapecio: energía que produce un panel solar en un día
# Potencia P(t) = sen(π·t/12) kW, de t = 0 h (amanecer) a t = 12 h (atardecer)
import math


def P(t):
    return math.sin(math.pi * t / 12)


def trapecio(f, a, b, n):
    h = (b - a) / n  # paso 1: ancho de cada tramo
    suma = (f(a) + f(b)) / 2  # paso 2: los extremos cuentan la mitad…
    for i in range(1, n):
        suma = suma + f(a + i * h)  # …y los puntos interiores, completos
    return h * suma  # paso 3: multiplicar por el ancho


print("con 6 tramos:", trapecio(P, 0, 12, 6), "kWh")
print("con 12 tramos:", trapecio(P, 0, 12, 12), "kWh")
print("valor exacto:", 24 / math.pi, "kWh")
