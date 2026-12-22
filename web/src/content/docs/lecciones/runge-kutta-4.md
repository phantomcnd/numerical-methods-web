---
title: Runge-Kutta de orden 4
description: El método más usado para resolver EDO a mano y en código, con cuatro pendientes por paso combinadas con pesos 1, 2, 2, 1.
unidad: u06-edo
orden: 4
borrador: false
idea: Mide la pendiente cuatro veces dentro del paso (al inicio, dos a la mitad y al final) y avanza con un promedio pesado.
formula: y_{i+1} = y_i + \frac{h}{6}\,(k_1 + 2k_2 + 2k_3 + k_4)
codigo: u06_runge_kutta_4.py
aplicaciones:
  - solve-ivp
referencias:
  - burden-analisis-numerico
  - chapra-metodos-numericos-para-ingenieros
videos:
  - id: VrHQg-XbAh8
    titulo: "Método de Runge-Kutta de cuarto orden"
    canal: "+Control"
---

## 1. El problema

Con [Runge-Kutta 2](../runge-kutta-2/), el café a los 10 minutos tiene un error de $0.2$ °C. Para un café basta, pero para simular la trayectoria de un satélite durante semanas o el clima durante meses, los errores pequeños se acumulan paso tras paso.

¿Se puede subir la precisión sin achicar tanto el paso? Si dos pendientes ya mejoraron tanto, ¿qué pasa con **cuatro**?

## 2. La idea en una frase

Mide la pendiente cuatro veces dentro del paso (al inicio, dos a la mitad y al final) y avanza con un promedio pesado.

## 3. Analogía

Para elegir la velocidad de un viaje, no basta con mirar el tráfico en la salida. Un buen copiloto consulta el tráfico **al salir**, **a mitad de camino** (dos veces, con la información cada vez más precisa) y **en la llegada**. Luego decide con un promedio que da más peso al tramo central. Así la estimación del tiempo de viaje es mucho más fiel.

## 4. Míralo

Mueve el control **Paso**. El camino de RK4 queda **encima** de la curva exacta: a simple vista no se distinguen. La tabla muestra las cuatro pendientes de cada paso. El error al final es de $0.0004$ °C, **7000 veces menos** que Euler con los mismos pasos.

## 5. A mano

Desde $t = 0$, $T = 90$, con $h = 2$. Cada pendiente usa la anterior:

**Paso 1**, al inicio: $k_1 = f(0, 90) = -7$.

**Paso 2**, a la mitad del paso ($t = 1$), avanzando medio paso con $k_1$: $T = 90 + 1(-7) = 83$, así que $k_2 = -0.1(83 - 20) = -6.3$.

**Paso 3**, otra vez a la mitad, pero ahora con $k_2$: $T = 90 + 1(-6.3) = 83.7$, y $k_3 = -0.1(83.7 - 20) = -6.37$.

**Paso 4**, al final ($t = 2$), con $k_3$: $T = 90 + 2(-6.37) = 77.26$, y $k_4 = -0.1(77.26 - 20) = -5.726$.

**Paso 5**, el promedio con pesos 1, 2, 2, 1 (el centro pesa el doble):

$$
\begin{aligned}
T &= 90 + \frac{2}{6}\big(-7 + 2(-6.3) + 2(-6.37) + (-5.726)\big)\\
&= 90 + \tfrac{1}{3}(-38.066) = 77.3113
\end{aligned}
$$

La temperatura exacta es $77.3112$. ¡Error de una diezmilésima en el primer paso!

| $t$ (min) | 2 | 4 | 6 | 8 | 10 |
|---|---|---|---|---|---|
| RK4 | 77.3113 | 66.9227 | 58.4172 | 51.4534 | 45.7520 |
| Exacta | 77.3112 | 66.9224 | 58.4168 | 51.4530 | 45.7516 |

## 6. La fórmula

$$
\begin{aligned}
k_1 &= f(t_i,\ y_i)\\
k_2 &= f\!\left(t_i + \tfrac{h}{2},\ y_i + \tfrac{h}{2}k_1\right)\\
k_3 &= f\!\left(t_i + \tfrac{h}{2},\ y_i + \tfrac{h}{2}k_2\right)\\
k_4 &= f(t_i + h,\ y_i + h\,k_3)\\
y_{i+1} &= y_i + \frac{h}{6}\,(k_1 + 2k_2 + 2k_3 + k_4)
\end{aligned}
$$

