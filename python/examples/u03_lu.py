# Factorización LU: factorizar A una vez y resolver para varios b
#   A = [[4, -2, 1], [-2, 5, -2], [1, -2, 4]]


def factorizar_lu(A):
    n = len(A)
    L = []
    for i in range(n):
        L.append([0] * n)
        L[i][i] = 1  # L empieza como la identidad
    U = [list(fila) for fila in A]  # U empieza como una copia de A
    for k in range(n - 1):  # paso 1: la misma eliminación de Gauss…
        for i in range(k + 1, n):
            factor = U[i][k] / U[k][k]
            L[i][k] = factor  # paso 2: …pero guardando cada factor en L
            for j in range(k, n):
                U[i][j] = U[i][j] - factor * U[k][j]
    return L, U


def resolver_lu(L, U, b):
    n = len(b)
    y = [0] * n
    for i in range(n):  # paso 3: L·y = b, de arriba hacia abajo
        suma = 0
        for j in range(i):
            suma = suma + L[i][j] * y[j]
        y[i] = b[i] - suma
    x = [0] * n
    for i in range(n - 1, -1, -1):  # paso 4: U·x = y, de abajo hacia arriba
        suma = 0
        for j in range(i + 1, n):
            suma = suma + U[i][j] * x[j]
        x[i] = (y[i] - suma) / U[i][i]
    return x


A = [[4, -2, 1], [-2, 5, -2], [1, -2, 4]]
L, U = factorizar_lu(A)  # el trabajo pesado, una sola vez
print("con b = [11, -18, 17]:", resolver_lu(L, U, [11, -18, 17]))
print("con b = [3, 1, 3]:    ", resolver_lu(L, U, [3, 1, 3]))
