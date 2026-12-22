# Trazador lineal: unir cada par de puntos vecinos con una recta
# Datos: (0, 1), (1, 3), (2, 3), (3, 7)


def trazador_lineal(xs, ys, x):
    for i in range(len(xs) - 1):
        if xs[i] <= x <= xs[i + 1]:  # paso 1: buscar el tramo que contiene a x
            pendiente = (ys[i + 1] - ys[i]) / (xs[i + 1] - xs[i])  # paso 2: la pendiente
            return ys[i] + pendiente * (x - xs[i])  # paso 3: avanzar por la recta
    raise ValueError("x está fuera de los datos: no se puede interpolar")


xs = [0, 1, 2, 3]
ys = [1, 3, 3, 7]
for x in [0.5, 1.5, 2.5]:
    print(f"S({x}) =", trazador_lineal(xs, ys, x))
