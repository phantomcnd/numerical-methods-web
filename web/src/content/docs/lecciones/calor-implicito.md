---
title: Ecuación del calor (método implícito)
description: Simular la temperatura de una barra con pasos de tiempo grandes sin que el método explote, resolviendo un sistema en cada paso.
unidad: u07-edp
orden: 2
borrador: false
idea: En lugar de usar las temperaturas de ahora, cada punto se compara con las temperaturas NUEVAS de sus vecinos; eso obliga a resolver un sistema, pero el método nunca explota.
formula: -\lambda\, u_{i-1}^{j+1} + (1 + 2\lambda)\, u_i^{j+1} - \lambda\, u_{i+1}^{j+1} = u_i^j
codigo: u07_calor_implicito.py
aplicaciones:
  - simulacion-termica-de-chips
  - desenfoque-de-imagenes
referencias:
  - burden-analisis-numerico
  - chapra-metodos-numericos-para-ingenieros
videos:
  - id: qzctr30D2aY
    titulo: "02 Diferencias Finitas. Ecuacion de Calor. Método implícito simple. v1."
    canal: "MateyMatematicas"
---

## 1. El problema

Es la misma barra de la [lección anterior](../calor-explicito/): un extremo a 100 °C, el otro a 50 °C y el interior a 25 °C. Allí vimos que el método explícito solo funciona si $\lambda \le 0.5$. Con $\lambda = 1$ la barra "explota": en tres pasos un punto marca **−75 °C**, algo imposible.

Pero a veces necesitamos simular mucho tiempo (horas de calentamiento de un horno, por ejemplo) y no queremos dar millones de pasos diminutos. ¿Hay una forma de avanzar con pasos grandes **sin** que el método explote?

## 2. La idea en una frase

En lugar de usar las temperaturas de ahora, cada punto se compara con las temperaturas **nuevas** de sus vecinos; eso obliga a resolver un sistema, pero el método nunca explota.

## 3. Analogía

Piensa en un grupo de amigos que decide a qué hora salir.

- **Explícito:** cada uno mira la hora que dijeron los demás *ayer* y ajusta la suya. Si todos exageran el ajuste, al día siguiente están peor que antes y las horas saltan de un extremo a otro.
- **Implícito:** se sientan juntos y acuerdan **todos a la vez** una hora que sea coherente para cada uno. Cuesta más (hay que ponerse de acuerdo), pero nadie se pasa de largo.

## 4. Míralo

Mueve el control **Paso**. Usamos $\lambda = 1$, **el doble** del límite del método explícito. La curva sube suave desde 25 °C hacia la línea punteada (el estado final: la recta de 100 °C a 50 °C) **sin oscilar nunca**. Compáralo con lo que pasaba en la lección anterior con $\lambda = 0.7$.

## 5. A mano

Usamos 5 puntos separados $\Delta x = 0.25$ y, para que las cuentas sean cortas, $\lambda = 0.25$. Llamamos $a$, $b$ y $c$ a las tres temperaturas interiores **nuevas** (las que queremos encontrar).

| | $x = 0$ | $x = 0.25$ | $x = 0.5$ | $x = 0.75$ | $x = 1$ |
|---|---|---|---|---|---|
| Ahora | 100 | 25 | 25 | 25 | 50 |
| Después | 100 | $a$ | $b$ | $c$ | 50 |

**Paso 1. Escribir una ecuación por cada punto interior.** La regla es: $-\lambda \cdot \text{vecino izq. nuevo} + (1 + 2\lambda) \cdot \text{él nuevo} - \lambda \cdot \text{vecino der. nuevo} = \text{él ahora}$. Con $\lambda = 0.25$, el número $1 + 2\lambda$ vale $1.5$:

- Punto $x = 0.25$: $-0.25(100) + 1.5a - 0.25b = 25$
- Punto $x = 0.5$: $-0.25a + 1.5b - 0.25c = 25$
- Punto $x = 0.75$: $-0.25b + 1.5c - 0.25(50) = 25$

**Paso 2. Pasar lo conocido a la derecha.** Los extremos (100 y 50) ya los sabemos:

$$
\begin{aligned}
1.5a - 0.25b \phantom{{}- 0.25c} &= 50 \\
-0.25a + 1.5b - 0.25c &= 25 \\
-0.25b + 1.5c &= 37.5
\end{aligned}
$$

**Paso 3. Resolver el sistema** con eliminación de Gauss ([Unidad 3](../gauss/)):

1. A la segunda ecuación le sumamos la primera multiplicada por $\tfrac{1}{6}$: queda $1.4583b - 0.25c = 33.333$.
2. A la tercera le sumamos la nueva segunda multiplicada por $0.1714$: queda $1.4571c = 43.214$, así que $c = 29.66$.
3. Sustituimos hacia arriba: $b = (33.333 + 0.25 \cdot 29.66) / 1.4583 = 27.94$ y $a = (50 + 0.25 \cdot 27.94)/1.5 = 37.99$.

