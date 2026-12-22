---
title: EDO de segundo orden
description: Resolver ecuaciones con aceleraciones (segundas derivadas), como resortes y suspensiones, convirtiéndolas en un sistema de primer orden.
unidad: u06-edo
orden: 6
borrador: false
idea: Una ecuación con segunda derivada se convierte en dos de primera, llamando velocidad a la primera derivada; después se usa Runge-Kutta para sistemas.
formula: y'' = g(t, y, y') \;\Longrightarrow\; \begin{cases} y' = v \\ v' = g(t, y, v) \end{cases}
codigo: u06_segundo_orden.py
aplicaciones:
  - edificios-y-sismos
referencias:
  - burden-analisis-numerico
  - chapra-metodos-numericos-para-ingenieros
---

## 1. El problema

Un auto pasa por un bache y la rueda se hunde 1 cm. El resorte de la suspensión la empuja de vuelta y el amortiguador frena el movimiento. ¿Cómo se mueve la rueda en los segundos siguientes? ¿Rebota mucho?

La física (segunda ley de Newton) habla de la **aceleración**, que es la segunda derivada de la posición $x$:

$$
x'' = -4x - 0.4\,x', \qquad x(0) = 1 \text{ cm}, \quad x'(0) = 0
$$

El término $-4x$ es el resorte (empuja hacia el centro) y $-0.4x'$ el amortiguador (frena según la velocidad). Todos los métodos que vimos resuelven $y' = f(t, y)$, con **primera** derivada. ¿Cómo tratamos una segunda derivada?

## 2. La idea en una frase

Una ecuación con segunda derivada se convierte en dos de primera, llamando velocidad a la primera derivada; después se usa Runge-Kutta para sistemas.

## 3. Analogía

Si te preguntan dónde estará un auto en un segundo, necesitas **dos** datos: dónde está y a qué velocidad va. Con solo la posición no alcanza. Por eso una ecuación de aceleración necesita seguir dos cantidades a la vez: la posición (que cambia según la velocidad) y la velocidad (que cambia según la aceleración).

## 4. Míralo

Mueve el control **Paso**. La línea gruesa es la posición calculada con RK4 y pasos de $0.25$ s; la punteada, la solución exacta. La rueda oscila (sube y baja) y cada rebote es más chico por el amortiguador. A los 10 s casi está quieta. RK4 sigue la curva exacta con un error de apenas $0.002$ cm.

## 5. A mano

**Paso 1, convertir en sistema.** Llamamos $v = x'$ (la velocidad). Entonces:

$$
\begin{aligned}
x' &= v\\
v' &= -4x - 0.4\,v
\end{aligned}
\qquad \text{con } \mathbf{u} = [x, v], \quad \mathbf{u}(0) = [1, 0]
$$

Es un [sistema de EDO](../sistemas-edo/): la pendiente de $[x, v]$ es $[v,\ -4x - 0.4v]$.

**Paso 2, un paso de RK4** con $h = 0.25$, desde $[1, 0]$:

$$
\begin{aligned}
\mathbf{k}_1 &= [0,\ -4(1) - 0] = [0,\ -4]\\
\mathbf{k}_2 &= \text{pendiente en } [1,\ -0.5] = [-0.5,\ -4 + 0.2] = [-0.5,\ -3.8]\\
\mathbf{k}_3 &= \text{pendiente en } [0.9375,\ -0.475] = [-0.475,\ -3.56]\\
\mathbf{k}_4 &= \text{pendiente en } [0.88125,\ -0.89] = [-0.89,\ -3.169]
\end{aligned}
$$

$$
\begin{aligned}
x &= 1 + \tfrac{0.25}{6}\big(0 + 2(-0.5) + 2(-0.475) - 0.89\big) = 0.8817\\
v &= 0 + \tfrac{0.25}{6}\big(-4 + 2(-3.8) + 2(-3.56) - 3.169\big) = -0.9120
\end{aligned}
$$

A los $0.25$ s la rueda subió a $0.8817$ cm y se mueve a $-0.912$ cm/s. La exacta es $0.8815$.

**Paso 3**, repetir hasta $t = 10$ s.

**¿Y con Euler?** Con el mismo paso, la oscilación **crece** en vez de apagarse: a los 10 s, Euler dice que la rueda está a $15.5$ cm. ¡Un auto que rebota cada vez más alto!

## 6. La fórmula

$$
y'' = g(t, y, y')
\quad\Longrightarrow\quad
\begin{cases} y' = v \\ v' = g(t, y, v) \end{cases}
\qquad y(0) = y_0,\;\; v(0) = v_0
$$

- Una EDO de segundo orden necesita **dos** valores iniciales: posición y velocidad.
- En general, una EDO de orden $n$ se convierte en un sistema de $n$ ecuaciones de primer orden, con las incógnitas $y, y', y'', \dots, y^{(n-1)}$.
- **Masa-resorte-amortiguador**: $m\,x'' + c\,x' + k\,x = 0$. Aquí $m = 1$, $c = 0.4$ y $k = 4$. Si $c$ es pequeño, la solución oscila con frecuencia cercana a $\sqrt{k/m} = 2$ (en radianes por segundo).

## 7. El código mínimo

`g` es la aceleración. `f` convierte la ecuación en sistema, devolviendo $[v,\ g]$ (paso 1). `rk4_sistema` es el de la [lección anterior](../sistemas-edo/) (paso 2), y el bucle avanza hasta $t = 10$ s (paso 3).

## 8. Pruébalo

Pulsa **Ejecutar**. Quita el amortiguador cambiando `0.4` por `0` en `g`: ¿la oscilación se mantiene igual para siempre? Ahora pon un amortiguador fuerte, `4` en lugar de `0.4`: ¿la rueda sigue rebotando o vuelve suave a su lugar? Por último, prueba con un resorte más duro, `-16 * x`: ¿rebota más rápido o más lento?

## 9. ¿Cuándo falla?

- **Euler en oscilaciones**: hace crecer la energía en cada paso, y la oscilación aumenta aunque debería apagarse (el $15.5$ cm de la sección 5). Para oscilaciones se necesita RK4 o métodos especiales.
- **Olvidar la segunda condición inicial**: sin la velocidad inicial, el problema no tiene una única solución. Un auto quieto en el bache y uno que cae a toda velocidad se mueven distinto.
- **Paso grande para oscilaciones rápidas**: el paso debe ser bastante más chico que el período (aquí, unos $3.1$ s). Con un resorte muy duro, el período se acorta y hay que achicar el paso.
- **Problemas de frontera**: si en lugar de posición y velocidad iniciales te dan la posición al inicio **y al final** (una viga apoyada en dos extremos), es otro tipo de problema que necesita métodos de "disparo" o diferencias finitas.

## 10. En el software real

- **Ingeniería sísmica**: cada piso de un edificio es una masa unida a resortes y amortiguadores. Se simulan las EDO de segundo orden con el registro de un terremoto real para verificar que la estructura resista.
- **Autos y robots**: las suspensiones, los brazos robóticos y los drones se diseñan simulando sus ecuaciones de movimiento con `solve_ivp`, convertidas en sistemas exactamente como aquí.

## 11. Compáralo

Posición de la rueda a los 10 s (exacta: $0.0791$ cm):

| Método | $h = 0.25$ s | $h = 0.1$ s |
|---|---|---|
| Euler | 15.47 | 0.47 |
| RK4 | 0.0804 | 0.07915 |

| | Primer orden | Segundo orden |
|---|---|---|
| Ecuación | $y' = f(t, y)$ | $y'' = g(t, y, y')$ |
| Valores iniciales | 1 ($y_0$) | 2 ($y_0$, $v_0$) |
| Cómo se resuelve | Directo | Sistema $[y, v]$ con RK4 |
| Ejemplos | Enfriamiento, epidemias | Resortes, péndulos, órbitas |

## 12. Practica y resume

**Resumen:** una EDO de segundo orden, como las de la física con aceleraciones, se convierte en un sistema de dos ecuaciones de primer orden llamando $v = y'$. Necesita dos valores iniciales (posición y velocidad) y se resuelve con RK4 para sistemas. Euler no sirve para oscilaciones: hace crecer la energía.

**Autoevaluación**
1. Convierte $y'' + 3y' + 2y = \sin t$ en un sistema de primer orden.
2. Haz un paso de Euler para la suspensión desde $[1, 0]$ con $h = 0.25$. ¿Qué posición y velocidad da?
3. ¿Cuántas ecuaciones de primer orden salen de una EDO de tercer orden? ¿Cuáles son las incógnitas?
