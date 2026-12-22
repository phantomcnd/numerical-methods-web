---
title: Método de Jacobi
description: Resolver un sistema de ecuaciones adivinando una solución y mejorándola una y otra vez, despejando cada incógnita de su propia ecuación.
unidad: u03-sistemas
orden: 5
borrador: false
idea: Despeja cada incógnita de su ecuación, calcula todas con los valores de la vuelta anterior y repite hasta que dejen de cambiar.
formula: x_i^{(k+1)} = \frac{1}{a_{ii}}\Big(b_i - \sum_{j \ne i} a_{ij}\, x_j^{(k)}\Big)
codigo: u03_jacobi.py
aplicaciones:
  - fluidos-en-gpu
referencias:
  - burden-analisis-numerico
  - chapra-metodos-numericos-para-ingenieros
videos:
  - id: iZbcwzT52t8
    titulo: "Métodos Numéricos | Métodos de solución de sistemas de ecuaciones | Método de Jacobi 1"
    canal: "AP Ingeniería"
---

## 1. El problema

Un videojuego simula humo dividiendo la pantalla en un millón de casillas. La presión de cada casilla depende solo de sus **cuatro vecinas**, así que hay un sistema de un millón de ecuaciones en el que cada ecuación tiene apenas cinco incógnitas. Casi toda la matriz son ceros.

[Gauss](../gauss/) haría muchísimo trabajo de más: al eliminar, llenaría de números los lugares que eran cero, y tardaría demasiado para un juego que debe dibujar 60 imágenes por segundo. Además, no hace falta la respuesta exacta: basta una aproximación **suficientemente buena**, y rápida.

## 2. La idea en una frase

Despeja cada incógnita de su ecuación, calcula todas con los valores de la vuelta anterior y repite hasta que dejen de cambiar.

## 3. Analogía

Un grupo de amigos quiere repartirse una cuenta de modo justo, y cada uno calcula lo que le toca **según lo que dijeron los demás en la ronda anterior**. Todos anuncian su cifra a la vez, escuchan, corrigen y vuelven a anunciar. Si el grupo es razonable, en pocas rondas las cifras ya no cambian: llegaron a un acuerdo. Así es Jacobi.

## 4. Míralo

Con 2 incógnitas se puede dibujar: $4x + y = 6$ y $x + 3y = 7$, que se cruzan en $(1, 2)$. Empezamos en $(0, 0)$.

Mueve el control **Paso**. En cada iteración, $x$ se despeja de la ecuación 1 y $y$ de la ecuación 2, **ambas con el punto anterior**. Por eso el camino salta en diagonal y da vueltas alrededor del cruce, cada vez más cerca. La columna **cambio** muestra cuánto se movió el punto. Cuando es menor que $0.01$, nos detenemos: 6 iteraciones.

## 5. A mano

Usamos el sistema de toda la unidad, cuya solución es $(1, -2, 3)$:

$$
\begin{aligned}
4x - 2y + z &= 11\\
-2x + 5y - 2z &= -18\\
x - 2y + 4z &= 17
\end{aligned}
$$

**Despejar** cada incógnita de su propia ecuación (la que tiene el número más grande delante):

$$
\begin{aligned}
x &= \frac{11 + 2y - z}{4}\\[2pt]
y &= \frac{-18 + 2x + 2z}{5}\\[2pt]
z &= \frac{17 - x + 2y}{4}
\end{aligned}
$$

**Iteración 1**, empezando en $(0, 0, 0)$ (paso 1):

$$
\begin{aligned}
x &= \frac{11}{4} = 2.75\\[2pt]
y &= \frac{-18}{5} = -3.6\\[2pt]
z &= \frac{17}{4} = 4.25
\end{aligned}
$$

Paso 2, el mayor cambio: $|4.25 - 0| = 4.25$. Paso 3: reemplazar los tres valores.

**Iteración 2**, con $(2.75,\ -3.6,\ 4.25)$:

$$
\begin{aligned}
x &= \frac{11 - 7.2 - 4.25}{4} = -0.1125\\[2pt]
y &= \frac{-18 + 5.5 + 8.5}{5} = -0.8\\[2pt]
z &= \frac{17 - 2.75 - 7.2}{4} = 1.7625
\end{aligned}
$$

Mayor cambio: $|1.7625 - 4.25| = 2.4875$ en $z$, pero en $x$ fue $|-0.1125 - 2.75| = 2.8625$. Nos quedamos con el mayor: $2.8625$.

Las siguientes iteraciones dan $(1.909,\ -2.94,\ 3.878)$ y luego $(0.310,\ -1.285,\ 2.303)$: los valores oscilan alrededor de $(1, -2, 3)$ y el cambio baja poco a poco (4.25, 2.86, 2.14, 1.66…). Con tolerancia $0.001$ hacen falta **33 iteraciones**.

## 6. La fórmula

$$
x_i^{(k+1)} = \frac{1}{a_{ii}}\Big(b_i - \sum_{j \ne i} a_{ij}\, x_j^{(k)}\Big)
$$

