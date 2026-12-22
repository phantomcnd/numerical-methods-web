---
title: Método de la secante
description: Encontrar la raíz como en Newton-Raphson, pero calculando la pendiente con los dos últimos puntos en lugar de usar la derivada.
unidad: u02-raices
orden: 5
borrador: false
idea: Traza la recta que pasa por los dos últimos puntos, quédate con donde cruza el cero y olvida el punto más viejo.
formula: x_{n+1} = x_n - \frac{f(x_n)\,(x_n - x_{n-1})}{f(x_n) - f(x_{n-1})}
codigo: u02_secante.py
aplicaciones:
  - raices-sin-derivada-scipy
  - deteccion-de-colisiones
referencias:
  - burden-analisis-numerico
  - chapra-metodos-numericos-para-ingenieros
videos:
  - id: QrdTCoE3LAA
    titulo: "RE04: Ejemplo del método de la secante"
    canal: "Rebeca Solis Ortega"
---

## 1. El problema

[Newton-Raphson](../newton-raphson/) es rapidísimo, pero necesita la fórmula de la derivada. En la vida real, muchas veces la función **no es una fórmula**: es el resultado de una simulación que tarda varios segundos, o una medición de un sensor.

Por ejemplo: *"¿con qué ángulo debo lanzar el proyectil para que caiga justo en el blanco?"*. Para cada ángulo puedes simular el lanzamiento y medir cuánto te pasaste, pero nadie te da la derivada de esa simulación. ¿Se puede tener la velocidad de Newton sin la derivada?

## 2. La idea en una frase

Traza la recta que pasa por los dos últimos puntos, quédate con donde cruza el cero y olvida el punto más viejo.

## 3. Analogía

Es la bicicleta de Newton-Raphson, pero **sin velocímetro**. ¿Cómo sabes tu velocidad? Miras los dos últimos postes de kilómetro que pasaste y cuánto tardaste entre ellos. Con esa velocidad estimada calculas cuándo llegas. Al pasar el siguiente poste, recalculas con los **dos más recientes**.

## 4. Míralo

Mueve el control **Paso**. La línea de color es la **recta secante**: pasa por los dos últimos puntos sobre la curva. Donde cruza el cero aparece el punto nuevo.

En el paso 3 fíjate que los dos puntos usados están **del mismo lado** del cero (los dos con $f$ negativo): la recta se prolonga más allá de ellos para encontrar el cruce. La falsa posición nunca haría eso.

## 5. A mano

Buscamos la raíz de $f(x) = x^3 + 4x^2 - 10$ empezando con $x_0 = 1$ y $x_1 = 2$.

**Iteración 1**
1. Recta por $(1, -5)$ y $(2, 14)$: $x_2 = 2 - \frac{14 \cdot (2 - 1)}{14 - (-5)} = 2 - \frac{14}{19} = 1.263158$
2. Se movió $|1.263158 - 2| = 0.736842$
3. Olvidamos $x_0 = 1$: los dos últimos puntos son ahora $2$ y $1.263158$

**Iteración 2**
1. Recta por $(2, 14)$ y $(1.263158, -1.602274)$: $x_3 = 1.338828$
2. Se movió $0.075670$
3. Olvidamos $2$: seguimos con $1.263158$ y $1.338828$

| Iteración | anterior | actual | nuevo | f(nuevo) | cambio |
|---|---|---|---|---|---|
| 1 | 1 | 2 | 1.263158 | −1.602274 | 0.736842 |
| 2 | 2 | 1.263158 | 1.338828 | −0.430365 | 0.075670 |
| 3 | 1.263158 | 1.338828 | 1.366616 | 0.022909 | 0.027789 |
| 4 | 1.338828 | 1.366616 | 1.365212 | −0.000299 | 0.001404 |
| 5 | 1.366616 | 1.365212 | 1.365230 | ≈ −0.0000002 | 0.000018 |

Paramos en la iteración 5: raíz ≈ $1.3652300$.

Las dos primeras iteraciones dan **lo mismo** que la [falsa posición](../falsa-posicion/), porque la recta es la misma. En la tercera se separan: la falsa posición se queda con el extremo $2$ para conservar el cambio de signo; la secante usa los dos puntos más recientes, y por eso llega mucho más cerca.

## 6. La fórmula