| Paso | $x = 0$ | $x = 0.25$ | $x = 0.5$ | $x = 0.75$ | $x = 1$ |
|---|---|---|---|---|---|
| 0 | 100 | 25 | 25 | 25 | 50 |
| 1 | 100 | 37.99 | 27.94 | 29.66 | 50 |

**Comprobación:** en la primera ecuación, $1.5(37.99) - 0.25(27.94) = 56.99 - 6.99 = 50$. ✓

## 6. La fórmula

$$
-\lambda\, u_{i-1}^{j+1} + (1 + 2\lambda)\, u_i^{j+1} - \lambda\, u_{i+1}^{j+1} = u_i^j
$$

- $u_i^j$: temperatura del punto $i$ **ahora** (paso $j$). Es lo único que conocemos.
- $u_{i-1}^{j+1}$, $u_i^{j+1}$, $u_{i+1}^{j+1}$: temperaturas **nuevas** del punto y sus vecinos. Son las incógnitas.
- $\lambda = \dfrac{\alpha\,\Delta t}{\Delta x^2}$: igual que en el método explícito.

Como cada ecuación mezcla tres incógnitas, hay que resolverlas **todas juntas**. Por eso se llama **implícito**: el valor nuevo no sale de una fórmula directa, está "escondido" dentro de un sistema.

El sistema tiene una forma muy especial: cada fila solo tiene números en la diagonal y justo a sus lados. Se llama **tridiagonal**, y se resuelve con una versión corta de Gauss (el **algoritmo de Thomas**) que solo recorre esas tres diagonales.

## 7. El código mínimo

`tridiagonal` es la eliminación de Gauss del paso 3, pero sin recorrer los ceros: baja una vez eliminando y sube una vez sustituyendo. En `paso_implicito`, las líneas marcadas *paso 1* arman el lado derecho (las temperaturas de ahora más los extremos, como en el paso 2 de la sección 5) y la línea *paso 2* resuelve el sistema.

## 8. Pruébalo

Ejecuta el código: con $\lambda = 1$ todas las temperaturas quedan entre 25 °C y 100 °C, sin saltos. Después cambia el `1` de `paso_implicito(u, 1)` por `10`. ¿Explota? ¿Qué tan cerca del estado final (100 · 87.5 · 75 · 62.5 · 50) llega en solo 5 pasos?

## 9. ¿Cuándo falla?

- **No explota, pero puede ser impreciso.** Con $\lambda = 10$, en un solo paso la barra ya pasa a 80.47 · 66.49 · 56.66: un salto enorme en el tiempo. Es estable, pero se pierde el detalle de *cómo* se calentó la barra. Estable no significa exacto.
- **Error de primer orden en el tiempo.** El error crece con $\Delta t$. Si necesitas precisión en el tiempo, se usa el método de **Crank-Nicolson**, que promedia el explícito y el implícito y tiene error de segundo orden.
- **Error común:** olvidar sumar los extremos al lado derecho (las líneas `d[0] = ...` y `d[-1] = ...`). El sistema se resuelve igual, pero como si los extremos estuvieran a 0 °C.

## 10. En el software real

- **Simulación térmica de chips:** las herramientas que calculan cuánto se calienta un procesador resuelven la ecuación del calor con métodos implícitos, porque necesitan simular segundos o minutos con millones de puntos.
- **Desenfoque de imágenes:** algunos filtros de edición resuelven la difusión de forma implícita para poder aplicar un desenfoque fuerte en un solo paso.
- **SciPy:** `scipy.linalg.solve_banded` resuelve sistemas tridiagonales como el de esta lección en una línea.

## 11. Compáralo

| | Explícito | Implícito |
|---|---|---|
| Cada paso | Una fórmula directa | Un sistema tridiagonal |
| Estable | Solo si $\lambda \le 0.5$ | Siempre |
| Con $\lambda = 1$, tras 3 pasos | Un punto a −75 °C | 76.25 · 59.99 · 52.18 |
| Costo de un paso | Muy bajo | Algo mayor (Thomas) |
| Pasos para llegar al final | Muchos | Pocos |

Regla práctica: si el explícito te obliga a dar pasos de tiempo diminutos, cambia al implícito.

## 12. Practica y resume

**Resumen:** el método implícito escribe la ecuación del calor con las temperaturas **nuevas** de los vecinos. Así hay que resolver un sistema tridiagonal en cada paso, pero el método es estable para cualquier $\lambda$ y permite pasos de tiempo grandes.

**Autoevaluación**
1. ¿Por qué el método implícito necesita resolver un sistema y el explícito no?
2. Con $\lambda = 0.5$, ¿cuánto vale el número de la diagonal, $1 + 2\lambda$? Escribe la primera ecuación del sistema para la barra de la sección 5.
3. Si un método es estable con $\lambda = 10$, ¿significa que el resultado es preciso? Explica con el ejemplo de la sección 9.
