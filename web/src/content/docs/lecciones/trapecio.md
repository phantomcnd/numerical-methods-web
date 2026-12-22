---
title: Regla del trapecio
description: Calcular el área bajo una curva (una integral) sumando trapecios entre puntos vecinos, tanto con una fórmula como con datos medidos.
unidad: u05-integracion
orden: 1
borrador: false
idea: Cambia la curva por rectas entre puntos vecinos y suma las áreas de los trapecios que quedan debajo.
formula: \int_a^b f(x)\,dx \approx h\left[\frac{f_0}{2} + f_1 + \dots + f_{n-1} + \frac{f_n}{2}\right]
codigo: u05_trapecio.py
aplicaciones:
  - medidores-de-energia
referencias:
  - burden-analisis-numerico
  - chapra-metodos-numericos-para-ingenieros
videos:
  - id: 6ycBGPlX5sI
    titulo: "Regla del Trapecio. Integración Numérica"
    canal: "Matemáticas con Carito"
---

## 1. El problema

Un panel solar produce más potencia a mediodía y nada de noche. Si la potencia (en kW) es $P(t) = \sin\left(\frac{\pi t}{12}\right)$, desde el amanecer ($t = 0$ h) hasta el atardecer ($t = 12$ h), ¿cuánta **energía** (en kWh) produjo en el día?

La energía es potencia × tiempo, pero la potencia cambia a cada instante. La respuesta es el **área bajo la curva** de la potencia: la integral $\int_0^{12} P(t)\,dt$. Esta función se puede integrar con fórmulas (da $\frac{24}{\pi} \approx 7.6394$ kWh), lo que nos servirá para medir el error. Pero un panel real solo entrega **mediciones**, y muchas funciones no tienen una fórmula para su integral. Necesitamos calcular áreas con números.

Usaremos este panel en toda la unidad.

## 2. La idea en una frase

Cambia la curva por rectas entre puntos vecinos y suma las áreas de los trapecios que quedan debajo.

## 3. Analogía

Para estimar el área de un terreno con un borde curvo, un topógrafo clava estacas a lo largo del borde y une cada par con una cuerda recta. El terreno queda dividido en franjas con forma de **trapecio**, cuya área es fácil: ancho × promedio de las dos alturas. Con más estacas, las cuerdas se pegan más al borde y el cálculo mejora.

## 4. Míralo

Mueve el control **Paso**. La curva punteada es la potencia real; la línea gruesa, las rectas del trapecio. Con **1 tramo** la recta une $(0, 0)$ con $(12, 0)$ y el área sale ¡cero! Con 2, 3, 6 y 12 tramos las rectas se pegan a la curva y el error de la tabla baja: cada vez que el ancho $h$ se divide por 2, el error se divide por **4**.

## 5. A mano

Medimos cada 2 horas: 6 tramos de ancho $h = 2$.

| $t$ (h) | 0 | 2 | 4 | 6 | 8 | 10 | 12 |
|---|---|---|---|---|---|---|---|
| $P(t)$ (kW) | 0 | 0.5 | 0.8660 | 1 | 0.8660 | 0.5 | 0 |

**Un trapecio** tiene área $\text{ancho} \times \frac{\text{altura izquierda} + \text{altura derecha}}{2}$. El primero, de $t = 0$ a $t = 2$: $2 \times \frac{0 + 0.5}{2} = 0.5$.

**Sumando los 6**, cada altura interior aparece en **dos** trapecios (como lado derecho de uno e izquierdo del siguiente), y los extremos solo en uno. Por eso los extremos cuentan la mitad (pasos 1 y 2):

$$
\begin{aligned}
\text{Energía} &\approx 2\left[\frac{0}{2} + 0.5 + 0.8660 + 1 + 0.8660 + 0.5 + \frac{0}{2}\right]\\
&= 2 \times 3.7321 = 7.4641 \text{ kWh}
\end{aligned}
$$

El valor exacto es $7.6394$: el error es de $0.175$ kWh, un 2.3 %. La curva tiene forma de joroba, así que las rectas pasan **por debajo** de ella y el trapecio se queda corto.

**Con datos de anchos distintos** la idea es la misma, pero cada trapecio usa su propio ancho. Si se midió en $t = 0, 3, 6, 12$ h, el área es $3 \cdot \frac{P_0 + P_3}{2} + 3 \cdot \frac{P_3 + P_6}{2} + 6 \cdot \frac{P_6 + P_{12}}{2}$.

