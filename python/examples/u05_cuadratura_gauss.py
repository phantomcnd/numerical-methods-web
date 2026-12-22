# Cuadratura de Gauss: pocos puntos, pero elegidos con astucia
# Potencia del panel P(t) = sen(π·t/12) kW, de t = 0 h a t = 12 h
import math


def P(t):
    return math.sin(math.pi * t / 12)


def gauss_2_puntos(f, a, b):
    mitad, centro = (b - a) / 2, (a + b) / 2
    t1 = centro - mitad / math.sqrt(3)  # paso 1: los dos puntos de Gauss…
    t2 = centro + mitad / math.sqrt(3)  # …llevados de [-1, 1] a [a, b]
    return mitad * (f(t1) + f(t2))  # paso 2: los dos pesos valen 1


def gauss_3_puntos(f, a, b):
    mitad, centro = (b - a) / 2, (a + b) / 2
    d = mitad * math.sqrt(3 / 5)  # paso 1: el centro y dos puntos a ±√(3/5)
    return mitad * (5 * f(centro - d) + 8 * f(centro) + 5 * f(centro + d)) / 9  # paso 2


print("Gauss con 2 puntos:", gauss_2_puntos(P, 0, 12), "kWh")
print("Gauss con 3 puntos:", gauss_3_puntos(P, 0, 12), "kWh")
print("valor exacto:      ", 24 / math.pi, "kWh")
