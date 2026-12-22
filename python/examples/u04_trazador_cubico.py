# Trazador cúbico natural: una cúbica por tramo, unidas sin quiebres
# Datos: (0, 1), (1, 3), (2, 3), (3, 7)


def resolver(A, b):  # eliminación de Gauss sin pivoteo (Unidad 3)
    n = len(b)
    for k in range(n - 1):
        for i in range(k + 1, n):
            factor = A[i][k] / A[k][k]
            for j in range(k, n):
                A[i][j] = A[i][j] - factor * A[k][j]
            b[i] = b[i] - factor * b[k]
    x = [0] * n
    for i in range(n - 1, -1, -1):
        suma = sum(A[i][j] * x[j] for j in range(i + 1, n))
        x[i] = (b[i] - suma) / A[i][i]
    return x


def curvaturas(xs, ys, h):
    n = len(h)
    A = [[0] * (n + 1) for _ in range(n + 1)]
    r = [0] * (n + 1)
    A[0][0] = A[n][n] = 1  # paso 1: «natural» = sin curvatura en los extremos (c0 = cn = 0)
    for i in range(1, n):  # paso 2: una ecuación por cada punto interior
        A[i][i - 1], A[i][i], A[i][i + 1] = h[i - 1], 2 * (h[i - 1] + h[i]), h[i]
        r[i] = 3 * ((ys[i + 1] - ys[i]) / h[i] - (ys[i] - ys[i - 1]) / h[i - 1])
    return resolver(A, r)


def trazador_cubico(xs, ys):
    h = [xs[i + 1] - xs[i] for i in range(len(xs) - 1)]
    c = curvaturas(xs, ys, h)
    tramos = []
    for i in range(len(h)):  # paso 3: a, b, c, d de cada tramo
        b = (ys[i + 1] - ys[i]) / h[i] - h[i] * (2 * c[i] + c[i + 1]) / 3
        d = (c[i + 1] - c[i]) / (3 * h[i])
        tramos.append([ys[i], b, c[i], d])
    return tramos


def evaluar(xs, tramos, x):
    for i in range(len(tramos)):
        if xs[i] <= x <= xs[i + 1]:  # paso 4: la cúbica del tramo, con t = x - x_i
            a, b, c, d = tramos[i]
            t = x - xs[i]
            return a + b * t + c * t**2 + d * t**3
    raise ValueError("x está fuera de los datos")


xs = [0, 1, 2, 3]
ys = [1, 3, 3, 7]
tramos = trazador_cubico(xs, ys)
print("tramos [a, b, c, d]:", tramos)
print("S(1.5) =", evaluar(xs, tramos, 1.5))
