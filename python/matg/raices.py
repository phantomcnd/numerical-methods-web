"""Unidad 2: raíces de ecuaciones."""


def biseccion(f, a, b, tolerancia):
    """Raíz de f en [a, b] partiendo el intervalo a la mitad (versión mínima)."""
    tramo = b - a
    while tramo > tolerancia:
        c = (a + b) / 2
        if f(a) * f(c) < 0:
            b = c
        else:
            a = c
        tramo = b - a
    return (a + b) / 2


def biseccion_tabla(f, a, b, tolerancia, max_iteraciones=100):
    """Igual que biseccion, pero guarda cada iteración (para tablas y gráficos).

    Devuelve (raiz, iteraciones), donde iteraciones es una lista de diccionarios.
    """
    if f(a) * f(b) > 0:
        raise ValueError("f(a) y f(b) deben tener signos distintos")
    iteraciones = []
    tramo = b - a
    while tramo > tolerancia and len(iteraciones) < max_iteraciones:
        c = (a + b) / 2
        fila = {"a": a, "c": c, "b": b, "fc": f(c)}
        if f(a) * f(c) < 0:
            b = c
        else:
            a = c
        tramo = b - a
        fila["tramo"] = tramo  # tamaño del NUEVO intervalo, como en la tabla a mano
        iteraciones.append(fila)
    return (a + b) / 2, iteraciones


# ---------- Falsa posición ----------


def falsa_posicion(f, a, b, tolerancia):
    """Raíz de f en [a, b] cortando con la recta que une (a, f(a)) y (b, f(b)) (versión mínima)."""
    c = a
    cambio = b - a
    while cambio > tolerancia:
        c_anterior = c
        c = b - f(b) * (a - b) / (f(a) - f(b))
        if f(a) * f(c) < 0:
            b = c
        else:
            a = c
        cambio = abs(c - c_anterior)
    return c


def falsa_posicion_tabla(f, a, b, tolerancia, max_iteraciones=100):
    """Igual que falsa_posicion, pero guarda cada iteración. Devuelve (raiz, iteraciones)."""
    if f(a) * f(b) > 0:
        raise ValueError("f(a) y f(b) deben tener signos distintos")
    iteraciones = []
    c = a
    cambio = b - a
    while cambio > tolerancia and len(iteraciones) < max_iteraciones:
        c_anterior = c
        c = b - f(b) * (a - b) / (f(a) - f(b))
        fila = {"a": a, "b": b, "fa": f(a), "fb": f(b), "c": c, "fc": f(c)}
        if f(a) * f(c) < 0:
            b = c
        else:
            a = c
        cambio = abs(c - c_anterior)
        fila["cambio"] = cambio
        iteraciones.append(fila)
    return c, iteraciones


# ---------- Punto fijo ----------


def punto_fijo(g, x, tolerancia):
    """Punto donde g(x) = x, aplicando g una y otra vez (versión mínima)."""
    cambio = tolerancia + 1
    while cambio > tolerancia:
        x_nuevo = g(x)
        cambio = abs(x_nuevo - x)
        x = x_nuevo
    return x


def punto_fijo_tabla(g, x, tolerancia, max_iteraciones=100):
    """Igual que punto_fijo, pero guarda cada iteración y se detiene si diverge."""
    iteraciones = []
    cambio = tolerancia + 1
    while cambio > tolerancia:
        if len(iteraciones) >= max_iteraciones:
            raise ArithmeticError(f"no converge en {max_iteraciones} iteraciones")
        x_nuevo = g(x)
        cambio = abs(x_nuevo - x)
        iteraciones.append({"x": x, "gx": x_nuevo, "cambio": cambio})
        x = x_nuevo
    return x, iteraciones


# ---------- Newton-Raphson ----------


def newton_raphson(f, derivada, x, tolerancia):
    """Raíz de f siguiendo la recta tangente desde x (versión mínima)."""
    cambio = tolerancia + 1
    while cambio > tolerancia:
        x_nuevo = x - f(x) / derivada(x)
        cambio = abs(x_nuevo - x)
        x = x_nuevo
    return x


def newton_raphson_tabla(f, derivada, x, tolerancia, max_iteraciones=100):
    """Igual que newton_raphson, pero guarda cada iteración y avisa si la derivada es cero."""
    iteraciones = []
    cambio = tolerancia + 1
    while cambio > tolerancia:
        if len(iteraciones) >= max_iteraciones:
            raise ArithmeticError(f"no converge en {max_iteraciones} iteraciones")
        pendiente = derivada(x)
        if pendiente == 0:
            raise ZeroDivisionError(f"la derivada vale cero en x = {x}: la tangente es horizontal")
        x_nuevo = x - f(x) / pendiente
        cambio = abs(x_nuevo - x)
        iteraciones.append(
            {"x": x, "fx": f(x), "dfx": pendiente, "x_nuevo": x_nuevo, "cambio": cambio}
        )
        x = x_nuevo
    return x, iteraciones


# ---------- Secante ----------


def secante(f, x0, x1, tolerancia):
    """Raíz de f con la recta que pasa por los dos últimos puntos (versión mínima)."""
    cambio = abs(x1 - x0)
    while cambio > tolerancia:
        x2 = x1 - f(x1) * (x1 - x0) / (f(x1) - f(x0))
        cambio = abs(x2 - x1)
        x0 = x1
        x1 = x2
    return x1


def secante_tabla(f, x0, x1, tolerancia, max_iteraciones=100):
    """Igual que secante, pero guarda cada iteración y avisa si la recta queda horizontal."""
    iteraciones = []
    cambio = abs(x1 - x0)
    while cambio > tolerancia:
        if len(iteraciones) >= max_iteraciones:
            raise ArithmeticError(f"no converge en {max_iteraciones} iteraciones")
        if f(x1) == f(x0):
            raise ZeroDivisionError("f(x0) = f(x1): la recta secante es horizontal")
        x2 = x1 - f(x1) * (x1 - x0) / (f(x1) - f(x0))
        cambio = abs(x2 - x1)
        iteraciones.append(
            {
                "x0": x0,
                "x1": x1,
                "fx0": f(x0),
                "fx1": f(x1),
                "x2": x2,
                "fx2": f(x2),
                "cambio": cambio,
            }
        )
        x0 = x1
        x1 = x2
    return x1, iteraciones
