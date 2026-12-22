---
title: Método de Newton-Raphson
description: Encontrar la raíz siguiendo la recta tangente a la curva hasta donde cruza el cero, y repetir desde ahí.
unidad: u02-raices
orden: 4
borrador: false
idea: Desde donde estás, sigue la dirección de la curva en línea recta hasta el cero, y repite desde ahí.
formula: x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)}
codigo: u02_newton_raphson.py
aplicaciones:
  - raiz-cuadrada-en-software
  - deteccion-de-colisiones
referencias:
  - burden-analisis-numerico
  - chapra-metodos-numericos-para-ingenieros
videos:
  - id: 9po1Lt0_4lw
    titulo: "Método Newton-Raphson | Ejemplo"
    canal: "Matemáticas con Carito"
---

## 1. El problema

Una computadora solo sabe sumar, restar, multiplicar y dividir. Entonces, ¿cómo calcula $\sqrt{2}$?

Truco: $\sqrt{2}$ es el número que cumple $x^2 = 2$, es decir, una **raíz** de $f(x) = x^2 - 2$. Si tenemos un método rápido para encontrar raíces usando solo las cuatro operaciones, tenemos la raíz cuadrada. Empezando en $x = 1$, este método da $1.5$, luego $1.416667$, luego $1.414216$ y luego $1.41421356237$: **11 cifras correctas en 4 pasos**.

## 2. La idea en una frase

Desde donde estás, sigue la dirección de la curva en línea recta hasta el cero, y repite desde ahí.

## 3. Analogía

Vas en bicicleta y te faltan 10 km para llegar. El velocímetro marca 20 km/h, así que calculas: *"si sigo así, llego en media hora"*. No es exacto, porque tu velocidad cambia en las subidas, pero un rato después **vuelves a calcular** con la velocidad de ese momento, y cada estimación es mejor que la anterior.

Newton-Raphson hace lo mismo: la **pendiente** de la curva es el velocímetro. Con lo que falta ($f(x)$) y la pendiente ($f'(x)$), calcula cuánto avanzar para llegar a cero.

## 4. Míralo

Mueve el control **Paso**. En cada paso se dibuja la **recta tangente**: la recta que toca la curva en $x_n$ con su misma inclinación. Donde la tangente cruza el cero está el siguiente punto, $x_{n+1}$.

Fíjate en lo rápido que se acerca: en el paso 3 la tangente y la curva ya casi no se distinguen.

## 5. A mano

Buscamos la raíz de $f(x) = x^3 + 4x^2 - 10$ empezando en $x_0 = 2$.

Necesitamos la **derivada** (la fórmula de la pendiente): $f'(x) = 3x^2 + 8x$.

**Iteración 1**
1. Evaluamos: $f(2) = 8 + 16 - 10 = 14$ y $f'(2) = 12 + 16 = 28$
2. Seguimos la tangente: $x_1 = 2 - \frac{14}{28} = 1.5$
3. Se movió $|1.5 - 2| = 0.5$

**Iteración 2**
1. $f(1.5) = 2.375$ y $f'(1.5) = 18.75$
2. $x_2 = 1.5 - \frac{2.375}{18.75} = 1.373333$
3. Se movió $0.126667$

| Iteración | x | f(x) | f′(x) | x nuevo | cambio |
|---|---|---|---|---|---|
| 1 | 2 | 14 | 28 | 1.5 | 0.5 |
| 2 | 1.5 | 2.375 | 18.75 | 1.373333 | 0.126667 |
| 3 | 1.373333 | 0.134345 | 16.6448 | 1.365262 | 0.008071 |
| 4 | 1.365262 | 0.000528 | 16.513917 | 1.365230 | 0.000032 |

Paramos en la iteración 4: raíz ≈ $1.3652300$. Mira el **error** (la distancia a la raíz verdadera $1.36523001$) después de cada paso:

| Paso | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Error | 0.13 | 0.0081 | 0.000032 | 0.0000000005 |

Los ceros después del punto pasan de 2 a 4 y de 4 a 9: **se duplican** en cada paso. A esto se le llama **convergencia cuadrática**: el nuevo error es proporcional al cuadrado del anterior (aquí, cerca de la mitad del cuadrado).

## 6. La fórmula

$$
x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)}
$$