## 6. La fórmula

$$
\begin{gathered}
\int_a^b f(x)\,dx \approx h\left[\frac{f_0}{2} + f_1 + f_2 + \dots + f_{n-1} + \frac{f_n}{2}\right] \\
h = \frac{b - a}{n}
\end{gathered}
$$

- $\int_a^b f(x)\,dx$: la **integral**, el área bajo $f$ entre $a$ y $b$ (contando como negativa el área bajo el eje).
- $n$: el número de tramos; $h$: el ancho de cada uno; $f_i = f(a + i h)$: la altura en cada punto.
- **Error**: aproximadamente $-\frac{(b - a)\,h^2}{12} f''$, donde $f''$ mide la curvatura. Por eso el trapecio es **exacto para rectas** ($f'' = 0$), y por eso el error baja a la cuarta parte si $h$ se divide por 2 (como $h^2$).

## 7. El código mínimo

`trapecio` calcula el ancho $h$ (paso 1), suma los extremos a la mitad y los interiores completos (paso 2), y multiplica por el ancho (paso 3). Recibe la función `f` como un argumento más: en Python, las funciones se pueden pasar como cualquier otro valor.

## 8. Pruébalo

Pulsa **Ejecutar**: con 6 tramos sale $7.4641$ y con 12, $7.5958$. Prueba con `24` tramos: ¿el error ($7.6394 -$ resultado) se divide otra vez por 4? Luego integra otra función, por ejemplo una recta, `trapecio(lambda t: 2 * t + 1, 0, 3, 1)`. El área exacta es $12$: ¿por qué un solo tramo ya da el valor exacto?

## 9. ¿Cuándo falla?

- **Pocos tramos pueden ser engañosos**: con un solo tramo, el panel "no produjo nada". Siempre compara con más tramos; si el resultado cambia mucho, todavía no es confiable.
- **Funciones con picos o saltos**: si la curva tiene un pico angosto entre dos mediciones, el trapecio no lo ve. Ningún método puede adivinar lo que no se midió.
- **Integrales hasta infinito** o con funciones que se disparan (como $\frac{1}{\sqrt{x}}$ en $x = 0$) necesitan un cambio de variable o métodos especiales.
- **Converge despacio**: para ganar una cifra exacta hay que multiplicar los tramos por unos 3. [Simpson](../simpson-1-3/) llega mucho más rápido con los mismos puntos.

## 10. En el software real

- **Medidores y relojes**: un medidor eléctrico o un reloj deportivo suman trapecios entre mediciones para dar los kWh del mes o los kilómetros recorridos.
- **NumPy**: `numpy.trapezoid(ys, xs)` integra una tabla de datos, con anchos iguales o distintos. SciPy tiene `scipy.integrate.trapezoid`, igual.

## 11. Compáralo

Todas con el panel solar (exacto: $7.6394$ kWh):

| Método | Puntos usados | Resultado | Error |
|---|---|---|---|
| Trapecio, 6 tramos | 7 | 7.4641 | 0.175 |
| Trapecio, 12 tramos | 13 | 7.5958 | 0.044 |
| [Simpson 1/3](../simpson-1-3/), 6 tramos | 7 | 7.6427 | 0.0033 |
| [Simpson 3/8](../simpson-3-8/), 6 tramos | 7 | 7.6471 | 0.0077 |
| [Gauss](../cuadratura-de-gauss/), 3 puntos | 3 | 7.6447 | 0.0053 |

El trapecio es el más simple y el único que funciona igual de bien con **tramos de anchos distintos**, como suelen venir los datos reales.

## 12. Practica y resume

**Resumen:** la regla del trapecio cambia la curva por rectas entre puntos vecinos y suma las áreas: $h\left[\frac{f_0}{2} + f_1 + \dots + \frac{f_n}{2}\right]$. Es exacta para rectas, su error es proporcional a $h^2$ y sirve directamente para datos medidos, aunque los tramos tengan anchos distintos.

**Autoevaluación**
1. Estima $\int_0^2 x^2\,dx$ con 2 tramos. El valor exacto es $\frac{8}{3}$: ¿el trapecio se pasa o se queda corto? ¿Por qué?
2. Si con $h = 1$ el error es $0.08$, ¿qué error esperas con $h = 0.25$?
3. Un ciclista midió su velocidad (km/h) en $t = 0, 0.5, 1.5$ h: $20, 30, 25$. ¿Cuántos km recorrió, aproximadamente?
