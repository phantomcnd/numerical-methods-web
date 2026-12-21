# Gauss-Jordan: llevar la matriz hasta la identidad; la solución queda en b
#    4x - 2y +  z =  11
#   -2x + 5y - 2z = -18
#     x - 2y + 4z =  17


def gauss_jordan(A, b):
    n = len(b)
    for k in range(n):  # paso 1: columna del pivote A[k][k]
        pivote = A[k][k]
        for j in range(n):
            A[k][j] = A[k][j] / pivote  # paso 2: el pivote se vuelve 1
        b[k] = b[k] / pivote
        for i in range(n):  # paso 3: cada otra fila, arriba Y abajo
            if i != k:
                factor = A[i][k]
                for j in range(n):
                    A[i][j] = A[i][j] - factor * A[k][j]  # paso 4: aparece un cero
                b[i] = b[i] - factor * b[k]
    return b  # paso 5: A ya es la identidad, b es la solución


A = [[4, -2, 1], [-2, 5, -2], [1, -2, 4]]
b = [11, -18, 17]
print("solución [x, y, z]:", gauss_jordan(A, b))
