---
title: Eliminación de Gauss
description: Resolver varias ecuaciones a la vez eliminando una incógnita tras otra hasta que la última se despeja sola.
unidad: u03-sistemas
orden: 1
borrador: false
idea: Usa una ecuación para borrar una incógnita de las demás, repite hasta que quede una sola, y despeja de abajo hacia arriba.
formula: a_{ij} \leftarrow a_{ij} - \frac{a_{ik}}{a_{kk}}\, a_{kj}
codigo: u03_gauss.py
aplicaciones:
  - graficos-3d
  - simuladores-de-circuitos
referencias:
  - burden-analisis-numerico
  - chapra-metodos-numericos-para-ingenieros
videos:
  - id: b-CHb_pukHQ
    titulo: "Eliminación Gaussiana (Sistema de 3x3)"
    canal: "Matemáticas con el Profe Casitas"
---

## 1. El problema

La corriente en cada cable de un circuito, la fuerza en cada barra de un puente, la posición de cada vértice de un modelo 3D: problemas muy distintos que terminan igual: **muchas ecuaciones con muchas incógnitas que hay que resolver a la vez**.

Con 2 ecuaciones se despeja y se sustituye a mano. Con 1000 ecuaciones hace falta un procedimiento que una computadora pueda repetir sin pensar. Ese procedimiento tiene más de 2000 años (aparece en un libro chino antiguo) y lleva el nombre de Gauss.

En esta unidad resolvemos siempre el mismo sistema, para poder comparar los métodos:

$$
\begin{aligned}
4x - 2y + z &= 11 \\
-2x + 5y - 2z &= -18 \\
x - 2y + 4z &= 17
\end{aligned}
$$

## 2. La idea en una frase

Usa una ecuación para borrar una incógnita de las demás, repite hasta que quede una sola, y despeja de abajo hacia arriba.

## 3. Analogía

Es como resolver un sudoku por descarte: cada vez que fijas una casilla, las demás se vuelven más fáciles. Aquí, cada vez que **borras una incógnita** de una ecuación, esa ecuación se vuelve más corta. Al final la última ecuación tiene una sola incógnita y se despeja de inmediato; con ella, la penúltima también, y así hacia arriba, como fichas de dominó.

## 4. Míralo

Con 2 incógnitas, cada ecuación es una **recta**, y la solución es el punto donde se cruzan. El gráfico usa un sistema más pequeño para poder dibujarlo.

Mueve el control **Paso**. Restar una ecuación a otra **gira** una de las rectas hasta dejarla horizontal (sin $x$), pero **el cruce no se mueve**: las operaciones de Gauss cambian las ecuaciones sin cambiar la solución. Las líneas punteadas son las ecuaciones originales.

## 5. A mano

Escribimos solo los números, en una tabla llamada **matriz aumentada**: cada fila es una ecuación y la última columna es el lado derecho.

$$
\left[\begin{array}{rrr|r}
4 & -2 & 1 & 11 \\
-2 & 5 & -2 & -18 \\
1 & -2 & 4 & 17
\end{array}\right]
$$

**Columna 1.** Paso 1: el pivote es el $4$ de arriba a la izquierda. Paso 2: recorremos las filas de abajo.
- Fila 2. Paso 3: factor $= \frac{-2}{4} = -0.5$. Paso 4: fila 2 − (−0.5)·fila 1 → $[0,\ 4,\ -1.5 \mid -12.5]$
- Fila 3. Paso 3: factor $= \frac{1}{4} = 0.25$. Paso 4: fila 3 − 0.25·fila 1 → $[0,\ -1.5,\ 3.75 \mid 14.25]$

**Columna 2.** Paso 1: el pivote es ahora el $4$ de la fila 2.
- Fila 3. Paso 3: factor $= \frac{-1.5}{4} = -0.375$. Paso 4: fila 3 − (−0.375)·fila 2 → $[0,\ 0,\ 3.1875 \mid 9.5625]$

Queda una matriz **triangular**: ceros debajo de la diagonal.

$$
\left[\begin{array}{rrr|r}
4 & -2 & 1 & 11 \\
0 & 4 & -1.5 & -12.5 \\
0 & 0 & 3.1875 & 9.5625
\end{array}\right]
$$

**Sustitución hacia atrás** (pasos 5 y 6)
- Última fila: $3.1875\,z = 9.5625 \Rightarrow z = 3$
- Fila 2: $4y - 1.5 \cdot 3 = -12.5 \Rightarrow y = \frac{-12.5 + 4.5}{4} = -2$
- Fila 1: $4x - 2(-2) + 3 = 11 \Rightarrow x = \frac{11 - 4 - 3}{4} = 1$

Solución: $x = 1$, $y = -2$, $z = 3$. Compruébalo en la primera ecuación: $4 + 4 + 3 = 11$ ✓.

**Regalo:** el **determinante** de la matriz es el producto de los pivotes: $4 \cdot 4 \cdot 3.1875 = 51$. Si algún pivote fuera $0$, el determinante sería $0$ y el sistema no tendría solución única.

