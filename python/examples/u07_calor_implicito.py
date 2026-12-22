# Ecuación del calor con el método implícito: estable con pasos de tiempo grandes
# Misma barra: extremos a 100 °C y 50 °C, interior a 25 °C


def tridiagonal(abajo, centro, arriba, d):  # Gauss para matrices con 3 diagonales
    n = len(centro)
    c, d = list(centro), list(d)
    for i in range(1, n):
        factor = abajo / c[i - 1]
        c[i] = c[i] - factor * arriba
        d[i] = d[i] - factor * d[i - 1]
    x = [0] * n
    x[-1] = d[-1] / c[-1]
    for i in range(n - 2, -1, -1):
        x[i] = (d[i] - arriba * x[i + 1]) / c[i]
    return x


def paso_implicito(u, lam):
    d = u[1:-1]  # paso 1: lado derecho = temperaturas actuales del interior…
    d[0] = d[0] + lam * u[0]  # …más los extremos conocidos
    d[-1] = d[-1] + lam * u[-1]
    m = len(d)
    interior = tridiagonal(-lam, [1 + 2 * lam] * m, -lam, d)  # paso 2: resolver el sistema
    return [u[0]] + interior + [u[-1]]  # paso 3: armar la barra completa


u = [100, 25, 25, 25, 50]
for paso in range(1, 6):
    u = paso_implicito(u, 1)  # λ = 1: el método explícito explotaría
    print(f"paso {paso}:", [round(t, 2) for t in u])
