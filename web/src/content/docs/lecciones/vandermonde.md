---
title: Polinomio de interpolación (Vandermonde)
description: Encontrar el polinomio que pasa exactamente por unos puntos medidos, planteando y resolviendo un sistema de ecuaciones.
unidad: u04-interpolacion
orden: 1
borrador: false
idea: Por n puntos pasa un único polinomio de grado n − 1; sus coeficientes salen de un sistema de ecuaciones, uno por punto.
formula: a_0 + a_1 x_i + a_2 x_i^2 + \dots + a_n x_i^n = y_i
codigo: u04_vandermonde.py
aplicaciones:
  - codigos-qr-reed-solomon
referencias:
  - burden-analisis-numerico
  - chapra-metodos-numericos-para-ingenieros
videos:
  - id: ObLEhcqQy5o
    titulo: "Interpolación de Vandermonde"
    canal: "Soluciones con el profe Marlon"
---

## 1. El problema

Un dron registra su altura una vez por segundo:

| tiempo $x$ (s) | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| altura $y$ (m) | 1 | 3 | 3 | 7 |

¿A qué altura estaba en $x = 1.5$ s? No hay medición para ese instante. Necesitamos una **curva que pase exactamente por los cuatro puntos** y leerla donde no medimos. Eso es **interpolar**.

Usaremos estos mismos cuatro puntos en toda la unidad, para comparar los métodos.

## 2. La idea en una frase

Por n puntos pasa un único polinomio de grado n − 1; sus coeficientes salen de un sistema de ecuaciones, uno por punto.

## 3. Analogía

Por dos clavos en la pared puedes tensar **un solo hilo recto**. Con tres clavos, un hilo recto ya no alcanza, pero sí una **regla flexible** doblada en forma de parábola, y hay una sola forma de doblarla. Cada clavo extra pide una regla con una curva más. El polinomio es esa regla: tiene justo los "dobleces" necesarios para tocar todos los clavos.

## 4. Míralo

Mueve el control **Paso**. Agregamos los puntos de uno en uno: con 1 punto basta una recta horizontal, con 2 una recta, con 3 una parábola y con 4 una cúbica. La línea punteada es el polinomio final.

Mira la tabla: cada vez que agregamos un punto, **cambian todos los coeficientes**. Hay que rehacer el cálculo completo. Esa molestia la resuelve la [lección siguiente](../diferencias-divididas/).

## 5. A mano

Con 4 puntos buscamos una cúbica, $p(x) = a_0 + a_1 x + a_2 x^2 + a_3 x^3$. Cada punto da una ecuación (**paso 1**): reemplaza $x$ y exige que salga $y$.

$$
\begin{aligned}
x = 0:&\quad a_0 = 1\\
x = 1:&\quad a_0 + a_1 + a_2 + a_3 = 3\\
x = 2:&\quad a_0 + 2a_1 + 4a_2 + 8a_3 = 3\\
x = 3:&\quad a_0 + 3a_1 + 9a_2 + 27a_3 = 7
\end{aligned}
$$

Los números que acompañan a las incógnitas forman la **matriz de Vandermonde**: cada fila es $1, x, x^2, x^3$.

$$
\begin{bmatrix} 1 & 0 & 0 & 0 \\ 1 & 1 & 1 & 1 \\ 1 & 2 & 4 & 8 \\ 1 & 3 & 9 & 27 \end{bmatrix}
\begin{bmatrix} a_0 \\ a_1 \\ a_2 \\ a_3 \end{bmatrix}
=
\begin{bmatrix} 1 \\ 3 \\ 3 \\ 7 \end{bmatrix}
$$

**Paso 2**, resolver el sistema. Lo haría [Gauss](../gauss/), pero aquí sale rápido a mano. La primera ecuación da $a_0 = 1$. Reemplazando y dividiendo, las otras quedan:

$$
\begin{aligned}
a_1 + a_2 + a_3 &= 2\\
a_1 + 2a_2 + 4a_3 &= 1\\
a_1 + 3a_2 + 9a_3 &= 2
\end{aligned}
$$

Restando cada una de la siguiente: $a_2 + 3a_3 = -1$ y $a_2 + 5a_3 = 1$. Restando otra vez: $2a_3 = 2$, así que $a_3 = 1$, $a_2 = -4$ y $a_1 = 5$.

$$
p(x) = 1 + 5x - 4x^2 + x^3
$$

**Paso 3**, evaluar donde no medimos:

$$
\begin{aligned}
p(1.5) &= 1 + 5(1.5) - 4(1.5)^2 + (1.5)^3\\
&= 1 + 7.5 - 9 + 3.375 = 2.875 \text{ m}
\end{aligned}
$$

