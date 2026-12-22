# Regresión lineal por mínimos cuadrados: la recta que mejor sigue datos con ruido
# x: horas de estudio, y: puntos que subió la nota de un examen de práctica


def recta(xs, ys):
    n = len(xs)
    sx, sy = sum(xs), sum(ys)  # paso 1: las cuatro sumas
    sxy = sum(x * y for x, y in zip(xs, ys, strict=True))
    sxx = sum(x * x for x in xs)
    a1 = (n * sxy - sx * sy) / (n * sxx - sx**2)  # paso 2: pendiente
    a0 = sy / n - a1 * sx / n  # paso 3: la recta pasa por el punto promedio
    return a0, a1


def r_cuadrado(xs, ys, a0, a1):
    media = sum(ys) / len(ys)
    st = sum((y - media) ** 2 for y in ys)  # variación total de los datos
    sr = sum((y - a0 - a1 * x) ** 2 for x, y in zip(xs, ys, strict=True))  # lo no explicado
    return (st - sr) / st


xs = [1, 2, 3, 4, 5, 6, 7]
ys = [0.5, 2.5, 2.0, 4.0, 3.5, 6.0, 5.5]
a0, a1 = recta(xs, ys)
print(f"y = {a0:.4f} + {a1:.4f}·x")
print(f"r² = {r_cuadrado(xs, ys, a0, a1):.4f}")
print(f"con 8 horas: {a0 + a1 * 8:.2f} puntos")
