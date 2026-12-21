# Método del punto fijo: raíz de x³ + 4x² - 10 = 0 escrita como x = g(x)
import math


def punto_fijo(g, x, tolerancia):
    cambio = tolerancia + 1
    while cambio > tolerancia:  # ¿todavía se mueve mucho?
        x_nuevo = g(x)  # paso 1: aplicar g
        cambio = abs(x_nuevo - x)  # paso 2: cuánto se movió
        x = x_nuevo  # paso 3: el resultado es la nueva entrada
    return x


def g(x):  # paso 0: despeje de x³ + 4x² - 10 = 0
    return math.sqrt(10 / (4 + x))


raiz = punto_fijo(g, 1.5, 0.001)
print("raíz aproximada:", raiz)
