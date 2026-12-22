---
title: Factorización LU
description: Guardar el trabajo de la eliminación de Gauss en dos matrices triangulares para resolver muchos sistemas con la misma matriz casi gratis.
unidad: u03-sistemas
orden: 3
borrador: false
idea: Haz la eliminación de Gauss una sola vez, guarda los factores, y cada sistema nuevo se resuelve con dos sustituciones rápidas.
formula: A = L\,U \quad\Rightarrow\quad L\,y = b,\;\; U\,x = y
codigo: u03_lu.py
aplicaciones:
  - simuladores-de-circuitos
referencias:
  - burden-analisis-numerico
  - chapra-metodos-numericos-para-ingenieros
videos:
  - id: 5r-XrrdA0sg
    titulo: "Método de factorización LU | Nivel Universidad ✅"
    canal: "andmaths"
---

## 1. El problema

Un simulador de circuitos calcula las corrientes de un circuito **en cada instante**: mil veces por segundo simulado. El circuito no cambia (la matriz $A$ es siempre la misma); lo que cambia son las fuentes de voltaje (el lado derecho $b$).

Con la [eliminación de Gauss](../gauss/), cada instante repetiría todo el trabajo: unas $n^3/3$ operaciones, una y otra vez, para la misma matriz. ¿Se puede hacer la parte difícil **una sola vez**?

## 2. La idea en una frase

Haz la eliminación de Gauss una sola vez, guarda los factores, y cada sistema nuevo se resuelve con dos sustituciones rápidas.

## 3. Analogía

Es como cocinar para toda la semana el domingo: picas, cocinas y guardas en recipientes (eso es factorizar). De lunes a viernes solo calientas (eso son las sustituciones). Lo pesado se hizo una vez; cada día cuesta muy poco.

## 4. Míralo

Con 2 incógnitas, cada ecuación es una recta. Aquí la matriz $A$ queda fija y cambiamos el lado derecho $b$ en cada paso.

Mueve el control **Paso**: las rectas se **desplazan en paralelo**, sin girar, porque su inclinación la decide $A$, y $A$ no cambió. Cada nuevo cruce se obtiene con la **misma** factorización: solo cambian las dos sustituciones.

## 5. A mano

**Paso 1: la eliminación de Gauss** de siempre sobre $A$ (sin el lado derecho). Ya la hicimos en la [lección de Gauss](../gauss/); el resultado es la matriz triangular $U$ (de *upper*, superior):

$$
U = \begin{bmatrix} 4 & -2 & 1 \\ 0 & 4 & -1.5 \\ 0 & 0 & 3.1875 \end{bmatrix}
$$

**Paso 2: guardar los factores.** Los tres factores que usamos ($-0.5$, $0.25$ y $-0.375$) se anotan, cada uno en el lugar donde puso un cero, en una matriz triangular $L$ (de *lower*, inferior) con unos en la diagonal:

$$
L = \begin{bmatrix} 1 & 0 & 0 \\ -0.5 & 1 & 0 \\ 0.25 & -0.375 & 1 \end{bmatrix}
$$

Se cumple $A = L \cdot U$: multiplícalas y comprueba que vuelve a salir $A$.

**Resolver para $b = (11, -18, 17)$**

Paso 3: $L\,y = b$, de arriba hacia abajo:
- $y_1 = 11$
- $y_2 = -18 - (-0.5)(11) = -12.5$
- $y_3 = 17 - 0.25 \cdot 11 - (-0.375)(-12.5) = 9.5625$

Paso 4: $U\,x = y$, de abajo hacia arriba (igual que en Gauss): $z = 3$, $y = -2$, $x = 1$.

**Resolver para otro $b = (3, 1, 3)$**, sin volver a factorizar:
- Paso 3: $y = (3,\ 2.5,\ 3.1875)$
- Paso 4: $z = 1$, $y = 1$, $x = 1$

