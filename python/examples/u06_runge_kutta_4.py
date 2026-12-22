# Runge-Kutta de orden 4: cuatro pendientes por paso, con pesos 1, 2, 2, 1
# Café: T' = -0.1·(T - 20). Solución exacta: T = 20 + 70·e^(-0.1·t)
import math


def f(t, T):
    return -0.1 * (T - 20)


def rk4(f, t, y, h, pasos):
    for _ in range(pasos):
        k1 = f(t, y)  # paso 1: al inicio
        k2 = f(t + h / 2, y + h / 2 * k1)  # paso 2: a la mitad, con k1
        k3 = f(t + h / 2, y + h / 2 * k2)  # paso 3: a la mitad otra vez, con k2
        k4 = f(t + h, y + h * k3)  # paso 4: al final, con k3
        y = y + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6  # paso 5: promedio con pesos
        t = t + h
        print(f"t = {t:g} min: T = {y:.4f} °C   (exacta: {20 + 70 * math.exp(-0.1 * t):.4f})")
    return y


rk4(f, 0, 90, 2, 5)
