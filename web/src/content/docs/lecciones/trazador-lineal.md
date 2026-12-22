---
title: Trazadores lineales
description: Interpolar uniendo cada par de puntos vecinos con una recta, en lugar de usar un solo polinomio para todos.
unidad: u04-interpolacion
orden: 4
borrador: false
idea: En vez de un polinomio para todos los puntos, une cada par de puntos vecinos con su propia recta.
formula: S(x) = y_i + \frac{y_{i+1} - y_i}{x_{i+1} - x_i}\,(x - x_i), \quad x_i \le x \le x_{i+1}
codigo: u04_trazador_lineal.py
aplicaciones:
  - degradados-y-animacion
referencias:
  - burden-analisis-numerico
  - chapra-metodos-numericos-para-ingenieros
videos:
  - id: ZhlwSE9e05k
    titulo: "Trazadores Lineales"
    canal: "Octavio Luna Matemáticas"
---

## 1. El problema

Con 4 mediciones del dron, el polinomio de interpolación funciona bien. Pero un dron real registra su altura **cien veces por segundo**: miles de puntos. Un polinomio de grado mil sería imposible de calcular con precisión y, como vimos con el fenómeno de Runge en [Lagrange](../lagrange/), oscilaría como loco cerca de los bordes.

¿Y si en lugar de **una** curva para todos los puntos usamos **muchas curvas sencillas**, una entre cada par de puntos vecinos?

## 2. La idea en una frase

En vez de un polinomio para todos los puntos, une cada par de puntos vecinos con su propia recta.

## 3. Analogía

Es el juego de **unir los puntos** de los libros para colorear: trazas una línea recta del 1 al 2, del 2 al 3, y así. Cada trazo solo depende de sus dos puntos; lo que pase lejos no le afecta. El dibujo final tiene esquinas, pero nunca se desvía de forma loca.

## 4. Míralo

Mueve el control **Paso**: cada paso agrega un tramo recto. La línea punteada es el polinomio de interpolación de las lecciones anteriores, para comparar. En el tramo del medio, de $(1, 3)$ a $(2, 3)$, el trazador es una recta horizontal y da $S(1.5) = 3$, mientras que el polinomio da $2.875$.

## 5. A mano

Con los datos del dron, $(0, 1)$, $(1, 3)$, $(2, 3)$ y $(3, 7)$, hay 3 tramos.

**Estimar en $x = 1.5$.** Paso 1, buscar el tramo: $1 \le 1.5 \le 2$, es el tramo de $(1, 3)$ a $(2, 3)$. Paso 2, la pendiente: $\frac{3 - 3}{2 - 1} = 0$. Paso 3, avanzar por la recta:

$$
S(1.5) = 3 + 0 \cdot (1.5 - 1) = 3
$$

**Estimar en $x = 2.5$.** Tramo de $(2, 3)$ a $(3, 7)$, pendiente $\frac{7 - 3}{3 - 2} = 4$:

$$
S(2.5) = 3 + 4 \cdot (2.5 - 2) = 5
$$

**Estimar en $x = 0.5$.** Tramo de $(0, 1)$ a $(1, 3)$, pendiente $2$: $S(0.5) = 1 + 2 \cdot 0.5 = 2$.

Fíjate en que $S(2.5) = 5$ es justo el promedio de $3$ y $7$: en la mitad del tramo, la recta da la mitad del camino.

## 6. La fórmula

$$
S(x) = y_i + \frac{y_{i+1} - y_i}{x_{i+1} - x_i}\,(x - x_i)
\qquad \text{si } x_i \le x \le x_{i+1}
$$

- $S(x)$: el **trazador** (en inglés, *spline*), una función hecha de pedazos.
- La fracción es la **pendiente** del tramo: cuánto sube $y$ por cada unidad que avanza $x$.
- $(x - x_i)$: cuánto avanzaste desde el inicio del tramo.

**¿Qué tan bueno es?** Si la función real $f$ es suave, el error en un tramo de ancho $h$ cumple $|f(x) - S(x)| \le \frac{h^2}{8}\max|f''|$. Con tramos la mitad de anchos, el error baja a **la cuarta parte**. Más puntos siempre ayudan, al revés que con un polinomio único.

## 7. El código mínimo

Una sola función: recorre los tramos hasta encontrar el que contiene a `x` (paso 1), calcula su pendiente (paso 2) y avanza por la recta (paso 3). Si `x` está fuera de los datos, avisa con un error en lugar de inventar.

## 8. Pruébalo

Pulsa **Ejecutar**. Luego pide `trazador_lineal(xs, ys, 4)`: ¿qué pasa y por qué es mejor que inventar un valor? Por último, agrega muchos puntos de una función conocida, por ejemplo `xs = [0, 0.5, 1, 1.5, 2]` con `ys = [x**2 for x in xs]`, y compara `trazador_lineal(xs, ys, 1.25)` con el valor real $1.25^2 = 1.5625$.

## 9. ¿Cuándo falla?

- **Tiene esquinas.** En cada punto medido la pendiente salta: el dron "subiría" a 2 m/s y de golpe se quedaría quieto (pendiente $0$), y luego a 4 m/s. La altura es continua, pero la velocidad da saltos imposibles. Para curvas suaves está el [trazador cúbico](../trazador-cubico/).
- **Las curvas se aplanan.** Entre puntos, la recta corta por dentro de cualquier curva: si el dron hace una curva entre dos mediciones, el trazador lineal no la ve.
- **Fuera de los datos no hay tramo**: no se puede extrapolar (y no se debería).
- **Las $x$ deben estar ordenadas** para buscar el tramo correcto.

## 10. En el software real

- **Diseño web**: un degradado de CSS como `linear-gradient(red, yellow, blue)` mezcla los colores en línea recta entre cada par vecino. Las animaciones por fotogramas clave hacen lo mismo con posiciones y tamaños.
- **Datos**: `numpy.interp(x, xs, ys)` es exactamente este método, y es lo que dibuja cualquier gráfico de líneas, como los de Excel o matplotlib, al unir los puntos.

## 11. Compáralo

| | Polinomio ([Lagrange](../lagrange/), [Newton](../diferencias-divididas/)) | Trazador lineal | [Trazador cúbico](../trazador-cubico/) |
|---|---|---|---|
| Curvas | Una para todos | Una recta por tramo | Una cúbica por tramo |
| $S(1.5)$ con los datos del dron | 2.875 | 3 | 2.85 |
| Con muchos puntos | Oscila (Runge) | Siempre estable | Siempre estable |
| Suavidad | Totalmente suave | Esquinas en cada punto | Sin esquinas |
| Trabajo | Moderado | Mínimo | Un sistema tridiagonal |

## 12. Practica y resume

**Resumen:** el trazador lineal une cada par de puntos vecinos con una recta. Es lo más simple y estable posible: más puntos siempre lo mejoran y nunca oscila. A cambio, tiene esquinas en cada punto medido, donde la pendiente salta.

**Autoevaluación**
1. Con los puntos $(0, 2)$, $(2, 6)$ y $(5, 0)$, estima $S(1)$ y $S(4)$.
2. Si reduces el ancho de los tramos a la tercera parte, ¿cuánto baja aproximadamente el error?
3. ¿Por qué un trazador lineal no sirve para planear la trayectoria de un brazo robótico?
