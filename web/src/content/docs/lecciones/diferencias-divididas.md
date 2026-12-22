---
title: Diferencias divididas de Newton
description: Construir el polinomio de interpolación término a término con una tabla de restas, sin resolver un sistema de ecuaciones.
unidad: u04-interpolacion
orden: 2
borrador: false
idea: Una tabla de restas y divisiones da los coeficientes; cada punto nuevo agrega un término sin tocar los anteriores.
formula: p(x) = c_0 + c_1(x - x_0) + c_2(x - x_0)(x - x_1) + \dots
codigo: u04_diferencias_divididas.py
aplicaciones:
  - metodos-de-adams
referencias:
  - burden-analisis-numerico
  - chapra-metodos-numericos-para-ingenieros
videos:
  - id: qjdwsFmUIcU
    titulo: "Diferencias Divididas (Polinomio de Interpolación de Newton) EJEMPLO 1"
    canal: "Más práctica Menos Teoría"
---

## 1. El problema

Volvamos al dron: medimos su altura en $x = 0, 1, 2, 3$ s y obtuvimos $1, 3, 3, 7$ m. Con [Vandermonde](../vandermonde/) encontramos el polinomio, pero tuvimos que resolver un sistema.

Ahora llega una medición más, en $x = 4$ s. Con Vandermonde hay que armar una matriz más grande y **resolver todo de nuevo**: los cuatro coeficientes anteriores cambian. ¿Habrá una forma de escribir el polinomio que **aproveche** lo ya calculado?

## 2. La idea en una frase

Una tabla de restas y divisiones da los coeficientes; cada punto nuevo agrega un término sin tocar los anteriores.

## 3. Analogía

Piensa en dar indicaciones para llegar a una casa: "camina hasta la esquina; después dobla a la izquierda; después sigue dos cuadras". Si mañana la casa se muda una cuadra más allá, **no repites todo**: agregas "y luego una cuadra más". El polinomio de Newton se arma así: cada término es una corrección que **no estropea** los puntos ya visitados.

## 4. Míralo

Mueve el control **Paso**. Con 1 punto, $p(x) = 1$. Con 2 puntos **se suma** $2x$, que vale $0$ en $x = 0$: el primer punto sigue cumpliéndose. Con 3 se suma $-x(x-1)$, que vale $0$ en $x = 0$ y en $x = 1$. Y así.

Compara la tabla con la de [Vandermonde](../vandermonde/): aquí cada fila agrega **un** coeficiente y los anteriores quedan igual.

## 5. A mano

**Pasos 1 y 2**, la tabla de diferencias divididas. Cada columna nueva se calcula con la anterior: **(el de abajo − el de arriba) / (distancia entre sus $x$)**. La distancia abarca todos los puntos que esa diferencia involucra.

| $x$ | $y$ | orden 1 | orden 2 | orden 3 |
|---|---|---|---|---|
| 0 | **1** | | | |
| | | $\frac{3 - 1}{1 - 0} = \mathbf{2}$ | | |
| 1 | 3 | | $\frac{0 - 2}{2 - 0} = \mathbf{-1}$ | |
| | | $\frac{3 - 3}{2 - 1} = 0$ | | $\frac{2 - (-1)}{3 - 0} = \mathbf{1}$ |
| 2 | 3 | | $\frac{4 - 0}{3 - 1} = 2$ | |
| | | $\frac{7 - 3}{3 - 2} = 4$ | | |
| 3 | 7 | | | |

**Paso 3**, los coeficientes son los primeros de cada columna (en negrita): $c_0 = 1$, $c_1 = 2$, $c_2 = -1$, $c_3 = 1$.

$$
p(x) = 1 + 2x - x(x - 1) + x(x - 1)(x - 2)
$$

**Paso 4**, evaluar en $x = 1.5$:

$$
\begin{aligned}
p(1.5) &= 1 + 3 - 0.75 + (1.5)(0.5)(-0.5)\\
&= 1 + 3 - 0.75 - 0.375 = 2.875
\end{aligned}
$$

El mismo resultado que con Vandermonde. Si multiplicas todo, sale $1 + 5x - 4x^2 + x^3$: **es el mismo polinomio**, escrito de otra forma.

**El punto nuevo.** Con $(4, 5)$ basta agregar una fila diagonal a la tabla. Sale un solo coeficiente nuevo, $c_4 = -\frac{2}{3}$, y el polinomio crece con un término:

$$
p(x) = \underbrace{1 + 2x - x(x - 1) + x(x - 1)(x - 2)}_{\text{lo de antes, intacto}} - \tfrac{2}{3}\,x(x - 1)(x - 2)(x - 3)
$$

## 6. La fórmula

