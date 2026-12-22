# Método de Euler: un café a 90 °C se enfría en una sala a 20 °C
# Ley de enfriamiento de Newton: T' = -0.1·(T - 20)   (°C por minuto)


def f(t, T):
    return -0.1 * (T - 20)


def euler(f, t, y, h, pasos):
    for _ in range(pasos):
        pendiente = f(t, y)  # paso 1: la pendiente donde estamos
        y = y + h * pendiente  # paso 2: avanzar en línea recta un paso h
        t = t + h  # paso 3: el reloj avanza
        print(f"t = {t:g} min: T = {y:.4f} °C")
    return y


euler(f, 0, 90, 2, 5)  # de 0 a 10 minutos, con pasos de 2 minutos
