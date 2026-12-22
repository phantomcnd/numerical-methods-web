---
title: Interpolación de Lagrange
description: Escribir directamente el polinomio que pasa por unos puntos, como una suma de piezas que se encienden solo en su punto.
unidad: u04-interpolacion
orden: 3
borrador: false
idea: A cada punto le toca una pieza que vale 1 en su x y 0 en las demás; multiplicadas por las alturas y sumadas, dan el polinomio.
formula: p(x) = \sum_{i=0}^{n} y_i\, L_i(x), \qquad L_i(x) = \prod_{j \ne i} \frac{x - x_j}{x_i - x_j}
codigo: u04_lagrange.py
aplicaciones:
  - compartir-secretos
referencias:
  - burden-analisis-numerico
  - chapra-metodos-numericos-para-ingenieros
videos:
  - id: CeYKhxfmneI
    titulo: "Interpolacion de Lagrange. Ejemplo Resuelto"
    canal: "Matemáticas con Carito"
---

## 1. El problema

Seguimos con el dron, que estaba a $1, 3, 3, 7$ m en $x = 0, 1, 2, 3$ s. Con [Vandermonde](../vandermonde/) resolvimos un sistema y con [Newton](../diferencias-divididas/) armamos una tabla. ¿Se puede **escribir el polinomio de una vez**, sin sistema ni tabla, solo mirando los puntos?

Sí. La idea de Lagrange es tan directa que se usa más para **razonar** y **demostrar** que para calcular, y aparece en lugares inesperados, como la criptografía.

## 2. La idea en una frase

A cada punto le toca una pieza que vale 1 en su x y 0 en las demás; multiplicadas por las alturas y sumadas, dan el polinomio.

## 3. Analogía

Imagina un tablero de luces con un **interruptor por punto**. El interruptor del punto 1 enciende su luz cuando estás exactamente en $x_1$, y la apaga en todos los demás puntos. Si cada luz brilla con la altura de su punto ($y_i$) y sumas todas, en cada punto medido solo brilla **una** luz: la suya. La suma pasa por todos los puntos.

## 4. Míralo

Mueve el control **Paso**. Los primeros cuatro pasos muestran cada término $y_i \cdot L_i(x)$: fíjate en que pasa por **su** punto y cruza el cero en las otras tres $x$ (los puntos sobre el eje). El último paso los suma: la curva pasa por los cuatro puntos y coincide con el polinomio punteado.

## 5. A mano

**Paso 1**, la pieza de cada punto. Para que $L_0$ valga $0$ en $x = 1, 2, 3$, se multiplican los factores $(x - 1)(x - 2)(x - 3)$. Para que valga $1$ en $x = 0$, se divide por lo que eso da en $x = 0$, es decir $(0 - 1)(0 - 2)(0 - 3) = -6$:

$$
\begin{aligned}
L_0(x) &= \frac{(x - 1)(x - 2)(x - 3)}{(0 - 1)(0 - 2)(0 - 3)} = \frac{(x - 1)(x - 2)(x - 3)}{-6}\\[4pt]
L_1(x) &= \frac{x\,(x - 2)(x - 3)}{(1)(-1)(-2)} = \frac{x\,(x - 2)(x - 3)}{2}\\[4pt]
L_2(x) &= \frac{x\,(x - 1)(x - 3)}{(2)(1)(-1)} = \frac{x\,(x - 1)(x - 3)}{-2}\\[4pt]
L_3(x) &= \frac{x\,(x - 1)(x - 2)}{(3)(2)(1)} = \frac{x\,(x - 1)(x - 2)}{6}
\end{aligned}
$$

Evaluadas en $x = 1.5$:

$$
\begin{aligned}
L_0(1.5) &= \frac{(0.5)(-0.5)(-1.5)}{-6} = -0.0625\\
L_1(1.5) &= \frac{(1.5)(-0.5)(-1.5)}{2} = 0.5625\\
L_2(1.5) &= \frac{(1.5)(0.5)(-1.5)}{-2} = 0.5625\\
L_3(1.5) &= \frac{(1.5)(0.5)(-0.5)}{6} = -0.0625
\end{aligned}
$$

Suman $1$, como debe ser: si todas las alturas fueran iguales, el polinomio sería esa constante.

**Paso 2**, multiplicar por las alturas y sumar:

$$
\begin{aligned}
p(1.5) &= 1(-0.0625) + 3(0.5625)\\
&\quad + 3(0.5625) + 7(-0.0625) = 2.875
\end{aligned}
$$

