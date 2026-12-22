# NumPy mínimo: arreglos y operaciones con todos los elementos a la vez
import numpy as np

celsius = np.array([20, 25, 30, 35])  # paso 1: un arreglo
fahrenheit = celsius * 9 / 5 + 32  # paso 2: la cuenta se aplica a cada elemento
print("°F:", fahrenheit)
print("promedio:", fahrenheit.mean(), " máximo:", fahrenheit.max())

x = np.linspace(0, 2, 5)  # paso 3: 5 números igualmente espaciados entre 0 y 2
y = x**2  # paso 4: evaluar una función en todos los puntos
print("x:", x)
print("y:", y)

# Sin NumPy haría falta un for:
y_lista = [xi**2 for xi in [0, 0.5, 1, 1.5, 2]]
print("con lista:", y_lista)
