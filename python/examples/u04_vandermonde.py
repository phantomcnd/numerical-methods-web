# Polinomio de interpolación con la matriz de Vandermonde
# Datos: (0, 1), (1, 3), (2, 3), (3, 7). Buscamos p(x) = a0 + a1·x + a2·x² + a3·x³


def matriz_vandermonde(xs):
    filas = []
    for x in xs:  # paso 1: una fila por punto…
        filas.append([x**j for j in range(len(xs))])  # …con 1, x, x², x³
    return filas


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


def evaluar(coeficientes, x):
    total = 0
    for j, a in enumerate(coeficientes):  # paso 3: a0 + a1·x + a2·x² + a3·x³
        total = total + a * x**j
    return total


xs = [0, 1, 2, 3]
ys = [1, 3, 3, 7]
coeficientes = resolver(matriz_vandermonde(xs), list(ys))  # paso 2: resolver el sistema
print("coeficientes [a0, a1, a2, a3]:", coeficientes)
print("p(1.5) =", evaluar(coeficientes, 1.5))
