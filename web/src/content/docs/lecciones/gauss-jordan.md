---
title: Gauss-Jordan y matriz inversa
description: Seguir eliminando también hacia arriba hasta que la matriz sea la identidad; la solución, o la inversa, se lee directamente.
unidad: u03-sistemas
orden: 2
borrador: false
idea: Haz 1 cada pivote y pon ceros arriba y abajo de él; cuando la matriz es la identidad, la solución quedó escrita a la derecha.
formula: \left[\, A \mid b \,\right] \;\longrightarrow\; \left[\, I \mid x \,\right]
codigo: u03_gauss_jordan.py
aplicaciones:
  - graficos-3d
referencias:
  - burden-analisis-numerico
  - chapra-metodos-numericos-para-ingenieros
videos:
  - id: lrh5MKNZihQ
    titulo: "Matriz inversa método Gauss Jordan | Ejemplo 1"
    canal: "Matemáticas profe Alex"
---

## 1. El problema

En un videojuego, la cámara aplica una matriz a cada punto del mundo para dibujarlo en pantalla. Cuando haces clic sobre la pantalla, el juego necesita el camino **inverso**: ¿qué punto del mundo quedó bajo el mouse? Para eso hace falta la **matriz inversa**, la que "deshace" a la original.

La [eliminación de Gauss](../gauss/) resuelve un sistema, pero deja la matriz triangular y todavía hay que despejar hacia atrás. ¿Y si seguimos eliminando hasta que no quede nada por despejar?

## 2. La idea en una frase

Haz 1 cada pivote y pon ceros arriba y abajo de él; cuando la matriz es la identidad, la solución quedó escrita a la derecha.

## 3. Analogía

Es ordenar un cajón de calcetines hasta el final. Gauss los deja **casi** ordenados (en escalera) y luego los emparejas uno por uno. Gauss-Jordan sigue ordenando hasta que cada calcetín está solo en su lugar: más trabajo al ordenar, pero después no hay que buscar nada.

La **identidad** $I$ es la matriz con unos en la diagonal y ceros en el resto. Una ecuación con esa forma ya está despejada: $1x + 0y + 0z = 1$ dice directamente $x = 1$.

## 4. Míralo

Con 2 incógnitas, cada ecuación es una recta. Mueve el control **Paso** y mira cómo las rectas giran sin mover el cruce: primero una queda **horizontal** ($y = 2$), y en el último paso la otra queda **vertical** ($x = 1$). Una recta vertical y una horizontal son la identidad: la solución se lee en los ejes.

## 5. A mano

El mismo sistema de toda la unidad:

$$
\left[\begin{array}{rrr|r}
4 & -2 & 1 & 11 \\
-2 & 5 & -2 & -18 \\
1 & -2 & 4 & 17
\end{array}\right]
$$

**Columna 1** (paso 1: pivote $4$)
- Paso 2: fila 1 ÷ 4 → $[1,\ -0.5,\ 0.25 \mid 2.75]$
- Pasos 3 y 4: fila 2 + 2·fila 1 → $[0,\ 4,\ -1.5 \mid -12.5]$; fila 3 − 1·fila 1 → $[0,\ -1.5,\ 3.75 \mid 14.25]$

**Columna 2** (pivote $4$)
- Fila 2 ÷ 4 → $[0,\ 1,\ -0.375 \mid -3.125]$
- Fila 1 + 0.5·fila 2 → $[1,\ 0,\ 0.0625 \mid 1.1875]$ ← esto es lo nuevo: eliminar **hacia arriba**
- Fila 3 + 1.5·fila 2 → $[0,\ 0,\ 3.1875 \mid 9.5625]$

**Columna 3** (pivote $3.1875$)
- Fila 3 ÷ 3.1875 → $[0,\ 0,\ 1 \mid 3]$
- Fila 1 − 0.0625·fila 3 → $[1,\ 0,\ 0 \mid 1]$; fila 2 + 0.375·fila 3 → $[0,\ 1,\ 0 \mid -2]$

Paso 5: la izquierda es la identidad, así que la solución está a la derecha:

$$
\left[\begin{array}{rrr|r}
1 & 0 & 0 & 1 \\
0 & 1 & 0 & -2 \\
0 & 0 & 1 & 3
\end{array}\right]
\quad\Rightarrow\quad x = 1,\; y = -2,\; z = 3
$$

