# Linealización: ajustar y = a·e^(b·x) usando una recta sobre ln(y)
# x: meses desde el lanzamiento de una app, y: usuarios (en miles)
import math


def recta(xs, ys):  # la misma regresión lineal de la lección anterior
    n = len(xs)
    sx, sy = sum(xs), sum(ys)
    sxy = sum(x * y for x, y in zip(xs, ys, strict=True))
    sxx = sum(x * x for x in xs)
    a1 = (n * sxy - sx * sy) / (n * sxx - sx**2)
    return sy / n - a1 * sx / n, a1


def ajuste_exponencial(xs, ys):
    ln_y = [math.log(y) for y in ys]  # paso 1: transformar los datos
    ln_a, b = recta(xs, ln_y)  # paso 2: recta sobre (x, ln y)
    return math.exp(ln_a), b  # paso 3: deshacer el logaritmo


xs = [0, 1, 2, 3, 4, 5]
ys = [3, 5, 9, 15, 27, 45]
a, b = ajuste_exponencial(xs, ys)
print(f"y = {a:.4f}·e^({b:.4f}·x)")
print(f"mes 6: {a * math.exp(b * 6):.1f} mil usuarios")
