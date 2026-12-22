# Funciones y gráficas: tabla de valores de f(x) = x² − 4 y dónde cruza el eje x


def f(x):
    return x**2 - 4


for x in range(-3, 4):  # paso 1: elegir varios x
    y = f(x)  # paso 2: calcular f(x)
    if y > 0:  # paso 3: mirar el signo
        signo = "arriba del eje"
    elif y < 0:
        signo = "abajo del eje"
    else:
        signo = "¡sobre el eje: raíz!"
    print(f"x = {x:2}   f(x) = {y:3}   {signo}")
