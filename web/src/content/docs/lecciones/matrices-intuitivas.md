---
title: Matrices intuitivas
description: Una matriz como tabla de números que guarda un sistema de ecuaciones, y qué significa multiplicarla por un vector.
unidad: u00-nivelacion
orden: 6
borrador: false
idea: Una matriz es una tabla con los números de un sistema de ecuaciones, una fila por ecuación; resolver el sistema es encontrar los valores que cumplen todas las filas a la vez.
formula: \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix} \begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} 25 \\ 20 \end{bmatrix}
codigo: u00_matrices.py
aplicaciones:
  - graficos-3d
  - pagerank
referencias:
  - chapra-metodos-numericos-para-ingenieros
videos:
  - id: m6w5vLA3Lnw
    titulo: "Matrices Introducción | Conceptos básicos"
    canal: "Matemáticas profe Alex"
---

## 1. El problema

En el cine, Ana compró 2 entradas y 1 canchita y pagó 25 soles. Luis compró 1 entrada y 2 canchitas y pagó 20 soles. ¿Cuánto cuesta cada cosa?

Son dos ecuaciones con dos incógnitas. En ingeniería aparecen sistemas con miles de ecuaciones (la [Unidad 3](../gauss/) entera trata de eso), y para manejarlos se guardan los números en una **matriz**.

## 2. La idea en una frase

Una matriz es una tabla con los números de un sistema de ecuaciones, una fila por ecuación; resolver el sistema es encontrar los valores que cumplen **todas** las filas a la vez.

## 3. Analogía

Es como una tabla de pedidos en una cafetería: cada fila es un cliente, cada columna un producto, y cada casilla dice cuántas unidades pidió. El vector de precios multiplicado por la tabla te da cuánto paga cada cliente. Resolver el sistema es lo contrario: conoces lo que pagó cada uno y buscas los precios.

## 4. Míralo

Mueve el control **Paso**. Cada ecuación es una **recta**: todos los pares (entrada, canchita) que cumplen esa ecuación. La primera recta son todas las combinaciones que suman 25 con la regla de Ana; la segunda, las que cumplen la de Luis. La solución es el único punto donde se **cruzan**: (10, 5).

## 5. A mano

**Paso 1. Escribir las ecuaciones.** Llamamos $x$ al precio de la entrada e $y$ al de la canchita:

$$
\begin{aligned}
2x + y &= 25 \\
x + 2y &= 20
\end{aligned}
$$

**Paso 2. Guardar los números en una matriz.** Los coeficientes van en una tabla, fila por ecuación; los resultados, en un vector:

$$
A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}, \qquad b = \begin{bmatrix} 25 \\ 20 \end{bmatrix}
$$

**Paso 3. Resolver.** De la primera ecuación, $y = 25 - 2x$. Reemplazamos en la segunda:

1. $x + 2(25 - 2x) = 20$
2. $x + 50 - 4x = 20$
3. $-3x = -30$, así que $x = 10$.
4. $y = 25 - 2(10) = 5$.

**Paso 4. Comprobar multiplicando la matriz por la solución.** Cada fila se multiplica por el vector $(10, 5)$ casilla por casilla y se suma:

- Fila 1: $2 \cdot 10 + 1 \cdot 5 = 25$ ✓
- Fila 2: $1 \cdot 10 + 2 \cdot 5 = 20$ ✓

La entrada cuesta **10 soles** y la canchita **5 soles**.

## 6. La fórmula

$$
\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix} \begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} 25 \\ 20 \end{bmatrix}
$$

- La **matriz** $A$ (los corchetes grandes): los coeficientes. La casilla $a_{ij}$ está en la fila $i$ y la columna $j$; por ejemplo, $a_{12} = 1$.
- El **vector** $x$: las incógnitas, en columna.
- El vector $b$: los resultados.
- **Multiplicar matriz por vector:** cada fila de $A$ "se acuesta" sobre el vector, se multiplican las parejas y se suman. Se escribe en corto $A\,x = b$.

Para 2 ecuaciones existe una fórmula directa (la **regla de Cramer**). Con un número $\det = a_{11}a_{22} - a_{12}a_{21}$ llamado **determinante**:

$$
\begin{aligned}
x &= \frac{b_1 a_{22} - a_{12} b_2}{\det} \\
y &= \frac{a_{11} b_2 - b_1 a_{21}}{\det}
\end{aligned}
$$

Aquí $\det = 2 \cdot 2 - 1 \cdot 1 = 3$, $x = (50 - 20)/3 = 10$ e $y = (40 - 25)/3 = 5$.

## 7. El código mínimo

`A` y `b` son la matriz y el vector (*paso 1*), guardados como listas de listas. `multiplicar` hace "cada fila por el vector y sumar" (*paso 2*). `resolver_2x2` aplica la regla de Cramer (*paso 3*) y la última línea comprueba que $A\,x = b$ (*paso 4*).

## 8. Pruébalo

Ejecuta el código. Después cambia `b = [25, 20]` por `b = [32, 31]`. ¿Cuánto cuestan ahora la entrada y la canchita? Prueba también con `A = [[1, 2], [2, 4]]`: ¿qué error aparece y por qué? (Pista: dibuja las dos rectas.)

## 9. ¿Cuándo falla?

- **Rectas paralelas:** si una ecuación es múltiplo de la otra en los coeficientes (como $x + 2y$ y $2x + 4y$), el determinante es 0. Las rectas no se cruzan o son la misma: no hay una única solución.
- **Rectas casi paralelas:** se cruzan, pero un pequeño error en los datos mueve mucho el cruce. Lo estudiarás en el [número de condición](../numero-de-condicion/).
- **Confundir filas con columnas:** en `A[0][1]`, el primer índice es la fila y el segundo, la columna (empezando en 0).

## 10. En el software real

- **Gráficos 3D:** mover, rotar y escalar un objeto es multiplicar cada uno de sus puntos por una matriz; las tarjetas gráficas hacen millones de estas multiplicaciones por segundo.
- **PageRank:** la importancia de las páginas web se calcula con una matriz gigante de enlaces entre páginas.
- **Hojas de cálculo:** la función `MMULT` de Excel multiplica matrices, y `MINVERSA` ayuda a resolver sistemas.

## 11. Compáralo

| Forma de resolver | Idea | Cuándo conviene |
|---|---|---|
| Sustitución | Despejar una incógnita y reemplazar | 2 o 3 ecuaciones a mano |
| Cramer | Fórmula con determinantes | 2 ecuaciones; muy lenta con más |
| [Eliminación de Gauss](../gauss/) | Restar filas para hacer ceros | Muchas ecuaciones (la que usan las computadoras) |
| Gráfica | Ver dónde se cruzan las rectas | Entender, no calcular con precisión |

## 12. Practica y resume

**Resumen:** una matriz guarda los coeficientes de un sistema, una fila por ecuación. Multiplicar una matriz por un vector es multiplicar cada fila por el vector y sumar. Resolver el sistema es encontrar el vector que hace que $A\,x = b$; con dos incógnitas, es el cruce de dos rectas.

**Autoevaluación**
1. Escribe en forma de matriz el sistema $3x + y = 10$, $x - y = 2$, y resuélvelo.
2. Multiplica $\begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$ por el vector $\begin{bmatrix} 1 \\ 1 \end{bmatrix}$.
3. ¿Por qué el sistema $x + y = 2$, $2x + 2y = 5$ no tiene solución? ¿Cuánto vale su determinante?
