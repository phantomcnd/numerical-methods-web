# Eliminación de Gauss: resolver 3 ecuaciones con 3 incógnitas
#    4x - 2y +  z =  11
#   -2x + 5y - 2z = -18
#     x - 2y + 4z =  17


def eliminar_adelante(A, b):
    n = len(b)
    for k in range(n - 1):  # paso 1: columna del pivote A[k][k]
        for i in range(k + 1, n):  # paso 2: cada fila de abajo
            factor = A[i][k] / A[k][k]  # paso 3: cuántas veces restar la fila k
            for j in range(k, n):
                A[i][j] = A[i][j] - factor * A[k][j]  # paso 4: restar (aparece un cero)
            b[i] = b[i] - factor * b[k]
    return A, b


def sustituir_atras(A, b):
    n = len(b)
    x = [0] * n
    for i in range(n - 1, -1, -1):  # paso 5: desde la última ecuación hacia arriba
        suma = 0
        for j in range(i + 1, n):
            suma = suma + A[i][j] * x[j]  # lo que ya sabemos
        x[i] = (b[i] - suma) / A[i][i]  # paso 6: despejar la incógnita
    return x


A = [[4, -2, 1], [-2, 5, -2], [1, -2, 4]]
b = [11, -18, 17]
A, b = eliminar_adelante(A, b)
print("solución [x, y, z]:", sustituir_atras(A, b))