$$
\begin{aligned}
p(x) = c_0 &+ c_1(x - x_0) + c_2(x - x_0)(x - x_1)\\
&+ \dots + c_n(x - x_0)\cdots(x - x_{n-1})
\end{aligned}
$$

$$
f[x_i, x_{i+1}] = \frac{y_{i+1} - y_i}{x_{i+1} - x_i}
$$

$$
f[x_i, x_{i+1}, x_{i+2}] = \frac{f[x_{i+1}, x_{i+2}] - f[x_i, x_{i+1}]}{x_{i+2} - x_i}
$$

- $f[\dots]$: una **diferencia dividida**, una casilla de la tabla. Las de orden más alto siguen la misma regla: (la de abajo − la de arriba) / (distancia entre la primera y la última $x$).
- $c_k = f[x_0, \dots, x_k]$: los coeficientes son la diagonal de arriba de la tabla.
- Cada producto $(x - x_0)\cdots(x - x_{k-1})$ vale **cero** en los puntos anteriores. Por eso agregar un término no estropea los puntos ya cumplidos.

**Diferencias finitas.** Si las $x$ están igualmente espaciadas (aquí la distancia es $h = 1$), basta restar sin dividir: $\Delta y = 2, 0, 4$, luego $\Delta^2 y = -2, 4$ y $\Delta^3 y = 6$. La relación es $c_k = \frac{\Delta^k y_0}{k!\, h^k}$; por ejemplo, $c_3 = \frac{6}{3! \cdot 1} = 1$.

## 7. El código mínimo

La primera función arma la tabla columna por columna (pasos 1 y 2). Los coeficientes son el primer valor de cada columna (paso 3). La segunda evalúa el polinomio acumulando el producto $(x - x_0)(x - x_1)\cdots$ (paso 4).

## 8. Pruébalo

Pulsa **Ejecutar** y compara la tabla con la de la sección 5. Agrega el punto `(4, 5)` al final de `xs` y `ys`: los cuatro primeros coeficientes **no cambian** y aparece uno nuevo, `-0.666…`. Luego desordena los puntos, por ejemplo `xs = [3, 0, 1, 2]` y `ys = [7, 1, 3, 3]`: los coeficientes cambian, pero ¿cambia `p(1.5)`?

## 9. ¿Cuándo falla?

- **Dos puntos con la misma $x$** hacen dividir por cero en la tabla: no existe una función que pase por ambos.
- **Tiene los mismos límites que cualquier polinomio de interpolación**: con muchos puntos equiespaciados oscila en los bordes (fenómeno de Runge), y fuera de los datos se dispara. Newton cambia la forma de calcular, no el polinomio.
- **El orden de los puntos importa para el redondeo.** El polinomio es el mismo, pero con muchos puntos conviene agregarlos empezando por los más cercanos al valor que se quiere estimar.

## 10. En el software real

- **Simulación en el tiempo**: los métodos de Adams, que veremos en la Unidad 6, se deducen de un polinomio de Newton que pasa por los últimos pasos calculados. Agregar o quitar pasos es agregar o quitar términos.
- **Tablas de funciones**: antes de las calculadoras, los libros de tablas de logaritmos y senos incluían columnas de diferencias para interpolar entre filas. Charles Babbage diseñó su "máquina de diferencias" para calcularlas sin errores humanos.

## 11. Compáralo

| | [Vandermonde](../vandermonde/) | Newton | [Lagrange](../lagrange/) |
|---|---|---|---|
| Herramienta | Sistema de ecuaciones | Tabla de restas | Fórmula directa |
| Trabajo | $n^3$ | $n^2$ | $n^2$ |
| Agregar un punto | Rehacer todo | Un término más | Rehacer todo |
| Forma del polinomio | $a_0 + a_1 x + a_2 x^2 + \dots$ | Productos $(x - x_0)(x - x_1)\cdots$ | Suma de "interruptores" |

## 12. Practica y resume

**Resumen:** Newton escribe el polinomio de interpolación como una suma de términos $c_k (x - x_0)\cdots(x - x_{k-1})$. Los coeficientes salen de una tabla de diferencias divididas, sin resolver sistemas. Agregar un punto agrega una fila a la tabla y un término al polinomio, sin rehacer nada.

**Autoevaluación**
1. Arma la tabla para $(1, 2)$, $(2, 5)$ y $(4, 11)$ y escribe el polinomio de Newton.
2. ¿Por qué el término $c_2 (x - x_0)(x - x_1)$ no cambia el valor del polinomio en $x_0$ ni en $x_1$?
3. Con puntos igualmente espaciados, ¿cómo pasas de las diferencias finitas a los coeficientes de Newton?
