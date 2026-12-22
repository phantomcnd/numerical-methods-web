---
title: Ecuación del calor (método explícito)
description: Simular cómo se reparte la temperatura en una barra, paso a paso en el tiempo.
unidad: u07-edp
orden: 1
borrador: false
idea: Cada punto de la barra se acerca, poco a poco, al promedio de sus vecinos.
formula: u_i^{j+1} = u_i^j + \lambda \left( u_{i+1}^j - 2u_i^j + u_{i-1}^j \right)
codigo: u07_calor_explicito.py
aplicaciones:
  - desenfoque-de-imagenes
  - fluidos-en-videojuegos
referencias:
  - burden-analisis-numerico
  - chapra-metodos-numericos-para-ingenieros
videos:
  - id: 88eKHts-TWc
    titulo: "01-Diferencias Finitas. Ecuación de Calor unidimensional. Método Explicito. v1."
    canal: "MateyMatematicas"
---

## 1. El problema

Tienes una barra de metal. Un extremo toca una olla con agua hirviendo (100 °C) y el otro está sobre una mesa tibia (50 °C). Al principio, el centro de la barra está a temperatura ambiente (25 °C).

¿Cómo cambia la temperatura de cada punto de la barra con el paso del tiempo? ¿Llega un momento en que deja de cambiar?

La temperatura depende de **dos cosas a la vez**: de la posición $x$ en la barra y del tiempo $t$. Por eso la llamamos $u(x, t)$, y la ecuación que la describe es una **ecuación diferencial parcial (EDP)**.

## 2. La idea en una frase

Cada punto de la barra se acerca, poco a poco, al promedio de sus vecinos.

## 3. Analogía

Imagina una fila de personas tomadas del brazo bajo el sol. Si tu vecino de la izquierda tiene calor y el de la derecha tiene frío, tú terminas a una temperatura intermedia. Si los dos vecinos están igual que tú, no cambias.

Eso es todo el método: **mirar a los vecinos y acercarse a ellos un poquito en cada instante**.

## 4. Míralo

Mueve el control **Paso** y observa cómo la curva de temperatura sube desde 25 °C y se va acercando a la línea punteada, que es el **estado final**: una recta que une 100 °C con 50 °C. Cuando la curva toca la línea punteada, la barra ya no cambia.

## 5. A mano

Dividimos la barra en 5 puntos (*nodos*) separados $\Delta x = 0.25$. Los extremos no cambian. Usamos $\lambda = 0.25$ (en la sección 6 explicamos qué es).

| | $x = 0$ | $x = 0.25$ | $x = 0.5$ | $x = 0.75$ | $x = 1$ |
|---|---|---|---|---|---|
| Inicio | 100 | 25 | 25 | 25 | 50 |

**Paso 1.** Para cada punto interior:

1. Elegimos un punto interior, por ejemplo $x = 0.25$.
2. Calculamos cuánto difiere de sus vecinos: $\text{derecha} - 2 \cdot \text{él} + \text{izquierda} = 25 - 2(25) + 100 = 75$.
3. Lo acercamos: $25 + 0.25 \cdot 75 = 43.75$.

Repetimos en los otros puntos:

- $x = 0.5$: $25 + 0.25\,(25 - 50 + 25) = 25$ (sus vecinos están igual que él: no cambia).
- $x = 0.75$: $25 + 0.25\,(50 - 50 + 25) = 31.25$

**Paso 2.** Usamos los valores del paso 1:

- $x = 0.25$: $43.75 + 0.25\,(25 - 87.5 + 100) = 53.125$
- $x = 0.5$: $25 + 0.25\,(31.25 - 50 + 43.75) = 31.25$
- $x = 0.75$: $31.25 + 0.25\,(50 - 62.5 + 25) = 34.375$

| Paso | $x = 0$ | $x = 0.25$ | $x = 0.5$ | $x = 0.75$ | $x = 1$ |
|---|---|---|---|---|---|
| 0 | 100 | 25 | 25 | 25 | 50 |
| 1 | 100 | 43.75 | 25 | 31.25 | 50 |
| 2 | 100 | 53.125 | 31.25 | 34.375 | 50 |