- $x_n$: la aproximación actual.
- $f(x_n)$: cuánto **falta** para llegar a cero (la altura de la curva).
- $f'(x_n)$: la **pendiente** de la curva en ese punto, es decir, cuánto sube $f$ por cada unidad que avanzas en $x$.
- $\frac{f(x_n)}{f'(x_n)}$: cuánto hay que avanzar para que la tangente baje esa altura hasta cero, igual que *tiempo = distancia / velocidad*.
- $x_{n+1}$: la nueva aproximación.

## 7. El código mínimo

El mismo esqueleto de siempre; la línea que calcula el nuevo valor es la fórmula de la sección 6. Cada comentario indica el paso de la sección 5.

La diferencia con los métodos anteriores es que hay que **entregar dos funciones**: `f` y su `derivada`.

## 8. Pruébalo

Pulsa **Ejecutar**. Luego prueba:

- Calcular $\sqrt{2}$: cambia `f` por `x**2 - 2`, la `derivada` por `2 * x` y empieza en `1`.
- Empezar en `0` con la función original. Antes de ejecutar, **predice** qué pasará mirando la derivada $3x^2 + 8x$ en $x = 0$.

## 9. ¿Cuándo falla?

- **Tangente horizontal.** Si $f'(x_n) = 0$, la tangente nunca cruza el cero y hay una división por cero. En nuestro ejemplo pasa si empiezas en $x_0 = 0$, porque $f'(0) = 0$.
- **Puede dar vueltas sin llegar.** Con $f(x) = x^3 - 2x + 2$ y $x_0 = 0$, los valores son $0 \to 1 \to 0 \to 1 \to \dots$ para siempre.
- **Puede alejarse o encontrar otra raíz.** Si empiezas lejos, la tangente puede mandarte a cualquier parte. Newton es rapidísimo **cerca** de la raíz, pero no garantiza nada lejos de ella.
- **Necesitas la derivada.** Si la función viene de datos medidos o de una simulación, puede que no tengas su fórmula. Para eso está el [método de la secante](../secante/).

## 10. En el software real

- **Raíz cuadrada**: las librerías matemáticas y algunos procesadores refinan la raíz cuadrada con pasos de Newton sobre $x^2 - a = 0$. El famoso truco de la *raíz cuadrada inversa rápida* del videojuego Quake III termina con un paso de Newton.
- **Detección de colisiones**: para saber en qué instante se tocan dos objetos en movimiento, los motores de física buscan cuándo la distancia entre ellos vale cero.
- **Inteligencia artificial**: algunos algoritmos de optimización usan la misma idea para encontrar dónde la pendiente de una función de error vale cero.

## 11. Compáralo

Misma ecuación, tolerancia $0.001$:

| | [Bisección](../biseccion/) | [Falsa posición](../falsa-posicion/) | [Punto fijo](../punto-fijo/) | Newton-Raphson |
|---|---|---|---|---|
| Iteraciones | 10 | 6 | 4 | 4 |
| ¿Siempre converge? | Sí | Sí | Si $\lvert g'\rvert < 1$ | Solo si empiezas cerca |
| ¿Necesita la derivada? | No | No | No | Sí |
| Velocidad cerca de la raíz | Lenta | Media | Depende de $g$ | Muy rápida (cuadrática) |

Por eso es común combinarlos: unos pasos de bisección para acercarse con seguridad, y Newton para terminar rápido. Newton también es un punto fijo, con $g(x) = x - \frac{f(x)}{f'(x)}$.

## 12. Practica y resume

**Resumen:** Newton-Raphson sigue la recta tangente desde $x_n$ hasta el cero: $x_{n+1} = x_n - f(x_n)/f'(x_n)$. Cerca de la raíz duplica las cifras correctas en cada paso. Necesita la derivada, falla si la tangente es horizontal y puede perderse si empieza lejos.

**Autoevaluación**
1. Con $f(x) = x^2 - 9$ y $x_0 = 4$, calcula $x_1$ a mano.
2. ¿Por qué el método falla si $f'(x_n) = 0$? Haz un dibujo de la tangente.
3. Si cerca de la raíz el error es $0.01$, ¿más o menos cuánto esperas que sea después de un paso de Newton?
