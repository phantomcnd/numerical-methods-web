# Matrices intuitivas: un sistema de 2 ecuaciones como tabla de números
# 2 entradas + 1 canchita = 25 soles;  1 entrada + 2 canchitas = 20 soles
A = [[2, 1], [1, 2]]  # paso 1: los coeficientes, fila por ecuación
b = [25, 20]  # los resultados


def multiplicar(A, x):  # paso 2: cada fila por el vector, y sumar
    return [fila[0] * x[0] + fila[1] * x[1] for fila in A]


def resolver_2x2(A, b):  # paso 3: despejar (regla de Cramer)
    det = A[0][0] * A[1][1] - A[0][1] * A[1][0]
    entrada = (b[0] * A[1][1] - A[0][1] * b[1]) / det
    canchita = (A[0][0] * b[1] - b[0] * A[1][0]) / det
    return [entrada, canchita]


x = resolver_2x2(A, b)
print("entrada:", x[0], " canchita:", x[1])
print("comprobación A·x:", multiplicar(A, x), "debe ser", b)  # paso 4
