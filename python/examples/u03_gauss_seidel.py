# Método de Gauss-Seidel: como Jacobi, pero usando cada valor nuevo apenas se calcula
#    4x - 2y +  z =  11
#   -2x + 5y - 2z = -18
#     x - 2y + 4z =  17


def gauss_seidel(A, b, x, tolerancia):
    n = len(b)
    cambio = tolerancia + 1
    while cambio > tolerancia:  # ¿todavía se mueve mucho?
        cambio = 0
        for i in range(n):  # paso 1: despejar la incógnita i de la ecuación i…
            suma = 0
            for j in range(n):
                if j != i:
                    suma = suma + A[i][j] * x[j]  # …con los valores MÁS RECIENTES
            nuevo = (b[i] - suma) / A[i][i]
            cambio = max(cambio, abs(nuevo - x[i]))  # paso 2: mayor cambio
            x[i] = nuevo  # paso 3: se reemplaza de inmediato
    return x


A = [[4, -2, 1], [-2, 5, -2], [1, -2, 4]]
b = [11, -18, 17]
print("solución [x, y, z]:", gauss_seidel(A, b, [0, 0, 0], 0.001))
