# Regresión polinomial: la parábola que mejor sigue los datos (ecuaciones normales)
# x: segundos desde que un auto arranca, y: metros recorridos (medidos con ruido)


def ecuaciones_normales(xs, ys, grado):
    m = grado + 1
    A = [[sum(x ** (j + k) for x in xs) for k in range(m)] for j in range(m)]  # paso 1
    b = [sum(x**j * y for x, y in zip(xs, ys, strict=True)) for j in range(m)]  # paso 2
    return A, b


def resolver(A, b):  # paso 3: eliminación de Gauss (Unidad 3)
    n = len(b)
    for k in range(n - 1):
        for i in range(k + 1, n):
            factor = A[i][k] / A[k][k]
            for j in range(k, n):
                A[i][j] = A[i][j] - factor * A[k][j]
            b[i] = b[i] - factor * b[k]
    a = [0] * n
    for i in range(n - 1, -1, -1):
        a[i] = (b[i] - sum(A[i][j] * a[j] for j in range(i + 1, n))) / A[i][i]
    return a


xs = [0, 1, 2, 3, 4, 5]
ys = [2.1, 7.7, 13.6, 27.2, 40.9, 61.1]
a = resolver(*ecuaciones_normales(xs, ys, 2))
print(f"y = {a[0]:.4f} + {a[1]:.4f}·x + {a[2]:.4f}·x²")
print(f"a los 6 s: {a[0] + a[1] * 6 + a[2] * 36:.2f} m")
