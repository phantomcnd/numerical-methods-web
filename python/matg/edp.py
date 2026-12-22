"""Unidad 7: ecuaciones diferenciales parciales."""


def calor_explicito(u, lam, pasos):
    """Ecuación del calor en una barra, método explícito (versión mínima).

    u: temperaturas iniciales en cada nodo (los extremos quedan fijos).
    lam: λ = α·Δt/Δx². Debe ser ≤ 0.5 para que el método sea estable.
    """
    u = list(u)
    for _ in range(pasos):
        nuevo = list(u)
        for i in range(1, len(u) - 1):
            nuevo[i] = u[i] + lam * (u[i + 1] - 2 * u[i] + u[i - 1])
        u = nuevo
    return u


def calor_explicito_tabla(u, lam, pasos):
    """Igual que calor_explicito, pero devuelve la temperatura de cada paso (incluido el 0)."""
    perfiles = [list(u)]
    for _ in range(pasos):
        perfiles.append(calor_explicito(perfiles[-1], lam, 1))
    return perfiles


def _tridiagonal(abajo, diagonal, arriba, derecha):
    """Resuelve un sistema tridiagonal (algoritmo de Thomas: Gauss sin los ceros)."""
    n = len(diagonal)
    d, r = list(diagonal), list(derecha)
    for i in range(1, n):
        factor = abajo[i] / d[i - 1]
        d[i] -= factor * arriba[i - 1]
        r[i] -= factor * r[i - 1]
    x = [0.0] * n
    x[-1] = r[-1] / d[-1]
    for i in range(n - 2, -1, -1):
        x[i] = (r[i] - arriba[i] * x[i + 1]) / d[i]
    return x


def calor_implicito(u, lam, pasos):
    """Ecuación del calor, método implícito: estable para cualquier λ > 0.

    En cada paso resuelve -λ·u[i-1] + (1 + 2λ)·u[i] - λ·u[i+1] = u_anterior[i].
    """
    if lam <= 0:
        raise ValueError("λ debe ser positivo")
    u = list(u)
    m = len(u) - 2  # nodos interiores
    for _ in range(pasos):
        derecha = list(u[1:-1])
        derecha[0] += lam * u[0]
        derecha[-1] += lam * u[-1]
        interior = _tridiagonal([-lam] * m, [1 + 2 * lam] * m, [-lam] * m, derecha)
        u = [u[0], *interior, u[-1]]
    return u


def calor_implicito_tabla(u, lam, pasos):
    perfiles = [list(u)]
    for _ in range(pasos):
        perfiles.append(calor_implicito(perfiles[-1], lam, 1))
    return perfiles


# ---------- Ecuación de Laplace (placa en estado estable) ----------


def placa_inicial(n, arriba, abajo, izquierda, derecha, interior=0.0):
    """Malla (n + 2) × (n + 2): fila 0 = borde de arriba, fila n + 1 = borde de abajo.

    Las esquinas no se usan en los cálculos.
    """
    malla = [[float(interior)] * (n + 2) for _ in range(n + 2)]
    for j in range(n + 2):
        malla[0][j], malla[n + 1][j] = arriba, abajo
    for i in range(1, n + 1):
        malla[i][0], malla[i][n + 1] = izquierda, derecha
    return malla


def laplace_gauss_seidel(malla, tolerancia=1e-6, max_iteraciones=10_000):
    """Método de Liebmann: cada nodo interior pasa a ser el promedio de sus 4 vecinos.

    Devuelve (malla, cambios), con el mayor cambio de cada barrido.
    """
    malla = [list(f) for f in malla]
    n = len(malla) - 2
    cambios = []
    for _ in range(max_iteraciones):
        mayor = 0.0
        for i in range(1, n + 1):
            for j in range(1, n + 1):
                nuevo = (malla[i - 1][j] + malla[i + 1][j] + malla[i][j - 1] + malla[i][j + 1]) / 4
                mayor = max(mayor, abs(nuevo - malla[i][j]))
                malla[i][j] = nuevo
        cambios.append(mayor)
        if mayor < tolerancia:
            return malla, cambios
    raise ArithmeticError(f"no converge en {max_iteraciones} barridos")


def laplace_sistema(malla):
    """Arma el sistema A·T = b (4·T_centro − vecinos = bordes conocidos) y lo resuelve con Gauss."""
    from matg.sistemas import gauss

    malla = [list(f) for f in malla]
    n = len(malla) - 2

    def numero(i, j):
        return (i - 1) * n + (j - 1)

    A = [[0.0] * (n * n) for _ in range(n * n)]
    b = [0.0] * (n * n)
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            k = numero(i, j)
            A[k][k] = 4.0
            for vi, vj in ((i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)):
                if 1 <= vi <= n and 1 <= vj <= n:
                    A[k][numero(vi, vj)] = -1.0
                else:
                    b[k] += malla[vi][vj]
    temperaturas, _ = gauss(A, b)
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            malla[i][j] = temperaturas[numero(i, j)]
    return malla, A, b


# ---------- Ecuación de onda (cuerda que vibra) ----------


def onda_explicita(u0, r, pasos):
    """Cuerda con extremos fijos que parte quieta con forma u0. r = c·Δt/Δx (estable si r ≤ 1).

    Devuelve la forma de la cuerda en cada paso, incluido el 0.
    """
    n = len(u0)
    r2 = r * r
    anterior = list(u0)
    actual = list(u0)
    for i in range(1, n - 1):  # primer paso: parte quieta (velocidad inicial cero)
        actual[i] = u0[i] + r2 / 2 * (u0[i + 1] - 2 * u0[i] + u0[i - 1])
    formas = [list(u0), list(actual)]
    for _ in range(pasos - 1):
        nuevo = list(actual)
        for i in range(1, n - 1):
            nuevo[i] = (
                2 * actual[i] - anterior[i] + r2 * (actual[i + 1] - 2 * actual[i] + actual[i - 1])
            )
        anterior, actual = actual, nuevo
        formas.append(list(actual))
    return formas[: pasos + 1]
