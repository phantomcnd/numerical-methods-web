# Número de condición: ¿cuánto se mueve la solución si los datos cambian un poquito?
#   x +     y = 2
#   x + 1.01y = 2.01      (dos rectas casi paralelas)


def norma_filas(A):
    mayor = 0
    for fila in A:  # paso 1: sumar los valores absolutos de cada fila
        suma = 0
        for valor in fila:
            suma = suma + abs(valor)
        mayor = max(mayor, suma)  # paso 2: quedarse con la suma más grande
    return mayor


def inversa_2x2(A):
    (a, b), (c, d) = A
    det = a * d - b * c  # paso 3: el determinante (casi cero = casi paralelas)
    return [[d / det, -b / det], [-c / det, a / det]]


def resolver_2x2(A, v):
    (a, b), (c, d) = A
    det = a * d - b * c
    return [(v[0] * d - b * v[1]) / det, (a * v[1] - c * v[0]) / det]


A = [[1, 1], [1, 1.01]]
condicion = norma_filas(A) * norma_filas(inversa_2x2(A))  # paso 4: ‖A‖·‖A⁻¹‖
print("número de condición:", round(condicion, 2))
print("solución con b = [2, 2.01]:", resolver_2x2(A, [2, 2.01]))
print("solución con b = [2, 2.02]:", resolver_2x2(A, [2, 2.02]))
