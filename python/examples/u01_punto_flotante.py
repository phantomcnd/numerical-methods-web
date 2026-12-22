# Punto flotante: por qué 0.1 + 0.2 no da exactamente 0.3


def a_binario(x, bits):  # parte fraccionaria de x en binario
    digitos = ""
    for _ in range(bits):
        x = x * 2  # paso 1: multiplicar por 2
        bit = int(x)  # paso 2: la parte entera es el siguiente bit
        digitos = digitos + str(bit)
        x = x - bit  # paso 3: seguir con la parte fraccionaria
    return "0." + digitos


def epsilon_maquina():
    eps = 1.0
    while 1.0 + eps / 2 != 1.0:  # ¿la computadora todavía nota la mitad?
        eps = eps / 2
    return eps


print("0.1 en binario:", a_binario(0.1, 24), "...")
print("0.1 + 0.2 =", 0.1 + 0.2)
print("¿0.1 + 0.2 == 0.3?", 0.1 + 0.2 == 0.3)
print("¿casi iguales?", abs((0.1 + 0.2) - 0.3) < 1e-9)
total = 0.0
for _ in range(10):
    total = total + 0.1
print("sumar 0.1 diez veces:", total)
print("épsilon de máquina:", epsilon_maquina())
