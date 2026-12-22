# Interpolación paramétrica: una curva que se cruza a sí misma
# Puntos en orden: (0, 0) → (2, 2) → (0, 2) → (2, 0)


def base(xs, i, x):  # el "interruptor" de Lagrange (lección anterior)
    L = 1
    for j in range(len(xs)):
        if j != i:
            L = L * (x - xs[j]) / (xs[i] - xs[j])
    return L


def lagrange(xs, ys, x):
    return sum(ys[i] * base(xs, i, x) for i in range(len(xs)))


def curva(puntos, t):
    ts = list(range(len(puntos)))  # paso 1: numerar los puntos: t = 0, 1, 2, 3
    x = lagrange(ts, [p[0] for p in puntos], t)  # paso 2: interpolar x(t)…
    y = lagrange(ts, [p[1] for p in puntos], t)  # paso 3: …e y(t) por separado
    return x, y


puntos = [(0, 0), (2, 2), (0, 2), (2, 0)]
for t in [0.5, 1.5, 2.5]:
    print(f"t = {t}:", curva(puntos, t))
