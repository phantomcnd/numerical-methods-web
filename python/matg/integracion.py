"""Unidad 5: integración y derivación numéricas.

Integrar = calcular el área bajo una curva; derivar = calcular su pendiente.
Las funciones reciben una función f de Python o, para datos medidos, dos listas xs, ys.
"""

import math


def _revisar_tramos(a, b, n, multiplo=1):
    if n < 1 or n % multiplo:
        raise ValueError(f"n debe ser un entero positivo múltiplo de {multiplo} (n = {n})")
    if not a < b:
        raise ValueError("se necesita a < b")


# ---------- Newton-Cotes compuestas ----------


def trapecio(f, a, b, n):
    """Regla del trapecio compuesta con n tramos iguales."""
    _revisar_tramos(a, b, n)
    h = (b - a) / n
    interior = sum(f(a + i * h) for i in range(1, n))
    return h * (f(a) / 2 + interior + f(b) / 2)


def trapecio_datos(xs, ys):
    """Trapecio para datos medidos: los tramos pueden tener anchos distintos."""
    if len(xs) != len(ys) or len(xs) < 2:
        raise ValueError("se necesitan al menos dos puntos y listas del mismo largo")
    if any(xs[i + 1] <= xs[i] for i in range(len(xs) - 1)):
        raise ValueError("las x deben estar ordenadas de menor a mayor")
    return sum((xs[i + 1] - xs[i]) * (ys[i] + ys[i + 1]) / 2 for i in range(len(xs) - 1))


def simpson_13(f, a, b, n):
    """Simpson 1/3 compuesta: una parábola cada dos tramos (n par)."""
    _revisar_tramos(a, b, n, 2)
    h = (b - a) / n
    impares = sum(f(a + i * h) for i in range(1, n, 2))
    pares = sum(f(a + i * h) for i in range(2, n, 2))
    return h / 3 * (f(a) + 4 * impares + 2 * pares + f(b))


def simpson_38(f, a, b, n):
    """Simpson 3/8 compuesta: una cúbica cada tres tramos (n múltiplo de 3)."""
    _revisar_tramos(a, b, n, 3)
    h = (b - a) / n
    total = f(a) + f(b)
    for i in range(1, n):
        total += (2 if i % 3 == 0 else 3) * f(a + i * h)
    return 3 * h / 8 * total


# ---------- Cuadratura de Gauss-Legendre ----------

# Puntos y pesos en [-1, 1] (Burden, tabla 4.12).
GAUSS_LEGENDRE = {
    1: ([0.0], [2.0]),
    2: ([-1 / math.sqrt(3), 1 / math.sqrt(3)], [1.0, 1.0]),
    3: ([-math.sqrt(3 / 5), 0.0, math.sqrt(3 / 5)], [5 / 9, 8 / 9, 5 / 9]),
    4: (
        [
            -math.sqrt(3 / 7 + 2 / 7 * math.sqrt(6 / 5)),
            -math.sqrt(3 / 7 - 2 / 7 * math.sqrt(6 / 5)),
            math.sqrt(3 / 7 - 2 / 7 * math.sqrt(6 / 5)),
            math.sqrt(3 / 7 + 2 / 7 * math.sqrt(6 / 5)),
        ],
        [
            (18 - math.sqrt(30)) / 36,
            (18 + math.sqrt(30)) / 36,
            (18 + math.sqrt(30)) / 36,
            (18 - math.sqrt(30)) / 36,
        ],
    ),
}


def cuadratura_gauss(f, a, b, puntos=2):
    """Gauss-Legendre con 1 a 4 puntos: evalúa f en lugares elegidos, no equiespaciados."""
    if puntos not in GAUSS_LEGENDRE:
        raise ValueError(f"puntos debe ser uno de {sorted(GAUSS_LEGENDRE)}")
    if not a < b:
        raise ValueError("se necesita a < b")
    nodos, pesos = GAUSS_LEGENDRE[puntos]
    mitad, centro = (b - a) / 2, (a + b) / 2
    return mitad * sum(w * f(centro + mitad * t) for t, w in zip(nodos, pesos, strict=True))


# ---------- Integrales dobles ----------


def integral_doble_trapecio(f, ax, bx, ay, by, nx, ny):
    """∫∫ f(x, y) sobre el rectángulo [ax, bx] × [ay, by]: trapecio en y, luego en x."""
    _revisar_tramos(ax, bx, nx)
    _revisar_tramos(ay, by, ny)
    return trapecio(lambda x: trapecio(lambda y: f(x, y), ay, by, ny), ax, bx, nx)


# ---------- Diferenciación numérica ----------


def diferencia_adelante(f, x, h):
    return (f(x + h) - f(x)) / h


def diferencia_atras(f, x, h):
    return (f(x) - f(x - h)) / h


def diferencia_central(f, x, h):
    return (f(x + h) - f(x - h)) / (2 * h)


def derivada_datos(xs, ys):
    """Derivada aproximada en cada punto de una tabla equiespaciada.

    Central en el interior; en los extremos, fórmulas de tres puntos hacia adelante y atrás
    (también de error proporcional a h²).
    """
    n = len(xs)
    if n < 3 or len(ys) != n:
        raise ValueError("se necesitan al menos tres puntos y listas del mismo largo")
    h = xs[1] - xs[0]
    if any(abs((xs[i + 1] - xs[i]) - h) > 1e-12 * max(1, abs(h)) for i in range(n - 1)):
        raise ValueError("las x deben estar igualmente espaciadas")
    derivadas = [(-3 * ys[0] + 4 * ys[1] - ys[2]) / (2 * h)]
    derivadas += [(ys[i + 1] - ys[i - 1]) / (2 * h) for i in range(1, n - 1)]
    derivadas.append((3 * ys[-1] - 4 * ys[-2] + ys[-3]) / (2 * h))
    return derivadas
