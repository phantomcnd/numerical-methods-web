---
title: Regresión lineal múltiple
description: Ajustar un modelo que depende de dos o más variables a la vez, como un plano en lugar de una recta.
unidad: u08-regresion
orden: 4
borrador: false
idea: Si la respuesta depende de varias variables, se ajusta y = a0 + a1·x1 + a2·x2 por mínimos cuadrados; las ecuaciones normales se arman igual, con una columna por variable.
formula: y = a_0 + a_1 x_1 + a_2 x_2
codigo: u08_regresion_multiple.py
aplicaciones:
  - multicolinealidad
  - aprendizaje-automatico
referencias:
  - burden-analisis-numerico
  - chapra-metodos-numericos-para-ingenieros
videos:
  - id: 71LvCWew2cA
    titulo: "Ejemplo regresión lineal múltiple en Excel | Regresión lineal múltiple ejercicios resueltos"
    canal: "Tarefa"
---

## 1. El problema

Una heladería anotó sus ventas de seis días junto con la temperatura y la lluvia:

| Día | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Grados sobre 20 °C ($x_1$) | 0 | 2 | 2.5 | 1 | 4 | 7 |
| Lluvia en mm ($x_2$) | 0 | 1 | 2 | 3 | 6 | 2 |
| Helados vendidos, en decenas ($y$) | 5 | 10 | 9 | 0 | 3 | 27 |

Las ventas suben con el calor, pero el día 5 hizo calor y casi no se vendió: llovió mucho. Una sola variable no alcanza para explicar las ventas. ¿Cómo armamos un modelo que use **las dos** a la vez?

## 2. La idea en una frase

Si la respuesta depende de varias variables, se ajusta $y = a_0 + a_1 x_1 + a_2 x_2$ por mínimos cuadrados; las ecuaciones normales se arman igual, con una columna por variable.

## 3. Analogía

Con una variable, buscábamos una varilla que pasara cerca de clavos en una pared. Con dos variables, los datos son puntos flotando en una habitación (temperatura, lluvia y ventas) y buscamos una **lámina plana** que pase lo más cerca posible de todos. La inclinación hacia un lado ($a_1$) dice cuánto importa el calor; hacia el otro lado ($a_2$), cuánto importa la lluvia.

## 4. Míralo

Como el plano vive en 3D, el gráfico muestra otra cosa: cada punto es un día, con las ventas **medidas** en el eje horizontal y las ventas que **predice** el modelo en el vertical. Si el modelo fuera perfecto, todos los puntos caerían sobre la línea punteada (predicho = medido). Mueve el control: con **solo temperatura** ($r^2 = 0.64$) varios puntos quedan lejos; con **solo lluvia** ($r^2 = 0.07$) casi no se explica nada; con **las dos** ($r^2 = 1$) todos caen en la diagonal.

## 5. A mano

Buscamos $y = a_0 + a_1 x_1 + a_2 x_2$.

**Paso 1. Calcular las sumas** ($n = 6$):

| $\sum x_1$ | $\sum x_2$ | $\sum x_1^2$ | $\sum x_1 x_2$ | $\sum x_2^2$ | $\sum y$ | $\sum x_1 y$ | $\sum x_2 y$ |
|---|---|---|---|---|---|---|---|
| 16.5 | 14 | 76.25 | 48 | 54 | 54 | 243.5 | 100 |

Por ejemplo, $\sum x_1 x_2 = 0(0) + 2(1) + 2.5(2) + 1(3) + 4(6) + 7(2) = 48$.

**Paso 2. Armar las ecuaciones normales.** Igual que en la regresión polinomial, pero las "potencias" ahora son las variables: la casilla de la fila de $x_j$ y la columna de $x_k$ es $\sum x_j x_k$.

$$
\begin{aligned}
6a_0 + 16.5a_1 + 14a_2 &= 54 \\
16.5a_0 + 76.25a_1 + 48a_2 &= 243.5 \\
14a_0 + 48a_1 + 54a_2 &= 100
\end{aligned}
$$

**Paso 3. Resolver** con [eliminación de Gauss](../gauss/):

$$
a_0 = 5, \quad a_1 = 4, \quad a_2 = -3
$$

El modelo es $y = 5 + 4x_1 - 3x_2$: cada grado de calor suma 4 decenas de helados y cada milímetro de lluvia resta 3.

**Paso 4. Comprobar** con el día 5: $5 + 4(4) - 3(6) = 5 + 16 - 18 = 3$. ✓ Y en la primera ecuación: $6(5) + 16.5(4) + 14(-3) = 30 + 66 - 42 = 54$. ✓

