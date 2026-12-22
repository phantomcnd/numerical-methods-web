---
title: Runge-Kutta de orden 2
description: Lograr la precisión del método de Taylor sin derivar a mano, probando el paso y promediando la pendiente del inicio y la del final.
unidad: u06-edo
orden: 3
borrador: false
idea: Da un paso de prueba, mira la pendiente al llegar, y avanza de verdad con el promedio de las dos pendientes.
formula: y_{i+1} = y_i + \frac{h}{2}\,(k_1 + k_2), \quad k_1 = f(t_i, y_i),\;\; k_2 = f(t_i + h,\, y_i + h k_1)
codigo: u06_runge_kutta_2.py
aplicaciones:
  - pasos-adaptativos
referencias:
  - burden-analisis-numerico
  - chapra-metodos-numericos-para-ingenieros
videos:
  - id: XgELn0iAHko
    titulo: "Método de Runge Kutta de segundo orden (Euler modificado)"
    canal: "+Control"
---

## 1. El problema

El [método de Taylor](../taylor-edo/) mejoró muchísimo a Euler, pero exige calcular la **segunda derivada a mano**. Para el café fue fácil; para la mayoría de las EDO reales es un dolor de cabeza.

¿Se puede conseguir la misma precisión usando **solo la función $f$**, sin derivar nada? Los matemáticos Carl Runge y Martin Kutta encontraron cómo, alrededor de 1900.

## 2. La idea en una frase

Da un paso de prueba, mira la pendiente al llegar, y avanza de verdad con el promedio de las dos pendientes.

## 3. Analogía

Antes de bajar una colina en bicicleta, un ciclista prudente se asoma: ve que arriba el camino es empinado y que más abajo se suaviza. En lugar de lanzarse con la inclinación de arriba (como Euler), calcula con la inclinación **promedio** del tramo. La "asomada" es el paso de prueba.

## 4. Míralo

Mueve el control **Paso**. En cada paso, la explicación muestra las dos pendientes: $k_1$ al inicio y $k_2$ al final de un paso de prueba con $k_1$. El paso real usa su promedio. El camino es **idéntico** al de [Taylor](../taylor-edo/): sin derivar nada, llegamos al mismo lugar.

## 5. A mano

Desde $t = 0$, $T = 90$, con $h = 2$:

**Paso 1**, la pendiente al inicio:

$$
k_1 = f(0, 90) = -0.1(90 - 20) = -7
$$

**Paso 2**, un paso de prueba con $k_1$ llega a $90 + 2(-7) = 76$ (lo que daría Euler). La pendiente allí:

$$
k_2 = f(2, 76) = -0.1(76 - 20) = -5.6
$$

**Paso 3**, avanzar de verdad con el promedio:

$$
T = 90 + 2 \cdot \frac{-7 + (-5.6)}{2} = 90 + 2(-6.3) = 77.4
$$

¡El mismo $77.4$ que dio Taylor! No es casualidad: para esta EDO, el promedio de las dos pendientes coincide exactamente con "pendiente + corrección por curvatura". En general no coinciden exactamente, pero tienen la misma precisión (orden 2).

| $t$ (min) | 0 | 2 | 4 | 6 | 8 | 10 |
|---|---|---|---|---|---|---|
| RK2 (Heun) | 90 | 77.40 | 67.07 | 58.60 | 51.65 | 45.95 |
| Exacta | 90 | 77.31 | 66.92 | 58.42 | 51.45 | 45.75 |

## 6. La fórmula

$$
\begin{aligned}
k_1 &= f(t_i,\ y_i)\\
k_2 &= f(t_i + h,\ y_i + h\,k_1)\\
y_{i+1} &= y_i + \frac{h}{2}\,(k_1 + k_2)
\end{aligned}
$$

- $k_1$, $k_2$: dos pendientes, al inicio y al final del paso.
- Esta versión se llama **método de Heun**. Otra variante, el **punto medio**, usa una sola pendiente a mitad de camino: $y_{i+1} = y_i + h\,f\!\left(t_i + \frac{h}{2},\ y_i + \frac{h}{2}k_1\right)$. Ambas son de orden 2.
- **Por qué funciona**: si desarrollas $k_2$ con Taylor, aparece justo el término $\frac{h^2}{2}y''$. El paso de prueba **calcula la curvatura sin derivar**.
- **Costo**: dos evaluaciones de $f$ por paso (Euler usa una).

## 7. El código mínimo

En cada vuelta, `heun` calcula la pendiente al inicio (paso 1), la pendiente al final de un paso de prueba (paso 2) y avanza con el promedio (paso 3). Solo usa `f`: no hay derivadas a mano.

## 8. Pruébalo

Pulsa **Ejecutar** y compara con la salida de [Taylor](../taylor-edo/): son iguales. Ahora cambia la EDO por una no lineal, por ejemplo `return -0.002 * (T - 20) ** 2` (un enfriamiento distinto). Con Runge-Kutta no hay que cambiar nada más. ¿Qué tendrías que recalcular para usar Taylor?

## 9. ¿Cuándo falla?

- **Pasos grandes siguen siendo un problema**: RK2 también se vuelve inestable si $h$ es demasiado grande, aunque su límite es un poco más amplio que el de Euler.
- **Orden 2 no siempre alcanza**: para simulaciones largas o precisas, el error se acumula. Para eso está [Runge-Kutta 4](../runge-kutta-4/).
- **Ecuaciones "rígidas"**, con partes que cambian muy rápido y otras muy lento (como algunas reacciones químicas), obligan a pasos diminutos con cualquier método explícito. Se usan métodos implícitos (SciPy: `method="BDF"` o `"Radau"`).

## 10. En el software real

- **Pasos automáticos**: `ode23` de MATLAB y el método `RK23` de SciPy combinan un Runge-Kutta de orden 2 con uno de orden 3. La diferencia entre los dos estima el error, y el programa agranda el paso donde la solución es suave y lo achica donde cambia rápido.
- **Simuladores de circuitos**: la regla del trapecio para EDO, pariente implícita de Heun, es el método por defecto de muchos simuladores tipo SPICE.

## 11. Compáralo

| | [Euler](../euler/) | [Taylor](../taylor-edo/) | RK2 (Heun) | [RK4](../runge-kutta-4/) |
|---|---|---|---|---|
| Evaluaciones de $f$ por paso | 1 | 1 (+ derivadas a mano) | 2 | 4 |
| Derivar a mano | No | Sí | No | No |
| Orden | 1 | 2 | 2 | 4 |
| Error del café (10 min, $h = 2$) | 2.81 | 0.20 | 0.20 | 0.0004 |

## 12. Practica y resume

**Resumen:** Runge-Kutta de orden 2 (Heun) da un paso de prueba con la pendiente inicial, mide la pendiente al llegar y avanza con el promedio: $y_{i+1} = y_i + \frac{h}{2}(k_1 + k_2)$. Logra la precisión de Taylor de orden 2 sin derivar a mano, a cambio de evaluar $f$ dos veces por paso.

**Autoevaluación**
1. Haz un paso de Heun para $y' = y$, $y(0) = 1$, con $h = 0.5$. Compara con Euler ($1.5$) y con $e^{0.5} \approx 1.6487$.
2. ¿Qué representa el punto $y_i + h\,k_1$?
3. ¿Por qué Runge-Kutta es más práctico que Taylor para una EDO complicada?
