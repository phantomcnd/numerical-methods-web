"""Unidad 6: ecuaciones diferenciales ordinarias (EDO) con valor inicial.

Una EDO y' = f(t, y) dice qué tan rápido cambia y. Partiendo de y(t0) = y0, los métodos
avanzan paso a paso con un tamaño de paso h. Todas las funciones devuelven (ts, ys):
la lista de tiempos y la de valores (en los sistemas, cada valor es una lista).
"""


def _revisar(h, n):
    if h <= 0 or n < 1:
        raise ValueError("se necesita h > 0 y al menos un paso")


def _avanzar(paso, f, t0, y0, h, n):
    _revisar(h, n)
    ts, ys = [t0], [y0]
    for i in range(n):
        ys.append(paso(f, ts[-1], ys[-1], h))
        ts.append(t0 + (i + 1) * h)
    return ts, ys


# ---------- Una ecuación ----------


def paso_euler(f, t, y, h):
    return y + h * f(t, y)


def paso_heun(f, t, y, h):
    """Runge-Kutta de orden 2 (Heun): promedio de la pendiente al inicio y al final."""
    k1 = f(t, y)
    k2 = f(t + h, y + h * k1)
    return y + h * (k1 + k2) / 2


def paso_rk4(f, t, y, h):
    k1 = f(t, y)
    k2 = f(t + h / 2, y + h / 2 * k1)
    k3 = f(t + h / 2, y + h / 2 * k2)
    k4 = f(t + h, y + h * k3)
    return y + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6


def euler(f, t0, y0, h, n):
    return _avanzar(paso_euler, f, t0, y0, h, n)


def taylor2(f, df, t0, y0, h, n):
    """Taylor con tres términos: y + h·y' + h²/2·y''. df(t, y) es y'' (la derivada de f)."""
    return _avanzar(lambda _, t, y, h: y + h * f(t, y) + h**2 / 2 * df(t, y), f, t0, y0, h, n)


def heun(f, t0, y0, h, n):
    return _avanzar(paso_heun, f, t0, y0, h, n)


def rk4(f, t0, y0, h, n):
    return _avanzar(paso_rk4, f, t0, y0, h, n)


# ---------- Sistemas (y es una lista) ----------


def _mas(y, k, factor):
    return [a + factor * b for a, b in zip(y, k, strict=True)]


def paso_rk4_sistema(f, t, y, h):
    k1 = f(t, y)
    k2 = f(t + h / 2, _mas(y, k1, h / 2))
    k3 = f(t + h / 2, _mas(y, k2, h / 2))
    k4 = f(t + h, _mas(y, k3, h))
    return [
        yi + h * (a + 2 * b + 2 * c + d) / 6
        for yi, a, b, c, d in zip(y, k1, k2, k3, k4, strict=True)
    ]


def paso_euler_sistema(f, t, y, h):
    return _mas(y, f(t, y), h)


def rk4_sistema(f, t0, y0, h, n):
    return _avanzar(paso_rk4_sistema, f, t0, list(y0), h, n)


def euler_sistema(f, t0, y0, h, n):
    return _avanzar(paso_euler_sistema, f, t0, list(y0), h, n)


def segundo_orden_a_sistema(g):
    """y'' = g(t, y, y')  →  sistema [y, v]' = [v, g(t, y, v)]."""
    return lambda t, u: [u[1], g(t, u[0], u[1])]
