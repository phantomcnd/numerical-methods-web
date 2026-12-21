# Método de la secante: raíz de f(x) = x³ + 4x² - 10 empezando con x0 = 1 y x1 = 2


def secante(f, x0, x1, tolerancia):
    cambio = abs(x1 - x0)
    while cambio > tolerancia:  # ¿todavía se mueve mucho?
        x2 = x1 - f(x1) * (x1 - x0) / (f(x1) - f(x0))  # paso 1: donde la recta cruza el cero
        cambio = abs(x2 - x1)  # paso 2: cuánto se movió
        x0 = x1  # paso 3: olvidar el punto más viejo
        x1 = x2
    return x1


def f(x):
    return x**3 + 4 * x**2 - 10


raiz = secante(f, 1, 2, 0.001)
print("raíz aproximada:", raiz)
