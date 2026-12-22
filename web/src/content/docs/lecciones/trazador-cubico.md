---
title: Trazador cúbico natural
description: Unir los puntos con una cúbica por tramo, empalmadas con la misma pendiente y la misma curvatura, para obtener una curva suave sin oscilaciones.
unidad: u04-interpolacion
orden: 5
borrador: false
idea: Una cúbica por tramo, unidas de modo que ni la pendiente ni la curvatura salten; así la curva es suave y no oscila.
formula: S_i(x) = a_i + b_i t + c_i t^2 + d_i t^3, \quad t = x - x_i
codigo: u04_trazador_cubico.py
aplicaciones:
  - trayectorias-de-robots
referencias:
  - burden-analisis-numerico
  - chapra-metodos-numericos-para-ingenieros
videos:
  - id: tw2pHrElBEM
    titulo: "INTERPOLACIÓN TRAZADORES CÚBICOS 1 ll SPLINE CÚBICOS -- MÉTODOS NUMÉRICOS"
    canal: "Raiz de 7"
---

## 1. El problema

El [trazador lineal](../trazador-lineal/) es estable, pero tiene esquinas: la velocidad del dron saltaría de golpe en cada medición. Un polinomio único es suave, pero con muchos puntos oscila (fenómeno de Runge).

Queremos lo mejor de los dos: una curva **por tramos** (estable como el trazador lineal) pero **sin esquinas** (suave como un polinomio).

## 2. La idea en una frase

Una cúbica por tramo, unidas de modo que ni la pendiente ni la curvatura salten; así la curva es suave y no oscila.

## 3. Analogía

Antes de las computadoras, los dibujantes de barcos trazaban curvas con una **regla flexible de madera** sujeta con pesas en los puntos. En inglés esa regla se llamaba *spline*, y de ahí viene el nombre del método. La madera se dobla lo **menos posible** para pasar por todas las pesas, sin esquinas, y en los extremos queda recta porque nada la dobla. El trazador cúbico natural imita exactamente esa regla.

## 4. Míralo

Mueve el control **Paso**: cada paso agrega el tramo siguiente. En cada unión, la nueva cúbica sale con **la misma inclinación y la misma curvatura** que traía la anterior, así que no se ve dónde empalman. La línea punteada es el polinomio de interpolación; el trazador se le parece, pero es una curva distinta.

## 5. A mano

Con los puntos del dron, $(0, 1)$, $(1, 3)$, $(2, 3)$ y $(3, 7)$, hay 3 tramos y todos miden $h = 1$. Cada tramo es una cúbica $a + bt + ct^2 + dt^3$, con $t$ = la distancia desde el inicio del tramo.

**Las incógnitas clave son las $c$**, que miden la curvatura en cada punto. "Natural" significa que en los extremos no hay curvatura (**paso 1**): $c_0 = 0$ y $c_3 = 0$.

**Paso 2**, una ecuación por cada punto interior (aquí, $x = 1$ y $x = 2$). Con $h = 1$ la regla es:

$$
c_{i-1} + 4c_i + c_{i+1} = 3\big[(y_{i+1} - y_i) - (y_i - y_{i-1})\big]
$$

$$
\begin{aligned}
x = 1:&\quad 0 + 4c_1 + c_2 = 3[(3 - 3) - (3 - 1)] = -6\\
x = 2:&\quad c_1 + 4c_2 + 0 = 3[(7 - 3) - (3 - 3)] = 12
\end{aligned}
$$

Despejando $c_1 = \frac{-6 - c_2}{4}$ y reemplazando en la segunda: $15c_2 = 54$, así que $c_2 = 3.6$ y $c_1 = -2.4$.

**Paso 3**, el resto de cada tramo: $a_i = y_i$, $b_i = (y_{i+1} - y_i) - \frac{2c_i + c_{i+1}}{3}$ y $d_i = \frac{c_{i+1} - c_i}{3}$ (con $h = 1$).

| Tramo | $a$ | $b$ | $c$ | $d$ |
|---|---|---|---|---|
| $[0, 1]$ | 1 | $2 - \frac{0 - 2.4}{3} = 2.8$ | 0 | $\frac{-2.4 - 0}{3} = -0.8$ |
| $[1, 2]$ | 3 | $0 - \frac{-4.8 + 3.6}{3} = 0.4$ | $-2.4$ | $\frac{3.6 + 2.4}{3} = 2$ |
| $[2, 3]$ | 3 | $4 - \frac{7.2 + 0}{3} = 1.6$ | $3.6$ | $\frac{0 - 3.6}{3} = -1.2$ |

**Paso 4**, evaluar en $x = 1.5$: está en el tramo $[1, 2]$, con $t = 0.5$:

$$
\begin{aligned}
S(1.5) &= 3 + 0.4(0.5) - 2.4(0.5)^2 + 2(0.5)^3\\
&= 3 + 0.2 - 0.6 + 0.25 = 2.85
\end{aligned}
$$

**Comprobación en la unión $x = 1$:** el primer tramo llega con altura $1 + 2.8 - 0.8 = 3$ ✓ y pendiente $2.8 + 2(0) - 3(0.8) = 0.4$, justo la $b$ del segundo tramo ✓. No hay esquina.

## 6. La fórmula

