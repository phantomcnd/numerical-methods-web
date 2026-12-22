---
title: NumPy mínimo
description: Arreglos de números y operaciones con todos sus elementos a la vez, la base para calcular y graficar funciones en Python.
unidad: u00-nivelacion
orden: 2
borrador: false
idea: Un arreglo de NumPy es una lista de números con superpoderes, una sola operación se aplica a todos sus elementos sin escribir un for.
formula: y_i = f(x_i) \quad \text{para todos los } i \text{ a la vez}
codigo: u00_numpy_minimo.py
aplicaciones:
  - cuadernos-jupyter
  - graficos-3d
referencias:
  - chapra-metodos-numericos-para-ingenieros
videos:
  - id: 9H1JbSbM3NM
    titulo: "Introducción a NumPy: ¿Qué son los Arrays y Cómo Crearlos en Python?"
    canal: "Josue Tapia"
---

## 1. El problema

Tienes cuatro temperaturas en grados Celsius y quieres pasarlas a Fahrenheit. Con una lista de Python harías un `for`. Ahora imagina un millón de temperaturas de un sensor, o dibujar la gráfica de una función con mil puntos. Escribir un `for` para cada cuenta es largo y, en Python, lento.

**NumPy** es la librería que usan casi todos los programas científicos de Python para trabajar con muchos números a la vez.

## 2. La idea en una frase

Un **arreglo** de NumPy es una lista de números con superpoderes: una sola operación se aplica a todos sus elementos sin escribir un `for`.

## 3. Analogía

Una lista de Python es como lavar los platos uno por uno a mano. Un arreglo de NumPy es como meterlos todos al lavavajillas: das **una** orden ("lava") y se aplica a todos.

## 4. Míralo

Para dibujar una curva, la computadora calcula unos cuantos puntos y los une con rectas. Mueve el control **Paso**: con 3 puntos la "parábola" es un triángulo; con 5, 9, 17 y 33 puntos (creados con `np.linspace`) se parece cada vez más a la curva real (línea punteada). Así funcionan todas las gráficas del curso.

## 5. A mano

**Paso 1. Crear un arreglo.** `celsius = np.array([20, 25, 30, 35])`.

**Paso 2. Operar con todos a la vez.** `celsius * 9 / 5 + 32` hace la cuenta en cada elemento:

| Celsius | $\times 9/5$ | $+ 32$ |
|---|---|---|
| 20 | 36 | 68 |
| 25 | 45 | 77 |
| 30 | 54 | 86 |
| 35 | 63 | 95 |

Resultado: `[68. 77. 86. 95.]`. El punto después de cada número indica que son decimales (`float`). Después, `.mean()` da el promedio (81.5) y `.max()` el mayor (95).

**Paso 3. Puntos igualmente espaciados.** `np.linspace(0, 2, 5)` reparte 5 números entre 0 y 2, incluidos los extremos. La separación es $\dfrac{2 - 0}{5 - 1} = 0.5$: `[0, 0.5, 1, 1.5, 2]`.

**Paso 4. Evaluar una función.** `y = x**2` eleva cada elemento al cuadrado: `[0, 0.25, 1, 2.25, 4]`. Con esos pares $(x, y)$ se dibuja la gráfica.

## 6. La fórmula

$$
y_i = f(x_i) \quad \text{para todos los } i \text{ a la vez}
$$

- $x_i$: el elemento número $i$ del arreglo `x`.
- $f$: cualquier cuenta: `x**2`, `x * 9 / 5 + 32`, `np.sin(x)`…
- "Para todos a la vez": NumPy hace internamente el `for`, en un lenguaje rápido (C).

**Lo mínimo de NumPy:**

| Para… | Escribe |
|---|---|
| Crear un arreglo | `np.array([1, 2, 3])` |
| $n$ puntos entre $a$ y $b$ | `np.linspace(a, b, n)` |
| Promedio, máximo, suma | `x.mean()`, `x.max()`, `x.sum()` |
| Funciones matemáticas | `np.sin(x)`, `np.exp(x)`, `np.sqrt(x)` |

**Para graficar** (en tu computadora, con matplotlib):

```python
import matplotlib.pyplot as plt
plt.plot(x, y)
plt.show()
```

## 7. El código mínimo

La línea *paso 1* crea el arreglo, la *paso 2* convierte todas las temperaturas de una vez, la *paso 3* crea 5 puntos con `linspace` y la *paso 4* evalúa $x^2$ en todos. Al final se hace lo mismo con una lista y un `for` para comparar.

## 8. Pruébalo

Ejecuta el código (la primera vez tarda unos segundos porque descarga NumPy). Después:

1. Cambia `np.linspace(0, 2, 5)` por `np.linspace(0, 2, 9)`. ¿Cuál es ahora la separación?
2. Cambia `y = x**2` por `y = np.sqrt(x)`.
3. Agrega `print(celsius + fahrenheit)`: ¿se suman elemento por elemento?

## 9. ¿Cuándo falla?

- **Arreglos de distinto tamaño:** sumar un arreglo de 4 elementos con uno de 3 da `ValueError: operands could not be broadcast together`.
- **Listas no son arreglos:** `[1, 2] * 2` en Python **repite** la lista (`[1, 2, 1, 2]`); `np.array([1, 2]) * 2` **multiplica** (`[2, 4]`).
- **Usar `math` con arreglos:** `math.sin(x)` solo acepta un número; con arreglos se usa `np.sin(x)`.
- **Olvidar el `import numpy as np`:** sin esa línea, `np` no existe y aparece `NameError`.

## 10. En el software real

- **Cuadernos Jupyter y ciencia de datos:** pandas, SciPy, scikit-learn y matplotlib están construidos sobre arreglos de NumPy.
- **Gráficos 3D e imágenes:** una imagen es un arreglo de píxeles; aclarar una foto es sumar un número a todo el arreglo, y rotar un modelo 3D es multiplicar sus puntos por una matriz.

## 11. Compáralo

| | Lista de Python | Arreglo de NumPy |
|---|---|---|
| `x * 2` | Repite la lista | Multiplica cada elemento |
| Operar con todos | Necesita un `for` | Una sola línea |
| Velocidad con millones de datos | Lenta | Decenas de veces más rápida |
| Tipos mezclados (texto y números) | Sí | No: todos del mismo tipo |

En el curso usamos listas en el código mínimo para que cada paso se vea, y NumPy cuando importa la velocidad o la gráfica.

## 12. Practica y resume

**Resumen:** NumPy guarda números en arreglos y aplica cada operación a todos los elementos a la vez. `np.linspace` crea puntos igualmente espaciados, y evaluar una función en ellos es la base de cualquier gráfica.

**Autoevaluación**
1. ¿Qué devuelve `np.linspace(0, 1, 3)`?
2. ¿Qué diferencia hay entre `[1, 2, 3] * 2` y `np.array([1, 2, 3]) * 2`?
3. Escribe una línea que calcule $y = 2x + 1$ para `x = np.array([0, 1, 2])`. ¿Qué resultado esperas?