## 6. La fórmula

Para borrar la incógnita de la columna $k$ en la fila $i$:

$$
a_{ij} \leftarrow a_{ij} - \frac{a_{ik}}{a_{kk}}\, a_{kj}
$$

- $a_{ij}$: el número de la fila $i$, columna $j$ (el primer subíndice es la fila, el segundo la columna).
- $a_{kk}$: el **pivote**, el número de la diagonal que usamos para borrar.
- $\frac{a_{ik}}{a_{kk}}$: el **factor**, cuántas veces hay que restar la fila del pivote.
- $\leftarrow$: "se reemplaza por". Lo mismo se hace con el lado derecho $b_i$.

Y para despejar de abajo hacia arriba:

$$
x_i = \frac{b_i - \sum_{j > i} a_{ij}\, x_j}{a_{ii}}
$$

El símbolo $\sum_{j>i}$ significa "suma, para todas las columnas a la derecha de la diagonal": son las incógnitas que **ya conocemos**.

## 7. El código mínimo

Dos funciones, una por cada etapa. Cada comentario indica el paso de la sección 5.

Los tres `for` anidados de `eliminar_adelante` son la razón de que Gauss cueste unas $\frac{n^3}{3}$ operaciones: con 10 incógnitas son unas 300; con 1000, unos 333 millones (una computadora lo hace en menos de un segundo).

## 8. Pruébalo

Pulsa **Ejecutar**. Después prueba un sistema donde el primer pivote es cero:

```python
A = [[0, 1], [1, 1]]
b = [1, 2]
```

¿Qué error aparece? Ahora intercambia el orden de las ecuaciones (`A = [[1, 1], [0, 1]]`, `b = [2, 1]`) y vuelve a ejecutar. La sección 9 explica qué pasó.

## 9. ¿Cuándo falla?

- **Pivote cero.** Si $a_{kk} = 0$, el factor divide por cero (`ZeroDivisionError`), aunque el sistema tenga solución. Se arregla **intercambiando filas**: en cada columna se sube la fila con el número más grande en valor absoluto. Eso se llama **pivoteo parcial** y lo usan todas las librerías.
- **Pivote muy pequeño.** Con $A = \begin{bmatrix} 10^{-20} & 1 \\ 1 & 1 \end{bmatrix}$ y $b = (1, 2)$, la solución verdadera es casi $(1, 1)$, pero sin pivoteo el programa devuelve $(0, 1)$: el factor $10^{20}$ es tan grande que se "come" las demás cifras. Con las filas intercambiadas devuelve $(1, 1)$. El pivoteo no es un detalle: evita respuestas completamente equivocadas.
- **Sistema sin solución única.** Si dos ecuaciones dicen lo mismo (o se contradicen), algún pivote queda en cero incluso después de intercambiar filas. En el dibujo: rectas paralelas o encimadas.
- **Datos sensibles.** Aunque haya solución, si las rectas son casi paralelas un error pequeño en los datos cambia mucho la respuesta. Lo medimos en [número de condición](../numero-de-condicion/).

## 10. En el software real

- **Gráficos 3D**: las transformaciones (mover, rotar, escalar) son matrices; deshacerlas requiere resolver sistemas o calcular inversas.
- **Simuladores de circuitos** como SPICE convierten las leyes de Kirchhoff en un sistema lineal en cada instante.
- **NumPy**: `numpy.linalg.solve(A, b)` hace exactamente esto, con pivoteo parcial, usando la librería LAPACK.

## 11. Compáralo

| | Gauss | [Gauss-Jordan](../gauss-jordan/) | [LU](../factorizacion-lu/) | [Jacobi](../jacobi/) / [Gauss-Seidel](../gauss-seidel/) |
|---|---|---|---|---|
| Tipo | Directo (termina en un número fijo de pasos) | Directo | Directo | Iterativo (se acerca de a poco) |
| Operaciones (aprox.) | $n^3/3$ | $n^3/2$ | $n^3/3$ la primera vez, $n^2$ por cada $b$ nuevo | $n^2$ por iteración |
| Ideal para | Un sistema | La inversa | Muchos $b$ con la misma $A$ | Sistemas enormes con muchos ceros |

## 12. Practica y resume

**Resumen:** la eliminación de Gauss usa cada pivote para poner ceros debajo de él, hasta dejar la matriz triangular, y luego despeja de abajo hacia arriba. Siempre con **pivoteo parcial**, para no dividir por cero ni por números diminutos. De paso, el producto de los pivotes es el determinante.

**Autoevaluación**
1. Resuelve a mano con Gauss: $x + y = 3$, $2x - y = 0$.
2. ¿Por qué restar un múltiplo de una ecuación a otra no cambia la solución? (Pista: mira el gráfico.)
3. Si una matriz tiene un pivote cero que no se puede arreglar intercambiando filas, ¿qué dice eso del sistema?
