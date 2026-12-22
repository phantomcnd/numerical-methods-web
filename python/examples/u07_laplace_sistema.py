# Ecuación de Laplace como sistema de ecuaciones: 9 incógnitas, 9 ecuaciones
# Placa con bordes arriba 100 °C, abajo 0 °C, izquierda 75 °C, derecha 50 °C
ARRIBA, ABAJO, IZQUIERDA, DERECHA, N = 100, 0, 75, 50, 3


def borde(i, j):  # temperatura conocida fuera de la malla interior
    return ARRIBA if i < 0 else ABAJO if i >= N else IZQUIERDA if j < 0 else DERECHA


def armar_sistema():
    A = [[0] * (N * N) for _ in range(N * N)]
    b = [0] * (N * N)
    for i in range(N):
        for j in range(N):
            k = i * N + j  # paso 1: numerar los puntos de izquierda a derecha, de arriba abajo
            A[k][k] = 4  # paso 2: 4·T_centro − (vecinos) = 0
            for vi, vj in ((i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)):
                if 0 <= vi < N and 0 <= vj < N:
                    A[k][vi * N + vj] = -1
                else:
                    b[k] = b[k] + borde(vi, vj)  # paso 3: lo conocido pasa al lado derecho
    return A, b


def resolver(A, b):  # paso 4: eliminación de Gauss (Unidad 3)
    n = len(b)
    for k in range(n - 1):
        for i in range(k + 1, n):
            factor = A[i][k] / A[k][k]
            for j in range(k, n):
                A[i][j] = A[i][j] - factor * A[k][j]
            b[i] = b[i] - factor * b[k]
    x = [0] * n
    for i in range(n - 1, -1, -1):
        x[i] = (b[i] - sum(A[i][j] * x[j] for j in range(i + 1, n))) / A[i][i]
    return x


T = resolver(*armar_sistema())
for i in range(N):
    print([round(t, 2) for t in T[i * N : (i + 1) * N]])
