# Integral intuitiva: área bajo f(x) = x² entre 0 y 2 sumando rectángulos


def f(x):
    return x * x


def area_rectangulos(f, a, b, n):
    ancho = (b - a) / n  # paso 1: ancho de cada rectángulo
    area = 0
    for i in range(n):
        x = a + i * ancho  # paso 2: borde izquierdo del rectángulo i
        area = area + f(x) * ancho  # paso 3: alto × ancho, y sumar
    return area


for n in [2, 4, 8, 100, 1000]:
    print(f"{n:5} rectángulos: área = {area_rectangulos(f, 0, 2, n):.4f}")
print("valor exacto: 8/3 =", round(8 / 3, 4))
