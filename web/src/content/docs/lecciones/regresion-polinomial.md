---
title: Regresión polinomial
description: Ajustar una parábola (o un polinomio de grado m) a datos con ruido resolviendo las ecuaciones normales.
unidad: u08-regresion
orden: 3
borrador: false
idea: Se busca el polinomio de grado m con la menor suma de residuos al cuadrado; derivar esa suma e igualar a cero da un sistema lineal, las ecuaciones normales.
formula: \begin{bmatrix} n & \sum x_i & \sum x_i^2 \\ \sum x_i & \sum x_i^2 & \sum x_i^3 \\ \sum x_i^2 & \sum x_i^3 & \sum x_i^4 \end{bmatrix} \begin{bmatrix} a_0 \\ a_1 \\ a_2 \end{bmatrix} = \begin{bmatrix} \sum y_i \\ \sum x_i y_i \\ \sum x_i^2 y_i \end{bmatrix}
codigo: u08_regresion_polinomial.py
aplicaciones:
  - calibracion-de-sensores
  - aprendizaje-automatico
referencias:
  - burden-analisis-numerico
  - chapra-metodos-numericos-para-ingenieros
videos:
  - id: nzKjc8-EqpI
    titulo: "Regresión polinomial, exponencial y potencial"
    canal: "Blanca Guillen"
---

## 1. El problema

Un auto arranca y un sensor mide la distancia recorrida cada segundo:

| Tiempo ($x$, s) | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| Distancia ($y$, m) | 2.1 | 7.7 | 13.6 | 27.2 | 40.9 | 61.1 |

La distancia crece cada vez más rápido, porque el auto acelera. En física, con aceleración constante, la distancia es una **parábola** en el tiempo. Pero el sensor tiene ruido, así que ninguna parábola pasará exactamente por los 6 puntos. ¿Cuál es la parábola que mejor los sigue?

## 2. La idea en una frase

Se busca el polinomio de grado $m$ con la menor suma de residuos al cuadrado; derivar esa suma e igualar a cero da un sistema lineal, las **ecuaciones normales**.

## 3. Analogía

Es la misma varilla con resortes de la [regresión lineal](../minimos-cuadrados/), pero ahora la varilla es flexible y puede doblarse una vez (parábola). Se acomoda mejor a los clavos. Si la haces tan flexible que puede doblarse muchas veces, terminará tocando cada clavo… y haciendo curvas absurdas entre ellos.

## 4. Míralo

Mueve el control **Paso** para comparar grados. Con **grado 1** (recta), $S_r = 133$: la recta no puede curvarse. Con **grado 2**, $S_r$ baja a **3.75** y $r^2 = 0.9985$. El **grado 3** casi no mejora. Con **grado 5** el polinomio pasa por los 6 puntos ($S_r = 0$), pero entre ellos se tuerce y en $x = 5.5$ predice 86.6 m, muy lejos de los 71.7 m de la parábola. Más grado no siempre es mejor.

## 5. A mano

Buscamos $y = a_0 + a_1 x + a_2 x^2$.

**Paso 1. Calcular las sumas.** Con $n = 6$:

| | $\sum x$ | $\sum x^2$ | $\sum x^3$ | $\sum x^4$ | $\sum y$ | $\sum xy$ | $\sum x^2 y$ |
|---|---|---|---|---|---|---|---|
| Valor | 15 | 55 | 225 | 979 | 152.6 | 585.6 | 2488.8 |

Por ejemplo, $\sum x^3 = 0 + 1 + 8 + 27 + 64 + 125 = 225$ y $\sum xy = 0 + 7.7 + 27.2 + 81.6 + 163.6 + 305.5 = 585.6$.

**Paso 2. Armar las ecuaciones normales.** Cada fila sigue el mismo patrón: las potencias de $x$ suben de a una hacia la derecha y hacia abajo.

$$
\begin{aligned}
6a_0 + 15a_1 + 55a_2 &= 152.6 \\
15a_0 + 55a_1 + 225a_2 &= 585.6 \\
55a_0 + 225a_1 + 979a_2 &= 2488.8
\end{aligned}
$$

**Paso 3. Resolver el sistema** con [eliminación de Gauss](../gauss/) (Unidad 3):

$$
\begin{aligned}
a_0 &= 2.4786 \\
a_1 &= 2.3593 \\
a_2 &= 1.8607
\end{aligned}
$$

La parábola es $y = 2.4786 + 2.3593x + 1.8607x^2$.

