# Ecuación de Laplace: temperatura final de una placa (método de Liebmann)
# Bordes: arriba 100 °C, abajo 0 °C, izquierda 75 °C, derecha 50 °C. 3 × 3 puntos interiores


def placa(n, arriba, abajo, izquierda, derecha):
    T = [[0.0] * (n + 2) for _ in range(n + 2)]
    for j in range(n + 2):
        T[0][j], T[n + 1][j] = arriba, abajo
    for i in range(1, n + 1):
        T[i][0], T[i][n + 1] = izquierda, derecha
    return T


def liebmann(T, tolerancia):
    n = len(T) - 2
    cambio = tolerancia + 1
    while cambio > tolerancia:
        cambio = 0
        for i in range(1, n + 1):  # paso 1: recorrer los puntos interiores
            for j in range(1, n + 1):
                nuevo = (T[i - 1][j] + T[i + 1][j] + T[i][j - 1] + T[i][j + 1]) / 4  # paso 2
                cambio = max(cambio, abs(nuevo - T[i][j]))
                T[i][j] = nuevo  # paso 3: usar el valor nuevo enseguida (Gauss-Seidel)
    return T


T = liebmann(placa(3, 100, 0, 75, 50), 0.0001)
for fila in T[1:-1]:
    print([round(t, 2) for t in fila[1:-1]])
