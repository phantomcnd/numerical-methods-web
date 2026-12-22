# Ecuación de onda: una cuerda de guitarra pulsada en el centro
# Extremos fijos; parte quieta con forma de triángulo (altura 0.5 en el centro)


def onda(u0, r, pasos):
    r2 = r * r  # r = c·Δt/Δx: debe ser ≤ 1
    n = len(u0)
    anterior = list(u0)
    actual = list(u0)
    for i in range(1, n - 1):  # paso 1: primer paso especial (la cuerda parte quieta)
        actual[i] = u0[i] + r2 / 2 * (u0[i + 1] - 2 * u0[i] + u0[i - 1])
    for _ in range(pasos - 1):  # paso 3: repetir en el tiempo
        nuevo = list(actual)
        for i in range(1, n - 1):  # paso 2: depende de AHORA y del paso ANTERIOR
            curvatura = actual[i + 1] - 2 * actual[i] + actual[i - 1]
            nuevo[i] = 2 * actual[i] - anterior[i] + r2 * curvatura
        anterior, actual = actual, nuevo
    return actual


u0 = [0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.4, 0.3, 0.2, 0.1, 0]
for pasos in [1, 2, 5, 10, 20]:
    print(f"paso {pasos}:", [round(y, 2) + 0 for y in onda(u0, 1, pasos)])  # + 0 evita "-0.0"
