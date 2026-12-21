# Método de Newton-Raphson: raíz de f(x) = x³ + 4x² - 10 empezando en x = 2


def newton_raphson(f, derivada, x, tolerancia):
    cambio = tolerancia + 1
    while cambio > tolerancia:  # ¿todavía se mueve mucho?
        x_nuevo = x - f(x) / derivada(x)  # pasos 1 y 2: seguir la tangente hasta el cero
        cambio = abs(x_nuevo - x)  # paso 3: cuánto se movió
        x = x_nuevo
    return x


def f(x):
    return x**3 + 4 * x**2 - 10


def derivada(x):  # pendiente de f en cada punto
    return 3 * x**2 + 8 * x


raiz = newton_raphson(f, derivada, 2, 0.001)
print("raíz aproximada:", raiz)
