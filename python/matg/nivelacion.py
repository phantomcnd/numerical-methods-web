"""Unidad 0: nivelación (funciones, derivada, integral y matrices de forma intuitiva)."""


def tabla_valores(f, xs):
    """Lista de pares (x, f(x))."""
    return [(x, f(x)) for x in xs]


def cambios_de_signo(xs, ys):
    """Intervalos [x_i, x_(i+1)] donde y cambia de signo o vale cero: ahí hay una raíz."""
    intervalos = []
    for i in range(len(xs) - 1):
        if ys[i] == 0:
            intervalos.append((xs[i], xs[i]))
        elif ys[i] * ys[i + 1] < 0:
            intervalos.append((xs[i], xs[i + 1]))
    if ys and ys[-1] == 0:
        intervalos.append((xs[-1], xs[-1]))
    return intervalos


def pendiente_secante(f, x, h):
    """Pendiente de la recta que une (x, f(x)) con (x + h, f(x + h))."""
    if h == 0:
        raise ValueError("h no puede ser 0: harían falta dos puntos distintos")
    return (f(x + h) - f(x)) / h


def suma_rectangulos(f, a, b, n, lado="izquierda"):
    """Área aproximada bajo f entre a y b con n rectángulos del mismo ancho."""
    if n < 1:
        raise ValueError("se necesita al menos un rectángulo")
    desplazamiento = {"izquierda": 0.0, "medio": 0.5, "derecha": 1.0}[lado]
    ancho = (b - a) / n
    return sum(f(a + (i + desplazamiento) * ancho) * ancho for i in range(n))


def multiplicar(A, x):
    """Matriz por vector: cada fila de A multiplicada por x y sumada."""
    return [sum(a * xi for a, xi in zip(fila, x, strict=True)) for fila in A]


def resolver_2x2(A, b):
    """Resuelve un sistema de 2 ecuaciones con 2 incógnitas por la regla de Cramer."""
    (a11, a12), (a21, a22) = A
    det = a11 * a22 - a12 * a21
    if det == 0:
        raise ValueError("las rectas son paralelas o iguales: no hay solución única")
    return [(b[0] * a22 - a12 * b[1]) / det, (a11 * b[1] - b[0] * a21) / det]


def diferencias(xs):
    """Δx_i = x_(i+1) − x_i."""
    return [xs[i + 1] - xs[i] for i in range(len(xs) - 1)]


def sumatoria(termino, desde, hasta):
    """Σ termino(i) para i = desde, ..., hasta (ambos incluidos)."""
    return sum(termino(i) for i in range(desde, hasta + 1))