- $x_i^{(k)}$: el valor de la incógnita número $i$ en la vuelta $k$. El número de arriba entre paréntesis es la **vuelta**, no un exponente.
- $a_{ii}$: el número de la diagonal, el que acompaña a la incógnita que despejamos. No puede ser cero.
- $\sum_{j \ne i}$: sumar sobre todas las demás incógnitas, excepto la propia.
- Lo importante: en el lado derecho **todo** es de la vuelta $k$ (la anterior).

Se repite hasta que el mayor cambio $\max_i |x_i^{(k+1)} - x_i^{(k)}|$ sea menor que la tolerancia.

**¿Cuándo converge seguro?** Si la matriz es **diagonalmente dominante**: en cada fila, el número de la diagonal es mayor (en valor absoluto) que la suma de los demás. Aquí: $4 > 2 + 1$, $5 > 2 + 2$ y $4 > 1 + 2$. ✓

## 7. El código mínimo

El bucle repite mientras el cambio sea mayor que la tolerancia. Dentro, la lista `nuevo` se llena **solo con los valores viejos** de `x` (paso 1), se mide el mayor cambio (paso 2) y recién al final se reemplaza `x` entera (paso 3).

## 8. Pruébalo

Pulsa **Ejecutar**: la respuesta queda cerca de $(1, -2, 3)$ pero no exacta, porque nos detuvimos con tolerancia $0.001$. Cambia la tolerancia a `0.000001`: ¿mejora? (Necesita 59 iteraciones en lugar de 33.)

Después prueba un sistema que **no** es diagonalmente dominante: `A = [[1, 3], [2, 1]]`, `b = [4, 3]` y punto inicial `[0, 0]`. Los valores crecen sin parar y el programa nunca termina: pulsa **Detener**. Ahora cambia el orden de las ecuaciones, `A = [[2, 1], [1, 3]]` y `b = [3, 4]`. Es el mismo sistema, ¡pero ahora converge a $(1, 1)$!

## 9. ¿Cuándo falla?

- **Si la matriz no es diagonalmente dominante, puede divergir**: los valores crecen en cada vuelta en lugar de acercarse. A veces basta **reordenar las ecuaciones** para poner los números grandes en la diagonal, como en la sección 8.
- **Un cero en la diagonal** hace imposible despejar ($a_{ii} = 0$ divide por cero). También se arregla reordenando.
- **Nuestro código no tiene tope de iteraciones**: si no converge, se queda en un bucle infinito. Las versiones serias se rinden después de un número máximo de vueltas y avisan.
- **Es lento**: 33 vueltas para un sistema de 3 incógnitas que [Gauss](../gauss/) resuelve de una vez. Jacobi gana solo cuando el sistema es enorme y casi todo ceros.
- **Con sistemas mal condicionados** ([número de condición](../numero-de-condicion/) grande) avanza muy despacio.

## 10. En el software real

- **Videojuegos y efectos visuales**: la simulación de humo y agua en la tarjeta gráfica (GPU) usa Jacobi porque cada casilla se calcula **por separado** con los valores anteriores: miles de núcleos pueden trabajar a la vez sin esperarse.
- **SciPy**: para sistemas enormes ofrece métodos iterativos más avanzados en `scipy.sparse.linalg` (por ejemplo, `cg` y `gmres`); Jacobi suele usarse dentro de ellos como "precondicionador", un primer arreglo rápido.

## 11. Compáralo

| | Jacobi | [Gauss-Seidel](../gauss-seidel/) | [Gauss](../gauss/) |
|---|---|---|---|
| Tipo | Iterativo | Iterativo | Directo |
| Valores que usa | Todos de la vuelta anterior | Los más recientes | — |
| Iteraciones (sistema de la unidad, tol. 0.001) | 33 | 8 | Una sola pasada |
| ¿Se puede repartir entre muchos núcleos? | Sí, muy fácil | Difícil | Difícil |
| Respuesta | Aproximada | Aproximada | Exacta (salvo redondeo) |
| Ideal para | Sistemas enormes, casi todo ceros, en GPU | Sistemas enormes en un solo procesador | Sistemas pequeños o medianos |

## 12. Practica y resume

**Resumen:** Jacobi despeja cada incógnita de su ecuación y calcula todas con los valores de la vuelta anterior, repitiendo hasta que el cambio sea menor que la tolerancia. Converge seguro si la matriz es diagonalmente dominante. Es lento, pero cada incógnita se calcula por separado, lo que lo hace ideal para sistemas gigantes en muchos núcleos a la vez.

**Autoevaluación**
1. ¿La matriz $\begin{bmatrix} 1 & 3 \\ 4 & 2 \end{bmatrix}$ es diagonalmente dominante? ¿Y si intercambias las dos filas?
2. Haz una iteración de Jacobi para $4x + y = 6$, $x + 3y = 7$ desde $(0, 0)$. Compara con el gráfico.
3. ¿Por qué Jacobi es fácil de repartir entre muchos procesadores?
