# Polinomio de Lagrange: sumar un "interruptor" por cada punto
# Datos: (0, 1), (1, 3), (2, 3), (3, 7)


def base(xs, i, x):
    L = 1
    for j in range(len(xs)):
        if j != i:  # paso 1: un factor por cada OTRO punto (vale 0 en x_j, 1 en x_i)
            L = L * (x - xs[j]) / (xs[i] - xs[j])
    return L


def lagrange(xs, ys, x):
    total = 0
    for i in range(len(xs)):
        total = total + ys[i] * base(xs, i, x)  # paso 2: sumar y_i · L_i(x)
    return total


xs = [0, 1, 2, 3]
ys = [1, 3, 3, 7]
print("L_i(1.5):", [base(xs, i, 1.5) for i in range(len(xs))])
print("p(1.5) =", lagrange(xs, ys, 1.5))