Si seguimos, la barra llega a **100 · 87.5 · 75 · 62.5 · 50**: una recta entre los dos extremos.

## 6. La fórmula

$$
u_i^{j+1} = u_i^j + \lambda \left( u_{i+1}^j - 2u_i^j + u_{i-1}^j \right)
$$

- $u_i^j$: temperatura del punto $i$ en el paso de tiempo $j$ (el subíndice es el lugar y el superíndice es el momento).
- $u_{i+1}^j$ y $u_{i-1}^j$: temperaturas de los vecinos derecho e izquierdo.
- $u_{i+1}^j - 2u_i^j + u_{i-1}^j$: cuánto difiere el punto de sus vecinos. Si vale cero, el punto ya está en el promedio.
- $\lambda = \dfrac{\alpha\,\Delta t}{\Delta x^2}$: qué tan rápido se acerca. Depende del material ($\alpha$), del salto de tiempo ($\Delta t$) y de la separación entre puntos ($\Delta x$).

Se llama **explícito** porque el valor nuevo se calcula directamente con valores que ya conocemos, sin resolver ningún sistema de ecuaciones.

## 7. El código mínimo

La línea `vecinos = ...` es el paso 2 de la sección 5, y `nuevo[i] = ...` es el paso 3. Se usa `nuevo` para no mezclar valores del paso actual con los del siguiente.

## 8. Pruébalo

Ejecuta el código y compara con la tabla de la sección 5. Después cambia los tres `0.25` de las líneas `print` por `0.7` y vuelve a ejecutar: ¿tiene sentido el resultado?

## 9. ¿Cuándo falla?

- **Si $\lambda > 0.5$, el método explota.** Con $\lambda = 0.7$, en solo 5 pasos un punto llega a **122.6 °C**, aunque ningún extremo pasa de 100 °C. Es físicamente imposible: los errores crecen en cada paso en lugar de corregirse. A esto se le llama **inestabilidad**.
- **Consecuencia práctica:** si quieres más puntos en la barra (un $\Delta x$ más pequeño), $\lambda$ crece con $1/\Delta x^2$, así que tienes que usar pasos de tiempo **mucho** más pequeños. Duplicar los puntos obliga a hacer cuatro veces más pasos de tiempo.
- **Error común:** actualizar `u[i]` en el mismo arreglo mientras recorres la barra. El punto $i+1$ usaría un vecino que ya pertenece al paso siguiente.

## 10. En el software real

- **Desenfoque de imágenes:** aplicar varias veces "cada píxel se acerca al promedio de sus vecinos" es exactamente esta fórmula en dos dimensiones. El desenfoque gaussiano equivale a dejar actuar la ecuación del calor sobre la imagen.
- **Humo y fluidos en videojuegos:** los simuladores de fluidos incluyen un paso de **difusión**, que reparte densidad y velocidad entre celdas vecinas como el calor en la barra.

## 11. Compáralo

| | Explícito | Implícito |
|---|---|---|
| ¿Cómo calcula el paso nuevo? | Directo, con valores conocidos | Resolviendo un sistema de ecuaciones |
| Código | Muy simple | Necesita la Unidad 3 (sistemas) |
| ¿Es estable? | Solo si $\lambda \le 0.5$ | Siempre |
| Paso de tiempo | Pequeño | Puede ser grande |

El método explícito es ideal para entender la idea; el [implícito](../calor-implicito/) se usa cuando hay muchos puntos y se necesita avanzar rápido en el tiempo.

## 12. Practica y resume

**Resumen:** la ecuación del calor dice que cada punto se acerca al promedio de sus vecinos. El método explícito lo hace paso a paso con una fórmula directa, pero solo funciona si $\lambda \le 0.5$.

**Autoevaluación**
1. Si un punto está a 40 °C y sus dos vecinos también, ¿cuánto cambia en el siguiente paso? ¿Por qué?
2. Calcula el paso 3 del punto $x = 0.5$ usando la tabla de la sección 5.
3. Si duplicas el número de puntos de la barra sin cambiar $\Delta t$, ¿qué le pasa a $\lambda$? ¿Sigue siendo estable el método?
