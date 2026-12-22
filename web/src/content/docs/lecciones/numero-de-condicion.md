---
title: Normas y número de condición
description: Medir qué tan sensible es un sistema de ecuaciones a pequeños errores en los datos antes de confiar en su solución.
unidad: u03-sistemas
orden: 4
borrador: false
idea: Si las ecuaciones son casi iguales, un error minúsculo en los datos mueve muchísimo la solución; el número de condición mide cuánto.
formula: \kappa(A) = \lVert A \rVert \cdot \lVert A^{-1} \rVert
codigo: u03_condicion.py
aplicaciones:
  - multicolinealidad
referencias:
  - burden-analisis-numerico
  - chapra-metodos-numericos-para-ingenieros
videos:
  - id: 2Tkoo2Y0Ifs
    titulo: "Sistemas Lineales. Matrices y normas (parte 1)"
    canal: "María Alicia Piñeiro"
  - id: sVT_kySQY_g
    titulo: "Sistemas Lineales: Condición de la matriz"
    canal: "María Alicia Piñeiro"
---

## 1. El problema

Mides dos datos con un instrumento que tiene un error de $\pm 0.01$, armas un sistema de ecuaciones y lo resuelves con [Gauss](../gauss/). El programa responde con 16 cifras. ¿Cuántas de esas cifras son de verdad?

A veces, todas las importantes. Otras veces, **ninguna**: hay sistemas en los que cambiar un dato en la tercera cifra decimal cambia la respuesta por completo. No es un error del método; es el sistema el que es frágil. Necesitamos un número que nos avise **antes** de confiar en la respuesta.

## 2. La idea en una frase

Si las ecuaciones son casi iguales, un error minúsculo en los datos mueve muchísimo la solución; el número de condición mide cuánto.

## 3. Analogía

Busca el punto donde se cruzan dos caminos. Si se cruzan en ángulo recto, aunque dibujes uno un poco torcido el cruce casi no se mueve. Si los caminos son **casi paralelos**, como dos rieles que se juntan muy a lo lejos, una pequeña desviación hace que el cruce se vaya kilómetros más allá… o más acá.

## 4. Míralo

Las dos rectas $x + y = 2$ y $x + 1.01y = b_2$ son casi paralelas. Mueve el control **Paso**: solo cambiamos $b_2$ entre $2.00$, $2.01$ y $2.02$, un cambio de menos del 0.5 %, y el cruce salta entre $(2, 0)$, $(1, 1)$ y $(0, 2)$.

Las líneas punteadas son el sistema original. Compara con el [gráfico de Gauss](../gauss/), donde las rectas se cruzan con un ángulo amplio.

## 5. A mano

Primero necesitamos medir el "tamaño" de vectores y matrices. Eso es una **norma**, y se escribe $\lVert \cdot \rVert$.

**Norma infinito de un vector:** el valor absoluto más grande. Para $v = (3, -7, 2)$: $\lVert v \rVert_\infty = 7$.

**Norma infinito de una matriz** (pasos 1 y 2): sumar los valores absolutos de cada fila y quedarse con la suma mayor.

$$
A = \begin{bmatrix} 1 & 1 \\ 1 & 1.01 \end{bmatrix}
$$

Las filas suman $1 + 1 = 2$ y $1 + 1.01 = 2.01$, así que $\lVert A \rVert_\infty = 2.01$.

**La inversa** (paso 3). Para una matriz $2 \times 2$, $\begin{bmatrix} a & b \\ c & d \end{bmatrix}^{-1} = \frac{1}{ad - bc}\begin{bmatrix} d & -b \\ -c & a \end{bmatrix}$. El determinante es $1 \cdot 1.01 - 1 \cdot 1 = 0.01$, muy pequeño:

$$
\begin{aligned}
A^{-1} &= \frac{1}{0.01}\begin{bmatrix} 1.01 & -1 \\ -1 & 1 \end{bmatrix}\\[4pt]
&= \begin{bmatrix} 101 & -100 \\ -100 & 100 \end{bmatrix}
\end{aligned}
$$

Las filas suman $201$ y $200$, así que $\lVert A^{-1} \rVert_\infty = 201$.

**Número de condición** (paso 4):

$$
\kappa(A) = 2.01 \cdot 201 = 404.01
$$

**¿Qué significa?** Un error relativo en los datos puede multiplicarse hasta **404 veces** en la solución. Compruébalo: $b_2$ pasa de $2.01$ a $2.02$, un error de $\frac{0.01}{2.01} \approx 0.5\%$. La solución pasa de $(1, 1)$ a $(0, 2)$: un error del $100\%$. El error se multiplicó por unas 200, menos que el máximo de 404.

