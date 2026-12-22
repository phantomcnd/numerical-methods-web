---
title: Método de Gauss-Seidel
description: Mejorar el método de Jacobi usando cada valor nuevo en cuanto se calcula, para llegar a la solución en menos vueltas.
unidad: u03-sistemas
orden: 6
borrador: false
idea: Igual que Jacobi, pero cada incógnita nueva se usa de inmediato en las siguientes, sin esperar a terminar la vuelta.
formula: x_i^{(k+1)} = \frac{1}{a_{ii}}\Big(b_i - \sum_{j < i} a_{ij}\, x_j^{(k+1)} - \sum_{j > i} a_{ij}\, x_j^{(k)}\Big)
codigo: u03_gauss_seidel.py
aplicaciones:
  - motores-de-fisica
referencias:
  - burden-analisis-numerico
  - chapra-metodos-numericos-para-ingenieros
videos:
  - id: eBRVTrp3cJI
    titulo: "Método de Gauss-Seidel (ejemplo 1)"
    canal: "Matemáticas Piña (Profe Piña)"
---

## 1. El problema

En un juego de física hay una torre de cajas apiladas. Cada caja empuja a las que toca, y el motor debe calcular todas las fuerzas **en cada imagen**, 60 veces por segundo. Es un sistema grande, cambia todo el tiempo y no hay tiempo para resolverlo exacto.

[Jacobi](../jacobi/) sirve, pero desperdicia algo: cuando ya calculó la fuerza nueva de la primera caja, sigue usando la **vieja** para la segunda. ¿Y si aprovechamos lo último que sabemos?

## 2. La idea en una frase

Igual que Jacobi, pero cada incógnita nueva se usa de inmediato en las siguientes, sin esperar a terminar la vuelta.

## 3. Analogía

Volvamos a los amigos que se reparten la cuenta. En Jacobi todos anunciaban su cifra a la vez. Ahora hablan **por turnos**: el segundo ya escuchó la cifra corregida del primero, el tercero escuchó a los dos anteriores, y así. Cada uno decide con información más fresca, y el acuerdo llega antes.

## 4. Míralo

El mismo sistema que en [Jacobi](../jacobi/): $4x + y = 6$ y $x + 3y = 7$, desde $(0, 0)$.

Mueve el control **Paso**. Ahora el camino es una **escalera**: primero se calcula la $x$ nueva (el camino avanza de lado hasta tocar la recta 1) y enseguida la $y$, **ya con esa $x$** (sube o baja hasta la recta 2). Llega a la tolerancia $0.01$ en 4 iteraciones; Jacobi necesitó 6.

## 5. A mano

El sistema de la unidad, con las mismas fórmulas despejadas que en Jacobi:

$$
\begin{aligned}
x &= \frac{11 + 2y - z}{4}\\[2pt]
y &= \frac{-18 + 2x + 2z}{5}\\[2pt]
z &= \frac{17 - x + 2y}{4}
\end{aligned}
$$

**Iteración 1**, empezando en $(0, 0, 0)$. Cada valor nuevo se usa **apenas sale** (pasos 1 y 3):

$$
\begin{aligned}
x &= \frac{11 + 0 - 0}{4} = 2.75\\[2pt]
y &= \frac{-18 + 2(\mathbf{2.75}) + 0}{5} = -2.5\\[2pt]
z &= \frac{17 - \mathbf{2.75} + 2(\mathbf{-2.5})}{4} = 2.3125
\end{aligned}
$$

En Jacobi, $y$ habría sido $-3.6$, porque usaría $x = 0$. Paso 2, el mayor cambio: $2.75$.

**Iteración 2**, desde $(2.75,\ -2.5,\ 2.3125)$:

$$
\begin{aligned}
x &= \frac{11 + 2(-2.5) - 2.3125}{4} = 0.921875\\[2pt]
y &= \frac{-18 + 2(\mathbf{0.921875}) + 2(2.3125)}{5} = -2.30625\\[2pt]
z &= \frac{17 - \mathbf{0.921875} + 2(\mathbf{-2.30625})}{4} \approx 2.8664
\end{aligned}
$$

Mayor cambio: $|0.921875 - 2.75| \approx 1.83$. Las siguientes vueltas dan $(0.880,\ -2.101,\ 2.979)$ y $(0.955,\ -2.026,\ 2.998)$, con cambios $0.20$ y $0.075$. Con tolerancia $0.001$ bastan **8 iteraciones** (Jacobi necesitó 33).

## 6. La fórmula

$$
x_i^{(k+1)} = \frac{1}{a_{ii}}\Big(b_i - \sum_{j < i} a_{ij}\, x_j^{(k+1)} - \sum_{j > i} a_{ij}\, x_j^{(k)}\Big)
$$

