# Error de truncamiento contra error de redondeo al derivar numéricamente
# f(x) = x³ en x = 1: la derivada exacta es 3


def f(x):
    return x * x * x


def derivada_adelante(f, x, h):
    return (f(x + h) - f(x)) / h  # paso 1: pendiente entre x y x + h


for k in range(1, 17):
    h = 1 / 10**k  # paso 2: h cada vez más pequeño
    error = abs(derivada_adelante(f, 1, h) - 3)  # paso 3: comparar con el valor exacto
    print(f"h = 1e-{k:<2}  error = {error:.1e}")