$$
S_i(x) = a_i + b_i t + c_i t^2 + d_i t^3, \qquad t = x - x_i
$$

$$
\begin{aligned}
&h_{i-1} c_{i-1} + 2(h_{i-1} + h_i)\, c_i + h_i c_{i+1} \\
&\qquad = 3\left(\frac{y_{i+1} - y_i}{h_i} - \frac{y_i - y_{i-1}}{h_{i-1}}\right)
\end{aligned}
$$

- $h_i = x_{i+1} - x_i$: el ancho de cada tramo (pueden ser distintos).
- Con $n$ tramos hay $4n$ incógnitas, y salen $4n$ condiciones: pasar por los dos extremos de cada tramo ($2n$), igual pendiente y curvatura en las $n - 1$ uniones ($2(n - 1)$), y **dos** condiciones de borde.
- **Natural**: curvatura cero en los bordes ($c_0 = c_n = 0$). **Sujeto** (o de frontera fija): en vez de eso se da la pendiente en los extremos, si se conoce (por ejemplo, el dron parte y llega en reposo).
- El sistema de las $c$ es **tridiagonal**: cada ecuación solo tiene tres incógnitas vecinas. Se resuelve con [Gauss](../gauss/) en poquísimas operaciones.

## 7. El código mínimo

`resolver` es la eliminación de Gauss de la Unidad 3. `curvaturas` arma el sistema de las $c$ (pasos 1 y 2), `trazador_cubico` calcula $a, b, c, d$ de cada tramo (paso 3) y `evaluar` busca el tramo y calcula su cúbica (paso 4). En la salida verás `-0.7999999999999999` en lugar de $-0.8$: es el redondeo de la Unidad 1.

## 8. Pruébalo

Pulsa **Ejecutar** y compara los tramos con la tabla de la sección 5. Luego cambia un solo punto lejano, por ejemplo la última altura de `7` a `10`. ¿Cambia también el primer tramo? (En un trazador cúbico, sí, aunque poco: todas las $c$ están conectadas por el sistema). Por último, pide `evaluar(xs, tramos, 0.5)` y compáralo con el trazador lineal ($2$) y con el polinomio ($2.625$).

## 9. ¿Cuándo falla?

- **Fuera de los datos no se puede usar**: no hay tramo, igual que con el lineal.
- **Puede "pasarse" un poco**: entre dos puntos iguales la curva puede subir o bajar levemente (aquí, entre $(1, 3)$ y $(2, 3)$ baja hasta unos $2.8$). Si eso es inaceptable (por ejemplo, una cantidad que no puede ser negativa), existen trazadores "monótonos" como PCHIP.
- **La condición natural es una suposición.** Si sabes cómo empieza y termina la curva (sus pendientes), el trazador sujeto es más exacto cerca de los bordes.
- **Un cambio en un punto afecta a todos los tramos**, aunque cada vez menos con la distancia.
- **Las $x$ deben estar ordenadas y ser distintas**: un tramo de ancho $h = 0$ haría dividir por cero.

Lo que **no** le pasa: el fenómeno de Runge. Con $\frac{1}{1 + 25x^2}$ y 21 puntos, el polinomio se equivoca hasta en $60$, el trazador cúbico solo en $0.003$.

## 10. En el software real

- **Robots y cámaras**: los brazos robóticos y las grúas planifican sus movimientos con trazadores cúbicos, para que la velocidad y la aceleración no den saltos que dañen los motores.
- **SciPy**: `scipy.interpolate.CubicSpline(xs, ys, bc_type="natural")` es exactamente este método; con `bc_type="clamped"` es el sujeto con pendiente cero.
- **Fotografía**: la herramienta "Curvas" de los editores de fotos pasa una curva suave por los puntos que arrastras para ajustar el brillo.

## 11. Compáralo

| | [Trazador lineal](../trazador-lineal/) | Trazador cúbico natural | Polinomio único |
|---|---|---|---|
| Pieza por tramo | Recta | Cúbica | — (una sola curva) |
| Esquinas | Sí, en cada punto | No | No |
| Con muchos puntos | Estable | Estable | Oscila (Runge) |
| $S(0.5)$ / $S(1.5)$ con el dron | 2 / 3 | 2.3 / 2.85 | 2.625 / 2.875 |
| Cálculo | Directo | Un sistema tridiagonal | Tabla o sistema |
| Uso típico | Gráficos de líneas, colores | Curvas suaves, trayectorias | Pocos puntos, teoría |

## 12. Practica y resume

**Resumen:** el trazador cúbico natural usa una cúbica por tramo, empalmadas con igual altura, pendiente y curvatura, y sin curvatura en los extremos. Las curvaturas $c_i$ salen de un sistema tridiagonal pequeño y fácil de resolver. Es suave como un polinomio y estable como el trazador lineal: por eso es el método de interpolación más usado.

**Autoevaluación**
1. Con tres puntos $(0, 0)$, $(1, 1)$ y $(2, 0)$ y $h = 1$, plantea la ecuación de $c_1$ y resuélvela.
2. ¿Cuántas condiciones hacen falta para 5 tramos? ¿De dónde sale cada una?
3. ¿Qué cambia entre el trazador natural y el sujeto? ¿Cuándo preferirías el sujeto?
