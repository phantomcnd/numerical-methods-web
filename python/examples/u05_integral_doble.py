# Integral doble: volumen de tierra de una loma sobre un terreno de 1 × 1 (en hm)
# Altura de la loma: z = e^(-(x² + y²))
import math


def altura(x, y):
    return math.exp(-(x**2 + y**2))


def trapecio(f, a, b, n):
    h = (b - a) / n
    suma = (f(a) + f(b)) / 2
    for i in range(1, n):
        suma = suma + f(a + i * h)
    return h * suma


def integral_doble(f, ax, bx, ay, by, n):
    def corte(x):  # paso 1: área de un corte de la loma a la distancia x
        return trapecio(lambda y: f(x, y), ay, by, n)

    return trapecio(corte, ax, bx, n)  # paso 2: sumar los cortes a lo largo de x


print("con 2 tramos por lado:", integral_doble(altura, 0, 1, 0, 1, 2))
print("con 16 tramos por lado:", integral_doble(altura, 0, 1, 0, 1, 16))
