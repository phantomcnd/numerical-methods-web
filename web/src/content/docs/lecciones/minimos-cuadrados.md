---
title: Regresión lineal por mínimos cuadrados
description: Encontrar la recta que mejor sigue datos con ruido, aunque no pase por ninguno de ellos.
unidad: u08-regresion
orden: 1
borrador: false
idea: La mejor recta es la que hace lo más pequeña posible la suma de las distancias verticales al cuadrado entre cada dato y la recta.
formula: a_1 = \frac{n\sum x_i y_i - \sum x_i \sum y_i}{n\sum x_i^2 - \left(\sum x_i\right)^2}, \qquad a_0 = \bar{y} - a_1 \bar{x}
codigo: u08_minimos_cuadrados.py
aplicaciones:
  - linea-de-tendencia
  - aprendizaje-automatico
referencias:
  - burden-analisis-numerico
  - chapra-metodos-numericos-para-ingenieros
videos:
  - id: k964_uNn3l0
    titulo: "Regresión Lineal y Mínimos Cuadrados Ordinarios | DotCSV"
    canal: "Dot CSV"
---

## 1. El problema

Siete compañeros anotaron cuántas horas estudiaron para un examen de práctica y cuántos puntos subió su nota:

| Horas ($x$) | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| Puntos que subió ($y$) | 0.5 | 2.5 | 2.0 | 4.0 | 3.5 | 6.0 | 5.5 |

Se nota que más horas dan más puntos, pero los datos "saltan": cada persona es distinta y hay ruido. ¿Cuántos puntos podrías esperar si estudias 8 horas?

En la [Unidad 4](../lagrange/) buscábamos una curva que pasara **exactamente** por cada punto. Aquí eso sería un error: copiaríamos el ruido. Queremos la **tendencia**: una recta que pase *cerca* de todos, aunque no toque a ninguno.

## 2. La idea en una frase

La mejor recta es la que hace lo más pequeña posible la suma de las distancias verticales al cuadrado entre cada dato y la recta.

## 3. Analogía

Imagina que cada dato es un clavo en la pared y la recta es una varilla. De cada clavo sale un resorte vertical que jala la varilla hacia él. Los resortes más estirados jalan más fuerte. La varilla termina quieta en la posición donde todos los jalones se equilibran: esa es la recta de mínimos cuadrados.

## 4. Míralo

Mueve el control **Paso**. Primero ves los datos y su punto promedio. Después se prueban rectas con distintas pendientes, todas pasando por el promedio. Las rayas verticales son los **residuos**: lo que le falta (o le sobra) a la recta para llegar a cada dato. Mira la columna **Sr** (la suma de los residuos al cuadrado): 22.71, 6.21, 6.63… y en el último paso, con la pendiente de mínimos cuadrados, baja a **2.99**, la más pequeña posible. Esa recta coincide con la línea punteada.

## 5. A mano

**Paso 1. Las cuatro sumas.** Con $n = 7$ datos:

- $\sum x_i = 1 + 2 + \dots + 7 = 28$
- $\sum y_i = 0.5 + 2.5 + 2 + 4 + 3.5 + 6 + 5.5 = 24$
- $\sum x_i y_i = 1(0.5) + 2(2.5) + 3(2) + 4(4) + 5(3.5) + 6(6) + 7(5.5) = 119.5$
- $\sum x_i^2 = 1 + 4 + 9 + 16 + 25 + 36 + 49 = 140$

**Paso 2. La pendiente.**

$$
\begin{aligned}
a_1 &= \frac{7(119.5) - 28(24)}{7(140) - 28^2} \\
&= \frac{836.5 - 672}{980 - 784} = \frac{164.5}{196} = 0.8393
\end{aligned}
$$

**Paso 3. El corte con el eje $y$.** La recta pasa por el punto promedio $\bar{x} = 28/7 = 4$, $\bar{y} = 24/7 = 3.4286$:

$$
a_0 = 3.4286 - 0.8393(4) = 0.0714
$$

La recta es $y = 0.0714 + 0.8393x$. Con 8 horas: $0.0714 + 0.8393(8) = 6.79$ puntos.

**Paso 4. ¿Qué tan buena es? El coeficiente $r^2$.**

1. Variación total de los datos respecto a su promedio: $S_t = \sum (y_i - \bar{y})^2 = 22.71$.
2. Lo que la recta no explica (residuos al cuadrado): $S_r = \sum (y_i - a_0 - a_1 x_i)^2 = 2.99$. Por ejemplo, el primer residuo es $0.5 - (0.0714 + 0.8393) = -0.41$.
3. $r^2 = \dfrac{S_t - S_r}{S_t} = \dfrac{22.71 - 2.99}{22.71} = 0.868$.

