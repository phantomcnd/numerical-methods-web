"""Unidad 4: interpolación, es decir, construir una curva que pase por puntos conocidos.

Los puntos se dan como dos listas: xs (abscisas, todas distintas) y ys (valores medidos).
Ninguna función modifica las listas que recibe.
"""

from matg.sistemas import gauss


def _revisar(xs, ys):
    if len(xs) != len(ys):
        raise ValueError("xs y ys deben tener la misma cantidad de puntos")
    if len(set(xs)) != len(xs):
        raise ValueError("hay dos puntos con la misma x: no existe una curva que pase por ambos")


# ---------- Polinomio con la matriz de Vandermonde ----------


def matriz_vandermonde(xs):
    """Fila i: [1, x_i, x_i², ..., x_i^(n-1)]."""
    n = len(xs)
    return [[x**j for j in range(n)] for x in xs]


def vandermonde(xs, ys):
    """Coeficientes [a0, a1, ..., an] del polinomio a0 + a1·x + ... que pasa por los puntos."""
    _revisar(xs, ys)
    coeficientes, _ = gauss(matriz_vandermonde(xs), ys)
    return coeficientes


def evaluar_polinomio(coeficientes, x):
    """Evalúa a0 + a1·x + a2·x² + ... con el método de Horner (sin calcular potencias)."""
    resultado = 0
    for a in reversed(coeficientes):
        resultado = resultado * x + a
    return resultado


# ---------- Diferencias divididas de Newton ----------


def diferencias_divididas(xs, ys):
    """Tabla de diferencias divididas: columna k = diferencias de orden k.

    tabla[0] es ys; tabla[k][i] = f[x_i, ..., x_{i+k}].
    """
    _revisar(xs, ys)
    tabla = [list(ys)]
    for k in range(1, len(xs)):
        anterior = tabla[-1]
        tabla.append(
            [(anterior[i + 1] - anterior[i]) / (xs[i + k] - xs[i]) for i in range(len(xs) - k)]
        )
    return tabla


def coeficientes_newton(xs, ys):
    """Coeficientes del polinomio de Newton: el primer valor de cada columna de la tabla."""
    return [columna[0] for columna in diferencias_divididas(xs, ys)]


def evaluar_newton(xs, coeficientes, x):
    """Evalúa c0 + c1(x - x0) + c2(x - x0)(x - x1) + ... de adentro hacia afuera."""
    resultado = coeficientes[-1]
    for k in range(len(coeficientes) - 2, -1, -1):
        resultado = resultado * (x - xs[k]) + coeficientes[k]
    return resultado


# ---------- Lagrange ----------


def base_lagrange(xs, i, x):
    """L_i(x): vale 1 en x_i y 0 en los demás puntos."""
    resultado = 1.0
    for j, xj in enumerate(xs):
        if j != i:
            resultado = resultado * (x - xj) / (xs[i] - xj)
    return resultado


def lagrange(xs, ys, x):
    """Valor en x del polinomio de interpolación, escrito como suma de y_i · L_i(x)."""
    _revisar(xs, ys)
    return sum(y * base_lagrange(xs, i, x) for i, y in enumerate(ys))


# ---------- Trazadores (splines) ----------


def _tramo(xs, x):
    """Índice i del tramo [x_i, x_{i+1}] que contiene a x (xs ordenadas de menor a mayor)."""
    if not xs[0] <= x <= xs[-1]:
        raise ValueError(f"x = {x} está fuera de los datos [{xs[0]}, {xs[-1]}]")
    for i in range(len(xs) - 2, -1, -1):
        if x >= xs[i]:
            return i
    return 0


def trazador_lineal(xs, ys, x):
    """Une cada par de puntos vecinos con una recta y evalúa la que contiene a x."""
    _revisar(xs, ys)
    i = _tramo(xs, x)
    pendiente = (ys[i + 1] - ys[i]) / (xs[i + 1] - xs[i])
    return ys[i] + pendiente * (x - xs[i])


def trazador_cubico_natural(xs, ys):
    """Coeficientes (a, b, c, d) de cada tramo: a + b·t + c·t² + d·t³, con t = x - x_i.

    «Natural»: la curvatura (segunda derivada) es cero en los dos extremos.
    Las incógnitas son las c de cada punto; salen de un sistema tridiagonal.
    """
    _revisar(xs, ys)
    n = len(xs) - 1
    if n < 1:
        raise ValueError("se necesitan al menos dos puntos")
    h = [xs[i + 1] - xs[i] for i in range(n)]
    if any(hi <= 0 for hi in h):
        raise ValueError("las x deben estar ordenadas de menor a mayor")
    c = _curvaturas_naturales(h, ys)
    tramos = []
    for i in range(n):
        b = (ys[i + 1] - ys[i]) / h[i] - h[i] * (2 * c[i] + c[i + 1]) / 3
        d = (c[i + 1] - c[i]) / (3 * h[i])
        tramos.append((ys[i], b, c[i], d))
    return tramos


def _curvaturas_naturales(h, ys):
    """Resuelve el sistema tridiagonal de las c (algoritmo de Thomas, Burden 3.4)."""
    n = len(h)
    c = [0.0] * (n + 1)
    if n < 2:
        return c
    # Ecuación i (1 ≤ i ≤ n-1): h[i-1]c[i-1] + 2(h[i-1]+h[i])c[i] + h[i]c[i+1] = derecha[i]
    diagonal, derecha = [0.0] * (n + 1), [0.0] * (n + 1)
    for i in range(1, n):
        diagonal[i] = 2 * (h[i - 1] + h[i])
        derecha[i] = 3 * ((ys[i + 1] - ys[i]) / h[i] - (ys[i] - ys[i - 1]) / h[i - 1])
    for i in range(2, n):  # eliminación hacia adelante
        factor = h[i - 1] / diagonal[i - 1]
        diagonal[i] -= factor * h[i - 1]
        derecha[i] -= factor * derecha[i - 1]
    for i in range(n - 1, 0, -1):  # sustitución hacia atrás (c[n] = 0)
        c[i] = (derecha[i] - h[i] * c[i + 1]) / diagonal[i]
    return c


def evaluar_trazador(xs, tramos, x):
    """Valor en x del trazador: busca el tramo y evalúa su cúbica."""
    i = _tramo(xs, x)
    a, b, c, d = tramos[i]
    t = x - xs[i]
    return a + b * t + c * t**2 + d * t**3


# ---------- Interpolación paramétrica ----------


def punto_parametrico(puntos, t):
    """Punto (x(t), y(t)) de la curva que pasa por los puntos EN ORDEN, aunque no sea una función.

    Cada punto recibe un número t = 0, 1, 2, ... y se interpolan x(t) e y(t) por separado
    con Lagrange. Para muchos puntos conviene un trazador por coordenada (evita Runge).
    """
    if len(puntos) < 2:
        raise ValueError("se necesitan al menos dos puntos")
    ts = list(range(len(puntos)))
    return (
        lagrange(ts, [p[0] for p in puntos], t),
        lagrange(ts, [p[1] for p in puntos], t),
    )


def curva_parametrica(puntos, muestras_por_tramo=10):
    """Muestrea la curva paramétrica: devuelve (xs, ys) para t de 0 al último punto."""
    total = (len(puntos) - 1) * muestras_por_tramo
    muestras = [punto_parametrico(puntos, k / muestras_por_tramo) for k in range(total + 1)]
    return [p[0] for p in muestras], [p[1] for p in muestras]