Estos datos son de un ejemplo de libro y el plano pasa **exactamente** por todos ($r^2 = 1$). Con datos reales siempre quedan residuos.

## 6. La fórmula

$$
y = a_0 + a_1 x_1 + a_2 x_2
$$

Las ecuaciones normales para dos variables son:

$$
\begin{bmatrix} n & \sum x_1 & \sum x_2 \\ \sum x_1 & \sum x_1^2 & \sum x_1 x_2 \\ \sum x_2 & \sum x_1 x_2 & \sum x_2^2 \end{bmatrix}
\begin{bmatrix} a_0 \\ a_1 \\ a_2 \end{bmatrix}
=
\begin{bmatrix} \sum y \\ \sum x_1 y \\ \sum x_2 y \end{bmatrix}
$$

- $a_0$: ventas esperadas cuando $x_1 = 0$ y $x_2 = 0$.
- $a_1$: cuánto cambia $y$ si $x_1$ sube 1 y $x_2$ se queda igual.
- $a_2$: cuánto cambia $y$ si $x_2$ sube 1 y $x_1$ se queda igual.

Con $p$ variables el sistema tiene $p + 1$ ecuaciones. La regresión polinomial es un caso particular: usa $x_1 = x$, $x_2 = x^2$, etc.

## 7. El código mínimo

En `ecuaciones_normales`, la línea *paso 1* arma tres columnas: una de unos (para $a_0$), la de $x_1$ y la de $x_2$. La línea *paso 2* multiplica cada par de columnas y suma: eso da cada casilla de la matriz. `resolver` es Gauss (*paso 3*).

## 8. Pruébalo

Ejecuta el código y compara con la sección 5. Después cambia el último dato de `y` de `27` a `25` (un día con menos ventas). ¿Siguen saliendo coeficientes enteros? Prueba también a agregar un séptimo día (5 °C sobre 20, sin lluvia y 24 decenas vendidas) al final de las tres listas: ¿por qué los coeficientes ya no salen exactos?

## 9. ¿Cuándo falla?

- **Variables que se repiten (multicolinealidad).** Si $x_2$ es casi igual a un múltiplo de $x_1$ (por ejemplo, temperatura en °C y en °F), la matriz es casi singular: los coeficientes salen enormes y cambian mucho con pequeños cambios en los datos.
- **Escalas muy distintas.** Si una variable va de 0 a 1 y otra de 0 a 1 000 000, la matriz queda mal condicionada. Se suele reescalar cada variable antes de ajustar.
- **Interpretar mal los coeficientes.** $a_2 = -3$ dice que la lluvia baja las ventas *si la temperatura se mantiene igual*. Sin esa condición, la conclusión puede ser engañosa.

## 10. En el software real

- **Multicolinealidad:** las herramientas de estadística avisan cuando dos variables están tan relacionadas que el sistema es casi singular, el mismo problema del número de condición de la Unidad 3.
- **Aprendizaje automático:** `LinearRegression` de scikit-learn ajusta modelos con cientos de variables; internamente resuelve este mismo problema de mínimos cuadrados con métodos estables (SVD o QR).
- **NumPy:** `numpy.linalg.lstsq(A, y)` recibe la matriz con una columna por variable (más una de unos) y devuelve los coeficientes.

## 11. Compáralo

| | Lineal simple | Polinomial | Múltiple |
|---|---|---|---|
| Modelo | $a_0 + a_1 x$ | $a_0 + a_1 x + a_2 x^2$ | $a_0 + a_1 x_1 + a_2 x_2$ |
| Variables | Una | Una (con potencias) | Varias |
| Forma | Recta | Curva | Plano |
| Ecuaciones normales | 2 × 2 | $(m+1) \times (m+1)$ | $(p+1) \times (p+1)$ |

Las tres son el **mismo método**: elegir columnas, armar las ecuaciones normales y resolver.

## 12. Practica y resume

**Resumen:** la regresión múltiple ajusta $y = a_0 + a_1 x_1 + a_2 x_2 + \dots$ por mínimos cuadrados. Cada casilla de las ecuaciones normales es la suma de los productos de dos columnas. Cada coeficiente dice cuánto cambia $y$ con su variable, si las demás quedan fijas.

**Autoevaluación**
1. Con el modelo $y = 5 + 4x_1 - 3x_2$, ¿cuántos helados se esperan con 3 °C sobre 20 y 4 mm de lluvia?
2. ¿Cuántas ecuaciones normales tiene un modelo con 4 variables?
3. ¿Por qué no conviene usar como variables la temperatura en °C y en °F a la vez?
