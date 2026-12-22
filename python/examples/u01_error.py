# Error verdadero y error aproximado: ¿cuándo dejar de sumar términos?
# Calculamos e^0.5 sumando 1 + x + x²/2! + x³/3! + ... hasta tener 3 cifras significativas
import math


def errores(verdadero, aproximado):
    absoluto = abs(verdadero - aproximado)  # paso 1: en las unidades del dato
    relativo = absoluto / abs(verdadero)  # paso 2: comparado con el tamaño del valor
    return absoluto, relativo


def serie_exp(x, cifras):
    tolerancia = 0.5 * 10 ** (2 - cifras)  # en %: garantiza esas cifras significativas
    suma, termino, n = 0.0, 1.0, 0
    while True:
        anterior = suma
        suma = suma + termino
        n = n + 1
        aproximado = abs((suma - anterior) / suma) * 100  # paso 3: sin saber el valor real
        print(f"{n} términos: {suma:.6f}   error aproximado {aproximado:.4f} %")
        if n > 1 and aproximado < tolerancia:  # paso 4: criterio de parada
            return suma
        termino = termino * x / n


print("puente:", errores(10000, 9999), "remache:", errores(10, 9))
valor = serie_exp(0.5, 3)
print(f"error verdadero: {errores(math.exp(0.5), valor)[1] * 100:.4f} %")