**Paso 4. Comprobar.** En $x = 2$: $2.4786 + 2.3593(2) + 1.8607(4) = 14.64$. El dato es 13.6: residuo $-1.04$. Sumando los 6 residuos al cuadrado, $S_r = 3.75$, y $r^2 = 0.9985$: la parábola explica el 99.85 % de la variación.

## 6. La fórmula

Para grado 2:

$$
\begin{bmatrix} n & \sum x_i & \sum x_i^2 \\ \sum x_i & \sum x_i^2 & \sum x_i^3 \\ \sum x_i^2 & \sum x_i^3 & \sum x_i^4 \end{bmatrix}
\begin{bmatrix} a_0 \\ a_1 \\ a_2 \end{bmatrix}
=
\begin{bmatrix} \sum y_i \\ \sum x_i y_i \\ \sum x_i^2 y_i \end{bmatrix}
$$

- La casilla de la fila $j$ y la columna $k$ (contando desde 0) es $\sum x_i^{\,j+k}$.
- El lado derecho de la fila $j$ es $\sum x_i^{\,j}\, y_i$.
- Para grado $m$, el sistema tiene $m + 1$ ecuaciones con $m + 1$ incógnitas.

Con grado 1, este sistema da exactamente las fórmulas de la regresión lineal.

## 7. El código mínimo

`ecuaciones_normales` arma la matriz con la regla "fila $j$, columna $k$: suma de $x^{j+k}$" (*paso 1*) y el lado derecho con "suma de $x^j \cdot y$" (*paso 2*). `resolver` es la eliminación de Gauss de la Unidad 3 (*paso 3*).

## 8. Pruébalo

Ejecuta el código y compara con la sección 5. Después cambia el `2` de `ecuaciones_normales(xs, ys, 2)` por `3` y agrega `print(a)` al final para ver los cuatro coeficientes (las líneas `print` de antes solo usan los tres primeros). ¿El coeficiente de $x^3$ es grande o casi cero?

## 9. ¿Cuándo falla?

- **Sobreajuste.** Con 6 datos, el grado 5 pasa por todos ($S_r = 0$) pero copia el ruido: entre los datos se tuerce y fuera de ellos se dispara. Elige el grado más bajo que siga la forma de los datos, y si es posible, el que diga la física (aquí, grado 2).
- **Matrices mal condicionadas.** Con grados altos, las sumas $\sum x^{j+k}$ van de números pequeños a enormes y el sistema se vuelve muy sensible al redondeo (recuerda el [número de condición](../numero-de-condicion/)). Por eso el software real no arma las ecuaciones normales: usa factorización QR.
- **Extrapolar.** Un polinomio fuera del rango de los datos puede dar cualquier cosa, sobre todo si es de grado alto.

## 10. En el software real

- **Calibración de sensores:** los termómetros y sensores de presión baratos no son lineales; el fabricante mide valores conocidos y ajusta un polinomio de grado 2 o 3 que corrige la lectura.
- **Aprendizaje automático:** la "regresión polinomial" de scikit-learn crea las columnas $x, x^2, \dots$ y luego aplica regresión lineal; el sobreajuste de esta lección es el mismo que se combate allí con *regularización*.
- **NumPy:** `numpy.polyfit(x, y, 2)` devuelve los coeficientes de la parábola (en orden de mayor a menor grado).

## 11. Compáralo

| Grado | $S_r$ | $r^2$ | Predicción en $x = 5.5$ |
|---|---|---|---|
| 1 (recta) | 133.0 | 0.9471 | 60.4 m |
| 2 (parábola) | 3.75 | 0.9985 | 71.7 m |
| 3 | 3.37 | 0.9987 | 72.6 m |
| 5 (interpola) | 0 | 1 | 86.6 m |

Subir de grado siempre baja $S_r$, pero a partir del grado 2 la mejora es mínima y las predicciones se vuelven menos confiables. Un $r^2$ de 1 no es una buena señal si el polinomio solo está copiando el ruido.

## 12. Practica y resume

**Resumen:** la regresión polinomial ajusta $y = a_0 + a_1 x + \dots + a_m x^m$ por mínimos cuadrados. Los coeficientes salen de las ecuaciones normales, un sistema lineal de $m + 1$ ecuaciones que se resuelve con Gauss. Elige el grado más bajo que siga la forma de los datos.

**Autoevaluación**
1. Escribe la matriz de las ecuaciones normales para grado 1 con estos mismos datos. ¿Qué fórmula de la regresión lineal reconoces?
2. ¿Cuántos datos necesitas, como mínimo, para ajustar un polinomio de grado 3? ¿Qué pasa si tienes exactamente esa cantidad?
3. ¿Por qué un $r^2 = 1$ con grado 5 no significa que el modelo sea el mejor?
