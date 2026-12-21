# Método de la falsa posición: raíz de f(x) = x³ + 4x² - 10 en [1, 2]


def falsa_posicion(f, a, b, tolerancia):
    c = a
    cambio = b - a
    while cambio > tolerancia:  # ¿todavía se mueve mucho?
        c_anterior = c
        c = b - f(b) * (a - b) / (f(a) - f(b))  # paso 1: donde la recta cruza el cero
        if f(a) * f(c) < 0:  # pasos 2 y 3: ¿cambio de signo a la izquierda?
            b = c  # sí: quedarse con [a, c]
        else:
            a = c  # no: quedarse con [c, b]
        cambio = abs(c - c_anterior)  # paso 4: cuánto se movió c
    return c


def f(x):
    return x**3 + 4 * x**2 - 10


raiz = falsa_posicion(f, 1, 2, 0.001)
print("raíz aproximada:", raiz)
