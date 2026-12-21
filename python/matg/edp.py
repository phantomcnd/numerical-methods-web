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