**La inversa.** Si a la derecha ponemos la identidad completa en lugar de $b$, $[A \mid I]$, las mismas operaciones dejan $[I \mid A^{-1}]$. Para nuestra matriz:

$$
A^{-1} = \frac{1}{51}\begin{bmatrix} 16 & 6 & -1 \\ 6 & 15 & 6 \\ -1 & 6 & 16 \end{bmatrix}
$$

(El $51$ es el determinante que calculamos en Gauss.)

## 6. La fórmula

$$
\left[\, A \mid b \,\right] \;\longrightarrow\; \left[\, I \mid x \,\right]
\qquad\qquad
\left[\, A \mid I \,\right] \;\longrightarrow\; \left[\, I \mid A^{-1} \,\right]
$$

- $[A \mid b]$: la matriz aumentada (coeficientes y lado derecho).
- $\longrightarrow$: "con operaciones de fila se convierte en".
- $I$: la identidad. $A^{-1}$: la inversa, la matriz que cumple $A \cdot A^{-1} = I$.

Las únicas operaciones permitidas son las que **no cambian la solución**: dividir una fila por un número distinto de cero, restar a una fila un múltiplo de otra e intercambiar filas.

## 7. El código mínimo

Comparado con Gauss hay dos cambios: el pivote se divide para que valga 1 (paso 2), y el bucle de filas recorre **todas** las filas menos la del pivote, arriba y abajo (paso 3). Ya no hace falta la sustitución hacia atrás. Cada comentario indica el paso de la sección 5.

## 8. Pruébalo

Pulsa **Ejecutar**. Después agrega `print(A)` antes del `return`: verás que $A$ quedó convertida en la identidad. Prueba luego con `A = [[3, 1], [2, 3]]` y `b = [5, 8]`, cuya solución exacta es $x = 1$, $y = 2$. El programa responde `[1.0000000000000002, 1.9999999999999996]`: es el **error de redondeo** de la computadora, que veremos en la Unidad 1.

## 9. ¿Cuándo falla?

- **Los mismos problemas que Gauss**: pivote cero o muy pequeño (se arregla con pivoteo parcial) y sistemas sin solución única.
- **Hace más cuentas.** Unas $\frac{n^3}{2}$ operaciones, contra $\frac{n^3}{3}$ de Gauss: con 1000 incógnitas, unos 170 millones de operaciones de más.
- **Calcular la inversa para resolver un sistema es mala idea.** Hacer $x = A^{-1} b$ cuesta más y acumula más error de redondeo que resolver directamente. Las librerías lo advierten: en NumPy se usa `numpy.linalg.solve(A, b)`, no `numpy.linalg.inv(A) @ b`. La inversa se calcula solo cuando se necesita la matriz en sí, como en los gráficos 3D.

## 10. En el software real

- **Gráficos 3D**: las matrices de cámara y de transformación se invierten para pasar de la pantalla al mundo (selección con el mouse, sombras, reflejos). Como son de 4×4, invertirlas es barato.
- **Hojas de cálculo**: la función `MINVERSA` (`MINVERSE` en inglés) de Excel y LibreOffice calcula la inversa de una matriz.

## 11. Compáralo

| | [Gauss](../gauss/) | Gauss-Jordan |
|---|---|---|
| Deja la matriz | Triangular | Identidad |
| ¿Sustitución hacia atrás? | Sí | No |
| Operaciones (aprox.) | $n^3/3$ | $n^3/2$ |
| Mejor para | Resolver un sistema | Calcular la inversa |

Si necesitas resolver muchos sistemas con la misma matriz, hay algo mejor que la inversa: la [factorización LU](../factorizacion-lu/).

## 12. Practica y resume

**Resumen:** Gauss-Jordan convierte $[A \mid b]$ en $[I \mid x]$: cada pivote se vuelve 1 y se ponen ceros arriba y abajo. Con $[A \mid I]$ produce la inversa. Hace más cuentas que Gauss, así que se usa sobre todo para la inversa, y no para resolver sistemas.

**Autoevaluación**
1. Resuelve con Gauss-Jordan: $x + y = 3$, $2x - y = 0$. ¿Qué forma tienen las ecuaciones al final?
2. Calcula a mano la inversa de $\begin{bmatrix} 2 & 0 \\ 0 & 4 \end{bmatrix}$. ¿Por qué es tan fácil?
3. ¿Por qué no conviene resolver $A x = b$ calculando primero $A^{-1}$?