Fíjate en que $y$ es exactamente el lado derecho que Gauss iba modificando: $L$ "recuerda" las operaciones para poder repetirlas sobre cualquier $b$.

## 6. La fórmula

$$
A = L\,U \quad\Rightarrow\quad L\,y = b,\;\; U\,x = y
$$

- $L$: triangular **inferior** (ceros arriba de la diagonal) con los factores de Gauss.
- $U$: triangular **superior** (ceros abajo de la diagonal), el resultado de la eliminación.
- $y$: un vector intermedio. Como $A x = L (U x) = b$, llamamos $y = U x$ y resolvemos en dos etapas.

Cada sustitución con una matriz triangular cuesta unas $n^2$ operaciones, contra $n^3/3$ de la eliminación completa. Con $n = 1000$: un millón de operaciones contra 333 millones, **unas 300 veces menos** por cada $b$ nuevo.

## 7. El código mínimo

`factorizar_lu` es la eliminación de Gauss con una sola línea nueva: guardar el factor en `L` (paso 2). `resolver_lu` tiene las dos sustituciones (pasos 3 y 4) y se puede llamar todas las veces que haga falta. Cada comentario indica el paso de la sección 5.

## 8. Pruébalo

Pulsa **Ejecutar**: la misma factorización resuelve los dos sistemas. Agrega un tercer `print` con otro $b$, por ejemplo `[5, -1, 3]`. Después agrega `print(L)` y `print(U)` y compáralas con la sección 5.

## 9. ¿Cuándo falla?

- **Pivote cero.** Igual que Gauss, sin intercambiar filas puede dividir por cero. La versión que usan las librerías intercambia filas y guarda esos intercambios en una tercera matriz $P$: se escribe $P A = L U$.
- **No sirve si $A$ cambia.** Si la matriz cambia en cada paso (por ejemplo, un circuito con piezas que se encienden y apagan), hay que volver a factorizar.
- **Ocupa memoria.** Hay que guardar $L$ y $U$. En la práctica se guardan juntas en una sola matriz del tamaño de $A$ (los unos de la diagonal de $L$ no se guardan).

## 10. En el software real

- **Simuladores de circuitos** (SPICE): factorizan la matriz del circuito y la reutilizan en muchos instantes de tiempo.
- **SciPy**: `scipy.linalg.lu_factor(A)` factoriza una vez y `scipy.linalg.lu_solve(...)` resuelve para cada $b$.
- **NumPy**: incluso `numpy.linalg.solve(A, b)` hace por dentro una factorización $P A = L U$ con la librería LAPACK.

## 11. Compáralo

Resolver el mismo sistema con $k$ lados derechos distintos ($n$ incógnitas):

| | [Gauss](../gauss/) cada vez | [Inversa](../gauss-jordan/) y multiplicar | LU |
|---|---|---|---|
| Preparación | Nada | $\approx n^3$ (calcular $A^{-1}$) | $\approx n^3/3$ (factorizar) |
| Por cada $b$ | $\approx n^3/3$ | $\approx n^2$ | $\approx n^2$ |
| Precisión | Buena | Peor (más redondeo) | Buena |

LU tiene lo mejor de los dos: preparación barata y cada $b$ barato, sin la pérdida de precisión de la inversa.

## 12. Practica y resume

**Resumen:** la factorización LU guarda la eliminación de Gauss en dos matrices triangulares, $A = LU$. Factorizar cuesta lo mismo que Gauss, pero después cada sistema con la misma $A$ se resuelve con dos sustituciones rápidas: $Ly = b$ y $Ux = y$. Por eso es la forma estándar de resolver sistemas en las librerías.

**Autoevaluación**
1. Factoriza a mano $A = \begin{bmatrix} 2 & 1 \\ 6 & 4 \end{bmatrix}$. ¿Qué número queda en $L$?
2. ¿Por qué resolver $L y = b$ es tan rápido?
3. Si tienes que resolver 1000 sistemas con la misma matriz, ¿qué método eliges y por qué?
