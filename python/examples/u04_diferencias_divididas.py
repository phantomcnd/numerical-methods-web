# Polinomio de Newton con diferencias divididas
# Datos: (0, 1), (1, 3), (2, 3), (3, 7)


def tabla_diferencias(xs, ys):
    tabla = [list(ys)]  # columna 0: los valores medidos
    for k in range(1, len(xs)):  # paso 1: columna k (diferencias de orden k)
        anterior = tabla[-1]
        nueva = []
        for i in range(len(anterior) - 1):  # paso 2: (abajo - arriba) / (distancia en x)
            nueva.append((anterior[i + 1] - anterior[i]) / (xs[i + k] - xs[i]))
        tabla.append(nueva)
    return tabla


def evaluar_newton(xs, coeficientes, x):
    total = 0
    producto = 1
    for k in range(len(coeficientes)):  # paso 4: c0 + c1(x - x0) + c2(x - x0)(x - x1) + …
        total = total + coeficientes[k] * producto
        producto = producto * (x - xs[k])
    return total


xs = [0, 1, 2, 3]
ys = [1, 3, 3, 7]
tabla = tabla_diferencias(xs, ys)
coeficientes = [columna[0] for columna in tabla]  # paso 3: el primero de cada columna
print("tabla:", tabla)
print("coeficientes de Newton:", coeficientes)
print("p(1.5) =", evaluar_newton(xs, coeficientes, 1.5))
