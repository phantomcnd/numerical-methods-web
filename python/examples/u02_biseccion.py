# Método de la bisección: raíz de f(x) = x³ + 4x² - 10 en [1, 2]


def biseccion(f, a, b, tolerancia):
    tramo = b - a  # paso 4: tamaño del intervalo
    while tramo > tolerancia:  # ¿ya es suficientemente pequeño?
        c = (a + b) / 2  # paso 1: punto medio
        if f(a) * f(c) < 0:  # pasos 2 y 3: ¿cambio de signo a la izquierda?
            b = c  # sí: quedarse con [a, c]
        else:
            a = c  # no: quedarse con [c, b]
        tramo = b - a  # paso 4: nuevo tamaño
    return (a + b) / 2


def f(x):
    return x**3 + 4 * x**2 - 10


raiz = biseccion(f, 1, 2, 0.001)
print("raíz aproximada:", raiz)
