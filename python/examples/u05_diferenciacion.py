# Diferenciación numérica: ¿qué tan rápido sube la potencia del panel a las 4 h?
# P(t) = sen(π·t/12) kW. La respuesta exacta es (π/12)·cos(π/3) ≈ 0.1309 kW por hora
import math


def P(t):
    return math.sin(math.pi * t / 12)


def adelante(f, x, h):
    return (f(x + h) - f(x)) / h  # paso 1: pendiente hacia adelante


def atras(f, x, h):
    return (f(x) - f(x - h)) / h  # paso 2: pendiente hacia atrás


def central(f, x, h):
    return (f(x + h) - f(x - h)) / (2 * h)  # paso 3: un punto a cada lado


print("h      adelante    atrás       central")
for h in [2, 1, 0.1]:
    print(f"{h:<6} {adelante(P, 4, h):.8f}  {atras(P, 4, h):.8f}  {central(P, 4, h):.8f}")
print(f"exacta: {math.pi / 12 * math.cos(math.pi / 3):.8f}")
