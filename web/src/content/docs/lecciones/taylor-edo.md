---
title: Método de Taylor para EDO
description: Mejorar el método de Euler agregando la curvatura en cada paso, con un término más de la serie de Taylor.
unidad: u06-edo
orden: 2
borrador: false
idea: "Además de la pendiente, usa la curvatura (la segunda derivada): cada paso es una parábola en vez de una recta."
formula: y_{i+1} = y_i + h\, y'_i + \frac{h^2}{2}\, y''_i
codigo: u06_taylor.py
aplicaciones:
  - orbitas-de-alta-precision
referencias:
  - burden-analisis-numerico
  - chapra-metodos-numericos-para-ingenieros
videos:
  - id: 1XZYpYAe2IM
    titulo: "Método de Taylor de segundo orden. Métodos Numéricos"
    canal: "Gustavo HCorona"
---

## 1. El problema

Con [Euler](../euler/), el café a los 10 minutos daba $42.94$ °C en lugar de $45.75$: un error de casi 3 grados. El problema es que cada paso es una **recta**, pero la temperatura real se **curva**: baja rápido al principio y cada vez más despacio.

Euler usa los dos primeros términos de la serie de Taylor (Unidad 1). ¿Qué pasa si agregamos el tercero, el que tiene en cuenta la curvatura?

## 2. La idea en una frase

Además de la pendiente, usa la curvatura (la segunda derivada): cada paso es una parábola en vez de una recta.

## 3. Analogía

Un conductor que solo mira el velocímetro (la pendiente) supone que seguirá a la misma velocidad. Uno que también siente si el auto **está frenando o acelerando** (la curvatura) predice mucho mejor dónde estará en unos segundos. Taylor es ese segundo conductor.

## 4. Míralo

Mueve el control **Paso**. Ahora cada pieza es una parábola que **se dobla** como la curva real. Compara con el gráfico de [Euler](../euler/): el camino queda muy cerca de la curva punteada, y el error final baja de $2.8$ a $0.2$ °C.

## 5. A mano

Necesitamos la **segunda derivada**. Si $T' = -0.1(T - 20)$, derivando otra vez (el 20 es constante):

$$
T'' = -0.1\, T' = -0.1 \cdot \big(-0.1(T - 20)\big) = 0.01\,(T - 20)
$$

**Paso 1** (de 0 a 2 min), con $T = 90$: la pendiente es $T' = -7$ y la curvatura $T'' = 0.01 \cdot 70 = 0.7$.

**Paso 2**, sumar la recta y la corrección por curvatura:

$$
T = 90 + 2(-7) + \frac{2^2}{2}(0.7) = 90 - 14 + 1.4 = 77.4
$$

Euler daba $76$; el término de curvatura **corrige** $1.4$ grados hacia arriba, y la verdad es $77.31$.

**Paso 3**, el reloj avanza a 2 min y se repite. Con $T = 77.4$: $T' = -5.74$, $T'' = 0.574$, y $T = 77.4 - 11.48 + 1.148 = 67.068$.

| $t$ (min) | 0 | 2 | 4 | 6 | 8 | 10 |
|---|---|---|---|---|---|---|
| Taylor | 90 | 77.40 | 67.07 | 58.60 | 51.65 | 45.95 |
| Exacta | 90 | 77.31 | 66.92 | 58.42 | 51.45 | 45.75 |

## 6. La fórmula

$$
y_{i+1} = y_i + h\, y'_i + \frac{h^2}{2}\, y''_i
$$

- $y'_i = f(t_i, y_i)$: la pendiente, igual que en Euler.
- $y''_i$: la curvatura. Hay que **derivar $f$ a mano** (con la regla de la cadena, porque $y$ depende de $t$): $y'' = \frac{\partial f}{\partial t} + \frac{\partial f}{\partial y}\, f$.
- Es la serie de Taylor de la Unidad 1 cortada en el tercer término. Se pueden agregar más términos ($\frac{h^3}{6} y'''$, …) para más precisión.
- **Error**: proporcional a $h^2$. Es un método de **orden 2**: la mitad del paso, la **cuarta parte** del error.

## 7. El código mínimo

`taylor2` recibe dos funciones: `f`, la pendiente, y `df`, la curvatura que calculamos a mano. En cada vuelta suma la recta y la curvatura (pasos 1 y 2) y adelanta el reloj (paso 3).

## 8. Pruébalo

Pulsa **Ejecutar** y compara con la tabla. Prueba con pasos de 1 minuto, `taylor2(f, df, 0, 90, 1, 10)`: ¿el error final baja a la cuarta parte (de $0.20$ a unos $0.05$)? Después borra el término de curvatura en la fórmula: ¿obtienes los números de Euler?

## 9. ¿Cuándo falla?

- **Hay que derivar a mano.** Para el café fue fácil, pero para una EDO como $y' = \sin(t\,y) + y^2$ la segunda derivada es larga y propensa a errores, y la tercera, peor. Esa es la gran desventaja, y la razón por la que existen los métodos de [Runge-Kutta](../runge-kutta-2/): logran lo mismo **sin derivar**.
- **También puede ser inestable** si el paso es demasiado grande, como Euler (aunque su límite es algo más amplio).
- **Funciones sin derivadas suaves** (con saltos o esquinas) no se pueden desarrollar en serie de Taylor.

## 10. En el software real

- **Astronomía y satélites**: algunos programas de alta precisión usan métodos de Taylor de orden 20 o más. No derivan a mano: usan **diferenciación automática**, una técnica que calcula derivadas exactas siguiendo las operaciones del programa.
- **Diferenciación automática** es la misma idea que permite entrenar redes neuronales (PyTorch, JAX).

## 11. Compáralo

| | [Euler](../euler/) | Taylor (3 términos) | [Runge-Kutta 2](../runge-kutta-2/) |
|---|---|---|---|
| Usa | Pendiente | Pendiente + curvatura | Dos pendientes |
| ¿Hay que derivar a mano? | No | Sí | No |
| Orden | 1 | 2 | 2 |
| Café a los 10 min | 42.94 | 45.95 | 45.95 |

## 12. Practica y resume

**Resumen:** el método de Taylor agrega la curvatura al paso de Euler: $y_{i+1} = y_i + h\,y'_i + \frac{h^2}{2} y''_i$. Cada paso es una parábola que sigue mejor a la curva, y el error baja a orden 2. Su gran costo es que hay que calcular las derivadas de $f$ a mano.

**Autoevaluación**
1. Para $y' = y$, ¿cuánto vale $y''$? Haz un paso de Taylor desde $y(0) = 1$ con $h = 0.5$.
2. Si con $h = 1$ el error es $0.04$, ¿qué error esperas con $h = 0.5$?
3. ¿Por qué el término $\frac{h^2}{2} y''$ hizo subir la temperatura respecto de Euler en el café?