El mismo valor que con Vandermonde y con Newton.

## 6. La fórmula

$$
p(x) = \sum_{i=0}^{n} y_i\, L_i(x)
\qquad\qquad
L_i(x) = \prod_{j \ne i} \frac{x - x_j}{x_i - x_j}
$$

- $\sum$ (sigma): suma; $\prod$ (pi mayúscula): **multiplica** todos los factores, uno por cada $j$ distinto de $i$.
- $L_i(x)$: la pieza del punto $i$. Vale $1$ en $x_i$ (cada fracción es $\frac{x_i - x_j}{x_i - x_j} = 1$) y $0$ en cualquier otro $x_j$ (aparece el factor $x_j - x_j = 0$).
- Por eso $p(x_k) = y_k$ para todos los puntos: en $x_k$ solo sobrevive el término $y_k \cdot 1$.

## 7. El código mínimo

`base` calcula la pieza $L_i(x)$ multiplicando un factor por cada otro punto (paso 1). `lagrange` suma $y_i \cdot L_i(x)$ (paso 2). No hay sistema ni tabla: son dos bucles.

## 8. Pruébalo

Pulsa **Ejecutar**: verás las cuatro piezas en $x = 1.5$ y el resultado $2.875$. Cambia el `1.5` del primer `print` por `1`: ¿qué valores toman las piezas en un punto medido? Después cambia una sola altura, por ejemplo `ys = [1, 3, 3, 10]`, y piensa: ¿por qué no hay que recalcular las piezas $L_i$, solo la suma?

## 9. ¿Cuándo falla?

- **Dos puntos con la misma $x$** dan un denominador $x_i - x_j = 0$.
- **Agregar un punto obliga a rehacer todas las piezas**, porque cada $L_i$ tiene un factor por cada punto. Para eso es mejor [Newton](../diferencias-divididas/). Existe una versión mejorada, la "fórmula baricéntrica", que lo evita y es la que usan las librerías.
- **El fenómeno de Runge.** Con la función $\frac{1}{1 + 25x^2}$ y puntos equiespaciados en $[-1, 1]$, el polinomio se aleja de la función cerca de los extremos: el error máximo es $0.44$ con 5 puntos, $1.9$ con 11 y ¡$60$ con 21! **Más puntos no siempre es mejor.** La salida son los [trazadores](../trazador-lineal/), o elegir los puntos más juntos cerca de los bordes (nodos de Chebyshev).

## 10. En el software real

- **Criptografía (esquema de Shamir)**: una clave secreta se esconde como el valor en $x = 0$ de un polinomio, y cada persona recibe un punto. Con suficientes puntos, Lagrange reconstruye $p(0)$; con uno menos, la clave queda completamente oculta.
- **SciPy**: `scipy.interpolate.lagrange` existe para enseñar, pero la documentación advierte que es inestable con más de unos 20 puntos. Para uso real está `BarycentricInterpolator`, que aplica la fórmula baricéntrica.

## 11. Compáralo

| | [Vandermonde](../vandermonde/) | [Newton](../diferencias-divididas/) | Lagrange |
|---|---|---|---|
| Idea | Una ecuación por punto | Un término por punto | Una pieza por punto |
| Hay que resolver | Un sistema | Una tabla | Nada: fórmula directa |
| Agregar un punto | Rehacer todo | Un término más | Rehacer todas las piezas |
| Cambiar una altura $y_i$ | Resolver de nuevo | Rehacer la tabla | Solo rehacer la suma |
| Ideal para | Entender | Calcular | Razonar y demostrar |

## 12. Practica y resume

**Resumen:** Lagrange escribe el polinomio de interpolación como $\sum y_i L_i(x)$. Cada pieza $L_i$ vale $1$ en su punto y $0$ en los demás, así que la suma pasa por todos. Es el mismo polinomio de siempre, escrito de la forma más directa.

**Autoevaluación**
1. Escribe las piezas $L_0$, $L_1$ y $L_2$ para $x = 1, 2, 4$ y calcula el polinomio en $x = 3$ si las alturas son $2, 5, 11$.
2. ¿Cuánto vale $L_2(x)$ en $x = x_0$? ¿Por qué?
3. ¿Qué método usarías si los puntos llegan de uno en uno? ¿Y si las $x$ son fijas pero las alturas cambian cada día?
