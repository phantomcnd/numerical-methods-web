---
title: Ecuación de Laplace como sistema de ecuaciones
description: Escribir una ecuación por cada punto de la placa y resolverlas todas juntas con los métodos de la Unidad 3.
unidad: u07-edp
orden: 4
borrador: false
idea: Cada punto interior de la placa aporta una ecuación (cuatro veces él menos sus vecinos igual a cero); juntas forman un sistema lineal que se resuelve de una sola vez.
formula: 4T_{i,j} - T_{i-1,j} - T_{i+1,j} - T_{i,j-1} - T_{i,j+1} = 0
codigo: u07_laplace_sistema.py
aplicaciones:
  - elementos-finitos
  - mapas-de-calor-en-edificios
referencias:
  - burden-analisis-numerico
  - chapra-metodos-numericos-para-ingenieros
videos:
  - id: k0tw-J3ffxE
    titulo: "👍EJERCICIO RESUELTO 👍ECUACIÓN DE LAPLACE 🙀DIFERENCIAS FINITAS"
    canal: "CODIGOS METODOS NUMERICOS"
---

## 1. El problema

Es la misma placa de la [lección anterior](../laplace-iterativo/): bordes a 100 °C (arriba), 0 °C (abajo), 75 °C (izquierda) y 50 °C (derecha). Allí encontramos la temperatura del interior repitiendo promedios durante 20 barridos.

¿Y si en lugar de repetir hasta que "casi no cambie", planteamos **todas** las condiciones a la vez y las resolvemos de una sola vez, como un sistema de ecuaciones?

## 2. La idea en una frase

Cada punto interior de la placa aporta una ecuación (cuatro veces él menos sus vecinos igual a cero); juntas forman un sistema lineal que se resuelve de una sola vez.

## 3. Analogía

Es como un sudoku de temperaturas. Cada casilla tiene una regla ("debo valer el promedio de mis vecinos") y las reglas se enredan entre sí, porque mis vecinos dependen de sus propios vecinos. Liebmann prueba valores y los corrige muchas veces; el sistema escribe todas las reglas en una lista y las resuelve con álgebra, sin adivinar.

## 4. Míralo

Mueve el control para recorrer las **filas** de la placa, de arriba abajo. En el gráfico, la posición 0 es el borde izquierdo (75 °C), la 4 es el borde derecho (50 °C) y los puntos 1, 2 y 3 son las tres temperaturas de esa fila. No hay barridos ni aproximaciones: las 9 temperaturas salieron **juntas** de un solo sistema, y el control solo te deja verlas fila por fila. La fila de arriba está caliente (cerca del borde de 100 °C) y la de abajo, fría (cerca del borde de 0 °C).

## 5. A mano

Para que quepa en una hoja, usamos una placa más pequeña: solo $2 \times 2$ puntos interiores, con los mismos bordes. Los llamamos así:

| | Columna izquierda | Columna derecha |
|---|---|---|
| Fila de arriba | $T_1$ | $T_2$ |
| Fila de abajo | $T_3$ | $T_4$ |

Alrededor están los bordes: 100 arriba, 0 abajo, 75 a la izquierda y 50 a la derecha.

**Paso 1. Una ecuación por punto.** La regla "valgo el promedio de mis 4 vecinos" se escribe $4 \cdot \text{yo} - \text{vecinos} = 0$. Por ejemplo, $T_1$ tiene de vecinos a 100 (arriba), 75 (izquierda), $T_2$ y $T_3$:

$$
4T_1 - T_2 - T_3 - 100 - 75 = 0
$$

**Paso 2. Pasar los bordes (lo conocido) a la derecha.** Repitiendo con los cuatro puntos:

$$
\begin{aligned}
4T_1 - T_2 - T_3 \phantom{{}- T_4} &= 175 \\
-T_1 + 4T_2 \phantom{{}- T_3} - T_4 &= 150 \\
-T_1 \phantom{{}- T_2} + 4T_3 - T_4 &= 75 \\
-T_2 - T_3 + 4T_4 &= 50
\end{aligned}
$$

**Paso 3. Resolver.** Con [eliminación de Gauss](../gauss/) (Unidad 3) se obtiene:

$$
\begin{aligned}
T_1 &= 71.875 & T_2 &= 65.625 \\
T_3 &= 46.875 & T_4 &= 40.625
\end{aligned}
$$

**Paso 4. Comprobar** que cada punto es el promedio de sus vecinos. Para $T_1$: $(100 + 75 + 65.625 + 46.875)/4 = 287.5 / 4 = 71.875$. ✓

