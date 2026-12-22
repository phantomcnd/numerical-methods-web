"""Unidad 8: regresión por mínimos cuadrados."""

import math

from matg.sistemas import gauss


def _revisar(xs, ys, minimo=2):
    if len(xs) != len(ys):
        raise ValueError("xs e ys deben tener la misma cantidad de datos")
    if len(xs) < minimo:
        raise ValueError(f"se necesitan al menos {minimo} datos")


def regresion_lineal(xs, ys):
    """Recta y = a0 + a1·x que minimiza la suma de los residuos al cuadrado.

    Devuelve (a0, a1): el corte con el eje y y la pendiente.
    """
    _revisar(xs, ys)
    n = len(xs)
    sx, sy = sum(xs), sum(ys)
    sxy = sum(x * y for x, y in zip(xs, ys, strict=True))
    sxx = sum(x * x for x in xs)
    denominador = n * sxx - sx * sx
    if denominador == 0:
        raise ValueError("todas las x son iguales: la recta sería vertical")
    a1 = (n * sxy - sx * sy) / denominador
    a0 = sy / n - a1 * sx / n
    return a0, a1


def suma_residuos(ys, predichos):
    """Sr: suma de (dato − modelo)², lo que mínimos cuadrados hace lo más pequeño posible."""
    return sum((y - p) ** 2 for y, p in zip(ys, predichos, strict=True))


def coeficiente_determinacion(ys, predichos):
    """r² = (St − Sr) / St: qué parte de la variación de los datos explica el modelo."""
    media = sum(ys) / len(ys)
    st = sum((y - media) ** 2 for y in ys)
    if st == 0:
        raise ValueError("todos los datos son iguales: r² no está definido")
    return (st - suma_residuos(ys, predichos)) / st


def ajuste_exponencial(xs, ys):
    """Modelo y = a·e^(b·x), ajustando una recta a (x, ln y). Devuelve (a, b)."""
    if any(y <= 0 for y in ys):
        raise ValueError("el modelo exponencial necesita y > 0 (ln de un número ≤ 0 no existe)")
    ln_a, b = regresion_lineal(xs, [math.log(y) for y in ys])
    return math.exp(ln_a), b


def ajuste_potencia(xs, ys):
    """Modelo y = a·x^b, ajustando una recta a (log x, log y). Devuelve (a, b)."""
    if any(x <= 0 for x in xs) or any(y <= 0 for y in ys):
        raise ValueError("el modelo de potencia necesita x > 0 e y > 0")
    log_a, b = regresion_lineal([math.log10(x) for x in xs], [math.log10(y) for y in ys])
    return 10**log_a, b


def ecuaciones_normales(columnas, ys):
    """Arma (A, b) de las ecuaciones normales para y = a0 + a1·c1 + a2·c2 + ...

    columnas: lista de variables (cada una, una lista con un valor por dato).
    A[j][k] = Σ cj·ck y b[j] = Σ cj·y, con c0 = 1 para el término constante.
    """
    n = len(ys)
    filas = [[1.0] * n, *[list(c) for c in columnas]]
    if any(len(c) != n for c in filas):
        raise ValueError("cada variable debe tener un valor por dato")
    A = [[sum(p * q for p, q in zip(cj, ck, strict=True)) for ck in filas] for cj in filas]
    b = [sum(p * y for p, y in zip(cj, ys, strict=True)) for cj in filas]
    return A, b


def regresion_polinomial(xs, ys, grado):
    """Polinomio de grado m por mínimos cuadrados. Devuelve [a0, a1, ..., am]."""
    _revisar(xs, ys, grado + 1)
    columnas = [[x**k for x in xs] for k in range(1, grado + 1)]
    return gauss(*ecuaciones_normales(columnas, ys))[0]


def regresion_multiple(columnas, ys):
    """Plano (o hiperplano) y = a0 + a1·x1 + a2·x2 + ... Devuelve [a0, a1, a2, ...]."""
    _revisar(ys, ys, len(columnas) + 1)
    return gauss(*ecuaciones_normales(columnas, ys))[0]


def evaluar_multiple(coef, valores):
    """a0 + a1·x1 + a2·x2 + ... para un dato con valores = [x1, x2, ...]."""
    return coef[0] + sum(a * v for a, v in zip(coef[1:], valores, strict=True))
