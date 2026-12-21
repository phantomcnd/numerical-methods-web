# Ecuación del calor en una barra: método explícito
# Extremos fijos: 100 °C a la izquierda y 50 °C a la derecha. Interior a 25 °C.


def calor_explicito(u, lam, pasos):
    u = list(u)  # temperaturas iniciales (los extremos no cambian)
    for _ in range(pasos):  # paso 3: avanzar en el tiempo
        nuevo = list(u)
        for i in range(1, len(u) - 1):  # paso 1: cada punto interior
            vecinos = u[i + 1] - 2 * u[i] + u[i - 1]  # paso 2: ¿cuánto difiere de sus vecinos?
            nuevo[i] = u[i] + lam * vecinos  # se acerca un poco al promedio
        u = nuevo
    return u


u0 = [100, 25, 25, 25, 50]
print("paso 1:", calor_explicito(u0, 0.25, 1))
print("paso 2:", calor_explicito(u0, 0.25, 2))
print("paso 60:", [round(t, 2) for t in calor_explicito(u0, 0.25, 60)])