Comprueba que $p(2) = 1 + 10 - 16 + 8 = 3$ ✓. El polinomio respeta las mediciones.

## 6. La fórmula

$$
a_0 + a_1 x_i + a_2 x_i^2 + \dots + a_n x_i^n = y_i
\qquad (i = 0, 1, \dots, n)
$$

- $(x_i, y_i)$: los puntos medidos. Hay $n + 1$ puntos y $n + 1$ coeficientes $a_0, \dots, a_n$.
- Cada punto da **una** ecuación; juntas forman el sistema $V a = y$, donde $V$ es la matriz de Vandermonde.
- Si todas las $x_i$ son distintas, el sistema tiene **una única solución**: hay un solo polinomio de grado $n$ (o menos) que pasa por los puntos. Por eso los otros métodos de la unidad dan **el mismo** polinomio, solo que lo calculan de otra manera.

## 7. El código mínimo

Tres funciones: armar la matriz (paso 1), resolverla con la eliminación de Gauss de la Unidad 3 (paso 2) y evaluar el polinomio (paso 3). Los coeficientes salen como `[1.0, 5.0, -4.0, 1.0]`, es decir, $1 + 5x - 4x^2 + x^3$.

## 8. Pruébalo

Pulsa **Ejecutar**. Luego agrega un quinto punto: `xs = [0, 1, 2, 3, 4]` y `ys = [1, 3, 3, 7, 5]`. ¿Cambian todos los coeficientes o solo aparece uno nuevo? Por último, evalúa el polinomio de 4 puntos en `5`, fuera de las mediciones: ¿te parece razonable que el dron esté a 51 m?

## 9. ¿Cuándo falla?

- **Con muchos puntos, la matriz se vuelve mal condicionada.** Sus columnas $x^5, x^6, \dots$ se parecen cada vez más. Con $x = 0, 1, \dots, 10$ (11 puntos), el [número de condición](../numero-de-condicion/) es de unos $7 \times 10^{12}$: se pierden unas 12 de las 16 cifras.
- **Polinomios de grado alto oscilan.** Con muchos puntos equiespaciados, el polinomio pasa por todos pero se **sacude** violentamente cerca de los extremos (el *fenómeno de Runge*). La solución son los [trazadores](../trazador-lineal/).
- **Fuera de los datos no sirve (extrapolar).** Entre 0 y 3 el polinomio es razonable, pero $p(5) = 51$ y $p(-1) = -9$: un dron bajo tierra. Interpolar es leer **entre** los puntos, no adivinar el futuro.
- **Dos puntos con la misma $x$** y distinta $y$ hacen imposible el sistema: dos filas iguales con resultados distintos.

## 10. En el software real

- **Códigos QR y CD**: los códigos Reed-Solomon tratan el mensaje como un polinomio y envían puntos de más. Si una parte se raya, el polinomio se reconstruye con los puntos que quedan, resolviendo un sistema de Vandermonde.
- **NumPy**: `numpy.vander(xs, increasing=True)` arma la matriz, y `numpy.polyfit(xs, ys, len(xs) - 1)` calcula el polinomio (con los coeficientes al revés: el de mayor potencia primero).

## 11. Compáralo

| | Vandermonde | [Newton](../diferencias-divididas/) | [Lagrange](../lagrange/) |
|---|---|---|---|
| Cómo se calcula | Resolviendo un sistema | Tabla de diferencias | Fórmula directa |
| Trabajo | Mucho ($n^3$, como Gauss) | Poco ($n^2$) | Poco ($n^2$) |
| Agregar un punto | Rehacer todo | Un término más | Rehacer todo |
| Resultado | $1 + 5x - 4x^2 + x^3$ | El mismo polinomio | El mismo polinomio |
| Estabilidad con muchos puntos | Mala | Buena | Buena |

Los tres dan el **mismo** polinomio: cambia el camino, no el destino.

## 12. Practica y resume

**Resumen:** el polinomio de interpolación pasa exactamente por los $n + 1$ puntos y tiene grado $n$. Con Vandermonde, cada punto da una ecuación $a_0 + a_1 x_i + \dots = y_i$ y el sistema se resuelve con Gauss. Es la forma más directa de entenderlo, pero la menos eficiente y la más frágil con muchos puntos.

**Autoevaluación**
1. Encuentra la recta $a_0 + a_1 x$ que pasa por $(1, 4)$ y $(3, 10)$ planteando el sistema.
2. ¿Cuántos coeficientes tiene el polinomio que pasa por 6 puntos? ¿De qué grado es?
3. ¿Por qué no conviene usar el polinomio para estimar la altura del dron en $x = 10$?
