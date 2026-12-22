# Derivada intuitiva: la pendiente de f(x) = x² en x = 1, acercando un segundo punto


def f(x):
    return x * x


def pendiente(f, x, h):
    subida = f(x + h) - f(x)  # paso 1: cuánto sube la función
    avance = h  # paso 2: cuánto avanzamos en x
    return subida / avance  # paso 3: pendiente = subida / avance


for h in [1, 0.5, 0.1, 0.01, 0.001]:  # paso 4: acercar el segundo punto
    print(f"h = {h:<6} pendiente = {pendiente(f, 1, h):.4f}")