Para el sistema de toda la unidad, en cambio, $\kappa = \frac{81}{17} \approx 4.8$: un error del 1 % en los datos produce, como mucho, un 4.8 % en la solución. Ese sistema es **confiable**.

## 6. La fórmula

$$
\kappa(A) = \lVert A \rVert \cdot \lVert A^{-1} \rVert
$$

$$
\frac{\lVert \Delta x \rVert}{\lVert x \rVert} \le \kappa(A)\, \frac{\lVert \Delta b \rVert}{\lVert b \rVert}
$$

- $\kappa$ (la letra griega *kappa*): el número de condición. Siempre vale 1 o más.
- $\lVert A \rVert$: la norma de la matriz, su "tamaño".
- $\Delta b$: el error en los datos ($\Delta$, *delta*, significa "cambio" o "diferencia"). $\Delta x$: el cambio que produce en la solución.
- La desigualdad dice: **error relativo de la solución ≤ κ × error relativo de los datos**.

Regla práctica: se pierden unas $\log_{10} \kappa$ cifras. Con $\kappa \approx 400$ se pierden 2 o 3 cifras; con $\kappa \approx 10^{16}$ se pierden todas las que tiene la computadora.

## 7. El código mínimo

Tres funciones pequeñas: la norma por filas (pasos 1 y 2), la inversa de una matriz $2 \times 2$ (paso 3) y la solución de un sistema $2 \times 2$, para ver el salto. El número de condición es una sola multiplicación (paso 4). Cada comentario indica el paso de la sección 5.

En la salida verás `1.0000000000000222` en lugar de `1`. Eso es el redondeo de la computadora (Unidad 1), **amplificado** por el sistema. En el sistema bien condicionado de [Gauss](../gauss/) ese error ni se nota.

## 8. Pruébalo

Pulsa **Ejecutar**. Después cambia $1.01$ por $1.001$ en la matriz `A` y en los `print` usa `b = [2, 2.001]` y `b = [2, 2.002]`. ¿El número de condición sube o baja? ¿El salto de la solución es más grande o más chico? Por último, prueba una matriz con rectas perpendiculares, `A = [[1, 1], [1, -1]]`.

## 9. ¿Cuándo falla?

- **El determinante pequeño NO es la alarma.** Una matriz de $10 \times 10$ con $0.1$ en la diagonal tiene determinante $10^{-10}$, pero $\kappa = 1$: es perfectamente confiable. Lo que mide la fragilidad es $\kappa$, no el determinante.
- **Calcularlo exacto es caro**, porque necesita la inversa. Las librerías lo **estiman** con trucos baratos mientras resuelven el sistema.
- **No es un método para resolver**, sino un aviso. Un $\kappa$ grande no se arregla con un método mejor: hay que reformular el problema, medir mejor los datos o quitar ecuaciones casi repetidas.
- **Depende de la norma** que se use (aquí, la norma infinito); con otras normas da números algo distintos, pero el mismo orden de magnitud.

## 10. En el software real

- **Ciencia de datos**: si dos columnas de datos dicen casi lo mismo, el sistema que ajusta un modelo lineal queda mal condicionado y los coeficientes son inestables. SciPy avisa con la advertencia «Ill-conditioned matrix».
- **NumPy**: `numpy.linalg.cond(A)` calcula el número de condición.

## 11. Compáralo

| | Bien condicionado | Mal condicionado |
|---|---|---|
| Rectas (2 incógnitas) | Se cruzan con un ángulo amplio | Casi paralelas |
| $\kappa$ | Cerca de 1 (el sistema de la unidad: 4.8) | Grande (el ejemplo: 404) |
| Error en los datos | Se transmite parecido | Se amplifica |
| ¿Qué hacer? | Resolver con [Gauss](../gauss/) o [LU](../factorizacion-lu/) | Desconfiar, reformular, medir mejor |

Los métodos iterativos ([Jacobi](../jacobi/), [Gauss-Seidel](../gauss-seidel/)) también sufren con sistemas mal condicionados: convergen mucho más lento.

## 12. Practica y resume

**Resumen:** el número de condición $\kappa(A) = \lVert A \rVert \cdot \lVert A^{-1} \rVert$ dice cuánto puede amplificarse un error relativo de los datos en la solución. Cerca de 1: confiable. Muy grande: las ecuaciones son casi repetidas y la respuesta no es de fiar, aunque el método funcione bien.

**Autoevaluación**
1. Calcula la norma infinito de $\begin{bmatrix} 2 & -3 \\ 1 & 4 \end{bmatrix}$.
2. Si $\kappa = 1000$ y los datos tienen un error del $0.1\%$, ¿hasta cuánto error puede tener la solución?
3. ¿Por qué dos rectas casi paralelas dan un sistema mal condicionado?
