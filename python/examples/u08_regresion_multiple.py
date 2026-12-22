# Regresión lineal múltiple: y = a0 + a1·x1 + a2·x2 con dos variables a la vez
# x1: temperatura sobre 20 °C, x2: milímetros de lluvia, y: helados vendidos (decenas)


def ecuaciones_normales(x1, x2, y):
    filas = [[1] * len(y), x1, x2]  # paso 1: una columna de unos y una por variable
    A = [[sum(p * q for p, q in zip(f, g, strict=True)) for g in filas] for f in filas]  # paso 2
    b = [sum(p * q for p, q in zip(f, y, strict=True)) for f in filas]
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


x1 = [0, 2, 2.5, 1, 4, 7]
x2 = [0, 1, 2, 3, 6, 2]
y = [5, 10, 9, 0, 3, 27]
a0, a1, a2 = resolver(*ecuaciones_normales(x1, x2, y))
print(f"y = {a0:.4f} {a1:+.4f}·x1 {a2:+.4f}·x2")
print(f"5 °C más y 1 mm de lluvia: {a0 + a1 * 5 + a2 * 1:.2f}")