$$
x_{n+1} = x_n - \frac{f(x_n)\,(x_n - x_{n-1})}{f(x_n) - f(x_{n-1})}
$$

- $x_n$ y $x_{n-1}$: los dos últimos puntos (el actual y el anterior).
- $\frac{f(x_n) - f(x_{n-1})}{x_n - x_{n-1}}$: la **pendiente** de la recta entre ellos, que reemplaza a la derivada $f'(x_n)$ de Newton.
- $x_{n+1}$: donde esa recta cruza el cero.

Compárala con Newton, $x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)}$: es la misma fórmula con la derivada cambiada por *"cuánto subió $f$ dividido por cuánto avanzó $x$"*.

## 7. El código mínimo

El mismo esqueleto: calcular el nuevo valor, medir cuánto se movió y actualizar. Aquí "actualizar" son **dos** líneas, porque hay que correr los dos puntos: el viejo se olvida y el nuevo entra. Cada comentario indica el paso de la sección 5.

## 8. Pruébalo

Pulsa **Ejecutar**. Después empieza con `secante(f, -1, 0, 0.001)`, dos puntos lejos de la raíz. Antes de ejecutar, **predice**: ¿llegará a 1.365? ¿Cuántas iteraciones crees que necesita? Puedes agregar un `print(x2)` dentro del bucle para ver el camino.

## 9. ¿Cuándo falla?

- **Recta horizontal.** Si $f(x_n) = f(x_{n-1})$, la recta nunca cruza el cero y hay una división por cero.
- **No conserva el cambio de signo**, así que puede alejarse. Empezando con $x_0 = -1$ y $x_1 = 0$, los valores saltan de un lado a otro (pasan por $-8.4$ y por $33$) y necesitan **37 iteraciones** para llegar a la raíz. Con suerte llega; sin suerte, no.
- **Con puntos muy cercanos, la resta pierde precisión.** Cuando $x_n$ y $x_{n-1}$ son casi iguales, $f(x_n) - f(x_{n-1})$ es la resta de dos números casi iguales, y la computadora pierde cifras (lo veremos en la Unidad 1, *Error*). Por eso se para cuando el cambio es pequeño.

## 10. En el software real

- **SciPy**: la función `scipy.optimize.newton` de Python usa el método de la secante cuando no le entregas la derivada.
- **Simulaciones y videojuegos**: cuando la función es una simulación (por ejemplo, la trayectoria de un objeto en un motor de física), no hay derivada que escribir; la secante solo necesita evaluar la función.

## 11. Compáralo

Misma ecuación, tolerancia $0.001$:

| | [Bisección](../biseccion/) | [Falsa posición](../falsa-posicion/) | [Punto fijo](../punto-fijo/) | [Newton](../newton-raphson/) | Secante |
|---|---|---|---|---|---|
| Iteraciones | 10 | 6 | 4 | 4 | 5 |
| Puntos para empezar | 2 (con cambio de signo) | 2 (con cambio de signo) | 1 | 1 | 2 (cualquiera) |
| ¿Necesita la derivada? | No | No | No | Sí | No |
| ¿Siempre converge? | Sí | Sí | Si $\lvert g'\rvert < 1$ | Si empieza cerca | Si empieza cerca |

La secante necesita una iteración más que Newton, pero cada una puede ser más barata: una versión cuidadosa **guarda** el valor de $f$ del punto anterior y evalúa $f$ **una sola vez** por iteración, mientras que Newton necesita $f$ y también $f'$. (Nuestro código mínimo prefiere la claridad y vuelve a calcular $f$; la librería `matg` hace lo mismo para que se lea igual que la fórmula).

## 12. Practica y resume

**Resumen:** la secante es Newton-Raphson sin derivada: usa la pendiente de la recta que pasa por los dos últimos puntos. Es casi tan rápida como Newton y solo necesita evaluar la función, pero, como no conserva el cambio de signo, puede perderse si empieza lejos.

**Autoevaluación**
1. ¿En qué se diferencia la secante de la falsa posición, si las dos usan una recta entre dos puntos?
2. Con $f(x) = x^2 - 4$, $x_0 = 1$ y $x_1 = 3$, calcula $x_2$ a mano.
3. La fórmula usa $f(x_n)$ y $f(x_{n-1})$. ¿Cómo podría el programa calcular $f$ una sola vez por iteración?