- Los pesos $1, 2, 2, 1$ (divididos por 6) son los mismos de [Simpson 1/3](../simpson-1-3/): $1, 4, 1$, con el 4 repartido entre las dos pendientes del medio. Si $f$ no depende de $y$, RK4 **es** Simpson.
- **Error**: proporcional a $h^4$. Es de **orden 4**: con la mitad del paso, el error se divide por **16**.
- **Costo**: cuatro evaluaciones de $f$ por paso. Aun así, gana: RK4 con $h = 2$ (20 evaluaciones) es mucho más preciso que Euler con $h = 0.5$ (20 evaluaciones también, error $0.66$).

## 7. El código mínimo

En cada vuelta, `rk4` calcula las cuatro pendientes (pasos 1 a 4), cada una usando la anterior, y avanza con el promedio pesado (paso 5). Para comparar, imprime también la solución exacta.

## 8. Pruébalo

Pulsa **Ejecutar** y compara cada línea con la exacta. Prueba con pasos de 1 minuto, `rk4(f, 0, 90, 1, 10)`: ¿el error final se divide por unos 16? Ahora prueba un paso enorme, `rk4(f, 0, 90, 10, 1)` (un solo paso de 10 minutos): ¿qué tan lejos queda de $45.75$?

## 9. ¿Cuándo falla?

- **Paso fijo**: si la solución tiene zonas tranquilas y zonas de cambio brusco, un $h$ fijo desperdicia pasos en las tranquilas o pierde precisión en las bruscas. Las librerías usan **paso adaptativo**.
- **Inestabilidad**: RK4 también explota con pasos demasiado grandes (para el café, si $h$ supera unos 28 minutos).
- **Ecuaciones rígidas**: igual que todos los métodos explícitos, necesita pasos diminutos. Se usan métodos implícitos.
- **Simulaciones muy largas de órbitas**: RK4 no conserva exactamente la energía; en millones de vueltas, la órbita se desvía. Para eso existen métodos "simplécticos".

## 10. En el software real

- **SciPy**: `scipy.integrate.solve_ivp(f, (0, 10), [90])` usa por defecto `RK45` (Dormand-Prince), un Runge-Kutta de orden 4 combinado con uno de orden 5 que estima el error y ajusta el paso automáticamente. Es la herramienta estándar para EDO en Python.
- **Ingeniería, biología, economía**: RK4 es tan simple y confiable que sigue siendo el primer método que se prueba para cualquier simulación.

## 11. Compáralo

Café a los 10 minutos (exacta: $45.7516$), con distintos pasos:

| Método | $h = 2$ | $h = 1$ | $h = 0.5$ | Orden |
|---|---|---|---|---|
| [Euler](../euler/) | 2.81 | 1.34 | 0.66 | 1 |
| [RK2](../runge-kutta-2/) | 0.20 | 0.046 | 0.011 | 2 |
| RK4 | 0.0004 | 0.00002 | 0.0000014 | 4 |

Al dividir $h$ por 2, el error se divide por 2, por 4 y por 16, respectivamente.

## 12. Practica y resume

**Resumen:** Runge-Kutta de orden 4 calcula cuatro pendientes por paso, al inicio, dos a la mitad y al final, y avanza con $y_{i+1} = y_i + \frac{h}{6}(k_1 + 2k_2 + 2k_3 + k_4)$. Su error es proporcional a $h^4$: es el equilibrio clásico entre simplicidad y precisión, y la base de los resolvedores modernos de EDO.

**Autoevaluación**
1. Haz un paso de RK4 para $y' = y$, $y(0) = 1$, con $h = 1$. Compara con $e \approx 2.71828$.
2. Si $f$ solo depende de $t$ (por ejemplo, $y' = t^2$), ¿a qué regla de integración se reduce RK4? ¿Por qué?
3. Con el mismo número de evaluaciones de $f$, ¿conviene Euler con pasos pequeños o RK4 con pasos grandes?