La recta explica el **86.8 %** de la variación de los datos; el resto es ruido.

## 6. La fórmula

$$
a_1 = \frac{n\sum x_i y_i - \sum x_i \sum y_i}{n\sum x_i^2 - \left(\sum x_i\right)^2}, \qquad a_0 = \bar{y} - a_1 \bar{x}
$$

- $a_1$: pendiente de la recta (cuánto sube $y$ por cada unidad de $x$).
- $a_0$: valor de la recta en $x = 0$.
- $\bar{x}$ y $\bar{y}$: promedios de las $x$ y de las $y$.
- $n$: cantidad de datos.

Estas fórmulas salen de buscar el mínimo de $S_r = \sum (y_i - a_0 - a_1 x_i)^2$: se deriva respecto a $a_0$ y a $a_1$, se iguala a cero y se resuelven las dos ecuaciones. Se usan los residuos **al cuadrado** para que los positivos y los negativos no se cancelen y para castigar más los errores grandes.

$$
r^2 = \frac{S_t - S_r}{S_t}
$$

$r^2$ vale 1 si la recta pasa por todos los puntos y 0 si no explica nada (es igual que usar el promedio).

## 7. El código mínimo

En `recta`, la línea *paso 1* y las dos siguientes calculan las cuatro sumas, la línea *paso 2* es la fórmula de la pendiente y la línea *paso 3* usa que la recta pasa por el punto promedio. `r_cuadrado` calcula $S_t$ y $S_r$ como en el paso 4 de la sección 5.

## 8. Pruébalo

Ejecuta el código y compara con la sección 5. Después cambia el último dato de `5.5` a `15` (alguien que exageró sus puntos). ¿Cuánto cambia la pendiente? ¿Y el $r^2$? Un solo dato raro puede mover mucho la recta.

## 9. ¿Cuándo falla?

- **Datos atípicos.** Como los residuos se elevan al cuadrado, un dato muy alejado pesa muchísimo y arrastra la recta. Conviene graficar los datos antes de confiar en el resultado.
- **Datos que no siguen una recta.** Si los puntos forman una curva, la recta "promedia" mal y los residuos muestran un patrón (positivos en los extremos, negativos en el centro). Ahí se usa la [linealización](../linealizacion/) o la [regresión polinomial](../regresion-polinomial/).
- **Extrapolar demasiado.** La recta dice que con 20 horas subirías 16.9 puntos; nada garantiza que la tendencia siga tan lejos de los datos.
- **$r^2$ alto no significa causa.** Que dos cosas suban juntas no prueba que una cause la otra.

## 10. En el software real

- **Línea de tendencia en hojas de cálculo:** la opción "agregar línea de tendencia" de Excel o Google Sheets, y la función `PENDIENTE` (`SLOPE`), calculan exactamente estas fórmulas.
- **Aprendizaje automático:** la regresión lineal es el primer modelo que se enseña en *machine learning*; `LinearRegression` de scikit-learn resuelve el mismo problema de mínimos cuadrados.
- **NumPy:** `numpy.polyfit(x, y, 1)` devuelve la pendiente y el corte en una línea.

## 11. Compáralo

| | Interpolación (Unidad 4) | Regresión |
|---|---|---|
| ¿Pasa por los puntos? | Por todos, exactamente | No necesariamente |
| Datos ideales | Exactos (tablas, fórmulas) | Con ruido (mediciones) |
| Con muchos datos | Polinomio de grado alto, ondula | Sigue siendo una recta simple |
| Pregunta que responde | "¿Qué valor hay entre dos datos?" | "¿Cuál es la tendencia?" |

## 12. Practica y resume

**Resumen:** la regresión lineal por mínimos cuadrados busca la recta $y = a_0 + a_1 x$ que hace mínima la suma de los residuos al cuadrado. Se calcula con cuatro sumas, siempre pasa por el punto promedio, y $r^2$ indica qué parte de la variación explica.

**Autoevaluación**
1. ¿Por qué se suman los residuos **al cuadrado** y no los residuos tal cual?
2. Calcula la recta de mínimos cuadrados para los puntos $(0, 1)$, $(1, 3)$ y $(2, 5)$. ¿Cuánto vale $r^2$? ¿Por qué?
3. Si todos los datos tuvieran la misma $x$, ¿qué pasaría con el denominador de la fórmula de $a_1$?
