# Método de Taylor con tres términos: usa también la curvatura (la segunda derivada)
# Café: T' = -0.1·(T - 20), y derivando otra vez: T'' = -0.1·T' = 0.01·(T - 20)


def f(t, T):
    return -0.1 * (T - 20)


def df(t, T):
    return 0.01 * (T - 20)


def taylor2(f, df, t, y, h, pasos):
    for _ in range(pasos):
        y = y + h * f(t, y) + h**2 / 2 * df(t, y)  # pasos 1 y 2: recta + curvatura
        t = t + h  # paso 3: el reloj avanza
        print(f"t = {t:g} min: T = {y:.4f} °C")
    return y


taylor2(f, df, 0, 90, 2, 5)