Con la malla de $3 \times 3$ de la lección anterior salen **9 ecuaciones**. El código las arma solo y obtiene exactamente los valores de la tabla de Liebmann (78.57, 76.12, 69.64 en la fila de arriba…), sin tolerancia ni barridos.

## 6. La fórmula

$$
4T_{i,j} - T_{i-1,j} - T_{i+1,j} - T_{i,j-1} - T_{i,j+1} = 0
$$

- $T_{i,j}$: temperatura desconocida del punto en la fila $i$ y la columna $j$.
- Los otros cuatro términos: sus vecinos. Si un vecino es borde, es un número conocido y pasa al lado derecho, al vector $b$.

Para armar la matriz hay que **numerar** los puntos: en el código, el punto de la fila $i$ y la columna $j$ es la incógnita número $k = i \cdot N + j$. Cada fila de la matriz tiene un $4$ en la diagonal y un $-1$ por cada vecino interior; todo lo demás es cero.

Con $N \times N$ puntos interiores, el sistema tiene $N^2$ incógnitas. La matriz es casi toda ceros: se llama **matriz dispersa**.

## 7. El código mínimo

`borde` devuelve la temperatura conocida cuando un vecino cae fuera de la malla. En `armar_sistema`, la línea *paso 1* numera cada punto, la línea *paso 2* pone el 4 de la diagonal y el bucle de vecinos pone un $-1$ si el vecino es interior o, si es borde, suma su temperatura a `b` (*paso 3*). `resolver` es la eliminación de Gauss de la Unidad 3.

## 8. Pruébalo

Ejecuta el código y compara con la tabla de la lección anterior. Después cambia `N = 3` por `N = 5`: ahora son 25 ecuaciones con 25 incógnitas. ¿El punto central sigue estando cerca de 56 °C? Agrega `print(len(A), "ecuaciones")` antes de resolver para comprobar el tamaño.

## 9. ¿Cuándo falla?

- **La matriz crece muy rápido.** Con $N = 3$ la matriz es de $9 \times 9$ (81 números). Con $N = 100$ sería de $10\,000 \times 10\,000$: cien millones de números, casi todos cero. Gauss tal cual no sirve: hay que usar métodos para matrices dispersas o iterativos como el de la lección anterior.
- **Gauss "rellena" los ceros.** Al eliminar, aparecen números donde antes había ceros, y se pierde la ventaja de que la matriz sea dispersa.
- **Error común:** numerar mal los puntos (por ejemplo, mezclar filas y columnas). El sistema se resuelve, pero cada temperatura cae en el lugar equivocado de la placa.

## 10. En el software real

- **Elementos finitos:** los programas de ingeniería (análisis de piezas, puentes, flujo de calor) arman exactamente esta clase de sistemas dispersos, con millones de incógnitas, y los resuelven con métodos especiales para matrices dispersas.
- **Mapas de calor en edificios:** el cálculo de pérdidas de calor en muros y ventanas plantea una ecuación por cada punto de la malla y resuelve el sistema completo.
- **SciPy:** `scipy.sparse` guarda solo los números distintos de cero y `scipy.sparse.linalg.spsolve` resuelve el sistema sin almacenar los ceros.

## 11. Compáralo

| | [Liebmann](../laplace-iterativo/) | Como sistema (esta lección) |
|---|---|---|
| Cómo llega a la respuesta | Repite promedios | Resuelve una vez |
| ¿Necesita tolerancia? | Sí | No |
| Resultado con $3 \times 3$ | 20 barridos | 9 ecuaciones |
| Memoria | Solo la malla | Matriz de $N^2 \times N^2$ |
| Mejor para | Mallas grandes | Mallas pequeñas o con métodos dispersos |

Los dos resuelven **el mismo** sistema: Liebmann es Gauss-Seidel aplicado a esta matriz sin escribirla.

## 12. Practica y resume

**Resumen:** la ecuación de Laplace en una malla se convierte en un sistema lineal: cada punto interior aporta la ecuación $4T - \text{vecinos} = 0$, y los bordes pasan al lado derecho. Se resuelve de una sola vez con los métodos de la Unidad 3.

**Autoevaluación**
1. ¿Cuántas ecuaciones tiene el sistema de una placa con $4 \times 4$ puntos interiores? ¿Cuántos números tiene su matriz?
2. Escribe la ecuación del punto $T_4$ de la sección 5 antes de pasar los bordes a la derecha.
3. Comprueba que $T_2 = 65.625$ es el promedio de sus cuatro vecinos.
