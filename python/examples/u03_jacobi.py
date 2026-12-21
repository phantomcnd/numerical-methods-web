# Método de Jacobi: despejar cada incógnita y repetir hasta que no cambie
#    4x - 2y +  z =  11
#   -2x + 5y - 2z = -18
#     x - 2y + 4z =  17


def jacobi(A, b, x, tolerancia):
    n = len(b)
    cambio = tolerancia + 1
    while cambio > tolerancia:  # ¿todavía se mueve mucho?
        nuevo = []
        for i in range(n):  # paso 1: despejar la incógnita i de la ecuación i…
            suma = 0
            for j in range(n):
                if j != i:
                    suma = suma + A[i][j] * x[j]  # …con los valores VIEJOS
            nuevo.append((b[i] - suma) / A[i][i])
        cambio = max(abs(nuevo[i] - x[i]) for i in range(n))  # paso 2: mayor cambio
        x = nuevo  # paso 3: recién ahora se reemplazan todos
    return x


A = [[4, -2, 1], [-2, 5, -2], [1, -2, 4]]
b = [11, -18, 17]
print("solución [x, y, z]:", jacobi(A, b, [0, 0, 0], 0.001))