- $\sum_{j < i}$: las incógnitas que van **antes** que la $i$. Esas ya se recalcularon en esta vuelta, así que se usa su valor nuevo, $x_j^{(k+1)}$.
- $\sum_{j > i}$: las que van **después**. Todavía no se recalcularon, así que se usa su valor de la vuelta anterior, $x_j^{(k)}$.
- Lo demás es igual que en [Jacobi](../jacobi/): $a_{ii}$ no puede ser cero, y se repite hasta que el mayor cambio sea menor que la tolerancia.

Igual que Jacobi, **converge seguro si la matriz es diagonalmente dominante**.

## 7. El código mínimo

Es casi el mismo código que Jacobi. La diferencia está en una línea: `x[i] = nuevo` se ejecuta **dentro** del bucle (paso 3), así que la próxima incógnita ya ve el valor nuevo. Ni siquiera hace falta una segunda lista: se ahorra memoria.

## 8. Pruébalo

Pulsa **Ejecutar** y compara con la respuesta de [Jacobi](../jacobi/): con la misma tolerancia, esta queda más cerca de $(1, -2, 3)$.

Agrega un contador de vueltas: escribe `vueltas = 0` antes del `while`, `vueltas = vueltas + 1` dentro, y `print(vueltas)` antes del `return`. Deberías ver 8. Luego prueba el sistema `A = [[1, 3], [2, 1]]`, `b = [4, 3]`: no es diagonalmente dominante y la respuesta sale `[inf, -inf]`, es decir, "infinito". ¡Diverge!

## 9. ¿Cuándo falla?

- **Si la matriz no es diagonalmente dominante, puede divergir**, igual que Jacobi. Reordenar las ecuaciones suele arreglarlo.
- **Que el programa termine no garantiza que la respuesta sirva.** En la sección 8, los valores llegan a infinito, el "cambio" deja de poder calcularse y el bucle se detiene con `[inf, -inf]`. Siempre revisa la respuesta, por ejemplo reemplazándola en las ecuaciones.
- **El orden importa**: como cada incógnita usa las anteriores, numerar las ecuaciones distinto da otro camino y otra velocidad.
- **Difícil de repartir entre muchos núcleos**: cada incógnita espera a la anterior. Por eso las tarjetas gráficas prefieren [Jacobi](../jacobi/), aunque necesite más vueltas.
- Hay casos raros en los que Jacobi converge y Gauss-Seidel no, o al revés. Con matrices diagonalmente dominantes, los dos convergen.

## 10. En el software real

- **Motores de física** (como Box2D, usado en muchos juegos 2D): resuelven los contactos entre objetos con una variante de Gauss-Seidel, que corrige un contacto a la vez usando lo ya corregido. Hacen solo unas pocas vueltas por imagen: no buscan exactitud, sino que la torre de cajas se vea estable.
- **Simulación de calor y estructuras**: la variante "SOR" exagera un poco cada corrección para llegar aún más rápido.

## 11. Compáralo

| | [Jacobi](../jacobi/) | Gauss-Seidel |
|---|---|---|
| Valores que usa | Todos de la vuelta anterior | Los más recientes |
| Camino en el gráfico | Diagonales que rodean el cruce | Escalera hacia el cruce |
| Iteraciones (sistema de la unidad, tol. 0.001) | 33 | 8 |
| Memoria | Dos listas (vieja y nueva) | Una sola lista |
| ¿Muchos núcleos a la vez? | Sí | Difícil |
| Converge seguro si… | Diagonalmente dominante | Diagonalmente dominante |

Para sistemas pequeños, ninguno de los dos supera a [Gauss](../gauss/) o a [LU](../factorizacion-lu/). Los métodos iterativos brillan cuando el sistema es enorme y casi todo ceros.

## 12. Practica y resume

**Resumen:** Gauss-Seidel es Jacobi con un cambio: cada valor nuevo se usa enseguida en las incógnitas siguientes. Así suele llegar en menos vueltas y con menos memoria, pero pierde la facilidad de repartir el trabajo entre muchos núcleos. Converge seguro si la matriz es diagonalmente dominante.

**Autoevaluación**
1. Haz una iteración de Gauss-Seidel para $4x + y = 6$, $x + 3y = 7$ desde $(0, 0)$. ¿En qué se diferencia de Jacobi?
2. ¿Qué línea del código cambia entre Jacobi y Gauss-Seidel? ¿Por qué esa sola línea cambia el método?
3. ¿Por qué un videojuego que usa la tarjeta gráfica preferiría Jacobi?
