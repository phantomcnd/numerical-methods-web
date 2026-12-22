"""Unidad 1: error, punto flotante y polinomio de Taylor."""

import math


def error_absoluto(verdadero, aproximado):
    """|verdadero − aproximado|: cuánto nos equivocamos, en las unidades del dato."""
    return abs(verdadero - aproximado)


def error_relativo(verdadero, aproximado):
    """|verdadero − aproximado| / |verdadero|: el error comparado con el tamaño del valor."""
    if verdadero == 0:
        raise ValueError("el error relativo no está definido si el valor verdadero es 0")
    return abs(verdadero - aproximado) / abs(verdadero)


def tolerancia_cifras(n):
    """Tolerancia en % que garantiza al menos n cifras significativas (Scarborough)."""
    return 0.5 * 10 ** (2 - n)


def serie_exponencial(x, cifras, max_terminos=100):
    """Suma 1 + x + x²/2! + ... hasta que el error aproximado sea menor que la tolerancia.

    Devuelve una lista de filas (términos, aproximación, error verdadero %, error aproximado %).
    El error aproximado de la primera fila es None (todavía no hay valor anterior).
    """
    tolerancia = tolerancia_cifras(cifras)
    exacto = math.exp(x)
    suma, termino, filas = 0.0, 1.0, []
    for n in range(max_terminos):
        anterior = suma
        suma += termino
        aproximado = None if n == 0 else 100 * abs((suma - anterior) / suma)
        filas.append((n + 1, suma, 100 * error_relativo(exacto, suma), aproximado))
        if aproximado is not None and aproximado < tolerancia:
            break
        termino *= x / (n + 1)
    return filas


def a_binario(x, bits):
    """Primeros bits de la parte fraccionaria de x (0 ≤ x < 1), multiplicando por 2."""
    if not 0 <= x < 1:
        raise ValueError("x debe estar entre 0 (incluido) y 1 (excluido)")
    digitos = []
    for _ in range(bits):
        x *= 2
        bit = int(x)
        digitos.append(str(bit))
        x -= bit
    return "0." + "".join(digitos)


def valor_binario(cadena):
    """Valor decimal de una fracción binaria escrita como '0.0001...'."""
    return sum(int(b) / 2 ** (i + 1) for i, b in enumerate(cadena.split(".")[1]))


def epsilon_maquina():
    """El número más pequeño que, sumado a 1, da algo distinto de 1 (en float de 64 bits)."""
    eps = 1.0
    while 1.0 + eps / 2 != 1.0:
        eps /= 2
    return eps


def derivada_adelante(f, x, h):
    """(f(x + h) − f(x)) / h."""
    return (f(x + h) - f(x)) / h


def errores_derivada(f, derivada_exacta, x, exponentes):
    """Error de la diferencia hacia adelante con h = 10^(−k) para cada k de exponentes."""
    filas = []
    for k in exponentes:
        h = 1 / 10**k  # 10**k es un entero exacto; dividir da el h más cercano posible
        filas.append((h, abs(derivada_adelante(f, x, h) - derivada_exacta)))
    return filas


def polinomio_taylor(derivadas, x0, x):
    """Σ f⁽ᵏ⁾(x0)·(x − x0)ᵏ / k!, con derivadas = [f(x0), f'(x0), f''(x0), ...]."""
    return sum(d * (x - x0) ** k / math.factorial(k) for k, d in enumerate(derivadas))


def derivadas_cos(x0, n):
    """[cos(x0), −sen(x0), −cos(x0), sen(x0), ...]: las n primeras derivadas de cos en x0."""
    ciclo = [math.cos(x0), -math.sin(x0), -math.cos(x0), math.sin(x0)]
    return [ciclo[k % 4] for k in range(n)]


def taylor_cos(x, terminos):
    """Serie de cos alrededor de 0 con los primeros términos distintos de cero."""
    return sum((-1) ** k * x ** (2 * k) / math.factorial(2 * k) for k in range(terminos))
