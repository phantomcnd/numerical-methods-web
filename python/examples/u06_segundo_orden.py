# EDO de segundo orden: la suspensión de un auto después de un bache
#   x'' = -4·x - 0.4·x'    (resorte que empuja de vuelta + amortiguador que frena)
#   x(0) = 1 (cm), x'(0) = 0


def g(t, x, v):
    return -4 * x - 0.4 * v


def f(t, u):  # paso 1: convertir en sistema con u = [x, v], donde v = x'
    x, v = u
    return [v, g(t, x, v)]


def rk4_sistema(f, t, u, h):  # paso 2: RK4 para sistemas (lección anterior)
    k1 = f(t, u)
    k2 = f(t + h / 2, [u[i] + h / 2 * k1[i] for i in range(2)])
    k3 = f(t + h / 2, [u[i] + h / 2 * k2[i] for i in range(2)])
    k4 = f(t + h, [u[i] + h * k3[i] for i in range(2)])
    return [u[i] + h * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i]) / 6 for i in range(2)]


u, h = [1, 0], 0.25
for paso in range(1, 41):  # paso 3: avanzar hasta t = 10 s
    u = rk4_sistema(f, (paso - 1) * h, u, h)
    if paso % 8 == 0 or paso == 1:
        print(f"t = {paso * h:g} s: x = {u[0]:.4f} cm, v = {u[1]:.4f} cm/s")
