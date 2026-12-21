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
