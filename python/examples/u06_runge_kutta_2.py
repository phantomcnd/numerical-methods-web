# Runge-Kutta de orden 2 (Heun): probar el paso y promediar las dos pendientes
# Café: T' = -0.1·(T - 20)


def f(t, T):
    return -0.1 * (T - 20)


def heun(f, t, y, h, pasos):
    for _ in range(pasos):
        k1 = f(t, y)  # paso 1: pendiente al inicio
        k2 = f(t + h, y + h * k1)  # paso 2: pendiente al final de un paso de prueba
        y = y + h * (k1 + k2) / 2  # paso 3: avanzar con el promedio
        t = t + h
        print(f"t = {t:g} min: T = {y:.4f} °C")
    return y


heun(f, 0, 90, 2, 5)
